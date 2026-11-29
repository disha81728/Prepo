"""
main.py - FastAPI application for PrepMaster BTech CSE Placement Prep App
"""

from __future__ import annotations

import json
import os
import random
import sys
from datetime import date, datetime, timedelta
from pathlib import Path
from typing import Any, Dict, List, Optional

from dotenv import load_dotenv
from fastapi import APIRouter, Depends, FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from sqlalchemy import text
from sqlalchemy.orm import Session

_BACKEND_DIR = Path(__file__).resolve().parent
if str(_BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(_BACKEND_DIR))

load_dotenv(_BACKEND_DIR / ".env")
load_dotenv()

import ai_agent
import scheduler
from database import (
    CustomQuestion,
    DailySession,
    MistakeEntry,
    QuestionAttempt,
    Settings,
    User,
    create_all_tables,
    get_db,
    init_default_data,
)
from models import (
    AddMistakeRequest,
    CategoryBreakdown,
    CodeEvaluationResponse,
    CodeSubmission,
    ConceptEdge,
    ConceptNode,
    ConceptWebResponse,
    DailyQuestionsResponse,
    DailyReportItem,
    DailyScorePoint,
    GenerateQuestionsRequest,
    GenerateQuestionsResponse,
    HealthResponse,
    HeatmapEntry,
    HintRequest,
    HintResponse,
    MCQEvaluationResponse,
    MCQSubmission,
    MarkCompleteRequest,
    MarkCompleteResponse,
    MistakeJournalEntry,
    MistakeUpdateRequest,
    MockQuestionsResponse,
    ProgressResponse,
    QuestionResponse,
    RecentActivityItem,
    ReminderStatusResponse,
    ResetRequest,
    RunCodeRequest,
    RunCodeResponse,
    SettingsModel,
    StartSessionResponse,
    StreakResponse,
    TestAIRequest,
    TheoryEvaluationResponse,
    TheorySubmission,
    TodayCategoryStatus,
    WeeklyBarItem,
    WeeklyReport,
    XPUpdateRequest,
    XPUpdateResponse,
)
from question_bank import QUESTIONS, QUESTIONS_BY_CATEGORY, get_question_by_id

app = FastAPI(
    title="PrepMaster API",
    description="Backend for BTech CSE Placement Preparation App",
    version="1.1.0",
)

api = APIRouter()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.on_event("startup")
async def on_startup():
    create_all_tables()
    init_default_data()
    if not (os.getenv("VERCEL") or os.getenv("VERCEL_ENV")):
        scheduler.start_scheduler()


@app.on_event("shutdown")
async def on_shutdown():
    scheduler.stop_scheduler()


# ---------------------------------------------------------------------------
# XP / Level Helpers
# ---------------------------------------------------------------------------

XP_TABLE = {
    ("Easy", True, False): 50,
    ("Easy", True, True): 25,
    ("Medium", True, False): 100,
    ("Medium", True, True): 60,
    ("Hard", True, False): 200,
    ("Hard", True, True): 120,
}

LEVEL_THRESHOLDS = [
    (0, 500, 1, "Beginner"),
    (500, 1500, 2, "Coder"),
    (1500, 3500, 3, "Developer"),
    (3500, 7000, 4, "Engineer"),
    (7000, 10000, 5, "Placement-Ready"),
]


def xp_for_question(difficulty: str, is_correct: bool, hints_used: int) -> int:
    if not is_correct:
        return 0
    return XP_TABLE.get((difficulty, True, hints_used > 0), 50)


def level_from_xp(xp: int) -> tuple[int, str, int, int, int]:
    """Returns (level, name, xp_to_next, min_xp, max_xp)."""
    lvl, name, min_x, max_x = 1, "Beginner", 0, 500
    for mn, mx, l_num, l_name in LEVEL_THRESHOLDS:
        if xp >= mn:
            lvl, name, min_x, max_x = l_num, l_name, mn, mx
    xp_to_next = max(0, max_x - xp) if lvl < 5 else 0
    return lvl, name, xp_to_next, min_x, max_x


def _update_user_xp(db: Session, earned_xp: int) -> tuple[int, int, int, str, bool]:
    user = db.query(User).filter(User.id == 1).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    old_level = user.level
    user.xp += earned_xp
    new_level, level_name, _, _, _ = level_from_xp(user.xp)
    user.level = new_level
    db.commit()
    db.refresh(user)
    return old_level, new_level, user.xp, level_name, new_level > old_level


# ---------------------------------------------------------------------------
# Adaptive Difficulty & Daily Session Helpers
# ---------------------------------------------------------------------------

DAILY_MIX = [
    ("DSA", 3),
    ("Core CS", 2),
    ("SQL", 2),
    ("Python", 1),
    ("C/Java", 1),
    ("Logic", 2),
    ("OOP", 1),
    ("LLD", 1),
    ("Aptitude", 1),
    ("HR & Projects", 1),
]


def _lookup_question(question_id: str, db: Session) -> Optional[dict]:
    q = get_question_by_id(question_id)
    if q:
        return q
    custom = db.query(CustomQuestion).filter(CustomQuestion.id == question_id).first()
    return custom.data if custom else None


def _all_questions_with_custom(db: Session) -> list[dict]:
    custom_rows = db.query(CustomQuestion).order_by(CustomQuestion.created_at.desc()).all()
    return [r.data for r in custom_rows] + list(QUESTIONS)


def _get_adaptive_preference(db: Session) -> str:
    """Auto-adapt difficulty based on recent 15 attempts accuracy."""
    recent = (
        db.query(QuestionAttempt)
        .order_by(QuestionAttempt.created_at.desc())
        .limit(15)
        .all()
    )
    if len(recent) < 5:
        return "Balanced"
    acc = sum(1 for a in recent if a.is_correct) / len(recent)
    if acc >= 0.80:
        return "Challenging (Medium/Hard)"
    if acc <= 0.45:
        return "Foundation (Easy/Medium)"
    return "Balanced"


