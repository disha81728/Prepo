"""
database.py - SQLAlchemy database setup for Placement Prep App
SQLite backend with all required tables
"""

import os
import json
import threading
from datetime import datetime, date

from sqlalchemy import (
    create_engine, Column, Integer, String, Boolean, Float,
    Text, DateTime, Date, ForeignKey, event
)
from sqlalchemy.orm import declarative_base, sessionmaker, relationship
from sqlalchemy.engine import Engine

# ---------------------------------------------------------------------------
# Database configuration
# ---------------------------------------------------------------------------

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
_IS_VERCEL = bool(os.getenv("VERCEL") or os.getenv("VERCEL_ENV"))
_READONLY_BASE = not os.access(BASE_DIR, os.W_OK)
_SQLITE_FILE = "/tmp/placement_prep.db" if (_IS_VERCEL or _READONLY_BASE) else os.path.join(BASE_DIR, "placement_prep.db")
DEFAULT_SQLITE_URL = f"sqlite:///{_SQLITE_FILE}"
DATABASE_URL = (
    os.getenv("DATABASE_URL", "").strip()
    or os.getenv("POSTGRES_URL", "").strip()
    or DEFAULT_SQLITE_URL
)
if DATABASE_URL.startswith("postgres://"):
    DATABASE_URL = DATABASE_URL.replace("postgres://", "postgresql://", 1)

_is_sqlite = DATABASE_URL.startswith("sqlite")
engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False} if _is_sqlite else {},
    echo=False,
)

# Enable WAL mode for better concurrent reads when using SQLite
if _is_sqlite:
    @event.listens_for(Engine, "connect")
    def set_sqlite_pragma(dbapi_connection, connection_record):
        cursor = dbapi_connection.cursor()
        cursor.execute("PRAGMA journal_mode=WAL")
        cursor.execute("PRAGMA foreign_keys=ON")
        cursor.close()

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

# ---------------------------------------------------------------------------
# ORM Models (DB Tables)
# ---------------------------------------------------------------------------

class User(Base):
    """Single user profile for the app (single-user application)."""
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True, default=1)
    name = Column(String(100), nullable=False, default="Student")
    xp = Column(Integer, nullable=False, default=0)
    level = Column(Integer, nullable=False, default=1)
    streak = Column(Integer, nullable=False, default=0)
    last_active = Column(Date, nullable=True)
    total_days_active = Column(Integer, nullable=False, default=0)
    created_at = Column(DateTime, nullable=False, default=datetime.utcnow)

    def __repr__(self):
        return f"<User id={self.id} name={self.name} xp={self.xp} level={self.level}>"


class DailySession(Base):
    """Tracks the daily study session for each calendar date."""
    __tablename__ = "daily_sessions"

    id = Column(Integer, primary_key=True, index=True)
    date = Column(Date, nullable=False, unique=True, index=True)
    # Stored as JSON text: list of question_ids assigned
    questions_assigned = Column(Text, nullable=False, default="[]")
    # Stored as JSON text: list of question_ids completed
    questions_completed = Column(Text, nullable=False, default="[]")
    score = Column(Float, nullable=False, default=0.0)
    time_spent_minutes = Column(Float, nullable=False, default=0.0)
    is_complete = Column(Boolean, nullable=False, default=False)

    @property
    def questions_assigned_list(self):
        return json.loads(self.questions_assigned or "[]")

    @questions_assigned_list.setter
    def questions_assigned_list(self, value):
        self.questions_assigned = json.dumps(value)

    @property
    def questions_completed_list(self):
        return json.loads(self.questions_completed or "[]")

    @questions_completed_list.setter
    def questions_completed_list(self, value):
        self.questions_completed = json.dumps(value)

    def __repr__(self):
        return f"<DailySession date={self.date} complete={self.is_complete}>"


