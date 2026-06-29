import { useState } from 'react'
import axios from 'axios'
import { motion, AnimatePresence } from 'framer-motion'
import UploadZone from './components/UploadZone'
import LoadingScreen from './components/LoadingScreen'
import ResultsDashboard from './components/ResultsDashboard'

const API_BASE = import.meta.env.VITE_API_URL || 'http://localhost:8000'

const JOB_TITLES = [
  'Software Engineer',
  'Frontend Developer',
  'Backend Developer',
  'Full Stack Developer',
  'Data Scientist',
  'ML Engineer',
  'DevOps Engineer',
  'Mobile Developer',
  'Cloud Engineer',
  'Data Analyst',
  'Product Manager',
  'UI/UX Designer',
]

const EXPERIENCE_LEVELS = [
  { value: 'internship', label: '🎓 Internship' },
  { value: 'entry', label: '🌱 Entry Level (0–2 yrs)' },
  { value: 'mid', label: '💼 Mid Level (3–5 yrs)' },
  { value: 'senior', label: '🚀 Senior Level (6+ yrs)' },
]

export default function App() {
  const [file, setFile] = useState(null)
  const [jobTitle, setJobTitle] = useState('')
  const [customJobTitle, setCustomJobTitle] = useState('')
  const [experienceLevel, setExperienceLevel] = useState('entry')
  const [jobDescription, setJobDescription] = useState('')
  const [isLoading, setIsLoading] = useState(false)
  const [results, setResults] = useState(null)
  const [error, setError] = useState(null)
  const [showJD, setShowJD] = useState(false)

  const finalJobTitle = jobTitle === '__custom__' ? customJobTitle : jobTitle

  const canSubmit = file && finalJobTitle.trim() && experienceLevel

  const handleAnalyze = async () => {
    if (!canSubmit) return
    setError(null)
    setIsLoading(true)

    const formData = new FormData()
    formData.append('file', file)
    formData.append('job_title', finalJobTitle.trim())
    formData.append('experience_level', experienceLevel)
    if (jobDescription.trim()) {
      formData.append('job_description', jobDescription.trim())
    }

    try {
      const response = await axios.post(`${API_BASE}/api/analyze`, formData, {
        headers: { 'Content-Type': 'multipart/form-data' },
        timeout: 120000, // 2 min timeout
      })
      setResults(response.data)
    } catch (err) {
      const msg =
        err.response?.data?.detail ||
        err.message ||
        'Something went wrong. Please check if the backend server is running.'
      setError(msg)
    } finally {
      setIsLoading(false)
    }
  }

  const handleReset = () => {
    setResults(null)
    setFile(null)
    setError(null)
  }

  return (
    <>
      {/* Navbar */}
      <nav className="navbar">
        <a className="navbar-brand" href="/" onClick={handleReset}>
          <div className="navbar-logo">🤖</div>
          <span className="navbar-title">ResumeAI</span>
        </a>
        <div className="navbar-badge">AI Powered · Free</div>
      </nav>

      <AnimatePresence mode="wait">
        {/* Loading Overlay */}
        {isLoading && <LoadingScreen key="loading" />}

        {/* Results Page */}
        {results && !isLoading && (
          <motion.div
            key="results"
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            exit={{ opacity: 0 }}
            transition={{ duration: 0.3 }}
          >
            <ResultsDashboard
              data={results}
              jobTitle={finalJobTitle}
              experienceLevel={experienceLevel}
              onBack={handleReset}
            />
          </motion.div>
        )}

        {/* Home / Upload Page */}
        {!results && !isLoading && (
          <motion.div
            key="home"
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            exit={{ opacity: 0 }}
            transition={{ duration: 0.3 }}
          >
            <section className="hero-section">
              {/* Background orbs */}
              <div className="hero-bg-orbs">
                <div className="orb orb-1" />
                <div className="orb orb-2" />
                <div className="orb orb-3" />
              </div>

              {/* Hero Text */}
              <div className="hero-content">
                <div className="hero-badge">
                  <span>✨</span>
                  AI-Powered Resume Screening
                </div>
                <h1 className="hero-title">
                  Get Your Resume<br />
                  <span className="gradient-text">ATS Score Instantly</span>
                </h1>
                <p className="hero-subtitle">
                  Upload your resume and let AI analyze it against real job descriptions.
                  Get detailed ATS scores, skill gaps, missing keywords, and personalized
                  suggestions — just like a real HR recruiter would.
                </p>
              </div>

              {/* Upload Card */}
              <motion.div
                className="upload-card"
                initial={{ opacity: 0, y: 40 }}
                animate={{ opacity: 1, y: 0 }}
                transition={{ duration: 0.5, delay: 0.2 }}
              >
                {/* Dropzone */}
                <UploadZone file={file} onFileChange={setFile} />

                {/* Form */}
                <div className="form-section">
                  <div className="form-row">
                    {/* Job Title */}
                    <div className="form-group">
                      <label className="form-label" htmlFor="job-title-select">
                        Job Title
                      </label>
                      <select
                        id="job-title-select"
                        className="form-select"
                        value={jobTitle}
                        onChange={(e) => setJobTitle(e.target.value)}
                      >
                        <option value="">Select a role...</option>
                        {JOB_TITLES.map((title) => (
                          <option key={title} value={title}>{title}</option>
                        ))}
                        <option value="__custom__">✏️ Type my own...</option>
                      </select>
                    </div>

                    {/* Experience Level */}
                    <div className="form-group">
                      <label className="form-label" htmlFor="experience-level-select">
                        Experience Level
                      </label>
                      <select
                        id="experience-level-select"
                        className="form-select"
                        value={experienceLevel}
                        onChange={(e) => setExperienceLevel(e.target.value)}
                      >
                        {EXPERIENCE_LEVELS.map((lvl) => (
                          <option key={lvl.value} value={lvl.value}>{lvl.label}</option>
                        ))}
                      </select>
                    </div>
                  </div>

                  {/* Custom job title input */}
                  <AnimatePresence>
                    {jobTitle === '__custom__' && (
                      <motion.div
                        className="form-group"
                        initial={{ opacity: 0, height: 0 }}
                        animate={{ opacity: 1, height: 'auto' }}
                        exit={{ opacity: 0, height: 0 }}
                      >
                        <label className="form-label" htmlFor="custom-job-title">
                          Your Job Title
                        </label>
                        <input
                          id="custom-job-title"
                          className="form-input"
                          placeholder="e.g. React Native Developer, AI Engineer..."
                          value={customJobTitle}
                          onChange={(e) => setCustomJobTitle(e.target.value)}
                        />
                      </motion.div>
                    )}
                  </AnimatePresence>

                  {/* Optional JD */}
                  <div className="form-group">
                    <label className="form-label" style={{ display: 'flex', alignItems: 'center' }}>
                      Job Description
                      <span className="optional-label">Optional</span>
                    </label>
                    <button
                      type="button"
                      onClick={() => setShowJD(!showJD)}
                      style={{
                        background: 'none',
                        border: 'none',
                        color: 'var(--accent-blue-light)',
                        cursor: 'pointer',
                        fontSize: '13px',
                        textAlign: 'left',
                        padding: 0,
                        fontFamily: 'inherit',
                      }}
                    >
                      {showJD ? '▲ Hide JD input' : '▼ Paste a custom job description for better accuracy'}
                    </button>
                    <AnimatePresence>
                      {showJD && (
                        <motion.textarea
                          id="job-description-input"
                          className="form-input form-textarea"
                          placeholder="Paste the job description here to get more accurate keyword matching and scoring..."
                          value={jobDescription}
                          onChange={(e) => setJobDescription(e.target.value)}
                          initial={{ opacity: 0, height: 0 }}
                          animate={{ opacity: 1, height: 100 }}
                          exit={{ opacity: 0, height: 0 }}
                        />
                      )}
                    </AnimatePresence>
                  </div>

                  {/* Submit Button */}
                  <button
                    id="btn-analyze-resume"
                    className="btn-analyze"
                    onClick={handleAnalyze}
                    disabled={!canSubmit}
                  >
                    <span>🚀</span>
                    Analyze My Resume
                  </button>

                  {/* Hint */}
                  {!canSubmit && (
                    <p style={{ textAlign: 'center', fontSize: '13px', color: 'var(--text-muted)', marginTop: '8px' }}>
                      {!file ? 'Upload a resume to continue' : !finalJobTitle.trim() ? 'Select a job title' : ''}
                    </p>
                  )}
                </div>
              </motion.div>

              {/* Features row */}
              <motion.div
                initial={{ opacity: 0, y: 20 }}
                animate={{ opacity: 1, y: 0 }}
                transition={{ delay: 0.5 }}
                style={{
                  display: 'flex',
                  gap: '32px',
                  marginTop: '40px',
                  flexWrap: 'wrap',
                  justifyContent: 'center',
                  position: 'relative',
                  zIndex: 1,
                }}
              >
                {[
                  { icon: '🎯', label: 'ATS Score' },
                  { icon: '🧠', label: 'AI Suggestions' },
                  { icon: '🔑', label: 'Keyword Analysis' },
                  { icon: '📊', label: 'Score Breakdown' },
                  { icon: '💡', label: 'Career Insights' },
                ].map((feat) => (
                  <div
                    key={feat.label}
                    style={{
                      display: 'flex',
                      alignItems: 'center',
                      gap: '8px',
                      fontSize: '14px',
                      color: 'var(--text-secondary)',
                    }}
                  >
                    <span>{feat.icon}</span>
                    {feat.label}
                  </div>
                ))}
              </motion.div>
            </section>
          </motion.div>
        )}
      </AnimatePresence>

      {/* Error Toast */}
      <AnimatePresence>
        {error && (
          <motion.div
            className="error-toast"
            initial={{ opacity: 0, x: 100 }}
            animate={{ opacity: 1, x: 0 }}
            exit={{ opacity: 0, x: 100 }}
          >
            <span className="error-icon">⚠️</span>
            <div className="error-content">
              <div className="error-title">Analysis Failed</div>
              <div className="error-message">{error}</div>
            </div>
            <button className="error-close" onClick={() => setError(null)}>✕</button>
          </motion.div>
        )}
      </AnimatePresence>
    </>
  )
}
