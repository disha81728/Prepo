"""
ai_agent.py - Hybrid AI + Local Code Runner & Placement Mentor Agent

Uses Google Gemini when GEMINI_API_KEY is configured, AND provides:
  - Real Python AST + sandboxed test-case execution for coding questions
  - Intelligent SQL/code mistake diagnostics & pattern checks offline
  - Progressive 3-level hints combining question hints + AST analysis of current_code
  - Keyword + structure scoring for theory questions offline
"""

from __future__ import annotations

import ast
import bisect
import collections
import copy
import functools
import heapq
import io
import itertools
import json
import math
import os
import re
import textwrap
import threading
import time
from contextlib import redirect_stdout
from typing import Any, Dict, List, Optional

import google.generativeai as genai

_model: Optional[genai.GenerativeModel] = None
_MODEL_CANDIDATES = ["gemini-2.0-flash", "gemini-1.5-flash", "gemini-pro"]


def _get_model() -> genai.GenerativeModel:
    global _model
    if _model is None:
        api_key = os.getenv("GEMINI_API_KEY", "").strip()
        if not api_key or api_key == "your_gemini_api_key_here":
            raise EnvironmentError("GEMINI_API_KEY is not configured.")
        genai.configure(api_key=api_key)
        _model = genai.GenerativeModel(
            model_name=_MODEL_CANDIDATES[0],
            generation_config=genai.types.GenerationConfig(
                temperature=0.25,
                top_p=0.95,
                max_output_tokens=2048,
            ),
        )
    return _model


def reconfigure_model(api_key: str) -> None:
    global _model
    _model = None
    os.environ["GEMINI_API_KEY"] = api_key.strip()
    if api_key.strip():
        _get_model()


def test_api_key(api_key: str) -> Dict[str, Any]:
    key = api_key.strip() or os.getenv("GEMINI_API_KEY", "").strip()
    if not key or key == "your_gemini_api_key_here":
        return {"ok": False, "message": "Please enter a Gemini API key first."}
    try:
        genai.configure(api_key=key)
        for name in _MODEL_CANDIDATES:
            try:
                m = genai.GenerativeModel(model_name=name)
                resp = m.generate_content("Reply with OK")
                if resp and resp.text:
                    os.environ["GEMINI_API_KEY"] = key
                    global _model
                    _model = m
                    return {"ok": True, "message": f"Connected successfully using {name}!"}
            except Exception:
                continue
        return {"ok": False, "message": "API key rejected or quota unavailable across Gemini models."}
    except Exception as exc:
        return {"ok": False, "message": f"Connection error: {exc}"}


def _safe_generate(prompt: str) -> str:
    api_key = os.getenv("GEMINI_API_KEY", "").strip()
    if not api_key or api_key == "your_gemini_api_key_here":
        raise EnvironmentError("No Gemini API key configured.")
    genai.configure(api_key=api_key)
    last_exc: Optional[Exception] = None
    for name in _MODEL_CANDIDATES:
        try:
            m = genai.GenerativeModel(
                model_name=name,
                generation_config=genai.types.GenerationConfig(temperature=0.25, max_output_tokens=2048),
            )
            resp = m.generate_content(prompt)
            if resp and resp.text:
                return resp.text.strip()
        except Exception as exc:
            last_exc = exc
            continue
    raise ValueError(f"Gemini call failed: {last_exc}")


def _extract_json(raw: str) -> Dict[str, Any]:
    cleaned = re.sub(r"```(?:json)?\s*", "", raw)
    cleaned = re.sub(r"```", "", cleaned).strip()
    start = cleaned.find("{")
    end = cleaned.rfind("}")
    if start == -1 or end == -1:
        raise ValueError("No JSON object in AI response")
    return json.loads(cleaned[start : end + 1])


# ---------------------------------------------------------------------------
# Safe Local Python Runner & Static Analyzer
# ---------------------------------------------------------------------------

_SAFE_BUILTINS = {
    "abs": abs, "all": all, "any": any, "bin": bin, "bool": bool,
    "chr": chr, "dict": dict, "divmod": divmod, "enumerate": enumerate,
    "filter": filter, "float": float, "frozenset": frozenset, "hex": hex,
    "int": int, "isinstance": isinstance, "len": len, "list": list,
    "map": map, "max": max, "min": min, "next": next, "oct": oct,
    "ord": ord, "pow": pow, "print": print, "range": range, "repr": repr,
    "reversed": reversed, "round": round, "set": set, "slice": slice,
    "sorted": sorted, "str": str, "sum": sum, "tuple": tuple, "type": type,
    "zip": zip, "Exception": Exception, "ValueError": ValueError,
    "KeyError": KeyError, "IndexError": IndexError, "StopIteration": StopIteration,
}


def _build_safe_globals() -> Dict[str, Any]:
    allowed_modules = {
        "collections": collections,
        "heapq": heapq,
        "math": math,
        "bisect": bisect,
        "itertools": itertools,
        "functools": functools,
        "copy": copy,
        "re": re,
        "time": time,
        "threading": threading,
    }

    def _safe_import(name, globals=None, locals=None, fromlist=(), level=0):
        root = name.split(".")[0]
        if root in allowed_modules:
            return allowed_modules[root]
        raise ImportError(f"Import of '{name}' is restricted in the practice sandbox.")

    builtins_copy = dict(_SAFE_BUILTINS)
    builtins_copy["__import__"] = _safe_import
    return {
        "__builtins__": builtins_copy,
        "collections": collections,
        "deque": collections.deque,
        "Counter": collections.Counter,
        "defaultdict": collections.defaultdict,
        "OrderedDict": collections.OrderedDict,
        "heapq": heapq,
        "math": math,
        "bisect": bisect,
        "itertools": itertools,
        "functools": functools,
    }


