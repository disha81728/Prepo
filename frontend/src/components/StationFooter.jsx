import { Link } from 'react-router-dom'

export function PrepRoundel({ size = 28 }) {
  return (
    <svg width={size} height={size} viewBox="0 0 32 32" fill="none" aria-hidden="true">
      <circle cx="16" cy="16" r="14" fill="#1c1a28" stroke="rgba(255,255,255,0.22)" strokeWidth="1.5" />
      <rect x="9" y="8" width="14" height="12" rx="3" stroke="#f7f7f8" strokeWidth="1.6" />
      <line x1="9" y1="14" x2="23" y2="14" stroke="#a78bfa" strokeWidth="1.4" />
      <circle cx="12.5" cy="17" r="1" fill="#42946e" />
      <circle cx="19.5" cy="17" r="1" fill="#eab38a" />
      <line x1="11" y1="20" x2="9" y2="24" stroke="#f7f7f8" strokeWidth="1.5" strokeLinecap="round" />
      <line x1="21" y1="20" x2="23" y2="24" stroke="#f7f7f8" strokeWidth="1.5" strokeLinecap="round" />
    </svg>
  )
}

export default function StationFooter({ totalQuestions = 127 }) {
  return (
    <footer className="border-t border-white/10 pt-12 pb-20 px-4" style={{ backgroundColor: '#13111c' }}>
      <div className="max-w-[1280px] mx-auto space-y-12">
        <div className="grid lg:grid-cols-12 gap-8">
          {/* Two Carriage Panel Feature Cards */}
          <div className="lg:col-span-5 grid sm:grid-cols-2 lg:grid-cols-1 gap-4">
            <div className="carriage-card px-6 py-4 space-y-1.5">
              <div className="text-base font-medium text-[#f7f7f8]">
                127-Question Bank · <span className="text-[#a78bfa]">All 4 Placement Stages</span>
              </div>
              <p className="text-sm text-[#a1a0ab]">
                Aptitude, DSA coding, Core CS, SQL, Python/C/Java internals, Puzzles, LLD & HR deep-dives.
              </p>
              <Link to="/daily" className="inline-block text-sm text-[#f7f7f8] underline underline-offset-4 pt-1">
                Explore today’s departure →
              </Link>
            </div>

            <div className="carriage-card px-6 py-4 space-y-1.5">
              <div className="text-base font-medium text-[#f7f7f8]">
                Smart Buzzer & Review · <span className="text-[#a78bfa]">Zero Broken Streaks</span>
              </div>
              <p className="text-sm text-[#a1a0ab]">
                Missed problems auto-schedule into spaced repetition alongside daily reminder alarms.
              </p>
              <Link to="/settings" className="inline-block text-sm text-[#f7f7f8] underline underline-offset-4 pt-1">
                Configure alarm schedule →
              </Link>
            </div>
          </div>

          {/* Link Columns */}
          <div className="lg:col-span-7 grid grid-cols-2 sm:grid-cols-3 gap-8">
            <div className="space-y-2.5">
              <div className="text-sm font-semibold text-[#f7f7f8]">Stations</div>
              <div className="flex flex-col space-y-2 text-[15px] leading-[26px] text-[#a1a0ab]">
                <Link to="/" className="hover:text-[#f7f7f8]">Station Overview</Link>
                <Link to="/daily" className="hover:text-[#f7f7f8]">Daily 15 Mixed Set</Link>
                <Link to="/mock" className="hover:text-[#f7f7f8]">Mock Interview</Link>
                <Link to="/journal" className="hover:text-[#f7f7f8]">Mistake Journal</Link>
              </div>
            </div>

            <div className="space-y-2.5">
              <div className="text-sm font-semibold text-[#f7f7f8]">Telemetry</div>
              <div className="flex flex-col space-y-2 text-[15px] leading-[26px] text-[#a1a0ab]">
                <Link to="/progress" className="hover:text-[#f7f7f8]">90-Day Heatmap</Link>
                <Link to="/progress" className="hover:text-[#f7f7f8]">Weekly Report Card</Link>
                <Link to="/progress" className="hover:text-[#f7f7f8]">Concept Web Map</Link>
                <Link to="/settings" className="hover:text-[#f7f7f8]">Export JSON Backup</Link>
              </div>
            </div>

            <div className="space-y-2.5">
              <div className="text-sm font-semibold text-[#f7f7f8]">Engines</div>
              <div className="flex flex-col space-y-2 text-[15px] leading-[26px] text-[#a1a0ab]">
                <span className="text-[#a1a0ab]">Python AST Evaluator</span>
                <span className="text-[#a1a0ab]">3-Level AI Hint Mentor</span>
                <span className="text-[#a1a0ab]">Gemini Question Gen</span>
                <span className="text-[#a1a0ab]">{totalQuestions} Curated Problems</span>
              </div>
            </div>
          </div>
        </div>

        <div className="pt-6 border-t border-white/10 flex flex-wrap items-center justify-between gap-4">
          <div className="flex items-center gap-3">
            <PrepRoundel size={24} />
            <span className="text-sm font-medium text-[#f7f7f8]">PrepMaster Station</span>
            <span className="text-xs text-[#6b7280]">BTech CSE Placement Console</span>
          </div>

          <div className="font-mono text-xs flex items-center gap-2 text-[#42946e]">
            <span className="inline-block w-2 h-2 rounded-full bg-[#42946e]" />
            <span>All systems operational</span>
          </div>
        </div>
      </div>
    </footer>
  )
}
