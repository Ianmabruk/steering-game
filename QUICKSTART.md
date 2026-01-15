# 🚀 ETS2 Controller - Quick Start Guide

## ⚡ 5-Minute Setup

### Step 1: Install & Run Frontend

```bash
# Navigate to project directory
cd ets2-controller

# Install dependencies
npm install

# Start dev server
npm run dev
```

✅ App will be available at `http://localhost:5173`

### Step 2: Install & Run Backend

```bash
# Install Python WebSocket library
pip install websockets

# Run server in another terminal
python websocket_server.py
```

✅ Server will listen on `ws://localhost:8000`

## 🎮 How to Use

1. **Steering Wheel** (Center)
   - Touch and drag left/right to steer
   - Angle ranges from -90° (full left) to +90° (full right)
   - Visual indicator shows current angle

2. **Throttle** (Right Side)
   - Touch and drag up/down to accelerate
   - 0% = No throttle, 100% = Full throttle

3. **Brake** (Left Side)
   - Touch and drag up/down to brake
   - 0% = No brake, 100% = Full brake

## 📱 Responsive Design

The app automatically adapts to:
- ✅ Smartphones (portrait & landscape)
- ✅ Tablets
- ✅ Desktops
- ✅ Any screen size

## 🌐 Connect to Remote Server

Edit `src/App.jsx` line 18:

```javascript
// Change from:
wsRef.current = new WebSocket('ws://localhost:8000')

// To your server:
wsRef.current = new WebSocket('ws://192.168.1.100:8000')
// Or domain:
wsRef.current = new WebSocket('ws://ets2.example.com:8000')
```

## 🔧 Customization

### Change Colors

Edit component CSS files:

**Steering (Blue)** - `src/components/SteeringWheel.css`
```css
.steering-wheel {
  border: 3px solid #60a5fa; /* Change this */
}
```

**Throttle (Orange)** - `src/components/Throttle.css`
```css
.throttle-slider {
  border: 2px solid #f59e0b; /* Change this */
}
```

**Brake (Red)** - `src/components/Brake.css`
```css
.brake-slider {
  border: 2px solid #ef4444; /* Change this */
}
```

### Change Sizes

**Steering Wheel** - `src/components/SteeringWheel.css`
```css
.steering-wheel {
  width: 280px;   /* Change size */
  height: 280px;
}
```

**Sliders** - `src/components/Throttle.css` and `Brake.css`
```css
.throttle-slider {
  width: 60px;    /* Change width */
  height: 250px;  /* Change height */
}
```

## 🔌 WebSocket Messages

Messages sent every 75ms:

```json
{
  "steering": -45.0,
  "throttle": 0.8,
  "brake": 0.3
}
```

### Data Format

| Field | Type | Range | Unit |
|-------|------|-------|------|
| steering | float | -90 to 90 | degrees |
| throttle | float | 0.0 to 1.0 | ratio |
| brake | float | 0.0 to 1.0 | ratio |

## 🐍 Backend Integration

The included `websocket_server.py` is a template. You need to:

1. **Connect to ETS2** via:
   - ETS2 SDK/API
   - SimHub integration
   - Input simulation (keyboard/joystick)

2. **Send commands** to ETS2 from received control values

3. **Example modification:**
   ```python
   async def handle_client(websocket, path):
       async for message in websocket:
           data = json.loads(message)
           
           # Send to ETS2
           ets2_controller.set_steering(data['steering'])
           ets2_controller.set_throttle(data['throttle'])
           ets2_controller.set_brake(data['brake'])
   ```

## 📊 Monitoring

### Check Backend Connection
- Look for green indicator in top-right
- If red: Backend is not running or unreachable

### View Console Logs
- Open DevTools (F12)
- Go to Console tab
- You'll see connection status and errors

### Monitor Server
```bash
# Watch server output
python websocket_server.py
```

You should see console output whenever you control the app.

## 🐛 Troubleshooting

### "Disconnected" Status
- ✅ Start `websocket_server.py`
- ✅ Check if port 8000 is in use: `netstat -an | grep 8000`
- ✅ Verify firewall allows port 8000

### Controls Not Responding
- ✅ Refresh browser (F5)
- ✅ Check browser console for errors
- ✅ Ensure server is receiving messages

### Slow/Sluggish Controls
- ✅ Check network latency
- ✅ Reduce message interval (in `App.jsx` line 56)
- ✅ Close other bandwidth-heavy apps

### Touch Not Working
- ✅ Use a different browser
- ✅ Test on another device
- ✅ Check browser permissions

## 📦 Build for Production

```bash
# Create optimized build
npm run build

# Preview build locally
npm run preview

# Output is in 'dist/' directory
```

Deploy the `dist/` folder to your web server.

## 🚀 Deploy Online

### Vercel (Easiest)
```bash
npm install -g vercel
vercel
```

### Netlify
```bash
npm install -g netlify-cli
netlify deploy --prod --dir dist
```

### GitHub Pages
```bash
npm run build
git add dist/
git commit -m "Deploy"
git push
```

## 📚 Full Documentation

- **README.md** - Complete feature documentation
- **DEPLOYMENT.md** - Production deployment guide
- **.env.example** - Environment configuration template

## 💡 Tips

1. **Best Performance**: Keep client & server on same network
2. **Mobile Best**: Full-screen app for better touch control
3. **Landscape Mode**: Works great for driving!
4. **Portrait Mode**: Better for starting/adjustment

## 🎯 Next Steps

1. ✅ Run frontend & backend
2. ✅ Test basic controls
3. ✅ Modify `websocket_server.py` to connect to ETS2
4. ✅ Deploy to production (optional)

## ❓ Common Questions

**Q: Can I use this on my phone?**  
A: Yes! Works on iPhone, Android, and any browser-supporting device.

**Q: Can I connect from outside my network?**  
A: Yes, update the server address. Use HTTPS (WSS) for security.

**Q: What if I want keyboard controls too?**  
A: Modify `websocket_server.py` to also accept keyboard input.

**Q: How do I make it faster?**  
A: Reduce the 75ms interval on line 56 of `App.jsx` to 50ms.

**Q: Can I change the UI?**  
A: Yes! All CSS is in component files. Edit freely.

---

🎮 **Now go enjoy remote controlling ETS2!**

For more detailed information, see the complete [README.md](README.md)
