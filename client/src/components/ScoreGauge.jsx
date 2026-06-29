import { useEffect, useRef, useState } from 'react'

function getScoreColor(score) {
  if (score >= 80) return '#10b981'
  if (score >= 60) return '#3b82f6'
  if (score >= 40) return '#f59e0b'
  return '#f43f5e'
}

function getScoreGradient(score) {
  if (score >= 80) return 'var(--gradient-success)'
  if (score >= 60) return 'var(--gradient-primary)'
  if (score >= 40) return 'linear-gradient(135deg, #f59e0b, #f97316)'
  return 'var(--gradient-warn)'
}

function getBarClass(score) {
  if (score >= 80) return { background: 'linear-gradient(90deg, #10b981, #06b6d4)' }
  if (score >= 60) return { background: 'linear-gradient(90deg, #3b82f6, #8b5cf6)' }
  if (score >= 40) return { background: 'linear-gradient(90deg, #f59e0b, #f97316)' }
  return { background: 'linear-gradient(90deg, #f43f5e, #ec4899)' }
}

// ── ANIMATED SCORE CIRCLE ──────────────────────────────────
export function ScoreCircle({ score, size = 160 }) {
  const [displayScore, setDisplayScore] = useState(0)
  const radius = (size - 20) / 2
  const circumference = 2 * Math.PI * radius
  const strokeDashoffset = circumference - (displayScore / 100) * circumference

  useEffect(() => {
    let start = 0
    const target = score
    const duration = 1500
    const startTime = performance.now()

    const animate = (currentTime) => {
      const elapsed = currentTime - startTime
      const progress = Math.min(elapsed / duration, 1)
      const eased = 1 - Math.pow(1 - progress, 3)
      setDisplayScore(Math.round(start + (target - start) * eased))
      if (progress < 1) requestAnimationFrame(animate)
    }
    requestAnimationFrame(animate)
  }, [score])

  const color = getScoreColor(score)

  return (
    <div className="score-circle" style={{ width: size, height: size }}>
      <svg width={size} height={size} style={{ transform: 'rotate(-90deg)' }}>
        <circle
          className="score-circle-bg"
          cx={size / 2}
          cy={size / 2}
          r={radius}
          strokeWidth={10}
          fill="none"
          stroke="rgba(255,255,255,0.06)"
        />
        <circle
          className="score-circle-fill"
          cx={size / 2}
          cy={size / 2}
          r={radius}
          strokeWidth={10}
          fill="none"
          stroke={color}
          strokeLinecap="round"
          strokeDasharray={circumference}
          strokeDashoffset={strokeDashoffset}
          style={{ transition: 'stroke-dashoffset 1.5s cubic-bezier(0.4,0,0.2,1)', filter: `drop-shadow(0 0 8px ${color})` }}
        />
      </svg>
      <div className="score-number">
        <span className="score-value" style={{ color }}>{displayScore}</span>
        <span className="score-max">/100</span>
      </div>
    </div>
  )
}

// ── MINI SCORE CARD ────────────────────────────────────────
export function ScoreCard({ label, value, icon }) {
  const [display, setDisplay] = useState(0)

  useEffect(() => {
    let start = 0
    const duration = 1200
    const startTime = performance.now()
    const animate = (now) => {
      const p = Math.min((now - startTime) / duration, 1)
      const eased = 1 - Math.pow(1 - p, 3)
      setDisplay(Math.round(start + (value - start) * eased))
      if (p < 1) requestAnimationFrame(animate)
    }
    requestAnimationFrame(animate)
  }, [value])

  return (
    <div className="score-card">
      <div className="score-card-label">
        {icon && <span style={{ marginRight: 6 }}>{icon}</span>}
        {label}
      </div>
      <div className="score-card-value" style={{ color: getScoreColor(value) }}>
        {display}%
      </div>
      <div className="score-bar">
        <div
          className="score-bar-fill"
          style={{ width: `${value}%`, ...getBarClass(value) }}
        />
      </div>
    </div>
  )
}

// ── INTERVIEW PROBABILITY BAR ──────────────────────────────
export function InterviewProbability({ probability }) {
  const [display, setDisplay] = useState(0)

  useEffect(() => {
    let start = 0
    const duration = 1600
    const startTime = performance.now()
    const animate = (now) => {
      const p = Math.min((now - startTime) / duration, 1)
      const eased = 1 - Math.pow(1 - p, 4)
      setDisplay(Math.round(start + (probability - start) * eased))
      if (p < 1) requestAnimationFrame(animate)
    }
    requestAnimationFrame(animate)
  }, [probability])

  const color = getScoreColor(probability)
  const emoji = probability >= 70 ? '🔥' : probability >= 50 ? '💼' : probability >= 30 ? '📈' : '⚠️'

  return (
    <div className="interview-prob">
      <div className="interview-icon">{emoji}</div>
      <div className="interview-content">
        <div className="interview-title">Predicted Interview Chance</div>
        <div className="interview-bar">
          <div
            className="interview-bar-fill"
            style={{
              width: `${display}%`,
              background: `linear-gradient(90deg, ${color}, ${color}99)`
            }}
          />
        </div>
        <p style={{ fontSize: '13px', color: 'var(--text-muted)', marginTop: '4px' }}>
          {probability >= 70
            ? 'Strong candidate — likely to get shortlisted'
            : probability >= 50
            ? 'Good chance — focus on the suggestions below'
            : probability >= 30
            ? 'Fair chance — significant improvements needed'
            : 'Low chance — consider a resume overhaul'}
        </p>
      </div>
      <div className="interview-percent" style={{ color }}>{display}%</div>
    </div>
  )
}
