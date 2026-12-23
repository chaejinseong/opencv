import cv2
import numpy as np
import matplotlib.pyplot as plt
import random

img = cv2.imread("./images/cat_m.jpg", cv2.IMREAD_GRAYSCALE)

if img is None:
    raise FileNotFoundError("이미지를 찾을 수 없습니다.")

_, binary = cv2.threshold(img, 127, 255, cv2.THRESH_BINARY)

contours, hierarchy = cv2.findContours(binary, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE)

dst = cv2.cvtColor(img, cv2.COLOR_OKLAB2BGR)
color = (random.randint(0, 255), random.randint(0,255), random.randint(0, 255))

print(color)

cv2.drawContours(dst, contours, -1, color, 3)
cv2.imshow("img", img)
cv2.imshow("dst", dst)
cv2.waitKey(0)
cv2.destroyAllWindows()