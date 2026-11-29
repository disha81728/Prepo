import { useEffect, useState } from 'react'
import { Clock } from 'lucide-react'

export default function Timer({ initialSeconds = 2700, running = true, onExpire }) {
  const [secondsLeft, setSecondsLeft] = useState(initialSeconds)

  useEffect(() => {
    setSecondsLeft(initialSeconds)
  }, [initialSeconds])

  useEffect(() => {
    if (!running) return undefined
    const id = setInterval(() => {
      setSecondsLeft((prev) => {
        if (prev <= 1) {
          clearInterval(id)
          if (onExpire) onExpire()
          return 0
        }
        return prev - 1
      })
    }, 1000)
    return () => clearInterval(id)
  }, [running, onExpire])

  const hrs = Math.floor(secondsLeft / 3600)
  const mins = Math.floor((secondsLeft % 3600) / 60)
  const secs = secondsLeft % 60
  const formatted = [hrs, mins, secs].map((v) => String(v).padStart(2, '0')).join(':')
  const isLow = secondsLeft <= 300

  return (
    <div
      className="inline-flex items-center gap-2 px-3.5 py-2 rounded-[8px] font-mono text-sm bg-[#0b0b0f] border"
      style={{
        color: isLow ? '#eab38a' : '#f7f7f8',
        borderColor: isLow ? 'rgba(234, 179, 138, 0.5)' : 'rgba(255, 255, 255, 0.12)',
      }}
    >
      <Clock size={15} />
      <span>{formatted}</span>
    </div>
  )
}
