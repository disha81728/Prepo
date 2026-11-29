import { useState } from 'react'
import { Bot, X, Lightbulb, Compass, Send, AlertCircle } from 'lucide-react'
import { getHint } from '../utils/api'

const HINT_LEVELS = [
  { level: 1, label: 'Gentle Nudge', desc: 'Subtle direction', color: '#42946e' },
  { level: 2, label: 'Concept', desc: 'Data structure / rule', color: '#a78bfa' },
  { level: 3, label: 'Blueprint', desc: 'Step-by-step logic', color: '#eab38a' },
]

export default function HintPanel({ questionId, currentCode = '', localHints = [], conceptBackground = '', onClose, onHintUsed }) {
  const [loading, setLoading] = useState(false)
  const [selectedLevel, setSelectedLevel] = useState(null)
  const [userQuestion, setUserQuestion] = useState('')
  const [hintHistory, setHintHistory] = useState([])

  const requestHint = async (level, customAsk = '') => {
    setLoading(true)
    setSelectedLevel(level)
    try {
      const res = await getHint(questionId, level, currentCode, customAsk)
      setHintHistory((prev) => [
        ...prev,
        {
          level,
          ask: customAsk,
          hint: res.hint,
          concept_reminder: res.concept_reminder,
          direction: res.direction,
        },
      ])
      if (onHintUsed) onHintUsed()
    } catch {
      const fallbackText =
        localHints[level - 1] ||
        'Break the problem into smaller cases and inspect the background concept card.'
      setHintHistory((prev) => [
        ...prev,
        {
          level,
          ask: customAsk,
          hint: fallbackText,
          concept_reminder: conceptBackground || 'Review time & space constraints carefully.',
          direction: 'Dry-run Example 1 on paper before writing code.',
        },
      ])
      if (onHintUsed) onHintUsed()
    } finally {
      setLoading(false)
    }
  }

  const handleAskSubmit = (e) => {
    e.preventDefault()
    if (!userQuestion.trim() || loading) return
    const q = userQuestion.trim()
    setUserQuestion('')
    requestHint(selectedLevel || 2, q)
  }

  return (
    <aside
      className="fixed top-0 right-0 h-full w-full sm:w-[400px] z-50 flex flex-col border-l border-white/10 bg-[#13111c]"
    >
      {/* Header */}
      <div className="p-5 flex items-center justify-between border-b border-white/10 bg-[#1c1a28]">
        <div className="flex items-center gap-3">
          <div className="w-9 h-9 rounded-[8px] flex items-center justify-center bg-[#553f83] border border-white/15">
            <Bot size={18} className="text-[#f7f7f8]" />
          </div>
          <div>
            <h3 className="font-semibold text-[#f7f7f8] text-sm">AI Mentor</h3>
            <p className="text-xs text-[#a1a0ab]">Guides without spoiling the answer</p>
          </div>
        </div>
        <button
          onClick={onClose}
          className="p-1.5 rounded-[6px] text-[#a1a0ab] hover:text-[#f7f7f8] hover:bg-white/[0.06]"
          aria-label="Close hint panel"
        >
          <X size={18} />
        </button>
      </div>

      {/* Warning */}
      <div className="mx-4 mt-4 p-3 rounded-[8px] flex items-center gap-2 text-xs text-[#eab38a] bg-[#eab38a]/10 border border-[#eab38a]/25">
        <AlertCircle size={14} className="flex-shrink-0" />
        <span>Using hints reduces XP earned by ~40–50%.</span>
      </div>

      {/* Hint Level Buttons */}
      <div className="p-4 space-y-2">
        <div className="text-xs font-medium uppercase tracking-wider text-[#6b7280]">
          Hint Depth
        </div>
        <div className="grid grid-cols-3 gap-2">
          {HINT_LEVELS.map((item) => (
            <button
              key={item.level}
              onClick={() => requestHint(item.level)}
              disabled={loading}
              className="p-2.5 rounded-[8px] text-left bg-[#0b0b0f] border transition-colors disabled:opacity-50"
              style={{
                borderColor: selectedLevel === item.level ? item.color : 'rgba(255,255,255,0.1)',
              }}
            >
              <div className="text-xs font-semibold" style={{ color: item.color }}>
                L{item.level} · {item.label}
              </div>
              <div className="text-[11px] text-[#a1a0ab] mt-0.5">{item.desc}</div>
            </button>
          ))}
        </div>
      </div>

      {/* Hint History */}
      <div className="flex-1 overflow-y-auto px-4 pb-4 space-y-3">
        {hintHistory.length === 0 && !loading && (
          <div className="text-center py-12 px-4">
            <Lightbulb size={24} className="mx-auto mb-2 text-[#a78bfa]" />
            <p className="text-sm font-medium text-[#f7f7f8]">Need a nudge?</p>
            <p className="text-xs text-[#a1a0ab] mt-1">
              Select a hint level above or ask a question about your current approach.
            </p>
          </div>
        )}

        {hintHistory.map((item, idx) => (
          <div key={idx} className="space-y-2">
            {item.ask && (
              <div className="ml-8 p-2.5 rounded-[8px] text-xs text-[#f7f7f8] bg-[#1b2132] border border-white/10">
                <span className="text-[#a78bfa] font-medium">You:</span> {item.ask}
              </div>
            )}

            <div className="speech-bubble space-y-2.5">
              <div className="text-xs font-semibold text-[#a78bfa]">Level {item.level} Hint</div>
              <p className="text-sm text-[#f7f7f8]/90 leading-relaxed whitespace-pre-wrap">{item.hint}</p>

              {item.concept_reminder && (
                <div className="p-2.5 rounded-[6px] text-xs bg-[#0b0b0f] border border-white/10">
                  <div className="font-medium text-[#42946e] mb-0.5">Concept Reminder</div>
                  <div className="text-[#a1a0ab]">{item.concept_reminder}</div>
                </div>
              )}

              {item.direction && (
                <div className="flex items-start gap-2 text-xs text-[#eab38a]">
                  <Compass size={13} className="flex-shrink-0 mt-0.5" />
                  <span>{item.direction}</span>
                </div>
              )}
            </div>
          </div>
        ))}

        {loading && (
          <div className="speech-bubble flex items-center gap-3">
            <div className="spinner spinner-sm" />
            <span className="text-xs text-[#a1a0ab]">Analyzing your code & logic...</span>
          </div>
        )}
      </div>

      {/* Input */}
      <form onSubmit={handleAskSubmit} className="p-4 flex gap-2 border-t border-white/10 bg-[#1c1a28]">
        <input
          type="text"
          value={userQuestion}
          onChange={(e) => setUserQuestion(e.target.value)}
          placeholder="Ask about your code or logic..."
          className="input-glass text-xs flex-1"
        />
        <button
          type="submit"
          disabled={!userQuestion.trim() || loading}
          className="btn-deploy-violet px-3.5 py-2 flex items-center justify-center disabled:opacity-40"
        >
          <Send size={14} />
        </button>
      </form>
    </aside>
  )
}
