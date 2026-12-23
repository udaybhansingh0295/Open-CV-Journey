import cv2

image = cv2.imread("Phase-3/Image drawing function/python_image.png")

if image is None:
    print("Oops! Your image is not working.")

else:
    print("Image loaded successfully.")

    center = (250,100)
    radius = 100
    color = (0, 0, 255)
    thickness = -1

    cv2.circle(image, center, radius, color, thickness)

    cv2.imshow("Drawing circle", image)

    cv2.waitKey(0)
    cv2.destroyAllWindows
