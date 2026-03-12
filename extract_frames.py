import cv2
import os

video_path = "XSgpMS9s9B8_01.mp4"
out_dir = os.path.join("my_test", "LQ", "seq01")
os.makedirs(out_dir, exist_ok=True)

cap = cv2.VideoCapture(video_path)
if not cap.isOpened():
    raise RuntimeError(f"Cannot open video: {video_path}")

idx = 1
while True:
    ret, frame = cap.read()
    if not ret:
        break
    out_path = os.path.join(out_dir, f"{idx:06d}.png")
    cv2.imwrite(out_path, frame)
    idx += 1

cap.release()
print(f"saved {idx-1} frames to {out_dir}")
