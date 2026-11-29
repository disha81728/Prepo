import { useState, useEffect } from 'react'
import { useNavigate, Link } from 'react-router-dom'
import {
  ArrowRight, CheckCircle2, Code2, Cpu, ShieldCheck,
  Terminal, Activity, GitBranch, Layers, Sparkles
} from 'lucide-react'
import {
  RadarChart, PolarGrid, PolarAngleAxis, Radar,
  ResponsiveContainer, Tooltip, BarChart, Bar, XAxis, YAxis, CartesianGrid
} from 'recharts'
import useProgress from '../hooks/useProgress'
import { getDailyQuestions, getMistakes } from '../utils/api'
import DuskHeroArtwork from '../components/DuskHeroArtwork'
import TrackRail from '../components/TrackRail'
import SplitFlapBoard from '../components/SplitFlapBoard'
import BoardingDoor from '../components/BoardingDoor'
import StationFooter from '../components/StationFooter'
import XPBar from '../components/XPBar'

const DOCK_TABS = [
  { id: 'daily', label: 'Daily 15', icon: Terminal },
  { id: 'dsa', label: 'Code Runner', icon: Code2 },
  { id: 'core', label: 'Core CS', icon: Cpu },
  { id: 'observe', label: 'Analytics', icon: Activity },
  { id: 'review', label: 'Spaced Review', icon: GitBranch },
]

const COMPANIES = ['Amazon', 'Google', 'Microsoft', 'Flipkart', 'Oracle', 'TCS', 'Infosys']

