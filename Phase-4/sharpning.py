import cv2
import numpy as np

image = cv2.imread("Phase-4/228b5eb296700011a0dcfcce284a2682.jpg")

sharpen_kernal = np.array([
    [0, -1, 0],
    [-1, 5, -1],
    [0, -1, 0]
])

sharpened = cv2.filter2D(image, -1, sharpen_kernal)  #image, depth, kernal

cv2.imshow("original", image)
cv2.imshow("sharper image", sharpened)

cv2.waitKey(0)
cv2.destroyAllWindows()