def _analyze_python_ast(code: str, starter_code: str = "") -> Dict[str, Any]:
    """Parse submitted Python code and identify structural issues / traps."""
    findings = {
        "syntax_error": None,
        "is_stub": False,
        "functions": [],
        "classes": [],
        "nested_loops": False,
        "uses_pop_zero": False,
        "has_return": False,
    }
    if not code or not code.strip():
        findings["is_stub"] = True
        return findings
    if starter_code and code.strip() == starter_code.strip():
        findings["is_stub"] = True

    try:
        tree = ast.parse(code)
    except SyntaxError as exc:
        findings["syntax_error"] = f"Line {exc.lineno}: {exc.msg}"
        return findings

    has_non_pass = False
    for node in ast.walk(tree):
        if isinstance(node, ast.FunctionDef):
            findings["functions"].append(node.name)
            # Check if body is only Pass / docstring
            non_doc = [
                stmt for stmt in node.body
                if not (isinstance(stmt, ast.Expr) and isinstance(stmt.value, ast.Constant) and isinstance(stmt.value.value, str))
            ]
            if any(not isinstance(s, ast.Pass) for s in non_doc):
                has_non_pass = True
        elif isinstance(node, ast.ClassDef):
            findings["classes"].append(node.name)
        elif isinstance(node, (ast.Return, ast.Yield)):
            findings["has_return"] = True
        elif isinstance(node, (ast.For, ast.While)):
            for child in ast.iter_child_nodes(node):
                for sub in ast.walk(child):
                    if isinstance(sub, (ast.For, ast.While)):
                        findings["nested_loops"] = True
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute):
            if node.func.attr == "pop" and node.args:
                if isinstance(node.args[0], ast.Constant) and node.args[0].value == 0:
                    findings["uses_pop_zero"] = True

    if findings["functions"] and not has_non_pass:
        findings["is_stub"] = True
    return findings


def run_code_locally(question: Dict[str, Any], code: str, language: str = "python") -> Dict[str, Any]:
    """Execute Python code safely against the question's test cases."""
    if question.get("category") == "SQL" or language.lower() == "sql":
        return _evaluate_sql_offline(question, code)

    analysis = _analyze_python_ast(code, question.get("starter_code") or "")
    if analysis["syntax_error"]:
        return {
            "passed": False,
            "output": f"❌ SyntaxError: {analysis['syntax_error']}",
            "test_results": [],
            "analysis": analysis,
        }
    if analysis["is_stub"]:
        return {
            "passed": False,
            "output": "⚠️ Your code still looks incomplete (`pass` / stub only). Write your logic first!",
            "test_results": [],
            "analysis": analysis,
        }

    ns = _build_safe_globals()
    stdout_buf = io.StringIO()
    try:
        with redirect_stdout(stdout_buf):
            exec(compile(code, "<submission>", "exec"), ns, ns)
    except Exception as exc:
        return {
            "passed": False,
            "output": f"❌ Runtime Error: {type(exc).__name__}: {exc}",
            "test_results": [],
            "analysis": analysis,
        }

    test_cases = question.get("test_cases") or []
    if not test_cases:
        printed = stdout_buf.getvalue().strip()
        msg = "✅ Code compiled cleanly with no runtime errors!"
        if printed:
            msg += f"\n\nStdout:\n{printed}"
        return {
            "passed": True,
            "output": msg,
            "test_results": [],
            "analysis": analysis,
        }

    # Find target callable
    fn_name = None
    starter = question.get("starter_code") or ""
    m = re.search(r"def\s+([a-zA-Z_]\w*)\s*\(", starter)
    if m and m.group(1) in ns and callable(ns[m.group(1)]):
        fn_name = m.group(1)
    elif analysis["functions"]:
        for cand in analysis["functions"]:
            if cand in ns and callable(ns[cand]):
                fn_name = cand
                break

    if not fn_name:
        return {
            "passed": False,
            "output": "❌ Could not find the expected function definition.",
            "test_results": [],
            "analysis": analysis,
        }

    fn = ns[fn_name]
    results = []
    passed_all = True
    lines = []
    for idx, tc in enumerate(test_cases, 1):
        raw_input = copy.deepcopy(tc.get("input", {}))
        expected = tc.get("expected")
        try:
            if isinstance(raw_input, dict):
                actual = fn(**raw_input)
            else:
                actual = fn(raw_input)
            # Some problems (like Two Sum) allow unordered pairs or mutate in-place
            ok = actual == expected
            if not ok and actual is None and isinstance(raw_input, dict) and "nums" in raw_input:
                # In-place mutation check (e.g., rotate)
                ok = raw_input["nums"] == expected
                if ok:
                    actual = raw_input["nums"]
            if not ok:
                passed_all = False
            results.append({
                "case": idx,
                "input": raw_input,
                "expected": expected,
                "actual": actual,
                "passed": ok,
            })
            icon = "✅" if ok else "❌"
            lines.append(f"{icon} Test {idx}: input={raw_input} | expected={expected} | got={actual}")
        except Exception as exc:
            passed_all = False
            results.append({
                "case": idx,
                "input": raw_input,
                "expected": expected,
                "actual": f"Error: {exc}",
                "passed": False,
            })
            lines.append(f"❌ Test {idx}: Raised {type(exc).__name__}: {exc}")

    printed = stdout_buf.getvalue().strip()
    if printed:
        lines.append(f"\nStdout:\n{printed}")

    return {
        "passed": passed_all,
        "output": "\n".join(lines),
        "test_results": results,
        "analysis": analysis,
    }


