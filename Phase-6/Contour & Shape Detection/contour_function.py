import cv2

image = cv2.imread("Phase-6/Contour & Shape Detection/yellow-triangle-geometric-shape-vector_53876-175072.jpg")
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
_, thresh = cv2.threshold(gray, 198, 255, cv2.THRESH_BINARY)

#Find Contours

contours, heirarchy = cv2.findContours(thresh, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)

#Draw Contours
cv2.drawContours(image, contours, -1, (0,255,0), 3)  #image, contours, contours_index, color, thickness

cv2.imshow("Contours", image)
cv2.waitKey(0)
cv2.destroyAllWindows()