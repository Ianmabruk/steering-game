# 🚀 Quick Start - Run & Connect

## 📂 New Project Structure

```
ets2-controller/
├── backend/
│   ├── websocket_server.py
│   └── ...
├── frontend-new/
│   └── src/
│       ├── package.json    ← npm install & npm run dev from HERE
│       ├── vite.config.js
│       ├── index.html
│       ├── App.jsx
│       ├── components/
│       ├── public/
│       └── ...
└── ETS2_CONNECTION_GUIDE.md  ← Full connection instructions
```

---

## ⚡ Get Running in 3 Commands

### Terminal 1: Start Backend
```bash
cd backend
python websocket_server.py
```

**Output should show:**
```
🚀 WebSocket server running on ws://localhost:8000
Press Ctrl+C to stop...
```

### Terminal 2: Start Frontend (NEW PATH!)
```bash
cd frontend-new/src
npm run dev
```

**Output should show:**
```
  VITE v7.3.1  ready in 224 ms
  ➜  Local:   http://localhost:5173/
```

### Terminal 3: Open Browser
```
http://localhost:5173
```

---

## 🎮 Connect to ETS2

1. **Launch Euro Truck Simulator 2**
2. **Go to Settings → Controls → Keyboard**
3. **Verify key bindings:**
   - Steer Left: `←` Left Arrow
   - Steer Right: `→` Right Arrow  
   - Accelerate: `W`
   - Brake: `S`

4. **Click ETS2 game window** (make it active)
5. **Move steering wheel in browser** 
6. **Watch truck steer in game!** 🚛

---

## 🔴 If Truck Doesn't Move

Check in this order:

1. **ETS2 window is focused?**
   ```
   Click on ETS2 window to make it active
   ```

2. **Backend shows output when you move controls?**
   ```
   Look at Terminal 1 - should show: Steering: 45°, etc
   ```

3. **Browser says "Connected"?**
   ```
   Check for green status indicator in app
   If red: Refresh browser (F5)
   ```

4. **ETS2 keys match backend?**
   ```
   Edit backend/websocket_server.py if needed:
   CONFIG = {
       "steering_keys": ["left_arrow", "right_arrow"],
       "throttle_key": "w",
       "brake_key": "s"
   }
   ```

---

## 📚 Full Documentation

See **ETS2_CONNECTION_GUIDE.md** for:
- ✓ Detailed step-by-step setup
- ✓ How the connection works (diagram)
- ✓ Troubleshooting all issues
- ✓ Advanced customization
- ✓ Remote connection (mobile/tablet)

---

**Ready to drive!** 🚛
