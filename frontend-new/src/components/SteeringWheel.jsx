import { useRef, useEffect, useState } from 'react'

function SteeringWheel({ value, onChange }) {
  const wheelRef = useRef(null)
  const [isDragging, setIsDragging] = useState(false)

  const handleTouchStart = (e) => {
    setIsDragging(true)
    updateAngle(e.touches[0])
  }

  const handleTouchMove = (e) => {
    if (isDragging) {
      e.preventDefault()
      updateAngle(e.touches[0])
    }
  }

  const handleTouchEnd = () => {
    setIsDragging(false)
  }

  const handleMouseDown = (e) => {
    setIsDragging(true)
    updateAngle(e)
  }

  const handleMouseMove = (e) => {
    if (isDragging) {
      updateAngle(e)
    }
  }

  const handleMouseUp = () => {
    setIsDragging(false)
  }

  const updateAngle = (event) => {
    if (!wheelRef.current) return

    const rect = wheelRef.current.getBoundingClientRect()
    const centerX = rect.left + rect.width / 2
    const centerY = rect.top + rect.height / 2

    const x = event.clientX - centerX
    const y = event.clientY - centerY

    let angle = Math.atan2(x, -y) * (180 / Math.PI)
    if (angle < 0) angle += 360
    if (angle > 180) angle -= 360

    onChange(angle)
  }

  useEffect(() => {
    if (isDragging) {
      document.addEventListener('mousemove', handleMouseMove)
      document.addEventListener('mouseup', handleMouseUp)
      document.addEventListener('touchmove', handleTouchMove, { passive: false })
      document.addEventListener('touchend', handleTouchEnd)

      return () => {
        document.removeEventListener('mousemove', handleMouseMove)
        document.removeEventListener('mouseup', handleMouseUp)
        document.removeEventListener('touchmove', handleTouchMove)
        document.removeEventListener('touchend', handleTouchEnd)
      }
    }
  }, [isDragging])

  const rotation = value

  return (
    <div className="flex items-center justify-center w-full h-full">
      {/* Background glow effect */}
      <div className="absolute inset-0 bg-gradient-radial from-blue-500/10 to-transparent rounded-full blur-3xl -z-10" />
      
      <div
        ref={wheelRef}
        className={`relative w-96 h-96 rounded-full cursor-grab transition-all ${
          isDragging ? 'cursor-grabbing' : 'hover:scale-105'
        }`}
        onMouseDown={handleMouseDown}
        onTouchStart={handleTouchStart}
        style={{
          background: `
            radial-gradient(circle at 35% 35%, 
              rgba(99, 102, 241, 0.2) 0%,
              rgba(30, 41, 59, 1) 30%,
              rgba(15, 23, 42, 1) 100%
            )
          `,
          boxShadow: isDragging 
            ? '0 0 60px rgba(6, 182, 212, 0.8), inset 0 0 30px rgba(6, 182, 212, 0.3), 0 20px 60px rgba(0, 0, 0, 0.8)'
            : '0 0 40px rgba(6, 182, 212, 0.5), inset 0 0 20px rgba(6, 182, 212, 0.15), 0 20px 40px rgba(0, 0, 0, 0.5)',
          border: '4px solid rgba(14, 165, 233, 0.6)',
        }}
      >
        {/* Outer metallic ring - triple layer */}
        <div className="absolute inset-0 rounded-full border-8 opacity-80" style={{
          borderColor: 'rgba(100, 116, 139, 0.8)',
          boxShadow: 'inset 0 2px 4px rgba(255, 255, 255, 0.1), inset 0 -2px 4px rgba(0, 0, 0, 0.5)',
        }} />
        
        {/* Secondary ring */}
        <div className="absolute inset-6 rounded-full border-2 border-slate-700/50" />
        
        {/* Tertiary ring */}
        <div className="absolute inset-10 rounded-full border border-slate-600/30" />

        {/* 12 Orange grip marks with 3D depth */}
        {[...Array(12)].map((_, i) => (
          <div key={i} className="absolute inset-0 flex items-start justify-center overflow-hidden">
            <div
              className="w-4 h-14 rounded-full transition-transform"
              style={{
                background: `
                  linear-gradient(180deg,
                    rgba(251, 146, 60, 0.9) 0%,
                    rgba(249, 115, 22, 0.8) 50%,
                    rgba(194, 65, 12, 0.9) 100%
                  )
                `,
                transform: `rotate(${i * 30}deg) translateY(18px)`,
                boxShadow: '0 4px 12px rgba(251, 146, 60, 0.6), inset -1px 0 2px rgba(255, 255, 255, 0.2)',
              }}
            />
          </div>
        ))}

        {/* Rotating indicator needle - glowing green */}
        <div
          className="absolute inset-0 flex items-start justify-center transition-transform"
          style={{
            transform: `rotate(${rotation}deg)`,
          }}
        >
          <div className="w-2 h-48 rounded-full mt-6" style={{
            background: `
              linear-gradient(180deg,
                rgba(34, 197, 94, 0.9) 0%,
                rgba(34, 197, 94, 0.6) 50%,
                rgba(34, 197, 94, 0) 100%
              )
            `,
            boxShadow: '0 0 25px rgba(34, 197, 94, 1), 0 0 50px rgba(34, 197, 94, 0.5)',
          }} />
        </div>

        {/* Center hub - Premium 3D effect */}
        <div className="absolute inset-0 flex items-center justify-center">
          <div className="relative w-40 h-40 rounded-full" style={{
            background: `
              radial-gradient(circle at 35% 35%,
                rgba(203, 213, 225, 0.9) 0%,
                rgba(148, 163, 184, 0.8) 25%,
                rgba(71, 85, 105, 0.95) 50%,
                rgba(30, 41, 59, 1) 100%
              )
            `,
            border: '6px solid rgba(100, 116, 139, 0.9)',
            boxShadow: 'inset -8px -8px 20px rgba(0, 0, 0, 0.8), inset 8px 8px 20px rgba(255, 255, 255, 0.15), 0 15px 40px rgba(0, 0, 0, 0.6)',
          }}>
            {/* Inner metallic ring */}
            <div className="absolute inset-4 rounded-full bg-gradient-to-br from-slate-600 to-slate-900" style={{
              boxShadow: 'inset 0 4px 8px rgba(0, 0, 0, 0.9), 0 2px 4px rgba(255, 255, 255, 0.1)',
            }} />

            {/* Center dome */}
            <div className="absolute inset-8 rounded-full bg-gradient-to-b from-slate-600 to-slate-800" style={{
              boxShadow: 'inset 0 4px 8px rgba(0, 0, 0, 0.9), inset 0 -2px 4px rgba(255, 255, 255, 0.05), 0 3px 6px rgba(0, 0, 0, 0.8)',
            }} />

            {/* Logo/Badge area */}
            <div className="absolute inset-10 rounded-full bg-gradient-to-br from-blue-600/20 to-cyan-600/20 flex items-center justify-center text-xs font-bold text-cyan-300" style={{
              boxShadow: 'inset 0 2px 4px rgba(0, 0, 0, 0.6)',
            }}>
              ⚙
            </div>
          </div>
        </div>

        {/* Clock-style degree markers */}
        <div className="absolute inset-0 flex items-center justify-center">
          {[0, 90, 180, 270].map((deg, i) => {
            const angle = (deg * Math.PI) / 180
            const distance = 155
            const x = 50 + Math.sin(angle) * (distance / 200) * 100
            const y = 50 - Math.cos(angle) * (distance / 200) * 100
            
            const symbols = ['↑', '→', '↓', '←']
            return (
              <div
                key={i}
                className="absolute text-base font-bold opacity-80"
                style={{
                  left: `${x}%`,
                  top: `${y}%`,
                  transform: 'translate(-50%, -50%)',
                  color: 'rgba(34, 197, 94, 0.9)',
                  textShadow: '0 0 12px rgba(0, 0, 0, 0.9)',
                }}
              >
                {symbols[i]}
              </div>
            )
          })}
        </div>
      </div>
    </div>
  )
}

export default SteeringWheel
