import cv2
import sys
import os

cap = cv2.VideoCapture("./video/cat.mp4")

if not cap.isOpened():
    print("동영상을 불러올 수 없습니다")
    sys.exit()

frame_idx = 0

while True:
    ret, frame = cap.read()

    if not ret:
        break

    frame_idx += 1

    cv2.putText(
        frame,
        "River cat",
        (30, 30),
        cv2.FONT_HERSHEY_DUPLEX,
        1, 
        (255, 255, 255)
    )

    info_text = f"Frame: {frame_idx}"
    print(info_text)

    cv2.imshow("frame", frame)

    if cv2.waitKey(10) ==27:
        break

cap.release()
cv2.destroyAllWindows()
