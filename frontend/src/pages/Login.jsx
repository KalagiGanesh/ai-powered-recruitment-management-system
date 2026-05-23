import { useState, useEffect } from 'react'
import { Link, useNavigate, Navigate } from 'react-router-dom'
import axios from 'axios'
import PasswordInput from '../components/PasswordInput'
import { API_URL } from '../config'

export default function Login() {
    const [email, setEmail] = useState('')
    const [password, setPassword] = useState('')
    const [error, setError] = useState('')
    const [loading, setLoading] = useState(false)
    const [emailError, setEmailError] = useState('')
    const [passwordError, setPasswordError] = useState('')
    const navigate = useNavigate()

    useEffect(() => {
        if (localStorage.getItem('token')) {
            navigate('/')
        }
    }, [])

    const handleLogin = async (e) => {
        e.preventDefault()
        setError('')
        setEmailError('')
        setPasswordError('')

        if (!email) {
            setEmailError('Please enter your email address')
        }
        if (!password) {
            setPasswordError('Please enter your password')
        }
        if (!email || !password) return

        setLoading(true)
        try {
            const res = await axios.post(`${API_URL}/login`, { email, password })
            localStorage.setItem('token', res.data.token)
            localStorage.setItem('role', res.data.user.role)
            localStorage.setItem('name', res.data.user.name)
            navigate('/')
        } catch (err) {
            setError(err.response?.data?.error || 'Login failed')
        } finally {
            setLoading(false)
        }
    }

    if (localStorage.getItem('token')) return <Navigate to="/" replace />

    return (
        <div className="auth-page">
            <div className="auth-left">
                <div className="auth-left-content">
                    <h2>Welcome Back!</h2>
                    <p>Log in to access your dashboard, track applications, and connect with top talent.</p>
                </div>
            </div>

            <div className="auth-right">
                <div className="auth-card">
                    <h3>Sign In</h3>
                    <p className="subtitle">Enter your credentials to continue</p>

                    {error && <div className="error">{error}</div>}

                    <form onSubmit={handleLogin}>
                        <div className="input-group">
                            <label>Email</label>
                            <input
                                type="email"
                                placeholder="you@example.com"
                                value={email}
                                onChange={(e) => setEmail(e.target.value)}
                                required
                            />
                            {emailError && <p className="input-error">{emailError}</p>}
                        </div>
                        <PasswordInput
                            id="login-password"
                            label="Password"
                            value={password}
                            onChange={(e) => setPassword(e.target.value)}
                            placeholder="••••••••"
                            required
                            error={passwordError}
                        />
                        <button type="submit" className="btn btn-primary" style={{ marginTop: 8 }} disabled={loading}>
                            {loading ? 'Signing in...' : 'Sign In'}
                        </button>
                    </form>

                    <div className="link-text">
                        Don't have an account? <Link to="/register">Create one</Link>
                    </div>
                </div>
            </div>
        </div>
    )
}