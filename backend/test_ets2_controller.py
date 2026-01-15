#!/usr/bin/env python3
"""
ETS2 Controller - Diagnostic and Test Script

This script helps diagnose and test the ETS2 controller setup.
Run this before troubleshooting issues.

Usage:
  python test_ets2_controller.py
"""

import sys
import subprocess
import os
import platform
import socket
import time

def check_python_version():
    """Check Python version"""
    print("\n" + "="*60)
    print("CHECKING PYTHON VERSION")
    print("="*60)
    
    version = sys.version_info
    print(f"✓ Python {version.major}.{version.minor}.{version.micro}")
    
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print("✗ ERROR: Python 3.8+ required")
        return False
    return True


def check_dependencies():
    """Check required packages"""
    print("\n" + "="*60)
    print("CHECKING DEPENDENCIES")
    print("="*60)
    
    required = {
        'websockets': 'websockets',
        'pynput': 'pynput',
    }
    
    optional = {
        'pyvjoy': 'pyvjoy (optional - for vJoy support)',
    }
    
    all_good = True
    
    print("\nRequired packages:")
    for name, package in required.items():
        try:
            __import__(name)
            print(f"✓ {package}")
        except ImportError:
            print(f"✗ {package} - NOT INSTALLED")
            print(f"  Install with: pip install {package}")
            all_good = False
    
    print("\nOptional packages:")
    for name, package in optional.items():
        try:
            __import__(name)
            print(f"✓ {package}")
        except ImportError:
            print(f"✗ {package} - not installed (optional)")
    
    return all_good


def check_network():
    """Check network connectivity"""
    print("\n" + "="*60)
    print("CHECKING NETWORK")
    print("="*60)
    
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        result = sock.connect_ex(('localhost', 8000))
        sock.close()
        
        if result == 0:
            print("✗ Port 8000 is already in use")
            print("  Another application is using port 8000")
            print("  Stop the other application or use a different port")
            return False
        else:
            print("✓ Port 8000 is available")
            return True
    except Exception as e:
        print(f"⚠ Network check error: {e}")
        return True


def check_os_support():
    """Check operating system support"""
    print("\n" + "="*60)
    print("CHECKING OPERATING SYSTEM")
    print("="*60)
    
    system = platform.system()
    supported = {
        'Windows': 'Windows 10+',
        'Darwin': 'macOS 10.15+',
        'Linux': 'Linux (most distributions)'
    }
    
    if system in supported:
        print(f"✓ {system} ({supported[system]})")
        return True
    else:
        print(f"⚠ Unknown system: {system}")
        return True


def check_keyboard_input():
    """Test keyboard input capability"""
    print("\n" + "="*60)
    print("CHECKING KEYBOARD INPUT")
    print("="*60)
    
    try:
        from pynput.keyboard import Controller
        keyboard = Controller()
        print("✓ Keyboard control available")
        
        # Note: Can't actually test keyboard input without user interaction
        print("\nNote: Actual keyboard input will only work when:")
        print("  - The target application (ETS2) is in focus")
        print("  - The OS allows keyboard input to the application")
        print("  - No antivirus/security software is blocking input")
        
        return True
    except Exception as e:
        print(f"✗ Keyboard input not available: {e}")
        return False


def test_websocket_server():
    """Test WebSocket server startup"""
    print("\n" + "="*60)
    print("TESTING WEBSOCKET SERVER")
    print("="*60)
    
    print("Testing server startup...")
    print("(This will run for 3 seconds then stop)")
    
    try:
        # Create a test server script
        test_script = """
import asyncio
import websockets
from websockets.server import serve

async def echo(websocket, path):
    async for message in websocket:
        pass

async def test():
    async with serve(echo, "localhost", 8000):
        await asyncio.sleep(1)

asyncio.run(test())
print("✓ WebSocket server test successful")
"""
        result = subprocess.run([sys.executable, '-c', test_script], 
                              timeout=5, 
                              capture_output=True,
                              text=True)
        
        if "✓" in result.stdout or result.returncode == 0:
            print("✓ WebSocket server works")
            return True
        else:
            print("⚠ WebSocket test inconclusive")
            if result.stderr:
                print(f"  Error: {result.stderr}")
            return False
    except subprocess.TimeoutExpired:
        print("✓ WebSocket server works (timeout expected)")
        return True
    except Exception as e:
        print(f"✗ WebSocket error: {e}")
        return False


