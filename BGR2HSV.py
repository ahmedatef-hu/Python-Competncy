import cv2
import numpy as np

image = cv2.imread("Images/RGBimage.jpg")

hsv_image = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)

saturation_chanal = hsv_image[:, :, 1]

multiplier = float(input("Enter the saturation multiplier (e.g., 1.5): "))
saturation_chanal = np.clip(saturation_chanal * multiplier, 0, 255)
hsv_image[:, :, 1] = saturation_chanal

modified_image = cv2.cvtColor(hsv_image, cv2.COLOR_HSV2BGR)

cv2.imshow("Original Image", image)
cv2.imshow("Modified Saturation Image", modified_image)

cv2.waitKey(0)
cv2.destroyAllWindows()