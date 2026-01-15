# 🚀 GitHub Push & Connection Guide

## 📍 Step 1: Initialize Git (If Not Already Done)

```bash
cd /home/ian-mabruk/steering/ets2-controller
git init
git config user.name "Your Name"
git config user.email "your.email@example.com"
```

## 📤 Step 2: Add Remote Repository

```bash
# Add your GitHub repository
git remote add origin https://github.com/Ianmabruk/steering-game.git

# Verify remote was added
git remote -v
```

Should show:
```
origin  https://github.com/Ianmabruk/steering-game.git (fetch)
origin  https://github.com/Ianmabruk/steering-game.git (push)
```

## 📝 Step 3: Create .gitignore File

First, create a proper `.gitignore` to exclude unnecessary files:

```bash
cat > /home/ian-mabruk/steering/ets2-controller/.gitignore << 'EOF'
# Dependencies
node_modules/
npm-debug.log*
yarn-debug.log*
yarn-error.log*

# Build outputs
dist/
build/
.vite/

# Environment variables
.env
.env.local
.env.*.local

# IDE
.vscode/
.idea/
*.swp
*.swo
*~
.DS_Store

# OS
Thumbs.db
.DS_Store

# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
venv/
env/
ENV/
build/
develop-eggs/
dist/
downloads/
eggs/
.eggs/
lib/
lib64/
parts/
sdist/
var/
wheels/
*.egg-info/
.installed.cfg
*.egg

# Misc
.cache/
*.log
EOF
```

## 📦 Step 4: Stage and Commit Files

```bash
cd /home/ian-mabruk/steering/ets2-controller

# Stage all files
git add .

# View staged files
git status

# Commit with message
git commit -m "Initial commit: ETS2 Controller with React + Tailwind + Python Backend"
```

## 🔑 Step 5: Create GitHub Token (For Authentication)

