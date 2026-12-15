import cv2

image = cv2.imread("Images/Median_Img.jpg")

h, w = image.shape[:2]

new_w = 500
New_h = 300


Scaled_image = cv2.resize(image, (New_h, new_w))

cv2.imshow("Original Image", image)
cv2.imshow("Scaled Image", Scaled_image)

cv2.waitKey(0)
cv2.destroyAllWindows()