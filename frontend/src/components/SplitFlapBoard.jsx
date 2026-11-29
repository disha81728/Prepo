export default function SplitFlapBoard({ items = [] }) {
  return (
    <div className="w-full py-12 px-4 border-y border-white/10" style={{ backgroundColor: '#13111c' }}>
      <div className="max-w-[1160px] mx-auto space-y-6">
        <div className="text-center space-y-2 mb-8">
          <h2 className="font-trust-serif text-3xl md:text-[40px] text-white">
            Live departure board
          </h2>
          <p className="text-sm text-[#a1a0ab]">
            Real-time telemetry from your placement preparation journey.
          </p>
        </div>

        <div className="grid gap-4 md:gap-5">
          {items.map((row) => {
            const labelChars = row.label.toUpperCase().padEnd(8, ' ').slice(0, 8).split('')
            const valChars = String(row.value).toUpperCase().padStart(6, ' ').slice(-6).split('')
            const unitChars = (row.unit || '').toUpperCase().slice(0, 4).split('')

            return (
              <div
                key={row.label}
                className="flex flex-wrap items-center justify-center md:justify-between gap-2 py-2 border-b border-white/[0.06] last:border-b-0"
              >
                {/* Label Flaps (Track Gray #6b7280) */}
                <div className="flex gap-1.5">
                  {labelChars.map((ch, i) => (
                    <div key={i} className="split-flap-tile text-[#6b7280]">
                      {ch}
                    </div>
                  ))}
                </div>

                {/* Value + Unit Flaps (Platform White #f7f7f8) */}
                <div className="flex items-center gap-3">
                  <div className="flex gap-1.5">
                    {valChars.map((ch, i) => (
                      <div key={i} className="split-flap-tile text-[#f7f7f8]">
                        {ch}
                      </div>
                    ))}
                  </div>
                  {unitChars.length > 0 && (
                    <div className="hidden sm:flex gap-1.5">
                      {unitChars.map((ch, i) => (
                        <div key={i} className="split-flap-tile text-[#a1a0ab]">
                          {ch}
                        </div>
                      ))}
                    </div>
                  )}
                </div>
              </div>
            )
          })}
        </div>
      </div>
    </div>
  )
}
