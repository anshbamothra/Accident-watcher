import cv2
import os

SIZE = 160   # smaller size → faster

def preprocess(src, dst):
    os.makedirs(dst, exist_ok=True)

    for root, _, files in os.walk(src):
        for img in files:
            path = os.path.join(root, img)
            image = cv2.imread(path)
            if image is None:
                continue

            image = cv2.resize(image, (SIZE, SIZE))
            cv2.imwrite(os.path.join(dst, img), image)

preprocess("../dataset/frames/accident", "../dataset/processed/accident")
preprocess("../dataset/frames/normal", "../dataset/processed/normal")

print("Preprocessing Completed")
