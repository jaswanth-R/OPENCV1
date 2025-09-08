import cv2

img = cv2.imread("image.jpeg")
if img is None:
    print("Image Not Found")
else:
    print("Image found")
    h, w, c = img.shape
    print("Height: ", h)
    print("Width: ", w)
    print("Channels: ", c)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
