# 🚛 ETS2 Controller - Separate Frontend & Backend Guide

## Overview

The project is now split into **two separate applications**:

```
ets2-controller/
├── frontend-new/    (React + Tailwind - Browser App)
└── backend/         (Python + WebSocket - Server)
```

They communicate via **WebSocket** on port 8000.

## 📂 Folder Structure Explained

### Frontend (`frontend-new/`)
- **Modern React Components**
  - `SteeringWheel.jsx` - 360° steering with realistic design
  - `Throttle.jsx` - Throttle slider with Tailwind styling
  - `Brake.jsx` - Brake slider with Tailwind styling
  - `App.jsx` - Main app with WebSocket client

- **Tailwind CSS**
  - `tailwind.config.js` - Color & shadow customization
  - `postcss.config.js` - PostCSS configuration
  - `src/index.css` - Tailwind directives

- **Configuration**
  - `package.json` - React & Tailwind dependencies
  - `vite.config.js` - Vite build configuration

### Backend (`backend/`)
- **WebSocket Server**
  - `websocket_server.py` - Main ETS2 controller (use this!)
  - `websocket_server_advanced.py` - Alternative implementations
  - `test_ets2_controller.py` - Diagnostics tool
  - `ETS2_SETUP.md` - Detailed setup guide

## 🚀 Installation & Running

### Option 1: Automatic Setup (Recommended)

**Windows:**
```bash
setup.bat
```

**Mac/Linux:**
```bash
chmod +x setup.sh
./setup.sh
```

### Option 2: Manual Setup

#### Step 1: Frontend Installation
```bash
cd frontend-new
npm install
npm run dev
```

Opens: `http://localhost:5173`

#### Step 2: Backend Installation
```bash
cd backend
pip install websockets pynput
python websocket_server.py
```

Listens on: `ws://localhost:8000`

#### Step 3: Launch ETS2
- Start Euro Truck Simulator 2
- Click the game window to make it active
- Move the steering wheel in the browser

## 🎨 Frontend - Tailwind CSS Styling

### Customizing Colors

Edit `frontend-new/tailwind.config.js`:

```javascript
theme: {
  extend: {
    colors: {
      primary: '#0f172a',      // Dark background
      accent: '#0ea5e9',       // Cyan blue
      success: '#10b981',      // Green
      danger: '#ef4444',       // Red (brake)
      warning: '#f59e0b',      // Amber (throttle)
    },
  },
}
```

### Customizing Sizes

**Steering Wheel** - `src/components/SteeringWheel.jsx`:
```jsx
<div className="w-64 h-64 rounded-full">  // Change w-64, h-64
```

**Sliders** - `src/components/Throttle.jsx` / `Brake.jsx`:
```jsx
<div className="w-16 h-64 rounded-lg">  // Change w-16, h-64
```

### Tailwind Utilities Used

- **Gradients**: `bg-gradient-to-br`, `bg-gradient-to-t`
- **Shadows**: `shadow-glow`, `shadow-glow-lg` (custom)
- **Glows**: Box shadows with `rgba()` colors
- **Layouts**: Flexbox (`flex`, `gap`, `items-center`)
- **Responsive**: `@media` queries (if needed)

## 🔧 Backend - Python Configuration

### Edit `backend/websocket_server.py`

**Change ETS2 Key Bindings** (line ~167):
```python
CONFIG = {
    "steering_deadzone": 10,           # Degrees (lower = more sensitive)
    "throttle_threshold": 0.05,        # 5% (lower = more sensitive)
    "brake_threshold": 0.05,           # 5% (lower = more sensitive)
    "steering_keys": ["left_arrow", "right_arrow"],  # Or ["a", "d"]
    "throttle_key": "w",               # Your ETS2 accelerate key
    "brake_key": "s"                   # Your ETS2 brake key
}
```

**Change Server Port** (line ~250):
```python
async with serve(handle_client, "localhost", 8000):  # Change 8000
```

## 🌐 Remote Connection

To connect from **different computers** on your network:

### Backend: Allow Remote Connections
Edit `backend/websocket_server.py` line ~250:
```python
# Change from:
async with serve(handle_client, "localhost", 8000):

# To:
async with serve(handle_client, "0.0.0.0", 8000):  # Listen on all interfaces
```

### Frontend: Connect to Remote Server
Edit `frontend-new/src/App.jsx` line ~16:
```javascript
// Change from:
wsRef.current = new WebSocket('ws://localhost:8000')

// To your computer's IP (find with: ipconfig or ifconfig):
wsRef.current = new WebSocket('ws://192.168.1.100:8000')
```

### Access from Mobile
Open browser on phone: `http://192.168.1.100:5173`

## 🧪 Testing & Diagnostics

### Run Backend Diagnostics
```bash
cd backend
python test_ets2_controller.py
```

Checks:
- ✓ Python version (3.8+)
- ✓ websockets & pynput installed
- ✓ Port 8000 available
- ✓ Keyboard input available
- ✓ WebSocket functionality
- ✓ ETS2 running

### Test Connection Without ETS2

1. Start backend: `python websocket_server.py`
2. Open browser: `http://localhost:5173`
3. Move steering wheel
4. Watch backend console for incoming data
5. If you see data, connection works! ✓

### Check Backend Connection in Browser

Open DevTools (F12) → Console tab:

