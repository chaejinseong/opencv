import cv2
import numpy as np

img = np.full((500, 500, 3), 255, np.uint8)
# cv2.line(img, (100,100), (200, 200), (0, 255, 0), 3)




# cv2.rectangle(img, (100, 100, 200, 200), (255, 0, 0), 1)
# cv2.rectangle(img, (100, 100, 200, 200), (255, 0, 0), -1)
cv2.rectangle(img, (100, 100, 200, 200), (255, 0, 0), 1, 3)


cv2.circle(img, (250, 250), 50, (0, 0, 255), 2)

cv2.putText(img, "Dangerous Diagonal", (30 ,200), cv2.FONT_HERSHEY_PLAIN, 1, cv2.LINE_4)


cv2.imshow("img", img)
cv2.waitKey(0)

