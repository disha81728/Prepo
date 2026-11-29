import { useState } from 'react'
import { NavLink, Link, useLocation } from 'react-router-dom'
import { Menu, X } from 'lucide-react'
import useProgress from '../hooks/useProgress'
import { PrepRoundel } from './StationFooter'

const NAV_ITEMS = [
  { to: '/', label: 'Station' },
  { to: '/daily', label: 'Daily 15' },
  { to: '/mock', label: 'Mock Round' },
  { to: '/journal', label: 'Journal' },
  { to: '/progress', label: 'Analytics' },
]

export default function Navbar() {
  const [mobileOpen, setMobileOpen] = useState(false)
  const location = useLocation()
  const { progress } = useProgress(30000)

  const streak = progress?.streak ?? 0
  const xp = progress?.xp ?? 0

  return (
    <header className="sticky top-0 z-50 h-[72px] w-full bg-[#13111c]/95 backdrop-blur-md">
      <div className="max-w-[1280px] mx-auto h-full px-4 md:px-6 flex items-center justify-between gap-4">
        {/* Left: Roundel Wordmark */}
        <Link to="/" className="flex items-center gap-2.5 flex-shrink-0">
          <PrepRoundel size={28} />
          <span className="font-sans font-semibold text-base text-[#f7f7f8] tracking-tight">
            PrepMaster
          </span>
        </Link>

        {/* Center: Transparent Nav Links */}
        <nav className="hidden md:flex items-center gap-1">
          {NAV_ITEMS.map(({ to, label }) => {
            const isActive = location.pathname === to || (to !== '/' && location.pathname.startsWith(to))
            return (
              <NavLink
                key={to}
                to={to}
                className={`px-3 py-1.5 rounded-[6px] text-[16px] leading-[24px] font-normal transition-colors ${
                  isActive
                    ? 'text-[#a78bfa] bg-white/[0.06]'
                    : 'text-[#f7f7f8]/85 hover:text-[#f7f7f8] hover:bg-white/[0.04]'
                }`}
              >
                {label}
              </NavLink>
            )
          })}
        </nav>

        {/* Right: Ghost Links & Status */}
        <div className="hidden md:flex items-center gap-2">
          <span className="font-mono text-xs text-[#a1a0ab] px-2.5 py-1 rounded-[6px] bg-[#0b0b0f] border border-white/10">
            <span className="text-[#eab38a]">{streak}d</span> · <span className="text-[#f7f7f8]">{xp} XP</span>
          </span>
          <Link
            to="/settings"
            className="h-[40px] px-3 inline-flex items-center rounded-[6px] text-[14px] font-medium text-[#f7f7f8]/85 hover:text-[#f7f7f8] hover:bg-white/[0.06] transition-colors"
          >
            Settings
          </Link>
          <Link
            to="/daily"
            className="h-[40px] px-3.5 inline-flex items-center rounded-[6px] text-[14px] font-medium text-[#f7f7f8] bg-[#553f83] border border-white/15 hover:bg-[#624a94] transition-colors"
          >
            Board Daily →
          </Link>
        </div>

        {/* Mobile Toggle */}
        <button
          onClick={() => setMobileOpen(!mobileOpen)}
          className="md:hidden p-2 rounded-[6px] text-[#f7f7f8] bg-white/[0.06]"
          aria-label="Toggle Menu"
        >
          {mobileOpen ? <X size={18} /> : <Menu size={18} />}
        </button>
      </div>

      {/* Mobile Drawer */}
      {mobileOpen && (
        <div className="md:hidden bg-[#13111c] border-b border-white/10 px-4 py-4 space-y-2">
          {[...NAV_ITEMS, { to: '/settings', label: 'Settings' }].map(({ to, label }) => (
            <NavLink
              key={to}
              to={to}
              onClick={() => setMobileOpen(false)}
              className="block px-3 py-2 rounded-[6px] text-sm text-[#f7f7f8] hover:bg-white/[0.06]"
            >
              {label}
            </NavLink>
          ))}
        </div>
      )}
    </header>
  )
}
