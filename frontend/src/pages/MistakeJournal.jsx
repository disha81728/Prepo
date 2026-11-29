import { useState, useEffect } from 'react'
import { useNavigate } from 'react-router-dom'
import { differenceInDays, parseISO } from 'date-fns'
import {
  Edit2, Trash2, RefreshCw, Tag, ChevronDown, ChevronUp, Search, CheckCircle2
} from 'lucide-react'
import toast from 'react-hot-toast'
import { getMistakes, updateMistake, deleteMistake } from '../utils/api'
import LoadingSpinner from '../components/LoadingSpinner'

function ReviewBadge({ daysUntil }) {
  if (daysUntil <= 0) {
    return <span className="chapter-tag chapter-tag-peach text-xs py-1 px-2.5">Review Due</span>
  }
  if (daysUntil <= 2) {
    return <span className="chapter-tag chapter-tag-violet text-xs py-1 px-2.5">Due in {daysUntil}d</span>
  }
  return <span className="chapter-tag chapter-tag-neutral text-xs py-1 px-2.5 text-[#a1a0ab]">Due in {daysUntil}d</span>
}

export default function MistakeJournal() {
  const navigate = useNavigate()
  const [mistakes, setMistakes] = useState([])
  const [loading, setLoading] = useState(true)
  const [editingId, setEditingId] = useState(null)
  const [editNotes, setEditNotes] = useState('')
  const [filterCat, setFilterCat] = useState('All')
  const [search, setSearch] = useState('')
  const [expandedId, setExpandedId] = useState(null)

  useEffect(() => {
    setLoading(true)
    getMistakes()
      .then((res) => setMistakes(Array.isArray(res) ? res : []))
      .catch(() => setMistakes([]))
      .finally(() => setLoading(false))
  }, [])

  const enriched = mistakes.map((m) => {
    const dt = m.next_review_date ? parseISO(m.next_review_date) : new Date()
    return { ...m, daysUntil: differenceInDays(dt, new Date()) }
  })

  const dueToday = enriched.filter((m) => m.daysUntil <= 0).length
  const totalReviewed = enriched.reduce((acc, m) => acc + (m.review_count || 0), 0)

  const filtered = enriched
    .filter((m) => filterCat === 'All' || m.category === filterCat)
    .filter(
      (m) =>
        (m.question_title || '').toLowerCase().includes(search.toLowerCase()) ||
        (m.pattern || '').toLowerCase().includes(search.toLowerCase())
    )
    .sort((a, b) => a.daysUntil - b.daysUntil)

  const grouped = filtered.reduce((acc, m) => {
    const pat = m.pattern || 'General'
    acc[pat] = acc[pat] || []
    acc[pat].push(m)
    return acc
  }, {})

  const handleDelete = async (id) => {
    try {
      await deleteMistake(id)
      setMistakes((prev) => prev.filter((m) => m.id !== id))
      toast.success('Removed from journal')
    } catch {
      toast.error('Delete failed')
    }
  }

  const handleEditSave = async (id) => {
    try {
      const updated = await updateMistake(id, { notes: editNotes, mark_reviewed: false })
      setMistakes((prev) => prev.map((m) => (m.id === id ? updated : m)))
      setEditingId(null)
      toast.success('Notes updated')
    } catch {
      toast.error('Save failed')
    }
  }

  const handleMarkReviewed = async (id) => {
    try {
      const updated = await updateMistake(id, { mark_reviewed: true })
      setMistakes((prev) => prev.map((m) => (m.id === id ? updated : m)))
      toast.success(`Next spaced review set for ${updated.next_review_date}`)
    } catch {
      toast.error('Update failed')
    }
  }

  return (
    <div className="space-y-6 pb-12">
      {/* Plum Dusk Header */}
      <div className="carriage-panel carriage-plum p-6 md:p-8 space-y-5">
        <div className="space-y-2">
          <span className="chapter-tag chapter-tag-peach text-xs">Spaced Repetition Queue</span>
          <h1 className="font-chapter-serif text-3xl md:text-[36px]">Mistake Journal</h1>
          <p className="text-sm text-[#a1a0ab]">
            Wrong attempts automatically queue on a 1 → 3 → 7 → 14 → 30 day review curve.
          </p>
        </div>

        <div className="grid grid-cols-3 gap-4">
          {[
            { label: 'Total Logged', value: mistakes.length, color: '#f7f7f8' },
            { label: 'Due Today', value: dueToday, color: '#eab38a' },
            { label: 'Reviews Completed', value: totalReviewed, color: '#42946e' },
          ].map((s) => (
            <div key={s.label} className="console-window p-4 text-center">
              <div className="font-mono text-2xl" style={{ color: s.color }}>{s.value}</div>
              <div className="text-xs text-[#a1a0ab] mt-1">{s.label}</div>
            </div>
          ))}
        </div>
      </div>

      {/* Filters */}
      <div className="flex flex-wrap gap-3">
        <div className="flex-1 min-w-48 relative">
          <Search size={14} className="absolute left-3 top-1/2 -translate-y-1/2 text-[#6b7280]" />
          <input
            type="text"
            placeholder="Search questions or patterns..."
            value={search}
            onChange={(e) => setSearch(e.target.value)}
            className="input-glass pl-9 text-sm"
          />
        </div>
        <select value={filterCat} onChange={(e) => setFilterCat(e.target.value)} className="select-glass text-sm">
          <option value="All">All Categories</option>
          {['DSA', 'Core CS', 'SQL', 'Python', 'C/Java', 'Logic', 'OOP', 'LLD', 'Aptitude', 'HR & Projects'].map((c) => (
            <option key={c} value={c}>{c}</option>
          ))}
        </select>
      </div>

      {loading ? (
        <LoadingSpinner label="Loading spaced-repetition queue..." />
      ) : (
        <>
          {Object.entries(grouped).map(([pattern, items]) => (
            <div key={pattern} className="space-y-3">
              <div className="flex items-center gap-3">
                <span className="chapter-tag chapter-tag-violet text-xs py-1 px-2.5">
                  <Tag size={12} /> {pattern}
                </span>
                <span className="text-xs font-mono text-[#6b7280]">{items.length}</span>
                <div className="flex-1 h-px bg-white/10" />
              </div>

              {items.map((m) => {
                const isExpanded = expandedId === m.id
                const isEditing = editingId === m.id
                return (
                  <div key={m.id} className="carriage-card overflow-hidden">
                    <div className="p-5">
                      <div className="flex items-start justify-between gap-3 flex-wrap">
                        <div className="space-y-1">
                          <div className="flex flex-wrap items-center gap-2 text-xs">
                            <span className="font-mono text-[#a78bfa]">{m.category}</span>
                            {m.mistake_type && <span className="text-[#eab38a]">· {m.mistake_type}</span>}
                            <span className="text-[#6b7280]">· Reviewed {m.review_count || 0}×</span>
                          </div>
                          <h3 className="font-semibold text-[#f7f7f8] text-base">{m.question_title}</h3>
                        </div>
                        <ReviewBadge daysUntil={m.daysUntil} />
                      </div>

                      {m.notes && <p className="mt-2.5 text-sm text-[#a1a0ab] leading-relaxed">{m.notes}</p>}

                      <div className="flex items-center gap-2 mt-4 flex-wrap">
                        <button
                          onClick={() => navigate(`/question/${m.question_id}`)}
                          className="btn-deploy-violet h-9 px-3.5 text-xs flex items-center gap-1.5"
                        >
                          <RefreshCw size={12} /> Solve Again
                        </button>
                        <button
                          onClick={() => handleMarkReviewed(m.id)}
                          className="btn-frosted-ghost h-9 px-3 text-xs flex items-center gap-1.5 text-[#42946e]"
                        >
                          <CheckCircle2 size={12} /> Mark Reviewed
                        </button>
                        <button
                          onClick={() => { setExpandedId(isExpanded ? null : m.id); setEditingId(null) }}
                          className="btn-frosted-ghost h-9 px-3 text-xs flex items-center gap-1.5"
                        >
                          <Edit2 size={12} /> Notes {isExpanded ? <ChevronUp size={12} /> : <ChevronDown size={12} />}
                        </button>
                        <button
                          onClick={() => handleDelete(m.id)}
                          className="ml-auto h-9 px-3 rounded-[6px] text-xs text-[#a1a0ab] hover:text-[#ef4444] bg-[#0b0b0f] border border-white/10"
                        >
                          <Trash2 size={13} />
                        </button>
                      </div>
                    </div>

                    {isExpanded && (
                      <div className="p-5 border-t border-white/10 bg-[#0b0b0f]">
                        {isEditing ? (
                          <div className="space-y-3">
                            <textarea
                              value={editNotes}
                              onChange={(e) => setEditNotes(e.target.value)}
                              className="input-glass resize-none text-sm"
                              rows={3}
                            />
                            <div className="flex gap-2">
                              <button onClick={() => handleEditSave(m.id)} className="btn-deploy-violet text-xs py-2 px-4">Save</button>
                              <button onClick={() => setEditingId(null)} className="btn-frosted-ghost h-8 text-xs px-3">Cancel</button>
                            </div>
                          </div>
                        ) : (
                          <button
                            onClick={() => { setEditingId(m.id); setEditNotes(m.notes || '') }}
                            className="btn-frosted-ghost h-8 text-xs px-3"
                          >
                            Edit Notes
                          </button>
                        )}
                      </div>
                    )}
                  </div>
                )
              })}
            </div>
          ))}

          {filtered.length === 0 && (
            <div className="carriage-card p-16 text-center">
              <div className="font-semibold text-[#f7f7f8] text-lg">Queue clear</div>
              <p className="text-sm text-[#a1a0ab] mt-1">
                Missed attempts from Daily 15 or Mock Rounds will appear here automatically.
              </p>
            </div>
          )}
        </>
      )}
    </div>
  )
}
