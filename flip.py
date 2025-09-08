import cv2

img = cv2.imread("image1.jpeg")

if img is None:
    print("Could not read the image.")
else:
    print("Image Found")
    flipped = cv2.flip(img, 1)
    cv2.imshow("Flipped image", flipped)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
    cv2.imwrite("flipped.jpeg", flipped)