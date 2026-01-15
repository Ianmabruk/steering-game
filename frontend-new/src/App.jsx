import { useState, useEffect, useRef } from 'react'
import SteeringWheel from './components/SteeringWheel'
import Throttle from './components/Throttle'
import Brake from './components/Brake'

function App() {
  const [steering, setSteering] = useState(0)
  const [throttle, setThrottle] = useState(0)
  const [brake, setBrake] = useState(0)
  const [connected, setConnected] = useState(false)
  const [showInstructions, setShowInstructions] = useState(true)
  const wsRef = useRef(null)
  const sendTimerRef = useRef(null)

  // Simulate speed/RPM based on throttle
  const simulatedSpeed = Math.round(throttle * 90)
  const simulatedRPM = Math.round(throttle * 2500 + 800)

  useEffect(() => {
    const connectWebSocket = () => {
      try {
        wsRef.current = new WebSocket('ws://localhost:8000')
        
        wsRef.current.onopen = () => {
          setConnected(true)
          console.log('✓ Connected to ETS2 Backend')
        }

        wsRef.current.onclose = () => {
          setConnected(false)
          console.log('✗ Disconnected from Backend')
          setTimeout(connectWebSocket, 3000)
        }

        wsRef.current.onerror = (error) => {
          console.error('WebSocket error:', error)
          setConnected(false)
        }
      } catch (error) {
        console.error('Failed to connect:', error)
        setTimeout(connectWebSocket, 3000)
      }
    }

    connectWebSocket()

    return () => {
      if (wsRef.current) {
        wsRef.current.close()
      }
      if (sendTimerRef.current) {
        clearInterval(sendTimerRef.current)
      }
    }
  }, [])

  useEffect(() => {
    sendTimerRef.current = setInterval(() => {
      if (wsRef.current && wsRef.current.readyState === WebSocket.OPEN) {
        const controlData = {
          steering: parseFloat(steering.toFixed(2)),
          throttle: parseFloat(throttle.toFixed(2)),
          brake: parseFloat(brake.toFixed(2))
        }
        wsRef.current.send(JSON.stringify(controlData))
      }
    }, 75)

    return () => clearInterval(sendTimerRef.current)
  }, [steering, throttle, brake])

  return (
    <div className="w-full h-screen bg-gradient-to-br from-slate-950 via-slate-900 to-slate-950 flex flex-col overflow-hidden">
      {/* Header - Dashboard Title */}
      <header className="bg-gradient-to-r from-slate-950 via-slate-900 to-slate-950 border-b-2 border-blue-500/30 px-8 py-4 flex items-center justify-between backdrop-blur-sm">
        <div className="flex items-center gap-4">
          <div className="text-3xl font-black bg-gradient-to-r from-cyan-400 via-blue-500 to-purple-600 bg-clip-text text-transparent tracking-wide">
            🚛 ETS2 DASHBOARD
          </div>
          <div className="text-xs text-slate-400 font-mono">v2.0 • Professional Edition</div>
        </div>
        
        <div className="flex items-center gap-4">
          {/* Connection Status */}
          <div className={`flex items-center gap-3 px-4 py-2 rounded-lg transition-all ${
            connected 
              ? 'bg-green-950/30 border border-green-500/50 shadow-lg shadow-green-500/20' 
              : 'bg-red-950/30 border border-red-500/50 shadow-lg shadow-red-500/20'
          }`}>
            <div className={`w-3 h-3 rounded-full animate-pulse ${
              connected ? 'bg-green-400' : 'bg-red-400'
            }`} />
            <span className={`text-sm font-bold ${connected ? 'text-green-400' : 'text-red-400'}`}>
              {connected ? '● ONLINE' : '● OFFLINE'}
            </span>
          </div>

          {/* Instructions Toggle */}
          <button
            onClick={() => setShowInstructions(!showInstructions)}
            className="px-4 py-2 bg-blue-600/20 border border-blue-500/50 rounded-lg text-sm font-semibold text-blue-300 hover:bg-blue-600/40 transition-all"
          >
            {showInstructions ? '✕ Hide' : '? Help'}
          </button>
        </div>
      </header>

      {/* Main Dashboard */}
      <main className="flex-1 flex gap-6 p-6 overflow-hidden">
        {/* Left Panel - Steering Wheel & Status */}
        <div className="flex-1 flex flex-col gap-4">
          {/* Steering Wheel Section */}
          <div className="flex-1 bg-gradient-to-br from-slate-800/40 to-slate-900/40 rounded-2xl border border-blue-500/20 p-6 flex flex-col items-center justify-center backdrop-blur-sm shadow-2xl">
            <div className="text-sm font-bold text-slate-400 mb-4 uppercase tracking-wider">Steering Control</div>
            <SteeringWheel value={steering} onChange={setSteering} />
            <div className="mt-6 text-center">
              <div className="text-3xl font-black text-transparent bg-gradient-to-r from-cyan-400 to-blue-500 bg-clip-text">
                {steering.toFixed(1)}°
              </div>
              <div className="text-xs text-slate-500 mt-1">{Math.abs(steering) < 5 ? 'CENTER' : steering > 0 ? 'RIGHT' : 'LEFT'}</div>
            </div>
          </div>

          {/* Status Indicators */}
          <div className="grid grid-cols-3 gap-3 bg-gradient-to-r from-slate-800/40 to-slate-900/40 rounded-xl border border-blue-500/20 p-4 backdrop-blur-sm">
            <div className="text-center">
              <div className="text-xs text-slate-400 uppercase tracking-wider mb-2">Speed</div>
              <div className="text-2xl font-black text-green-400">{simulatedSpeed}</div>
              <div className="text-xs text-slate-500">km/h</div>
            </div>
            <div className="text-center border-l border-r border-slate-700">
              <div className="text-xs text-slate-400 uppercase tracking-wider mb-2">RPM</div>
              <div className="text-2xl font-black text-orange-400">{(simulatedRPM / 1000).toFixed(1)}k</div>
              <div className="text-xs text-slate-500">rev/min</div>
            </div>
            <div className="text-center">
              <div className="text-xs text-slate-400 uppercase tracking-wider mb-2">Gear</div>
              <div className="text-2xl font-black text-blue-400">D</div>
              <div className="text-xs text-slate-500">Drive</div>
            </div>
          </div>
        </div>

        {/* Right Panel - Throttle & Brake */}
        <div className="flex gap-6 items-center">
          {/* Throttle */}
          <div className="bg-gradient-to-br from-slate-800/40 to-slate-900/40 rounded-2xl border border-blue-500/20 p-6 flex flex-col items-center justify-center backdrop-blur-sm shadow-2xl h-96">
            <div className="text-sm font-bold text-slate-400 mb-4 uppercase tracking-wider">Throttle</div>
            <Throttle value={throttle} onChange={setThrottle} />
            <div className="mt-6 text-center">
              <div className="text-3xl font-black text-transparent bg-gradient-to-r from-amber-400 to-orange-500 bg-clip-text">
                {(throttle * 100).toFixed(0)}%
              </div>
              <div className="text-xs text-slate-500 mt-1">Acceleration</div>
            </div>
          </div>

          {/* Brake */}
          <div className="bg-gradient-to-br from-slate-800/40 to-slate-900/40 rounded-2xl border border-blue-500/20 p-6 flex flex-col items-center justify-center backdrop-blur-sm shadow-2xl h-96">
            <div className="text-sm font-bold text-slate-400 mb-4 uppercase tracking-wider">Brake</div>
            <Brake value={brake} onChange={setBrake} />
            <div className="mt-6 text-center">
              <div className="text-3xl font-black text-transparent bg-gradient-to-r from-red-400 to-red-600 bg-clip-text">
                {(brake * 100).toFixed(0)}%
              </div>
              <div className="text-xs text-slate-500 mt-1">Braking</div>
            </div>
          </div>
        </div>
      </main>

      {/* Instructions Panel */}
      {showInstructions && (
        <div className="border-t border-blue-500/20 bg-gradient-to-r from-slate-900/60 to-slate-950/60 backdrop-blur-sm px-8 py-4 max-h-32 overflow-y-auto">
          <div className="max-w-full">
            <h3 className="text-sm font-bold text-blue-300 mb-3 uppercase tracking-wider">📖 How to Use</h3>
            <div className="grid grid-cols-1 md:grid-cols-3 gap-4 text-xs text-slate-300">
              <div className="flex gap-2">
                <span className="text-blue-400 font-bold">1.</span>
                <div>
                  <strong className="text-slate-100">Click to Focus</strong> - Make sure ETS2 window is active (in focus)
                </div>
              </div>
              <div className="flex gap-2">
                <span className="text-blue-400 font-bold">2.</span>
                <div>
                  <strong className="text-slate-100">Drag the Wheel</strong> - Rotate steering wheel left/right (⬅️➡️)
                </div>
              </div>
              <div className="flex gap-2">
                <span className="text-blue-400 font-bold">3.</span>
                <div>
                  <strong className="text-slate-100">Control Pedals</strong> - Drag throttle/brake up for input
                </div>
              </div>
              <div className="flex gap-2">
                <span className="text-green-400 font-bold">💡</span>
                <div>
                  <strong className="text-slate-100">Mobile Friendly</strong> - Works on tablets and phones with touch support
                </div>
              </div>
              <div className="flex gap-2">
                <span className="text-green-400 font-bold">⚡</span>
                <div>
                  <strong className="text-slate-100">Real-time</strong> - Controls update 13 times per second for smooth gameplay
                </div>
              </div>
              <div className="flex gap-2">
                <span className="text-green-400 font-bold">🔌</span>
                <div>
                  <strong className="text-slate-100">WebSocket</strong> - Connected via ws://localhost:8000 (Python backend)
                </div>
              </div>
            </div>
          </div>
        </div>
      )}

      {/* Footer */}
      <footer className="border-t border-blue-500/20 bg-gradient-to-r from-slate-950 to-slate-900 px-8 py-2 text-center text-xs text-slate-500 font-mono">
        {connected ? '✓ Backend Connected • Ready to Drive' : '✗ Waiting for Backend Connection...'}
      </footer>
    </div>
  )
}

export default App
