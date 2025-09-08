import cv2

color= (0, 0, 255)
pt1 = (100, 100)
pt2= (200, 200)
thickness = 5
img =cv2.imread("image1.jpeg")

if img is None:
    print("Image Not Found")
else:
    print("Image Found")
    cv2.line(img, pt1, pt2, color, thickness)
    cv2.imshow("Image", img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
    cv2.imwrite("line.jpeg", img)