def _get_recent_question_ids(db: Session, days: int = 7) -> set[str]:
    cutoff = date.today() - timedelta(days=days)
    sessions = db.query(DailySession).filter(DailySession.date >= cutoff).all()
    seen: set[str] = set()
    for s in sessions:
        seen.update(s.questions_assigned_list)
    return seen


def _get_review_question_ids(db: Session) -> list[str]:
    today = date.today()
    entries = db.query(MistakeEntry).filter(MistakeEntry.next_review_date <= today).all()
    return [e.question_id for e in entries]


def _select_daily_questions(db: Session, target_date: date, goal_count: int = 15) -> list[dict]:
    seed = int(target_date.strftime("%Y%m%d"))
    rng = random.Random(seed)
    recently_used = _get_recent_question_ids(db)
    review_ids = _get_review_question_ids(db)
    pref = _get_adaptive_preference(db)

    def _prioritize(pool: list[dict]) -> list[dict]:
        fresh = [q for q in pool if q["id"] not in recently_used]
        stale = [q for q in pool if q["id"] in recently_used]
        rng.shuffle(fresh)
        rng.shuffle(stale)
        combined = fresh + stale
        if pref.startswith("Challenging"):
            combined.sort(key=lambda q: 0 if q["difficulty"] in ("Medium", "Hard") else 1)
        elif pref.startswith("Foundation"):
            combined.sort(key=lambda q: 0 if q["difficulty"] in ("Easy", "Medium") else 1)
        return combined

    selected: list[dict] = []
    seen_ids: set[str] = set()

    # Include up to 2 due spaced-repetition review questions first
    for rid in review_ids[:2]:
        q = _lookup_question(rid, db)
        if q and q["id"] not in seen_ids:
            selected.append(q)
            seen_ids.add(q["id"])

    for category, count in DAILY_MIX:
        if len(selected) >= goal_count:
            break
        pool = _prioritize(QUESTIONS_BY_CATEGORY.get(category, []))
        added = 0
        for q in pool:
            if q["id"] not in seen_ids:
                selected.append(q)
                seen_ids.add(q["id"])
                added += 1
                if added >= count or len(selected) >= goal_count:
                    break

    # Top up if daily_goal > 15
    if len(selected) < goal_count:
        all_pool = _prioritize(list(QUESTIONS))
        for q in all_pool:
            if q["id"] not in seen_ids:
                selected.append(q)
                seen_ids.add(q["id"])
                if len(selected) >= goal_count:
                    break

    return selected[:goal_count]


def _get_or_create_session(db: Session, target_date: Optional[date] = None) -> DailySession:
    if target_date is None:
        target_date = date.today()
    session = db.query(DailySession).filter(DailySession.date == target_date).first()
    if session:
        return session

    settings = db.query(Settings).filter(Settings.id == 1).first()
    goal = settings.daily_goal if settings else 15
    questions = _select_daily_questions(db, target_date, goal_count=goal)
    new_session = DailySession(
        date=target_date,
        questions_assigned=json.dumps([q["id"] for q in questions]),
        questions_completed=json.dumps([]),
        score=0.0,
        time_spent_minutes=0.0,
        is_complete=False,
    )
    db.add(new_session)
    db.commit()
    db.refresh(new_session)
    return new_session


def _update_streak(db: Session) -> None:
    user = db.query(User).filter(User.id == 1).first()
    if not user:
        return
    today = date.today()
    yesterday = today - timedelta(days=1)
    if user.last_active == today:
        return
    if user.last_active == yesterday:
        user.streak += 1
    else:
        user.streak = 1
    user.last_active = today
    user.total_days_active += 1
    db.commit()


def _format_duration(seconds: int) -> str:
    if seconds <= 0:
        return ""
    m, s = divmod(seconds, 60)
    return f"{m}m {s}s" if m else f"{s}s"


def _enrich_question(q: dict, db: Session, session_date: Optional[date] = None, mask_mcq: bool = True) -> dict:
    item = dict(q)
    if mask_mcq and item.get("question_type") == "mcq":
        item.pop("correct_option", None)

    query = db.query(QuestionAttempt).filter(QuestionAttempt.question_id == q["id"])
    if session_date:
        query = query.filter(QuestionAttempt.session_date == session_date)
    latest = query.order_by(QuestionAttempt.created_at.desc()).first()

    if latest:
        item["status"] = "solved" if latest.is_correct else "wrong"
        item["time_taken"] = _format_duration(latest.time_taken_seconds)
    else:
        item["status"] = "not-started"
        item["time_taken"] = None
    return item


def _record_session_completion(
    db: Session,
    question: dict,
    is_correct: bool,
    time_taken_seconds: int,
    mistake_notes: str = "",
) -> None:
    """Update DailySession completion & score, and auto-log wrong attempts to Mistake Journal."""
    today = date.today()
    session = _get_or_create_session(db, today)
    qid = question["id"]

    if qid in session.questions_assigned_list:
        completed = session.questions_completed_list
        if is_correct and qid not in completed:
            completed.append(qid)
            session.questions_completed_list = completed
        elif not is_correct and qid not in completed:
            # Count attempted in session tracking only if user solved it or wants progress
            pass

        session.time_spent_minutes = round(session.time_spent_minutes + (time_taken_seconds / 60.0), 2)
        total = len(session.questions_assigned_list)
        done = len(session.questions_completed_list)
        session.is_complete = done >= total

        today_attempts = (
            db.query(QuestionAttempt)
            .filter(QuestionAttempt.session_date == today)
            .all()
        )
        if today_attempts:
            correct_cnt = sum(1 for a in today_attempts if a.is_correct)
            session.score = round((correct_cnt / len(today_attempts)) * 100, 2)
        db.commit()

    # Auto-log wrong attempts into Mistake Journal (spaced repetition)
    if not is_correct:
        existing = (
            db.query(MistakeEntry)
            .filter(MistakeEntry.question_id == qid)
            .first()
        )
        if not existing:
            entry = MistakeEntry(
                question_id=qid,
                question_title=question.get("title", qid),
                category=question.get("category", "DSA"),
                pattern=question.get("pattern") or question.get("sub_category", "General"),
                mistake_type="Needs Review",
                notes=mistake_notes or "Auto-logged after incorrect attempt. Review the solution & concept card.",
                next_review_date=today + timedelta(days=1),
                review_count=0,
                created_at=datetime.utcnow(),
            )
            db.add(entry)
            db.commit()


