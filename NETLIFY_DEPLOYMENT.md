# 🚛 ETS2 Controller - Netlify Deployment & EuroTruck Connection Guide

## 📋 Table of Contents
1. [Deploying to Netlify](#deploying-to-netlify)
2. [Setting Up Backend Server](#setting-up-backend-server)
3. [Connecting Frontend to Backend](#connecting-frontend-to-backend)
4. [Running EuroTruck with Controller](#running-eurotruck-with-controller)
5. [Troubleshooting](#troubleshooting)

---

## 🚀 Deploying to Netlify

### Step 1: Build Your Frontend

```bash
cd /home/ian-mabruk/steering/ets2-controller/frontend-new/src
npm run build
```

This creates an optimized `dist/` folder ready for production.

### Step 2: Create Netlify Account

1. Go to [netlify.com](https://netlify.com)
2. Sign up with GitHub, GitLab, or Bitbucket
3. Authorize Netlify to access your repositories

### Step 3: Deploy to Netlify

**Option A: Via CLI (Recommended)**

```bash
# Install Netlify CLI
npm install -g netlify-cli

# Login to Netlify
netlify login

# Deploy from src folder
cd /home/ian-mabruk/steering/ets2-controller/frontend-new/src
netlify deploy --prod --dir dist
```

**Option B: Via GitHub**

1. Push your code to GitHub
2. Connect repository in Netlify dashboard
3. Build command: `npm run build`
4. Publish directory: `dist`
5. Click "Deploy"

**Option C: Via Drag & Drop**

1. Go to netlify.com/drop
2. Drag your `dist` folder
3. Your site goes live immediately!

### Result: You Get a URL Like
```
https://ets2-controller-xyz123.netlify.app
```

---

## 🖥️ Setting Up Backend Server

The backend must run on **your personal computer** where EuroTruck is installed. It cannot run on Netlify (Netlify only hosts static frontend).

### Backend Architecture

```
┌─────────────────────────────────────────────────────────┐
│ Netlify (Frontend)                                      │
│ https://ets2-controller-xyz123.netlify.app              │
│ • Steering wheel UI                                     │
│ • Throttle/Brake sliders                                │
│ • Connects to your PC via WebSocket                     │
└──────────────┬──────────────────────────────────────────┘
               │ WebSocket (ws://)
               │ Over Internet
               ↓
┌─────────────────────────────────────────────────────────┐
│ Your Personal Computer (Backend)                        │
│ • Python WebSocket Server (websocket_server.py)         │
│ • Running on port 8000 (or custom)                      │
│ • Converts web controls → keyboard input → EuroTruck    │
│ • Windows/Mac/Linux                                     │
└─────────────────────────────────────────────────────────┘
```

### Step 1: Setup Backend Server

#### On Windows:

```bash
cd backend
pip install websockets pynput
python websocket_server.py
```

#### On Mac/Linux:

```bash
cd backend
pip3 install websockets pynput
python3 websocket_server.py
```

**You should see:**
```
✓ WebSocket Server started on ws://0.0.0.0:8000
Waiting for connections...
```

### Step 2: Expose Backend to Internet

To access your backend from Netlify, you need a **static IP** or **tunneling service**.

#### Option A: Use ngrok (Easiest)

1. Download from [ngrok.com](https://ngrok.com)
2. Signup and get auth token
3. Run:
```bash
ngrok authtoken YOUR_TOKEN
ngrok tcp 8000
```

You'll get:
```
tcp://2.tcp.ngrok.io:12345
```

**Your WebSocket URL becomes:**
```
ws://2.tcp.ngrok.io:12345
```

#### Option B: Home Network

If you have a static public IP (check ipconfig/ifconfig):

```bash
# Your PC's public IP: 203.0.113.42
# WebSocket URL:
ws://203.0.113.42:8000
```

#### Option C: VPS Deployment (Advanced)

Deploy backend to AWS/DigitalOcean/Linode:

```bash
# SSH to your server
ssh root@your-vps-ip

# Install dependencies
apt-get update && apt-get install python3 python3-pip
pip3 install websockets pynput

# Upload websocket_server.py
scp websocket_server.py root@your-vps-ip:~

# Run backend
python3 websocket_server.py
```

Your WebSocket URL: `ws://your-vps-ip:8000`

---

## 🔌 Connecting Frontend to Backend

### Update Frontend Code

Edit [`ets2-controller/frontend-new/src/App.jsx`](ets2-controller/frontend-new/src/App.jsx ) around **line 16**:

**Development (Local):**
```javascript
wsRef.current = new WebSocket('ws://localhost:8000')
```

**Netlify with ngrok:**
```javascript
wsRef.current = new WebSocket('ws://2.tcp.ngrok.io:12345')
```

**Netlify with VPS:**
```javascript
wsRef.current = new WebSocket('ws://your-vps-ip:8000')
```

**Or use environment variable:**

```javascript
const WS_URL = import.meta.env.VITE_WS_URL || 'ws://localhost:8000'
wsRef.current = new WebSocket(WS_URL)
```

Then create `.env` file in `frontend-new/src/`:

```
VITE_WS_URL=ws://your-backend-url:8000
```

### Rebuild & Redeploy

```bash
cd frontend-new/src
npm run build
netlify deploy --prod --dir dist
```

---

## 🎮 Running EuroTruck with Controller

### Complete Workflow

```
1. Start Backend (on your PC with EuroTruck):
   cd backend
   python websocket_server.py
   
   [Keep this running in background]

2. Open Browser (any device on internet):
   https://ets2-controller-xyz123.netlify.app
   
3. You should see:
   • Steering wheel visualization
   • "● ONLINE" status (green)
   • Real-time angle display

4. Launch EuroTruck:
   • Start the game
   • Click to focus EuroTruck window
   
5. In Browser:
   • Drag steering wheel ← →
   • Drag throttle up
   • Drag brake up
   
6. Watch truck respond in EuroTruck!
```

### Key Binding Reference

Your keyboard keys defined in `backend/websocket_server.py`:

| Control | Key | EuroTruck Setting |
|---------|-----|------------------|
| Left Turn | `Left Arrow` | Settings → Controls → Keyboard |
| Right Turn | `Right Arrow` | Settings → Controls → Keyboard |
| Accelerate | `W` | Settings → Controls → Keyboard |
| Brake | `S` | Settings → Controls → Keyboard |

**If EuroTruck doesn't respond:**
1. Check EuroTruck Controls settings
2. Verify key bindings match `websocket_server.py`
3. Make sure EuroTruck window is in focus (click on it)

---

## 🌍 Access from Mobile/Tablet

Once deployed to Netlify, access from any device:

```
Desktop:   https://ets2-controller-xyz123.netlify.app
Tablet:    https://ets2-controller-xyz123.netlify.app
Phone:     https://ets2-controller-xyz123.netlify.app
```

The UI is responsive - automatically adapts to screen size!

### Mobile Requirements:
- ✓ Internet connection (any WiFi or mobile data)
- ✓ Same network OR public backend
- ✓ Chrome, Safari, Firefox, Edge browser
- ✓ Touch support (tap and drag)

---

## 🔒 Security Considerations

### When Exposing to Internet:

1. **Use VPS instead of ngrok for production**
   - ngrok URLs change every time
   - VPS is permanent and reliable

2. **Add Authentication**

Edit `backend/websocket_server.py`:

```python
async def handle_client(websocket, path):
    # Require password
    auth_msg = await websocket.recv()
    if auth_msg != "your-secret-password":
        await websocket.close()
        return
    # Rest of handler...
```

Edit `frontend-new/src/App.jsx`:

```javascript
wsRef.current.onopen = () => {
  wsRef.current.send("your-secret-password")
  setConnected(true)
}
```

3. **Use SSL/TLS**

For production, use secure WebSocket (`wss://`):

```javascript
// Use wss:// instead of ws://
wsRef.current = new WebSocket('wss://your-vps-ip:8000')
```

Backend needs SSL certificate (use Let's Encrypt free).

4. **Firewall Rules**

Only allow WebSocket port from known IPs.

---

## 🚨 Troubleshooting

### Frontend shows "✗ OFFLINE"

**Problem:** Cannot connect to backend

**Solutions:**
```bash
# 1. Check backend is running
ps aux | grep websocket_server

# 2. Check port is open
netstat -an | grep 8000

# 3. Verify firewall allows port 8000
# Windows: Check Windows Defender Firewall
# Mac: System Preferences → Security & Privacy
# Linux: sudo ufw allow 8000

# 4. Test connection
curl ws://localhost:8000
```

### EuroTruck doesn't respond to controls

**Problem:** Backend connected but game doesn't move

**Solutions:**
1. **Click EuroTruck window** - must be in focus
2. **Check key bindings:**
   - EuroTruck Settings → Controls → Keyboard
   - Verify Left/Right/W/S match your config
3. **Run diagnostics:**
   ```bash
   cd backend
   python test_ets2_controller.py
   ```
4. **Try keyboard manually** - press W in EuroTruck window
   - If it works, steering wheel issue
   - If not, keyboard input issue

### ngrok URL keeps changing

**Problem:** URL becomes invalid after restart

**Solution:** Use permanent VPS deployment instead

```bash
# Deploy to DigitalOcean/AWS/Linode
# Cost: $4-5/month for droplet
# Benefit: Permanent URL
```

### WebSocket connection unstable

**Problem:** Keeps disconnecting

**Solutions:**
1. **Check internet connection** - use fast WiFi
2. **Increase reconnect timeout** in App.jsx:
   ```javascript
   setTimeout(connectWebSocket, 5000) // Change from 3000
   ```
3. **Use VPS instead of ngrok** - more stable
4. **Check backend logs** - look for errors

### Port 8000 already in use

**Problem:** `Address already in use`

**Solutions:**
```bash
# Find what's using port 8000
lsof -i :8000

# Kill the process
kill -9 <PID>

# Or use different port
# Edit websocket_server.py line 250:
# async with serve(handle_client, "0.0.0.0", 9000):
```

---

## 📊 Performance Tips

### For Smooth Gameplay:

1. **Use wired connection** if possible (faster than WiFi)
2. **Reduce update frequency** if laggy:
   - Edit `App.jsx` line 56: `}, 50)` (was 75ms)
3. **Run backend on fast PC** - CPU intensive
4. **Close other applications** - frees up resources
5. **Use VPS for backend** - no home network latency

### Latency Targets:

- **Local (localhost):** <10ms (best)
- **Same network:** 10-50ms (good)
- **WiFi:** 50-100ms (acceptable)
- **Internet (ngrok):** 100-200ms (playable)
- **Internet (VPS):** 50-150ms (good)

---

## 📝 Deployment Checklist

Before going live:

- [ ] Frontend built successfully (`npm run build`)
- [ ] Backend running on your PC
- [ ] Backend accessible from internet (ngrok/VPS)
- [ ] Frontend WebSocket URL updated
- [ ] Deployed to Netlify
- [ ] Visited Netlify URL on browser
- [ ] Status shows "● ONLINE"
- [ ] Tested controls in EuroTruck
- [ ] Tested from mobile device
- [ ] Bookmarked Netlify URL

---

## 🎯 Quick Start Commands

**Development (Local):**
```bash
# Terminal 1
cd backend && python websocket_server.py

# Terminal 2
cd frontend-new/src && npm run dev
# Visit http://localhost:5179
```

**Production (Netlify + VPS):**
```bash
# On VPS
python3 websocket_server.py

# Locally
cd frontend-new/src && npm run build

# Deploy
netlify deploy --prod --dir dist

# Visit your Netlify URL
```

---

## 📞 Support

**Issues?**
1. Check backend is running
2. Run `python test_ets2_controller.py`
3. Check browser console (F12)
4. Read error messages carefully
5. Try local testing first

**Still stuck?**
- Review backend/ETS2_SETUP.md
- Check browser DevTools Network tab
- Verify firewall settings
- Test with curl/wscat tools

---

**Version:** 2.0.0  
**Status:** ✅ Production Ready  
**Last Updated:** January 16, 2026
