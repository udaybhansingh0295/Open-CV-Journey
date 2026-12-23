import cv2

image = cv2.imread(input("Give me the path of an image you wants to edit: "))

if image is None:
    print("Image could not loaded.")
    exit()
else:
    print("Image loaded successfully")

while True:

    print("\n------   IMAGE DRAWING MENU   ------")
    print("1. Draw Line")
    print("2. Draw Rectangle")
    print("3. Draw Circle")
    print("4. Add Text")
    print("5. Finish Drawing")

    choice = input("Choose your operation (1-5): ")

    #Draw Line
    if choice == "1":
        print("Enter the line codinates:")
        x1 = int(input("Starting x: "))
        y1 = int(input("Starting y: "))
        x2 = int(input("Ending x: "))
        y2 = int(input("Ending y: "))

        color = (255, 0, 0)
        thickness = int(input("Enter thickness: "))

        cv2.line(image, (x1,y1), (x2,y2), color, thickness)

        print("Line draw successfully.")

    #Draw Rectangle
    elif choice == "2":
        print("Enter the rectangle cordinates: ")
        x1 = int(input("Left up corner x: "))
        y1 = int(input("Left up corner y: "))
        x2 = int(input("right down corner x: "))
        y2 = int(input("right down corner y: "))

        color = (255, 0, 0)
        thickness = int(input("Enter thickness: "))

        cv2.rectangle(image, (x1,y1), (x2,y2), color, thickness)

        print("Rectangle draw successfully")

    #Draw Circle
    elif choice == "3":
        print("Enter the Circle cordinates: ")
        x1 = int(input("Center x1: "))
        y1 = int(input("Center y1: "))
        radius = int(input("Enter radius: "))

        color = (255, 0, 0)
        thickness = int(input("Enter thickness: "))

        cv2.circle(image, (x1,y1), radius, color, thickness)   

        print("Circle draw successfully")
        
    #Add Text
    elif choice == "4":
        print("Enter the text cordinates: ")
        x1 = int(input("Bottom left x1: "))
        y1 = int(input("Bottom left y1: "))
        text = input("Enter the Text: ")
        font = cv2.FONT_HERSHEY_SIMPLEX
        font_scale = float(input("Font scale: "))

        color = (255, 0, 0)
        thickness = int(input("Enter thickness: "))

        cv2.putText(image, text, (x1,y1), font, font_scale, color, thickness)

        print("Text add successfully")

    #Drawing complete
    elif choice == "5":
        print("Your Drawing Complete")

        break

    else:

        print("Invalid choice! Please select 1-5.")

# Final Output menu:

while True:

    print("\n------    FINAL OUTPUT MENU   ------")
    print("1. Show Image")
    print("2. Save Image")
    print("3. Show and Save Image")

    output_choice = input("Choose your operation (1-3): ")

    if output_choice == "1":
        cv2.imshow("Edited Image", image)
        cv2.waitKey(0)
        cv2.destroyAllWindows()

        break

    elif output_choice == "2":
        save_path = input("Enter output image name/path: ")

        success = cv2.imwrite(save_path, image)

        if success:
            print("Image saved successfully.")
        else:
            print("Image could not be saved.")

        break

    elif output_choice == "3":
        save_path = input("Enter output image name/path: ")

        success = cv2.imwrite(save_path, image)

        if success:
            print("Image saved successfully.")
        else:
            print("Image could not be saved.")

        cv2.imshow("Edited Image", image)
        cv2.waitKey(0)
        cv2.destroyAllWindows()

        break

    else:
        print("Invalid Choice.")