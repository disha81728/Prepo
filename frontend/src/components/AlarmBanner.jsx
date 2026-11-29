import { useEffect, useRef, useState } from 'react'
import { useNavigate } from 'react-router-dom'
import { BellRing, Volume2, VolumeX, ArrowRight, Clock } from 'lucide-react'
import { getReminderStatus } from '../utils/api'

export function playWebBuzzer() {
  try {
    const AudioCtx = window.AudioContext || window.webkitAudioContext
    if (!AudioCtx) return
    const ctx = new AudioCtx()
    const freqs = [880, 988, 1047, 880, 1047]
    freqs.forEach((freq, idx) => {
      const osc = ctx.createOscillator()
      const gain = ctx.createGain()
      osc.type = 'square'
      osc.frequency.value = freq
      gain.gain.setValueAtTime(0.08, ctx.currentTime + idx * 0.18)
      gain.gain.exponentialRampToValueAtTime(0.001, ctx.currentTime + idx * 0.18 + 0.16)
      osc.connect(gain)
      gain.connect(ctx.destination)
      osc.start(ctx.currentTime + idx * 0.18)
      osc.stop(ctx.currentTime + idx * 0.18 + 0.17)
    })
  } catch {
    // Ignore autoplay blocks
  }
}

export default function AlarmBanner() {
  const navigate = useNavigate()
  const [status, setStatus] = useState(null)
  const [dismissedUntil, setDismissedUntil] = useState(0)
  const [muted, setMuted] = useState(false)
  const lastRingRef = useRef(0)

  useEffect(() => {
    const check = async () => {
      try {
        const res = await getReminderStatus()
        setStatus(res)
        if (res?.should_ring_alarm && !muted && Date.now() > dismissedUntil) {
          if (Date.now() - lastRingRef.current > 60000) {
            playWebBuzzer()
            lastRingRef.current = Date.now()
          }
        }
      } catch {
        // Offline
      }
    }
    check()
    const timer = setInterval(check, 60000)
    return () => clearInterval(timer)
  }, [dismissedUntil, muted])

  const showAlarm =
    status &&
    !status.today_complete &&
    (status.should_ring_alarm || status.should_notify) &&
    Date.now() > dismissedUntil

  if (!showAlarm) return null

  const isUrgent = Boolean(status.should_ring_alarm)

  return (
    <div
      className="my-3 px-4 py-3 rounded-[10px] flex flex-col sm:flex-row sm:items-center justify-between gap-3 border"
      style={{
        backgroundColor: isUrgent ? '#251823' : '#1b2132',
        borderColor: isUrgent ? 'rgba(234, 179, 138, 0.4)' : 'rgba(167, 139, 250, 0.3)',
      }}
    >
      <div className="flex items-center gap-3">
        <div
          className="w-9 h-9 rounded-[8px] flex items-center justify-center flex-shrink-0 bg-[#0b0b0f] border border-white/10"
        >
          <BellRing size={16} style={{ color: isUrgent ? '#eab38a' : '#a78bfa' }} />
        </div>
        <div>
          <div className="text-sm font-medium text-[#f7f7f8]">
            {isUrgent ? 'Departure Alarm — Daily Practice Overdue' : 'Station Reminder — Today’s 15 Questions Await'}
          </div>
          <div className="text-xs text-[#a1a0ab]">
            Completed {status.completed}/{status.daily_goal} · Reminder scheduled at {status.reminder_time}
          </div>
        </div>
      </div>

      <div className="flex items-center gap-2 flex-wrap">
        <button
          onClick={() => setMuted(!muted)}
          className="px-2.5 py-1.5 rounded-[6px] text-xs text-[#a1a0ab] hover:text-[#f7f7f8] bg-[#0b0b0f] border border-white/10 flex items-center gap-1"
        >
          {muted ? <VolumeX size={13} /> : <Volume2 size={13} />}
          {muted ? 'Unmute' : 'Mute'}
        </button>
        <button
          onClick={() => setDismissedUntil(Date.now() + 15 * 60 * 1000)}
          className="px-2.5 py-1.5 rounded-[6px] text-xs text-[#a1a0ab] hover:text-[#f7f7f8] bg-[#0b0b0f] border border-white/10 flex items-center gap-1"
        >
          <Clock size={13} /> Snooze 15m
        </button>
        <button
          onClick={() => navigate('/daily')}
          className="btn-deploy-violet px-3.5 py-1.5 text-xs flex items-center gap-1"
        >
          Board Now <ArrowRight size={13} />
        </button>
      </div>
    </div>
  )
}
