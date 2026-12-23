import cv2

image = cv2.imread("Phase-1\python_image.png")

if image is None:
    print("Error: image is not found")

else:
    print("Image loaded successfully")