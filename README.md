# 🚀 PrepMaster - BTech CSE Placement Prep App

A beautiful, AI-powered placement preparation app designed specifically for BTech CSE students preparing for campus placements.

---

## ✨ Features

### Core
- **15 Mixed Questions/Day** - 3 DSA + 3 Core CS + 2 SQL + 2 Python + 2 Logic + 1 OOP + 1 LLD
- **AI Code Evaluator** - Submit code and get instant AI feedback on what's right, wrong, and how to improve
- **3-Level AI Hint System** - Gentle nudge → Conceptual help → Strong hint (without giving away the answer)
- **Theory Cards** - Educational concept background shown with every question
- **Daily Analysis & Solutions** - Step-by-step explanations for every question

### Tracking & Motivation
- **Streak Tracker** - Track consecutive days of practice with fire badge 🔥
- **XP & Level System** - Earn XP, level up: Beginner → Coder → Developer → Engineer → Placement-Ready
- **GitHub-style Heatmap** - Visual progress over 90 days
- **Difficulty Auto-Adaptation** - Automatically adjusts based on your performance
- **Spaced Repetition** - Wrong questions come back after 3, 7, 14 days

### Advanced
- **Mock Interview Mode** - Timed sessions (30/45/60 min) with no hints, real interview simulation
- **Mistake Journal** - Auto-logs every wrong attempt, grouped by pattern/concept
- **Weekly Report Card** - Score %, weak areas, what to focus on next week
- **Company Tag Filter** - Filter questions by company (Amazon, Google, Microsoft, TCS, etc.)
- **Concept Web** - Visual map of how topics connect to each other

### Reminders
- **Windows Desktop Notifications** - Reminder at your chosen time if you haven't opened the app
- **Buzzer Alarm** - Persistent alarm if you ignore the first reminder
- **Smart Reminder** - Only reminds you if you haven't completed your daily goal

---

## 🛠️ Tech Stack

| Component | Technology |
|-----------|------------|
| Frontend | React 18 + Vite + Tailwind CSS |
| Backend | Python FastAPI |
| Database | SQLite (via SQLAlchemy) |
| AI Agent | Google Gemini API |
| Code Editor | Monaco Editor |
| Charts | Recharts |
| Animations | Framer Motion |

---

## 🚀 Quick Start

### Prerequisites
- Python 3.8+ ([download](https://python.org))
- Node.js 18+ ([download](https://nodejs.org))
- Gemini API Key (free at [Google AI Studio](https://makersuite.google.com/app/apikey))

### Installation

**Option 1: One-click (Recommended)**
```
Double-click start.bat
```

**Option 2: Manual**
```bash
# Backend
cd backend
pip install -r requirements.txt
copy .env.example .env
# Add your GEMINI_API_KEY to .env
python main.py

# Frontend (in new terminal)
cd frontend
npm install
npm run dev
```

Then open http://localhost:3000 in your browser.

---

## 🔑 Gemini API Key Setup

1. Go to [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Create a free API key
3. Open `backend/.env`
4. Replace `your_gemini_api_key_here` with your key
5. Restart the backend

> **Note:** The app works without the API key, but AI features (code evaluation, hints) will use rule-based fallbacks instead of AI.

---

## 📊 Question Bank

The app includes **80 carefully curated questions** across all placement categories:

| Category | Count | Types |
|----------|-------|-------|
| DSA (Arrays, Trees, Graphs, DP, etc.) | 25 | Coding |
| SQL & DBMS | 8 | SQL Queries |
| Python Internals | 8 | MCQ + Theory |
| Core CS (OS, CN, DBMS, OOP) | 15 | Theory |
| Logic & Puzzles | 10 | Theory + Coding |
| Advanced DSA | 5 | Coding |
| OOP & Design Patterns | 5 | Theory + Coding |
| Computer Networks | 4 | Theory |

---

## 🎮 XP & Level System

| Level | Name | XP Required |
|-------|------|------------|
| 1 | Beginner | 0 - 500 |
| 2 | Coder | 500 - 1,500 |
| 3 | Developer | 1,500 - 3,500 |
| 4 | Engineer | 3,500 - 7,000 |
| 5 | Placement-Ready | 7,000+ |

**XP per question:**
- Easy correct (no hints): 50 XP
- Medium correct (no hints): 100 XP
- Hard correct (no hints): 200 XP
- With hints: 50% XP

---

## 📁 Project Structure

```
placement-prep-app/
├── backend/
│   ├── main.py           # FastAPI app & all endpoints
│   ├── database.py       # SQLite database setup
│   ├── models.py         # Pydantic request/response models
│   ├── question_bank.py  # 80 curated placement questions
│   ├── ai_agent.py       # Gemini AI integration
│   ├── scheduler.py      # Reminder & alarm system
│   ├── requirements.txt
│   └── .env              # Your API keys (not committed to git)
├── frontend/
│   ├── src/
│   │   ├── pages/        # Dashboard, Daily, Question, Mock, Progress, Journal, Settings
│   │   ├── components/   # Reusable UI components
│   │   ├── hooks/        # Custom React hooks
│   │   ├── utils/        # API client, helpers
│   │   └── App.jsx
│   ├── package.json
│   └── vite.config.js
├── start.bat             # One-click launcher
└── README.md
```

---

## 🤝 Tips for Best Results

1. **Be consistent** - Even 1 hour/day beats 7 hours on Sunday
2. **Don't peek hints immediately** - Try for 20-25 minutes first
3. **Re-read errors carefully** - The AI tells you exactly what went wrong
4. **Use the Mistake Journal** - Review it every Sunday
5. **Mock Interview mode** - Do at least 2 per week

**Good luck with your placements! 🎯**
