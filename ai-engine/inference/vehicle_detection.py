from ultralytics import YOLO
import cv2
import os

model = YOLO("yolov8n.pt")

VIDEO_DIR = "../dataset/videos/normal"

videos = [v for v in os.listdir(VIDEO_DIR) if v.endswith(".mp4")]

if len(videos) == 0:
    print("No videos found in folder.")
    exit()

video_path = os.path.join(VIDEO_DIR, videos[0])
print("Using video:", video_path)

cap = cv2.VideoCapture(video_path)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    results = model(frame, conf=0.4)
    annotated = results[0].plot()

    cv2.imshow("Vehicle Detection", annotated)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
