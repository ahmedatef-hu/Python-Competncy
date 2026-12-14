import cv2
import numpy as np

image = cv2.imread("Images/Median_Img.jpg")

rows, cols = image.shape[:2]

t_x = 150
t_y = 50

TranslationMatrix = np.float32([[1, 0, t_x], [0, 1, t_y]])

Translated_image = cv2.warpAffine(image, TranslationMatrix, (cols, rows))

cv2.imshow("Original Image", image)
cv2.imshow("Translated Image", Translated_image)

cv2.waitKey(0)
cv2.destroyAllWindows()