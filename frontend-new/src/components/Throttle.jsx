import { useRef, useState, useEffect } from 'react'

function Throttle({ value, onChange }) {
  const sliderRef = useRef(null)
  const [isDragging, setIsDragging] = useState(false)

  const handleTouchStart = (e) => {
    setIsDragging(true)
    updateValue(e.touches[0])
  }

  const handleTouchMove = (e) => {
    if (isDragging) {
      e.preventDefault()
      updateValue(e.touches[0])
    }
  }

  const handleTouchEnd = () => {
    setIsDragging(false)
  }

  const handleMouseDown = (e) => {
    setIsDragging(true)
    updateValue(e)
  }

  const handleMouseMove = (e) => {
    if (isDragging) {
      updateValue(e)
    }
  }

  const handleMouseUp = () => {
    setIsDragging(false)
  }

  const updateValue = (event) => {
    if (!sliderRef.current) return

    const rect = sliderRef.current.getBoundingClientRect()
    const y = event.clientY - rect.top
    const height = rect.height

    let newValue = 1 - (y / height)
    newValue = Math.max(0, Math.min(1, newValue))

    onChange(newValue)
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

  return (
    <div className="flex flex-col items-center gap-3">
      <div className="text-sm font-semibold text-slate-300 uppercase tracking-wider">Throttle</div>
      
      <div
        ref={sliderRef}
        className={`relative w-16 h-64 rounded-lg cursor-grab transition-all ${
          isDragging ? 'cursor-grabbing shadow-glow-lg' : 'shadow-glow hover:shadow-glow-lg'
        }`}
        style={{
          background: 'linear-gradient(180deg, rgba(15, 23, 42, 0.8) 0%, rgba(30, 41, 59, 1) 100%)',
          border: '2px solid rgb(251, 191, 36)',
        }}
        onMouseDown={handleMouseDown}
        onTouchStart={handleTouchStart}
      >
        {/* Track background */}
        <div className="absolute inset-1 rounded-md bg-slate-800 opacity-50" />
        
        {/* Fill indicator */}
        <div
          className="absolute bottom-1 left-1 right-1 rounded-md bg-gradient-to-t from-amber-500 to-amber-400 transition-all"
          style={{ height: `calc(${value * 100}% - 8px)`, boxShadow: '0 0 20px rgba(251, 191, 36, 0.6)' }}
        />
        
        {/* Slider handle */}
        <div
          className="absolute left-1/2 -translate-x-1/2 w-14 h-6 bg-gradient-to-b from-amber-300 to-amber-600 rounded-md border-2 border-amber-200 transition-all shadow-lg hover:shadow-xl"
          style={{
            bottom: `calc(${value * 100}% - 12px)`,
            boxShadow: isDragging ? '0 0 25px rgba(251, 191, 36, 0.8)' : 'none',
          }}
        >
          <div className="h-full flex items-center justify-center text-xs font-bold text-amber-900">
            {(value * 100).toFixed(0)}%
          </div>
        </div>
      </div>

      {/* Value display */}
      <div className="text-2xl font-bold text-amber-400 text-center min-w-16">
        {(value * 100).toFixed(0)}%
      </div>

      {/* Status */}
      <div className="text-xs text-slate-500">
        {value > 0.5 ? '🚗 Accelerating' : value > 0 ? '🚗 Steady' : '⏸ Idle'}
      </div>
    </div>
  )
}

export default Throttle
