import cv2

# Open webcam (0 = default camera)
cap = cv2.VideoCapture(0)

# Get default resolution from webcam
frame_width = int(cap.get(3))
frame_height = int(cap.get(4))
size = (frame_width, frame_height)

# Define codec and create VideoWriter object
fourcc = cv2.VideoWriter_fourcc(*"XVID")
out = cv2.VideoWriter("webcam_output.avi", fourcc, 20.0, size)

try:
    while True:
        ret, frame = cap.read()
        if not ret:
            break

        # Write frame to video file
        out.write(frame)

except KeyboardInterrupt:
    # Stop when pressing CTRL + C
    print("Webcam recording stopped.")

finally:
    cap.release()
    out.release()
    cv2.destroyAllWindows()
