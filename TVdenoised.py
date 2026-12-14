import cv2
from skimage.restoration import denoise_tv_chambolle

image = cv2.imread("Images/Median_Img.jpg")

lambda_reg = 0.5

tv_denoised_image = denoise_tv_chambolle(image, lambda_reg)

cv2.imshow("Original Image ", image)
cv2.imshow("TV Denoised Image", tv_denoised_image)


cv2.waitKey(0)
cv2.destroyAllWindows()