def _evaluate_sql_offline(question: Dict[str, Any], code: str) -> Dict[str, Any]:
    cleaned = code.strip()
    upper = cleaned.upper()
    if not cleaned or "..." in cleaned:
        return {
            "passed": False,
            "output": "⚠️ Complete the SQL query (replace '...' placeholders).",
            "test_results": [],
            "analysis": {"is_stub": True},
        }
    has_select = "SELECT" in upper
    has_from = "FROM" in upper
    expected_tags = question.get("tags", [])
    issues = []
    rights = []
    if has_select and has_from:
        rights.append("Valid SELECT ... FROM structure present.")
    else:
        issues.append("SQL query must contain both SELECT and FROM clauses.")
    if "having" in expected_tags and "HAVING" not in upper:
        issues.append("Use HAVING to filter grouped results (WHERE runs before GROUP BY).")
    if "window-functions" in expected_tags and "OVER" not in upper and "JOIN" not in upper:
        issues.append("Consider using a Window Function with OVER (...) or a Join.")
    if "self-join" in expected_tags and upper.count("JOIN") == 0 and upper.count(",") == 0 and "LAG" not in upper:
        issues.append("Join the table to itself (or use LAG) to compare rows.")

    passed = has_select and has_from and len(issues) == 0
    return {
        "passed": passed,
        "output": "✅ SQL structure looks solid!" if passed else ("❌ Issues:\n- " + "\n- ".join(issues)),
        "test_results": [],
        "analysis": {"rights": rights, "issues": issues, "is_stub": False},
    }


# ---------------------------------------------------------------------------
# 1. Code Evaluation (Hybrid: Real Test Runner + Gemini AI / Local Fallback)
# ---------------------------------------------------------------------------

