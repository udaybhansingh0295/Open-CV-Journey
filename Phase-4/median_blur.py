import cv2

image = cv2.imread("Phase-4/free-nature-images.jpg")

blurred = cv2.medianBlur(image, 11) #image, keranal_size

cv2.imshow("original", image)
cv2.imshow("clean image", blurred)

cv2.waitKey(0)
cv2.destroyAllWindows()