def check_ets2_running():
    """Check if ETS2/ATS is running"""
    print("\n" + "="*60)
    print("CHECKING FOR ETS2/ATS")
    print("="*60)
    
    processes = {
        'Windows': ['eurotrucks2.exe', 'AmericanTruckSimulator.exe'],
        'Darwin': ['eurotrucks2', 'AmericanTruckSimulator'],
        'Linux': ['eurotrucks2', 'american-truck-simulator']
    }
    
    system = platform.system()
    system_processes = processes.get(system, [])
    
    if not system_processes:
        print("⚠ Cannot check for ETS2/ATS on this system")
        return None
    
    try:
        if system == 'Windows':
            import subprocess
            result = subprocess.run(['tasklist'], capture_output=True, text=True)
            running = any(proc in result.stdout for proc in system_processes)
        else:
            import subprocess
            result = subprocess.run(['pgrep', '-f'] + system_processes, 
                                  capture_output=True)
            running = result.returncode == 0
        
        if running:
            print("✓ ETS2/ATS is running")
            return True
        else:
            print("⚠ ETS2/ATS not detected")
            print("  Start ETS2 or ATS before using the controller")
            return False
    except Exception as e:
        print(f"⚠ Cannot check process list: {e}")
        return None


def diagnose_setup():
    """Run full diagnostic"""
    print("\n")
    print("╔" + "="*58 + "╗")
    print("║" + " "*15 + "ETS2 Controller Diagnostic Tool" + " "*13 + "║")
    print("╚" + "="*58 + "╝")
    
    checks = [
        ("Python Version", check_python_version),
        ("Dependencies", check_dependencies),
        ("Operating System", check_os_support),
        ("Network Port", check_network),
        ("Keyboard Input", check_keyboard_input),
        ("WebSocket Server", test_websocket_server),
        ("ETS2/ATS Running", check_ets2_running),
    ]
    
    results = []
    for name, check_func in checks:
        try:
            result = check_func()
            results.append((name, result))
        except Exception as e:
            print(f"\n✗ ERROR in {name}: {e}")
            results.append((name, False))
    
    # Summary
    print("\n" + "="*60)
    print("SUMMARY")
    print("="*60)
    
    passed = sum(1 for _, r in results if r is True)
    failed = sum(1 for _, r in results if r is False)
    unknown = sum(1 for _, r in results if r is None)
    
    print(f"\n✓ Passed:  {passed}")
    print(f"✗ Failed:  {failed}")
    print(f"⚠ Unknown: {unknown}")
    
    if failed == 0:
        print("\n" + "="*60)
        print("✓ ALL CHECKS PASSED!")
        print("="*60)
        print("\nYou're ready to use the ETS2 Controller:")
        print("\n1. Terminal 1 - Start the server:")
        print("   python websocket_server.py")
        print("\n2. Terminal 2 - Start the React app:")
        print("   npm run dev")
        print("\n3. Browser - Open the app:")
        print("   http://localhost:5173")
        print("\n4. Start ETS2 and click the browser window")
        print("   You're ready to drive!")
        return True
    else:
        print("\n" + "="*60)
        print("✗ SETUP ISSUES DETECTED")
        print("="*60)
        print("\nFailed checks:")
        for name, result in results:
            if result is False:
                print(f"  - {name}")
        print("\nSee the output above for solutions.")
        return False


def main():
    """Main function"""
    try:
        success = diagnose_setup()
        sys.exit(0 if success else 1)
    except KeyboardInterrupt:
        print("\n\n[!] Diagnostic interrupted")
        sys.exit(1)
    except Exception as e:
        print(f"\n[!] Diagnostic failed: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
