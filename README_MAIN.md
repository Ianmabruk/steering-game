# 🚛 ETS2 Controller - Professional Remote Control System

> Control Euro Truck Simulator 2 from your browser with a realistic 3D steering wheel interface

[![GitHub](https://img.shields.io/badge/GitHub-Ianmabruk/steering--game-blue?logo=github)](https://github.com/Ianmabruk/steering-game)
[![React](https://img.shields.io/badge/React-19.2.0-blue?logo=react)](https://react.dev)
[![Tailwind](https://img.shields.io/badge/Tailwind-3.4.1-blue?logo=tailwindcss)](https://tailwindcss.com)
[![Python](https://img.shields.io/badge/Python-3.8+-blue?logo=python)](https://python.org)

## ✨ Features

- 🎡 **360° Realistic Steering Wheel** - Professional 3D design with metallic effects
- 📱 **Mobile Responsive** - Works on desktop, tablet, and phone
- ⚡ **Real-time Control** - 13 updates per second for smooth gameplay
- 🌐 **Remote Access** - Control from anywhere via Netlify + WebSocket
- 🔌 **WebSocket Backend** - Python server for keyboard simulation
- 🎨 **Modern UI** - Tailwind CSS with cyan/orange/red theme
- 📊 **Live Dashboard** - Speed, RPM, gear display
- 🧪 **Diagnostics Tool** - Built-in testing and troubleshooting

## 📸 Screenshots

```
┌─────────────────────────────────────────────────────┐
│         🚛 ETS2 DASHBOARD  ● ONLINE              ✕|
├─────────────────────────────────────────────────────┤
│                                                     │
│  ┌──────────────────┐              ┌──────┐      │
│  │                  │              │THROT │      │
│  │   🎡 Steering    │    ┌─────────┤  90% │      │
│  │     Wheel        │    │  BRAKE  │──────┤      │
│  │   (Drag to      │    │   45%   │      │      │
│  │   control)       │    └─────────┤      │      │
│  │                  │              │      │      │
│  │   45.2°          │              └──────┘      │
│  │   RIGHT          │                           │
│  └──────────────────┘                           │
│                                                 │
│  Speed: 60 km/h   │  RPM: 1.8k   │  Gear: D   │
├─────────────────────────────────────────────────┤
│ 📖 How to Use | 1. Click EuroTruck | 2. Drag  │
│ 3. Watch Truck Move | 💡 Mobile Friendly     │
├─────────────────────────────────────────────────┤
│ ✓ Backend Connected • Ready to Drive           │
└─────────────────────────────────────────────────┘
```

## 🚀 Quick Start (5 Minutes)

### 1. Backend Setup (Your Computer with EuroTruck)

```bash
cd backend
pip install websockets pynput
python websocket_server.py
```

**Expected output:**
```
✓ WebSocket Server started on ws://0.0.0.0:8000
```

### 2. Frontend Setup (In separate terminal)

```bash
cd frontend-new/src
npm install
npm run dev
```

**Expected output:**
```
VITE v7.3.1 ready
➜ Local: http://localhost:5179/
```

### 3. Test It!

1. Open http://localhost:5179 in browser
2. Launch EuroTruck
3. Click EuroTruck window (focus it)
4. Drag steering wheel in browser
5. 🎉 Watch truck steer!

## 📂 Project Structure

```
steering-game/
├── frontend-new/src/              ← React App (run npm run dev here)
│   ├── components/
│   │   ├── SteeringWheel.jsx     (360° wheel with 3D effects)
│   │   ├── Throttle.jsx          (Orange slider)
│   │   └── Brake.jsx             (Red slider)
│   ├── App.jsx                   (Main dashboard)
│   ├── index.css                 (Tailwind directives)
│   ├── package.json
│   ├── tailwind.config.js
│   ├── vite.config.js
│   └── postcss.config.js
├── backend/                      ← Python Server
│   ├── websocket_server.py       (Main - WebSocket + keyboard simulation)
│   ├── test_ets2_controller.py   (Diagnostics)
│   └── websocket_server_advanced.py (Alternative implementations)
├── CONNECTION_GUIDE.md            (Complete setup instructions)
├── NETLIFY_DEPLOYMENT.md          (Production deployment)
└── GITHUB_PUSH.md                 (GitHub push instructions)
```

## 🔧 Technology Stack

| Layer | Technology | Version |
|-------|-----------|---------|
| **Frontend** | React | 19.2.0 |
| **Styling** | Tailwind CSS | 3.4.1 |
| **Build Tool** | Vite | 7.3.1 |
| **Communication** | WebSocket | Native API |
| **Backend** | Python | 3.8+ |
| **Libraries** | websockets, pynput | Latest |

## 🌐 Remote Connection (Netlify)

### Deploy Frontend to Netlify

```bash
cd frontend-new/src
npm run build
netlify deploy --prod --dir dist
```

**Result:** `https://your-site.netlify.app`

### Deploy Backend to Cloud (Choose One)

**Option A: DigitalOcean VPS ($4/month)**
- Create Ubuntu droplet
- Install Python + dependencies
- Run `python websocket_server.py`
- Get permanent IP: `ws://droplet_ip:8000`

**Option B: ngrok Tunnel (Free, Temporary)**
```bash
ngrok tcp 8000
# Get URL: ws://abc123.tcp.ngrok.io:12345
```

**Option C: AWS EC2**
- Launch Ubuntu instance
- Allow port 8000 in security group
- Follow same steps as DigitalOcean

### Update Frontend WebSocket URL

Edit `frontend-new/src/App.jsx` line 16:

```javascript
// Production
wsRef.current = new WebSocket('ws://your-vps-ip:8000')

// Or use environment variable
const WS_URL = import.meta.env.VITE_WS_URL || 'ws://localhost:8000'
```

### Rebuild & Redeploy

```bash
npm run build
netlify deploy --prod --dir dist
```

## 🎮 How to Use

### Steering Wheel
- **Drag left/right** - Rotate wheel (±180°)
- **Indicator needle** - Green line shows current angle
- **Center position** - 0° = straight
- **Arrows** - Point to cardinal directions (↑ 0°, → 90°, ↓ 180°, ← -90°)

### Throttle (Yellow/Amber)
- **Drag up** - Accelerate (0-100%)
- **Status indicator** - Shows Idle/Steady/Accelerating
- **Display** - Real-time percentage

### Brake (Red)
- **Drag up** - Brake (0-100%)
- **Status indicator** - Shows Released/Braking/Hard Braking
- **Display** - Real-time percentage

### Dashboard
- **Speed** - Simulated km/h based on throttle
- **RPM** - Engine revolutions based on throttle
- **Gear** - Currently in Drive
- **Status** - Online/Offline connection indicator

## 🔌 Keyboard Bindings

| Control | Key | Notes |
|---------|-----|-------|
| Left Turn | `Left Arrow` | Configure in ETS2 Settings |
| Right Turn | `Right Arrow` | Configure in ETS2 Settings |
| Accelerate | `W` | Configure in ETS2 Settings |
| Brake | `S` | Configure in ETS2 Settings |

**EuroTruck Key Binding Reference:**
- Settings → Controls → Keyboard
- Verify your bindings match

## 📱 Mobile Access

Once deployed to Netlify, access from any device:

```
Desktop:  https://your-site.netlify.app
Tablet:   https://your-site.netlify.app (landscape mode recommended)
Phone:    https://your-site.netlify.app (portrait/landscape both work)
```

**Requirements:**
- ✅ Internet connection (WiFi or mobile data)
- ✅ Modern browser (Chrome, Safari, Firefox, Edge)
- ✅ Backend server running & accessible
- ✅ EuroTruck running on PC with keyboard focus

## 🧪 Troubleshooting

### Frontend shows "✗ OFFLINE"

```bash
# Check backend is running
ps aux | grep websocket_server

# Check port 8000 is open
netstat -an | grep 8000

# Run diagnostics
cd backend && python test_ets2_controller.py
```

### EuroTruck doesn't respond

1. **Click EuroTruck window** - must have focus
2. **Check keyboard bindings** - Settings → Controls
3. **Test keys manually** - press W/S/arrows in game
4. **Verify firewall** - allow port 8000

### Connection unstable

1. Use wired network instead of WiFi
2. Deploy backend to VPS (more stable than ngrok)
3. Close unnecessary applications
4. Check internet speed - need at least 1 Mbps

### Build errors

```bash
cd frontend-new/src
rm -rf node_modules package-lock.json
npm install
npm run build
```

## 📚 Documentation

- **CONNECTION_GUIDE.md** - Complete setup for local + production
- **NETLIFY_DEPLOYMENT.md** - Detailed Netlify deployment guide
- **GITHUB_PUSH.md** - Push code to GitHub instructions
- **backend/ETS2_SETUP.md** - Backend configuration & troubleshooting
- **SEPARATED_SETUP.md** - Project folder structure explanation

## 🔒 Security

### Production Deployment

1. **Use VPS instead of ngrok** - More secure and permanent
2. **Add authentication** - Require password in WebSocket
3. **Use SSL/TLS** - Use `wss://` for secure connection
4. **Firewall rules** - Restrict access to known IPs
5. **Environment variables** - Never hardcode sensitive data

### Authentication Example

```python
# backend/websocket_server.py
if received_message != "secret_password":
    await websocket.close()
    return
```

```javascript
// frontend/src/App.jsx
wsRef.current.onopen = () => {
  wsRef.current.send("secret_password")
}
```

## 📊 Performance

**Local Development:**
- Latency: <10ms
- Perfect for testing

**Same Network:**
- Latency: 10-50ms
- Good for home use

**Internet (ngrok):**
- Latency: 100-200ms
- Playable but noticeable

**Internet (VPS):**
- Latency: 50-150ms
- Best for remote access

## 🎓 Learning Resources

- [React Documentation](https://react.dev)
- [Tailwind CSS](https://tailwindcss.com)
- [Python WebSocket](https://websockets.readthedocs.io)
- [Vite Guide](https://vitejs.dev)
- [WebSocket API](https://developer.mozilla.org/en-US/docs/Web/API/WebSocket)

## 🐛 Bug Reports & Features

Found a bug or have a feature request?

1. Check [GitHub Issues](https://github.com/Ianmabruk/steering-game/issues)
2. Create new issue with:
   - Description
   - Steps to reproduce
   - Error message/screenshot
   - Your system (OS, browser, Python version)

## 📄 License

This project is open source. Feel free to use, modify, and distribute.

## 🙏 Credits

- **React** - UI framework
- **Tailwind CSS** - Styling
- **Vite** - Build tool
- **websockets** - Python WebSocket library
- **pynput** - Keyboard simulation
- **EuroTruck Simulator 2** - The awesome game

## 🚀 Future Enhancements

- [ ] Haptic feedback for mobile
- [ ] Telemetry display (fuel, damage, traffic)
- [ ] Multi-player support
- [ ] Custom key binding UI
- [ ] Recording playback
- [ ] Android app wrapper
- [ ] VR headset support

## 💬 Get in Touch

Questions? Issues? Want to contribute?

- **GitHub:** [Ianmabruk/steering-game](https://github.com/Ianmabruk/steering-game)
- **Issues:** [GitHub Issues](https://github.com/Ianmabruk/steering-game/issues)

---

## ✅ Deployment Checklist

- [ ] Backend running: `python websocket_server.py`
- [ ] Frontend running: `npm run dev`
- [ ] Browser shows "● ONLINE"
- [ ] Steering wheel responds
- [ ] EuroTruck receives input
- [ ] Tested from mobile
- [ ] Pushed to GitHub
- [ ] Built for production: `npm run build`
- [ ] Deployed to Netlify
- [ ] Shared with friends! 🎉

---

**Version:** 2.0.0  
**Status:** ✅ Production Ready  
**Last Updated:** January 16, 2026  
**Author:** Ian Mabruk  
**Repository:** [steering-game](https://github.com/Ianmabruk/steering-game)

🎊 **Enjoy controlling your truck!** 🚛
