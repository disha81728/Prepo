import { useState, useEffect, useCallback } from 'react'
import { getProgress } from '../utils/api'

export const LEVEL_INFO = [
  { level: 1, name: 'Beginner', minXP: 0, maxXP: 500, color: '#6b7280' },
  { level: 2, name: 'Coder', minXP: 500, maxXP: 1500, color: '#3b82f6' },
  { level: 3, name: 'Developer', minXP: 1500, maxXP: 3500, color: '#8b5cf6' },
  { level: 4, name: 'Engineer', minXP: 3500, maxXP: 7000, color: '#06b6d4' },
  { level: 5, name: 'Placement-Ready', minXP: 7000, maxXP: 10000, color: '#f59e0b' },
]

export function getLevelMeta(xp = 0) {
  let current = LEVEL_INFO[0]
  for (const item of LEVEL_INFO) {
    if (xp >= item.minXP) current = item
  }
  const next = LEVEL_INFO.find((l) => l.level === current.level + 1)
  const span = next ? next.minXP - current.minXP : 3000
  const into = xp - current.minXP
  const pct = next ? Math.min(100, Math.max(0, Math.round((into / span) * 100))) : 100
  return {
    ...current,
    nextName: next ? next.name : 'Max Level',
    nextThreshold: next ? next.minXP : current.maxXP,
    xpToNext: next ? Math.max(0, next.minXP - xp) : 0,
    percent: pct,
  }
}

export default function useProgress(pollIntervalMs = 30000) {
  const [progress, setProgress] = useState(null)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(null)

  const refresh = useCallback(async () => {
    try {
      const data = await getProgress()
      setProgress(data)
      setError(null)
    } catch (err) {
      setError(err?.message || 'Failed to fetch progress')
    } finally {
      setLoading(false)
    }
  }, [])

  useEffect(() => {
    refresh()
    if (!pollIntervalMs) return undefined
    const timer = setInterval(refresh, pollIntervalMs)
    const onRefreshEvent = () => refresh()
    window.addEventListener('prepmaster-refresh', onRefreshEvent)
    return () => {
      clearInterval(timer)
      window.removeEventListener('prepmaster-refresh', onRefreshEvent)
    }
  }, [refresh, pollIntervalMs])

  return { progress, loading, error, refresh }
}
