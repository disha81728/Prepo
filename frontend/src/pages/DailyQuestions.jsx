import { useState, useEffect } from 'react'
import { useNavigate } from 'react-router-dom'
import ReactConfetti from 'react-confetti'
import toast from 'react-hot-toast'
import { Filter, Building2, Sparkles, Layers, Wand2, X } from 'lucide-react'
import { getDailyQuestions, getAllQuestions, generateQuestions } from '../utils/api'
import QuestionCard from '../components/QuestionCard'
import LoadingSpinner from '../components/LoadingSpinner'

const CATEGORIES = ['All', 'DSA', 'Core CS', 'SQL', 'Python', 'C/Java', 'Logic', 'OOP', 'LLD', 'Aptitude', 'HR & Projects']
const COMPANIES = ['All', 'Amazon', 'Google', 'Microsoft', 'Flipkart', 'TCS', 'Infosys', 'Oracle', 'Meta', 'Goldman Sachs', 'Cisco']

const SORT_OPTIONS = [
  { value: 'default', label: 'Default Order' },
  { value: 'difficulty', label: 'Difficulty' },
  { value: 'xp', label: 'XP Reward' },
  { value: 'status', label: 'Status' },
]

export default function DailyQuestions() {
  const navigate = useNavigate()
  const [mode, setMode] = useState('daily')
  const [dailyMeta, setDailyMeta] = useState({ day_number: 1, recommended_difficulty: 'Balanced' })
  const [questions, setQuestions] = useState([])
  const [loading, setLoading] = useState(true)
  const [activeCategory, setActiveCategory] = useState('All')
  const [activeCompany, setActiveCompany] = useState('All')
  const [sortBy, setSortBy] = useState('default')
  const [showConfetti, setShowConfetti] = useState(false)
  const [windowSize, setWindowSize] = useState({ width: window.innerWidth, height: window.innerHeight })

  const [genOpen, setGenOpen] = useState(false)
  const [genCat, setGenCat] = useState('Mixed')
  const [genDiff, setGenDiff] = useState('Mixed')
  const [genCount, setGenCount] = useState(3)
  const [generating, setGenerating] = useState(false)

  const loadQuestions = (targetMode = mode) => {
    setLoading(true)
    if (targetMode === 'daily') {
      getDailyQuestions()
        .then((res) => {
          setQuestions(res?.questions || [])
          setDailyMeta({
            day_number: res?.day_number || 1,
            recommended_difficulty: res?.recommended_difficulty || 'Balanced',
          })
        })
        .catch(() => setQuestions([]))
        .finally(() => setLoading(false))
    } else {
      getAllQuestions()
        .then((res) => setQuestions(Array.isArray(res) ? res : []))
        .catch(() => setQuestions([]))
        .finally(() => setLoading(false))
    }
  }

  useEffect(() => {
    loadQuestions(mode)
  }, [mode])

  useEffect(() => {
    const handleResize = () => setWindowSize({ width: window.innerWidth, height: window.innerHeight })
    window.addEventListener('resize', handleResize)
    return () => window.removeEventListener('resize', handleResize)
  }, [])

  const handleGenerate = async () => {
    setGenerating(true)
    try {
      const res = await generateQuestions(genCat, genDiff, genCount, true)
      toast.success(res.message || 'Generated fresh questions!')
      setGenOpen(false)
      loadQuestions(mode)
    } catch {
      toast.error('Could not generate questions.')
    } finally {
      setGenerating(false)
    }
  }

  const solved = questions.filter((q) => q.status === 'solved').length
  const wrong = questions.filter((q) => q.status === 'wrong').length
  const total = questions.length || 1
  const allDone = mode === 'daily' && questions.length > 0 && solved === questions.length
  const progressPct = Math.round((solved / total) * 100)

  useEffect(() => {
    if (allDone) {
      setShowConfetti(true)
      const t = setTimeout(() => setShowConfetti(false), 5000)
      return () => clearTimeout(t)
    }
    return undefined
  }, [allDone])

  const filtered = questions
    .filter((q) => activeCategory === 'All' || q.category === activeCategory)
    .filter((q) => activeCompany === 'All' || (q.companies || []).includes(activeCompany))
    .sort((a, b) => {
      if (sortBy === 'difficulty') {
        const order = { Easy: 0, Medium: 1, Hard: 2 }
        return (order[a.difficulty] ?? 1) - (order[b.difficulty] ?? 1)
      }
      if (sortBy === 'xp') return (b.xp_reward ?? 50) - (a.xp_reward ?? 50)
      if (sortBy === 'status') {
        const order = { 'not-started': 0, wrong: 1, 'in-progress': 2, solved: 3 }
        return (order[a.status] ?? 0) - (order[b.status] ?? 0)
      }
      return 0
    })

  return (
    <div className="space-y-6 pb-12">
      {showConfetti && <ReactConfetti width={windowSize.width} height={windowSize.height} numberOfPieces={240} recycle={false} />}

      {/* Night Navy Chapter Header Panel */}
      <div className="carriage-panel carriage-navy p-6 md:p-8 space-y-5">
        <div className="flex flex-col md:flex-row md:items-start justify-between gap-5">
          <div className="space-y-3">
            <div className="flex flex-wrap items-center gap-2">
              <span className="chapter-tag chapter-tag-neutral font-mono text-xs">
                Day {String(dailyMeta.day_number).padStart(2, '0')}
              </span>
              <span className="chapter-tag chapter-tag-green text-xs">
                <Sparkles size={12} /> {dailyMeta.recommended_difficulty}
              </span>
            </div>
            <h1 className="font-chapter-serif text-3xl md:text-[36px]">
              {mode === 'daily' ? `Today’s Mixed Set (${questions.length})` : `Full Placement Bank (${questions.length})`}
            </h1>
            <p className="text-sm text-[#a1a0ab]">
              {solved} of {questions.length} solved · Aptitude, DSA, Core CS, SQL, Python, C/Java, Logic, OOP/LLD & HR
            </p>
          </div>

          <div className="flex flex-wrap items-center gap-3">
            <button
              onClick={() => setGenOpen(!genOpen)}
              className="btn-frosted-ghost text-xs flex items-center gap-1.5"
            >
              <Wand2 size={14} className="text-[#eab38a]" /> Generate Fresh
            </button>

            <div className="inline-flex p-1 rounded-[8px] bg-[#0b0b0f] border border-white/10">
              <button
                onClick={() => setMode('daily')}
                className={`px-3 py-1.5 rounded-[6px] text-xs font-medium transition-colors ${
                  mode === 'daily' ? 'bg-[#553f83] text-[#f7f7f8]' : 'text-[#a1a0ab] hover:text-[#f7f7f8]'
                }`}
              >
                Today’s Set
              </button>
              <button
                onClick={() => setMode('library')}
                className={`px-3 py-1.5 rounded-[6px] text-xs font-medium inline-flex items-center gap-1 transition-colors ${
                  mode === 'library' ? 'bg-[#553f83] text-[#f7f7f8]' : 'text-[#a1a0ab] hover:text-[#f7f7f8]'
                }`}
              >
                <Layers size={12} /> All Bank
              </button>
            </div>
          </div>
        </div>

        {/* Console Progress Strip */}
        <div className="console-window p-4 space-y-2.5">
          <div className="flex flex-wrap items-center justify-between text-xs">
            <span className="font-mono text-[#a1a0ab]">
              SOLVED: <strong className="text-[#42946e]">{solved}</strong> · RETRY: <strong className="text-[#eab38a]">{wrong}</strong> · REMAINING: <strong className="text-[#f7f7f8]">{Math.max(0, questions.length - solved)}</strong>
            </span>
            <span className="font-mono text-[#f7f7f8]">{progressPct}%</span>
          </div>
          <div className="progress-bar-track h-2">
            <div className="progress-bar-fill" style={{ width: `${progressPct}%`, backgroundColor: '#42946e' }} />
          </div>
        </div>

        {allDone && (
          <div className="p-4 rounded-[10px] bg-[#0b0b0f] border border-[#42946e]/40 text-center text-sm text-[#42946e] font-medium">
            All daily questions complete — your streak is secured for today.
          </div>
        )}
      </div>

      {/* Generator Drawer */}
      {genOpen && (
        <div className="carriage-card p-5 space-y-4 border-[#eab38a]/30">
          <div className="flex items-center justify-between">
            <div className="flex items-center gap-2 text-sm font-medium text-[#f7f7f8]">
              <Wand2 size={15} className="text-[#eab38a]" /> Generate Fresh Placement Questions
            </div>
            <button onClick={() => setGenOpen(false)} className="text-[#a1a0ab] hover:text-[#f7f7f8]">
              <X size={16} />
            </button>
          </div>
          <div className="grid sm:grid-cols-3 gap-3">
            <div>
              <label className="block text-xs text-[#a1a0ab] mb-1">Category</label>
              <select value={genCat} onChange={(e) => setGenCat(e.target.value)} className="select-glass text-xs w-full">
                <option value="Mixed">Mixed (All Stages)</option>
                {CATEGORIES.filter((c) => c !== 'All').map((c) => <option key={c} value={c}>{c}</option>)}
              </select>
            </div>
            <div>
              <label className="block text-xs text-[#a1a0ab] mb-1">Difficulty</label>
              <select value={genDiff} onChange={(e) => setGenDiff(e.target.value)} className="select-glass text-xs w-full">
                <option value="Mixed">Mixed</option>
                <option value="Easy">Easy</option>
                <option value="Medium">Medium</option>
                <option value="Hard">Hard</option>
              </select>
            </div>
            <div>
              <label className="block text-xs text-[#a1a0ab] mb-1">Count</label>
              <select value={genCount} onChange={(e) => setGenCount(Number(e.target.value))} className="select-glass text-xs w-full">
                {[1, 3, 5, 10].map((n) => <option key={n} value={n}>{n} Question{n > 1 ? 's' : ''}</option>)}
              </select>
            </div>
          </div>
          <div className="flex justify-end gap-2">
            <button onClick={() => setGenOpen(false)} className="btn-frosted-ghost h-9 text-xs px-4">Cancel</button>
            <button onClick={handleGenerate} disabled={generating} className="btn-deploy-violet h-9 text-xs px-4">
              {generating ? 'Generating...' : 'Add to Today'}
            </button>
          </div>
        </div>
      )}

      {/* Category & Company Filter Bar */}
      <div className="space-y-3">
        <div className="flex flex-wrap gap-2">
          {CATEGORIES.map((cat) => {
            const active = activeCategory === cat
            return (
              <button
                key={cat}
                onClick={() => setActiveCategory(cat)}
                className={`px-3 py-1.5 rounded-[8px] text-xs font-medium border transition-colors ${
                  active
                    ? 'bg-[#553f83]/30 text-[#a78bfa] border-[#a78bfa]/40'
                    : 'bg-[#1c1a28] text-[#a1a0ab] border-white/10 hover:text-[#f7f7f8]'
                }`}
              >
                {cat}
                {cat !== 'All' && (
                  <span className="ml-1 font-mono text-[11px] opacity-60">
                    ({questions.filter((q) => q.category === cat).length})
                  </span>
                )}
              </button>
            )
          })}
        </div>

        <div className="flex flex-wrap items-center justify-between gap-3">
          <div className="flex items-center gap-2">
            <Building2 size={14} className="text-[#a1a0ab]" />
            <select value={activeCompany} onChange={(e) => setActiveCompany(e.target.value)} className="select-glass text-xs">
              {COMPANIES.map((c) => (
                <option key={c} value={c}>{c === 'All' ? 'All Companies' : c}</option>
              ))}
            </select>
          </div>

          <div className="flex items-center gap-2">
            <Filter size={14} className="text-[#a1a0ab]" />
            <select value={sortBy} onChange={(e) => setSortBy(e.target.value)} className="select-glass text-xs">
              {SORT_OPTIONS.map((o) => (
                <option key={o.value} value={o.value}>{o.label}</option>
              ))}
            </select>
          </div>
        </div>
      </div>

      {/* Question Rows */}
      {loading ? (
        <LoadingSpinner label="Loading station queue..." />
      ) : (
        <div className="space-y-3">
          {filtered.map((q, i) => (
            <QuestionCard
              key={q.id}
              question={q}
              index={i + 1}
              onClick={() => navigate(`/question/${q.id}`)}
            />
          ))}
          {filtered.length === 0 && (
            <div className="carriage-card p-12 text-center text-[#a1a0ab]">
              <p className="font-medium text-[#f7f7f8]">No questions match those filters</p>
              <p className="text-xs mt-1">Switch Category or Company back to All, or generate fresh drills.</p>
            </div>
          )}
        </div>
      )}
    </div>
  )
}
