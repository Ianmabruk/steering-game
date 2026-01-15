# 🚛 ETS2 Controller - Complete Setup & Connection Guide

> **Date:** January 15, 2026  
> **Version:** 2.0 (Restructured with npm run dev in src/)  
> **Status:** ✅ Production Ready

---

## 🎯 What This Project Does

Your **ETS2 Controller** allows you to:
- 🎮 Control Euro Truck Simulator 2 from a **web browser**
- 📱 Use **desktop or mobile** device as a controller
- 🎡 Rotate a **360° steering wheel** smoothly
- 🎚️ Control **throttle and brake** with smooth sliders
- 🔌 Connect via **WebSocket** (local network or internet)

---

## 📁 Project Structure (CLEAN)

```
ets2-controller/
│
├── 📁 frontend-new/
│   └── src/                    ← RUN: npm run dev FROM HERE
│       ├── components/         (SteeringWheel, Throttle, Brake)
│       ├── assets/            (images, icons)
│       ├── public/            (vite.svg)
│       ├── App.jsx            (main React component)
│       ├── main.jsx           (React entry point)
│       ├── index.html         (HTML root)
│       ├── index.css          (Tailwind directives)
│       ├── config.js          (WebSocket config)
│       ├── package.json       ← npm dependencies
│       ├── vite.config.js     ← Vite build config
│       ├── tailwind.config.js ← Theme colors
│       └── postcss.config.js  ← CSS processing
│
├── 📁 backend/
│   ├── websocket_server.py           ← START THIS (main server)
│   ├── websocket_server_advanced.py  (optional: vJoy, SimHub)
│   ├── test_ets2_controller.py       (diagnostics tool)
│   └── ETS2_SETUP.md                 (backend guide)
│
├── 📄 QUICK_START_DIRECT.md          ← READ THIS FIRST
├── 📄 ETS2_CONNECTION_GUIDE.md       ← Connection instructions
├── 📄 RUN_NOW.sh                     (convenience script)
├── 📄 README.md                      (project overview)
├── 📄 DEPLOYMENT.md                  (cloud deployment)
└── 📄 FEATURES.md                    (feature list)
```

**Key Change:** All config files moved to `frontend-new/src/` so you run `npm run dev` from inside `src/` folder directly!

---

## ⚡ Quick Start (3 Steps)

### Step 1: Start Backend
```bash
cd backend
python websocket_server.py
```

Wait for output:
```
🚀 WebSocket server running on ws://localhost:8000
```

### Step 2: Start Frontend
In a **new terminal**:
```bash
cd frontend-new/src
npm run dev
```

Wait for output:
```
➜  Local:   http://localhost:5173/
```

### Step 3: Open Browser
Visit: **http://localhost:5173**

You should see:
- ✅ Green "Connected" status
- 🎡 Large steering wheel
- 🎚️ Throttle and brake sliders

---

## 🎮 Connect to ETS2 (5 Steps)

### 1. Launch ETS2
Start Euro Truck Simulator 2

### 2. Configure Controls
**Settings → Controls → Keyboard**

Make sure these are set:
- **Steer Left:** `←` (Left Arrow)
- **Steer Right:** `→` (Right Arrow)
- **Accelerate:** `W`
- **Brake:** `S`

If different, update `backend/websocket_server.py`:
```python
CONFIG = {
    "steering_keys": ["left_arrow", "right_arrow"],
    "throttle_key": "w",
    "brake_key": "s"
}
```

### 3. Focus ETS2 Window
Click on the ETS2 game window

### 4. Move Steering Wheel
In browser, drag the steering wheel

### 5. Watch Truck Move! 🚛
The truck should respond to your controls

---

## 🔴 Not Working? Troubleshoot Here

### Issue: Browser shows "Disconnected"
```bash
# Terminal 1: Check backend
lsof -i :8000

# If not running:
cd backend
python websocket_server.py

# Terminal 2: Refresh browser (F5)
```

