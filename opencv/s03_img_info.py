import cv2 

img_gray = cv2.imread("./images/cat.jpg", cv2.IMREAD_GRAYSCALE)
print("img_gray type: ", type(img_gray))
print("img_gray shape: ", img_gray.shape)
print("img_gray dtype: ", img_gray.dtype)

img_color = cv2.imread("./images/cat.jpg", cv2.IMREAD_COLOR)
print("img_color type: ", type(img_color))
print("img_color shape: ", img_color.shape)
print("img_color dtype: ", img_color.dtype)


if len(img_color.shape) == 3:
    print("컬러 이미지")
elif len(img_color.shape) == 2:
    print("그레이 이미지")


# 너비, 높이
h, w = img_color.shape[:2]
print("이미지의 높이 px: ", h)
print("이미지의 너비 px: ", w)

img_color[:, :] = (255, 50, 120)
cv2.imshow("img_color", img_color)
cv2.waitKey(0)


