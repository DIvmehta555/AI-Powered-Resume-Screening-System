import { useCallback, useState } from 'react'
import { useDropzone } from 'react-dropzone'
import { motion, AnimatePresence } from 'framer-motion'

const ALLOWED_TYPES = {
  'application/pdf': ['.pdf'],
  'application/vnd.openxmlformats-officedocument.wordprocessingml.document': ['.docx'],
  'application/msword': ['.doc'],
}

export default function UploadZone({ file, onFileChange }) {
  const [isDragActive, setIsDragActive] = useState(false)

  const onDrop = useCallback((acceptedFiles, rejectedFiles) => {
    setIsDragActive(false)
    if (acceptedFiles.length > 0) {
      onFileChange(acceptedFiles[0])
    }
    if (rejectedFiles.length > 0) {
      alert('Invalid file type. Please upload a PDF or DOCX file.')
    }
  }, [onFileChange])

  const { getRootProps, getInputProps } = useDropzone({
    onDrop,
    onDragEnter: () => setIsDragActive(true),
    onDragLeave: () => setIsDragActive(false),
    accept: ALLOWED_TYPES,
    maxFiles: 1,
    maxSize: 10 * 1024 * 1024,
  })

  const removeFile = (e) => {
    e.stopPropagation()
    onFileChange(null)
  }

  const formatSize = (bytes) => {
    if (bytes < 1024) return `${bytes} B`
    if (bytes < 1024 * 1024) return `${(bytes / 1024).toFixed(1)} KB`
    return `${(bytes / (1024 * 1024)).toFixed(1)} MB`
  }

  return (
    <div
      {...getRootProps()}
      className={`dropzone ${isDragActive ? 'active' : ''} ${file ? 'has-file' : ''}`}
    >
      <input {...getInputProps()} id="resume-file-input" />

      <AnimatePresence mode="wait">
        {file ? (
          <motion.div
            key="file"
            initial={{ opacity: 0, scale: 0.95 }}
            animate={{ opacity: 1, scale: 1 }}
            exit={{ opacity: 0, scale: 0.95 }}
            transition={{ duration: 0.2 }}
          >
            <div className="dropzone-icon" style={{ background: 'linear-gradient(135deg, #10b981, #06b6d4)' }}>
              ✅
            </div>
            <div className="file-selected">
              <span className="file-selected-icon">
                {file.name.endsWith('.pdf') ? '📄' : '📝'}
              </span>
              <span className="file-selected-name" title={file.name}>
                {file.name}
              </span>
              <span style={{ fontSize: '12px', color: 'var(--text-muted)', marginRight: '8px' }}>
                {formatSize(file.size)}
              </span>
              <button className="file-remove" onClick={removeFile} title="Remove file">
                ✕
              </button>
            </div>
            <p style={{ marginTop: '12px', fontSize: '13px', color: 'var(--accent-green)' }}>
              ✓ Resume ready for analysis
            </p>
          </motion.div>
        ) : (
          <motion.div
            key="empty"
            initial={{ opacity: 0, scale: 0.95 }}
            animate={{ opacity: 1, scale: 1 }}
            exit={{ opacity: 0, scale: 0.95 }}
            transition={{ duration: 0.2 }}
          >
            <motion.div
              className="dropzone-icon"
              animate={isDragActive ? { scale: 1.15, rotate: 5 } : { scale: 1, rotate: 0 }}
              transition={{ type: 'spring', stiffness: 300 }}
            >
              📎
            </motion.div>
            <p className="dropzone-title">
              {isDragActive ? 'Drop your resume here!' : 'Drag & drop your resume'}
            </p>
            <p className="dropzone-sub">or click to browse your files</p>
            <div className="dropzone-badge">
              <span className="file-badge">PDF</span>
              <span className="file-badge">DOCX</span>
              <span className="file-badge">Max 10MB</span>
            </div>
          </motion.div>
        )}
      </AnimatePresence>
    </div>
  )
}
