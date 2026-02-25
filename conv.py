import cv2
import numpy as np

img = cv2.imread("images/Boy.png",0)

cv2.imshow("Custom Sobel", img)

# Define your own kernel
kernel = np.ones((10,10), np.float32)/100

filtered = cv2.filter2D(img, -1, kernel)

cv2.imshow(" Sobel", filtered)
cv2.waitKey(0)
cv2.destroyAllWindows()