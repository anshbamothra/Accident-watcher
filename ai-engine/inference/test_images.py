from ultralytics import YOLO

model = YOLO("yolov8n.pt")

# Detect vehicles in processed accident images
model("../dataset/processed/accident", save=True, conf=0.4)

print("Detection complete. Results saved.")
