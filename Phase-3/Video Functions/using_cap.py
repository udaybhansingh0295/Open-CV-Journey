import cv2

cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read() #ret(return)=true/false, frame = image

    if not ret:
        print("Could not read image.")
        break

    cv2.imshow("Webcam feed", frame)

    if cv2.waitKey(1) & 0xff == ord('q'): # 113 = 113
        print("Quiting.....")
        break

cap.release()
cv2.destroyAllWindows()