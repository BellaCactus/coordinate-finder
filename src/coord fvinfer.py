import pyautogui
import time

print("Mouse Coordinate Finder")
print("Move your mouse to the desired location.")
print("Press CTRL+C to quit.")

try:
    while True:
        # Get and display the current mouse coordinates
        x, y = pyautogui.position()
        position_str = f"X: {str(x).rjust(4)}  Y: {str(y).rjust(4)}"
        print(position_str, end='\r') # '\r' moves the cursor to the beginning of the line
        time.sleep(0.1)
except KeyboardInterrupt:
    print("\nDone.")
