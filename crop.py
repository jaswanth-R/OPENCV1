import cv2

img = cv2.imread("image1.jpeg")

if img is None:
    print("Could not read the image.")
else:
    cropped = img[100:400, 200:500]
    cv2.imshow("Original Image", img)
    cv2.imshow("Cropped", cropped)

    cv2.waitKey(0)
    cv2.destroyAllWindows()
    cv2.imwrite("cropped.jpeg", cropped)