def _ensure_api_key(db: Session) -> None:
    if os.getenv("GEMINI_API_KEY", "").strip():
        return
    settings = db.query(Settings).filter(Settings.id == 1).first()
    if settings and settings.gemini_api_key:
        os.environ["GEMINI_API_KEY"] = settings.gemini_api_key


# ---------------------------------------------------------------------------
# Endpoints
# ---------------------------------------------------------------------------

@api.get("/", response_model=HealthResponse)
@api.get("/health", response_model=HealthResponse)
async def health_check(db: Session = Depends(get_db)):
    db_ok = False
    try:
        db.execute(text("SELECT 1"))
        db_ok = True
    except Exception:
        pass
    _ensure_api_key(db)
    key = os.getenv("GEMINI_API_KEY", "").strip()
    ai_ok = bool(key and key != "your_gemini_api_key_here")
    return HealthResponse(status="ok", version="1.1.0", db_connected=db_ok, ai_ready=ai_ok)


@api.post("/start-session", response_model=StartSessionResponse)
async def start_session(db: Session = Depends(get_db)):
    _update_streak(db)
    today = date.today()
    already_exists = db.query(DailySession).filter(DailySession.date == today).first() is not None
    session = _get_or_create_session(db)
    questions = [
        QuestionResponse(**_enrich_question(q, db, today))
        for qid in session.questions_assigned_list
        if (q := _lookup_question(qid, db)) is not None
    ]
    return StartSessionResponse(
        session_date=session.date,
        questions=questions,
        total=len(questions),
        already_exists=already_exists,
        message="Session resumed." if already_exists else "New daily session generated!",
    )


@api.get("/daily-questions", response_model=DailyQuestionsResponse)
async def get_daily_questions(db: Session = Depends(get_db)):
    _update_streak(db)
    today = date.today()
    session = _get_or_create_session(db, today)
    user = db.query(User).filter(User.id == 1).first()
    settings = db.query(Settings).filter(Settings.id == 1).first()

    questions = [
        QuestionResponse(**_enrich_question(q, db, today))
        for qid in session.questions_assigned_list
        if (q := _lookup_question(qid, db)) is not None
    ]
    return DailyQuestionsResponse(
        session_date=session.date,
        day_number=max(1, user.total_days_active if user else 1),
        daily_goal=settings.daily_goal if settings else 15,
        recommended_difficulty=_get_adaptive_preference(db),
        questions=questions,
        total=len(questions),
        completed=len(session.questions_completed_list),
        is_complete=session.is_complete,
        score=session.score,
        time_spent_minutes=session.time_spent_minutes,
    )


@api.get("/questions", response_model=List[QuestionResponse])
async def list_questions(
    category: Optional[str] = Query(default=None),
    difficulty: Optional[str] = Query(default=None),
    company: Optional[str] = Query(default=None),
    search: Optional[str] = Query(default=None),
    db: Session = Depends(get_db),
):
    filtered = _all_questions_with_custom(db)
    if category and category != "All":
        filtered = [q for q in filtered if q["category"].lower() == category.lower()]
    if difficulty and difficulty != "All":
        filtered = [q for q in filtered if q["difficulty"].lower() == difficulty.lower()]
    if company and company != "All":
        filtered = [q for q in filtered if any(c.lower() == company.lower() for c in q.get("companies", []))]
    if search:
        s = search.lower()
        filtered = [q for q in filtered if s in q["title"].lower() or s in q["description"].lower()]
    return [QuestionResponse(**_enrich_question(q, db)) for q in filtered]


@api.post("/generate-questions", response_model=GenerateQuestionsResponse)
async def generate_questions(payload: GenerateQuestionsRequest, db: Session = Depends(get_db)):
    _ensure_api_key(db)
    existing_titles = [q["title"] for q in _all_questions_with_custom(db)]
    generated, source = ai_agent.generate_fresh_questions(
        category=payload.category,
        difficulty=payload.difficulty,
        count=payload.count,
        existing_titles=existing_titles,
    )

    for q in generated:
        row = CustomQuestion(
            id=q["id"],
            category=q["category"],
            difficulty=q["difficulty"],
            payload_json=json.dumps(q),
        )
        db.add(row)

    if payload.add_to_today:
        session = _get_or_create_session(db, date.today())
        assigned = session.questions_assigned_list
        assigned.extend([q["id"] for q in generated])
        session.questions_assigned_list = assigned
        session.is_complete = len(session.questions_completed_list) >= len(assigned)

    db.commit()
    return GenerateQuestionsResponse(
        questions=[QuestionResponse(**_enrich_question(q, db, date.today())) for q in generated],
        source=source,
        message=(
            f"Generated {len(generated)} fresh questions using Gemini AI!"
            if source == "gemini"
            else f"Generated {len(generated)} fresh practice drills (add a Gemini key in Settings for unlimited AI-written topics)!"
        ),
    )


