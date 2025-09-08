import cv2

img = cv2.imread("image.jpeg", 0)
if img is None:
    print("Image Not Found")
else:
    print("Image Found")
    cv2.imshow("Grayscale Image", img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
    cv2.imwrite("grayscale_image.jpeg", img)