export default function Dashboard() {
  const navigate = useNavigate()
  const { progress } = useProgress(30000)
  const [daily, setDaily] = useState([])
  const [mistakes, setMistakes] = useState([])
  const [activeDock, setActiveDock] = useState('daily')

  useEffect(() => {
    getDailyQuestions().then((r) => setDaily(r?.questions || [])).catch(() => {})
    getMistakes().then((m) => setMistakes(Array.isArray(m) ? m : [])).catch(() => {})
  }, [])

  const data = progress || {
    streak: 0,
    xp: 0,
    level: 1,
    level_name: 'Beginner',
    total_solved: 0,
    total_attempted: 0,
    accuracy: 0,
    today_done: 0,
    today_total: 15,
    today_categories: [],
    category_breakdown: [],
    weekly_bar: [],
    recent_activity: [],
    recommended_difficulty: 'Balanced',
  }

  const radarData = ['DSA', 'Core CS', 'SQL', 'Python', 'C/Java', 'Logic', 'Aptitude'].map((cat) => {
    const found = (data.category_breakdown || []).find((b) => b.category === cat)
    return { subject: cat, score: found ? found.accuracy : 0 }
  })

  const splitFlapItems = [
    { label: 'STREAK', value: `${String(data.streak).padStart(2, '0')}D`, unit: 'DAYS' },
    { label: 'SOLVED', value: String(data.total_solved).padStart(4, '0'), unit: 'QNS' },
    { label: 'XP SCORE', value: String(data.xp).padStart(5, '0'), unit: 'XP' },
    { label: 'ACCURACY', value: `${Math.round(data.accuracy)}%`, unit: 'RATE' },
    { label: 'Q-BANK', value: '0127', unit: 'LIVE' },
  ]

  return (
    <div className="w-full bg-[#13111c] text-[#f7f7f8]">
      {/* ─── 1. DUSK HERO PANEL ──────────────────────────────────── */}
      <section className="px-4 pt-2 pb-16">
        <div className="relative max-w-[1380px] mx-auto rounded-[16px] border border-white/10 overflow-hidden bg-[#13111c]">
          <DuskHeroArtwork />

          <div className="relative z-10 max-w-[1160px] mx-auto px-4 md:px-8 pt-14 md:pt-20 pb-0 text-center">
            <h1 className="font-hero-serif text-[38px] sm:text-[48px] md:text-[54px] max-w-3xl mx-auto">
              Prepare for placements with quiet precision.
            </h1>

            <p className="mt-5 text-[17px] md:text-[20px] leading-[28px] text-[#a1a0ab] max-w-2xl mx-auto font-normal">
              Fifteen curated problems arrive daily across Aptitude, DSA, Core CS, SQL, and HR — graded live with step-by-step explanations and spaced repetition.
            </p>

            {/* Primary Deploy Violet + Smoked Glass CTA Pair */}
            <div className="mt-8 flex flex-wrap items-center justify-center gap-4">
              <button
                onClick={() => navigate('/daily')}
                className="btn-deploy-violet h-[58px] px-6 py-3 text-[20px] leading-[32px] tracking-[-0.2px] inline-flex items-center gap-2.5"
              >
                Start Today’s 15 <ArrowRight size={19} />
              </button>
              <button
                onClick={() => navigate('/mock')}
                className="btn-smoked-glass h-[58px] px-6 py-3 text-[20px] leading-[32px] tracking-[-0.2px] inline-flex items-center gap-2.5"
              >
                Mock Interview
              </button>
            </div>

            {/* Hero Console Window rising from the dusk horizon */}
            <div className="mt-14 max-w-[1060px] mx-auto relative">
              <div className="console-window console-grid overflow-hidden text-left">
                {/* Console Breadcrumb Header */}
                <div className="px-4 py-3 border-b border-white/10 bg-[#0b0b0f] flex flex-wrap items-center justify-between gap-3">
                  <div className="flex items-center gap-2 text-xs text-[#a1a0ab]">
                    <span className="w-2 h-2 rounded-full bg-[#42946e]" />
                    <span className="font-medium text-[#f7f7f8]">prepmaster-station</span>
                    <span className="text-[#6b7280]">/</span>
                    <span>day-{Math.max(1, data.total_days_active || 1)}</span>
                  </div>
                  <div className="flex items-center gap-4 text-xs">
                    {['Architecture', 'Observability', 'Logs', 'Settings'].map((tab, i) => (
                      <span
                        key={tab}
                        onClick={() => navigate(tab === 'Settings' ? '/settings' : tab === 'Observability' ? '/progress' : '/daily')}
                        className={`cursor-pointer transition-colors ${
                          i === 0 ? 'text-[#f7f7f8] font-medium' : 'text-[#6b7280] hover:text-[#f7f7f8]'
                        }`}
                      >
                        {tab}
                      </span>
                    ))}
                  </div>
                </div>

                {/* Console Inner Canvas (Service / Category Nodes) */}
                <div className="p-6 md:p-8 pb-12">
                  {activeDock === 'daily' && (
                    <div className="grid sm:grid-cols-2 lg:grid-cols-3 gap-4">
                      {(daily.slice(0, 6).length ? daily.slice(0, 6) : [
                        { id: 'dsa_001', title: 'Two Sum', category: 'DSA', difficulty: 'Easy', status: 'not-started' },
                        { id: 'dbms_001', title: 'ACID Properties', category: 'Core CS', difficulty: 'Easy', status: 'not-started' },
                        { id: 'sql_001', title: 'Second Highest Salary', category: 'SQL', difficulty: 'Easy', status: 'not-started' },
                        { id: 'py_001', title: 'Mutable Default Trap', category: 'Python', difficulty: 'Medium', status: 'not-started' },
                        { id: 'apt_001', title: 'Relative Train Speed', category: 'Aptitude', difficulty: 'Easy', status: 'not-started' },
                        { id: 'hr_001', title: 'Project Architecture', category: 'HR & Projects', difficulty: 'Medium', status: 'not-started' },
                      ]).map((q) => (
                        <div
                          key={q.id}
                          onClick={() => navigate(`/question/${q.id}`)}
                          className="carriage-card carriage-card-hover p-4 cursor-pointer space-y-2"
                        >
                          <div className="flex items-center justify-between text-xs">
                            <span className="font-mono text-[#a1a0ab]">{q.category}</span>
                            <span className="flex items-center gap-1 text-[#42946e]">
                              <CheckCircle2 size={12} /> {q.status === 'solved' ? 'Solved' : q.difficulty}
                            </span>
                          </div>
                          <div className="text-sm font-medium text-[#f7f7f8] truncate">{q.title}</div>
                        </div>
                      ))}
                    </div>
                  )}

                  {activeDock !== 'daily' && (
                    <div className="grid sm:grid-cols-3 gap-4">
                      <div className="carriage-card p-4 space-y-1">
                        <div className="text-xs text-[#6b7280] font-mono">TODAY</div>
                        <div className="text-2xl font-mono text-[#f7f7f8]">{data.today_done}/{data.today_total}</div>
                        <div className="text-xs text-[#42946e]">Adaptive: {data.recommended_difficulty}</div>
                      </div>
                      <div className="carriage-card p-4 space-y-1">
                        <div className="text-xs text-[#6b7280] font-mono">ACCURACY</div>
                        <div className="text-2xl font-mono text-[#f7f7f8]">{data.accuracy}%</div>
                        <div className="text-xs text-[#a1a0ab]">{data.total_solved} solved overall</div>
                      </div>
                      <div className="carriage-card p-4 space-y-1">
                        <div className="text-xs text-[#6b7280] font-mono">REVIEW QUEUE</div>
                        <div className="text-2xl font-mono text-[#eab38a]">{mistakes.length}</div>
                        <div className="text-xs text-[#a1a0ab]">Spaced-repetition items</div>
                      </div>
                    </div>
                  )}
                </div>
              </div>

              {/* Overlapping Chapter Switcher Dock */}
              <div className="flex justify-center -mt-4 pb-6 px-2">
                <div className="inline-flex flex-wrap items-center divide-x divide-white/10 rounded-[10px] bg-[#0b0b0f] border border-white/10 p-1">
                  {DOCK_TABS.map((tab) => {
                    const Icon = tab.icon
                    const isActive = activeDock === tab.id
                    return (
                      <button
                        key={tab.id}
                        onClick={() => setActiveDock(tab.id)}
                        className={`h-8 px-3 inline-flex items-center gap-2 text-sm rounded-[8px] transition-colors ${
                          isActive
                            ? 'bg-[#553f83]/30 text-[#a78bfa]'
                            : 'text-[#a1a0ab] hover:text-[#f7f7f8]'
                        }`}
                      >
                        <Icon size={14} />
                        <span>{tab.label}</span>
                      </button>
                    )
                  })}
                </div>
              </div>
            </div>
          </div>
        </div>
      </section>

      {/* ─── 2. CHAPTER CARRIAGE 1 — NIGHT NAVY (#1b2132) ─────────── */}
      <section className="px-4 py-6">
        <div className="max-w-[1380px] mx-auto carriage-panel carriage-navy py-20 md:py-24 px-4 md:px-8">
          <div className="max-w-[1160px] mx-auto">
            <TrackRail accent="default">
              <div className="space-y-4 max-w-2xl">
                <span className="chapter-tag chapter-tag-neutral">
                  <Layers size={14} /> Daily Mixed Set
                </span>
                <h2 className="font-chapter-serif text-3xl md:text-[36px]">
                  Fifteen mixed problems, arriving every morning.
                </h2>
                <p className="text-[18px] leading-[28.8px] tracking-[-0.09px] font-medium text-[#a1a0ab]">
                  Each day mixes DSA coding, Core CS, SQL, Python, C/Java, Logic puzzles, Aptitude, and HR & Projects.{' '}
                  <Link to="/daily" className="text-[#f7f7f8] hover:underline">
                    Open today’s queue →
                  </Link>
                </p>
              </div>

              {/* Console Window Proof */}
              <div className="mt-10 console-window console-grid p-6 space-y-6">
                <div className="flex flex-wrap items-center justify-between gap-4 border-b border-white/10 pb-4">
                  <div>
                    <div className="text-xs font-mono uppercase text-[#6b7280]">Active Session Progress</div>
                    <div className="text-lg font-medium text-[#f7f7f8] mt-0.5">
                      {data.today_done} of {data.today_total} problems completed
                    </div>
                  </div>
                  <button onClick={() => navigate('/daily')} className="btn-frosted-ghost text-sm">
                    Continue Solving →
                  </button>
                </div>

                <div className="grid sm:grid-cols-2 lg:grid-cols-5 gap-3">
                  {(data.today_categories?.length ? data.today_categories : [
                    { name: 'DSA', done: 0, total: 3 },
                    { name: 'Core CS', done: 0, total: 2 },
                    { name: 'SQL', done: 0, total: 2 },
                    { name: 'Logic', done: 0, total: 2 },
                    { name: 'Aptitude', done: 0, total: 1 },
                  ]).slice(0, 5).map((cat) => (
                    <div key={cat.name} className="carriage-card p-4 space-y-2">
                      <div className="flex items-center justify-between text-xs">
                        <span className="text-[#f7f7f8] font-medium">{cat.name}</span>
                        <span className="font-mono text-[#42946e]">{cat.done}/{cat.total}</span>
                      </div>
                      <div className="progress-bar-track h-1.5">
                        <div
                          className="progress-bar-fill"
                          style={{
                            width: `${cat.total ? Math.round((cat.done / cat.total) * 100) : 0}%`,
                            backgroundColor: '#42946e',
                          }}
                        />
                      </div>
                    </div>
                  ))}
                </div>
              </div>

              {/* Feature Triad Row */}
              <div className="mt-10 grid md:grid-cols-3 gap-6">
                <div className="space-y-1.5">
                  <Code2 size={18} className="text-[#f7f7f8]" />
                  <h3 className="text-base font-semibold text-[#f7f7f8]">Real Python Test Runner</h3>
                  <p className="text-base text-[#a1a0ab]">
                    Runs your code against hidden edge cases and flags AST loops or syntax traps automatically.
                  </p>
                </div>
                <div className="space-y-1.5">
                  <Sparkles size={18} className="text-[#f7f7f8]" />
                  <h3 className="text-base font-semibold text-[#f7f7f8]">3-Level AI Hint Mentor</h3>
                  <p className="text-base text-[#a1a0ab]">
                    Choose Gentle Nudge, Concept, or Blueprint guidance tailored to your live code without spoilers.
                  </p>
                </div>
                <div className="space-y-1.5">
                  <ShieldCheck size={18} className="text-[#f7f7f8]" />
                  <h3 className="text-base font-semibold text-[#f7f7f8]">Theory In Every Card</h3>
                  <p className="text-base text-[#a1a0ab]">
                    Every problem opens with a background concept card and finishes with a step-by-step walkthrough.
                  </p>
                </div>
              </div>

              {/* Monochrome Company Strip */}
              <div className="mt-8 pt-6 border-t border-white/10 flex flex-wrap items-center gap-6 text-xs text-[#6b7280]">
                <span className="uppercase tracking-wider">Covers interview loops from</span>
                <div className="flex flex-wrap items-center gap-5 font-medium text-sm text-[#a1a0ab]">
                  {COMPANIES.map((c) => (
                    <span key={c}>{c}</span>
                  ))}
                </div>
              </div>
            </TrackRail>
          </div>
        </div>
      </section>

      {/* ─── 3. CHAPTER CARRIAGE 2 — PINE SLATE (#1f2b2e) ─────────── */}
      <section className="px-4 py-6">
        <div className="max-w-[1380px] mx-auto carriage-panel carriage-pine py-20 md:py-24 px-4 md:px-8">
          <div className="max-w-[1160px] mx-auto">
            <TrackRail accent="green">
              <div className="space-y-4 max-w-2xl">
                <span className="chapter-tag chapter-tag-green">
                  <Activity size={14} /> Observe & Adapt
                </span>
                <h2 className="font-chapter-serif text-3xl md:text-[36px]">
                  Monitor every pattern, streak, and blind spot.
                </h2>
                <p className="text-[18px] leading-[28.8px] tracking-[-0.09px] font-medium text-[#a1a0ab]">
                  Track accuracy across all seven placement pillars, inspect your 19-node Concept Web, and let adaptive difficulty scale up as you improve.{' '}
                  <Link to="/progress" className="text-[#f7f7f8] hover:underline">
                    View full telemetry →
                  </Link>
                </p>
              </div>

              <div className="mt-10 grid md:grid-cols-2 gap-5">
                <div className="console-window p-5">
                  <div className="text-xs font-mono text-[#6b7280] uppercase mb-3">Category Radar (%)</div>
                  <ResponsiveContainer width="100%" height={230}>
                    <RadarChart data={radarData}>
                      <PolarGrid stroke="rgba(255,255,255,0.08)" />
                      <PolarAngleAxis dataKey="subject" tick={{ fill: '#a1a0ab', fontSize: 11 }} />
                      <Radar dataKey="score" stroke="#42946e" fill="#42946e" fillOpacity={0.22} strokeWidth={2} />
                      <Tooltip contentStyle={{ background: '#0b0b0f', border: '1px solid rgba(255,255,255,0.12)', borderRadius: '8px', color: '#f7f7f8' }} />
                    </RadarChart>
                  </ResponsiveContainer>
                </div>

                <div className="console-window p-5 flex flex-col justify-between space-y-5">
                  <div>
                    <div className="text-xs font-mono text-[#6b7280] uppercase mb-3">Weekly Question Cadence</div>
                    <ResponsiveContainer width="100%" height={150}>
                      <BarChart data={data.weekly_bar || []} barSize={20}>
                        <CartesianGrid stroke="rgba(255,255,255,0.06)" vertical={false} />
                        <XAxis dataKey="day" tick={{ fill: '#a1a0ab', fontSize: 11 }} axisLine={false} tickLine={false} />
                        <YAxis allowDecimals={false} tick={{ fill: '#6b7280', fontSize: 11 }} axisLine={false} tickLine={false} />
                        <Tooltip contentStyle={{ background: '#0b0b0f', border: '1px solid rgba(255,255,255,0.12)', borderRadius: '8px', color: '#f7f7f8' }} />
                        <Bar dataKey="questions" radius={[4, 4, 0, 0]} fill="#553f83" />
                      </BarChart>
                    </ResponsiveContainer>
                  </div>

                  <div className="pt-3 border-t border-white/10">
                    <XPBar xp={data.xp} />
                  </div>
                </div>
              </div>
            </TrackRail>
          </div>
        </div>
      </section>

      {/* ─── 4. CHAPTER CARRIAGE 3 — PLUM DUSK (#251823) ──────────── */}
      <section className="px-4 py-6">
        <div className="max-w-[1380px] mx-auto carriage-panel carriage-plum py-20 md:py-24 px-4 md:px-8">
          <div className="max-w-[1160px] mx-auto">
            <TrackRail accent="peach">
              <div className="flex flex-col md:flex-row md:items-end justify-between gap-4">
                <div className="space-y-4 max-w-2xl">
                  <span className="chapter-tag chapter-tag-peach">
                    <GitBranch size={14} /> Spaced Repetition
                  </span>
                  <h2 className="font-chapter-serif text-3xl md:text-[36px]">
                    Turn mistakes into durable interview recall.
                  </h2>
                  <p className="text-[18px] leading-[28.8px] tracking-[-0.09px] font-medium text-[#a1a0ab]">
                    Every missed problem lands in your Mistake Journal and automatically returns in 1, 3, 7, 14, and 30 days until mastered.
                  </p>
                </div>
                <button onClick={() => navigate('/journal')} className="btn-frosted-ghost self-start">
                  Open Mistake Journal →
                </button>
              </div>

              <div className="mt-10 grid md:grid-cols-3 gap-5">
                {(mistakes.slice(0, 3).length ? mistakes.slice(0, 3) : [
                  { id: 'm1', question_id: 'dsa_001', question_title: 'Wrong attempts auto-log here', category: 'DSA', pattern: 'Hash Map', notes: 'Any failed coding, MCQ, or theory submission enters a 1→3→7→14→30 day spaced-repetition schedule.' },
                  { id: 'm2', question_id: 'py_001', question_title: 'Editable diagnosis notes', category: 'Python', pattern: 'Binding Semantics', notes: 'Jot down the exact edge case or trap that caught you so you review faster next time.' },
                  { id: 'm3', question_id: 'logic_004', question_title: 'Automatic daily re-queue', category: 'Logic', pattern: 'Minimax', notes: 'Due review items automatically get prioritized in your morning 15-question departure set.' },
                ]).map((item) => (
                  <div
                    key={item.id}
                    onClick={() => navigate(`/question/${item.question_id}`)}
                    className="p-6 rounded-[12px] bg-white/[0.05] border border-white/10 hover:border-[#eab38a]/40 cursor-pointer flex flex-col justify-between space-y-6 transition-colors"
                  >
                    <div className="space-y-3">
                      <div className="flex items-center justify-between text-xs font-mono">
                        <span className="text-[#eab38a]">{item.category}</span>
                        <span className="text-[#6b7280]">{item.pattern || 'Review'}</span>
                      </div>
                      <h3 className="text-base font-semibold text-[#f7f7f8]">{item.question_title}</h3>
                      <p className="text-sm leading-relaxed text-[#a1a0ab] line-clamp-4">{item.notes}</p>
                    </div>
                    <div className="text-xs text-[#f7f7f8] font-medium">Review question →</div>
                  </div>
                ))}
              </div>
            </TrackRail>
          </div>
        </div>
      </section>

      {/* ─── 5. SPLIT-FLAP DEPARTURE BOARD ───────────────────────── */}
      <SplitFlapBoard items={splitFlapItems} />

      {/* ─── 6. BOARDING DOOR FINALE + ALL ABOARD CTA ────────────── */}
      <BoardingDoor onBoard={() => navigate('/daily')} />

      {/* ─── 7. STATION FOOTER ───────────────────────────────────── */}
      <StationFooter totalQuestions={127} />
    </div>
  )
}
