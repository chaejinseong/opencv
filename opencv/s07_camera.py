import cv2
import sys
import os

cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("카메라를 열 수 없습니다")
    sys.exit()

print("카메라 불러오기 완료했습니다")
print(f"가로사이즈; {int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))}")
print(f" 세로사이즈; {int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))}")
print(f" 프레임 수; {int(cap.get(cv2.CAP_PROP_FRAME_COUNT))}")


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