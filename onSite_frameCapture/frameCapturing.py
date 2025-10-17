import cv2
import os
import threading
import queue
from ultralytics import YOLO

RTSP_URL = "rtsp://1601mtr:!A2s3d4fZxcvbnm,@202.85.72.35:31554/Streaming/Channels/101"
DEST = "onSite_images/"
FRAME_SKIP = 5                  # Save every nth frame
SITE_NAME = "testing"

os.makedirs(DEST, exist_ok=True)

def frame_saver(frame_queue):
    while True:
        item = frame_queue.get()
        if item is None:
            break
        idx, frame = item
        filename = os.path.join(DEST, f"{SITE_NAME}_{idx}.jpg")
        while (os.path.exists(filename)):
            dupCnt = 1
            filename = os.path.join(DEST, f"{SITE_NAME}_{idx}_{dupCnt}.jpg")
        cv2.imwrite(filename, frame)
        frame_queue.task_done()

if __name__ == "__main__":
    frame_counter = 0
    frame_queue = queue.Queue()
    saver_thread = threading.Thread(target=frame_saver, args=(frame_queue,), daemon=True)
    saver_thread.start()

    cap = cv2.VideoCapture(RTSP_URL)
    if not cap.isOpened():
        print(f"Error: Could not open video stream at {RTSP_URL}")
        exit(1)

    original_width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    original_height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    display_width = 960
    display_height = int(original_height * (display_width / original_width))

    while True:
        ret, frame = cap.read()
        if not ret:
            print("[main] Error: Stream lost during processing.")
            break

        if frame_counter % FRAME_SKIP == 0:  # Process every nth frame
            frame_queue.put((frame_counter, frame.copy()))  # Use .copy() for thread safety

        # Resize only for display (not for saving)
        display_frame = cv2.resize(frame, (display_width, display_height))
        cv2.imshow('On-site Image Capturing', display_frame)

        frame_counter += 1

        # Break the loop on 'q' key press
        if cv2.waitKey(1) & 0xFF == ord('q'):
            # On quit ('q' pressed):
            frame_queue.put(None)  # Signal save thread to exit
            frame_queue.join()     # Wait for frames to save (optional, remove for immediate exit)
            cap.release()
            cv2.destroyAllWindows()
            break

    frame_queue.put(None)  # Signal saver thread to exit
    frame_queue.join()     # Wait for all frames to be saved
    cap.release()
    cv2.destroyAllWindows()
