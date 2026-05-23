import { useState } from 'react'
import { Eye, EyeOff } from 'lucide-react'

export default function PasswordInput({
  id,
  label,
  value,
  onChange,
  placeholder,
  required = false,
  error,
  helper,
  autoComplete = 'current-password'
}) {
  const [visible, setVisible] = useState(false)

  return (
    <div className={`input-group ${error ? 'has-error' : ''}`}>
      <label htmlFor={id}>{label}</label>
      <div className="input-with-icon">
        <input
          id={id}
          type={visible ? 'text' : 'password'}
          value={value}
          onChange={onChange}
          placeholder={placeholder}
          required={required}
          autoComplete={autoComplete}
        />
        <button
          type="button"
          className="password-toggle"
          onClick={() => setVisible((prev) => !prev)}
          aria-label={visible ? 'Hide password' : 'Show password'}
          aria-pressed={visible}
        >
          {visible ? <EyeOff size={18} /> : <Eye size={18} />}
        </button>
      </div>
      {helper && <p className="input-helper">{helper}</p>}
      {error && <p className="input-error">{error}</p>}
    </div>
  )
}
