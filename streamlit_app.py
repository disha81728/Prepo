"""
streamlit_app.py - PrepMaster Railway Dusk Station Edition for Streamlit Cloud
Reuses the core question bank, database, AI/local code evaluator, and scheduler helpers.
"""

from __future__ import annotations

import asyncio
import concurrent.futures
import html
import json
import os
import sys
import time
from contextlib import contextmanager
from pathlib import Path
from typing import Any, Coroutine, TypeVar

import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Prepo — BTech CSE Placement Console",
    page_icon="🚆",
    layout="wide",
    initial_sidebar_state="collapsed",
)


def _sync_streamlit_secrets() -> None:
    """Propagate optional Streamlit Cloud Secrets into os.environ before DB/AI init."""
    for key in ("DATABASE_URL", "POSTGRES_URL", "GEMINI_API_KEY", "TZ"):
        try:
            if key in st.secrets and not os.getenv(key):
                os.environ[key] = str(st.secrets[key])
        except Exception:
            pass


_sync_streamlit_secrets()

ROOT_DIR = Path(__file__).resolve().parent
BACKEND_DIR = ROOT_DIR / "backend"
if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

import database  # noqa: E402
import main as backend_main  # noqa: E402
import models  # noqa: E402
from question_bank import QUESTIONS_BY_CATEGORY  # noqa: E402

CATEGORIES = list(QUESTIONS_BY_CATEGORY.keys())

T = TypeVar("T")


def _run_async(coro: Coroutine[Any, Any, T]) -> T:
    """Execute backend FastAPI coroutine cleanly inside Streamlit's worker thread."""
    try:
        asyncio.get_running_loop()
    except RuntimeError:
        return asyncio.run(coro)
    with concurrent.futures.ThreadPoolExecutor(max_workers=1) as pool:
        return pool.submit(lambda: asyncio.run(coro)).result()


@contextmanager
def _db_session():
    database._ensure_initialized()
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()


def _inject_railway_theme() -> None:
    st.markdown(
        """
        <style>
          @import url('https://fonts.googleapis.com/css2?family=IBM+Plex+Serif:wght@400;500&family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500;600&display=swap');

          :root {
            --canvas: #13111c;
            --navy: #1b2132;
            --pine: #1f2b2e;
            --plum: #251823;
            --panel: #1c1a28;
            --console: #0b0b0f;
            --platform: #f7f7f8;
            --mist: #a1a0ab;
            --violet: #553f83;
            --lilac: #a78bfa;
            --green: #42946e;
            --peach: #eab38a;
            --track: #6b7280;
          }

          .stApp {
            background-color: var(--canvas);
            color: var(--platform);
            font-family: 'Inter', sans-serif;
          }

          header[data-testid="stHeader"] {
            background: rgba(19, 17, 28, 0.9);
            border-bottom: 1px solid rgba(255,255,255,0.08);
          }

          #MainMenu, footer { visibility: hidden; }

          .block-container {
            max-width: 1180px;
            padding-top: 1.5rem;
            padding-bottom: 3rem;
          }

          h1, h2, h3, .serif-title {
            font-family: 'IBM Plex Serif', Georgia, serif !important;
            font-weight: 500 !important;
            color: #f7f7f8 !important;
            letter-spacing: -0.025em;
          }

          .dusk-hero {
            background: radial-gradient(circle at 75% 15%, rgba(85, 63, 131, 0.35), transparent 55%),
                        linear-gradient(180deg, #1b2132 0%, #13111c 100%);
            border: 1px solid rgba(255,255,255,0.10);
            border-radius: 16px;
            padding: 28px 32px;
            margin-bottom: 18px;
          }

          .carriage-card {
            background: var(--panel);
            border: 1px solid rgba(255,255,255,0.10);
            border-radius: 14px;
            padding: 20px 22px;
            margin-bottom: 14px;
          }

          .carriage-navy { background: var(--navy); border-color: rgba(167,139,250,0.22); }
          .carriage-pine { background: var(--pine); border-color: rgba(66,148,110,0.28); }
          .carriage-plum { background: var(--plum); border-color: rgba(234,179,138,0.28); }

          .console-box {
            background: var(--console);
            background-image: radial-gradient(rgba(255,255,255,0.07) 1px, transparent 1px);
            background-size: 16px 16px;
            border: 1px solid rgba(255,255,255,0.12);
            border-radius: 10px;
            padding: 16px 18px;
            font-family: 'JetBrains Mono', monospace;
            font-size: 13px;
            color: #e4e4e7;
          }

          .split-flap-row {
            display: grid;
            grid-template-columns: repeat(5, minmax(0, 1fr));
            gap: 10px;
            margin: 14px 0 20px 0;
          }

          .split-flap-tile {
            background: var(--console);
            border: 1px solid rgba(255,255,255,0.12);
            border-radius: 6px;
            padding: 12px 14px;
          }

          .split-flap-label {
            font-family: 'JetBrains Mono', monospace;
            font-size: 10px;
            letter-spacing: 0.12em;
            color: var(--track);
            text-transform: uppercase;
          }

          .split-flap-val {
            font-family: 'JetBrains Mono', monospace;
            font-size: 24px;
            font-weight: 600;
            color: var(--platform);
            margin-top: 4px;
          }

          .pill {
            display: inline-block;
            padding: 2px 9px;
            border-radius: 4px;
            font-family: 'JetBrains Mono', monospace;
            font-size: 11px;
            border: 1px solid rgba(255,255,255,0.14);
            color: var(--mist);
            margin-right: 6px;
          }

          .pill-green { color: #7ae2b1; border-color: rgba(66,148,110,0.45); background: rgba(66,148,110,0.12); }
          .pill-peach { color: #eab38a; border-color: rgba(234,179,138,0.45); background: rgba(234,179,138,0.12); }
          .pill-lilac { color: #c4b5fd; border-color: rgba(167,139,250,0.45); background: rgba(85,63,131,0.25); }

          div.stButton > button[kind="primary"] {
            background-color: var(--violet);
            color: #ffffff;
            border: 1px solid rgba(167,139,250,0.35);
            border-radius: 8px;
          }

          div.stButton > button {
            border-radius: 8px;
          }

          textarea, input {
            font-family: 'JetBrains Mono', monospace !important;
          }

          @media (max-width: 768px) {
            .split-flap-row { grid-template-columns: repeat(2, minmax(0, 1fr)); }
          }
        </style>
        """,
        unsafe_allow_html=True,
    )


