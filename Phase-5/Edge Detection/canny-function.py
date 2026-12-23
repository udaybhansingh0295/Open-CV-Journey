import cv2

image = cv2.imread("Phase-5/Edge Detection/pink-gerbera-flower-garden_1373-15.jpg", cv2.IMREAD_GRAYSCALE)

edges = cv2.Canny(image, 50, 150) #image, lower threshold, higher threshold

cv2.imshow("original image", image)
cv2.imshow("Edges", edges)

cv2.waitKey(0)
cv2.destroyAllWindows

