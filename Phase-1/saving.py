import cv2

image = cv2.imread("Phase-1\python_image.png")

if image is not None:
    success = cv2.imwrite("ountput_python.png", image)
    if success:
        print("Image is saved successfull.")
    else:
        print("Failed to save an image.")
else:
    print("Error: could not load image")