def _play_browser_buzzer() -> None:
    components.html(
        """
        <script>
          (function () {
            try {
              const Ctx = window.AudioContext || window.webkitAudioContext;
              if (!Ctx) return;
              const ctx = new Ctx();
              const notes = [880, 988, 1047];
              notes.forEach((freq, i) => {
                const osc = ctx.createOscillator();
                const gain = ctx.createGain();
                osc.type = 'triangle';
                osc.frequency.value = freq;
                gain.gain.setValueAtTime(0.08, ctx.currentTime + i * 0.18);
                gain.gain.exponentialRampToValueAtTime(0.001, ctx.currentTime + i * 0.18 + 0.16);
                osc.connect(gain);
                gain.connect(ctx.destination);
                osc.start(ctx.currentTime + i * 0.18);
                osc.stop(ctx.currentTime + i * 0.18 + 0.17);
              });
            } catch (e) {}
          })();
        </script>
        """,
        height=0,
    )


def _render_alarm_banner() -> None:
    status = _run_async(backend_main.reminder_status())
    if status.today_complete:
        return
    if status.should_ring_alarm:
        st.warning(
            f"Streak Alarm Active — Daily goal incomplete ({status.completed}/{status.daily_goal}). "
            f"Scheduled reminder was {status.reminder_time}. Complete your Daily 15 set to keep your streak alive!"
        )
        if not st.session_state.get("buzzer_played_once"):
            _play_browser_buzzer()
            st.session_state["buzzer_played_once"] = True
    elif status.should_notify:
        st.info(
            f"Daily Station Reminder ({status.reminder_time}) — Solved {status.completed}/{status.daily_goal} questions today."
        )


def _render_split_flap(progress: models.ProgressResponse, total_qbank: int) -> None:
    tiles = [
        ("STREAK", f"{progress.streak}d"),
        ("SOLVED", f"{progress.today_done}/{progress.today_total}"),
        ("XP SCORE", f"{progress.xp}"),
        ("ACCURACY", f"{progress.accuracy:.0f}%"),
        ("Q-BANK", f"{total_qbank}"),
    ]
    cards = "".join(
        f'<div class="split-flap-tile"><div class="split-flap-label">{lbl}</div>'
        f'<div class="split-flap-val">{html.escape(val)}</div></div>'
        for lbl, val in tiles
    )
    st.markdown(f'<div class="split-flap-row">{cards}</div>', unsafe_allow_html=True)


