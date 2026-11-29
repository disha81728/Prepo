import { CheckCircle2, XCircle, Clock, Circle, Building2, ChevronRight } from 'lucide-react'

const DIFF_CLASS = {
  Easy: 'badge-easy',
  Medium: 'badge-medium',
  Hard: 'badge-hard',
}

const CAT_CLASS = {
  DSA: 'cat-dsa',
  SQL: 'cat-sql',
  Python: 'cat-python',
  'C/Java': 'cat-cjava',
  Logic: 'cat-logic',
  'Core CS': 'cat-core',
  OOP: 'cat-python',
  LLD: 'cat-dsa',
  Aptitude: 'cat-aptitude',
  'HR & Projects': 'cat-hr',
}

export default function QuestionCard({ question, index, onClick }) {
  const status = question.status || 'not-started'
  const xp = question.xp_reward ?? question.xp ?? 50
  const qType = question.question_type || question.type || 'coding'
  const companies = question.companies || []

  const renderStatus = () => {
    if (status === 'solved') {
      return (
        <span className="chapter-tag chapter-tag-green py-1 px-2.5 text-xs">
          <CheckCircle2 size={13} /> Solved
        </span>
      )
    }
    if (status === 'wrong') {
      return (
        <span className="chapter-tag chapter-tag-peach py-1 px-2.5 text-xs">
          <XCircle size={13} /> Retry
        </span>
      )
    }
    return (
      <span className="chapter-tag chapter-tag-neutral py-1 px-2.5 text-xs text-[#a1a0ab]">
        <Circle size={11} /> Pending
      </span>
    )
  }

  return (
    <div
      onClick={onClick}
      className="carriage-card carriage-card-hover p-4 sm:p-5 cursor-pointer flex flex-col sm:flex-row sm:items-center justify-between gap-4"
    >
      <div className="flex items-start sm:items-center gap-4 min-w-0 flex-1">
        <div
          className="w-9 h-9 rounded-[8px] flex items-center justify-center font-mono text-xs font-semibold flex-shrink-0 bg-[#0b0b0f] border border-white/10"
          style={{ color: status === 'solved' ? '#42946e' : '#a78bfa' }}
        >
          {String(index ?? 1).padStart(2, '0')}
        </div>

        <div className="min-w-0 flex-1">
          <div className="flex flex-wrap items-center gap-2 mb-1">
            <span className={`text-xs font-medium px-2 py-0.5 rounded-[6px] ${CAT_CLASS[question.category] || 'cat-dsa'}`}>
              {question.category}
            </span>
            {question.sub_category && (
              <span className="text-xs text-[#a1a0ab]">{question.sub_category}</span>
            )}
            <span className={`text-xs font-medium px-2 py-0.5 rounded-[6px] ${DIFF_CLASS[question.difficulty] || 'badge-medium'}`}>
              {question.difficulty}
            </span>
            <span className="font-mono text-[11px] text-[#6b7280] uppercase">{qType}</span>
          </div>

          <h3 className="text-base font-semibold text-[#f7f7f8] truncate">{question.title}</h3>

          {companies.length > 0 && (
            <div className="flex flex-wrap gap-1.5 mt-2">
              {companies.slice(0, 4).map((c) => (
                <span
                  key={c}
                  className="inline-flex items-center gap-1 text-[11px] px-2 py-0.5 rounded-[4px] bg-[#0b0b0f] text-[#a1a0ab] border border-white/[0.08]"
                >
                  <Building2 size={10} /> {c}
                </span>
              ))}
            </div>
          )}
        </div>
      </div>

      <div className="flex items-center justify-between sm:justify-end gap-3 flex-shrink-0">
        {question.time && (
          <span className="font-mono text-xs text-[#6b7280] flex items-center gap-1">
            <Clock size={12} /> {question.time}
          </span>
        )}
        <span className="font-mono text-xs text-[#a78bfa] px-2 py-1 rounded-[6px] bg-[#0b0b0f] border border-white/10">
          +{xp} XP
        </span>
        {renderStatus()}
        <ChevronRight size={16} className="text-[#6b7280] hidden sm:block" />
      </div>
    </div>
  )
}
