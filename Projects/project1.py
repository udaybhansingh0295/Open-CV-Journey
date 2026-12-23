import cv2

input_image = input("Give me the location of image: ")
image = cv2.imread(input_image)

if image is not None:
    print("Image is loaded successfully.")
    gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    try:
        choice=int(input("Enter 1 for show the image and enter 2 for save the image: "))
        if choice==1:
            cv2.imshow("file",gray_image)
            cv2.waitKey(0)
            cv2.destroyAllWindows()
        elif choice==2:
            output_filename=input("Enter the name of saving image(like: grayscale.png): ")
            success = cv2.imwrite(output_filename,gray_image)
            if success:
                print("image saved sucessfully")
            else:
                print("image not saved")
        else:
            print("Invalid option")
    except ValueError:
        print("Please enter a valid number!")
else:
    print("Image is not found")


