# 🚛 ETS2 Integration Guide

## Complete Setup for Euro Truck Simulator 2

This guide shows how to connect the ETS2 Controller to Euro Truck Simulator 2 or American Truck Simulator.

## Prerequisites

- ✅ ETS2 (v1.40+) or ATS (v1.40+)
- ✅ Python 3.8+
- ✅ Modern web browser (Chrome, Firefox, Safari, Edge)
- ✅ Windows, Mac, or Linux PC

## Installation Steps

### Step 1: Install Python Dependencies

```bash
cd ets2-controller
pip install websockets pynput
```

### Step 2: Start the ETS2 WebSocket Server

Open a terminal/command prompt and run:

```bash
python websocket_server.py
```

You should see:
```
============================================================
 ETS2 Controller WebSocket Server - Active Control Mode
============================================================

[*] Configuration:
    - Steering Deadzone: 10°
    - Throttle Threshold: 5.0%
    - Brake Threshold: 5.0%
    - Steering Keys: ['left_arrow', 'right_arrow']
    - Throttle Key: w
    - Brake Key: s

[*] WebSocket server starting on ws://localhost:8000
[*] Waiting for connections from React app...
```

### Step 3: Start the React Frontend

In another terminal:

```bash
npm run dev
```

Open browser to `http://localhost:5173`

### Step 4: Start ETS2

1. Launch Euro Truck Simulator 2
2. Start a game or load a save
3. Make sure ETS2 is in **focus** (active window)
4. The controller will now send keyboard input directly to the game

### Step 5: Test the Controls

- Drag the steering wheel left/right → truck steers
- Drag throttle up → accelerates
- Drag brake up → brakes
- Watch the server output for incoming commands

## How It Works

### Control Flow

```
React App (Browser)
    ↓ WebSocket (JSON data)
Python Server
    ↓ Keyboard Simulation (pynput)
Operating System
    ↓ Keyboard Events
ETS2 Game
```

### Key Mapping

By default, the controller maps to:

| Control | Key(s) | ETS2 Function |
|---------|--------|---------------|
| Steering Left | ← (Left Arrow) | Steer Left |
| Steering Right | → (Right Arrow) | Steer Right |
| Throttle | W | Accelerate |
| Brake | S | Brake |

These are ETS2's default controls. Adjust in the configuration if you've changed them.

## Configuration

### Edit Key Bindings

Edit the `CONFIG` dictionary in `websocket_server.py`:

```python
CONFIG = {
    "steering_deadzone": 10,      # degrees - ignore small movements
    "throttle_threshold": 0.05,   # 5% threshold
    "brake_threshold": 0.05,      # 5% threshold
    "steering_keys": ["left_arrow", "right_arrow"],  # or use ["a", "d"]
    "throttle_key": "w",
    "brake_key": "s"
}
```

### Adjust Sensitivity

- **Steering Deadzone**: Minimum angle to register (default: 10°)
  - Increase: Less sensitive, requires bigger movements
  - Decrease: More sensitive, easy to overturn
  
- **Throttle/Brake Threshold**: Minimum value to activate (default: 0.05 = 5%)
  - Increase: Requires more input before responding
  - Decrease: Responds to slightest touch

### Use Different Keys

If your ETS2 is configured with different keys, update the CONFIG:

```python
CONFIG = {
    "steering_keys": ["a", "d"],  # WASD layout
    "throttle_key": "w",
    "brake_key": "s"
}
```

Or if using numpad:

```python
CONFIG = {
    "steering_keys": [Key.num_lock, Key.num_lock],  # Custom setup
    "throttle_key": Key.page_up,
    "brake_key": Key.page_down
}
```

## Troubleshooting

### "Python not found" Error

**Solution:** Install Python and add to PATH
- Windows: Download from https://python.org, check "Add Python to PATH"
- Mac: `brew install python3`
- Linux: `sudo apt install python3`

### "websockets not installed" Error

```bash
pip install websockets pynput
```

### Server starts but ETS2 doesn't respond

1. **Ensure ETS2 is in focus** (active window)
   - Click ETS2 window to bring to front
   - Server should show incoming commands

2. **Check key bindings** in ETS2 Settings
   - Open ETS2
   - Settings → Controls → Keyboard
   - Verify steering, throttle, brake keys
   - Update CONFIG in `websocket_server.py` if different

3. **Disable conflicting software**
   - AutoHotkey scripts
   - Key remappers
   - Screen capture software
   - OBS with hotkeys

4. **Enable keyboard input in fullscreen**
   - If using fullscreen: Settings → Video → Window Mode
   - Try Windowed or Windowed Borderless
   - Some systems have issues with fullscreen keyboard input

5. **Check firewall**
   - Ensure port 8000 is allowed
   - Windows Defender Firewall might block websockets

### Controls are inverted or wrong

**Solution:** Check key mapping
- Verify keys in ETS2 Settings → Controls
- Update CONFIG in `websocket_server.py`
- Test with manual keyboard input first

### React app shows "Disconnected"

1. Check server is running:
   ```bash
   python websocket_server.py
   ```

2. Verify port 8000:
   ```bash
   # Windows
   netstat -an | findstr 8000
   
   # Mac/Linux
   lsof -i :8000
   ```

3. Check firewall allows localhost:8000

