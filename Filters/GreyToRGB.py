import cv2
import numpy as np

image = cv2.imread("Images/GrayImg.webp", cv2.IMREAD_GRAYSCALE)

RGBimage = cv2.cvtColor(image, cv2.COLOR_GRAY2RGB)
RGBimage[:, :, 0] = 0
RGBimage[:, :, 2] = 0
RGBimage_Display = cv2.cvtColor(RGBimage, cv2.COLOR_RGB2BGR)

cv2.imshow("Original Image (8-bit)", image)
cv2.imshow("RGB Image (24-bit)", RGBimage_Display)
cv2.imwrite("Images/RGBimage.jpg", RGBimage_Display)


cv2.waitKey(0)
cv2.destroyAllWindows()