import cv2
import os
import time

from config import *

# =========================
# SETUP DIRECTORY
# =========================
os.makedirs(SAVE_DIR, exist_ok=True)

# =========================
# INITIALIZE CAMERA
# =========================
cap = cv2.VideoCapture(0)

# =========================
# CAMERA CONFIGURATION
# =========================
cap.set(cv2.CAP_PROP_FRAME_WIDTH, FRAME_WIDTH)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, FRAME_HEIGHT)

cap.set(cv2.CAP_PROP_BRIGHTNESS, BRIGHTNESS)
cap.set(cv2.CAP_PROP_CONTRAST, CONTRAST)

# Optional camera parameters
cap.set(cv2.CAP_PROP_GAIN, ISO)
cap.set(cv2.CAP_PROP_EXPOSURE, SHUTTER_SPEED)

# =========================
# CHECK CAMERA
# =========================
if not cap.isOpened():

    print("ERROR: Cannot access camera")

    exit()

# =========================
# APPLICATION INFO
# =========================
print("===================================")
print(" IoT Camera Application")
print("===================================")
print("[c] Capture Single Image")
print("[SPACE] Burst Capture")
print("[q] Quit Application")
print("===================================")

burst_counter = 0

# =========================
# MAIN LOOP
# =========================
while True:

    ret, frame = cap.read()

    if not ret:

        print("ERROR: Failed to read frame")

        break

    # =========================
    # OVERLAY TEXT
    # =========================
    cv2.putText(
        frame,
        f"Resolution : {FRAME_WIDTH}x{FRAME_HEIGHT}",
        (20, 30),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        (0, 255, 0),
        2
    )

    cv2.putText(
        frame,
        "Press [c] Capture | Hold [SPACE] Burst | [q] Quit",
        (20, 65),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        (0, 255, 255),
        2
    )

    # =========================
    # SHOW LIVE PREVIEW
    # =========================
    cv2.imshow(WINDOW_NAME, frame)

    key = cv2.waitKey(1) & 0xFF

    # =========================
    # SINGLE CAPTURE
    # =========================
    if key == ord('c'):

        timestamp = time.strftime("%Y%m%d_%H%M%S")

        filename = os.path.join(
            SAVE_DIR,
            f"capture_{timestamp}.jpg"
        )

        cv2.imwrite(filename, frame)

        print(f"[INFO] Saved: {filename}")

    # =========================
    # BURST CAPTURE
    # HOLD SPACEBAR
    # =========================
    elif key == 32:

        timestamp = time.strftime("%Y%m%d_%H%M%S")

        filename = os.path.join(
            SAVE_DIR,
            f"burst_{timestamp}_{burst_counter}.jpg"
        )

        cv2.imwrite(filename, frame)

        print(f"[BURST] Saved: {filename}")

        burst_counter += 1

        time.sleep(BURST_INTERVAL)

    # =========================
    # QUIT APPLICATION
    # =========================
    elif key == ord('q'):

        print("[INFO] Closing application...")

        break

# =========================
# CLEANUP
# =========================
cap.release()

cv2.destroyAllWindows()

print("[INFO] Camera released successfully")