def evaluate_code(question: Dict[str, Any], submitted_code: str, language: str) -> Dict[str, Any]:
    local_run = run_code_locally(question, submitted_code, language)
    analysis = local_run.get("analysis", {})
    test_results = local_run.get("test_results", [])

    # Try Gemini AI for deep qualitative review, enriched with actual test results
    try:
        examples_text = "\n".join(
            f"  Input: {ex.get('input', '')}\n  Output: {ex.get('output', '')}"
            for ex in question.get("examples", [])
        )
        prompt = textwrap.dedent(f"""
            You are an expert BTech CSE placement interviewer evaluating a candidate's solution.
            Title: {question.get('title')}
            Category: {question.get('category')} | Difficulty: {question.get('difficulty')}
            Description: {question.get('description')}
            Examples:\n{examples_text or 'None'}
            Local Test Execution Result:\n{local_run['output']}

            Submitted Code ({language}):
            ```{language}
            {submitted_code}
            ```

            Respond ONLY with valid JSON:
            {{
              "is_correct": true or false,
              "score": integer 0-100,
              "feedback": "2-3 sentence specific explanation of what they did and any mistake",
              "errors": ["specific bugs or syntax/logic errors, empty if none"],
              "suggestions": ["actionable improvement tips"],
              "time_complexity": "{question.get('time_complexity', 'O(...)')}",
              "space_complexity": "{question.get('space_complexity', 'O(...)')}",
              "what_you_did_right": ["specific strengths in their code"],
              "what_went_wrong": ["specific mistakes or missed edge cases"]
            }}
        """).strip()

        raw = _safe_generate(prompt)
        res = _extract_json(raw)
        is_correct = bool(res.get("is_correct", local_run["passed"]))
        if test_results and not local_run["passed"]:
            is_correct = False
        return {
            "is_correct": is_correct,
            "score": max(0, min(100, int(res.get("score", 90 if is_correct else 35)))),
            "feedback": str(res.get("feedback", "")),
            "errors": [str(e) for e in res.get("errors", [])],
            "suggestions": [str(s) for s in res.get("suggestions", [])],
            "time_complexity": str(res.get("time_complexity", question.get("time_complexity", "N/A"))),
            "space_complexity": str(res.get("space_complexity", question.get("space_complexity", "N/A"))),
            "what_you_did_right": [str(x) for x in res.get("what_you_did_right", [])],
            "what_went_wrong": [str(x) for x in res.get("what_went_wrong", [])],
            "test_results": test_results,
        }
    except Exception:
        # Rich offline fallback driven by real local test runner + AST diagnostics
        if question.get("category") == "SQL" or language.lower() == "sql":
            sql_issues = analysis.get("issues", [])
            sql_rights = analysis.get("rights", [])
            passed = local_run["passed"]
            return {
                "is_correct": passed,
                "score": 85 if passed else 35,
                "feedback": (
                    "Your SQL query uses the right structure for this problem. Compare with the reference query to check edge cases."
                    if passed else "Your SQL query has structural gaps. Review the flagged issues below."
                ),
                "errors": sql_issues,
                "suggestions": ["Verify NULL handling, duplicate ties, and index-friendly predicates."],
                "time_complexity": question.get("time_complexity", "N/A"),
                "space_complexity": question.get("space_complexity", "N/A"),
                "what_you_did_right": sql_rights if sql_rights else (["Attempted the query"] if not analysis.get("is_stub") else []),
                "what_went_wrong": sql_issues,
                "test_results": [],
            }

        if analysis.get("syntax_error"):
            return {
                "is_correct": False,
                "score": 10,
                "feedback": f"Your Python code has a syntax error ({analysis['syntax_error']}). Fix the syntax first and re-run.",
                "errors": [analysis["syntax_error"]],
                "suggestions": ["Check colons (:), indentation (4 spaces), and matching brackets."],
                "time_complexity": "N/A",
                "space_complexity": "N/A",
                "what_you_did_right": ["Started writing a Python solution"],
                "what_went_wrong": [f"Syntax error at {analysis['syntax_error']}"],
                "test_results": [],
            }

        if analysis.get("is_stub"):
            return {
                "is_correct": False,
                "score": 0,
                "feedback": "The submitted code still only contains placeholder/pass statements.",
                "errors": ["No implementation logic written"],
                "suggestions": [f"Check Hint Level 1 or the {question.get('pattern')} concept card to get started."],
                "time_complexity": "N/A",
                "space_complexity": "N/A",
                "what_you_did_right": [],
                "what_went_wrong": ["Function body is empty (`pass`)."],
                "test_results": [],
            }

        rights = ["Valid Python syntax and structure."]
        wrongs = []
        suggestions = []

        if analysis.get("has_return"):
            rights.append("Explicitly returns a value from the function.")
        if analysis.get("uses_pop_zero"):
            wrongs.append("Using list.pop(0) takes O(n) time per call.")
            suggestions.append("Switch to `collections.deque` and `.popleft()` for O(1) queue pops.")
        if analysis.get("nested_loops") and "O(n)" in question.get("time_complexity", ""):
            suggestions.append(
                f"Detected nested loops (~O(n^2)). This problem can be solved in {question.get('time_complexity')} using {question.get('pattern')}."
            )

        if test_results:
            passed_cnt = sum(1 for t in test_results if t["passed"])
            total_cnt = len(test_results)
            score = int((passed_cnt / total_cnt) * 100)
            for t in test_results:
                if t["passed"]:
                    rights.append(f"Passed Test {t['case']}: input={t['input']}")
                else:
                    wrongs.append(f"Failed Test {t['case']}: expected {t['expected']}, got {t['actual']}")
            is_correct = passed_cnt == total_cnt
            feedback = (
                f"All {total_cnt}/{total_cnt} test cases passed! Optimal target is {question.get('time_complexity')} time, {question.get('space_complexity')} space."
                if is_correct else
                f"Passed {passed_cnt}/{total_cnt} test cases. Inspect the failing test input/output above to trace where your logic diverges."
            )
            return {
                "is_correct": is_correct,
                "score": score,
                "feedback": feedback,
                "errors": [w for w in wrongs if w.startswith("Failed")],
                "suggestions": suggestions or ["Compare your complexity with the reference solution."],
                "time_complexity": "O(n^2) (nested loops)" if analysis.get("nested_loops") else question.get("time_complexity", "O(n)"),
                "space_complexity": question.get("space_complexity", "O(n)"),
                "what_you_did_right": rights,
                "what_went_wrong": wrongs,
                "test_results": test_results,
            }

        # Questions without automated test cases (e.g., LinkedList / Class design)
        passed = local_run["passed"]
        return {
            "is_correct": passed,
            "score": 85 if passed else 25,
            "feedback": (
                "Code compiled and executed cleanly! Compare your methods and edge-case checks with the step-by-step solution."
                if passed else local_run["output"]
            ),
            "errors": [] if passed else [local_run["output"]],
            "suggestions": suggestions or ["Dry-run empty/null inputs and compare against the reference implementation."],
            "time_complexity": question.get("time_complexity", "N/A"),
            "space_complexity": question.get("space_complexity", "N/A"),
            "what_you_did_right": rights,
            "what_went_wrong": wrongs if passed else [local_run["output"]],
            "test_results": [],
        }


# ---------------------------------------------------------------------------
# 2. Progressive Hints
# ---------------------------------------------------------------------------

