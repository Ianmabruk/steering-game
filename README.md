# ETS2 Controller - Mobile Remote Control

A mobile-friendly React + Vite application for remotely controlling Euro Truck Simulator 2 via a Python WebSocket server.

![ETS2 Controller](https://img.shields.io/badge/React-19-blue?logo=react) ![Vite](https://img.shields.io/badge/Vite-7-purple?logo=vite) ![Python](https://img.shields.io/badge/Python-WebSocket-green)

## Features

✅ **Responsive Mobile UI** - Works seamlessly on phones, tablets, and desktops  
✅ **Circular Steering Wheel** - Touch-friendly steering control with angle detection (-90° to 90°)  
✅ **Throttle Control** - Vertical slider for smooth throttle input (0.0 to 1.0)  
✅ **Brake Control** - Vertical slider for smooth brake input (0.0 to 1.0)  
✅ **Real-time WebSocket** - Sends control data every 75ms for smooth operation  
✅ **Connection Status** - Live indicator showing server connection status  
✅ **Value Display** - Real-time display of steering angle, throttle %, and brake %  
✅ **Touch-Optimized** - Large controls with smooth animations  
✅ **Dark Theme** - Professional dark interface with glowing accents  

## Project Structure

```
ets2-controller/
├── src/
│   ├── components/
│   │   ├── SteeringWheel.jsx      # Circular steering control
│   │   ├── SteeringWheel.css      # Steering wheel styles
│   │   ├── Throttle.jsx           # Throttle slider component
│   │   ├── Throttle.css           # Throttle styles
│   │   ├── Brake.jsx              # Brake slider component
│   │   └── Brake.css              # Brake styles
│   ├── App.jsx                     # Main app with WebSocket integration
│   ├── App.css                     # App layout and responsive design
│   ├── main.jsx                    # React entry point
│   └── index.css                   # Global styles
├── public/                         # Static assets
├── index.html                      # HTML entry point
├── package.json                    # Dependencies and scripts
├── vite.config.js                  # Vite configuration
├── websocket_server.py             # Example Python backend
└── README.md                       # This file
```

## Quick Start

### Frontend Setup

1. **Install dependencies:**
   ```bash
   npm install
   ```

2. **Start development server:**
   ```bash
   npm run dev
   ```
   The app will be available at `http://localhost:5173`

3. **Build for production:**
   ```bash
   npm run build
   ```

### Backend Setup (Python)

1. **Install Python WebSocket library:**
   ```bash
   pip install websockets
   ```

2. **Run the example server:**
   ```bash
   python websocket_server.py
   ```
   The server will listen on `ws://localhost:8000`

## WebSocket Protocol

### Message Format

The frontend sends JSON messages every 75ms:

```json
{
  "steering": -45.0,
  "throttle": 0.8,
  "brake": 0.3
}
```

### Data Ranges

| Control | Min | Max | Unit | Description |
|---------|-----|-----|------|-------------|
| steering | -90 | 90 | degrees | Steering wheel angle |
| throttle | 0.0 | 1.0 | ratio | Throttle position (0% to 100%) |
| brake | 0.0 | 1.0 | ratio | Brake position (0% to 100%) |

## Integration with ETS2

To integrate with Euro Truck Simulator 2, you'll need:

### Option 1: ETS2 Telemetry SDK
- Use the official ETS2 SDK to send controller input
- Modify `websocket_server.py` to interface with the SDK
- Example: `ets2_sdk.set_steering(steering_angle)`

### Option 2: SimHub or Similar
- Forward control data to SimHub
- SimHub handles the ETS2 integration

### Option 3: Input Simulation
- Use libraries like `pynput` to simulate keyboard/joystick input
- Map control values to corresponding inputs

## Configuration

### Change WebSocket Server Address

Edit `src/App.jsx` line 18:

```javascript
wsRef.current = new WebSocket('ws://your-server-ip:8000')
```

### Adjust Update Interval

Edit `src/App.jsx` line 56 (currently 75ms):

```javascript
}, 75) // Change this value (in milliseconds)
```

### Responsive Breakpoints

The app automatically adapts to:
- **Mobile** (max-width: 768px)
- **Small screens** (max-height: 600px)
- **Landscape mode** (orientation: landscape)

## Styling Customization

### Colors

Edit the CSS files to customize:
- Steering wheel: `src/components/SteeringWheel.css`
  - Primary: `#60a5fa` (blue)
  - Indicator: `#4ade80` (green)

- Throttle: `src/components/Throttle.css`
  - Primary: `#f59e0b` (amber)

- Brake: `src/components/Brake.css`
  - Primary: `#ef4444` (red)

### Control Sizes

Adjust wheel size in `SteeringWheel.css`:
```css
.steering-wheel {
  width: 280px;  /* Change to adjust size */
  height: 280px;
}
```

## Browser Support

- ✅ Chrome/Chromium 90+
- ✅ Firefox 88+
- ✅ Safari 15+
- ✅ Edge 90+

## Mobile Optimization

- Touch-optimized controls (no hover delays)
- Prevents text selection and context menu
- Full-screen responsive layout
- Works in both portrait and landscape
- Smooth 60fps animations
- Touch event handling with passive listeners

## Troubleshooting

### App won't connect to backend
- Check if `websocket_server.py` is running
- Verify the server address in `src/App.jsx`
- Ensure firewall allows WebSocket connections on port 8000

### Controls feel sluggish
- Reduce the update interval in `src/App.jsx`
- Check network latency to the server
- Close other apps using bandwidth

### Touch controls don't work
- Ensure touch events are enabled in your browser
- Try on a different mobile device
- Check console for JavaScript errors

## Performance Tips

1. **For stable connection:** Keep client and server on the same network
2. **For smooth control:** Update interval of 50-100ms is optimal
3. **For battery life:** Mobile browsers will throttle refresh rate if needed
4. **For deployment:** Use production build (`npm run build`)

## Available Scripts

```bash
npm run dev      # Start development server with hot reload
npm run build    # Create optimized production build
npm run preview  # Preview production build locally
npm run lint     # Run ESLint to check code quality
```

## Dependencies

- **react** (^19.2.0) - UI framework
- **react-dom** (^19.2.0) - React DOM renderer
- **vite** (^7.2.4) - Build tool and dev server

## Development Dependencies

- **@vitejs/plugin-react** - Vite React plugin
- **eslint** - Code linter
- **@eslint/js** - ESLint configuration

## License

MIT

## Support

For issues, questions, or contributions, please check the project repository.

---

**Note:** This is a frontend interface. A backend server (Python, Node.js, etc.) is required to:
1. Receive WebSocket messages from this app
2. Translate control values to ETS2 input
3. Handle actual vehicle control in the game

Example backend included in `websocket_server.py`.
