import cv2

img = cv2.imread("image1.jpeg")
center = (img.shape[1]//2, img.shape[0]//2)
Matrix = cv2.getRotationMatrix2D(center, 180, 1)
rotated = cv2.warpAffine(img, Matrix, (img.shape[1], img.shape[0]))
if img is None:
    print("Could not read the image.") 
else:
    print("Image Found")
    cv2.imshow("Rotated image", rotated)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
    cv2.imwrite("rotated.jpeg", rotated)