@api.get("/questions/{question_id}", response_model=QuestionResponse)
async def get_single_question(question_id: str, db: Session = Depends(get_db)):
    q = _lookup_question(question_id, db)
    if not q:
        if question_id.isdigit():
            idx = int(question_id) - 1
            session = _get_or_create_session(db)
            assigned = session.questions_assigned_list
            if 0 <= idx < len(assigned):
                q = _lookup_question(assigned[idx], db)
    if not q:
        raise HTTPException(status_code=404, detail=f"Question '{question_id}' not found.")
    return QuestionResponse(**_enrich_question(q, db, date.today()))


@api.post("/run-code", response_model=RunCodeResponse)
async def run_code(payload: RunCodeRequest, db: Session = Depends(get_db)):
    question = _lookup_question(payload.question_id, db)
    if not question:
        raise HTTPException(status_code=404, detail="Question not found.")
    res = ai_agent.run_code_locally(question, payload.code, payload.language)
    return RunCodeResponse(
        passed=res["passed"],
        output=res["output"],
        test_results=res.get("test_results", []),
    )


@api.post("/submit-code", response_model=CodeEvaluationResponse)
async def submit_code(payload: CodeSubmission, db: Session = Depends(get_db)):
    question = _lookup_question(payload.question_id, db)
    if not question:
        raise HTTPException(status_code=404, detail="Question not found.")
    if question.get("question_type") != "coding":
        raise HTTPException(status_code=400, detail="Not a coding question.")

    _update_streak(db)
    _ensure_api_key(db)
    result = ai_agent.evaluate_code(question, payload.code, payload.language)

    attempt = QuestionAttempt(
        question_id=payload.question_id,
        session_date=date.today(),
        code_submitted=payload.code,
        is_correct=result["is_correct"],
        hints_used=payload.hints_used,
        time_taken_seconds=payload.time_taken_seconds,
    )
    attempt.error_log_list = result.get("errors", [])
    db.add(attempt)
    db.commit()

    xp = xp_for_question(question.get("difficulty", "Medium"), result["is_correct"], payload.hints_used)
    if result["is_correct"]:
        _update_user_xp(db, xp)

    _record_session_completion(
        db,
        question,
        result["is_correct"],
        payload.time_taken_seconds,
        mistake_notes="; ".join(result.get("what_went_wrong", [])[:2]) or result.get("feedback", ""),
    )

    return CodeEvaluationResponse(
        **result,
        xp_earned=xp,
        solution_code=question.get("solution_code", ""),
        solution_explanation=question.get("solution_explanation", ""),
    )


@api.post("/submit-mcq", response_model=MCQEvaluationResponse)
async def submit_mcq(payload: MCQSubmission, db: Session = Depends(get_db)):
    question = _lookup_question(payload.question_id, db)
    if not question:
        raise HTTPException(status_code=404, detail="Question not found.")
    if question.get("question_type") != "mcq":
        raise HTTPException(status_code=400, detail="Not an MCQ question.")

    _update_streak(db)
    _ensure_api_key(db)
    result = ai_agent.evaluate_mcq(question, payload.selected_answer)
    correct_answer = question.get("correct_option", "")

    attempt = QuestionAttempt(
        question_id=payload.question_id,
        session_date=date.today(),
        code_submitted=payload.selected_answer,
        is_correct=result["is_correct"],
        hints_used=payload.hints_used,
        time_taken_seconds=payload.time_taken_seconds,
    )
    db.add(attempt)
    db.commit()

    xp = xp_for_question(question.get("difficulty", "Easy"), result["is_correct"], payload.hints_used)
    if result["is_correct"]:
        _update_user_xp(db, xp)

    _record_session_completion(
        db,
        question,
        result["is_correct"],
        payload.time_taken_seconds,
        mistake_notes=f"Selected: {payload.selected_answer}. Correct: {correct_answer}",
    )

    return MCQEvaluationResponse(
        is_correct=result["is_correct"],
        correct_answer=correct_answer,
        explanation=result.get("explanation", ""),
        concept_reminder=result.get("concept_reminder", ""),
        xp_earned=xp,
    )


@api.post("/submit-theory", response_model=TheoryEvaluationResponse)
async def submit_theory(payload: TheorySubmission, db: Session = Depends(get_db)):
    question = _lookup_question(payload.question_id, db)
    if not question:
        raise HTTPException(status_code=404, detail="Question not found.")
    if question.get("question_type") != "theory":
        raise HTTPException(status_code=400, detail="Not a theory question.")

    _update_streak(db)
    _ensure_api_key(db)
    result = ai_agent.evaluate_theory(question, payload.user_answer)
    score = result.get("score", 0)
    is_correct = score >= 6

    attempt = QuestionAttempt(
        question_id=payload.question_id,
        session_date=date.today(),
        code_submitted=payload.user_answer,
        is_correct=is_correct,
        hints_used=payload.hints_used,
        time_taken_seconds=payload.time_taken_seconds,
    )
    db.add(attempt)
    db.commit()

    xp = xp_for_question(question.get("difficulty", "Easy"), is_correct, payload.hints_used)
    if is_correct:
        _update_user_xp(db, xp)

    _record_session_completion(
        db,
        question,
        is_correct,
        payload.time_taken_seconds,
        mistake_notes="; ".join(result.get("key_points_missed", [])[:3]),
    )

    return TheoryEvaluationResponse(
        score=score,
        feedback=result.get("feedback", ""),
        key_points_missed=result.get("key_points_missed", []),
        good_points=result.get("good_points", []),
        is_correct=is_correct,
        xp_earned=xp,
        solution_explanation=question.get("solution_explanation", ""),
    )


@api.post("/get-hint", response_model=HintResponse)
async def get_hint(payload: HintRequest, db: Session = Depends(get_db)):
    question = _lookup_question(payload.question_id, db)
    if not question:
        raise HTTPException(status_code=404, detail="Question not found.")
    _ensure_api_key(db)
    result = ai_agent.get_hint(
        question=question,
        hint_level=payload.hint_level,
        current_code=payload.current_code,
        user_question=payload.user_question,
    )
    return HintResponse(**result)


