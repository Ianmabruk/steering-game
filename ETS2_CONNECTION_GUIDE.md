# 🎮 How to Connect Your Steering Wheel App to ETS2

## 📋 Prerequisites

Before you start, make sure you have:
- ✅ Euro Truck Simulator 2 installed
- ✅ Node.js installed (v16+)
- ✅ Python installed (v3.8+)
- ✅ `websockets` and `pynput` packages

## 🔧 Step-by-Step Connection Guide

### Step 1: Install Dependencies

**Frontend:**
```bash
cd frontend-new/src
npm install
```

**Backend:**
```bash
cd backend
pip install websockets pynput
```

### Step 2: Start the Backend Server

Open a **Terminal 1** and run:

```bash
cd backend
python websocket_server.py
```

You should see:
```
🚀 WebSocket server running on ws://localhost:8000
Press Ctrl+C to stop...
```

✅ **Backend is ready to receive controls from your app!**

### Step 3: Start the Frontend App

Open a **Terminal 2** and run:

```bash
cd frontend-new/src
npm run dev
```

You should see:
```
  VITE v7.3.1  ready in 224 ms

  ➜  Local:   http://localhost:5173/
  ➜  Network: use --host to expose
```

✅ **Frontend app is running!**

### Step 4: Configure ETS2 Controls

Launch **Euro Truck Simulator 2** and configure your keyboard controls:

1. **Open Main Menu** → **Settings** → **Controls**
2. **Select "Keyboard"** tab
3. **Verify these key bindings** (or set them if custom):

| Control | Default Key | Your Setting |
|---------|-------------|------|
| Steer Left | `←` Left Arrow | |
| Steer Right | `→` Right Arrow | |
| Accelerate | `W` | |
| Brake | `S` | |

**If your keys are different**, edit `backend/websocket_server.py`:

```python
CONFIG = {
    "steering_keys": ["left_arrow", "right_arrow"],  # Change to ["a", "d"] if using A/D
    "throttle_key": "w",                             # Change if different
    "brake_key": "s"                                 # Change if different
}
```

### Step 5: Open the Web App

Open your browser and go to:
```
http://localhost:5173
```

You should see:
- 🎡 A large **steering wheel** on the left
- 📊 Two **vertical sliders** on the right (throttle/brake)
- 🟢 **Green status light** saying "Connected"

If status is **red (disconnected)**:
- Check if backend is running
- Check browser console (F12) for errors
- Refresh the page

### Step 6: Connect to ETS2

1. **Click on the ETS2 game window** to make it active/focused
2. **Go back to browser** (Alt+Tab or click browser window)
3. **Move the steering wheel** in your app
4. **Watch the truck steer in ETS2!** 🚛

### Step 7: Test All Controls

In the browser app, test each control:

| Control | Action | Expected Result |
|---------|--------|---------|
| **Steering Wheel** | Drag/rotate left | Truck steers left |
| **Steering Wheel** | Drag/rotate right | Truck steers right |
| **Steering Wheel** | Return to center | Truck wheels center |
| **Throttle Slider** | Drag up | Truck accelerates |
| **Throttle Slider** | Drag down | Truck slows/stops |
| **Brake Slider** | Drag up | Truck brakes |
| **Brake Slider** | Drag down | Normal braking release |

**Success!** 🎉 Your controls are connected!

---

## 🔌 How the Connection Works

```
┌─────────────────────────────────────────────────────────────┐
│                    YOUR BROWSER                              │
│  ┌──────────────────────────────────────────────────────┐   │
│  │  Steering Wheel React Component                       │   │
│  │  (Detects your touch/mouse movements)                 │   │
│  └──────────────────────────────────────────────────────┘   │
│                           ↓                                   │
│  ┌──────────────────────────────────────────────────────┐   │
│  │  WebSocket Client (App.jsx)                          │   │
│  │  Sends: {steering: 45, throttle: 0.5, brake: 0}    │   │
│  └──────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────┘
                           ↓ (network)
            WebSocket Connection: ws://localhost:8000
                           ↓
┌─────────────────────────────────────────────────────────────┐
│                   YOUR COMPUTER                              │
│  ┌──────────────────────────────────────────────────────┐   │
│  │  Python WebSocket Server (websocket_server.py)       │   │
│  │  Receives JSON data from browser                     │   │
│  └──────────────────────────────────────────────────────┘   │
│                           ↓                                   │
│  ┌──────────────────────────────────────────────────────┐   │
│  │  Keyboard Simulator (pynput library)                 │   │
│  │  Converts angles to keyboard key presses             │   │
│  │  Steering 45° = Press RIGHT ARROW key               │   │
│  └──────────────────────────────────────────────────────┘   │
│                           ↓                                   │
│  ┌──────────────────────────────────────────────────────┐   │
│  │  Operating System                                    │   │
│  │  Passes keyboard input to active window              │   │
│  └──────────────────────────────────────────────────────┘   │
│                           ↓                                   │
│  ┌──────────────────────────────────────────────────────┐   │
│  │  Euro Truck Simulator 2 (Game Window)               │   │
│  │  Receives keyboard input: RIGHT ARROW pressed       │   │
│  │  Truck steers right! 🚛                             │   │
│  └──────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────┘
```

**Process repeats 13 times per second** (every 75ms) for smooth control.

---

## 🚨 Troubleshooting

### Problem 1: "Disconnected" in Browser (Red Status)

**Causes:**
- Backend not running
- Port 8000 blocked by firewall
- Browser can't reach localhost

**Solutions:**
```bash
# Check if backend is running:
lsof -i :8000

# If nothing, start backend:
cd backend
python websocket_server.py

# Check browser console for errors (F12 → Console)
# Look for WebSocket error messages

# Try refreshing browser (F5)
```

