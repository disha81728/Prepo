import { format, isSameDay, parseISO } from 'date-fns'

function getCellColor(count, isToday) {
  if (isToday && count === 0) return 'rgba(167, 139, 250, 0.35)'
  if (count === 0) return 'rgba(255, 255, 255, 0.06)'
  if (count <= 3) return 'rgba(66, 148, 110, 0.3)'
  if (count <= 7) return 'rgba(66, 148, 110, 0.55)'
  if (count <= 12) return 'rgba(66, 148, 110, 0.8)'
  return '#42946e'
}

export default function Heatmap({ data = [] }) {
  const today = new Date()
  const weeks = []
  for (let i = 0; i < data.length; i += 7) {
    weeks.push(data.slice(i, i + 7))
  }

  return (
    <div className="overflow-x-auto pb-2">
      <div className="inline-flex gap-1.5">
        {weeks.map((week, wIdx) => (
          <div key={wIdx} className="flex flex-col gap-1.5">
            {week.map((entry, dIdx) => {
              const dt = typeof entry.date === 'string' ? parseISO(entry.date) : entry.date
              const isToday = dt ? isSameDay(dt, today) : false
              const labelDate = dt ? format(dt, 'MMM d, yyyy') : ''
              const bg = getCellColor(entry.count || 0, isToday)

              return (
                <div
                  key={`${wIdx}-${dIdx}`}
                  title={`${labelDate}: ${entry.count || 0} solved`}
                  className="heatmap-cell"
                  style={{
                    width: '13px',
                    height: '13px',
                    backgroundColor: bg,
                    border: isToday ? '1px solid #a78bfa' : '1px solid rgba(255,255,255,0.05)',
                  }}
                />
              )
            })}
          </div>
        ))}
      </div>
    </div>
  )
}
