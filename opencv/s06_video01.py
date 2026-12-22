import cv2
import sys
import os

cap = cv2.VideoCapture("./video/cat.mp4")

if not cap.isOpened():
    print("동영상을 불러올 수 없습니다")
    sys.exit()

print("동영상 불러오기 완료했습니다")
print(f"동영상 가로사이즈; {int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))}")
print(f"동영상 세로사이즈; {int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))}")
print(f"동영상 프레임 수; {int(cap.get(cv2.CAP_PROP_FRAME_COUNT))}")


print(f"FPS: {cap.get(cv2.CAP_PROP_FPS)}")

while True:
    ret, frame = cap.read()
    if not ret:
        break

    cv2.imshow("frame", frame)

    if cv2.waitKey(10) == 27:
        break

cap.release()
cv2.destroyAllWindows()