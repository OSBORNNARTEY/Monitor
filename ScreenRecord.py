import cv2
import numpy as np
import pyautogui

# Set screen resolution (you can also use pyautogui.size() for auto-detect)
screen_size = (1920, 1080)

# Define video codec and output file
fourcc = cv2.VideoWriter_fourcc(*"XVID")
out = cv2.VideoWriter("output.avi", fourcc, 20.0, screen_size)

try:
    while True:
        # Take screenshot
        img = pyautogui.screenshot()
        frame = np.array(img)

        # Convert RGB to BGR (correct format for OpenCV)
        frame = cv2.cvtColor(frame, cv2.COLOR_RGB2BGR)

        # Write the frame to file
        out.write(frame)

except KeyboardInterrupt:
    # Stop recording when you press CTRL + C
    print("Recording stopped.")

finally:
    out.release()
    cv2.destroyAllWindows()