4. Refresh browser and try again

### Steering wheel doesn't respond smoothly

**Solutions:**
- Reduce deadzone in CONFIG (more responsive)
- Reduce update interval in App.jsx (line 56) from 75ms to 50ms
- Close background applications using CPU

## Advanced Setup

### Multiple Controllers

The server supports multiple clients. Connect multiple devices:

```bash
# Device 1: http://localhost:5173
# Device 2: http://your-computer-ip:5173
```

All send commands to the same ETS2 instance.

### Network Multiplayer

To connect from a different computer:

1. Find your computer IP:
   ```bash
   # Windows
   ipconfig
   
   # Mac/Linux
   ifconfig
   ```

2. Update React app - edit `src/App.jsx` line 18:
   ```javascript
   wsRef.current = new WebSocket('ws://192.168.1.100:8000')
   ```

3. Update server to listen on all interfaces in `websocket_server.py`:
   ```python
   async with serve(handle_client, "0.0.0.0", 8000):  # Instead of "localhost"
   ```

4. Ensure firewall allows inbound connections on port 8000

### Custom Input Methods

See `websocket_server_advanced.py` for:
- vJoy virtual joystick
- SimHub integration
- Advanced keyboard simulation
- Custom joystick configuration

## Performance Optimization

### For Smoother Control

**Server-side** (`websocket_server.py`):
```python
CONFIG = {
    "steering_deadzone": 5,      # More responsive
    "throttle_threshold": 0.02,  # Faster response
    "brake_threshold": 0.02,
}
```

**Frontend** (`src/App.jsx` line 56):
```javascript
}, 50)  // Change from 75 to 50ms for faster updates
```

### CPU Usage

If server uses too much CPU:
- Increase deadzone (less sensitivity)
- Increase update interval (fewer updates)
- Close other applications

## Testing & Debugging

### Enable Debug Mode

Add this to `websocket_server.py`:
```python
DEBUG = True

async def handle_client(websocket, path):
    # ... existing code ...
    if DEBUG:
        print(f"Raw data: {data}")
        print(f"After processing: steering={steering}, throttle={throttle}, brake={brake}")
```

### Test Without ETS2

1. Start server
2. Run React app
3. Move controls - server should show output
4. If working but ETS2 doesn't respond:
   - ETS2 not in focus
   - Wrong key bindings
   - Keyboard input blocked

### Check Keyboard Events

Test that keyboard events work:
```bash
# On Windows, you can use KeyLogger tool
# On Mac/Linux, use "xev" in terminal window
```

## ETS2 Specific Settings

### Recommended ETS2 Settings

**Controls:**
- Settings → Controls → Keyboard
- Ensure default key bindings are used OR
- Update CONFIG in server to match your bindings

**Video:**
- Window Mode: Windowed or Windowed Borderless
- (Fullscreen may prevent keyboard input on some systems)

**Gameplay:**
- Damage: Off (for testing)
- Speed Limiter: Off
- Automatic Transmission: On (easier to test)

**Chat:**
- Turn off chat notifications (won't interfere)

## Performance Tips

1. **Keep ETS2 window in focus** - keyboard input only works for active window

2. **Use Windowed Borderless mode** - Better keyboard input handling

3. **Close other applications** - Reduce CPU usage

4. **Disable background apps** - Discord, Chrome tabs, etc.

5. **Update drivers** - Keyboard drivers, Windows/Mac/Linux updates

6. **Use wired connection** - If on network, more stable than WiFi

## Security Notes

For local use only:
- Server listens on localhost by default
- No authentication required
- No data encryption

For online/remote use:
- ⚠️ Anyone with IP can control your game
- Use VPN or secure network
- Add authentication if needed (see advanced examples)

## Keyboard Input Limitations

The keyboard simulation method has these limitations:

- Only works when ETS2 has focus
- Doesn't work in fullscreen on some systems
- No rumble/haptic feedback
- Direct key presses (no analog values)

For advanced control with analog input, consider:
- vJoy virtual joystick (see `websocket_server_advanced.py`)
- ETS2 SDK integration (complex setup)

## Alternative: vJoy Virtual Joystick

For better analog control:

1. Download and install vJoy from https://sourceforge.net/projects/vjoy/

2. Install Python vJoy driver:
   ```bash
   pip install pyvjoy
   ```

3. Use advanced server:
   ```bash
   python websocket_server_advanced.py
   ```

4. Select method 2 (vJoy) in the script

This provides full analog joystick input to ETS2.

## Support & Troubleshooting

If controls still don't work:

1. ✅ Verify Python is installed
2. ✅ Verify websockets and pynput installed
3. ✅ Verify React server is running
4. ✅ Verify ETS2 server shows connections
5. ✅ Verify ETS2 is in focus
6. ✅ Check console for errors (F12 in browser)
7. ✅ Try restarting both server and ETS2
8. ✅ Check Windows/Mac firewall settings

## Next Steps

- 🎮 Play and enjoy!
- 🎯 Optimize deadzone/threshold for your preference
- 🔧 Customize controls as needed
- 📱 Try from another device on your network
- 🚀 Deploy to remote server (with security!)

---

**Status: Ready to Drive! 🚛**

The controller is now configured and ready to control ETS2. Start the server, open the app, launch ETS2, and start controlling!
