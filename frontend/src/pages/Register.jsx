import { useState, useEffect } from 'react'
import { Link, useNavigate, Navigate } from 'react-router-dom'
import axios from 'axios'
import PasswordInput from '../components/PasswordInput'
import { API_URL } from '../config'

const getPasswordStrength = (password) => {
    const score = [/.{8,}/, /[A-Z]/, /[a-z]/, /\d/, /[^A-Za-z0-9]/].reduce(
        (count, regex) => (regex.test(password) ? count + 1 : count),
        0
    )
    if (!password) return { label: 'Start with 8+ characters', score: 0 }
    if (score <= 2) return { label: 'Weak password', score: 1 }
    if (score === 3) return { label: 'Fair password', score: 2 }
    if (score === 4) return { label: 'Strong password', score: 3 }
    return { label: 'Very strong password', score: 4 }
}

export default function Register() {
    const [form, setForm] = useState({ full_name: '', email: '', password: '', role: 'candidate' })
    const [confirmPassword, setConfirmPassword] = useState('')
    const [error, setError] = useState('')
    const [success, setSuccess] = useState('')
    const [loading, setLoading] = useState(false)
    const [fieldErrors, setFieldErrors] = useState({})
    const navigate = useNavigate()

    useEffect(() => {
        if (localStorage.getItem('token')) navigate('/')
    }, [])

    const handleRegister = async (e) => {
        e.preventDefault()
        setError('')
        setSuccess('')
        setFieldErrors({})

        const nextErrors = {}
        if (!form.full_name) nextErrors.full_name = 'Please enter your full name'
        if (!form.email) nextErrors.email = 'Please enter your email address'
        if (!form.password) nextErrors.password = 'Please choose a password'
        if (form.password && form.password.length < 8) nextErrors.password = 'Password should be at least 8 characters'
        if (form.password !== confirmPassword) nextErrors.confirmPassword = 'Passwords do not match'

        if (Object.keys(nextErrors).length) {
            setFieldErrors(nextErrors)
            return
        }

        setLoading(true)
        try {
            await axios.post(`${API_URL}/register`, form)
            setSuccess('Account created! Redirecting…')
            setTimeout(() => navigate('/login'), 1500)
        } catch (err) {
            setError(err.response?.data?.error || 'Registration failed')
        } finally {
            setLoading(false)
        }
    }

    if (localStorage.getItem('token')) return <Navigate to="/" replace />

    return (
        <div className="auth-page">
            <div className="auth-left">
                <div className="auth-left-content">
                    <h2>Join Recroot</h2>
                    <p>Create an account to apply for jobs, get AI-matched, and track your applications.</p>
                </div>
            </div>

            <div className="auth-right">
                <div className="auth-card">
                    <h3>Create Account</h3>
                    <p className="subtitle">Start your journey with Recroot</p>

                    {error && <div className="error">{error}</div>}
                    {success && <div className="success">{success}</div>}

                    <form onSubmit={handleRegister}>
                        <div className="input-group">
                            <label>Full Name</label>
                            <input
                                type="text"
                                placeholder="Ahmed Raza"
                                value={form.full_name}
                                onChange={(e) => setForm({ ...form, full_name: e.target.value })}
                                required
                            />
                            {fieldErrors.full_name && <p className="input-error">{fieldErrors.full_name}</p>}
                        </div>
                        <div className="input-group">
                            <label>Email</label>
                            <input
                                type="email"
                                placeholder="you@example.com"
                                value={form.email}
                                onChange={(e) => setForm({ ...form, email: e.target.value })}
                                required
                            />
                            {fieldErrors.email && <p className="input-error">{fieldErrors.email}</p>}
                        </div>
                        <PasswordInput
                            id="register-password"
                            label="Password"
                            value={form.password}
                            onChange={(e) => setForm({ ...form, password: e.target.value })}
                            placeholder="Choose a strong password"
                            required
                            error={fieldErrors.password}
                            helper={getPasswordStrength(form.password).label}
                        />
                        <PasswordInput
                            id="confirm-password"
                            label="Confirm Password"
                            value={confirmPassword}
                            onChange={(e) => setConfirmPassword(e.target.value)}
                            placeholder="Re-enter your password"
                            required
                            error={fieldErrors.confirmPassword}
                            autoComplete="new-password"
                        />
                        <div className="input-group">
                            <label>I am a...</label>
                            <select value={form.role} onChange={(e) => setForm({ ...form, role: e.target.value })}>
                                <option value="candidate">Candidate — looking for jobs</option>
                                <option value="recruiter">Recruiter — hiring talent</option>
                            </select>
                        </div>
                        <button type="submit" className="btn btn-primary" style={{ marginTop: 8 }} disabled={loading}>
                            {loading ? 'Creating account...' : 'Create Account'}
                        </button>
                    </form>

                    <div className="link-text">
                        Already have an account? <Link to="/login">Sign in</Link>
                    </div>
                </div>
            </div>
        </div>
    )
}