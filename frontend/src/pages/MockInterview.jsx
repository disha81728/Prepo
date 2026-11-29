import { useState, useRef } from 'react'
import Editor from '@monaco-editor/react'
import toast from 'react-hot-toast'
import {
  Timer as TimerIcon, Lock, Play, CheckCircle2, XCircle,
  ChevronLeft, ChevronRight, Flag, Eye, EyeOff, RotateCcw
} from 'lucide-react'
import Timer from '../components/Timer'
import ConceptCard from '../components/ConceptCard'
import { getMockQuestions, submitCode, submitMCQ, submitTheory } from '../utils/api'

const DIFFICULTIES = ['Mixed', 'Easy', 'Medium', 'Hard']
const CATEGORIES = ['All', 'DSA', 'Core CS', 'SQL', 'Python', 'C/Java', 'Logic', 'OOP', 'LLD', 'Aptitude', 'HR & Projects']
const DURATIONS = [
  { label: '30 min', minutes: 30 },
  { label: '45 min', minutes: 45 },
  { label: '60 min', minutes: 60 },
]

function getCompanyReadiness(scorePct) {
  if (scorePct >= 85) return { tier: 'FAANG / Top Product (Google, Amazon, Microsoft)', badge: 'SDE-1 Ready', color: '#42946e' }
  if (scorePct >= 70) return { tier: 'Tier-1 Product (Flipkart, Atlassian, Adobe)', badge: 'Strong Contender', color: '#a78bfa' }
  if (scorePct >= 50) return { tier: 'Service Prime / Mid-Product (TCS Prime, Infosys SP)', badge: 'Solid Foundation', color: '#eab38a' }
  return { tier: 'Focus on Core DSA & Fundamentals', badge: 'Building Momentum', color: '#a1a0ab' }
}