@api.post("/mark-complete", response_model=MarkCompleteResponse)
async def mark_complete(payload: MarkCompleteRequest, db: Session = Depends(get_db)):
    target_date = payload.session_date or date.today()
    session = _get_or_create_session(db, target_date)
    completed = session.questions_completed_list
    if payload.question_id not in completed:
        completed.append(payload.question_id)
        session.questions_completed_list = completed
    session.is_complete = len(completed) >= len(session.questions_assigned_list)
    db.commit()

    user = db.query(User).filter(User.id == 1).first()
    xp = user.xp if user else 0
    level, _, _, _, _ = level_from_xp(xp)
    return MarkCompleteResponse(
        success=True,
        message=f"Marked complete ({len(completed)}/{len(session.questions_assigned_list)})",
        xp_earned=0,
        total_xp=xp,
        new_level=level,
    )


@api.get("/progress", response_model=ProgressResponse)
async def get_progress(db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == 1).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found.")

    level, level_name, xp_to_next, min_xp, max_xp = level_from_xp(user.xp)
    all_attempts = db.query(QuestionAttempt).order_by(QuestionAttempt.created_at.desc()).all()
    total_attempted = len(all_attempts)
    total_correct = sum(1 for a in all_attempts if a.is_correct)
    accuracy = round((total_correct / total_attempted * 100), 1) if total_attempted else 0.0

    # Category breakdown & XP by category
    category_map: dict[str, dict] = {}
    xp_by_cat: dict[str, int] = {}
    subcat_stats: dict[str, dict] = {}
    for attempt in all_attempts:
        q = _lookup_question(attempt.question_id, db)
        cat = q["category"] if q else "DSA"
        sub = q.get("sub_category", cat) if q else cat
        category_map.setdefault(cat, {"total": 0, "correct": 0})
        category_map[cat]["total"] += 1
        subcat_stats.setdefault(sub, {"total": 0, "correct": 0})
        subcat_stats[sub]["total"] += 1
        if attempt.is_correct:
            category_map[cat]["correct"] += 1
            subcat_stats[sub]["correct"] += 1
            earned = xp_for_question(q.get("difficulty", "Easy") if q else "Easy", True, attempt.hints_used)
            xp_by_cat[cat] = xp_by_cat.get(cat, 0) + earned

    breakdowns = [
        CategoryBreakdown(
            category=cat,
            total=vals["total"],
            correct=vals["correct"],
            accuracy=round(vals["correct"] / vals["total"] * 100, 1) if vals["total"] else 0.0,
        )
        for cat, vals in category_map.items()
    ]

    weak_areas = [
        sub for sub, vals in sorted(
            subcat_stats.items(),
            key=lambda kv: kv[1]["correct"] / max(kv[1]["total"], 1),
        )
        if vals["correct"] < vals["total"]
    ][:4]

    # Heatmap last 90 days
    heatmap: list[HeatmapEntry] = []
    for i in range(89, -1, -1):
        d = date.today() - timedelta(days=i)
        s = db.query(DailySession).filter(DailySession.date == d).first()
        heatmap.append(
            HeatmapEntry(
                date=d.isoformat(),
                count=len(s.questions_completed_list) if s else 0,
                score=s.score if s else 0.0,
            )
        )

    # Longest streak calculation across sessions
    sessions_all = db.query(DailySession).order_by(DailySession.date.asc()).all()
    longest_streak = user.streak
    running = 0
    prev_d: Optional[date] = None
    for s in sessions_all:
        if len(s.questions_completed_list) > 0:
            if prev_d and s.date == prev_d + timedelta(days=1):
                running += 1
            else:
                running = 1
            longest_streak = max(longest_streak, running)
            prev_d = s.date

    # Weekly bar & scores
    weekly_scores: list[float] = []
    weekly_bar: list[WeeklyBarItem] = []
    for i in range(6, -1, -1):
        d = date.today() - timedelta(days=i)
        s = db.query(DailySession).filter(DailySession.date == d).first()
        day_attempts = db.query(QuestionAttempt).filter(QuestionAttempt.session_date == d).all()
        weekly_scores.append(s.score if s else 0.0)
        weekly_bar.append(
            WeeklyBarItem(
                day=d.strftime("%a"),
                questions=len(day_attempts),
                correct=sum(1 for a in day_attempts if a.is_correct),
            )
        )

    # Last 30 days score trend
    daily_30_scores: list[DailyScorePoint] = []
    for i in range(29, -1, -1):
        d = date.today() - timedelta(days=i)
        s = db.query(DailySession).filter(DailySession.date == d).first()
        daily_30_scores.append(DailyScorePoint(date=d.strftime("%b %d"), score=s.score if s else 0.0))

    # Today's session breakdown
    today_session = _get_or_create_session(db, date.today())
    today_assigned = today_session.questions_assigned_list
    today_completed = set(today_session.questions_completed_list)
    cat_totals: dict[str, dict] = {}
    for qid in today_assigned:
        q = _lookup_question(qid, db)
        if not q:
            continue
        c = q["category"]
        cat_totals.setdefault(c, {"done": 0, "total": 0})
        cat_totals[c]["total"] += 1
        if qid in today_completed:
            cat_totals[c]["done"] += 1
    today_cats = [TodayCategoryStatus(name=k, done=v["done"], total=v["total"]) for k, v in cat_totals.items()]

    # Recent activity (last 5 attempts)
    recent_items: list[RecentActivityItem] = []
    for a in all_attempts[:5]:
        q = _lookup_question(a.question_id, db)
        recent_items.append(
            RecentActivityItem(
                id=a.id,
                question_id=a.question_id,
                title=q["title"] if q else a.question_id,
                category=q["category"] if q else "DSA",
                correct=a.is_correct,
                time=_format_duration(a.time_taken_seconds) or "—",
                xp=xp_for_question(q.get("difficulty", "Easy") if q else "Easy", a.is_correct, a.hints_used),
            )
        )

    return ProgressResponse(
        streak=user.streak,
        longest_streak=longest_streak,
        total_days_active=user.total_days_active,
        xp=user.xp,
        level=level,
        level_name=level_name,
        level_min_xp=min_xp,
        level_max_xp=max_xp,
        xp_to_next_level=xp_to_next,
        total_solved=total_correct,
        total_attempted=total_attempted,
        accuracy=accuracy,
        today_done=len(today_completed),
        today_total=len(today_assigned),
        today_categories=today_cats,
        category_breakdown=breakdowns,
        heatmap_data=heatmap,
        weekly_scores=weekly_scores,
        weekly_bar=weekly_bar,
        daily_30_scores=daily_30_scores,
        recent_activity=recent_items,
        weak_areas=weak_areas,
        xp_by_category=xp_by_cat,
        recommended_difficulty=_get_adaptive_preference(db),
    )


