import { motion, AnimatePresence } from 'framer-motion'
import { useState, useEffect } from 'react'

const STEPS = [
  { id: 1, label: 'Extracting resume text...', icon: '📄' },
  { id: 2, label: 'Running NLP analysis...', icon: '🧠' },
  { id: 3, label: 'Matching skills & keywords...', icon: '🎯' },
  { id: 4, label: 'Calculating ATS score...', icon: '📊' },
  { id: 5, label: 'Generating AI suggestions...', icon: '✨' },
  { id: 6, label: 'Preparing your report...', icon: '📋' },
]

export default function LoadingScreen() {
  const [currentStep, setCurrentStep] = useState(0)

  useEffect(() => {
    const interval = setInterval(() => {
      setCurrentStep(prev => {
        if (prev < STEPS.length - 1) return prev + 1
        return prev
      })
    }, 1800)
    return () => clearInterval(interval)
  }, [])

  return (
    <motion.div
      className="loading-overlay"
      initial={{ opacity: 0 }}
      animate={{ opacity: 1 }}
      exit={{ opacity: 0 }}
      transition={{ duration: 0.3 }}
    >
      {/* Spinning rings */}
      <div className="loading-spinner-container">
        <div className="loading-ring loading-ring-1" />
        <div className="loading-ring loading-ring-2" />
        <div className="loading-ring loading-ring-3" />
        <div className="loading-center">🤖</div>
      </div>

      {/* Title */}
      <motion.div
        className="loading-title"
        animate={{ opacity: [0.7, 1, 0.7] }}
        transition={{ duration: 2, repeat: Infinity }}
      >
        AI is analyzing your resume
        <br />
        <span style={{ fontSize: '15px', color: 'var(--text-secondary)', fontWeight: 400 }}>
          This takes about 10–20 seconds
        </span>
      </motion.div>

      {/* Steps */}
      <div className="loading-steps">
        {STEPS.map((step, index) => (
          <motion.div
            key={step.id}
            className={`loading-step ${
              index === currentStep ? 'active' : index < currentStep ? 'done' : ''
            }`}
            initial={{ opacity: 0, x: -20 }}
            animate={{ opacity: index <= currentStep ? 1 : 0.4, x: 0 }}
            transition={{ delay: index * 0.1, duration: 0.3 }}
          >
            <div className="step-dot" />
            <span style={{ fontSize: '16px' }}>
              {index < currentStep ? '✓' : step.icon}
            </span>
            <span>{step.label}</span>
          </motion.div>
        ))}
      </div>
    </motion.div>
  )
}
