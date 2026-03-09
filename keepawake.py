#!/usr/bin/env python3
"""
keepawake.py - Moves the cursor slightly every 5 seconds to prevent screen sleep.
Run it, then hit Ctrl+C to stop.
"""

import time
import math
try:
    import pyautogui
except ImportError:
    print("pyautogui not found. Installing...")
    import subprocess, sys
    subprocess.check_call([sys.executable, "-m", "pip", "install", "pyautogui"])
    import pyautogui

pyautogui.FAILSAFE = True  

INTERVAL = 5      
RADIUS   = 5      

def main():
    print("keepawake running — cursor will nudge every {}s.".format(INTERVAL))
    print("Press Ctrl+C (or move mouse to top-left corner) to stop.\n")

    step = 0
    try:
        while True:
            x, y = pyautogui.position()
            angle = (step % 4) * 90
            rad   = math.radians(angle)
            dx    = int(RADIUS * math.cos(rad))
            dy    = int(RADIUS * math.sin(rad))
            pyautogui.moveTo(x + dx, y + dy, duration=0.2)
            step += 1
            time.sleep(INTERVAL)
    except KeyboardInterrupt:
        print("\nkeepawake stopped.")

if __name__ == "__main__":
    main()
