# 🎮 How to Connect Your ETS2 Controller to EuroTruck Simulator 2

## 🚀 Quick Start (3 Simple Steps)

### Step 1: Start Backend Server
```bash
cd /home/ian-mabruk/steering/ets2-controller/backend
pip install websockets pynput
python websocket_server.py
```

✅ You should see:
```
✓ WebSocket Server started on ws://0.0.0.0:8000
Waiting for connections...
```

**Keep this terminal open!**

---

### Step 2: Start Frontend UI
```bash
cd /home/ian-mabruk/steering/ets2-controller/frontend-new/src
npm install
npm run dev
```

✅ You should see:
```
  VITE v7.3.1 ready in 356 ms
  ➜  Local:   http://localhost:5179/
```

**Open in Browser:** [http://localhost:5179](http://localhost:5179)

You should see:
- ✅ Beautiful steering wheel (rotating)
- ✅ Throttle slider (right side)
- ✅ Brake slider (right side)
- ✅ Green "● ONLINE" status indicator
- ✅ Dashboard with Speed/RPM/Gear

---

### Step 3: Launch EuroTruck & Drive!

1. **Start Euro Truck Simulator 2**
2. **Click on the game window** to make it active (IMPORTANT!)
3. **Go back to browser** with steering wheel
4. **Drag the steering wheel** ← →
5. **Watch your truck turn!** 🚛

---

## ⚙️ Understanding the Connection

```
┌──────────────────────┐
│   Your Browser       │
│   Steering Wheel UI  │
│   (localhost:5179)   │
└──────────┬───────────┘
           │ WebSocket (ws://localhost:8000)
           │ Sends: {"steering": 45, "throttle": 0.5, "brake": 0}
           ↓
┌──────────────────────┐
│   Python Backend     │
│   (websocket_server) │
│   Port 8000          │
└──────────┬───────────┘
           │ Converts to keyboard events
           │ Press W, Left Arrow, S keys
           ↓
┌──────────────────────┐
│   Your Operating     │
│   System             │
│   (Windows/Mac/Linux)│
└──────────┬───────────┘
           │ Sends keyboard input
           ↓
┌──────────────────────┐
│   EuroTruck          │
│   Simulator 2        │
│   Game Window        │
└──────────────────────┘
           ↓
        🚛 TRUCK MOVES!
```

---

## 🎯 Connection Checklist

Before playing, verify:

### Browser Side
- [ ] Visit http://localhost:5179
- [ ] Page loads with steering wheel
- [ ] Status shows **"● ONLINE"** (green)
- [ ] Steering wheel responds to mouse drag
- [ ] Throttle/Brake sliders move

### Backend Side
- [ ] Terminal shows `Waiting for connections...`
- [ ] Terminal shows `Client connected` when you open browser
- [ ] Terminal shows `Steering: XX°` when you move wheel
- [ ] No red error messages

### Game Side
- [ ] EuroTruck window is in focus (click it)
- [ ] Game isn't paused
- [ ] Settings → Controls → Keyboard:
  - Left Arrow = Turn Left
  - Right Arrow = Turn Right
  - W = Accelerate
  - S = Brake

---

## 🔧 Keyboard Key Bindings

The backend uses these default keys. **Verify in EuroTruck Settings:**

| Action | Key | Where to Check |
|--------|-----|-----------------|
| **Turn Left** | Left Arrow (←) | Settings → Controls → Keyboard |
| **Turn Right** | Right Arrow (→) | Settings → Controls → Keyboard |
| **Accelerate** | W | Settings → Controls → Keyboard |
| **Brake** | S | Settings → Controls → Keyboard |

### If Keys Don't Match:

**Option 1: Change Game Settings**
1. Open EuroTruck
2. Settings → Controls → Keyboard
3. Find "Steer Left" and set to Left Arrow
4. Find "Steer Right" and set to Right Arrow
5. Find "Accelerate" and set to W
6. Find "Brake" and set to S
7. Save and restart game

**Option 2: Change Backend Code**

Edit `backend/websocket_server.py` around line 167:

```python
CONFIG = {
    "steering_deadzone": 10,           # Degrees (lower = more sensitive)
    "throttle_threshold": 0.05,        # 5% (lower = more sensitive)
    "brake_threshold": 0.05,
    "steering_keys": ["left_arrow", "right_arrow"],  # ← Change these
    "throttle_key": "w",               # ← Or these
    "brake_key": "s"                   # ← Or these
}
```

Then restart backend:
```bash
python websocket_server.py
```

---

## 📱 Testing Controls Step-by-Step

### Test 1: Steering
1. Open game and park truck on straight road
2. Drag steering wheel to **RIGHT** (clockwise)
3. Watch truck turn right
4. Drag steering wheel to **LEFT** (counter-clockwise)
5. Watch truck turn left
6. Release wheel (back to center)
7. ✅ Truck goes straight

### Test 2: Acceleration
1. Open game on flat road
2. Drag **Throttle slider UP** slowly
3. Watch truck accelerate forward
4. Release throttle slider DOWN
5. Truck maintains speed then slows
6. ✅ Speed increases then decreases

### Test 3: Braking
1. Keep truck at steady speed
2. Drag **Brake slider UP**
3. Watch truck slow down
4. Release brake slider DOWN
5. ✅ Truck stops braking

### Test 4: Combined Steering + Throttle
1. Drag throttle up (accelerate)
2. While moving, drag steering wheel left/right
3. Watch truck turn while moving
4. ✅ Complete control working!

---

## 🚨 Troubleshooting

### Problem: "● OFFLINE" Status (Red)

**Check 1: Backend Running?**
```bash
# In another terminal
curl ws://localhost:8000
```

If fails, backend not running. Start it:
```bash
cd backend
python websocket_server.py
```

**Check 2: Port 8000 in Use?**
```bash
# Windows
netstat -an | findstr :8000

# Mac/Linux
lsof -i :8000
```

If yes, kill process or use different port:
```bash
# In backend/websocket_server.py, change:
async with serve(handle_client, "localhost", 9000):  # Change 8000 to 9000
```

**Check 3: Check Browser Console**
1. Press F12 (DevTools)
2. Click "Console" tab
3. Look for red errors
4. Copy error and fix

---

### Problem: Game Doesn't Respond to Controls

**Check 1: EuroTruck Window Focused?**
- Click on EuroTruck window first
- It must be the active window

**Check 2: Correct Key Bindings?**
1. EuroTruck → Settings → Controls → Keyboard
2. Verify keys match backend config
3. If not, change game settings OR backend code

**Check 3: Backend See Input?**
- Watch backend terminal while moving wheel
- Should show: `Steering: 45°` (changing numbers)
- If not, frontend not sending data

**Check 4: Try Manual Keyboard**
1. Click EuroTruck window
2. Press Left Arrow key manually
3. Does truck turn left?
   - YES: Keyboard works, steering wheel issue
   - NO: Key binding issue

---

### Problem: Steering Wheel Unresponsive

**Check 1: Can You Drag It?**
- Try clicking and dragging wheel in browser
- Should rotate smoothly
- If not, browser/JavaScript issue

**Check 2: Browser Console Errors?**
- Press F12 → Console
- Look for red text
- Copy error message

**Check 3: React Components Loading?**
- Scroll down on page
- Should see throttle/brake sliders
- If blank, components not rendering

**Solution:**
```bash
# Restart frontend
cd frontend-new/src
npm run dev
# Then refresh browser (Ctrl+R or Cmd+R)
```

---

### Problem: Laggy/Unresponsive Controls

**Issue:** Delay between moving wheel and truck turning

**Solutions:**

1. **Reduce deadzone** (more sensitive):
   Edit `backend/websocket_server.py`:
   ```python
   "steering_deadzone": 5,  # Was 10, now 5
   ```

2. **Faster update frequency**:
   Edit `frontend-new/src/App.jsx` line 56:
   ```javascript
   }, 50)  // Was 75, now 50 (milliseconds)
   ```

3. **Use wired network** (not WiFi)

4. **Close other applications** (free up CPU)

5. **Use windowed mode** in EuroTruck (not fullscreen)

---

### Problem: Backend Crashes with Error

**Common Error 1: Port Already in Use**
```
OSError: [Errno 48] Address already in use
```

Fix:
```bash
# Find what's using port 8000
lsof -i :8000

# Kill it
kill -9 <PID>

# Or use different port
```

**Common Error 2: Module Not Found**
```
ModuleNotFoundError: No module named 'websockets'
```

Fix:
```bash
pip install websockets pynput
python websocket_server.py
```

**Common Error 3: Permission Denied**
```
PermissionError: [Errno 13] Permission denied
```

Fix:
```bash
# Run with sudo (for keyboard input)
sudo python websocket_server.py

# Or check file permissions
chmod +x backend/websocket_server.py
```

---

## 📊 Real-Time Monitoring

### Watch Backend Receive Data

Terminal should show:
```
Client connected: 127.0.0.1
Steering: 45.3°
Throttle: 0.75 (75%)
Brake: 0.0 (0%)
Steering: 30.1°
Throttle: 0.75 (75%)
Brake: 0.0 (0%)
Client disconnected
```

If no output when moving wheel → frontend not sending data

### Watch Browser Network Tab

1. Press F12 (DevTools)
2. Go to "Network" tab
3. Filter by "WS" (WebSocket)
4. Refresh page
5. Should see `ws://localhost:8000` connection
6. Status: "101 Web Socket Protocol Handshake"

If red X → connection failed

---

## 🎮 Pro Tips for Better Gameplay

### 1. Sensitivity Adjustment
```python
# In backend/websocket_server.py
"steering_deadzone": 10,     # Degrees (↓ = more sensitive)
"throttle_threshold": 0.05,  # 5% (↓ = more sensitive)
"brake_threshold": 0.05      # 5% (↓ = more sensitive)
```

### 2. Smooth Braking
- Drag brake slider up slowly
- Don't jerk it up quickly
- Practice smooth inputs

### 3. Smooth Steering
- Rotate wheel smoothly
- Avoid sudden jerks
- Use full range of motion

### 4. Manage Speed
- Don't accelerate to max in city
- Use brake before turns
- Smooth throttle + steering combo

---

## 📋 Full Connection Workflow Diagram

```
START HERE
    ↓
┌─ Terminal 1 ─┐
│ cd backend   │
│ python       │
│ websocket_   │
│ server.py    │
└──────┬───────┘
       │ Keep running!
       ↓
┌─ Terminal 2 ─────────────────┐
│ cd frontend-new/src          │
│ npm run dev                  │
└──────┬────────────────────────┘
       │ Starts server
       ↓
┌────────────────────────────────┐
│ Browser: localhost:5179       │
│ • See steering wheel          │
│ • See "● ONLINE" indicator    │
│ • Move wheel → see rotation   │
└──────┬─────────────────────────┘
       │ User input
       ↓
┌────────────────────────────────┐
│ WebSocket to Backend          │
│ Sends JSON with controls      │
└──────┬─────────────────────────┘
       │ Backend processes
       ↓
┌────────────────────────────────┐
│ Python Backend                │
│ • Converts steering angle →   │
│   Left Arrow / Right Arrow    │
│ • Converts throttle → W key   │
│ • Converts brake → S key      │
└──────┬─────────────────────────┘
       │ Simulates keyboard
       ↓
┌────────────────────────────────┐
│ Operating System              │
│ Receives keyboard events      │
└──────┬─────────────────────────┘
       │ Sends to active window
       ↓
┌────────────────────────────────┐
│ EuroTruck Game Window         │
│ (must be in focus!)           │
└──────┬─────────────────────────┘
       │ Processes input
       ↓
    🚛 TRUCK MOVES!
```

---

## ✅ Success Checklist

When everything works perfectly:

- [ ] Terminal 1: Backend showing "Waiting for connections..."
- [ ] Terminal 2: Frontend showing "VITE ready"
- [ ] Browser: Steering wheel visible and interactive
- [ ] Browser: Status shows "● ONLINE" (green)
- [ ] Browser: Dragging wheel rotates smoothly
- [ ] Browser: Sliders move up/down
- [ ] EuroTruck: Window is active (in focus)
- [ ] EuroTruck: Move wheel → truck turns
- [ ] EuroTruck: Move throttle → truck accelerates
- [ ] EuroTruck: Move brake → truck slows
- [ ] Dashboard: Shows real-time steering angle
- [ ] Dashboard: Shows Speed/RPM/Gear

🎉 **If all above are true → YOU'RE READY TO DRIVE!**

---

## 🔗 GitHub Repository

Your code is now at:
```
https://github.com/Ianmabruk/steering-game
```

Clone it anytime:
```bash
git clone https://github.com/Ianmabruk/steering-game.git
cd steering-game
```

---

## 💡 Next Steps

After getting it working:

1. **Customize colors** → Edit `tailwind.config.js`
2. **Adjust sensitivity** → Edit `backend/websocket_server.py`
3. **Deploy to Netlify** → See `NETLIFY_DEPLOYMENT.md`
4. **Add more features** → Add components in `frontend-new/src/components/`
5. **Stream gameplay** → Use OBS Studio to record

---

**Happy Trucking! 🚛**

Version: 2.0.0 | Last Updated: January 16, 2026
