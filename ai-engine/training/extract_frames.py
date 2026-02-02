import cv2
import os

def extract(video, out, skip=12):
    cap = cv2.VideoCapture(video)
    os.makedirs(out, exist_ok=True)

    count = 0
    saved = 0

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        if count % skip == 0:
            cv2.imwrite(os.path.join(out, f"{saved}.jpg"), frame)
            saved += 1

        count += 1

    cap.release()


def batch():
    base_video = "../dataset/videos"
    base_frames = "../dataset/frames"

    for label in ["accident", "normal"]:
        vdir = os.path.join(base_video, label)
        fdir = os.path.join(base_frames, label)

        os.makedirs(vdir, exist_ok=True)
        os.makedirs(fdir, exist_ok=True)

        for vid in os.listdir(vdir):
            if vid.endswith(".mp4"):
                extract(os.path.join(vdir, vid),
                        os.path.join(fdir, vid.split(".")[0]))

batch()
print("Frame Extraction Completed")
