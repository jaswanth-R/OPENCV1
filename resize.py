import cv2

img = cv2.imread("image1.jpeg")

if img is None:
    print("Image Not Found")
else:
    print("Image Found")
    resized = cv2.resize(img, (img.shape[1]//2, img.shape[0]//2))
    cv2.imshow("Resized Image", resized)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
    cv2.imwrite("resized.jpeg", resized)