# 점 1: (195, 148)
# 점 2: (383, 179)
# 점 3: (324, 349)
# 점 4: (121, 309)

# srcQuad =  [[195, 148], [383, 179], [324, 349], [121, 309]

import cv2
import numpy as np

img = cv2.imread("./images/card_m.jpg")
if img is None:
    raise FileNotFoundError("파일을 찾을 수 없습니다")

w, h = 400, 500

srcQuad = np.array([

    [195, 148],
    [383, 179],
    [324, 349],
    [121, 309],

], dtype=np.float32)

dstQuad = np.array([
    [0, 0],
    [w, 0],
    [w, h],
    [0, h],
], dtype=np.float32)

pers = cv2.getPerspectiveTransform(srcQuad, dstQuad)
dst = cv2.warpPerspective(img, pers, (w,h))
cv2.imshow("img", img)
cv2.imshow("dst", dst)
cv2.waitKey(0)
cv2.destroyAllWindows()