import cv2
import sys
import os

# 0: 기본 카메라(웹캠) 장치 인덱스
# 1: 두 번째로 인식된 카메라 장치 
# 2: 두 번째로 인식된 카메라 장치 
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("카메라를 열 수 없습니다.")
    sys.exit()

# 카메라 정보 출력
w = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
h = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
frame_cnt = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
fps = cap.get(cv2.CAP_PROP_FPS)
print(f"가로: {w}, 세로: {h}, 총 프레임 수: {frame_cnt}, FPS: {fps}")

fourcc = cv2.VideoWriter_fourcc(*"DIVX")
out_path = "./videos/out/camera_out.avi"

os.makedirs(os.path.dirname(out_path), exist_ok=True)
out = cv2.VideoWriter(out_path, fourcc, fps, (w, h))

while True:
    ret, frame = cap.read()
    if not ret:
        break

    out.write(frame)
    cv2.imshow("frame", frame)

    if cv2.waitKey(10) == 27:
        break

cap.release()
cv2.destroyAllWindows()

print("카메라 저장 완료")