def get_hint(
    question: Dict[str, Any],
    hint_level: int,
    current_code: str,
    user_question: str,
) -> Dict[str, Any]:
    level_idx = max(0, min(2, hint_level - 1))
    curated_hints = question.get("hints") or []
    base_hint = (
        curated_hints[level_idx]
        if level_idx < len(curated_hints)
        else "Break the problem down on a small sample input and look at the background concept card."
    )
    concept = question.get("concept_background") or "Consider the input constraints to pick the right data structure."
    pattern = question.get("pattern") or question.get("sub_category", "Problem Solving")

    try:
        prompt = textwrap.dedent(f"""
            You are a placement mentor guiding a BTech CSE student without giving away the full answer.
            Question: {question.get('title')} ({question.get('difficulty')})
            Description: {question.get('description')}
            Concept: {concept}
            Hint Level requested: {hint_level}/3 (1=gentle nudge, 2=concept/DS, 3=logical steps without runnable code)
            Student's current code:\n```python\n{current_code or '(none yet)'}\n```
            Student's specific question: {user_question or '(none)'}

            Respond ONLY with valid JSON:
            {{
              "hint": "concise tailored guidance (never write full runnable solution)",
              "concept_reminder": "1-2 sentence core concept reminder",
              "direction": "one concrete next step to try"
            }}
        """).strip()
        raw = _safe_generate(prompt)
        res = _extract_json(raw)
        return {
            "hint": str(res.get("hint", base_hint)),
            "concept_reminder": str(res.get("concept_reminder", concept)),
            "direction": str(res.get("direction", f"Apply the {pattern} pattern step by step.")),
        }
    except Exception:
        # Smart local hint combining curated hint + AST diagnosis of student's current code
        code_note = ""
        if current_code and current_code.strip():
            analysis = _analyze_python_ast(current_code, question.get("starter_code") or "")
            if analysis.get("syntax_error"):
                code_note = f"\n\nNote on your code: Fix syntax issue first ({analysis['syntax_error']})."
            elif analysis.get("nested_loops") and "O(n)" in question.get("time_complexity", ""):
                code_note = "\n\nNote on your code: You currently have nested loops (O(n^2)). Try eliminating the inner scan."
            elif analysis.get("is_stub"):
                code_note = "\n\nNote on your code: Start by replacing `pass` with variable initialization and a small dry-run."

        if user_question and user_question.strip():
            code_note += f"\n\nRegarding your question (\"{user_question.strip()}\"): Focus on {pattern} and trace the first example line by line."

        return {
            "hint": base_hint + code_note,
            "concept_reminder": concept,
            "direction": f"Pattern focus: {pattern} (Target time: {question.get('time_complexity', 'optimal')})",
        }


# ---------------------------------------------------------------------------
# 3. MCQ Evaluation
# ---------------------------------------------------------------------------

def _is_mcq_match(question: Dict[str, Any], selected_answer: str) -> bool:
    correct_opt = (question.get("correct_option") or "").strip()
    sel = selected_answer.strip()
    if not correct_opt:
        return False
    if sel.lower() == correct_opt.lower():
        return True
    # Match by option index ("0", "1", "2", "3") or letter ("A", "B", "C", "D")
    options = question.get("options") or []
    if sel.isdigit():
        idx = int(sel)
        if 0 <= idx < len(options) and options[idx].strip().lower() == correct_opt.lower():
            return True
    if len(sel) == 1 and sel.upper() in ("A", "B", "C", "D"):
        if correct_opt.upper().startswith(sel.upper() + ")"):
            return True
    return False


def evaluate_mcq(question: Dict[str, Any], selected_answer: str) -> Dict[str, Any]:
    is_correct = _is_mcq_match(question, selected_answer)
    correct_opt = question.get("correct_option", "")
    local_expl = question.get("solution_explanation") or f"The correct option is {correct_opt}."
    concept = question.get("concept_background") or ""

    try:
        options_text = "\n".join(question.get("options") or [])
        prompt = textwrap.dedent(f"""
            Explain this CS placement MCQ cleanly.
            Question: {question.get('description')}
            Options:\n{options_text}
            Correct Answer: {correct_opt}
            Student Selected: {selected_answer} ({'CORRECT' if is_correct else 'WRONG'})

            Respond ONLY with valid JSON:
            {{
              "is_correct": {str(is_correct).lower()},
              "explanation": "clear explanation of why the answer is right and why traps are wrong",
              "concept_reminder": "1-2 sentence takeaway"
            }}
        """).strip()
        raw = _safe_generate(prompt)
        res = _extract_json(raw)
        return {
            "is_correct": is_correct,
            "explanation": str(res.get("explanation", local_expl)),
            "concept_reminder": str(res.get("concept_reminder", concept)),
        }
    except Exception:
        return {
            "is_correct": is_correct,
            "explanation": local_expl,
            "concept_reminder": concept,
        }


# ---------------------------------------------------------------------------
# 4. Theory Evaluation
# ---------------------------------------------------------------------------

def evaluate_theory(question: Dict[str, Any], user_answer: str) -> Dict[str, Any]:
    keywords = question.get("expected_keywords") or []
    try:
        prompt = textwrap.dedent(f"""
            You are a placement interviewer grading a BTech CSE theory/puzzle answer (0-10).
            Question: {question.get('title')}
            Prompt: {question.get('description')}
            Expected key concepts: {', '.join(keywords)}
            Reference solution: {question.get('solution_explanation', '')}
            Student's Answer:\n{user_answer}

            Respond ONLY with valid JSON:
            {{
              "score": integer 0-10,
              "feedback": "2-3 sentence constructive feedback",
              "key_points_missed": ["missing concepts"],
              "good_points": ["concepts accurately explained"]
            }}
        """).strip()
        raw = _safe_generate(prompt)
        res = _extract_json(raw)
        return {
            "score": max(0, min(10, int(res.get("score", 0)))),
            "feedback": str(res.get("feedback", "")),
            "key_points_missed": [str(p) for p in res.get("key_points_missed", [])],
            "good_points": [str(p) for p in res.get("good_points", [])],
        }
    except Exception:
        ans_lower = user_answer.lower()
        hit = [kw for kw in keywords if kw.lower() in ans_lower]
        missed = [kw for kw in keywords if kw.lower() not in ans_lower]
        ratio = len(hit) / max(len(keywords), 1)
        word_bonus = 2 if len(user_answer.split()) >= 20 else (1 if len(user_answer.split()) >= 8 else 0)
        score = min(10, max(1 if user_answer.strip() else 0, round(ratio * 8) + word_bonus))

        feedback = (
            f"Good explanation! You covered {len(hit)}/{len(keywords)} key interview points."
            if score >= 7 else
            f"Partial answer ({len(hit)}/{len(keywords)} key concepts detected). Review the missed concepts and full explanation below."
        )
        return {
            "score": score,
            "feedback": feedback,
            "key_points_missed": [f"Mention/explain: {k}" for k in missed[:5]],
            "good_points": [f"Covered: {k}" for k in hit[:5]],
        }