@api.get("/streak", response_model=StreakResponse)
async def get_streak(db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == 1).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found.")
    return StreakResponse(
        streak=user.streak,
        last_active=user.last_active.isoformat() if user.last_active else None,
        total_days_active=user.total_days_active,
        is_active_today=user.last_active == date.today(),
    )


@api.post("/update-xp", response_model=XPUpdateResponse)
async def update_xp(payload: XPUpdateRequest, db: Session = Depends(get_db)):
    earned = xp_for_question(payload.difficulty, payload.is_correct, payload.hints_used)
    old_lvl, new_lvl, total_xp, lvl_name, levelled_up = _update_user_xp(db, earned)
    return XPUpdateResponse(
        xp_earned=earned,
        total_xp=total_xp,
        old_level=old_lvl,
        new_level=new_lvl,
        level_name=lvl_name,
        levelled_up=levelled_up,
    )


# ---------------------------------------------------------------------------
# Mistake Journal (Spaced Repetition)
# ---------------------------------------------------------------------------

@api.get("/mistakes", response_model=List[MistakeJournalEntry])
async def get_mistakes(db: Session = Depends(get_db)):
    entries = db.query(MistakeEntry).order_by(MistakeEntry.next_review_date.asc()).all()
    return [MistakeJournalEntry.model_validate(e) for e in entries]


@api.post("/add-mistake", response_model=MistakeJournalEntry)
async def add_mistake(payload: AddMistakeRequest, db: Session = Depends(get_db)):
    entry = MistakeEntry(
        question_id=payload.question_id,
        question_title=payload.question_title,
        category=payload.category,
        pattern=payload.pattern,
        mistake_type=payload.mistake_type,
        notes=payload.notes,
        next_review_date=date.today() + timedelta(days=1),
        review_count=0,
        created_at=datetime.utcnow(),
    )
    db.add(entry)
    db.commit()
    db.refresh(entry)
    return MistakeJournalEntry.model_validate(entry)


@api.put("/mistakes/{mistake_id}", response_model=MistakeJournalEntry)
async def update_mistake(mistake_id: int, payload: MistakeUpdateRequest, db: Session = Depends(get_db)):
    entry = db.query(MistakeEntry).filter(MistakeEntry.id == mistake_id).first()
    if not entry:
        raise HTTPException(status_code=404, detail="Mistake entry not found.")
    if payload.notes is not None:
        entry.notes = payload.notes
    if payload.mark_reviewed:
        intervals = [3, 7, 14, 30]
        idx = min(entry.review_count, len(intervals) - 1)
        entry.review_count += 1
        entry.next_review_date = date.today() + timedelta(days=intervals[idx])
    db.commit()
    db.refresh(entry)
    return MistakeJournalEntry.model_validate(entry)


@api.delete("/mistakes/{mistake_id}")
async def delete_mistake(mistake_id: int, db: Session = Depends(get_db)):
    entry = db.query(MistakeEntry).filter(MistakeEntry.id == mistake_id).first()
    if not entry:
        raise HTTPException(status_code=404, detail="Mistake entry not found.")
    db.delete(entry)
    db.commit()
    return {"success": True}


# ---------------------------------------------------------------------------
# Weekly Report, Concepts, Mock Interview, Settings & Alarm
# ---------------------------------------------------------------------------

@api.get("/weekly-report", response_model=WeeklyReport)
async def get_weekly_report(db: Session = Depends(get_db)):
    today = date.today()
    week_start = today - timedelta(days=6)
    daily_items: list[DailyReportItem] = []
    total_solved = 0
    total_time = 0.0
    scores: list[float] = []
    days_active = 0

    for i in range(7):
        d = week_start + timedelta(days=i)
        s = db.query(DailySession).filter(DailySession.date == d).first()
        solved = len(s.questions_completed_list) if s else 0
        sc = s.score if s else 0.0
        tm = s.time_spent_minutes if s else 0.0
        daily_items.append(
            DailyReportItem(
                date=d.isoformat(),
                questions_solved=solved,
                score=sc,
                time_spent_minutes=tm,
                is_complete=s.is_complete if s else False,
            )
        )
        total_solved += solved
        total_time += tm
        if solved > 0:
            scores.append(sc)
            days_active += 1

    week_dates = [week_start + timedelta(days=i) for i in range(7)]
    week_attempts = db.query(QuestionAttempt).filter(QuestionAttempt.session_date.in_(week_dates)).all()
    cat_perf: dict[str, dict] = {}
    xp_this_week = 0
    for a in week_attempts:
        q = _lookup_question(a.question_id, db)
        cat = q["category"] if q else "DSA"
        cat_perf.setdefault(cat, {"total": 0, "correct": 0})
        cat_perf[cat]["total"] += 1
        if a.is_correct:
            cat_perf[cat]["correct"] += 1
            xp_this_week += xp_for_question(q.get("difficulty", "Easy") if q else "Easy", True, a.hints_used)

    best_cat, worst_cat = "N/A", "N/A"
    if cat_perf:
        sorted_cats = sorted(cat_perf.items(), key=lambda kv: kv[1]["correct"] / max(kv[1]["total"], 1), reverse=True)
        best_cat = sorted_cats[0][0]
        worst_cat = sorted_cats[-1][0]

    user = db.query(User).filter(User.id == 1).first()
    return WeeklyReport(
        week_start=week_start.isoformat(),
        week_end=today.isoformat(),
        total_questions_solved=total_solved,
        average_score=round(sum(scores) / len(scores), 1) if scores else 0.0,
        total_time_minutes=round(total_time, 1),
        days_active=days_active,
        streak=user.streak if user else 0,
        daily_breakdown=daily_items,
        best_category=best_cat,
        worst_category=worst_cat,
        xp_earned_this_week=xp_this_week,
    )


