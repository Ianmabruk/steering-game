"""
ETS2 Controller - Advanced Backend Example

This example shows how to integrate with various ETS2 control methods.

Choose one of the methods below based on your setup.
"""

import asyncio
import json
import websockets
from websockets.server import serve


# =============================================================================
# METHOD 1: Using pynput (Keyboard/Mouse Simulation)
# =============================================================================

# pip install pynput

from pynput.keyboard import Key, Controller as KeyboardController
from pynput import mouse

keyboard = KeyboardController()
mouse_controller = mouse.Controller()


async def handle_client_pynput(websocket, path):
    """
    Simulates keyboard input based on control values.
    Map steering/throttle/brake to game keys.
    """
    print(f"[+] Client connected: {websocket.remote_address}")
    
    try:
        async for message in websocket:
            data = json.loads(message)
            
            steering = data['steering']
            throttle = data['throttle']
            brake = data['brake']
            
            # Steering: Left (-90) / Right (+90)
            if steering < -45:
                keyboard.press(Key.left)
            elif steering > 45:
                keyboard.press(Key.right)
            else:
                keyboard.release(Key.left)
                keyboard.release(Key.right)
            
            # Throttle: W key
            if throttle > 0.1:
                keyboard.press('w')
            else:
                keyboard.release('w')
            
            # Brake: S key
            if brake > 0.1:
                keyboard.press('s')
            else:
                keyboard.release('s')
                
    except websockets.exceptions.ConnectionClosed:
        print(f"[-] Client disconnected")
        # Release all keys on disconnect
        keyboard.release('w')
        keyboard.release('s')
        keyboard.release(Key.left)
        keyboard.release(Key.right)


# =============================================================================
# METHOD 2: Using vJoy Virtual Joystick
# =============================================================================

# pip install pyvjoy

# Uncomment if using vJoy:
# from pyvjoy.constants import HID_USAGE_X, HID_USAGE_Y, HID_USAGE_Z
# from pyvjoy import vJoy
#
# try:
#     joystick = vJoy(1)  # Device 1
#     joystick.open()
# except Exception as e:
#     print(f"vJoy not available: {e}")
#     joystick = None


async def handle_client_vjoy(websocket, path):
    """
    Sends input to vJoy virtual joystick.
    Works with ETS2 joystick support.
    """
    print(f"[+] Client connected: {websocket.remote_address}")
    
    try:
        async for message in websocket:
            if not joystick:
                continue
                
            data = json.loads(message)
            
            steering = data['steering']
            throttle = data['throttle']
            brake = data['brake']
            
            # Map steering to X axis (-32768 to 32767)
            x_pos = int((steering / 90) * 32767)
            
            # Map throttle to Y axis
            y_pos = int(throttle * 32767)
            
            # Map brake to Z axis
            z_pos = int(brake * 32767)
            
            try:
                joystick.set_axis(HID_USAGE_X, x_pos)
                joystick.set_axis(HID_USAGE_Y, y_pos)
                joystick.set_axis(HID_USAGE_Z, z_pos)
            except Exception as e:
                print(f"Error setting axis: {e}")
                
    except websockets.exceptions.ConnectionClosed:
        print(f"[-] Client disconnected")


# =============================================================================
# METHOD 3: Using ETS2 Telemetry SDK (Most Accurate)
# =============================================================================

# This requires the ETS2 SDK - download from SCS Software
# Complex setup - requires compiled DLL and Python ctypes

class ETS2SDK:
    """Placeholder for ETS2 SDK integration"""
    
    def set_steering(self, angle):
        """
        Set steering angle
        angle: -90 to 90
        """
        pass
    
    def set_throttle(self, value):
        """
        Set throttle
        value: 0.0 to 1.0
        """
        pass
    
    def set_brake(self, value):
        """
        Set brake
        value: 0.0 to 1.0
        """
        pass


async def handle_client_sdk(websocket, path):
    """
    Sends commands directly to ETS2 SDK.
    Requires ETS2 SDK setup (complex).
    """
    sdk = ETS2SDK()
    print(f"[+] Client connected: {websocket.remote_address}")
    
    try:
        async for message in websocket:
            data = json.loads(message)
            
            sdk.set_steering(data['steering'])
            sdk.set_throttle(data['throttle'])
            sdk.set_brake(data['brake'])
            
    except websockets.exceptions.ConnectionClosed:
        print(f"[-] Client disconnected")


# =============================================================================
# METHOD 4: Using SimHub Integration
# =============================================================================

# SimHub runs locally and acts as middleware between your app and ETS2

