import cv2

image = cv2.imread("Phase-2\python_image.png")

if image is None:
    print("Image not found.")
else:
    print("Image is loaded")

    resized = cv2.resize(image, (300, 300))  #(width, height)
    cv2.imshow("Original image", image)
    cv2.imshow("Resized image", resized)

    success = cv2.imwrite("resized_output.png", resized)

    if success:
        print("Image saved successfully!")
    else:
        print("Image could not be saved!")

    cv2.waitKey()
    cv2.destroyAllWindows