def _tag_mastery(tag: str, tag_stats: dict[str, dict]) -> float:
    if tag not in tag_stats or tag_stats[tag]["total"] == 0:
        return 0.0
    return round(tag_stats[tag]["correct"] / tag_stats[tag]["total"], 2)


@api.get("/concepts", response_model=ConceptWebResponse)
async def get_concepts(db: Session = Depends(get_db)):
    all_attempts = db.query(QuestionAttempt).all()
    tag_stats: dict[str, dict] = {}
    for attempt in all_attempts:
        q = _lookup_question(attempt.question_id, db)
        if not q:
            continue
        for tag in q.get("tags", []):
            tag_stats.setdefault(tag, {"total": 0, "correct": 0})
            tag_stats[tag]["total"] += 1
            if attempt.is_correct:
                tag_stats[tag]["correct"] += 1

    nodes = [
        ConceptNode(id="dsa", label="DSA Core", category="DSA", difficulty="Mixed", mastery=_tag_mastery("arrays", tag_stats)),
        ConceptNode(id="arrays", label="Arrays & Hashing", category="DSA", difficulty="Easy", mastery=_tag_mastery("arrays", tag_stats)),
        ConceptNode(id="linked_list", label="Linked Lists", category="DSA", difficulty="Easy", mastery=_tag_mastery("linked-list", tag_stats)),
        ConceptNode(id="stacks_queues", label="Stacks & Queues", category="DSA", difficulty="Medium", mastery=_tag_mastery("stack", tag_stats)),
        ConceptNode(id="backtracking", label="Backtracking & Recursion", category="DSA", difficulty="Medium", mastery=_tag_mastery("backtracking", tag_stats)),
        ConceptNode(id="trees", label="Trees & Tries", category="DSA", difficulty="Medium", mastery=_tag_mastery("trees", tag_stats)),
        ConceptNode(id="graphs", label="Graphs, Dijkstra & DSU", category="DSA", difficulty="Medium", mastery=_tag_mastery("graphs", tag_stats)),
        ConceptNode(id="dp", label="Dynamic Programming", category="DSA", difficulty="Hard", mastery=_tag_mastery("dynamic-programming", tag_stats)),
        ConceptNode(id="sorting", label="Binary Search & Intervals", category="DSA", difficulty="Medium", mastery=_tag_mastery("binary-search", tag_stats)),
        ConceptNode(id="dbms", label="DBMS & Transactions", category="Core CS", difficulty="Medium", mastery=_tag_mastery("dbms", tag_stats)),
        ConceptNode(id="os", label="Operating Systems", category="Core CS", difficulty="Medium", mastery=_tag_mastery("os", tag_stats)),
        ConceptNode(id="cn", label="Computer Networks", category="Core CS", difficulty="Medium", mastery=_tag_mastery("cn", tag_stats)),
        ConceptNode(id="sql_node", label="SQL & Window Fns", category="SQL", difficulty="Mixed", mastery=_tag_mastery("sql", tag_stats)),
        ConceptNode(id="python_node", label="Python Internals", category="Python", difficulty="Medium", mastery=_tag_mastery("python-internals", tag_stats)),
        ConceptNode(id="c_java", label="C/C++ & Java", category="C/Java", difficulty="Medium", mastery=_tag_mastery("java", tag_stats)),
        ConceptNode(id="oop_node", label="OOP & SOLID", category="OOP", difficulty="Medium", mastery=_tag_mastery("oop", tag_stats)),
        ConceptNode(id="lld_node", label="Low Level Design", category="LLD", difficulty="Hard", mastery=_tag_mastery("lld", tag_stats)),
        ConceptNode(id="aptitude", label="Quant & Aptitude", category="Aptitude", difficulty="Easy", mastery=_tag_mastery("aptitude", tag_stats)),
        ConceptNode(id="hr_projects", label="Projects & HR", category="HR & Projects", difficulty="Medium", mastery=_tag_mastery("hr-projects", tag_stats)),
    ]
    edges = [
        ConceptEdge(source="dsa", target="arrays", relationship="extends"),
        ConceptEdge(source="dsa", target="linked_list", relationship="extends"),
        ConceptEdge(source="dsa", target="stacks_queues", relationship="extends"),
        ConceptEdge(source="dsa", target="backtracking", relationship="extends"),
        ConceptEdge(source="dsa", target="trees", relationship="extends"),
        ConceptEdge(source="dsa", target="graphs", relationship="extends"),
        ConceptEdge(source="dsa", target="dp", relationship="extends"),
        ConceptEdge(source="dsa", target="sorting", relationship="extends"),
        ConceptEdge(source="arrays", target="dp", relationship="prerequisite"),
        ConceptEdge(source="backtracking", target="dp", relationship="prerequisite"),
        ConceptEdge(source="trees", target="graphs", relationship="prerequisite"),
        ConceptEdge(source="dbms", target="sql_node", relationship="prerequisite"),
        ConceptEdge(source="oop_node", target="lld_node", relationship="prerequisite"),
        ConceptEdge(source="oop_node", target="c_java", relationship="related"),
        ConceptEdge(source="os", target="python_node", relationship="related"),
        ConceptEdge(source="cn", target="hr_projects", relationship="related"),
        ConceptEdge(source="lld_node", target="hr_projects", relationship="related"),
    ]
    return ConceptWebResponse(nodes=nodes, edges=edges)


