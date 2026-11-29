import { useState, useEffect, useRef } from 'react'
import { useParams, useNavigate } from 'react-router-dom'
import Editor from '@monaco-editor/react'
import toast from 'react-hot-toast'
import {
  ChevronLeft, ChevronRight, Lightbulb, CheckCircle2,
  XCircle, AlertTriangle, Code, Send, Play, Clock,
  Tag, Building2, Eye, EyeOff, BookOpen
} from 'lucide-react'
import {
  getQuestionById, getDailyQuestions, runCode,
  submitCode, submitMCQ, submitTheory
} from '../utils/api'
import HintPanel from '../components/HintPanel'
import ConceptCard from '../components/ConceptCard'
import LoadingSpinner from '../components/LoadingSpinner'

const DIFF_CLASS = { Easy: 'badge-easy', Medium: 'badge-medium', Hard: 'badge-hard' }

export default function QuestionView() {
  const { id } = useParams()
  const navigate = useNavigate()

  const [question, setQuestion] = useState(null)
  const [dailyIds, setDailyIds] = useState([])
  const [loading, setLoading] = useState(true)

  const [code, setCode] = useState('')
  const [selectedOption, setSelectedOption] = useState(null)
  const [theoryAnswer, setTheoryAnswer] = useState('')
  const [submitted, setSubmitted] = useState(false)
  const [result, setResult] = useState(null)
  const [output, setOutput] = useState('')
  const [running, setRunning] = useState(false)
  const [submitting, setSubmitting] = useState(false)
  const [hintOpen, setHintOpen] = useState(false)
  const [hintsUsed, setHintsUsed] = useState(0)
  const [elapsed, setElapsed] = useState(0)
  const [showSolution, setShowSolution] = useState(true)
  const timerRef = useRef(null)

  useEffect(() => {
    setLoading(true)
    Promise.all([
      getQuestionById(id),
      getDailyQuestions().catch(() => ({ questions: [] })),
    ])
      .then(([q, daily]) => {
        setQuestion(q)
        setDailyIds((daily?.questions || []).map((item) => item.id))
        setCode(q.starter_code || '')
        setSelectedOption(null)
        setTheoryAnswer('')
        setSubmitted(false)
        setResult(null)
        setOutput('')
        setElapsed(0)
        setHintsUsed(0)
        setShowSolution(true)
        setHintOpen(false)
      })
      .catch(() => toast.error('Question not found.'))
      .finally(() => setLoading(false))
  }, [id])

  useEffect(() => {
    timerRef.current = setInterval(() => setElapsed((e) => e + 1), 1000)
    return () => clearInterval(timerRef.current)
  }, [id])

  const formatTime = (s) => `${String(Math.floor(s / 60)).padStart(2, '0')}:${String(s % 60).padStart(2, '0')}`

  if (loading || !question) {
    return <LoadingSpinner label="Opening workspace console..." />
  }

  const qType = question.question_type || 'coding'
  const isSQL = question.category === 'SQL' && qType === 'coding'

  const handleRun = async () => {
    setRunning(true)
    setOutput('Running test cases...')
    try {
      const res = await runCode(question.id, code, isSQL ? 'sql' : 'python')
      setOutput(res?.output || 'Done.')
    } catch {
      setOutput('Could not reach backend runner.')
    } finally {
      setRunning(false)
    }
  }

  const handleSubmit = async () => {
    setSubmitting(true)
    clearInterval(timerRef.current)
    try {
      let normalized = null
      if (qType === 'coding') {
        const res = await submitCode(question.id, code, isSQL ? 'sql' : 'python', elapsed, hintsUsed)
        normalized = {
          correct: res.is_correct,
          score: res.score,
          summary: res.feedback,
          right: res.what_you_did_right || [],
          wrong: res.what_went_wrong || [],
          suggestions: res.suggestions || [],
          xpEarned: res.xp_earned || 0,
          solutionCode: res.solution_code || question.solution_code,
          solutionExplanation: res.solution_explanation || question.solution_explanation,
        }
      } else if (qType === 'mcq') {
        const chosenText = question.options?.[selectedOption] ?? String(selectedOption)
        const res = await submitMCQ(question.id, chosenText, elapsed, hintsUsed)
        normalized = {
          correct: res.is_correct,
          score: res.is_correct ? 100 : 0,
          summary: res.explanation,
          correctAnswer: res.correct_answer,
          right: res.is_correct ? ['Selected the right option.'] : [],
          wrong: res.is_correct ? [] : [`Correct option: ${res.correct_answer}`],
          suggestions: res.concept_reminder ? [res.concept_reminder] : [],
          xpEarned: res.xp_earned || 0,
          solutionExplanation: res.explanation || question.solution_explanation,
        }
      } else {
        const res = await submitTheory(question.id, theoryAnswer, elapsed, hintsUsed)
        normalized = {
          correct: res.is_correct,
          score: (res.score || 0) * 10,
          summary: res.feedback,
          right: res.good_points || [],
          wrong: res.key_points_missed || [],
          suggestions: [],
          xpEarned: res.xp_earned || 0,
          solutionExplanation: res.solution_explanation || question.solution_explanation,
        }
      }

      setResult(normalized)
      setSubmitted(true)
      window.dispatchEvent(new Event('prepmaster-refresh'))
      if (normalized.correct) {
        toast.success(`Passed! +${normalized.xpEarned} XP`)
      } else {
        toast.error('Logged to Mistake Journal for spaced review.')
      }
    } catch {
      toast.error('Submission failed.')
    } finally {
      setSubmitting(false)
    }
  }

  const currentIdx = dailyIds.indexOf(question.id)
  const prevId = currentIdx > 0 ? dailyIds[currentIdx - 1] : null
  const nextId = currentIdx >= 0 && currentIdx < dailyIds.length - 1 ? dailyIds[currentIdx + 1] : null

  return (
    <div className="space-y-5 pb-12">
      {/* Workspace Top Bar */}
      <div className="flex flex-wrap items-center justify-between gap-3 pb-3 border-b border-white/10">
        <div className="flex items-center gap-3">
          <button
            onClick={() => navigate('/daily')}
            className="flex items-center gap-1 text-sm text-[#a1a0ab] hover:text-[#f7f7f8] transition-colors"
          >
            <ChevronLeft size={16} /> Back to Queue
          </button>
          <span className="text-[#6b7280]">|</span>
          <span className="font-mono text-xs text-[#a1a0ab]">
            {currentIdx >= 0 ? `${currentIdx + 1} / ${dailyIds.length}` : question.id}
          </span>
        </div>

        <div className="flex items-center gap-2.5">
          <div className="flex items-center gap-1.5 px-3 py-1.5 rounded-[6px] font-mono text-xs bg-[#0b0b0f] border border-white/10 text-[#a1a0ab]">
            <Clock size={13} /> {formatTime(elapsed)}
          </div>
          <div className="px-3 py-1.5 rounded-[6px] font-mono text-xs bg-[#0b0b0f] border border-white/10 text-[#a78bfa]">
            +{question.xp_reward} XP
          </div>
          <button
            onClick={() => setHintOpen(!hintOpen)}
            className="btn-frosted-ghost h-9 px-3.5 text-xs flex items-center gap-1.5"
          >
            <Lightbulb size={14} className="text-[#eab38a]" /> AI Mentor {hintsUsed > 0 && `(${hintsUsed})`}
          </button>
        </div>
      </div>

      {/* Main Split Workspace */}
      <div className="flex flex-col lg:flex-row gap-5">
        {/* LEFT PANE */}
        <div className="flex-1 space-y-4 min-w-0">
          <div className="carriage-panel carriage-navy p-6 space-y-3">
            <div className="flex flex-wrap items-start justify-between gap-3">
              <h1 className="font-chapter-serif text-2xl md:text-[32px] leading-tight">{question.title}</h1>
              <div className="flex flex-wrap gap-2">
                <span className={`text-xs font-medium px-2.5 py-1 rounded-[6px] ${DIFF_CLASS[question.difficulty] || 'badge-medium'}`}>
                  {question.difficulty}
                </span>
                <span className="chapter-tag chapter-tag-neutral py-1 px-2.5 text-xs">
                  {question.category} · {question.sub_category}
                </span>
              </div>
            </div>

            {question.companies?.length > 0 && (
              <div className="flex flex-wrap gap-1.5 pt-1">
                {question.companies.map((c) => (
                  <span key={c} className="inline-flex items-center gap-1 text-xs px-2.5 py-0.5 rounded-[6px] bg-[#0b0b0f] text-[#a1a0ab] border border-white/10">
                    <Building2 size={10} /> {c}
                  </span>
                ))}
              </div>
            )}
          </div>

          <ConceptCard concept={question.concept_background} pattern={question.pattern} />

          <div className="carriage-card p-6 space-y-3">
            <div className="text-xs font-mono uppercase tracking-wider text-[#6b7280]">Problem Statement</div>
            <div className="text-[#f7f7f8]/90 leading-relaxed text-[15px] whitespace-pre-wrap">{question.description}</div>
          </div>

          {question.examples?.length > 0 && (
            <div className="console-window p-5 space-y-4">
              <div className="text-xs font-mono uppercase tracking-wider text-[#6b7280]">Examples</div>
              {question.examples.map((ex, i) => (
                <div key={i} className="space-y-2">
                  <div className="text-xs text-[#a1a0ab]">Case {i + 1}</div>
                  <div className="grid sm:grid-cols-2 gap-3">
                    <div className="p-3 rounded-[6px] bg-[#1c1a28] border border-white/10 font-mono text-xs text-[#f7f7f8]">
                      <span className="text-[#6b7280] block mb-1">Input</span>
                      {ex.input}
                    </div>
                    <div className="p-3 rounded-[6px] bg-[#1c1a28] border border-white/10 font-mono text-xs text-[#42946e]">
                      <span className="text-[#6b7280] block mb-1">Output</span>
                      {ex.output}
                    </div>
                  </div>
                  {ex.explanation && <div className="text-xs text-[#a1a0ab] italic">{ex.explanation}</div>}
                </div>
              ))}
            </div>
          )}

          {question.constraints?.length > 0 && (
            <div className="carriage-card p-5 space-y-2">
              <div className="text-xs font-mono uppercase tracking-wider text-[#6b7280]">Constraints</div>
              <ul className="space-y-1 text-sm text-[#a1a0ab]">
                {question.constraints.map((c, i) => (
                  <li key={i}>• {c}</li>
                ))}
              </ul>
            </div>
          )}

          {/* MCQ */}
          {qType === 'mcq' && (
            <div className="carriage-card p-6 space-y-3">
              <div className="text-xs font-mono uppercase tracking-wider text-[#6b7280]">Select Answer</div>
              {(question.options || []).map((opt, i) => {
                let extraClass = ''
                if (submitted && result) {
                  if (opt === result.correctAnswer) extraClass = 'correct'
                  else if (i === selectedOption && opt !== result.correctAnswer) extraClass = 'wrong'
                } else if (i === selectedOption) {
                  extraClass = 'selected'
                }
                return (
                  <div
                    key={i}
                    className={`mcq-option ${extraClass}`}
                    onClick={() => !submitted && setSelectedOption(i)}
                  >
                    <span className="text-sm text-[#f7f7f8] flex-1">{opt}</span>
                    {submitted && result && opt === result.correctAnswer && <CheckCircle2 size={16} className="text-[#42946e]" />}
                    {submitted && result && i === selectedOption && opt !== result.correctAnswer && <XCircle size={16} className="text-[#ef4444]" />}
                  </div>
                )
              })}

              {!submitted && (
                <button
                  onClick={handleSubmit}
                  disabled={selectedOption === null || submitting}
                  className="btn-deploy-violet w-full py-3 text-sm flex items-center justify-center gap-2 disabled:opacity-40"
                >
                  <Send size={15} /> {submitting ? 'Checking...' : 'Submit Answer'}
                </button>
              )}
            </div>
          )}

          {/* Theory */}
          {qType === 'theory' && (
            <div className="carriage-card p-6 space-y-3">
              <div className="text-xs font-mono uppercase tracking-wider text-[#6b7280]">Your Explanation</div>
              <textarea
                value={theoryAnswer}
                onChange={(e) => setTheoryAnswer(e.target.value)}
                disabled={submitted}
                placeholder="Write a clear explanation covering key concepts, steps, and trade-offs..."
                className="input-glass resize-none text-sm leading-relaxed"
                rows={7}
              />
              {!submitted && (
                <button
                  onClick={handleSubmit}
                  disabled={!theoryAnswer.trim() || submitting}
                  className="btn-deploy-violet w-full py-3 text-sm flex items-center justify-center gap-2 disabled:opacity-40"
                >
                  <Send size={15} /> {submitting ? 'Evaluating...' : 'Submit Explanation'}
                </button>
              )}
            </div>
          )}

          {/* Evaluation & Explanatory Solution */}
          {submitted && result && (
            <div className="carriage-card overflow-hidden">
              <div
                className="p-5 flex flex-wrap items-center justify-between gap-3 border-b border-white/10"
                style={{ backgroundColor: result.correct ? '#1f2b2e' : '#251823' }}
              >
                <div className="flex items-center gap-3">
                  {result.correct ? <CheckCircle2 size={24} className="text-[#42946e]" /> : <XCircle size={24} className="text-[#eab38a]" />}
                  <div>
                    <div className="font-semibold text-[#f7f7f8]">
                      {result.correct ? `Passed · +${result.xpEarned} XP` : 'Needs Review · Added to Mistake Journal'}
                    </div>
                    <div className="font-mono text-xs text-[#a1a0ab]">Score: {result.score}%</div>
                  </div>
                </div>
                <button onClick={() => setShowSolution(!showSolution)} className="btn-frosted-ghost h-9 text-xs px-3 flex items-center gap-1.5">
                  {showSolution ? <EyeOff size={13} /> : <Eye size={13} />}
                  {showSolution ? 'Hide' : 'Show'} Solution
                </button>
              </div>

              <div className="p-6 space-y-5">
                {result.summary && (
                  <div className="p-3.5 rounded-[8px] bg-[#0b0b0f] border border-white/10 text-sm text-[#f7f7f8]/90">
                    {result.summary}
                  </div>
                )}

                {result.right?.length > 0 && (
                  <div className="space-y-1">
                    <div className="text-xs font-mono uppercase text-[#42946e]">What You Did Right</div>
                    {result.right.map((r, i) => (
                      <div key={i} className="text-sm text-[#a1a0ab]">✓ {r}</div>
                    ))}
                  </div>
                )}

                {result.wrong?.length > 0 && (
                  <div className="space-y-1">
                    <div className="text-xs font-mono uppercase text-[#eab38a]">What Went Wrong / Missed</div>
                    {result.wrong.map((w, i) => (
                      <div key={i} className="text-sm text-[#a1a0ab]">✗ {w}</div>
                    ))}
                  </div>
                )}

                {result.suggestions?.length > 0 && (
                  <div className="space-y-1">
                    <div className="text-xs font-mono uppercase text-[#a78bfa] flex items-center gap-1.5">
                      <AlertTriangle size={12} /> Suggestions
                    </div>
                    {result.suggestions.map((s, i) => (
                      <div key={i} className="text-sm text-[#a1a0ab]">• {s}</div>
                    ))}
                  </div>
                )}

                {showSolution && (
                  <div className="space-y-4 pt-4 border-t border-white/10">
                    {result.solutionExplanation && (
                      <div className="space-y-2">
                        <div className="text-xs font-mono uppercase text-[#a78bfa] flex items-center gap-1.5">
                          <BookOpen size={13} /> Explanatory Solution
                        </div>
                        <div className="p-4 rounded-[8px] bg-[#0b0b0f] border border-white/10 text-sm text-[#f7f7f8]/90 leading-relaxed whitespace-pre-wrap">
                          {result.solutionExplanation}
                        </div>
                      </div>
                    )}

                    {result.solutionCode && (
                      <div className="space-y-2">
                        <div className="text-xs font-mono uppercase text-[#6b7280]">Reference Implementation</div>
                        <pre className="p-4 rounded-[8px] bg-[#0b0b0f] border border-white/10 font-mono text-xs text-[#42946e] overflow-x-auto leading-relaxed">
                          {result.solutionCode}
                        </pre>
                      </div>
                    )}

                    <div className="flex flex-wrap gap-2">
                      {question.time_complexity !== 'N/A' && (
                        <span className="chapter-tag chapter-tag-neutral text-xs font-mono">Time: {question.time_complexity}</span>
                      )}
                      {question.space_complexity !== 'N/A' && (
                        <span className="chapter-tag chapter-tag-green text-xs font-mono">Space: {question.space_complexity}</span>
                      )}
                      {question.pattern && (
                        <span className="chapter-tag chapter-tag-peach text-xs">
                          <Tag size={11} /> {question.pattern}
                        </span>
                      )}
                    </div>
                  </div>
                )}
              </div>
            </div>
          )}

          {/* Prev / Next Navigation */}
          <div className="flex items-center justify-between pt-2">
            <button
              onClick={() => prevId && navigate(`/question/${prevId}`)}
              disabled={!prevId}
              className="btn-frosted-ghost h-10 px-4 text-xs flex items-center gap-1.5 disabled:opacity-30"
            >
              <ChevronLeft size={15} /> Previous
            </button>
            <button
              onClick={() => nextId && navigate(`/question/${nextId}`)}
              disabled={!nextId}
              className="btn-deploy-violet h-10 px-4 text-xs flex items-center gap-1.5 disabled:opacity-30"
            >
              Next <ChevronRight size={15} />
            </button>
          </div>
        </div>

        {/* RIGHT PANE: CONSOLE CODE EDITOR */}
        {qType === 'coding' && (
          <div className="lg:w-[460px] xl:w-[540px] space-y-4 flex-shrink-0">
            <div className="console-window p-4 space-y-3">
              <div className="flex items-center justify-between">
                <div className="flex items-center gap-2 text-xs font-mono text-[#a1a0ab]">
                  <Code size={14} className="text-[#a78bfa]" />
                  <span>{isSQL ? 'query.sql' : 'solution.py'}</span>
                </div>
                <span className="text-xs font-mono text-[#6b7280]">{isSQL ? 'SQL' : 'Python 3.12'}</span>
              </div>

              <div className="code-editor-container">
                <Editor
                  height="400px"
                  language={isSQL ? 'sql' : 'python'}
                  theme="vs-dark"
                  value={code}
                  onChange={(v) => setCode(v || '')}
                  options={{
                    fontSize: 13,
                    minimap: { enabled: false },
                    scrollBeyondLastLine: false,
                    padding: { top: 12, bottom: 12 },
                    automaticLayout: true,
                  }}
                />
              </div>

              <div className="flex gap-3">
                <button
                  onClick={handleRun}
                  disabled={running}
                  className="btn-frosted-ghost flex-1 flex items-center justify-center gap-2 text-xs"
                >
                  <Play size={13} className="text-[#42946e]" /> {running ? 'Running...' : 'Run Tests'}
                </button>
                <button
                  onClick={handleSubmit}
                  disabled={submitting}
                  className="btn-deploy-violet flex-1 h-[44px] flex items-center justify-center gap-2 text-xs"
                >
                  <Send size={13} /> {submitting ? 'Grading...' : submitted ? 'Re-Submit' : 'Submit Code'}
                </button>
              </div>
            </div>

            {output && (
              <div className="console-window p-4 space-y-2">
                <div className="text-xs font-mono uppercase text-[#6b7280]">Console Output</div>
                <div className="code-output">{output}</div>
              </div>
            )}
          </div>
        )}
      </div>

      {hintOpen && (
        <HintPanel
          questionId={question.id}
          currentCode={code}
          localHints={question.hints || []}
          conceptBackground={question.concept_background || ''}
          onClose={() => setHintOpen(false)}
          onHintUsed={() => setHintsUsed((h) => h + 1)}
        />
      )}
    </div>
  )
}
