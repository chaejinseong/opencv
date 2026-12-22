import cv2
import matplotlib.pyplot as plt


img_gray = cv2.imread("./images/car_m.jpg", cv2.IMREAD_GRAYSCALE)


img_color_bgr = cv2.imread("./images/cat_m.jpg", cv2.IMREAD_COLOR) #BGR
img_color_rgb = cv2.cvtColor(img_color_bgr, cv2.COLOR_BGR2RGB) #RGB

#맷플로립 그레이스케일
# plt.subplot(121)
# plt.axis("off")
# plt.imshow(img_gray, cmap="gray")
# plt.show()

# plt.subplot(122)
# plt.axis("off")
# plt.imshow(img_color_bgr)
# plt.show()

plt.subplot(122)
plt.axis("off")
plt.imshow(img_color_rgb)
plt.show()
