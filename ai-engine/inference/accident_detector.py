from ultralytics import YOLO
import cv2
import os
import numpy as np

model = YOLO("yolov8n.pt")

VIDEO_DIR = "../dataset/videos/accident"
videos = [v for v in os.listdir(VIDEO_DIR) if v.endswith(".mp4")]

if not videos:
    print("No accident videos found")
    exit()

video_path = os.path.join(VIDEO_DIR, videos[0])
print("Using:", video_path)

cap = cv2.VideoCapture(video_path)

prev_gray = None

while True:
    ret, frame = cap.read()
    if not ret:
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    motion_value = 0

    if prev_gray is not None:
        diff = cv2.absdiff(prev_gray, gray)
        motion_value = np.mean(diff)

        # accident trigger
        if motion_value > 20:
            cv2.putText(frame,
                        "ACCIDENT DETECTED",
                        (50, 60),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        1,
                        (0, 0, 255),
                        3)

    prev_gray = gray

    # show motion score
    cv2.putText(frame,
                f"Motion: {motion_value:.2f}",
                (50, 100),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (0, 255, 0),
                2)

    results = model(frame, conf=0.4)
    annotated = results[0].plot()

    cv2.imshow("Accident Detection", annotated)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