export default function MockInterview() {
  const [phase, setPhase] = useState('setup')
  const [difficulty, setDifficulty] = useState('Mixed')
  const [category, setCategory] = useState('All')
  const [durationMin, setDurationMin] = useState(45)
  const [questionCount, setQuestionCount] = useState(10)
  const [loading, setLoading] = useState(false)

  const [questions, setQuestions] = useState([])
  const [currentIndex, setCurrentIndex] = useState(0)
  const [answers, setAnswers] = useState({})
  const [timePerQuestion, setTimePerQuestion] = useState({})
  const [results, setResults] = useState([])
  const [expandedSol, setExpandedSol] = useState({})
  const questionStartRef = useRef(Date.now())

  const recordTimeForCurrent = () => {
    const q = questions[currentIndex]
    if (!q) return
    const delta = Math.round((Date.now() - questionStartRef.current) / 1000)
    setTimePerQuestion((prev) => ({ ...prev, [q.id]: (prev[q.id] || 0) + delta }))
    questionStartRef.current = Date.now()
  }

  const startMock = async () => {
    setLoading(true)
    try {
      const res = await getMockQuestions(difficulty, category, questionCount)
      const list = res?.questions || []
      if (!list.length) {
        toast.error('No questions matched that filter.')
        setLoading(false)
        return
      }
      const initialAnswers = {}
      list.forEach((q) => {
        initialAnswers[q.id] = q.question_type === 'coding' ? (q.starter_code || '') : ''
      })
      setQuestions(list)
      setAnswers(initialAnswers)
      setTimePerQuestion({})
      setResults([])
      setCurrentIndex(0)
      questionStartRef.current = Date.now()
      setPhase('active')
    } catch {
      toast.error('Could not start mock interview.')
    } finally {
      setLoading(false)
    }
  }

  const goToQuestion = (idx) => {
    recordTimeForCurrent()
    setCurrentIndex(idx)
  }

  const finishInterview = async () => {
    recordTimeForCurrent()
    setLoading(true)
    const evaluated = []
    for (const q of questions) {
      const ans = answers[q.id]
      const tSec = timePerQuestion[q.id] || 0
      try {
        if (!ans || (typeof ans === 'string' && !ans.trim())) {
          evaluated.push({ question: q, is_correct: false, score: 0, feedback: 'Not attempted.', time: tSec })
          continue
        }
        if (q.question_type === 'coding') {
          const r = await submitCode(q.id, ans, q.category === 'SQL' ? 'sql' : 'python', tSec, 0)
          evaluated.push({ question: q, ...r, time: tSec })
        } else if (q.question_type === 'mcq') {
          const r = await submitMCQ(q.id, ans, tSec, 0)
          evaluated.push({ question: q, score: r.is_correct ? 100 : 0, feedback: r.explanation, ...r, time: tSec })
        } else {
          const r = await submitTheory(q.id, ans, tSec, 0)
          evaluated.push({ question: q, score: (r.score || 0) * 10, ...r, time: tSec })
        }
      } catch {
        evaluated.push({ question: q, is_correct: false, score: 0, feedback: 'Evaluation error.', time: tSec })
      }
    }
    setResults(evaluated)
    setLoading(false)
    setPhase('report')
    toast.success('Mock interview graded.')
  }

  if (phase === 'setup') {
    return (
      <div className="space-y-6 pb-12">
        <div className="carriage-panel carriage-navy p-6 md:p-8 space-y-6">
          <div className="space-y-2">
            <span className="chapter-tag chapter-tag-peach text-xs">
              <TimerIcon size={13} /> Timed Assessment Simulation
            </span>
            <h1 className="font-chapter-serif text-3xl md:text-[36px]">Mock Interview Round</h1>
            <p className="text-sm text-[#a1a0ab]">
              Strict countdown clock, locked hints, and full engineering review after completion.
            </p>
          </div>

          <div className="console-window p-6 space-y-6">
            <div>
              <label className="block text-xs font-mono uppercase text-[#6b7280] mb-2.5">Difficulty</label>
              <div className="grid grid-cols-2 sm:grid-cols-4 gap-2.5">
                {DIFFICULTIES.map((d) => (
                  <button
                    key={d}
                    onClick={() => setDifficulty(d)}
                    className={`py-2.5 px-4 rounded-[8px] text-sm font-medium border transition-colors ${
                      difficulty === d
                        ? 'bg-[#553f83]/30 text-[#a78bfa] border-[#a78bfa]/50'
                        : 'bg-[#1c1a28] text-[#a1a0ab] border-white/10 hover:text-[#f7f7f8]'
                    }`}
                  >
                    {d}
                  </button>
                ))}
              </div>
            </div>

            <div>
              <label className="block text-xs font-mono uppercase text-[#6b7280] mb-2.5">Topic Focus</label>
              <div className="flex flex-wrap gap-2">
                {CATEGORIES.map((c) => (
                  <button
                    key={c}
                    onClick={() => setCategory(c)}
                    className={`py-1.5 px-3 rounded-[8px] text-xs font-medium border transition-colors ${
                      category === c
                        ? 'bg-[#42946e]/15 text-[#42946e] border-[#42946e]/40'
                        : 'bg-[#1c1a28] text-[#a1a0ab] border-white/10 hover:text-[#f7f7f8]'
                    }`}
                  >
                    {c}
                  </button>
                ))}
              </div>
            </div>

            <div className="grid sm:grid-cols-2 gap-5">
              <div>
                <label className="block text-xs font-mono uppercase text-[#6b7280] mb-2.5">Time Limit</label>
                <div className="grid grid-cols-3 gap-2">
                  {DURATIONS.map((dur) => (
                    <button
                      key={dur.minutes}
                      onClick={() => setDurationMin(dur.minutes)}
                      className={`py-2 rounded-[8px] text-xs font-medium border ${
                        durationMin === dur.minutes
                          ? 'bg-[#553f83]/30 text-[#a78bfa] border-[#a78bfa]/50'
                          : 'bg-[#1c1a28] text-[#a1a0ab] border-white/10'
                      }`}
                    >
                      {dur.label}
                    </button>
                  ))}
                </div>
              </div>

              <div>
                <label className="block text-xs font-mono uppercase text-[#6b7280] mb-2.5">Question Count</label>
                <div className="grid grid-cols-2 gap-2">
                  {[5, 10].map((cnt) => (
                    <button
                      key={cnt}
                      onClick={() => setQuestionCount(cnt)}
                      className={`py-2 rounded-[8px] text-xs font-medium border ${
                        questionCount === cnt
                          ? 'bg-[#553f83]/30 text-[#a78bfa] border-[#a78bfa]/50'
                          : 'bg-[#1c1a28] text-[#a1a0ab] border-white/10'
                      }`}
                    >
                      {cnt} Questions
                    </button>
                  ))}
                </div>
              </div>
            </div>

            <div className="p-4 rounded-[8px] bg-[#1c1a28] border border-white/10 flex items-start gap-3 text-xs text-[#a1a0ab]">
              <Lock size={15} className="text-[#eab38a] flex-shrink-0 mt-0.5" />
              <span>AI Mentor hints and concept cards remain hidden until you submit the interview.</span>
            </div>

            <button
              onClick={startMock}
              disabled={loading}
              className="btn-deploy-violet w-full h-[52px] text-base flex items-center justify-center gap-2"
            >
              <Play size={16} />
              {loading ? 'Preparing Round...' : `Begin ${durationMin}-Minute Mock Round`}
            </button>
          </div>
        </div>
      </div>
    )
  }

  if (phase === 'active') {
    const q = questions[currentIndex]
    const currentAns = answers[q.id] ?? ''

    return (
      <div className="space-y-5 pb-12">
        <div className="console-window p-4 flex flex-wrap items-center justify-between gap-4">
          <div className="flex items-center gap-3">
            <span className="font-mono text-sm text-[#f7f7f8]">Question {currentIndex + 1} / {questions.length}</span>
            <span className="chapter-tag chapter-tag-peach text-xs py-1 px-2.5">
              <Lock size={11} /> Hints Locked
            </span>
          </div>

          <div className="flex items-center gap-3">
            <Timer initialSeconds={durationMin * 60} running={!loading} onExpire={finishInterview} />
            <button onClick={finishInterview} disabled={loading} className="btn-deploy-violet px-4 py-2 text-xs flex items-center gap-1.5">
              <Flag size={13} /> {loading ? 'Grading...' : 'Finish Round'}
            </button>
          </div>
        </div>

        <div className="flex flex-wrap gap-2">
          {questions.map((item, idx) => {
            const hasAns = Boolean(answers[item.id] && String(answers[item.id]).trim() && answers[item.id] !== item.starter_code)
            const active = idx === currentIndex
            return (
              <button
                key={item.id}
                onClick={() => goToQuestion(idx)}
                className={`w-9 h-9 rounded-[6px] font-mono text-xs border transition-colors ${
                  active
                    ? 'bg-[#553f83] text-[#f7f7f8] border-[#a78bfa]'
                    : hasAns
                    ? 'bg-[#42946e]/15 text-[#42946e] border-[#42946e]/40'
                    : 'bg-[#0b0b0f] text-[#a1a0ab] border-white/10'
                }`}
              >
                {idx + 1}
              </button>
            )
          })}
        </div>

        <div className="grid lg:grid-cols-2 gap-5">
          <div className="carriage-card p-6 space-y-4">
            <div className="flex flex-wrap items-center justify-between gap-2">
              <h2 className="font-chapter-serif text-2xl">{q.title}</h2>
              <span className="chapter-tag chapter-tag-neutral text-xs py-0.5 px-2">{q.category} · {q.difficulty}</span>
            </div>
            <div className="text-sm text-[#f7f7f8]/90 leading-relaxed whitespace-pre-wrap">{q.description}</div>
            {q.examples?.length > 0 && (
              <div className="space-y-2 pt-2">
                {q.examples.map((ex, i) => (
                  <div key={i} className="p-3 rounded-[8px] bg-[#0b0b0f] border border-white/10 font-mono text-xs space-y-1">
                    <div className="text-[#a1a0ab]">Input: {ex.input}</div>
                    <div className="text-[#42946e]">Output: {ex.output}</div>
                  </div>
                ))}
              </div>
            )}
          </div>

          <div className="console-window p-5 flex flex-col justify-between space-y-4">
            {q.question_type === 'coding' && (
              <div className="code-editor-container">
                <Editor
                  height="380px"
                  language={q.category === 'SQL' ? 'sql' : 'python'}
                  theme="vs-dark"
                  value={currentAns}
                  onChange={(val) => setAnswers((prev) => ({ ...prev, [q.id]: val || '' }))}
                  options={{ fontSize: 13, minimap: { enabled: false }, automaticLayout: true }}
                />
              </div>
            )}
            {q.question_type === 'mcq' && (
              <div className="space-y-2.5">
                {(q.options || []).map((opt, idx) => (
                  <div
                    key={idx}
                    onClick={() => setAnswers((prev) => ({ ...prev, [q.id]: opt }))}
                    className={`mcq-option ${currentAns === opt ? 'selected' : ''}`}
                  >
                    <span className="text-sm text-[#f7f7f8]">{opt}</span>
                  </div>
                ))}
              </div>
            )}
            {q.question_type === 'theory' && (
              <textarea
                rows={12}
                value={currentAns}
                onChange={(e) => setAnswers((prev) => ({ ...prev, [q.id]: e.target.value }))}
                placeholder="Write your full structured explanation..."
                className="input-glass text-sm leading-relaxed resize-none"
              />
            )}

            <div className="flex items-center justify-between pt-2">
              <button
                onClick={() => currentIndex > 0 && goToQuestion(currentIndex - 1)}
                disabled={currentIndex === 0}
                className="btn-frosted-ghost h-9 text-xs px-3 flex items-center gap-1 disabled:opacity-30"
              >
                <ChevronLeft size={14} /> Prev
              </button>
              <button
                onClick={() => currentIndex < questions.length - 1 && goToQuestion(currentIndex + 1)}
                disabled={currentIndex === questions.length - 1}
                className="btn-deploy-violet h-9 text-xs px-3.5 flex items-center gap-1 disabled:opacity-30"
              >
                Next <ChevronRight size={14} />
              </button>
            </div>
          </div>
        </div>
      </div>
    )
  }

  const correctCount = results.filter((r) => r.is_correct).length
  const avgScore = results.length
    ? Math.round(results.reduce((acc, r) => acc + (r.score ?? (r.is_correct ? 100 : 0)), 0) / results.length)
    : 0
  const readiness = getCompanyReadiness(avgScore)

  return (
    <div className="space-y-6 pb-12">
      <div className="carriage-panel carriage-pine p-6 md:p-8 flex flex-wrap items-center justify-between gap-4">
        <div>
          <h1 className="font-chapter-serif text-3xl">Mock Interview Report Card</h1>
          <p className="text-sm text-[#a1a0ab] mt-1">Post-round evaluation and full solutions revealed below.</p>
        </div>
        <button onClick={() => setPhase('setup')} className="btn-deploy-violet px-4 py-2.5 text-sm flex items-center gap-2">
          <RotateCcw size={14} /> Take Another Mock
        </button>
      </div>

      <div className="grid sm:grid-cols-3 gap-4">
        <div className="carriage-card p-5 text-center">
          <div className="text-3xl font-mono text-[#f7f7f8]">{avgScore}%</div>
          <div className="text-xs text-[#a1a0ab] mt-1">Overall Score</div>
        </div>
        <div className="carriage-card p-5 text-center">
          <div className="text-3xl font-mono text-[#42946e]">{correctCount}/{results.length}</div>
          <div className="text-xs text-[#a1a0ab] mt-1">Passed</div>
        </div>
        <div className="carriage-card p-5 text-center">
          <div className="text-sm font-semibold" style={{ color: readiness.color }}>{readiness.badge}</div>
          <div className="text-xs text-[#a1a0ab] mt-1">{readiness.tier}</div>
        </div>
      </div>

      <div className="space-y-4">
        {results.map((item, idx) => {
          const q = item.question
          const open = Boolean(expandedSol[q.id])
          return (
            <div key={q.id} className="carriage-card p-5 space-y-3">
              <div className="flex flex-wrap items-center justify-between gap-3">
                <div className="flex items-center gap-3">
                  {item.is_correct ? <CheckCircle2 size={20} className="text-[#42946e]" /> : <XCircle size={20} className="text-[#eab38a]" />}
                  <div>
                    <div className="font-semibold text-[#f7f7f8]">{idx + 1}. {q.title}</div>
                    <div className="font-mono text-xs text-[#a1a0ab]">{q.category} · {q.difficulty} · {item.time}s · {item.score ?? 0}%</div>
                  </div>
                </div>
                <button
                  onClick={() => setExpandedSol((p) => ({ ...p, [q.id]: !p[q.id] }))}
                  className="btn-frosted-ghost h-8 text-xs px-3 flex items-center gap-1.5"
                >
                  {open ? <EyeOff size={13} /> : <Eye size={13} />}
                  {open ? 'Hide' : 'Solution'}
                </button>
              </div>
              {item.feedback && <p className="text-xs text-[#a1a0ab] p-3 rounded-[8px] bg-[#0b0b0f] border border-white/10">{item.feedback}</p>}
              {open && (
                <div className="space-y-3 pt-2">
                  <ConceptCard concept={q.concept_background} pattern={q.pattern} />
                  {q.solution_explanation && (
                    <div className="p-4 rounded-[8px] bg-[#0b0b0f] border border-white/10 text-xs text-[#f7f7f8]/90 whitespace-pre-wrap">
                      {q.solution_explanation}
                    </div>
                  )}
                  {q.solution_code && (
                    <pre className="p-4 rounded-[8px] bg-[#0b0b0f] border border-white/10 font-mono text-xs text-[#42946e] overflow-x-auto">
                      {q.solution_code}
                    </pre>
                  )}
                </div>
              )}
            </div>
          )
        })}
      </div>
    </div>
  )
}
