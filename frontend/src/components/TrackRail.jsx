export function TrainMark({ color = '#42946e' }) {
  return (
    <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke={color} strokeWidth="1.6" strokeLinecap="round" strokeLinejoin="round">
      <rect x="5" y="3" width="14" height="14" rx="3" />
      <path d="M5 10h14" />
      <path d="M9 14h.01" />
      <path d="M15 14h.01" />
      <path d="m8 17-2 4" />
      <path d="m16 17 2 4" />
      <path d="M9 3v2" />
      <path d="M15 3v2" />
    </svg>
  )
}

export default function TrackRail({ accent = 'default', children }) {
  const colorMap = {
    default: '#6b7280',
    green: '#42946e',
    peach: '#eab38a',
    lilac: '#a78bfa',
  }
  const stroke = colorMap[accent] || colorMap.default

  return (
    <div className="relative pl-10 md:pl-14">
      {/* Vertical Rail */}
      <div
        className="absolute left-3 md:left-4 top-0 bottom-0 w-px"
        style={{ backgroundColor: stroke, opacity: 0.45 }}
      />
      {/* Small Outline Train at Head */}
      <div
        className="absolute left-[3px] md:left-[7px] top-0 p-0.5 rounded"
        style={{ backgroundColor: 'inherit' }}
      >
        <TrainMark color={stroke} />
      </div>
      {/* Hollow Ring Node aligned with Chapter Tag */}
      <div
        className="absolute left-[8px] md:left-[12px] top-9 w-2.5 h-2.5 rounded-full"
        style={{
          backgroundColor: '#13111c',
          border: `2px solid ${stroke}`,
        }}
      />
      {children}
    </div>
  )
}
