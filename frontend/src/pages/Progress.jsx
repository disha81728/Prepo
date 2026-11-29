import { useState, useEffect } from 'react'
import {
  BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip,
  ResponsiveContainer, RadarChart, PolarGrid, PolarAngleAxis,
  Radar, LineChart, Line, PieChart, Pie, Cell
} from 'recharts'
import { TrendingUp, Calendar, Award, AlertTriangle, FileText } from 'lucide-react'
import Heatmap from '../components/Heatmap'
import ConceptWeb from '../components/ConceptWeb'
import useProgress, { LEVEL_INFO } from '../hooks/useProgress'
import { getWeeklyReport, getConcepts } from '../utils/api'

const CAT_COLORS = {
  DSA: '#a78bfa',
  SQL: '#42946e',
  Python: '#f7f7f8',
  'C/Java': '#eab38a',
  Logic: '#eab38a',
  'Core CS': '#a1a0ab',
  OOP: '#553f83',
  LLD: '#42946e',
  Aptitude: '#42946e',
  'HR & Projects': '#a78bfa',
}

export default function Progress() {
  const { progress } = useProgress(30000)
  const [weekly, setWeekly] = useState(null)
  const [concepts, setConcepts] = useState({ nodes: [], edges: [] })

  useEffect(() => {
    getWeeklyReport().then(setWeekly).catch(() => {})
    getConcepts().then(setConcepts).catch(() => {})
  }, [])

  const data = progress || {
    streak: 0,
    longest_streak: 0,
    total_days_active: 0,
    level: 1,
    xp: 0,
    heatmap_data: [],
    weekly_bar: [],
    category_breakdown: [],
    daily_30_scores: [],
    xp_by_category: {},
    weak_areas: [],
  }

  const radarData = ['DSA', 'Core CS', 'SQL', 'Python', 'C/Java', 'Logic', 'Aptitude'].map((cat) => {
    const found = (data.category_breakdown || []).find((b) => b.category === cat)
    return { subject: cat, score: found ? found.accuracy : 0 }
  })

  const xpPie = Object.entries(data.xp_by_category || {}).map(([name, value]) => ({
    name,
    value,
    color: CAT_COLORS[name] || '#a78bfa',
  }))

  return (
    <div className="space-y-6 pb-12">
      {/* Pine Slate Header */}
      <div className="carriage-panel carriage-pine p-6 md:p-8 space-y-5">
        <div className="space-y-2">
          <span className="chapter-tag chapter-tag-green text-xs">Observability & Metrics</span>
          <h1 className="font-chapter-serif text-3xl md:text-[36px]">Telemetry & Concept Web</h1>
          <p className="text-sm text-[#a1a0ab]">Consistency heatmap, weekly report card, and live mastery across CS pillars.</p>
        </div>

        <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
          {[
            { label: 'Current Streak', value: `${data.streak}d`, color: '#eab38a' },
            { label: 'Longest Streak', value: `${data.longest_streak}d`, color: '#f7f7f8' },
            { label: 'Active Days', value: data.total_days_active, color: '#42946e' },
            { label: 'Total XP', value: data.xp.toLocaleString(), color: '#a78bfa' },
          ].map((s) => (
            <div key={s.label} className="console-window p-4">
              <div className="font-mono text-2xl" style={{ color: s.color }}>{s.value}</div>
              <div className="text-xs text-[#a1a0ab] mt-1">{s.label}</div>
            </div>
          ))}
        </div>
      </div>

      {/* Weekly Report Card */}
      {weekly && (
        <div className="carriage-card p-6 space-y-4">
          <h2 className="text-base font-semibold text-[#f7f7f8] flex items-center gap-2">
            <FileText size={16} className="text-[#42946e]" /> Weekly Report Card ({weekly.week_start} → {weekly.week_end})
          </h2>
          <div className="grid grid-cols-2 md:grid-cols-5 gap-3">
            <div className="console-window p-3.5">
              <div className="font-mono text-xl text-[#f7f7f8]">{weekly.total_questions_solved}</div>
              <div className="text-xs text-[#a1a0ab]">Solved</div>
            </div>
            <div className="console-window p-3.5">
              <div className="font-mono text-xl text-[#42946e]">{weekly.average_score}%</div>
              <div className="text-xs text-[#a1a0ab]">Avg Score</div>
            </div>
            <div className="console-window p-3.5">
              <div className="font-mono text-xl text-[#a78bfa]">+{weekly.xp_earned_this_week}</div>
              <div className="text-xs text-[#a1a0ab]">Weekly XP</div>
            </div>
            <div className="console-window p-3.5">
              <div className="text-sm font-semibold text-[#42946e]">{weekly.best_category}</div>
              <div className="text-xs text-[#a1a0ab]">Strongest</div>
            </div>
            <div className="console-window p-3.5">
              <div className="text-sm font-semibold text-[#eab38a]">{weekly.worst_category}</div>
              <div className="text-xs text-[#a1a0ab]">Focus Area</div>
            </div>
          </div>
        </div>
      )}

      {/* Heatmap */}
      <div className="console-window p-6 space-y-4">
        <div className="flex items-center justify-between flex-wrap gap-3">
          <div>
            <h2 className="font-semibold text-[#f7f7f8] text-base flex items-center gap-2">
              <Calendar size={16} className="text-[#42946e]" /> 90-Day Consistency Board
            </h2>
            <p className="text-[#a1a0ab] text-xs">Daily solved problem volume</p>
          </div>
          <div className="flex items-center gap-1.5 text-xs text-[#6b7280]">
            <span>Less</span>
            {['rgba(255,255,255,0.06)', 'rgba(66,148,110,0.28)', 'rgba(66,148,110,0.5)', 'rgba(66,148,110,0.75)', '#42946e'].map((c, i) => (
              <div key={i} className="heatmap-cell" style={{ background: c }} />
            ))}
            <span>More</span>
          </div>
        </div>
        <Heatmap data={data.heatmap_data || []} />
      </div>

      {/* Concept Web */}
      <ConceptWeb nodes={concepts.nodes || []} edges={concepts.edges || []} />

      {/* Charts */}
      <div className="grid md:grid-cols-2 gap-6">
        <div className="console-window p-6">
          <h2 className="font-semibold text-[#f7f7f8] text-base mb-1">Weekly Performance</h2>
          <p className="text-[#a1a0ab] text-xs mb-4">Attempted vs Passed</p>
          <ResponsiveContainer width="100%" height={220}>
            <BarChart data={data.weekly_bar || []} barGap={4}>
              <CartesianGrid stroke="rgba(255,255,255,0.05)" vertical={false} />
              <XAxis dataKey="day" tick={{ fill: '#a1a0ab', fontSize: 11 }} axisLine={false} tickLine={false} />
              <YAxis allowDecimals={false} tick={{ fill: '#6b7280', fontSize: 11 }} axisLine={false} tickLine={false} />
              <Tooltip contentStyle={{ background: '#0b0b0f', border: '1px solid rgba(255,255,255,0.12)', borderRadius: '8px', color: '#f7f7f8' }} />
              <Bar dataKey="questions" name="Attempted" radius={[4, 4, 0, 0]} fill="#553f83" barSize={16} />
              <Bar dataKey="correct" name="Passed" radius={[4, 4, 0, 0]} fill="#42946e" barSize={16} />
            </BarChart>
          </ResponsiveContainer>
        </div>

        <div className="console-window p-6">
          <h2 className="font-semibold text-[#f7f7f8] text-base mb-1">Category Radar</h2>
          <p className="text-[#a1a0ab] text-xs mb-2">Accuracy % across pillars</p>
          <ResponsiveContainer width="100%" height={230}>
            <RadarChart data={radarData}>
              <PolarGrid stroke="rgba(255,255,255,0.08)" />
              <PolarAngleAxis dataKey="subject" tick={{ fill: '#a1a0ab', fontSize: 11 }} />
              <Radar dataKey="score" stroke="#a78bfa" fill="#553f83" fillOpacity={0.35} strokeWidth={2} />
              <Tooltip contentStyle={{ background: '#0b0b0f', border: '1px solid rgba(255,255,255,0.12)', borderRadius: '8px', color: '#f7f7f8' }} />
            </RadarChart>
          </ResponsiveContainer>
        </div>
      </div>

      {/* 30-Day Trend + XP Donut */}
      <div className="grid md:grid-cols-3 gap-6">
        <div className="console-window p-6 md:col-span-2">
          <h2 className="font-semibold text-[#f7f7f8] text-base mb-1 flex items-center gap-2">
            <TrendingUp size={16} className="text-[#42946e]" /> Score Trend (30 Days)
          </h2>
          <p className="text-[#a1a0ab] text-xs mb-4">Daily accuracy %</p>
          <ResponsiveContainer width="100%" height={220}>
            <LineChart data={data.daily_30_scores || []}>
              <CartesianGrid stroke="rgba(255,255,255,0.05)" vertical={false} />
              <XAxis dataKey="date" tick={{ fill: '#6b7280', fontSize: 10 }} axisLine={false} tickLine={false} interval={4} />
              <YAxis domain={[0, 100]} tick={{ fill: '#6b7280', fontSize: 11 }} axisLine={false} tickLine={false} />
              <Tooltip contentStyle={{ background: '#0b0b0f', border: '1px solid rgba(255,255,255,0.12)', borderRadius: '8px', color: '#f7f7f8' }} />
              <Line type="monotone" dataKey="score" stroke="#42946e" strokeWidth={2} dot={false} />
            </LineChart>
          </ResponsiveContainer>
        </div>

        <div className="console-window p-6">
          <h2 className="font-semibold text-[#f7f7f8] text-base mb-1">XP Breakdown</h2>
          <p className="text-[#a1a0ab] text-xs mb-3">{data.xp} XP total</p>
          {xpPie.length > 0 ? (
            <>
              <ResponsiveContainer width="100%" height={180}>
                <PieChart>
                  <Pie data={xpPie} cx="50%" cy="50%" innerRadius={48} outerRadius={72} dataKey="value">
                    {xpPie.map((entry, i) => <Cell key={i} fill={entry.color} stroke="transparent" />)}
                  </Pie>
                  <Tooltip contentStyle={{ background: '#0b0b0f', border: '1px solid rgba(255,255,255,0.12)', borderRadius: '8px', color: '#f7f7f8' }} />
                </PieChart>
              </ResponsiveContainer>
              <div className="space-y-1.5 mt-2">
                {xpPie.map((d) => (
                  <div key={d.name} className="flex items-center justify-between text-xs">
                    <span className="text-[#a1a0ab]">{d.name}</span>
                    <span className="font-mono text-[#f7f7f8]">{d.value} XP</span>
                  </div>
                ))}
              </div>
            </>
          ) : (
            <div className="py-16 text-center text-xs text-[#6b7280]">Solve questions to populate XP metrics.</div>
          )}
        </div>
      </div>

      {/* Level Journey + Weak Areas */}
      <div className="grid md:grid-cols-2 gap-6">
        <div className="carriage-card p-6 space-y-5">
          <h2 className="font-semibold text-[#f7f7f8] text-base flex items-center gap-2">
            <Award size={16} className="text-[#eab38a]" /> Rank Progression
          </h2>
          <div className="flex justify-between">
            {LEVEL_INFO.map((lvl) => {
              const reached = data.level >= lvl.level
              return (
                <div key={lvl.name} className="flex flex-col items-center gap-2" style={{ width: '20%' }}>
                  <div
                    className="w-9 h-9 rounded-full flex items-center justify-center font-mono text-xs border"
                    style={{
                      background: reached ? 'rgba(85,63,131,0.35)' : '#0b0b0f',
                      borderColor: reached ? '#a78bfa' : 'rgba(255,255,255,0.12)',
                      color: reached ? '#f7f7f8' : '#6b7280',
                    }}
                  >
                    {data.level > lvl.level ? '✓' : lvl.level}
                  </div>
                  <div className="text-center text-[11px]" style={{ color: reached ? '#f7f7f8' : '#6b7280' }}>
                    {lvl.name}
                  </div>
                </div>
              )
            })}
          </div>
        </div>

        <div className="carriage-card p-6 space-y-3">
          <h2 className="font-semibold text-[#f7f7f8] text-base flex items-center gap-2">
            <AlertTriangle size={16} className="text-[#eab38a]" /> Weak Areas Flagged
          </h2>
          {data.weak_areas?.length > 0 ? (
            <div className="flex flex-wrap gap-2">
              {data.weak_areas.map((area) => (
                <span key={area} className="chapter-tag chapter-tag-peach text-xs">{area}</span>
              ))}
            </div>
          ) : (
            <p className="text-sm text-[#a1a0ab]">
              No blind spots flagged yet. Complete more questions across topics to unlock targeted focus signals.
            </p>
          )}
        </div>
      </div>
    </div>
  )
}
