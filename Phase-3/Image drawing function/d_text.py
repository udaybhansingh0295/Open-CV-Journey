import cv2

image = cv2.imread("Phase-3/Image drawing function/python_image.png")

if image is None:
    print("Oops! Your image is not working.")

else:
    print("Image loaded successfully.")

    text = ("Hello Python Programmers")
    org =(50,300)
    font = cv2.FONT_HERSHEY_SIMPLEX
    fontscale = 1.2
    color = (0, 0, 255)
    thickness = 1

    cv2.putText(image, text, org, font, fontscale, color, thickness)
    cv2.imshow("Adding text over image", image)

    cv2.waitKey(0)
    cv2.destroyAllWindows
