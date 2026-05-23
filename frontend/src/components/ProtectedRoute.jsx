import { Navigate, useLocation } from 'react-router-dom'

export default function ProtectedRoute({ children, role, roles }) {
  const token = localStorage.getItem('token')
  const currentRole = localStorage.getItem('role')
  const location = useLocation()

  if (!token) {
    return <Navigate to="/login" state={{ from: location }} replace />
  }

  const allowedRoles = Array.isArray(roles) ? roles : role ? [role] : null
  if (allowedRoles && !allowedRoles.includes(currentRole)) {
    return <Navigate to="/" replace />
  }

  return children
}
