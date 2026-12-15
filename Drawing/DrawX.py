import cv2
import numpy as np

image = np.ones((500, 500, 3), dtype=np.uint8) * 255

cv2.line(image, pt1=(20, 50), pt2=(300, 250), color=(0, 255, 0), thickness=5)
cv2.line(image, pt1=(300, 50), pt2=(20, 250), color=(0, 0, 255), thickness=5)

cv2.imshow("X", image)
cv2.waitKey(0)
cv2.destroyAllWindows()