### Issue: Connected but Truck Doesn't Move
```bash
# 1. Make sure ETS2 window is in focus
# Click on ETS2 window

# 2. Check console output in backend
# Should show: Steering: XX°, Throttle: 0.XX

# 3. Verify ETS2 key bindings
# Settings → Controls → Keyboard
# Check that W, S, ← → are assigned
```

### Issue: Only Some Controls Work
```bash
# Check which key is missing in backend/websocket_server.py
# Update the CONFIG dictionary:

CONFIG = {
    "steering_keys": ["left_arrow", "right_arrow"],
    "throttle_key": "w",
    "brake_key": "s"
}

# Then restart backend
```

### Issue: Can't Install pynput
```bash
# Windows:
python -m pip install pynput

# Mac/Linux:
pip3 install pynput
```

---

## 🔧 How It Works (Architecture)

```
BROWSER (http://localhost:5173)
    │
    ├─ You move steering wheel
    ├─ React detects mouse/touch
    ├─ Calculates angle: 45°
    │
    └─→ WebSocket sends: {steering: 45, throttle: 0.5, brake: 0}
        ↓
    PORT 8000 (ws://localhost:8000)
        ↓
    PYTHON SERVER (websocket_server.py)
        ├─ Receives JSON data
        ├─ Converts: 45° = Press RIGHT ARROW
        │
        └─→ pynput library simulates keyboard
            ↓
    OPERATING SYSTEM
        ├─ Processes keyboard event
        │
        └─→ Sends to active window (ETS2)
            ↓
    EURO TRUCK SIMULATOR 2
        ├─ Receives: RIGHT ARROW pressed
        ├─ Truck steers right
        │
        └─→ Game updates (13 times per second)
```

**Total Latency:** ~50-75ms (imperceptible)

---

## 📝 Configuration Examples

### Make Steering More Sensitive
Edit `backend/websocket_server.py`:
```python
CONFIG = {
    "steering_deadzone": 5,  # Lower = more sensitive (was 10)
}
```

### Make Updates Faster
Edit `frontend-new/src/App.jsx` line ~56:
```javascript
setInterval(() => {
    // ...send controls
}, 50)  // Was 75ms (faster = more updates per second)
```

### Change Update Frequency
- **50ms** = 20 updates/sec (very smooth, more traffic)
- **75ms** = 13 updates/sec (balanced - default)
- **100ms** = 10 updates/sec (smooth, less traffic)

### Change Steering Wheel Size
Edit `frontend-new/src/components/SteeringWheel.jsx`:
```jsx
<div className="w-64 h-64">  {/* w-64 = 256px, change to w-96 for bigger */}
```

### Change Slider Size
Edit `frontend-new/src/components/Throttle.jsx`:
```jsx
<div className="w-16 h-64">  {/* h-64 = 256px, change to h-96 for taller */}
```

### Change Colors
Edit `frontend-new/src/tailwind.config.js`:
```javascript
theme: {
  extend: {
    colors: {
      accent: '#0ea5e9',   // Cyan blue
      warning: '#f59e0b',  // Amber (throttle)
      danger: '#ef4444',   // Red (brake)
    },
  },
}
```

---

## 📱 Remote Connection (Mobile/Another Computer)

### Find Your Computer's IP
```bash
# Mac/Linux:
ifconfig | grep "inet "

# Windows:
ipconfig
```

Look for: `192.168.X.X` or `10.0.X.X`

### Update Backend
Edit `backend/websocket_server.py` line ~250:
```python
# Change from:
async with serve(handle_client, "localhost", 8000):

# To:
async with serve(handle_client, "0.0.0.0", 8000):
```

### Update Frontend
Edit `frontend-new/src/App.jsx` line ~16:
```javascript
// Change from:
wsRef.current = new WebSocket('ws://localhost:8000')

// To (your IP from above):
wsRef.current = new WebSocket('ws://192.168.1.100:8000')
```

### Access from Mobile
Open browser on phone/tablet:
```
http://192.168.1.100:5173
```

---

## 🎨 Tailwind CSS Customization