@api.get("/mock-questions", response_model=MockQuestionsResponse)
async def get_mock_questions(
    difficulty: str = Query(default="Mixed"),
    category: str = Query(default="All"),
    count: int = Query(default=10, ge=1, le=20),
    db: Session = Depends(get_db),
):
    pool = _all_questions_with_custom(db)
    if category != "All":
        pool = [q for q in pool if q["category"].lower() == category.lower()]
    if difficulty != "Mixed":
        pool = [q for q in pool if q["difficulty"].lower() == difficulty.lower()]

    rng = random.Random(int(datetime.now().timestamp()))
    rng.shuffle(pool)
    selected = pool[:count]
    masked = [QuestionResponse(**_enrich_question(q, db, mask_mcq=True)) for q in selected]
    return MockQuestionsResponse(questions=masked, total=len(masked), time_limit_minutes=45)


@api.get("/settings", response_model=SettingsModel)
async def get_settings(db: Session = Depends(get_db)):
    s = db.query(Settings).filter(Settings.id == 1).first()
    if not s:
        raise HTTPException(status_code=404, detail="Settings not found.")
    return SettingsModel.model_validate(s)


@api.post("/settings", response_model=SettingsModel)
async def update_settings(payload: SettingsModel, db: Session = Depends(get_db)):
    s = db.query(Settings).filter(Settings.id == 1).first()
    if not s:
        s = Settings(id=1)
        db.add(s)
    s.reminder_time = payload.reminder_time
    s.alarm_enabled = payload.alarm_enabled
    s.sound_enabled = payload.sound_enabled
    s.daily_goal = payload.daily_goal
    if payload.gemini_api_key is not None:
        s.gemini_api_key = payload.gemini_api_key
        ai_agent.reconfigure_model(payload.gemini_api_key)
    db.commit()
    db.refresh(s)
    return SettingsModel.model_validate(s)


@api.post("/test-ai")
async def test_ai(payload: TestAIRequest):
    return ai_agent.test_api_key(payload.api_key)


@api.get("/reminder-status", response_model=ReminderStatusResponse)
async def reminder_status():
    return ReminderStatusResponse(**scheduler.get_reminder_status())


@api.post("/test-alarm")
async def test_alarm():
    scheduler.trigger_test_alarm()
    return {"success": True, "message": "Triggered Windows notification and buzzer alarm."}


@api.get("/export-progress")
async def export_progress(db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == 1).first()
    sessions = db.query(DailySession).all()
    attempts = db.query(QuestionAttempt).all()
    mistakes = db.query(MistakeEntry).all()
    return {
        "exported_at": datetime.utcnow().isoformat(),
        "user": {
            "xp": user.xp if user else 0,
            "level": user.level if user else 1,
            "streak": user.streak if user else 0,
            "total_days_active": user.total_days_active if user else 0,
        },
        "sessions": [
            {"date": s.date.isoformat(), "completed": s.questions_completed_list, "score": s.score}
            for s in sessions
        ],
        "attempts": [
            {"question_id": a.question_id, "date": a.session_date.isoformat(), "is_correct": a.is_correct, "time": a.time_taken_seconds}
            for a in attempts
        ],
        "mistakes": [
            {"question_id": m.question_id, "title": m.question_title, "pattern": m.pattern, "notes": m.notes}
            for m in mistakes
        ],
    }


@api.post("/reset-progress")
async def reset_progress(payload: ResetRequest, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == 1).first()
    if user:
        user.streak = 0
        if payload.mode == "all":
            user.xp = 0
            user.level = 1
            user.last_active = None
            user.total_days_active = 0
            db.query(QuestionAttempt).delete()
            db.query(DailySession).delete()
            db.query(MistakeEntry).delete()
    db.commit()
    return {"success": True}


_IS_VERCEL = bool(os.getenv("VERCEL") or os.getenv("VERCEL_ENV"))
_FRONTEND_DIST = Path(__file__).resolve().parent.parent / "frontend" / "dist"
_INDEX_HTML = _FRONTEND_DIST / "index.html"
_ASSETS_DIR = _FRONTEND_DIST / "assets"

app.include_router(api, prefix="/api")

if _INDEX_HTML.exists() and not _IS_VERCEL:
    if _ASSETS_DIR.exists():
        app.mount("/assets", StaticFiles(directory=str(_ASSETS_DIR)), name="assets")

    @app.get("/", include_in_schema=False)
    async def serve_spa_root():
        return FileResponse(_INDEX_HTML)

app.include_router(api)

if _INDEX_HTML.exists() and not _IS_VERCEL:
    @app.get("/{full_path:path}", include_in_schema=False)
    async def serve_spa_fallback(full_path: str):
        candidate = (_FRONTEND_DIST / full_path).resolve()
        if candidate.is_file() and str(candidate).startswith(str(_FRONTEND_DIST.resolve())):
            return FileResponse(candidate)
        return FileResponse(_INDEX_HTML)


if __name__ == "__main__":
    import uvicorn
    port = int(os.getenv("PORT", "8000"))
    uvicorn.run("main:app", host="0.0.0.0", port=port, reload=False)
