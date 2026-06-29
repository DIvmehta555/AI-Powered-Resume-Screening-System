import { motion } from 'framer-motion'
import { ScoreCircle, ScoreCard, InterviewProbability } from './ScoreGauge'
import RadarChart from './RadarChart'

function getScoreColor(score) {
  if (score >= 80) return 'var(--accent-green)'
  if (score >= 60) return 'var(--accent-blue-light)'
  if (score >= 40) return 'var(--accent-amber)'
  return 'var(--accent-rose)'
}

function getBadgeClass(value) {
  if (typeof value === 'number') {
    if (value >= 80) return 'badge-excellent'
    if (value >= 60) return 'badge-good'
    if (value >= 40) return 'badge-average'
    return 'badge-poor'
  }
  const lower = (value || '').toLowerCase()
  if (['excellent', 'perfect'].includes(lower)) return 'badge-excellent'
  if (['good'].includes(lower)) return 'badge-good'
  if (['average', 'a bit short', 'slightly long'].includes(lower)) return 'badge-average'
  if (['poor', 'needs work', 'too short', 'too long'].includes(lower)) return 'badge-poor'
  return 'badge-good'
}

const fadeIn = {
  hidden: { opacity: 0, y: 24 },
  visible: { opacity: 1, y: 0 },
}

