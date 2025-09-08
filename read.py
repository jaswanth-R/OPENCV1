import cv2

img = cv2.imread("image.jpeg", 1)

if img is None:
    print("Image Not Found")
else:
    print("Image Found")
    cv2.imshow("Output", img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()