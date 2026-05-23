export default function Toast({ message, type = 'info', onClose }) {
  if (!message) return null

  const tint = type === 'success' ? '#ECFDF5' : type === 'error' ? '#FEF3F2' : '#EFF6FF'
  const border = type === 'success' ? '#22C55E' : type === 'error' ? '#EF4444' : '#3B82F6'
  const textColor = type === 'success' ? '#166534' : type === 'error' ? '#B91C1C' : '#1D4ED8'

  return (
    <div style={{
      position: 'fixed',
      right: 20,
      bottom: 20,
      zIndex: 999,
      minWidth: 300,
      borderRadius: 16,
      border: `1px solid ${border}`,
      background: tint,
      color: textColor,
      boxShadow: '0 20px 50px rgba(15, 23, 42, 0.12)',
      padding: '16px 18px',
      display: 'flex',
      justifyContent: 'space-between',
      alignItems: 'center',
      gap: 12
    }}>
      <span style={{ fontSize: 14, lineHeight: 1.4 }}>{message}</span>
      <button onClick={onClose} style={{
        border: 'none',
        background: 'transparent',
        color: textColor,
        cursor: 'pointer',
        fontSize: 16,
        lineHeight: 1
      }}>
        ×
      </button>
    </div>
  )
}