# ---------------------------------------------------------------------------
# 5. Dynamic Fresh Question Generator (Gemini AI + Smart Offline Generator)
# ---------------------------------------------------------------------------

def _normalize_generated_question(raw_q: Dict[str, Any], idx: int) -> Dict[str, Any]:
    import random
    diff = str(raw_q.get("difficulty", "Medium"))
    if diff not in ("Easy", "Medium", "Hard"):
        diff = "Medium"
    qtype = str(raw_q.get("question_type", "theory"))
    if qtype not in ("coding", "mcq", "theory"):
        qtype = "theory"
    xp = 50 if diff == "Easy" else (200 if diff == "Hard" else 100)
    uid = f"gen_{int(time.time())}_{idx}_{random.randint(100, 999)}"
    return {
        "id": uid,
        "title": str(raw_q.get("title", f"Generated Practice Question #{idx + 1}")),
        "category": str(raw_q.get("category", "DSA")),
        "sub_category": str(raw_q.get("sub_category", "Practice")),
        "difficulty": diff,
        "question_type": qtype,
        "description": str(raw_q.get("description", "")),
        "companies": [str(c) for c in (raw_q.get("companies") or ["Amazon", "TCS"])],
        "concept_background": str(raw_q.get("concept_background", "")),
        "examples": raw_q.get("examples") or [],
        "constraints": [str(c) for c in (raw_q.get("constraints") or [])],
        "starter_code": raw_q.get("starter_code"),
        "test_cases": raw_q.get("test_cases") or [],
        "options": raw_q.get("options"),
        "correct_option": raw_q.get("correct_option"),
        "expected_keywords": [str(k) for k in (raw_q.get("expected_keywords") or [])],
        "hints": [str(h) for h in (raw_q.get("hints") or ["Break into subproblems.", "Check edge cases.", "Trace a small example."])][:3],
        "solution_code": str(raw_q.get("solution_code", "")),
        "solution_explanation": str(raw_q.get("solution_explanation", "")),
        "time_complexity": str(raw_q.get("time_complexity", "N/A")),
        "space_complexity": str(raw_q.get("space_complexity", "N/A")),
        "pattern": str(raw_q.get("pattern", "Problem Solving")),
        "tags": [str(t) for t in (raw_q.get("tags") or ["practice"])],
        "xp_reward": xp,
    }


