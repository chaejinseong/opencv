import cv2
import numpy as np

# np.ones()
# np.zeros()

img1 = np.zeros((300, 500), dtype=np.uint8)
img2 = np.ones((220, 330), dtype=np.uint8) * 150
img3 = np.full((500, 500, 3), (255, 0, 0), dtype=np.uint8)


cv2.imshow("img1", img1)
cv2.imshow("img2", img2)
cv2.imshow("img3", img3)
cv2.waitKey(0)
