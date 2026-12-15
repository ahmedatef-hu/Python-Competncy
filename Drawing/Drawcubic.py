import cv2
import numpy as np

image = np.ones((500, 500, 3), dtype=np.uint8) * 255

cv2.rectangle(image, pt1=(100, 200),pt2=(200, 300), color=(0, 0, 255), thickness=2)
cv2.rectangle(image, pt1=(150, 250),pt2=(250, 350), color=(0, 255, 0), thickness=2)
cv2.line(image, pt1=(100, 200),pt2=(150, 250), color=(0, 0, 255), thickness=2)
cv2.line(image, pt1=(200, 300),pt2=(250, 350), color=(0, 0, 255), thickness=2)
cv2.line(image, pt1=(100, 300),pt2=(150, 350), color=(0, 255, 0), thickness=2)
cv2.line(image, pt1=(200, 200),pt2=(250, 250), color=(0, 255, 0), thickness=2)


cv2.imshow("Rectangle", image)

cv2.waitKey(0)
cv2.destroyAllWindows()