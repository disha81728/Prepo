export default function DuskHeroArtwork() {
  return (
    <svg
      viewBox="0 0 1280 560"
      preserveAspectRatio="xMidYMid slice"
      className="absolute inset-0 w-full h-full pointer-events-none select-none"
      aria-hidden="true"
    >
      <defs>
        <linearGradient id="duskSkyGrad" x1="0%" y1="0%" x2="0%" y2="100%">
          <stop offset="0%" stopColor="#13111c" />
          <stop offset="38%" stopColor="#231c36" />
          <stop offset="68%" stopColor="#3c2b4a" />
          <stop offset="88%" stopColor="#5e3d4c" stopOpacity="0.65" />
          <stop offset="100%" stopColor="#13111c" />
        </linearGradient>
        <radialGradient id="duskHorizonGlow" cx="50%" cy="62%" r="55%">
          <stop offset="0%" stopColor="#eab38a" stopOpacity="0.22" />
          <stop offset="50%" stopColor="#553f83" stopOpacity="0.18" />
          <stop offset="100%" stopColor="#13111c" stopOpacity="0" />
        </radialGradient>
        <linearGradient id="cloudMauve" x1="0%" y1="0%" x2="0%" y2="100%">
          <stop offset="0%" stopColor="#4f3e69" stopOpacity="0.45" />
          <stop offset="100%" stopColor="#241c33" stopOpacity="0.1" />
        </linearGradient>
        <linearGradient id="cloudPeach" x1="0%" y1="0%" x2="100%" y2="0%">
          <stop offset="0%" stopColor="#eab38a" stopOpacity="0.14" />
          <stop offset="50%" stopColor="#9e6d7a" stopOpacity="0.18" />
          <stop offset="100%" stopColor="#42946e" stopOpacity="0.08" />
        </linearGradient>
      </defs>

      <rect width="1280" height="560" fill="url(#duskSkyGrad)" />
      <rect width="1280" height="560" fill="url(#duskHorizonGlow)" />

      {/* Quiet Starfield */}
      {[
        [110, 62, 1.2, 0.55], [240, 44, 1.5, 0.7], [390, 88, 1.1, 0.45],
        [520, 38, 1.4, 0.65], [640, 74, 1.0, 0.4], [790, 48, 1.6, 0.75],
        [930, 92, 1.1, 0.5], [1080, 56, 1.4, 0.6], [1195, 110, 1.2, 0.45],
        [170, 145, 1.0, 0.4], [310, 128, 1.3, 0.5], [880, 140, 1.1, 0.55],
        [1020, 130, 1.5, 0.6], [65, 195, 1.2, 0.35], [1160, 185, 1.1, 0.4],
      ].map(([cx, cy, r, op], i) => (
        <circle key={i} cx={cx} cy={cy} r={r} fill="#f7f7f8" opacity={op} />
      ))}

      {/* Painted Dusk Clouds */}
      <path
        d="M-40 245 Q110 190 260 225 T540 215 T830 230 T1120 205 T1320 235 L1320 350 L-40 350 Z"
        fill="url(#cloudMauve)"
      />
      <path
        d="M-20 305 Q170 265 360 292 T720 282 T1060 296 T1310 278 L1310 400 L-20 400 Z"
        fill="url(#cloudPeach)"
      />

      {/* Distant Dusk Mountain Ridge */}
      <path
        d="M0 390 L165 332 L310 366 L490 315 L650 358 L840 322 L1030 364 L1185 328 L1280 354 L1280 560 L0 560 Z"
        fill="#161422"
        opacity="0.88"
      />

      {/* Elevated Railway Viaduct & Passing Dusk Train */}
      <line x1="0" y1="418" x2="1280" y2="418" stroke="rgba(255,255,255,0.12)" strokeWidth="1.5" />
      <g opacity="0.65">
        <rect x="780" y="401" width="64" height="14" rx="3" fill="#0b0b0f" stroke="rgba(255,255,255,0.2)" />
        <rect x="850" y="401" width="64" height="14" rx="3" fill="#0b0b0f" stroke="rgba(255,255,255,0.2)" />
        <rect x="920" y="401" width="64" height="14" rx="3" fill="#0b0b0f" stroke="rgba(255,255,255,0.2)" />
        <rect x="990" y="401" width="70" height="14" rx="4" fill="#0b0b0f" stroke="rgba(234,179,138,0.45)" />
        {[790, 804, 818, 860, 874, 888, 930, 944, 958, 1000, 1014, 1028].map((wx, idx) => (
          <rect key={idx} x={wx} y="405" width="9" height="4" rx="1" fill="#eab38a" opacity="0.7" />
        ))}
        <circle cx="1056" cy="409" r="2.2" fill="#eab38a" />
      </g>
    </svg>
  )
}