import socket


async def handle_client_simhub(websocket, path):
    """
    Forward control data to SimHub for ETS2 integration.
    SimHub must be running on localhost:4242
    """
    simhub_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    
    try:
        simhub_socket.connect(('localhost', 4242))
        print(f"[+] Client connected and connected to SimHub")
    except:
        print(f"[-] Failed to connect to SimHub on localhost:4242")
        simhub_socket = None
    
    try:
        async for message in websocket:
            if not simhub_socket:
                continue
                
            data = json.loads(message)
            
            # Format for SimHub
            simhub_message = f"STEERING:{data['steering']},THROTTLE:{data['throttle']},BRAKE:{data['brake']}\n"
            
            try:
                simhub_socket.send(simhub_message.encode())
            except:
                print("[-] Lost connection to SimHub")
                simhub_socket = None
                
    except websockets.exceptions.ConnectionClosed:
        print(f"[-] Client disconnected")
    finally:
        if simhub_socket:
            simhub_socket.close()


# =============================================================================
# METHOD 5: Hybrid Approach with Advanced Features
# =============================================================================

class ETS2Controller:
    """Advanced controller with multiple input methods"""
    
    def __init__(self, method='keyboard'):
        self.method = method
        self.keyboard = KeyboardController()
        self.last_steering = 0
        self.last_throttle = 0
        self.last_brake = 0
    
    def update(self, steering, throttle, brake):
        """Update all controls"""
        if self.method == 'keyboard':
            self.update_keyboard(steering, throttle, brake)
        # Add other methods as needed
    
    def update_keyboard(self, steering, throttle, brake):
        """Advanced keyboard control with smoother input"""
        
        # Steering with dead zone
        dead_zone = 10  # degrees
        if abs(steering) < dead_zone:
            self.keyboard.release(Key.left)
            self.keyboard.release(Key.right)
        elif steering < -dead_zone:
            self.keyboard.press(Key.left)
            self.keyboard.release(Key.right)
        elif steering > dead_zone:
            self.keyboard.release(Key.left)
            self.keyboard.press(Key.right)
        
        self.last_steering = steering
        
        # Throttle threshold
        throttle_threshold = 0.05
        if throttle > throttle_threshold:
            self.keyboard.press('w')
        else:
            self.keyboard.release('w')
        
        # Brake threshold
        brake_threshold = 0.05
        if brake > brake_threshold:
            self.keyboard.press('s')
        else:
            self.keyboard.release('s')


async def handle_client_hybrid(websocket, path):
    """
    Advanced hybrid approach with filtering and dead zones
    """
    controller = ETS2Controller(method='keyboard')
    print(f"[+] Client connected: {websocket.remote_address}")
    
    try:
        async for message in websocket:
            data = json.loads(message)
            
            # Apply any filtering/smoothing if needed
            steering = data['steering']
            throttle = max(0.0, min(1.0, data['throttle']))  # Clamp values
            brake = max(0.0, min(1.0, data['brake']))
            
            # Update controller
            controller.update(steering, throttle, brake)
            
            # Optional: Log
            print(f"\rSteering: {steering:7.2f}° | Throttle: {throttle:5.1%} | Brake: {brake:5.1%}", end='')
                
    except websockets.exceptions.ConnectionClosed:
        print(f"\n[-] Client disconnected")
        # Release all keys
        controller.keyboard.release('w')
        controller.keyboard.release('s')
        controller.keyboard.release(Key.left)
        controller.keyboard.release(Key.right)


# =============================================================================
# Main Server
# =============================================================================

async def main():
    """Start server with chosen method"""
    
    print("ETS2 Controller WebSocket Server")
    print("=" * 50)
    print("\nAvailable methods:")
    print("1. Keyboard simulation (pynput) - Simple")
    print("2. vJoy virtual joystick - Better compatibility")
    print("3. ETS2 SDK - Most accurate (complex)")
    print("4. SimHub integration - Robust")
    print("5. Hybrid approach - Advanced")
    
    # Choose method here
    method = 1  # Change this to select method
    
    handler_map = {
        1: handle_client_pynput,
        2: handle_client_vjoy,
        3: handle_client_sdk,
        4: handle_client_simhub,
        5: handle_client_hybrid,
    }
    
    handler = handler_map.get(method, handle_client_hybrid)
    
    print(f"\n[*] Starting with method: {method}")
    print(f"[*] Listening on ws://localhost:8000\n")
    
    async with serve(handler, "localhost", 8000):
        await asyncio.Future()  # run forever


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n[!] Server shutdown")
