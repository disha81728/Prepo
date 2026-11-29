"""
question_bank.py - Complete curated question bank for BTech CSE Placement Prep (127 questions)
Covers all 4 placement stages: Aptitude, DSA/Coding, Core CS & Languages, Logic/Puzzles, OOP/LLD, HR & Projects.
"""

from __future__ import annotations

from typing import Any, Dict, List

from questions_core import CORE_CS_QUESTIONS
from questions_core_extra import EXTRA_CORE_QUESTIONS
from questions_dsa import DSA_LOGIC_QUESTIONS
from questions_dsa_extra import EXTRA_DSA_LOGIC_QUESTIONS

QUESTIONS: List[Dict[str, Any]] = (
    DSA_LOGIC_QUESTIONS
    + EXTRA_DSA_LOGIC_QUESTIONS
    + CORE_CS_QUESTIONS
    + EXTRA_CORE_QUESTIONS
)

# Ensure every question has safe defaults for optional fields
for _q in QUESTIONS:
    _q.setdefault("examples", [])
    _q.setdefault("constraints", [])
    _q.setdefault("starter_code", None)
    _q.setdefault("test_cases", [])
    _q.setdefault("options", None)
    _q.setdefault("correct_option", None)
    _q.setdefault("expected_keywords", [])
    _q.setdefault("companies", ["Amazon", "TCS"])
    _q.setdefault("concept_background", "")
    _q.setdefault("hints", [])
    _q.setdefault("solution_code", "")
    _q.setdefault("solution_explanation", "")
    _q.setdefault("time_complexity", "N/A")
    _q.setdefault("space_complexity", "N/A")
    _q.setdefault("pattern", _q.get("sub_category", "General"))
    _q.setdefault("tags", [])
    _q.setdefault("xp_reward", 50 if _q.get("difficulty") == "Easy" else (200 if _q.get("difficulty") == "Hard" else 100))

QUESTIONS_BY_ID: dict[str, dict] = {q["id"]: q for q in QUESTIONS}

QUESTIONS_BY_CATEGORY: dict[str, list[dict]] = {}
for _q in QUESTIONS:
    QUESTIONS_BY_CATEGORY.setdefault(_q["category"], []).append(_q)

QUESTIONS_BY_DIFFICULTY: dict[str, list[dict]] = {}
for _q in QUESTIONS:
    QUESTIONS_BY_DIFFICULTY.setdefault(_q["difficulty"], []).append(_q)


def get_question_by_id(question_id: str) -> dict | None:
    return QUESTIONS_BY_ID.get(question_id)


def get_questions_by_category(category: str) -> list[dict]:
    return QUESTIONS_BY_CATEGORY.get(category, [])


def get_all_question_ids() -> list[str]:
    return list(QUESTIONS_BY_ID.keys())
