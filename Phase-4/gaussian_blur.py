import cv2

image = cv2.imread("Phase-4/free-nature-images.jpg")

blurred = cv2.GaussianBlur(image, (3,3), 3)  # image, kernal size, sigma

cv2.imshow("Original", image)
cv2.imshow("Blurred", blurred)
cv2.waitKey(0)
cv2.destroyAllWindows