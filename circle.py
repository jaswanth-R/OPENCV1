import cv2
img = cv2.imread("image1.jpeg")

radius = 100
thickness = 10
color = (0, 0, 255)
pt1 = (100, 100)

if img is not None:
    print("Image Found")
    img = cv2.circle(img, pt1, radius, color, thickness)
    cv2.imshow("Circle", img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
    cv2.imwrite("circle.jpeg", img)
else:
    print("Error: Image not found.")