class QuestionAttempt(Base):
    """Records each time a user attempts a question."""
    __tablename__ = "question_attempts"

    id = Column(Integer, primary_key=True, index=True)
    question_id = Column(String(100), nullable=False, index=True)
    session_date = Column(Date, nullable=False, index=True)
    code_submitted = Column(Text, nullable=True)
    is_correct = Column(Boolean, nullable=False, default=False)
    hints_used = Column(Integer, nullable=False, default=0)
    time_taken_seconds = Column(Integer, nullable=False, default=0)
    error_log = Column(Text, nullable=True)   # JSON text of errors list
    created_at = Column(DateTime, nullable=False, default=datetime.utcnow)

    @property
    def error_log_list(self):
        return json.loads(self.error_log or "[]")

    @error_log_list.setter
    def error_log_list(self, value):
        self.error_log = json.dumps(value)

    def __repr__(self):
        return f"<QuestionAttempt q={self.question_id} correct={self.is_correct}>"


class MistakeEntry(Base):
    """Spaced-repetition mistake journal for wrong/difficult questions."""
    __tablename__ = "mistake_entries"

    id = Column(Integer, primary_key=True, index=True)
    question_id = Column(String(100), nullable=False, index=True)
    question_title = Column(String(300), nullable=False)
    category = Column(String(100), nullable=False)
    pattern = Column(String(200), nullable=True)   # e.g., "Two Pointers", "DP"
    mistake_type = Column(String(200), nullable=True)  # e.g., "Off-by-one", "Wrong base case"
    notes = Column(Text, nullable=True)             # User's own notes
    next_review_date = Column(Date, nullable=False)
    review_count = Column(Integer, nullable=False, default=0)
    created_at = Column(DateTime, nullable=False, default=datetime.utcnow)

    def __repr__(self):
        return f"<MistakeEntry q={self.question_id} next_review={self.next_review_date}>"


class Settings(Base):
    """Application settings stored in DB (single row)."""
    __tablename__ = "settings"

    id = Column(Integer, primary_key=True, default=1)
    reminder_time = Column(String(5), nullable=False, default="09:00")   # "HH:MM"
    alarm_enabled = Column(Boolean, nullable=False, default=True)
    sound_enabled = Column(Boolean, nullable=False, default=True)
    daily_goal = Column(Integer, nullable=False, default=15)             # questions per day
    gemini_api_key = Column(String(500), nullable=True, default="")

    def __repr__(self):
        return f"<Settings reminder={self.reminder_time} alarm={self.alarm_enabled}>"


class CustomQuestion(Base):
    """Stores dynamically generated AI or procedural questions."""
    __tablename__ = "custom_questions"

    id = Column(String(100), primary_key=True, index=True)
    category = Column(String(100), nullable=False, index=True)
    difficulty = Column(String(50), nullable=False, default="Medium")
    payload_json = Column(Text, nullable=False)
    created_at = Column(DateTime, nullable=False, default=datetime.utcnow)

    @property
    def data(self) -> dict:
        return json.loads(self.payload_json)


# ---------------------------------------------------------------------------
# Utility: Dependency for FastAPI routes
# ---------------------------------------------------------------------------

_init_lock = threading.Lock()
_db_initialized = False


def _ensure_initialized():
    global _db_initialized
    if _db_initialized:
        return
    with _init_lock:
        if _db_initialized:
            return
        create_all_tables()
        init_default_data()
        _db_initialized = True


def get_db():
    """FastAPI dependency — yields a DB session and closes it after use."""
    _ensure_initialized()
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# ---------------------------------------------------------------------------
# Initialisation helpers
# ---------------------------------------------------------------------------

def create_all_tables():
    """Create all tables defined in Base metadata (idempotent)."""
    Base.metadata.create_all(bind=engine)


def init_default_data():
    """
    Insert default records if they don't exist.
    - One User row
    - One Settings row
    """
    db = SessionLocal()
    try:
        # Default user
        user = db.query(User).filter(User.id == 1).first()
        if not user:
            default_user = User(
                id=1,
                name="Student",
                xp=0,
                level=1,
                streak=0,
                last_active=None,
                total_days_active=0,
                created_at=datetime.utcnow(),
            )
            db.add(default_user)

        # Default settings
        settings = db.query(Settings).filter(Settings.id == 1).first()
        if not settings:
            default_settings = Settings(
                id=1,
                reminder_time="09:00",
                alarm_enabled=True,
                sound_enabled=True,
                daily_goal=15,
                gemini_api_key=os.getenv("GEMINI_API_KEY", ""),
            )
            db.add(default_settings)

        db.commit()
    except Exception as exc:
        db.rollback()
        print(f"[DB] Error initialising default data: {exc}")
    finally:
        db.close()
