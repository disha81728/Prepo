"""
models.py - Pydantic request / response models for PrepMaster Placement Prep App
"""

from __future__ import annotations

from datetime import date, datetime
from typing import Any, Dict, List, Optional

from pydantic import BaseModel, Field


class QuestionBase(BaseModel):
    id: str
    title: str
    category: str
    sub_category: str
    difficulty: str
    question_type: str
    description: str
    companies: List[str] = Field(default_factory=list)
    concept_background: str = ""
    examples: Optional[List[Dict[str, Any]]] = Field(default_factory=list)
    constraints: Optional[List[str]] = Field(default_factory=list)
    starter_code: Optional[str] = None
    test_cases: Optional[List[Dict[str, Any]]] = Field(default_factory=list)
    options: Optional[List[str]] = None
    correct_option: Optional[str] = None
    expected_keywords: Optional[List[str]] = Field(default_factory=list)
    hints: List[str] = Field(default_factory=list)
    solution_code: str = ""
    solution_explanation: str = ""
    time_complexity: str = "N/A"
    space_complexity: str = "N/A"
    pattern: str = ""
    tags: List[str] = Field(default_factory=list)
    xp_reward: int = 100
    status: str = "not-started"
    time_taken: Optional[str] = None

    model_config = {"from_attributes": True}


class QuestionResponse(QuestionBase):
    """Question sent to client — correct_option masked until evaluated."""
    correct_option: Optional[str] = None

    model_config = {"from_attributes": True}


class RunCodeRequest(BaseModel):
    question_id: str
    code: str
    language: str = "python"


class RunCodeResponse(BaseModel):
    passed: bool
    output: str
    test_results: List[Dict[str, Any]] = Field(default_factory=list)


class CodeSubmission(BaseModel):
    question_id: str
    code: str
    language: str = "python"
    time_taken_seconds: int = Field(default=0, ge=0)
    hints_used: int = Field(default=0, ge=0)


class CodeEvaluationResponse(BaseModel):
    is_correct: bool
    score: int = Field(ge=0, le=100)
    feedback: str
    errors: List[str] = Field(default_factory=list)
    suggestions: List[str] = Field(default_factory=list)
    time_complexity: str
    space_complexity: str
    what_you_did_right: List[str] = Field(default_factory=list)
    what_went_wrong: List[str] = Field(default_factory=list)
    test_results: List[Dict[str, Any]] = Field(default_factory=list)
    xp_earned: int = 0
    solution_code: str = ""
    solution_explanation: str = ""

    model_config = {"from_attributes": True}


class MCQSubmission(BaseModel):
    question_id: str
    selected_answer: str
    time_taken_seconds: int = Field(default=0, ge=0)
    hints_used: int = Field(default=0, ge=0)


class MCQEvaluationResponse(BaseModel):
    is_correct: bool
    correct_answer: str
    explanation: str
    concept_reminder: str
    xp_earned: int = 0

    model_config = {"from_attributes": True}


class TheorySubmission(BaseModel):
    question_id: str
    user_answer: str
    time_taken_seconds: int = Field(default=0, ge=0)
    hints_used: int = Field(default=0, ge=0)


class TheoryEvaluationResponse(BaseModel):
    score: int = Field(ge=0, le=10)
    feedback: str
    key_points_missed: List[str] = Field(default_factory=list)
    good_points: List[str] = Field(default_factory=list)
    is_correct: bool
    xp_earned: int = 0
    solution_explanation: str = ""

    model_config = {"from_attributes": True}


class HintRequest(BaseModel):
    question_id: str
    hint_level: int = Field(ge=1, le=3)
    current_code: str = ""
    user_question: str = ""


class HintResponse(BaseModel):
    hint: str
    concept_reminder: str
    direction: str

    model_config = {"from_attributes": True}


class DailyQuestionsResponse(BaseModel):
    session_date: date
    day_number: int = 1
    daily_goal: int = 15
    recommended_difficulty: str = "Balanced"
    questions: List[QuestionResponse]
    total: int
    completed: int
    is_complete: bool
    score: float
    time_spent_minutes: float

    model_config = {"from_attributes": True}


class MarkCompleteRequest(BaseModel):
    question_id: str
    session_date: Optional[date] = None


class MarkCompleteResponse(BaseModel):
    success: bool
    message: str
    xp_earned: int
    total_xp: int
    new_level: int


class CategoryBreakdown(BaseModel):
    category: str
    total: int
    correct: int
    accuracy: float


class HeatmapEntry(BaseModel):
    date: str
    count: int
    score: float


class TodayCategoryStatus(BaseModel):
    name: str
    done: int
    total: int


class RecentActivityItem(BaseModel):
    id: int
    question_id: str
    title: str
    category: str
    correct: bool
    time: str
    xp: int


class WeeklyBarItem(BaseModel):
    day: str
    questions: int
    correct: int