def _offline_procedural_questions(category: str, difficulty: str, count: int) -> List[Dict[str, Any]]:
    """Generate fresh randomized coding/aptitude/SQL/language drills when Gemini API key isn't set."""
    import random
    rng = random.Random(int(time.time() * 1000))
    cat_choices = ["DSA", "Aptitude", "Python", "C/Java", "SQL", "Logic"] if category == "Mixed" else [category]
    results: List[Dict[str, Any]] = []

    for i in range(count):
        chosen_cat = cat_choices[i % len(cat_choices)]
        chosen_diff = difficulty if difficulty != "Mixed" else rng.choice(["Easy", "Medium"])

        if chosen_cat == "Aptitude":
            variant = i % 3
            if variant == 0:
                sp1 = rng.choice([45, 54, 72, 90])
                sp2 = rng.choice([36, 54, 72])
                l1 = rng.choice([120, 150, 180])
                l2 = rng.choice([180, 210, 220])
                rel_ms = (sp1 + sp2) * 5 / 18
                ans = round((l1 + l2) / rel_ms, 2)
                opts = [f"A) {ans} s", f"B) {round(ans + 3.5, 2)} s", f"C) {round(max(1, ans - 2.5), 2)} s", f"D) {round(ans * 1.5, 2)} s"]
                raw = {
                    "title": f"Relative Speed Drill ({l1}m & {l2}m Trains)",
                    "category": "Aptitude", "sub_category": "Time, Speed & Distance",
                    "difficulty": chosen_diff, "question_type": "mcq",
                    "companies": ["TCS", "Infosys", "Wipro"],
                    "concept_background": "Opposite-direction trains add speeds (`v1 + v2`); multiply km/h by `5/18` for m/s.",
                    "description": f"Two trains of lengths {l1}m and {l2}m run in opposite directions at {sp1} km/h and {sp2} km/h. How many seconds do they take to cross each other?",
                    "options": opts, "correct_option": opts[0],
                    "hints": ["Total distance = L1 + L2.", f"Relative speed = ({sp1} + {sp2}) * 5/18 m/s.", f"Time = ({l1 + l2}) / {rel_ms:.2f} = {ans}s."],
                    "solution_explanation": f"Distance = {l1 + l2}m, Relative speed = {rel_ms:.2f} m/s -> Time = {ans} s.",
                    "pattern": "Relative Speed", "tags": ["aptitude", "math"],
                }
            elif variant == 1:
                a_days = rng.choice([10, 12, 15])
                b_days = rng.choice([20, 30, 18])
                together = round((a_days * b_days) / (a_days + b_days), 2)
                opts = [f"A) {round(together + 2, 2)} days", f"B) {together} days", f"C) {round(together * 1.5, 2)} days", f"D) {a_days} days"]
                raw = {
                    "title": f"Time & Work Drill ({a_days}d & {b_days}d)",
                    "category": "Aptitude", "sub_category": "Time & Work",
                    "difficulty": chosen_diff, "question_type": "mcq",
                    "companies": ["TCS", "Accenture", "Capgemini"],
                    "concept_background": "Combined rate equals `1/A + 1/B`, so combined days = `(A * B) / (A + B)`.",
                    "description": f"A finishes a job in {a_days} days and B finishes it in {b_days} days. Working together, how many days will they take?",
                    "options": opts, "correct_option": opts[1],
                    "hints": ["Take LCM of both days as Total Work.", f"Daily combined rate = 1/{a_days} + 1/{b_days}.", f"Days = ({a_days}*{b_days})/({a_days}+{b_days}) = {together}."],
                    "solution_explanation": f"Combined time = `({a_days} * {b_days}) / ({a_days} + {b_days}) = {together}` days.",
                    "pattern": "Combined Rate", "tags": ["aptitude", "math"],
                }
            else:
                markup = rng.choice([20, 30, 50, 60])
                disc = rng.choice([10, 20, 25])
                net = round(markup - disc - (markup * disc) / 100, 2)
                opts = [f"A) {net}% profit", f"B) {markup - disc}% profit", f"C) {abs(net - 4)}% loss", f"D) {net + 5}% profit"]
                raw = {
                    "title": f"Successive Percentage Drill (+{markup}%, -{disc}%)",
                    "category": "Aptitude", "sub_category": "Percentages",
                    "difficulty": chosen_diff, "question_type": "mcq",
                    "companies": ["Infosys", "TCS", "Cognizant"],
                    "concept_background": "Successive change combines as `a + b + (a*b)/100` rather than naive addition.",
                    "description": f"A shopkeeper marks goods +{markup}% above cost and gives a {disc}% discount. Find net profit %.",
                    "options": opts, "correct_option": opts[0],
                    "hints": ["Start with Cost Price = 100.", f"Marked Price = {100 + markup}.", f"Selling Price = {100 + markup} * {(100 - disc)/100:.2f} = {100 + net}."],
                    "solution_explanation": f"Net change = `+{markup} - {disc} - ({markup}*{disc})/100 = {net}%`.",
                    "pattern": "Successive Percentage", "tags": ["aptitude", "math"],
                }
        elif chosen_cat in ("DSA", "Logic"):
            k_target = rng.choice([5, 7, 9, 10, 12])
            arr = [rng.randint(1, 8) for _ in range(5)]
            # Guarantee exact expected output
            raw = {
                "title": f"Window Sum Count >= {k_target} (Sliding Window Drill)",
                "category": chosen_cat, "sub_category": "Sliding Window",
                "difficulty": chosen_diff, "question_type": "coding",
                "companies": ["Amazon", "Flipkart", "Microsoft"],
                "concept_background": "Fixed-size sliding windows maintain a running sum in O(1) per slide by adding the entering element and subtracting the leaving element.",
                "description": f"Given integer array `nums` and window size `k`, count how many contiguous subarrays of size `k` have sum >= `{k_target}`.",
                "examples": [{"input": f"nums = {arr}, k = 2", "output": str(sum(1 for j in range(len(arr)-1) if arr[j]+arr[j+1] >= k_target))}],
                "constraints": ["1 <= k <= len(nums)"],
                "starter_code": f"def count_good_windows(nums: list[int], k: int) -> int:\n    # Count windows of size k with sum >= {k_target}\n    pass\n",
                "test_cases": [
                    {"input": {"nums": arr, "k": 2}, "expected": sum(1 for j in range(len(arr) - 1) if arr[j] + arr[j + 1] >= k_target)},
                    {"input": {"nums": [k_target, 0, k_target], "k": 2}, "expected": 2},
                ],
                "hints": [
                    "Compute the sum of the first k elements first.",
                    "Slide by adding nums[i] and subtracting nums[i - k].",
                    f"Increment count whenever window_sum >= {k_target}."
                ],
                "solution_code": (
                    "def count_good_windows(nums: list[int], k: int) -> int:\n"
                    "    if k > len(nums):\n"
                    "        return 0\n"
                    "    window_sum = sum(nums[:k])\n"
                    f"    count = 1 if window_sum >= {k_target} else 0\n"
                    "    for i in range(k, len(nums)):\n"
                    "        window_sum += nums[i] - nums[i - k]\n"
                    f"        if window_sum >= {k_target}:\n"
                    "            count += 1\n"
                    "    return count\n"
                ),
                "solution_explanation": f"Slide a fixed window of size `k` across `nums` in O(n), counting windows whose sum >= `{k_target}`.",
                "time_complexity": "O(n)", "space_complexity": "O(1)",
                "pattern": "Fixed Sliding Window", "tags": ["sliding-window", "arrays"],
            }
        elif chosen_cat == "SQL":
            min_orders = rng.choice([2, 3, 5])
            raw = {
                "title": f"Customers With >= {min_orders} Orders (SQL Drill)",
                "category": "SQL", "sub_category": "GROUP BY + HAVING",
                "difficulty": chosen_diff, "question_type": "coding",
                "companies": ["Amazon", "Oracle", "TCS"],
                "concept_background": "Use `GROUP BY customer_id` paired with `HAVING COUNT(*) >= N` to filter aggregated customer groups.",
                "description": f"From table `Orders(order_id, customer_id, amount)`, write a SQL query to return `customer_id`s who placed at least `{min_orders}` orders.",
                "starter_code": f"SELECT customer_id\nFROM Orders\nGROUP BY customer_id\nHAVING ...;\n",
                "hints": ["Group rows by customer_id.", "Use HAVING rather than WHERE for COUNT(*).", f"HAVING COUNT(*) >= {min_orders}."],
                "solution_code": f"SELECT customer_id\nFROM Orders\nGROUP BY customer_id\nHAVING COUNT(*) >= {min_orders};\n",
                "solution_explanation": f"Group by `customer_id` and apply `HAVING COUNT(*) >= {min_orders}`.",
                "time_complexity": "O(n)", "space_complexity": "O(n)",
                "pattern": "GROUP BY + HAVING", "tags": ["sql", "group-by", "having"],
            }
        elif chosen_cat == "C/Java":
            val = rng.choice([10, 15, 25])
            raw = {
                "title": f"C++ Static Variable Across Calls (Trace {val})",
                "category": "C/Java", "sub_category": "C/C++ Storage Classes",
                "difficulty": chosen_diff, "question_type": "mcq",
                "companies": ["TCS", "Infosys", "Cisco"],
                "concept_background": "A `static` local variable inside a C/C++ function is initialized ONCE and retains its value across function calls in Data/BSS segment.",
                "description": f"In C/C++, `int f() {{ static int x = {val}; return ++x; }}`. What does calling `f(); f();` print on the second call?",
                "options": [f"A) {val}", f"B) {val + 1}", f"C) {val + 2}", "D) Compile Error"],
                "correct_option": f"C) {val + 2}",
                "hints": ["Static locals persist between function calls.", f"1st call increments {val} -> {val + 1}.", f"2nd call increments {val + 1} -> {val + 2}."],
                "solution_explanation": f"1st call returns `{val + 1}`, and because `x` is `static`, 2nd call starts from `{val + 1}` and returns `{val + 2}`.",
                "pattern": "Static Storage Duration", "tags": ["c-cpp", "memory"],
            }
        else:
            raw = {
                "title": f"{chosen_cat} Deep-Dive Practice #{i + 1}",
                "category": chosen_cat, "sub_category": "Core Concepts",
                "difficulty": chosen_diff, "question_type": "theory",
                "companies": ["Amazon", "Microsoft", "Infosys"],
                "concept_background": f"Interviewers test fundamental mental models in {chosen_cat} by asking for concrete trade-offs and edge cases.",
                "description": f"Explain a real-world bottleneck or trade-off in {chosen_cat} (e.g., time vs space, indexing vs write speed, or synchronous vs asynchronous execution) and give a concrete example.",
                "expected_keywords": ["trade-off", "complexity", "memory", "latency", "example"],
                "hints": ["Pick a concrete scenario.", "Compare two approaches quantitatively.", "State when to choose each."],
                "solution_explanation": "Compare concrete latency/memory/maintainability trade-offs and justify when each approach wins.",
                "pattern": "Engineering Trade-offs", "tags": ["practice", chosen_cat.lower()],
            }

        results.append(_normalize_generated_question(raw, i))
    return results


