import { ArrowRight } from 'lucide-react'

export default function BoardingDoor({ onBoard }) {
  return (
    <section
      className="relative overflow-hidden py-24 px-6 border-t border-white/10"
      style={{ backgroundColor: '#13111c' }}
    >
      {/* Line-drawn Train Carriage Silhouette & Opening Sliding Doors */}
      <svg
        viewBox="0 0 1200 360"
        preserveAspectRatio="xMidYMid slice"
        className="absolute inset-0 w-full h-full pointer-events-none select-none"
        aria-hidden="true"
      >
        <defs>
          <radialGradient id="doorGlow" cx="50%" cy="52%" r="42%">
            <stop offset="0%" stopColor="#aa0aaa" stopOpacity="0.28" />
            <stop offset="55%" stopColor="#6d1dbd" stopOpacity="0.14" />
            <stop offset="100%" stopColor="#13111c" stopOpacity="0" />
          </radialGradient>
        </defs>
        <rect width="1200" height="360" fill="url(#doorGlow)" />
        {/* Carriage outline */}
        <rect x="80" y="34" width="1040" height="292" rx="18" fill="none" stroke="rgba(255,255,255,0.1)" strokeWidth="1.2" />
        {/* Left & Right rounded carriage windows */}
        <rect x="130" y="95" width="150" height="120" rx="14" fill="rgba(11,11,15,0.65)" stroke="rgba(255,255,255,0.12)" />
        <rect x="310" y="95" width="110" height="120" rx="14" fill="rgba(11,11,15,0.65)" stroke="rgba(255,255,255,0.12)" />
        <rect x="780" y="95" width="110" height="120" rx="14" fill="rgba(11,11,15,0.65)" stroke="rgba(255,255,255,0.12)" />
        <rect x="920" y="95" width="150" height="120" rx="14" fill="rgba(11,11,15,0.65)" stroke="rgba(255,255,255,0.12)" />
        {/* Open Sliding Door Frame */}
        <rect x="460" y="54" width="280" height="272" rx="12" fill="rgba(11,11,15,0.55)" stroke="rgba(234,179,138,0.25)" />
        <line x1="60" y1="326" x2="1140" y2="326" stroke="rgba(255,255,255,0.14)" strokeWidth="1.5" />
      </svg>

      <div className="relative z-10 max-w-2xl mx-auto text-center space-y-5">
        <h2 className="font-station-tight text-3xl md:text-[40px] text-white">
          A stronger placement future is now boarding.
        </h2>
        <p className="text-lg md:text-[20px] leading-[28px] text-[#a1a0ab]">
          Step into today’s 15 mixed problems, test your code live, and build an unbreakable interview streak.
        </p>
        <div className="pt-3">
          <button
            onClick={onBoard}
            className="btn-all-aboard inline-flex items-center gap-2.5 text-[20px] leading-[32px]"
          >
            All Aboard <ArrowRight size={20} />
          </button>
        </div>
      </div>
    </section>
  )
}
