import { useState, useEffect } from 'react'
import { useNavigate } from 'react-router-dom'
import axios from 'axios'
import { API_URL } from '../config'

const filterPills = ['All', 'Full-time', 'Part-time', 'Remote', 'Hybrid', 'Contract', 'Internship']
const statusOptions = ['All', 'Open', 'Closed']

export default function JobBoard() {
    const [jobs, setJobs] = useState([])
    const [stats, setStats] = useState({ jobs: 0, companies: 0 })
    const [search, setSearch] = useState('')
    const [activeFilter, setActiveFilter] = useState('All')
    const [statusFilter, setStatusFilter] = useState('Open')
    const [location, setLocation] = useState('')
    const [loading, setLoading] = useState(true)
    const navigate = useNavigate()
    const token = localStorage.getItem('token')
    const role = localStorage.getItem('role')

    useEffect(() => {
        const fetchJobs = async () => {
            setLoading(true)
            try {
                const res = await axios.get(`${API_URL}/jobs`, {
                    params: {
                        search: search || undefined,
                        job_type: activeFilter !== 'All' ? activeFilter : undefined,
                        status: statusFilter.toLowerCase() !== 'all' ? statusFilter.toLowerCase() : undefined,
                        location: location || undefined
                    }
                })
                setJobs(res.data)
                const companies = [...new Set(res.data.map(j => j.company))]
                setStats({ jobs: res.data.length, companies: companies.length })
            } catch (error) {
                console.error('Failed to load jobs', error)
            } finally {
                setLoading(false)
            }
        }

        fetchJobs()
    }, [search, activeFilter, statusFilter, location])

    return (
        <>
            <section className="hero">
                <div className="hero-content">
                    <h1>Find Your <span>Next Role</span></h1>
                    <p>AI-powered matching that connects you with the right opportunities. Search, screen, and track your career progress in one place.</p>

                    <div className="hero-stats">
                        <div className="hero-stat">
                            <div className="hero-stat-value">{stats.jobs}</div>
                            <div className="hero-stat-label">Open Positions</div>
                        </div>
                        <div className="hero-stat">
                            <div className="hero-stat-value">{stats.companies}</div>
                            <div className="hero-stat-label">Companies</div>
                        </div>
                        <div className="hero-stat">
                            <div className="hero-stat-value">85+</div>
                            <div className="hero-stat-label">Avg AI Score</div>
                        </div>
                    </div>
                </div>
            </section>

            <div className="content-area">
                <div style={{ display: 'grid', gridTemplateColumns: '1.5fr 1fr', gap: 12, marginBottom: 24, alignItems: 'center' }}>
                    <div style={{ display: 'grid', gridTemplateColumns: '1fr 220px', gap: 12 }}>
                        <div style={{ position: 'relative' }}>
                            <svg style={{ position: 'absolute', left: 14, top: 13, color: '#78716C' }} width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2"><circle cx="11" cy="11" r="8" /><path d="m21 21-4.3-4.3" /></svg>
                            <input
                                type="text"
                                placeholder="Search jobs, companies, skills..."
                                value={search}
                                onChange={(e) => setSearch(e.target.value)}
                                style={{
                                    width: '100%', padding: '12px 16px 12px 42px',
                                    border: '1.5px solid #E7E5E4', borderRadius: 10,
                                    fontSize: 14, background: '#fff', outline: 'none'
                                }}
                            />
                        </div>
                        <div>
                            <input
                                type="text"
                                placeholder="Filter by location"
                                value={location}
                                onChange={(e) => setLocation(e.target.value)}
                                style={{
                                    width: '100%', padding: '12px 16px',
                                    border: '1.5px solid #E7E5E4', borderRadius: 10,
                                    fontSize: 14, background: '#fff', outline: 'none'
                                }}
                            />
                        </div>
                    </div>

                    <div style={{ display: 'flex', justifyContent: 'flex-end', gap: 12, alignItems: 'center' }}>
                        <select
                            value={statusFilter}
                            onChange={(e) => setStatusFilter(e.target.value)}
                            style={{ padding: '12px 16px', borderRadius: 10, border: '1.5px solid #E7E5E4', background: '#fff', fontSize: 14, cursor: 'pointer' }}>
                            {statusOptions.map(option => (
                                <option key={option} value={option}>{option}</option>
                            ))}
                        </select>
                        {token && role === 'recruiter' && (
                            <button className="btn btn-primary" style={{ width: 'auto', whiteSpace: 'nowrap' }} onClick={() => navigate('/dashboard')}>
                                + Post Job
                            </button>
                        )}
                    </div>
                </div>

                <div style={{ display: 'flex', gap: 8, marginBottom: 28, flexWrap: 'wrap' }}>
                    {filterPills.map(f => (
                        <button
                            key={f}
                            onClick={() => setActiveFilter(f)}
                            style={{
                                padding: '8px 18px', borderRadius: 20,
                                border: `1.5px solid ${activeFilter === f ? '#0F766E' : '#E7E5E4'}`,
                                background: activeFilter === f ? '#F0FDFA' : '#fff',
                                color: activeFilter === f ? '#0F766E' : '#475569',
                                fontSize: 13, fontWeight: 600, cursor: 'pointer',
                                transition: 'all 0.15s'
                            }}
                        >
                            {f}
                        </button>
                    ))}
                </div>

                {loading ? (
                    <div className="loading">Loading opportunities...</div>
                ) : jobs.length === 0 ? (
                    <div style={{ textAlign: 'center', padding: 80 }}>
                        <div style={{ fontSize: 64, marginBottom: 16 }}>🔍</div>
                        <h3 style={{ fontSize: 20, fontWeight: 700 }}>No jobs found</h3>
                        <p style={{ color: '#78716C', marginTop: 8 }}>Try a broader search or remove a filter</p>
                    </div>
                ) : (
                    <div className="jobs-grid">
                        {jobs.map(job => (
                            <div key={job.job_id} className="job-card fade-in" onClick={() => navigate(`/jobs/${job.job_id}`)}>
                                <div className="job-card-header">
                                    <div>
                                        <h3>{job.title}</h3>
                                        <p className="company">{job.company}</p>
                                    </div>
                                    <div style={{ textAlign: 'right' }}>
                                        {job.deadline && (
                                            <span className="badge badge-open" style={{ fontSize: 10, display: 'block', marginBottom: 6 }}>
                                                Apply by {new Date(job.deadline).toLocaleDateString('en-US', { month: 'short', day: 'numeric' })}
                                            </span>
                                        )}
                                        <span className={`badge badge-${job.status === 'open' ? 'open' : 'closed'}`}>
                                            {job.status}
                                        </span>
                                    </div>
                                </div>

                                <p style={{ color: '#78716C', fontSize: 13, lineHeight: 1.8, marginBottom: 14 }}>
                                    {job.description?.substring(0, 130)}{job.description?.length > 130 ? '...' : ''}
                                </p>

                                <div className="meta-row" style={{ marginBottom: 12 }}>
                                    {job.job_type && (
                                        <span className={`job-type-badge job-type-${(job.job_type || '').toLowerCase().replace(' ', '')}`}>
                                            {job.job_type}
                                        </span>
                                    )}
                                    {job.salary_range && (
                                        <span className="salary">{job.salary_range}</span>
                                    )}
                                </div>

                                <div className="skills-row">
                                    {job.requirements?.split(',').slice(0, 4).map(skill => (
                                        <span key={skill} className="skill-tag">{skill.trim()}</span>
                                    ))}
                                    {job.requirements?.split(',').length > 4 && (
                                        <span className="skill-tag">+{job.requirements.split(',').length - 4}</span>
                                    )}
                                </div>

                                {job.location && (
                                    <p style={{ marginTop: 16, fontSize: 12, color: '#78716C' }}>
                                        📍 {job.location}
                                    </p>
                                )}
                            </div>
                        ))}
                    </div>
                )}
            </div>
        </>
    )
}