```javascript
// Should show:
"✓ Connected to ETS2 Backend"

// If disconnected:
"✗ Disconnected from Backend"
```

## 📱 Responsive Design

The UI automatically adapts to screen size:

- **Desktop**: Steering wheel on left, throttle/brake on right
- **Tablet**: Slightly smaller controls
- **Mobile**: Stacked layout (steering on top, sliders below)

Edit `frontend-new/src/App.jsx` for responsive adjustments.

## 🚨 Common Issues & Solutions

### Frontend won't load

```bash
cd frontend-new
npm install
npm run dev
```

**Ports in use?**
- Port 5173 (frontend): `lsof -i :5173` (Mac/Linux)
- Port 8000 (backend): `lsof -i :8000`
- Kill process: `kill -9 <PID>`

### Backend doesn't connect

1. **Check Python**: `python --version` (need 3.8+)
2. **Install deps**: `pip install websockets pynput`
3. **Check port**: `netstat -an | grep 8000`
4. **Check firewall**: Allow localhost:8000

### ETS2 doesn't respond

1. **Click ETS2 window** - must be in focus!
2. **Check key bindings** - Settings → Controls → Keyboard
3. **Try Windowed mode** - Fullscreen may block keyboard
4. **Check server output** - Should show `Steering: XX°`

### "Disconnected" status in browser

- ✓ Is `websocket_server.py` running?
- ✓ Is `npm run dev` running?
- ✓ Check browser console (F12) for errors
- ✓ Refresh browser (F5)

## 📦 Building for Production

### Frontend Build
```bash
cd frontend-new
npm run build
```

Creates optimized `dist/` folder.

**Deploy to:**
- Vercel: `vercel`
- Netlify: `netlify deploy --prod --dir dist`
- AWS S3: Upload `dist` folder
- Your server: Upload `dist` to web root

### Backend Deployment

**Option 1: Local Server**
- Keep running on your PC
- Only works when your PC is on

**Option 2: Cloud Server**
- Deploy to AWS, Heroku, DigitalOcean
- Always running
- Accessible from anywhere

**Option 3: Docker**
```dockerfile
FROM python:3.11
WORKDIR /app
COPY backend/websocket_server.py .
RUN pip install websockets pynput
CMD ["python", "websocket_server.py"]
```

## 🔌 How It All Works Together

```
User moves controls in browser
    ↓
React component updates state
    ↓
WebSocket sends JSON every 75ms
    ↓
Python server receives data
    ↓
Server converts to keyboard events
    ↓
Operating System sends keyboard input
    ↓
ETS2 Game receives key press
    ↓
Truck moves on screen
    ↓
Loop repeats 13 times per second
```

## 📊 Performance Optimization

### Reduce Input Lag
1. **Lower steering deadzone** from 10° to 5°
2. **Lower update interval** from 75ms to 50ms (in `App.jsx`)
3. **Use wired network** instead of WiFi
4. **Close other applications**

### Improve UI Smoothness
1. **Reduce Tailwind CSS**:  `npm run build --minify`
2. **Enable GPU acceleration**: Browser settings
3. **Use Windowed mode** in ETS2 instead of fullscreen

## 🛠️ Advanced Customization

### Add New Controls

1. Create component `frontend-new/src/components/Clutch.jsx`
2. Import in `App.jsx`
3. Add state hook: `const [clutch, setClutch] = useState(0)`
4. Add to WebSocket data
5. Handle in `backend/websocket_server.py`

### Change Update Frequency

Edit `frontend-new/src/App.jsx` line 56:
```javascript
}, 75)  // Change to 50, 100, etc (milliseconds)
```

**Note:** Lower = more updates = smoother but more network traffic

### Add Authentication

Modify `backend/websocket_server.py`:
```python
async def handle_client(websocket, path):
    # Require password/token
    auth_msg = await websocket.recv()
    if auth_msg != "correct_password":
        await websocket.close()
        return
    # Rest of handler...
```

## 📚 Useful Links

- [React Documentation](https://react.dev)
- [Tailwind CSS](https://tailwindcss.com)
- [Vite Documentation](https://vitejs.dev)
- [Python WebSocket](https://websockets.readthedocs.io/)
- [pynput Documentation](https://pynput.readthedocs.io/)

## 🎓 Learning Points

This project demonstrates:

- **Frontend**: React hooks, WebSocket client, Tailwind CSS
- **Backend**: Python async/await, WebSocket server, OS input simulation
- **Architecture**: Separation of concerns, API contracts, real-time communication
- **DevOps**: Multi-application setup, environment configuration, deployment

## ✅ Checklist

Before driving:

- [ ] `npm install` in frontend-new
- [ ] `pip install websockets pynput` in backend
- [ ] Frontend runs on `http://localhost:5173`
- [ ] Backend runs on `ws://localhost:8000`
- [ ] Browser shows "Connected" status
- [ ] ETS2 is running and in focus
- [ ] Keys configured correctly in ETS2 settings
- [ ] Move steering wheel and see truck response

## 🎉 Success!

When everything works:

1. Browser shows 🟢 **Connected**
2. Move steering wheel → truck steers
3. Move throttle up → truck accelerates
4. Move brake up → truck brakes
5. Drive! 🚛

---

**Version**: 2.0.0 (Separated Frontend & Backend)  
**Framework**: React 19 + Tailwind 3 + Python WebSocket  
**Status**: ✅ Production Ready
