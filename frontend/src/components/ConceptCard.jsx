import { Lightbulb } from 'lucide-react'

export default function ConceptCard({ concept, title = 'Concept Background', pattern = '' }) {
  if (!concept) return null

  return (
    <div
      className="carriage-card p-5 space-y-2"
      style={{ borderLeft: '3px solid #a78bfa' }}
    >
      <div className="flex flex-wrap items-center justify-between gap-2">
        <div className="flex items-center gap-2 text-xs font-medium uppercase tracking-wider text-[#a78bfa]">
          <Lightbulb size={14} className="text-[#eab38a]" />
          <span>{title}</span>
        </div>
        {pattern && (
          <span className="chapter-tag chapter-tag-green py-0.5 px-2.5 text-xs">
            {pattern}
          </span>
        )}
      </div>
      <p className="text-sm text-[#f7f7f8]/85 leading-relaxed">{concept}</p>
    </div>
  )
}
