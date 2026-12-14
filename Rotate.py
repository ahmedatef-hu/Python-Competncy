import cv2
import numpy as np

image = cv2.imread("Images/Median_Img.jpg")

rows, cols = image.shape[:2]

center = (rows/2, cols/2)
Angle = 50
scale = 1.0

RtotationMatrix = cv2.getRotationMatrix2D(center, Angle, scale)

Translated_image = cv2.warpAffine(image, RtotationMatrix, (cols, rows))

cv2.imshow("Original Image", image)
cv2.imshow("Rotated Image", Translated_image)

cv2.waitKey(0)
cv2.destroyAllWindows()