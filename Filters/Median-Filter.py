import cv2

image = cv2.imread('Images/Median_Img.jpg')

denoised_image = cv2.medianBlur(image, ksize=7)

cv2.imshow("Original Image", image)
cv2.imshow("Denoised Image", denoised_image)
cv2.imwrite("Images/denoised_image.jpg", denoised_image)

cv2.waitKey(0)
cv2.destroyAllWindows()