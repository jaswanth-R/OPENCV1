import cv2

img = cv2.imread("image1.jpeg")
pt1 = (100, 100)
pt2 = (300, 300)
thickness = 10
color = (255, 0, 0)
if img is not None:
    img = cv2.rectangle(img, pt1, pt2, color, thickness)
    cv2.imshow("Rectangle", img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
    cv2.imwrite("rectangle.jpeg", img)
else:
    print("Error: Image not found.")