export default function ResultsDashboard({ data, jobTitle, experienceLevel, onBack }) {
  const scoreColor = getScoreColor(data.overall_score)

  return (
    <div className="results-page">
      <div className="container">

        {/* ── HEADER ── */}
        <motion.div
          className="results-header"
          variants={fadeIn}
          initial="hidden"
          animate="visible"
          transition={{ duration: 0.4 }}
        >
          <div>
            <h1 className="results-title">Resume Analysis Report</h1>
            <p style={{ color: 'var(--text-secondary)', marginTop: 4, fontSize: '14px' }}>
              {jobTitle.charAt(0).toUpperCase() + jobTitle.slice(1)} · {experienceLevel.charAt(0).toUpperCase() + experienceLevel.slice(1)} Level
            </p>
          </div>
          <button className="btn-back" onClick={onBack} id="btn-back-to-upload">
            ← Analyze Another Resume
          </button>
        </motion.div>

        {/* ── SCORE HERO ── */}
        <motion.div
          className="score-hero"
          variants={fadeIn}
          initial="hidden"
          animate="visible"
          transition={{ duration: 0.4, delay: 0.1 }}
        >
          <div className="score-gauge-wrapper">
            <div className="score-label">Overall ATS Score</div>
            <ScoreCircle score={data.overall_score} />
          </div>
          <div className="score-info">
            <div
              className="score-recommendation"
              style={{ color: scoreColor }}
            >
              {data.recommendation}
            </div>
            <p className="score-suitability">{data.suitability}</p>
            <div className="score-meta-grid">
              <div className="score-meta-item">
                <div className="score-meta-label">Action Verbs</div>
                <div className="score-meta-value" style={{ color: getScoreColor(data.action_verbs_quality === 'Excellent' ? 90 : data.action_verbs_quality === 'Good' ? 75 : 45) }}>
                  {data.action_verbs_quality}
                </div>
              </div>
              <div className="score-meta-item">
                <div className="score-meta-label">Grammar</div>
                <div className="score-meta-value" style={{ color: getScoreColor(data.grammar_quality === 'Excellent' ? 90 : data.grammar_quality === 'Good' ? 75 : 45) }}>
                  {data.grammar_quality}
                </div>
              </div>
              <div className="score-meta-item">
                <div className="score-meta-label">Resume Length</div>
                <div className="score-meta-value" style={{ color: data.resume_length === 'Perfect' ? 'var(--accent-green)' : 'var(--accent-amber)' }}>
                  {data.resume_length}
                </div>
              </div>
            </div>
          </div>
        </motion.div>

        {/* ── INTERVIEW PROBABILITY ── */}
        <motion.div
          variants={fadeIn}
          initial="hidden"
          animate="visible"
          transition={{ duration: 0.4, delay: 0.2 }}
        >
          <InterviewProbability probability={data.interview_probability} />
        </motion.div>

        {/* ── SCORE BREAKDOWN ── */}
        <motion.div
          variants={fadeIn}
          initial="hidden"
          animate="visible"
          transition={{ duration: 0.4, delay: 0.3 }}
        >
          <h2 className="section-title"><span>📊</span> Score Breakdown</h2>
          <div className="scores-grid">
            <ScoreCard label="Skill Match" value={data.skill_match_percent} icon="🎯" />
            <ScoreCard label="Experience Match" value={data.experience_match_percent} icon="💼" />
            <ScoreCard label="Education Match" value={data.education_match_percent} icon="🎓" />
            <ScoreCard label="Keyword Coverage" value={data.keyword_coverage} icon="🔑" />
            <ScoreCard label="Formatting" value={data.formatting_score} icon="📐" />
            <ScoreCard label="Grammar & Style" value={data.score_breakdown?.grammar_score || 70} icon="✍️" />
          </div>
        </motion.div>

        {/* ── RADAR CHART + QUALITY ── */}
        <motion.div
          className="radar-card"
          variants={fadeIn}
          initial="hidden"
          animate="visible"
          transition={{ duration: 0.4, delay: 0.4 }}
        >
          <div>
            <h2 className="section-title"><span>🕸️</span> Skills Radar</h2>
            <RadarChart data={data} />
          </div>
          <div>
            <h2 className="section-title"><span>⭐</span> Quality Checks</h2>
            <div className="quality-items">
              {[
                { name: 'Action Verbs', value: data.action_verbs_quality },
                { name: 'Grammar Quality', value: data.grammar_quality },
                { name: 'Resume Length', value: data.resume_length },
                { name: 'Skill Match', value: `${data.skill_match_percent}%` },
                { name: 'Keyword Coverage', value: `${data.keyword_coverage}%` },
              ].map((item) => (
                <div key={item.name} className="quality-item">
                  <span className="quality-name">{item.name}</span>
                  <span className={`quality-badge ${getBadgeClass(item.value)}`}>
                    {item.value}
                  </span>
                </div>
              ))}
            </div>
          </div>
        </motion.div>

        {/* ── SKILLS: MATCHED + MISSING ── */}
        <motion.div
          className="two-col-grid"
          variants={fadeIn}
          initial="hidden"
          animate="visible"
          transition={{ duration: 0.4, delay: 0.5 }}
        >
          {/* Matched Skills */}
          <div className="skill-card">
            <h2 className="section-title" style={{ marginBottom: 0 }}>
              <span>✅</span> Matched Skills
            </h2>
            <p style={{ fontSize: '13px', color: 'var(--text-muted)', marginTop: 4 }}>
              {data.matched_skills.length} skills found in your resume
            </p>
            <div className="skills-list">
              {data.matched_skills.length > 0 ? (
                data.matched_skills.map((skill) => (
                  <motion.span
                    key={skill}
                    className="skill-tag skill-tag-matched"
                    whileHover={{ scale: 1.05 }}
                    initial={{ opacity: 0, scale: 0.8 }}
                    animate={{ opacity: 1, scale: 1 }}
                  >
                    ✓ {skill}
                  </motion.span>
                ))
              ) : (
                <p style={{ color: 'var(--text-muted)', fontSize: '14px' }}>
                  No matching skills detected
                </p>
              )}
            </div>
          </div>

          {/* Missing Keywords */}
          <div className="skill-card">
            <h2 className="section-title" style={{ marginBottom: 0 }}>
              <span>🔥</span> Top Missing Keywords
            </h2>
            <p style={{ fontSize: '13px', color: 'var(--text-muted)', marginTop: 4 }}>
              Add these to improve your ATS score
            </p>
            <div className="skills-list">
              {data.missing_keywords.length > 0 ? (
                data.missing_keywords.map((kw) => (
                  <motion.span
                    key={kw}
                    className="skill-tag skill-tag-missing"
                    whileHover={{ scale: 1.05 }}
                    initial={{ opacity: 0, scale: 0.8 }}
                    animate={{ opacity: 1, scale: 1 }}
                  >
                    + {kw}
                  </motion.span>
                ))
              ) : (
                <p style={{ color: 'var(--accent-green)', fontSize: '14px' }}>
                  🎉 Excellent keyword coverage!
                </p>
              )}
            </div>
          </div>
        </motion.div>

        {/* ── MISSING SECTIONS ── */}
        {data.missing_sections.length > 0 && (
          <motion.div
            className="missing-sections-card"
            variants={fadeIn}
            initial="hidden"
            animate="visible"
            transition={{ duration: 0.4, delay: 0.55 }}
          >
            <h2 className="section-title"><span>⚠️</span> Sections Missing from Resume</h2>
            {data.missing_sections.map((section) => (
              <div key={section} className="missing-section-item">
                <div className="missing-dot" />
                <span style={{ fontWeight: 500 }}>{section}</span>
                <span style={{ color: 'var(--text-muted)', fontSize: '14px', marginLeft: 'auto' }}>
                  Add this section to improve your score
                </span>
              </div>
            ))}
          </motion.div>
        )}

        {/* ── AI SUGGESTIONS ── */}
        <motion.div
          className="suggestions-card"
          variants={fadeIn}
          initial="hidden"
          animate="visible"
          transition={{ duration: 0.4, delay: 0.6 }}
        >
          <h2 className="section-title"><span>💡</span> AI-Powered Suggestions</h2>
          <p style={{ fontSize: '14px', color: 'var(--text-muted)', marginBottom: '20px' }}>
            Personalized recommendations to boost your resume and ATS score
          </p>
          {data.suggestions.map((suggestion, index) => (
            <motion.div
              key={index}
              className="suggestion-item"
              initial={{ opacity: 0, x: -16 }}
              animate={{ opacity: 1, x: 0 }}
              transition={{ delay: 0.65 + index * 0.08 }}
            >
              <div className="suggestion-number">{index + 1}</div>
              <p className="suggestion-text">{suggestion}</p>
            </motion.div>
          ))}
        </motion.div>

      </div>
    </div>
  )
}
