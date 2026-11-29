import { useState } from 'react'
import { Network } from 'lucide-react'

const NODE_POSITIONS = {
  dsa: { x: 250, y: 155 },
  arrays: { x: 95, y: 55 },
  sorting: { x: 245, y: 40 },
  linked_list: { x: 85, y: 155 },
  stacks_queues: { x: 95, y: 255 },
  backtracking: { x: 235, y: 265 },
  trees: { x: 405, y: 55 },
  graphs: { x: 545, y: 110 },
  dp: { x: 395, y: 215 },
  dbms: { x: 690, y: 55 },
  sql_node: { x: 825, y: 110 },
  os: { x: 680, y: 185 },
  cn: { x: 820, y: 215 },
  python_node: { x: 545, y: 255 },
  oop_node: { x: 240, y: 345 },
  c_java: { x: 95, y: 345 },
  lld_node: { x: 410, y: 345 },
  aptitude: { x: 560, y: 345 },
  hr_projects: { x: 745, y: 335 },
}

const CAT_COLORS = {
  DSA: '#a78bfa',
  'Core CS': '#42946e',
  SQL: '#42946e',
  Python: '#f7f7f8',
  'C/Java': '#eab38a',
  OOP: '#a78bfa',
  LLD: '#553f83',
  Aptitude: '#42946e',
  'HR & Projects': '#eab38a',
}

export default function ConceptWeb({ nodes = [], edges = [] }) {
  const [selected, setSelected] = useState(null)
  const nodeMap = Object.fromEntries(nodes.map((n) => [n.id, n]))

  return (
    <div className="console-window console-grid p-6 space-y-4">
      <div className="flex flex-wrap items-center justify-between gap-3">
        <div>
          <h2 className="font-semibold text-[#f7f7f8] text-base flex items-center gap-2">
            <Network size={16} className="text-[#a78bfa]" /> Concept Web & Placement Architecture
          </h2>
          <p className="text-[#a1a0ab] text-xs">Click any node to trace prerequisite dependencies and mastery %</p>
        </div>
        {selected && (
          <span className="chapter-tag chapter-tag-violet text-xs py-1 px-2.5">
            {selected.label} · {Math.round((selected.mastery || 0) * 100)}%
          </span>
        )}
      </div>

      <div className="overflow-x-auto">
        <svg viewBox="0 0 920 400" className="w-full min-w-[700px] h-[350px]">
          {edges.map((edge, idx) => {
            const p1 = NODE_POSITIONS[edge.source]
            const p2 = NODE_POSITIONS[edge.target]
            if (!p1 || !p2) return null
            const isHighlighted = selected && (selected.id === edge.source || selected.id === edge.target)
            return (
              <line
                key={idx}
                x1={p1.x}
                y1={p1.y}
                x2={p2.x}
                y2={p2.y}
                stroke={isHighlighted ? '#a78bfa' : 'rgba(255,255,255,0.12)'}
                strokeWidth={isHighlighted ? 2 : 1.2}
                strokeDasharray={edge.relationship === 'related' ? '4 4' : undefined}
              />
            )
          })}

          {nodes.map((node) => {
            const pos = NODE_POSITIONS[node.id]
            if (!pos) return null
            const color = CAT_COLORS[node.category] || '#a78bfa'
            const isSelected = selected?.id === node.id
            const masteryPct = Math.round((node.mastery || 0) * 100)

            return (
              <g key={node.id} transform={`translate(${pos.x}, ${pos.y})`} onClick={() => setSelected(node)} style={{ cursor: 'pointer' }}>
                <circle
                  r={isSelected ? 24 : 19}
                  fill="#1c1a28"
                  stroke={isSelected ? '#f7f7f8' : color}
                  strokeWidth={isSelected ? 2.2 : 1.5}
                />
                <text textAnchor="middle" dy="3.5" fill="#f7f7f8" fontSize="9.5" fontFamily="monospace" fontWeight="500">
                  {masteryPct}%
                </text>
                <text textAnchor="middle" dy="33" fill="#a1a0ab" fontSize="10.5" fontWeight="500">
                  {node.label.length > 18 ? `${node.label.slice(0, 16)}…` : node.label}
                </text>
              </g>
            )
          })}
        </svg>
      </div>

      {selected && (
        <div className="p-3 rounded-[8px] bg-[#1c1a28] border border-white/10 text-xs text-[#a1a0ab]">
          <strong className="text-[#f7f7f8]">{selected.label}</strong> ({selected.difficulty}) — Linked to:{' '}
          {edges
            .filter((e) => e.source === selected.id || e.target === selected.id)
            .map((e) => {
              const otherId = e.source === selected.id ? e.target : e.source
              return `${nodeMap[otherId]?.label || otherId} (${e.relationship})`
            })
            .join(', ') || 'Independent module'}
        </div>
      )}
    </div>
  )
}