### Available Utilities Used
- `flex` - Flexbox layouts
- `gap-4` - Spacing between items
- `rounded-full` - Circle shapes
- `bg-gradient-to-br` - Gradients
- `shadow-lg` - Drop shadows
- `shadow-glow` - Custom glow effects
- `hover:` - Hover states
- `transition` - Smooth animations

### Add Custom Style
Edit `frontend-new/src/index.css`:
```css
@tailwind base;
@tailwind components;
@tailwind utilities;

@layer components {
  .custom-button {
    @apply px-4 py-2 bg-cyan-500 rounded-lg hover:bg-cyan-600 transition;
  }
}
```

Then use in components:
```jsx
<button className="custom-button">Click Me</button>
```

---

## 🧪 Testing Without ETS2

To verify everything works **without the game**:

### 1. Start Backend & Frontend
```bash
# Terminal 1:
cd backend
python websocket_server.py

# Terminal 2:
cd frontend-new/src
npm run dev
```

### 2. Open Browser
http://localhost:5173

### 3. Move Controls
Drag the steering wheel and sliders

### 4. Check Backend Terminal
You should see output like:
```
Steering: 45° (right)
Throttle: 0.75 (75%)
Brake: 0.00 (off)
```

**If you see this output, your app works!** ✓

Now just launch ETS2 and test with the game.

---

## 🚀 Build for Production

### Build Frontend
```bash
cd frontend-new/src
npm run build
```

Creates `dist/` folder with optimized files.

### Deploy Frontend
- **Vercel:** `vercel deploy`
- **Netlify:** `netlify deploy --prod --dir dist`
- **AWS S3:** Upload `dist` folder
- **Docker:** See DEPLOYMENT.md

### Deploy Backend
Option 1: Keep running on your PC (local only)
Option 2: Deploy to cloud (Heroku, AWS, DigitalOcean)
Option 3: Docker container

See `DEPLOYMENT.md` for details.

---

## 📚 Full Documentation Files

| File | Purpose |
|------|---------|
| [QUICK_START_DIRECT.md](QUICK_START_DIRECT.md) | Super quick 3-step start |
| [ETS2_CONNECTION_GUIDE.md](ETS2_CONNECTION_GUIDE.md) | Detailed connection + troubleshooting |
| [README.md](README.md) | Project overview |
| [FEATURES.md](FEATURES.md) | Feature list & performance |
| [DEPLOYMENT.md](DEPLOYMENT.md) | Production deployment |
| [backend/ETS2_SETUP.md](backend/ETS2_SETUP.md) | Backend-specific guide |

---

## ✅ Pre-Drive Checklist

- [ ] `npm install` completed in `frontend-new/src/`
- [ ] `pip install websockets pynput` completed
- [ ] Backend running: `python websocket_server.py` ✓
- [ ] Frontend running: `npm run dev` ✓
- [ ] Browser shows: http://localhost:5173 ✓
- [ ] Browser status: 🟢 **Connected** ✓
- [ ] ETS2 launched and focused ✓
- [ ] ETS2 keyboard keys verified (←, →, W, S) ✓
- [ ] Move steering wheel → truck steers ✓
- [ ] Move throttle up → truck accelerates ✓
- [ ] Move brake up → truck brakes ✓

---

## 🎉 You're Ready!

Everything is set up and ready to go. Your steering wheel app will now:

1. ✅ Detect your inputs (touch/mouse)
2. ✅ Send via WebSocket to Python server
3. ✅ Convert to keyboard inputs
4. ✅ Control your truck in ETS2

**Enjoy your long-haul trucking!** 🚛

---

**Questions?** See the detailed guides:
- Quick setup: [QUICK_START_DIRECT.md](QUICK_START_DIRECT.md)
- Connection troubleshooting: [ETS2_CONNECTION_GUIDE.md](ETS2_CONNECTION_GUIDE.md)
- Backend details: [backend/ETS2_SETUP.md](backend/ETS2_SETUP.md)

**Last updated:** January 15, 2026