def generate_fresh_questions(
    category: str = "Mixed",
    difficulty: str = "Mixed",
    count: int = 3,
    existing_titles: Optional[List[str]] = None,
) -> tuple[List[Dict[str, Any]], str]:
    """Generate fresh placement questions via Gemini AI, with procedural offline fallback."""
    avoid = ", ".join((existing_titles or [])[:25])
    try:
        prompt = textwrap.dedent(f"""
            Generate {count} brand-new, high-quality BTech CSE placement interview questions.
            Requested category: {category} (choose across DSA, Core CS, SQL, Python, C/Java, Logic, OOP, LLD, Aptitude, HR & Projects if Mixed)
            Requested difficulty: {difficulty} (Easy, Medium, or Hard)
            Do NOT repeat these existing titles: {avoid}

            Each question MUST have:
            - title, category, sub_category, difficulty, question_type ("coding", "mcq", or "theory")
            - companies (list of 2-4 real tech companies)
            - concept_background (2-3 educational sentences)
            - description (clear full prompt)
            - For coding: examples, constraints, starter_code (Python), solution_code, test_cases (only simple JSON inputs/expected if pure function)
            - For mcq: options (list of 4 strings prefixed "A) ", "B) ", "C) ", "D) "), correct_option (exact matching string)
            - For theory: expected_keywords (list of 5-7 key terms)
            - hints: exactly 3 progressive hint strings (gentle -> concept -> blueprint)
            - solution_explanation, time_complexity, space_complexity, pattern, tags

            Respond ONLY with valid JSON:
            {{ "questions": [ ... ] }}
        """).strip()

        raw = _safe_generate(prompt)
        parsed = _extract_json(raw)
        items = parsed.get("questions") or []
        if not items:
            raise ValueError("Empty questions array from Gemini")
        normalized = [_normalize_generated_question(item, idx) for idx, item in enumerate(items[:count])]
        return normalized, "gemini"
    except Exception:
        return _offline_procedural_questions(category, difficulty, count), "procedural"

