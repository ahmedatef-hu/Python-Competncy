import cv2
import numpy as np

image = np.ones((500, 500, 3), dtype=np.uint8) * 255

cv2.circle(image, center=(150, 150), radius= 50, color=(0, 0, 155), thickness=5)

cv2.imshow("Circle", image)

cv2.waitKey(0)
cv2.destroyAllWindows()