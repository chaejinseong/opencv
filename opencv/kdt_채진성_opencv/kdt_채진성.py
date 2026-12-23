import cv2
import numpy as np
import matplotlib.pyplot as plt



img = cv2.imread("./images/person.jpg")

if img is None:
    raise FileNotFoundError("이미지를 찾을 수 없습니다.")


ksize = 99
sigma = 30
pts = []

def on_mouse(event, x, y, flags, params):
    if event == cv2.EVENT_LBUTTONDOWN and len(pts) < 4:
        pts.append([x, y])
        print(f"점 {len(pts)}: ({x}, {y})")

        cv2.circle(params, (x, y), 6, (0, 0, 255), -1)
        cv2.imshow("pick", params)


canvas = img.copy()
cv2.imshow("pick", canvas)
cv2.setMouseCallback("pick", on_mouse, canvas)
cv2.waitKey(0)
cv2.destroyAllWindows()

if len(pts) != 4:
    raise ValueError("점 4개를 클릭해야 합니다.")

h, w = img.shape[:2]
srcQuad = np.clip(pts, 0, [w - 1, h - 1]).astype(np.int32)

blurred = cv2.GaussianBlur(img, (ksize, ksize), sigma)

mask = np.zeros(img.shape[:2], dtype=np.uint8)
cv2.fillPoly(mask, [cv2.convexHull(srcQuad)], 255)

result = np.where(mask[:, :, None] == 255, blurred, img)
cv2.imwrite("./images/blurred_face.jpg", result)

img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
result_rgb = cv2.cvtColor(result, cv2.COLOR_BGR2RGB)

plt.figure(figsize=(10, 4))
plt.subplot(1, 2, 1)
plt.imshow(img_rgb)
plt.title("Original")
plt.axis("off")

plt.subplot(1, 2, 2)
plt.imshow(result_rgb)
plt.title("Blurred Face")
plt.axis("off")

plt.show()


#문항2 
# ksize는 섞는 범위를 말하고 키울경우 비식별화가 강해진다. 
# sigmaX는 먼 픽셀의 비중을 말하고 클수록 먼 픽셀도 많이 섞여서 더 흐려진다
# 따라서 둘을 함께 키워야 넓은 범위를 고르게 섞도록 할수있다. 
# 연산비용은 섞는 픽셀수로 정해지기 때문에 ksize를 키우면 늘어나고 sigmaX는 키워도 비슷하다
# 따라서 둘을 같이 키워야한다


# #문항3
# 문제점 : 인물의 위치가 변경될경우 다시 좌표지정해야하는 문제가 발생한다
# 해결 방안 : 이미지마다 얼굴탐지모델을 이용해 좌표를 새로 구한다
# 문제점  : 해상도 변경으로 인해 이미지가 절반으로 줄어들면 좌표가 그대로이기 때문에 엉뚱한 위치에 블러처리됨
# 해결 방안 : 좌표를 비율로 저장하고 현재 너비와 높이를 곱해서 사용한다.