1. Go to [github.com/settings/tokens](https://github.com/settings/tokens)
2. Click "Generate new token" → "Generate new token (classic)"
3. Select scopes:
   - ✅ `repo` (Full control of private repositories)
   - ✅ `workflow` (GitHub Actions)
4. Click "Generate token"
5. **Copy the token immediately** (you won't see it again!)

## 🚀 Step 6: Push to GitHub

```bash
cd /home/ian-mabruk/steering/ets2-controller

# Push to main branch
git branch -M main
git push -u origin main
```

When prompted for password, **paste your GitHub token** (not your password).

## ✅ Verify Push

Go to https://github.com/Ianmabruk/steering-game and confirm you see your code!

---

# 🔌 Complete Connection Instructions

## 📋 Folder Structure Reference

```
steering-game/
├── frontend-new/src/           ← React + Tailwind (run npm run dev here)
│   ├── components/
│   ├── App.jsx                 ← Main app
│   ├── main.jsx                ← Entry point
│   ├── index.css               ← Tailwind styles
│   ├── index.html
│   ├── package.json            ← Dependencies
│   ├── tailwind.config.js      ← Tailwind config
│   ├── vite.config.js
│   └── node_modules/
├── backend/                    ← Python WebSocket server
│   ├── websocket_server.py     ← Main server (run this)
│   ├── websocket_server_advanced.py
│   ├── test_ets2_controller.py ← Diagnostics
│   └── ETS2_SETUP.md
├── NETLIFY_DEPLOYMENT.md       ← Netlify guide
├── SEPARATED_SETUP.md          ← Detailed setup
└── README.md
```

---

## 🎮 Local Development (Your Computer)

### Terminal 1: Start Backend (Python)

```bash
cd /home/ian-mabruk/steering/ets2-controller/backend

# Install Python dependencies (if not done)
pip install websockets pynput

# Run backend server
python websocket_server.py
```

**Expected output:**
```
✓ WebSocket Server started on ws://0.0.0.0:8000
Waiting for connections...
```

**Keep this terminal open!**

### Terminal 2: Start Frontend (React)

```bash
cd /home/ian-mabruk/steering/ets2-controller/frontend-new/src

# Install npm dependencies (if not done)
npm install

# Run development server
npm run dev
```

**Expected output:**
```
VITE v7.3.1 ready in 350 ms

➜ Local:   http://localhost:5179/
➜ Network: http://192.168.x.x:5179/
```

### Step 3: Open in Browser

Visit: **http://localhost:5179**

You should see:
- ✅ Steering wheel (interactive)
- ✅ Throttle slider
- ✅ Brake slider
- ✅ Status indicator: **"● ONLINE"** (green)
- ✅ Instructions panel

### Step 4: Launch EuroTruck & Test

1. Start Euro Truck Simulator 2
2. Wait for it to load
3. **Click the game window** (make it active)
4. In browser, **drag the steering wheel** left/right
5. Watch the truck steer in-game!
6. **Drag throttle up** → truck accelerates
7. **Drag brake up** → truck brakes

---

## 🌐 Production Deployment (Netlify + Cloud Backend)

### Frontend: Deploy to Netlify

```bash
cd /home/ian-mabruk/steering/ets2-controller/frontend-new/src

# Build for production
npm run build

# Install Netlify CLI
npm install -g netlify-cli

# Login to Netlify
netlify login

# Deploy
netlify deploy --prod --dir dist
```

**Result:** 
```
https://your-site.netlify.app
```

### Backend: Deploy to Cloud VPS

#### Option A: DigitalOcean (Recommended - $4/month)

1. Create droplet with Ubuntu 20.04
2. SSH into droplet:
```bash
ssh root@your_droplet_ip
```

3. Install dependencies:
```bash
apt-get update
apt-get install -y python3 python3-pip
pip3 install websockets pynput
```

4. Upload backend:
```bash
# From your computer
scp backend/websocket_server.py root@your_droplet_ip:~/
```

5. Run backend:
```bash
# SSH into droplet
python3 websocket_server.py
```

#### Option B: AWS EC2

1. Launch Ubuntu instance
2. Allow inbound port 8000 in security group
3. SSH and follow same steps as DigitalOcean

#### Option C: ngrok Tunnel (Temporary Testing)

```bash
# Download and install ngrok
# Go to ngrok.com and signup

# In your PC, run:
ngrok tcp 8000

# You get URL like: tcp://2.tcp.ngrok.io:12345
```

### Update Frontend WebSocket URL

Edit `frontend-new/src/App.jsx` **line 16**:

**Local Development:**
```javascript
const WS_URL = 'ws://localhost:8000'
```

**Production (VPS):**
```javascript
const WS_URL = 'ws://your-droplet-ip:8000'
```

**Production (ngrok):**
```javascript
const WS_URL = 'ws://2.tcp.ngrok.io:12345'
```

### Rebuild & Redeploy Frontend

```bash
cd frontend-new/src
npm run build
netlify deploy --prod --dir dist
```

---

## 📊 Quick Reference: All Commands

### Development Mode

```bash
# Terminal 1 - Backend
cd backend && python websocket_server.py

# Terminal 2 - Frontend
cd frontend-new/src && npm run dev

# Browser
http://localhost:5179
```

### Production Mode

```bash
# VPS - Backend
python3 websocket_server.py

# Local - Frontend Build
cd frontend-new/src && npm run build

# Deploy to Netlify
netlify deploy --prod --dir dist

# Access
https://your-site.netlify.app
```

### Git Commands

```bash
# First time setup
git init
git remote add origin https://github.com/Ianmabruk/steering-game.git
git config user.name "Your Name"
git config user.email "your@email.com"

# Push code
git add .
git commit -m "Your message"
git branch -M main
git push -u origin main

# Future updates
git add .
git commit -m "Update message"
git push
```

---

## 🔍 Verify Connection Works

### Check 1: Frontend to Backend

1. Open browser DevTools (F12)
2. Go to Console tab
3. You should see: `"✓ Connected to ETS2 Backend"`
4. If not, check backend is running

### Check 2: Backend to EuroTruck

1. Start backend: `python websocket_server.py`
2. Open browser to http://localhost:5179
3. Drag steering wheel
4. Watch backend console for: `Steering: 25.5°`
5. If you see that, connection works!

### Check 3: Run Diagnostics

```bash
cd backend
python test_ets2_controller.py
```

This checks:
- ✅ Python version
- ✅ Dependencies installed
- ✅ Port 8000 available
- ✅ Keyboard input works
- ✅ WebSocket functionality

---

## 🎯 Troubleshooting

### Issue: "OFFLINE" Status in Browser

**Solution:**
```bash
# Make sure backend is running
cd backend
python websocket_server.py

# Check if port 8000 is in use
netstat -an | grep 8000

# If port in use, kill process
lsof -i :8000
kill -9 <PID>
```

### Issue: EuroTruck Not Responding

**Solution:**
1. Click EuroTruck window (must be active)
2. Check Settings → Controls → Keyboard
3. Verify bindings match `websocket_server.py`
4. Try pressing keys manually in game

### Issue: npm Dependencies Error

**Solution:**
```bash
cd frontend-new/src
rm -rf node_modules package-lock.json
npm install
npm run dev
```

### Issue: Port Already in Use

**Solution:**
```bash
# Find process using port
lsof -i :5179

# Kill process
kill -9 <PID>

# Restart
npm run dev
```

---

## 📚 Documentation Files

- **NETLIFY_DEPLOYMENT.md** - Complete Netlify guide
- **SEPARATED_SETUP.md** - Project structure explanation
- **backend/ETS2_SETUP.md** - Backend configuration
- **README.md** - Project overview

---

## ✅ Final Checklist

### Local Development
- [ ] Backend installed: `pip install websockets pynput`
- [ ] Frontend installed: `npm install` (in frontend-new/src)
- [ ] Backend running on port 8000
- [ ] Frontend running on port 5179
- [ ] Browser shows "● ONLINE"
- [ ] Steering wheel responds in EuroTruck
- [ ] Code pushed to GitHub

### Production (Netlify)
- [ ] Frontend built: `npm run build`
- [ ] Deployed to Netlify
- [ ] Backend deployed on VPS/ngrok
- [ ] Frontend WebSocket URL updated
- [ ] Both running simultaneously
- [ ] Works from mobile/other devices

---

## 🎓 Next Steps

1. **Test locally** with both backend and frontend running
2. **Deploy frontend** to Netlify
3. **Deploy backend** to VPS or use ngrok
4. **Update WebSocket URL** in frontend
5. **Share Netlify URL** with friends
6. **They access from browser** - works on any device!

---

## 📞 Support Resources

- GitHub Issues: [steering-game/issues](https://github.com/Ianmabruk/steering-game)
- Python WebSocket: [websockets.readthedocs.io](https://websockets.readthedocs.io/)
- Tailwind CSS: [tailwindcss.com](https://tailwindcss.com)
- React Docs: [react.dev](https://react.dev)
- Netlify Docs: [netlify.com/docs](https://netlify.com/docs)

---

**Status:** ✅ Ready to Deploy  
**Last Updated:** January 16, 2026  
**Version:** 2.0.0
