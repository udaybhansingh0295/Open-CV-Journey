import cv2

image = cv2.imread("Phase-5/Edge Detection/free-nature-images.jpg", cv2.IMREAD_GRAYSCALE)

ret, thresh_img = cv2.threshold(image, 100, 255, cv2.THRESH_BINARY)

cv2.imshow("original image", image)
cv2.imshow("Thresholded image", thresh_img)

cv2.waitKey(0)
cv2.destroyAllWindows