class DailyScorePoint(BaseModel):
    date: str
    score: float


class ProgressResponse(BaseModel):
    streak: int
    longest_streak: int = 0
    total_days_active: int = 0
    xp: int
    level: int
    level_name: str
    level_min_xp: int = 0
    level_max_xp: int = 500
    xp_to_next_level: int
    total_solved: int
    total_attempted: int
    accuracy: float
    today_done: int = 0
    today_total: int = 15
    today_categories: List[TodayCategoryStatus] = Field(default_factory=list)
    category_breakdown: List[CategoryBreakdown]
    heatmap_data: List[HeatmapEntry]
    weekly_scores: List[float]
    weekly_bar: List[WeeklyBarItem] = Field(default_factory=list)
    daily_30_scores: List[DailyScorePoint] = Field(default_factory=list)
    recent_activity: List[RecentActivityItem] = Field(default_factory=list)
    weak_areas: List[str] = Field(default_factory=list)
    xp_by_category: Dict[str, int] = Field(default_factory=dict)
    recommended_difficulty: str = "Balanced"

    model_config = {"from_attributes": True}


class MistakeJournalEntry(BaseModel):
    id: Optional[int] = None
    question_id: str
    question_title: str
    category: str
    pattern: Optional[str] = None
    mistake_type: Optional[str] = None
    notes: Optional[str] = None
    next_review_date: date
    review_count: int = 0
    created_at: Optional[datetime] = None

    model_config = {"from_attributes": True}


class AddMistakeRequest(BaseModel):
    question_id: str
    question_title: str
    category: str
    pattern: Optional[str] = None
    mistake_type: Optional[str] = None
    notes: Optional[str] = None


class MistakeUpdateRequest(BaseModel):
    notes: Optional[str] = None
    mark_reviewed: bool = False


class DailyReportItem(BaseModel):
    date: str
    questions_solved: int
    score: float
    time_spent_minutes: float
    is_complete: bool


class WeeklyReport(BaseModel):
    week_start: str
    week_end: str
    total_questions_solved: int
    average_score: float
    total_time_minutes: float
    days_active: int
    streak: int
    daily_breakdown: List[DailyReportItem]
    best_category: str
    worst_category: str
    xp_earned_this_week: int

    model_config = {"from_attributes": True}


class SettingsModel(BaseModel):
    reminder_time: str = Field(default="09:00", pattern=r"^\d{2}:\d{2}$")
    alarm_enabled: bool = True
    sound_enabled: bool = True
    daily_goal: int = Field(default=15, ge=5, le=20)
    gemini_api_key: Optional[str] = ""

    model_config = {"from_attributes": True}


class XPUpdateRequest(BaseModel):
    question_id: str
    difficulty: str
    is_correct: bool
    hints_used: int = Field(default=0, ge=0)


class XPUpdateResponse(BaseModel):
    xp_earned: int
    total_xp: int
    old_level: int
    new_level: int
    level_name: str
    levelled_up: bool

    model_config = {"from_attributes": True}


class ConceptNode(BaseModel):
    id: str
    label: str
    category: str
    difficulty: str
    mastery: float = 0.0

    model_config = {"from_attributes": True}


class ConceptEdge(BaseModel):
    source: str
    target: str
    relationship: str

    model_config = {"from_attributes": True}


class ConceptWebResponse(BaseModel):
    nodes: List[ConceptNode]
    edges: List[ConceptEdge]

    model_config = {"from_attributes": True}


class MockQuestionsResponse(BaseModel):
    questions: List[QuestionResponse]
    total: int
    time_limit_minutes: int = 45

    model_config = {"from_attributes": True}


class StreakResponse(BaseModel):
    streak: int
    last_active: Optional[str] = None
    total_days_active: int
    is_active_today: bool

    model_config = {"from_attributes": True}


class StartSessionResponse(BaseModel):
    session_date: date
    questions: List[QuestionResponse]
    total: int
    already_exists: bool
    message: str

    model_config = {"from_attributes": True}


class ReminderStatusResponse(BaseModel):
    should_notify: bool
    should_ring_alarm: bool
    reminder_time: str
    alarm_enabled: bool
    sound_enabled: bool
    today_complete: bool
    completed: int
    daily_goal: int


class TestAIRequest(BaseModel):
    api_key: str = ""


class ResetRequest(BaseModel):
    mode: str = "streak"


class GenerateQuestionsRequest(BaseModel):
    category: str = "Mixed"
    difficulty: str = "Mixed"
    count: int = Field(default=3, ge=1, le=15)
    add_to_today: bool = True


class GenerateQuestionsResponse(BaseModel):
    questions: List[QuestionResponse]
    source: str
    message: str


class HealthResponse(BaseModel):
    status: str
    version: str
    db_connected: bool
    ai_ready: bool