### Problem 2: Connected but Truck Doesn't Move

**Causes:**
- ETS2 window not in focus
- Key bindings don't match
- pynput not sending keys
- Steering deadzone too high

**Solutions:**

1. **Make sure ETS2 window is focused:**
   ```
   Alt+Tab to ETS2 window or click it
   ```

2. **Check ETS2 key bindings match backend:**
   ```python
   # In backend/websocket_server.py:
   CONFIG = {
       "steering_keys": ["left_arrow", "right_arrow"],
       "throttle_key": "w",
       "brake_key": "s"
   }
   ```

   Then go to ETS2 → Settings → Controls → Keyboard and verify these keys are set.

3. **Lower the steering deadzone:**
   ```python
   # Make steering more sensitive:
   CONFIG = {
       "steering_deadzone": 5,  # Was 10
       # ...
   }
   ```

4. **Test keyboard simulation:**
   ```bash
   cd backend
   python
   >>> from pynput.keyboard import Controller, Key
   >>> keyboard = Controller()
   >>> keyboard.press(Key.right)
   >>> keyboard.release(Key.right)
   # Your RIGHT ARROW key should activate
   ```

### Problem 3: Laggy/Delayed Response

**Causes:**
- WiFi connection is slow
- Too many background apps
- Backend running slow machine
- Update interval too high

**Solutions:**

1. **Lower the update interval:**
   ```javascript
   // In frontend-new/src/App.jsx around line 56:
   }, 50)  // Was 75ms, now 50ms = faster updates
   ```

2. **Use Windowed Mode in ETS2:**
   - Settings → Graphics → Windowed mode: **ON**
   - Fullscreen mode can block keyboard input

3. **Close background apps** to free up CPU

4. **Use wired network** instead of WiFi (if on remote connection)

### Problem 4: Only One Control Works (e.g., steering works but throttle doesn't)

**Causes:**
- Key binding not set in ETS2
- Typo in CONFIG dictionary
- Key name incorrect

**Solutions:**

1. **Check ETS2 settings:**
   - Go to Settings → Controls → Keyboard
   - Search for "Accelerate" and "Brake"
   - Make sure they have keys assigned

2. **Verify backend CONFIG:**
   ```python
   # backend/websocket_server.py:
   CONFIG = {
       "throttle_key": "w",      # Exactly as in ETS2 settings
       "brake_key": "s"          # Exactly as in ETS2 settings
   }
   ```

3. **Test individual keys:**
   ```bash
   python
   >>> from pynput.keyboard import Controller, Key
   >>> k = Controller()
   >>> k.press(Key.char('w'))  # Test W key
   >>> k.release(Key.char('w'))
   # Should trigger accelerate in ETS2
   ```

### Problem 5: Can't Install pynput

**Error:** `pip install pynput` fails

**Solutions:**

**Windows:**
```bash
pip install pynput --upgrade
# If still fails, use:
python -m pip install pynput
```

**Mac:**
```bash
pip install pynput
# If permission denied:
pip install --user pynput
```

**Linux:**
```bash
sudo apt-get install python3-pip
pip3 install pynput
```

---

## 🔧 Advanced Customization

### Change Steering Angle Range

**Default:** -180° to +180°

Edit `frontend-new/src/components/SteeringWheel.jsx`:

```javascript
// Around line 40, after angle calculation:
let normalizedAngle = angle;
if (normalizedAngle > 180) normalizedAngle -= 360;

// To limit to -90° to +90°:
normalizedAngle = Math.max(-90, Math.min(90, normalizedAngle));
```

### Change Slider Range

**Default:** 0 to 1 (0-100%)

Edit `frontend-new/src/components/Throttle.jsx`:

```javascript
// To make 0-50% instead:
newValue = Math.max(0, Math.min(0.5, newValue));
```

### Add More Controls (Clutch, Horn, Lights)

1. **Create component** `frontend-new/src/components/Clutch.jsx` (copy from Throttle.jsx)
2. **Import in App.jsx**:
   ```jsx
   import Clutch from './components/Clutch'
   ```
3. **Add to layout**:
   ```jsx
   <Clutch value={clutch} onChange={setClutch} />
   ```
4. **Send in WebSocket**:
   ```javascript
   {steering: angle, throttle: throttle, brake: brake, clutch: clutch}
   ```
5. **Handle in backend** `websocket_server.py`:
   ```python
   clutch_value = data.get('clutch', 0)
   if clutch_value > 0.5:
       keyboard.press('c')  # Or your clutch key
   ```

---

## ✅ Full Checklist

Before concluding the connection works:

- [ ] Backend running: `python websocket_server.py` (green output)
- [ ] Frontend running: `npm run dev` (port 5173 open)
- [ ] Browser shows "Connected" (green status)
- [ ] ETS2 is launched and in focus
- [ ] ETS2 keyboard settings: Left/Right arrows for steering
- [ ] ETS2 keyboard settings: W for accelerate, S for brake
- [ ] Moving steering wheel → truck steers ✓
- [ ] Moving throttle → truck accelerates ✓
- [ ] Moving brake → truck brakes ✓
- [ ] Steering returns to center → wheels center ✓
- [ ] No lag/delay in response (adjust if needed)

## 🎉 Success!

When all checks pass, you have a fully functional **remote ETS2 controller**! 

### What you can do:
- 🎮 Drive any ETS2 route from your browser
- 📱 Use from tablet/phone on same network
- 🕹️ Customize steering sensitivity
- 🎨 Modify colors/layout with Tailwind
- 🔧 Add more controls (clutch, horn, lights)

Enjoy your long-haul trucking! 🚛

---

**Need help?** Check the backend console output for errors or post your terminal output for debugging.
