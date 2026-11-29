import { getLevelMeta } from '../hooks/useProgress'

export default function XPBar({ xp = 0, compact = false, showHeader = true }) {
  const meta = getLevelMeta(xp)

  return (
    <div className={compact ? 'space-y-1.5' : 'space-y-2'}>
      {showHeader && (
        <div className="flex items-center justify-between gap-2 text-xs">
          <div className="flex items-center gap-2">
            <span className="chapter-tag chapter-tag-violet py-0.5 px-2 text-xs">
              Lv.{meta.level} · {meta.name}
            </span>
          </div>
          <span className="font-mono text-[#a1a0ab]">
            {xp.toLocaleString()} / {meta.nextThreshold.toLocaleString()} XP
          </span>
        </div>
      )}

      <div className={`progress-bar-track ${compact ? 'h-1.5' : 'h-2'}`}>
        <div className="progress-bar-fill" style={{ width: `${meta.percent}%` }} />
      </div>

      {!compact && (
        <div className="flex justify-between text-xs text-[#6b7280]">
          <span>{meta.percent}% complete</span>
          <span>
            {meta.xpToNext > 0
              ? `${meta.xpToNext.toLocaleString()} XP to ${meta.nextName}`
              : 'Max Rank'}
          </span>
        </div>
      )}
    </div>
  )
}