def _format_status_pill(status: str) -> str:
    if status == "solved":
        return '<span class="pill pill-green">SOLVED</span>'
    if status == "wrong":
        return '<span class="pill pill-peach">RETRY</span>'
    return '<span class="pill">PENDING</span>'


def _render_question_solver(q: models.QuestionResponse, prefix: str = "daily") -> None:
    with _db_session() as db:
        raw_q = backend_main._lookup_question(q.id, db) or q.model_dump()

    st.markdown(
        f"""
        <div class="carriage-card carriage-navy">
          <div style="margin-bottom:8px;">
            <span class="pill pill-lilac">{html.escape(q.category)}</span>
            <span class="pill">{html.escape(q.difficulty)}</span>
            <span class="pill">{html.escape(q.question_type.upper())}</span>
            {_format_status_pill(q.status)}
            <span class="pill">+{q.xp_reward} XP</span>
          </div>
          <h3 style="margin:6px 0 8px 0;">{html.escape(q.title)}</h3>
          <div style="color:#d4d4d8;font-size:15px;line-height:1.65;">{html.escape(q.description)}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    if q.companies:
        st.caption("Asked at: " + " · ".join(q.companies))

    if q.examples:
        with st.expander("Examples & Constraints", expanded=True):
            for idx, ex in enumerate(q.examples, 1):
                st.code(json.dumps(ex, indent=2), language="json")
            if q.constraints:
                for c in q.constraints:
                    st.markdown(f"- `{c}`")

    if q.concept_background:
        with st.expander("Concept Background (Theory Card)", expanded=False):
            st.markdown(q.concept_background)
            if q.pattern:
                st.caption(f"Core pattern: `{q.pattern}` | Time: `{q.time_complexity}` | Space: `{q.space_complexity}`")

    hint_key = f"{prefix}_hints_{q.id}"
    start_key = f"{prefix}_start_{q.id}"
    if start_key not in st.session_state:
        st.session_state[start_key] = time.time()
    hints_used = st.session_state.get(hint_key, 0)

    current_code = ""
    if q.question_type == "coding":
        lang = "sql" if q.category.upper() == "SQL" else "python"
        editor_key = f"{prefix}_code_{q.id}"
        default_code = q.starter_code or ("SELECT * FROM table_name;" if lang == "sql" else "def solve():\n    pass\n")
        current_code = st.text_area(
            f"Solution Editor ({lang.upper()})",
            value=st.session_state.get(editor_key, default_code),
            height=240,
            key=editor_key,
        )
        c1, c2 = st.columns([1, 1])
        if c1.button("Run Tests", key=f"{prefix}_run_{q.id}"):
            with _db_session() as db:
                res = _run_async(
                    backend_main.run_code(
                        models.RunCodeRequest(question_id=q.id, code=current_code, language=lang),
                        db=db,
                    )
                )
            st.session_state[f"{prefix}_run_out_{q.id}"] = res

        if c2.button("Submit & Diagnose", type="primary", key=f"{prefix}_sub_{q.id}"):
            elapsed = max(1, int(time.time() - st.session_state[start_key]))
            with _db_session() as db:
                res = _run_async(
                    backend_main.submit_code(
                        models.CodeSubmission(
                            question_id=q.id,
                            code=current_code,
                            language=lang,
                            time_taken_seconds=elapsed,
                            hints_used=hints_used,
                        ),
                        db=db,
                    )
                )
            st.session_state[f"{prefix}_eval_{q.id}"] = res

        if f"{prefix}_run_out_{q.id}" in st.session_state:
            r = st.session_state[f"{prefix}_run_out_{q.id}"]
            (st.success if r.passed else st.warning)(r.output)

        if f"{prefix}_eval_{q.id}" in st.session_state:
            ev = st.session_state[f"{prefix}_eval_{q.id}"]
            if ev.is_correct:
                st.success(f"Passed! Score: {ev.score}/100 (+{ev.xp_earned} XP) — {ev.feedback}")
            else:
                st.error(f"Needs Work — Score: {ev.score}/100 — {ev.feedback}")
            col_a, col_b = st.columns(2)
            with col_a:
                st.markdown("**What You Did Right**")
                for item in ev.what_you_did_right or ["Submission compiled cleanly."]:
                    st.markdown(f"- {item}")
            with col_b:
                st.markdown("**What Went Wrong / Suggestions**")
                for item in (ev.what_went_wrong or ev.suggestions or ["Check edge cases and complexity."]):
                    st.markdown(f"- {item}")

    elif q.question_type == "mcq":
        options = q.options or []
        choice = st.radio(
            "Select the right option",
            options,
            key=f"{prefix}_mcq_{q.id}",
        )
        if st.button("Submit Answer", type="primary", key=f"{prefix}_submcq_{q.id}") and choice:
            elapsed = max(1, int(time.time() - st.session_state[start_key]))
            with _db_session() as db:
                ev = _run_async(
                    backend_main.submit_mcq(
                        models.MCQSubmission(
                            question_id=q.id,
                            selected_answer=choice,
                            time_taken_seconds=elapsed,
                            hints_used=hints_used,
                        ),
                        db=db,
                    )
                )
            st.session_state[f"{prefix}_mcq_eval_{q.id}"] = ev

        if f"{prefix}_mcq_eval_{q.id}" in st.session_state:
            ev = st.session_state[f"{prefix}_mcq_eval_{q.id}"]
            if ev.is_correct:
                st.success(f"Correct! (+{ev.xp_earned} XP) — Answer: {ev.correct_answer}")
            else:
                st.error(f"Incorrect. Correct answer: {ev.correct_answer}")
            if ev.explanation:
                st.info(ev.explanation)

    else:
        ans = st.text_area(
            "Write your concise interview explanation",
            height=180,
            key=f"{prefix}_theory_{q.id}",
            placeholder="Explain core intuition, trade-offs, complexity, and real examples...",
        )
        if st.button("Submit & Score Explanation", type="primary", key=f"{prefix}_subth_{q.id}"):
            elapsed = max(1, int(time.time() - st.session_state[start_key]))
            with _db_session() as db:
                ev = _run_async(
                    backend_main.submit_theory(
                        models.TheorySubmission(
                            question_id=q.id,
                            user_answer=ans,
                            time_taken_seconds=elapsed,
                            hints_used=hints_used,
                        ),
                        db=db,
                    )
                )
            st.session_state[f"{prefix}_th_eval_{q.id}"] = ev

        if f"{prefix}_th_eval_{q.id}" in st.session_state:
            ev = st.session_state[f"{prefix}_th_eval_{q.id}"]
            (st.success if ev.is_correct else st.warning)(
                f"Score: {ev.score}/10 (+{ev.xp_earned} XP) — {ev.feedback}"
            )
            if ev.good_points:
                st.markdown("**Covered well:** " + ", ".join(ev.good_points))
            if ev.key_points_missed:
                st.markdown("**Key points missed:** " + ", ".join(ev.key_points_missed))

    st.markdown("---")
    h1, h2 = st.columns([2, 1])
    ask_ai = h1.text_input(
        "Ask the AI Mentor for a nudge without spoiling the full solution",
        key=f"{prefix}_ask_{q.id}",
        placeholder="e.g., Should I use a hash map or sliding window here?",
    )
    lvl = h2.selectbox("Hint Level", [1, 2, 3], format_func=lambda x: f"Level {x}", key=f"{prefix}_hlvl_{q.id}")
    if st.button("Get AI / Rule-Based Hint", key=f"{prefix}_hintbtn_{q.id}"):
        st.session_state[hint_key] = max(hints_used, lvl)
        with _db_session() as db:
            hres = _run_async(
                backend_main.get_hint(
                    models.HintRequest(
                        question_id=q.id,
                        hint_level=lvl,
                        current_code=current_code,
                        user_question=ask_ai,
                    ),
                    db=db,
                )
            )
        st.session_state[f"{prefix}_hres_{q.id}"] = hres

    if f"{prefix}_hres_{q.id}" in st.session_state:
        hres = st.session_state[f"{prefix}_hres_{q.id}"]
        st.info(f"**Hint:** {hres.hint}\n\n**Next Direction:** {hres.direction}")

    with st.expander("View Reference Solution & Explanation"):
        if raw_q.get("solution_code"):
            sol_lang = "sql" if q.category.upper() == "SQL" else "python"
            st.code(raw_q["solution_code"], language=sol_lang)
        if raw_q.get("solution_explanation"):
            st.markdown(raw_q["solution_explanation"])
        if raw_q.get("correct_option"):
            st.markdown(f"**Correct Option:** `{raw_q['correct_option']}`")


def _render_station_page(progress: models.ProgressResponse, daily: models.DailyQuestionsResponse, all_qs: list) -> None:
    st.markdown(
        f"""
        <div class="dusk-hero">
          <div class="pill pill-lilac">PREPO STATION · DUSK DISPATCH</div>
          <h1 style="margin:10px 0 8px 0;">Crack placements, 15 problems a day.</h1>
          <p style="color:#a1a0ab;max-width:740px;font-size:16px;line-height:1.6;">
            Curated BTech CSE placement console with live Python & SQL evaluation, progressive 3-level hints,
            concept theory cards, timed mock interviews, and spaced-repetition mistake tracking.
          </p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    _render_split_flap(progress, len(all_qs))

    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown(
            f"""
            <div class="carriage-card carriage-navy">
              <div class="pill pill-lilac">CARRIAGE 01 · DAILY MIX</div>
              <h3 style="margin-top:8px;">Daily 15 Express</h3>
              <p style="color:#a1a0ab;font-size:14px;">
                Today's progress: <b>{daily.completed}/{daily.total}</b> solved · Adaptive mode:
                <b>{html.escape(daily.recommended_difficulty)}</b>
              </p>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with c2:
        st.markdown(
            f"""
            <div class="carriage-card carriage-pine">
              <div class="pill pill-green">CARRIAGE 02 · DIAGNOSTICS</div>
              <h3 style="margin-top:8px;">Level {progress.level}: {html.escape(progress.level_name)}</h3>
              <p style="color:#a1a0ab;font-size:14px;">
                XP: <b>{progress.xp}</b> · Next level in <b>{progress.xp_to_next_level} XP</b> ·
                Longest streak: <b>{progress.longest_streak}d</b>
              </p>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with c3:
        weak = ", ".join(progress.weak_areas) if progress.weak_areas else "Balanced across topics"
        st.markdown(
            f"""
            <div class="carriage-card carriage-plum">
              <div class="pill pill-peach">CARRIAGE 03 · FOCUS RADAR</div>
              <h3 style="margin-top:8px;">Weak-Area Radar</h3>
              <p style="color:#a1a0ab;font-size:14px;">{html.escape(weak)}</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.subheader("Today's 15-Question Manifest")
    for idx, q in enumerate(daily.questions, 1):
        st.markdown(
            f"**{idx}. {q.title}** — `{q.category}` · `{q.difficulty}` · `{q.question_type.upper()}` · **{q.status.upper()}**"
        )


def _render_daily_and_bank_page(daily: models.DailyQuestionsResponse, all_qs: list) -> None:
    st.markdown("## Daily 15 & Complete 127-Question Bank")
    mode = st.radio(
        "Deck",
        ["Today's Daily 15", "Browse Full Question Bank"],
        horizontal=True,
    )

    if mode == "Today's Daily 15":
        st.caption(
            f"Completed {daily.completed}/{daily.total} today · Score {daily.score:.0f}% · "
            f"Recommended difficulty: {daily.recommended_difficulty}"
        )
        col_gen1, col_gen2, col_gen3 = st.columns([2, 2, 1])
        gen_cat = col_gen1.selectbox("Generate Extra Topic", ["Mixed", *CATEGORIES], key="gen_cat")
        gen_diff = col_gen2.selectbox("Difficulty", ["Mixed", "Easy", "Medium", "Hard"], key="gen_diff")
        if col_gen3.button("Add +3 Drills"):
            with _db_session() as db:
                gres = _run_async(
                    backend_main.generate_questions(
                        models.GenerateQuestionsRequest(
                            category=gen_cat, difficulty=gen_diff, count=3, add_to_today=True
                        ),
                        db=db,
                    )
                )
            st.success(gres.message)
            st.rerun()

        pool = daily.questions
    else:
        f1, f2, f3 = st.columns(3)
        cat = f1.selectbox("Category", ["All", *CATEGORIES], key="bank_cat")
        diff = f2.selectbox("Difficulty", ["All", "Easy", "Medium", "Hard"], key="bank_diff")
        search = f3.text_input("Search title or description", key="bank_search").strip().lower()
        pool = [
            q for q in all_qs
            if (cat == "All" or q.category.lower() == cat.lower())
            and (diff == "All" or q.difficulty.lower() == diff.lower())
            and (not search or search in q.title.lower() or search in q.description.lower())
        ]
        st.caption(f"Showing {len(pool)} matching questions out of {len(all_qs)}")

    if not pool:
        st.info("No questions match the current filters.")
        return

    labels = [f"[{q.status.upper()}] {q.title} ({q.category} · {q.difficulty})" for q in pool]
    selected_idx = st.selectbox("Select Question to Solve", range(len(pool)), format_func=lambda i: labels[i])
    _render_question_solver(pool[selected_idx], prefix="solve")


def _render_mock_page() -> None:
    st.markdown("## Mock Interview Round")
    st.caption("Timed placement simulation with mixed categories and zero hints until completion.")

    c1, c2, c3, c4 = st.columns(4)
    diff = c1.selectbox("Difficulty", ["Mixed", "Easy", "Medium", "Hard"], key="mock_diff")
    cat = c2.selectbox("Category", ["All", *CATEGORIES], key="mock_cat")
    count = c3.slider("Questions", 5, 15, 8, key="mock_cnt")
    if c4.button("Start / Reset Mock Round", type="primary"):
        with _db_session() as db:
            mock = _run_async(
                backend_main.get_mock_questions(difficulty=diff, category=cat, count=count, db=db)
            )
        st.session_state["mock_set"] = mock.questions
        st.session_state["mock_started_at"] = time.time()

    mock_qs = st.session_state.get("mock_set", [])
    if not mock_qs:
        st.info("Click **Start / Reset Mock Round** above to generate a timed interview deck.")
        return

    elapsed_min = int((time.time() - st.session_state.get("mock_started_at", time.time())) // 60)
    st.markdown(f'<div class="console-box">MOCK TELEMETRY · Questions: {len(mock_qs)} · Elapsed: {elapsed_min}m / 45m</div>', unsafe_allow_html=True)
    idx = st.selectbox(
        "Mock Question",
        range(len(mock_qs)),
        format_func=lambda i: f"Q{i + 1}. {mock_qs[i].title} ({mock_qs[i].category})",
    )
    _render_question_solver(mock_qs[idx], prefix="mock")


def _render_journal_page() -> None:
    st.markdown("## Mistake Journal (Spaced Repetition)")
    st.caption("Wrong attempts are logged automatically for 1 → 3 → 7 → 14 → 30 day review cycles.")

    with _db_session() as db:
        entries = _run_async(backend_main.get_mistakes(db=db))

    if not entries:
        st.success("Your Mistake Journal is clear! Wrong answers during Daily 15 or Mock rounds appear here.")
        return

    for e in entries:
        with st.container():
            st.markdown(
                f"""
                <div class="carriage-card carriage-plum">
                  <span class="pill pill-peach">{html.escape(e.category)}</span>
                  <span class="pill">Next Review: {e.next_review_date}</span>
                  <span class="pill">Reviews: {e.review_count}</span>
                  <h4 style="margin:8px 0 4px 0;">{html.escape(e.question_title)}</h4>
                  <div style="color:#a1a0ab;font-size:13px;">Pattern: {html.escape(e.pattern or 'General')}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )
            notes = st.text_input("Personal revision note", value=e.notes or "", key=f"note_{e.id}")
            b1, b2, b3 = st.columns([1, 1, 2])
            if b1.button("Save Note", key=f"savenote_{e.id}"):
                with _db_session() as db:
                    _run_async(backend_main.update_mistake(e.id, models.MistakeUpdateRequest(notes=notes, mark_reviewed=False), db=db))
                st.rerun()
            if b2.button("Mark Reviewed", type="primary", key=f"rev_{e.id}"):
                with _db_session() as db:
                    _run_async(backend_main.update_mistake(e.id, models.MistakeUpdateRequest(notes=notes, mark_reviewed=True), db=db))
                st.rerun()
            if b3.button("Remove", key=f"del_{e.id}"):
                with _db_session() as db:
                    _run_async(backend_main.delete_mistake(e.id, db=db))
                st.rerun()


def _render_analytics_page(progress: models.ProgressResponse, total_qbank: int) -> None:
    st.markdown("## Progress, Weekly Report & Concept Web")
    _render_split_flap(progress, total_qbank)

    with _db_session() as db:
        weekly = _run_async(backend_main.get_weekly_report(db=db))
        concepts = _run_async(backend_main.get_concepts(db=db))

    c1, c2 = st.columns(2)
    with c1:
        st.subheader("Weekly Report")
        st.markdown(
            f"""
            <div class="console-box">
              Window: {weekly.week_start} -> {weekly.week_end}<br/>
              Solved This Week: {weekly.total_questions_solved}<br/>
              Average Score: {weekly.average_score}%<br/>
              XP Earned: {weekly.xp_earned_this_week}<br/>
              Strongest Category: {html.escape(weekly.best_category)}<br/>
              Focus Next: {html.escape(weekly.worst_category)}
            </div>
            """,
            unsafe_allow_html=True,
        )
    with c2:
        st.subheader("Category Accuracy")
        if progress.category_breakdown:
            for item in progress.category_breakdown:
                pct = min(100, max(0, int(round(item.accuracy))))
                st.progress(pct, text=f"{item.category}: {item.correct}/{item.total} ({item.accuracy}%)")
        else:
            st.info("Solve your first questions to populate category analytics.")

    st.subheader("Concept Mastery Nodes")
    cols = st.columns(4)
    for idx, node in enumerate(concepts.nodes):
        pct = int(node.mastery * 100)
        cols[idx % 4].metric(node.label, f"{pct}%", node.category)


def _render_settings_page() -> None:
    st.markdown("## Station Settings & Data")
    with _db_session() as db:
        s = _run_async(backend_main.get_settings(db=db))

    r_time = st.text_input("Daily Reminder Time (HH:MM, 24h)", value=s.reminder_time)
    goal = st.slider("Daily Question Goal", 5, 20, int(s.daily_goal))
    alarm_on = st.checkbox("Enable Missed-Day Streak Alarm", value=s.alarm_enabled)
    sound_on = st.checkbox("Enable Browser Audio Buzzer", value=s.sound_enabled)
    api_key = st.text_input("Google Gemini API Key (optional — rule-based grading works offline)", value=s.gemini_api_key or "", type="password")

    c1, c2, c3 = st.columns(3)
    if c1.button("Save Settings", type="primary"):
        try:
            payload = models.SettingsModel(
                reminder_time=r_time.strip(),
                alarm_enabled=alarm_on,
                sound_enabled=sound_on,
                daily_goal=goal,
                gemini_api_key=api_key,
            )
            with _db_session() as db:
                _run_async(backend_main.update_settings(payload, db=db))
            st.success("Settings saved.")
        except Exception as exc:
            st.error(f"Invalid settings: {exc}")

    if c2.button("Test Gemini Connection"):
        res = _run_async(backend_main.test_ai(models.TestAIRequest(api_key=api_key)))
        (st.success if res.get("ok") else st.warning)(res.get("message", "Done"))

    if c3.button("Test Browser Buzzer"):
        _play_browser_buzzer()
        st.info("Triggered browser audio buzzer.")

    with _db_session() as db:
        export_data = _run_async(backend_main.export_progress(db=db))
    st.download_button(
        "Download Progress JSON Backup",
        data=json.dumps(export_data, indent=2),
        file_name="prepo-progress-backup.json",
        mime="application/json",
    )


def main() -> None:
    database._ensure_initialized()
    _inject_railway_theme()
    _render_alarm_banner()

    nav = st.radio(
        "Station Navigation",
        ["Station", "Daily 15", "Mock Round", "Mistake Journal", "Analytics", "Settings"],
        horizontal=True,
        label_visibility="collapsed",
    )

    with _db_session() as db:
        progress = _run_async(backend_main.get_progress(db=db))
        daily = _run_async(backend_main.get_daily_questions(db=db))
        all_qs = _run_async(backend_main.list_questions(category=None, difficulty=None, company=None, search=None, db=db))

    if nav == "Station":
        _render_station_page(progress, daily, all_qs)
    elif nav == "Daily 15":
        _render_daily_and_bank_page(daily, all_qs)
    elif nav == "Mock Round":
        _render_mock_page()
    elif nav == "Mistake Journal":
        _render_journal_page()
    elif nav == "Analytics":
        _render_analytics_page(progress, len(all_qs))
    else:
        _render_settings_page()


if __name__ == "__main__":
    main()
