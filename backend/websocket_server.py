"""
ETS2 Controller WebSocket Server - Working Implementation

This server connects to Euro Truck Simulator 2 and simulates keyboard input
based on control data from the React frontend.

Installation:
  pip install websockets pynput

Usage:
  python websocket_server.py

Requirements:
1. ETS2 or ATS must be running
2. ETS2/ATS must be in focus (active window) to receive input
3. Ensure "Allow background input" is disabled in ETS2 settings for best results

Key Mapping (Customizable):
  - Steering: Left/Right arrow keys (or A/D)
  - Throttle: W key
  - Brake: S key
"""

import asyncio
import json
import time
import websockets
from websockets.server import serve
from pynput.keyboard import Key, Controller as KeyboardController

# Keyboard controller
keyboard = KeyboardController()

# Control state
controls = {
    "steering": 0.0,
    "throttle": 0.0,
    "brake": 0.0
}

# Control state tracking for smooth input
last_controls = {
    "steering": 0.0,
    "throttle": 0.0,
    "brake": 0.0
}

# Key press tracking
keys_pressed = {
    "left": False,
    "right": False,
    "throttle": False,
    "brake": False
}

# Configuration
CONFIG = {
    "steering_deadzone": 10,  # degrees - ignore small movements
    "throttle_threshold": 0.05,  # 5% threshold
    "brake_threshold": 0.05,  # 5% threshold
    "steering_keys": ["left_arrow", "right_arrow"],  # or use ["a", "d"]
    "throttle_key": "w",
    "brake_key": "s"
}


def release_all_keys():
    """Release all control keys"""
    global keys_pressed
    
    if keys_pressed["left"]:
        keyboard.release(Key.left)
        keys_pressed["left"] = False
    
    if keys_pressed["right"]:
        keyboard.release(Key.right)
        keys_pressed["right"] = False
    
    if keys_pressed["throttle"]:
        keyboard.release(CONFIG["throttle_key"])
        keys_pressed["throttle"] = False
    
    if keys_pressed["brake"]:
        keyboard.release(CONFIG["brake_key"])
        keys_pressed["brake"] = False


def update_steering(steering_angle):
    """Update steering input"""
    global keys_pressed
    
    # Apply deadzone
    if abs(steering_angle) < CONFIG["steering_deadzone"]:
        if keys_pressed["left"] or keys_pressed["right"]:
            keyboard.release(Key.left)
            keyboard.release(Key.right)
            keys_pressed["left"] = False
            keys_pressed["right"] = False
        return
    
    # Steering left (negative angle)
    if steering_angle < -CONFIG["steering_deadzone"]:
        if not keys_pressed["left"]:
            keyboard.press(Key.left)
            keys_pressed["left"] = True
        if keys_pressed["right"]:
            keyboard.release(Key.right)
            keys_pressed["right"] = False
    
    # Steering right (positive angle)
    elif steering_angle > CONFIG["steering_deadzone"]:
        if not keys_pressed["right"]:
            keyboard.press(Key.right)
            keys_pressed["right"] = True
        if keys_pressed["left"]:
            keyboard.release(Key.left)
            keys_pressed["left"] = False
    
    # Center (release both)
    else:
        if keys_pressed["left"]:
            keyboard.release(Key.left)
            keys_pressed["left"] = False
        if keys_pressed["right"]:
            keyboard.release(Key.right)
            keys_pressed["right"] = False


def update_throttle(throttle_value):
    """Update throttle input"""
    global keys_pressed
    
    if throttle_value > CONFIG["throttle_threshold"]:
        if not keys_pressed["throttle"]:
            keyboard.press(CONFIG["throttle_key"])
            keys_pressed["throttle"] = True
    else:
        if keys_pressed["throttle"]:
            keyboard.release(CONFIG["throttle_key"])
            keys_pressed["throttle"] = False


def update_brake(brake_value):
    """Update brake input"""
    global keys_pressed
    
    if brake_value > CONFIG["brake_threshold"]:
        if not keys_pressed["brake"]:
            keyboard.press(CONFIG["brake_key"])
            keys_pressed["brake"] = True
    else:
        if keys_pressed["brake"]:
            keyboard.release(CONFIG["brake_key"])
            keys_pressed["brake"] = False


def update_controls(steering, throttle, brake):
    """Update all controls"""
    update_steering(steering)
    update_throttle(throttle)
    update_brake(brake)
    
    last_controls["steering"] = steering
    last_controls["throttle"] = throttle
    last_controls["brake"] = brake


async def handle_client(websocket, path):
    """Handle incoming WebSocket connections from the React app"""
    client_id = f"{websocket.remote_address[0]}:{websocket.remote_address[1]}"
    print(f"\n[+] Client connected: {client_id}")
    print("[*] ETS2/ATS must be running and in focus!")
    print("[*] Ready to receive control inputs...\n")
    
    try:
        async for message in websocket:
            try:
                # Parse incoming JSON
                data = json.loads(message)
                
                # Extract and validate control values
                steering = float(data.get('steering', 0))
                throttle = float(data.get('throttle', 0))
                brake = float(data.get('brake', 0))
                
                # Clamp values to valid ranges
                steering = max(-90, min(90, steering))
                throttle = max(0.0, min(1.0, throttle))
                brake = max(0.0, min(1.0, brake))
                
                # Update controls
                controls["steering"] = steering
                controls["throttle"] = throttle
                controls["brake"] = brake
                
                # Send to ETS2 via keyboard simulation
                update_controls(steering, throttle, brake)
                
                # Display the controls
                print(f"\r[{client_id}] Steering: {steering:7.2f}° | "
                      f"Throttle: {throttle:6.1%} | "
                      f"Brake: {brake:6.1%} | "
                      f"Keys: L:{keys_pressed['left']} R:{keys_pressed['right']} "
                      f"T:{keys_pressed['throttle']} B:{keys_pressed['brake']}", end="", flush=True)
                
            except (json.JSONDecodeError, ValueError) as e:
                print(f"\n[!] Invalid data received: {e}")
            except Exception as e:
                print(f"\n[!] Error processing message: {e}")
    
    except websockets.exceptions.ConnectionClosed:
        print(f"\n[-] Client disconnected: {client_id}")
        release_all_keys()
    except Exception as e:
        print(f"\n[!] Error with client {client_id}: {e}")
        release_all_keys()


async def main():
    """Start the WebSocket server"""
    print("\n" + "=" * 60)
    print(" ETS2 Controller WebSocket Server - Active Control Mode")
    print("=" * 60)
    print("\n[*] Configuration:")
    print(f"    - Steering Deadzone: {CONFIG['steering_deadzone']}°")
    print(f"    - Throttle Threshold: {CONFIG['throttle_threshold']*100:.1f}%")
    print(f"    - Brake Threshold: {CONFIG['brake_threshold']*100:.1f}%")
    print(f"    - Steering Keys: {CONFIG['steering_keys']}")
    print(f"    - Throttle Key: {CONFIG['throttle_key']}")
    print(f"    - Brake Key: {CONFIG['brake_key']}")
    
    print("\n[*] WebSocket server starting on ws://localhost:8000")
    print("[*] Waiting for connections from React app...\n")
    
    try:
        async with serve(handle_client, "localhost", 8000):
            await asyncio.Future()  # run forever
    except KeyboardInterrupt:
        print("\n[!] Server shutdown")
        release_all_keys()
    except Exception as e:
        print(f"\n[!] Server error: {e}")
        release_all_keys()


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n[!] Server stopped")
        release_all_keys()
