# /home/tcs/tcs-env/bin

import serial
import cv2
import time 
import os
import supabase_api
import uuid
from dotenv import load_dotenv

load_dotenv()  # Load environment variables from .env file

SERIAL_PORT = "/dev/serial0"
BAUD_RATE = 115200

# RTSP streams from two IP cameras (set in .env)
CAM1_RTSP: str = os.getenv("CAM1_RTSP")
CAM2_RTSP: str = os.getenv("CAM2_RTSP")

if not CAM1_RTSP or not CAM2_RTSP:
    print("RTSP streams for cameras are not set in environment variables.")
    exit()

# Directory to save local images
SAVE_DIR = "/home/tcs/violations"
os.makedirs(SAVE_DIR, exist_ok=True)

# Open UART connection
try:
    ser = serial.Serial(SERIAL_PORT, BAUD_RATE, timeout=1)
    print(f"[UART] Serial connection opened on {SERIAL_PORT}")
except serial.SerialException as e:
    print(f"[UART] Failed to open serial port: {e}")
    exit()

def capture_from_camera(rtsp_url, cam_id):
    """
    Reopens RTSP stream, captures image, saves locally, uploads to Supabase.
    """
    temp_cam = cv2.VideoCapture(rtsp_url)
    time.sleep(1)
    ret, frame = temp_cam.read()
    temp_cam.release()

    if not ret:
        print(f"[-] Failed to capture from Camera {cam_id}")
        return None

    timestamp = time.strftime("%Y%m%d-%H%M%S")
    filename = f"violation_cam{cam_id}_{timestamp}.jpg"
    full_path = os.path.join(SAVE_DIR, filename)

    # Optional: draw timestamp on image for debugging
    cv2.putText(frame, f"{timestamp}", (10, 30),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)

    cv2.imwrite(full_path, frame)
    print(f"[+] Captured from Camera {cam_id}: {full_path}")

    # Upload to Supabase
    return supabase_api.upload_to_supabase(full_path, cam_id, timestamp)

print("[*] System ready. Listening for ESP32 triggers...\n")

try:
    while True:
        if ser.in_waiting > 0:
            line = ser.readline().decode(errors="ignore").strip()
            print(f"[UART] Received: {line}")

            if line == "BEAM_BROKEN_CAM1":
                res1 = capture_from_camera(CAM1_RTSP, 1)
                if res1:
                    print(f"[+] Camera 1 upload response: {res1}")
                time.sleep(2)  # debounce

            elif line == "BEAM_BROKEN_CAM2":
                res2 = capture_from_camera(CAM2_RTSP, 2)
                if res2:
                    print(f"[+] Camera 2 upload response: {res2}")
                time.sleep(2)

        time.sleep(0.1)

except KeyboardInterrupt:
    print("\n[!] Interrupted by user.")

finally:
    ser.close()
    print("[*] Clean exit.")