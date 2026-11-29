import { useState, useEffect } from 'react'
import toast from 'react-hot-toast'
import {
  Bell, Volume2, Key, Eye, EyeOff, Save, Download, RotateCcw,
  Sparkles, CheckCircle2, AlertTriangle, Sliders
} from 'lucide-react'
import {
  getSettings, updateSettings, testGeminiConnection,
  triggerTestAlarm, exportProgressData, resetUserProgress
} from '../utils/api'
import { playWebBuzzer } from '../components/AlarmBanner'

export default function Settings() {
  const [form, setForm] = useState({
    reminder_time: '09:00',
    alarm_enabled: true,
    sound_enabled: true,
    daily_goal: 15,
    gemini_api_key: '',
  })
  const [showKey, setShowKey] = useState(false)
  const [saving, setSaving] = useState(false)
  const [testingAI, setTestingAI] = useState(false)
  const [aiStatus, setAiStatus] = useState(null)

  useEffect(() => {
    getSettings()
      .then((res) => {
        if (res) setForm((prev) => ({ ...prev, ...res }))
      })
      .catch(() => {})
  }, [])

  const handleSave = async () => {
    setSaving(true)
    try {
      await updateSettings(form)
      toast.success('Settings saved')
    } catch {
      toast.error('Failed to save settings')
    } finally {
      setSaving(false)
    }
  }

  const handleTestAI = async () => {
    setTestingAI(true)
    setAiStatus(null)
    try {
      const res = await testGeminiConnection(form.gemini_api_key)
      setAiStatus(res)
      if (res.ok) toast.success('Gemini connected')
      else toast.error(res.message || 'Connection failed')
    } catch {
      toast.error('Backend unavailable')
    } finally {
      setTestingAI(false)
    }
  }

  const handlePreviewBuzzer = async () => {
    playWebBuzzer()
    try {
      await triggerTestAlarm()
      toast.success('Triggered buzzer & Windows notification')
    } catch {
      toast.success('Played browser buzzer')
    }
  }

  const handleExport = async () => {
    try {
      const data = await exportProgressData()
      const blob = new Blob([JSON.stringify(data, null, 2)], { type: 'application/json' })
      const url = URL.createObjectURL(blob)
      const a = document.createElement('a')
      a.href = url
      a.download = `prepmaster-backup-${new Date().toISOString().slice(0, 10)}.json`
      a.click()
      URL.revokeObjectURL(url)
      toast.success('Progress exported')
    } catch {
      toast.error('Export failed')
    }
  }

  const handleReset = async (mode) => {
    const label = mode === 'all' ? 'ALL progress, XP, sessions, and mistakes' : 'your current streak'
    if (!window.confirm(`Reset ${label}?`)) return
    try {
      await resetUserProgress(mode)
      window.dispatchEvent(new Event('prepmaster-refresh'))
      toast.success(mode === 'all' ? 'All progress cleared' : 'Streak reset')
    } catch {
      toast.error('Reset failed')
    }
  }

  return (
    <div className="max-w-3xl mx-auto space-y-6 pb-12">
      <div className="carriage-panel carriage-navy p-6 md:p-8 space-y-2">
        <span className="chapter-tag chapter-tag-neutral text-xs">Station Control</span>
        <h1 className="font-chapter-serif text-3xl md:text-[36px]">Settings</h1>
        <p className="text-sm text-[#a1a0ab]">Manage departure alarms, Gemini AI connection, daily goals, and backups.</p>
      </div>

      {/* Alarm Settings */}
      <div className="carriage-card p-6 space-y-5">
        <div className="flex flex-wrap items-center justify-between gap-3">
          <h2 className="font-semibold text-[#f7f7f8] text-base flex items-center gap-2">
            <Bell size={16} className="text-[#eab38a]" /> Daily Reminder & Buzzer Alarm
          </h2>
          <button onClick={handlePreviewBuzzer} className="btn-frosted-ghost h-9 text-xs px-3 flex items-center gap-1.5 text-[#eab38a]">
            <Volume2 size={14} /> Test Buzzer
          </button>
        </div>

        <div className="grid sm:grid-cols-2 gap-4 items-center">
          <div>
            <div className="text-sm font-medium text-[#f7f7f8]">Daily Departure Time</div>
            <div className="text-xs text-[#a1a0ab]">Notifies at this time; rings buzzer 1h later if today’s set is incomplete.</div>
          </div>
          <input
            type="time"
            value={form.reminder_time}
            onChange={(e) => setForm({ ...form, reminder_time: e.target.value })}
            className="input-glass text-sm font-mono"
          />
        </div>

        <div className="flex items-center justify-between pt-3 border-t border-white/10">
          <div>
            <div className="text-sm font-medium text-[#f7f7f8]">Enable Buzzer Alarm</div>
            <div className="text-xs text-[#a1a0ab]">Alert when daily goal remains unfinished</div>
          </div>
          <div onClick={() => setForm({ ...form, alarm_enabled: !form.alarm_enabled })} className={`toggle-track ${form.alarm_enabled ? 'active' : ''}`}>
            <div className="toggle-thumb" />
          </div>
        </div>

        <div className="flex items-center justify-between pt-3 border-t border-white/10">
          <div>
            <div className="text-sm font-medium text-[#f7f7f8]">Audio Effects</div>
            <div className="text-xs text-[#a1a0ab]">Play system beep & browser audio tone</div>
          </div>
          <div onClick={() => setForm({ ...form, sound_enabled: !form.sound_enabled })} className={`toggle-track ${form.sound_enabled ? 'active' : ''}`}>
            <div className="toggle-thumb" />
          </div>
        </div>
      </div>

      {/* Gemini Key */}
      <div className="carriage-card p-6 space-y-4">
        <h2 className="font-semibold text-[#f7f7f8] text-base flex items-center gap-2">
          <Key size={16} className="text-[#a78bfa]" /> Gemini AI Mentor Key
        </h2>
        <p className="text-xs text-[#a1a0ab] leading-relaxed">
          Optional: add a free Google Gemini API key for conversational code feedback and custom question generation.
        </p>

        <div className="flex gap-2">
          <div className="relative flex-1">
            <input
              type={showKey ? 'text' : 'password'}
              value={form.gemini_api_key || ''}
              onChange={(e) => setForm({ ...form, gemini_api_key: e.target.value })}
              placeholder="Paste GEMINI_API_KEY..."
              className="input-glass pr-10 text-sm font-mono"
            />
            <button
              type="button"
              onClick={() => setShowKey(!showKey)}
              className="absolute right-3 top-1/2 -translate-y-1/2 text-[#6b7280] hover:text-[#f7f7f8]"
            >
              {showKey ? <EyeOff size={15} /> : <Eye size={15} />}
            </button>
          </div>
          <button onClick={handleTestAI} disabled={testingAI} className="btn-frosted-ghost h-[42px] text-xs px-4 flex items-center gap-1.5">
            <Sparkles size={13} /> {testingAI ? 'Testing...' : 'Test'}
          </button>
        </div>

        {aiStatus && (
          <div className="p-3 rounded-[8px] bg-[#0b0b0f] border border-white/10 text-xs flex items-center gap-2" style={{ color: aiStatus.ok ? '#42946e' : '#eab38a' }}>
            {aiStatus.ok ? <CheckCircle2 size={14} /> : <AlertTriangle size={14} />}
            <span>{aiStatus.message}</span>
          </div>
        )}
      </div>

      {/* Study Goal */}
      <div className="carriage-card p-6 space-y-4">
        <div className="flex items-center justify-between">
          <h2 className="font-semibold text-[#f7f7f8] text-base flex items-center gap-2">
            <Sliders size={16} className="text-[#42946e]" /> Daily Question Goal
          </h2>
          <span className="font-mono text-sm text-[#a78bfa]">{form.daily_goal} / day</span>
        </div>
        <input
          type="range"
          min={5}
          max={20}
          value={form.daily_goal}
          onChange={(e) => setForm({ ...form, daily_goal: Number(e.target.value) })}
          className="w-full accent-[#553f83] cursor-pointer"
        />
        <div className="flex justify-between text-xs text-[#6b7280]">
          <span>5 (Light)</span>
          <span>15 (Recommended)</span>
          <span>20 (Intensive)</span>
        </div>
      </div>

      <button onClick={handleSave} disabled={saving} className="btn-deploy-violet w-full h-[48px] text-sm flex items-center justify-center gap-2">
        <Save size={15} /> {saving ? 'Saving...' : 'Save Settings'}
      </button>

      {/* Backup & Reset */}
      <div className="carriage-card p-6 space-y-4">
        <h2 className="font-semibold text-[#f7f7f8] text-sm">Data Management</h2>
        <div className="flex flex-wrap gap-3">
          <button onClick={handleExport} className="btn-frosted-ghost h-9 text-xs px-3.5 flex items-center gap-1.5">
            <Download size={13} /> Export JSON Backup
          </button>
          <button onClick={() => handleReset('streak')} className="btn-frosted-ghost h-9 text-xs px-3.5 flex items-center gap-1.5 text-[#eab38a]">
            <RotateCcw size={13} /> Reset Streak
          </button>
          <button onClick={() => handleReset('all')} className="btn-frosted-ghost h-9 text-xs px-3.5 flex items-center gap-1.5 text-[#ef4444]">
            <RotateCcw size={13} /> Reset All Data
          </button>
        </div>
      </div>
    </div>
  )
}
