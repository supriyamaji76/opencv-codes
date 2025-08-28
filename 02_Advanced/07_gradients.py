import cv2 as cv
import numpy as np


img = cv.imread('../Resources/Photos/park.jpg')
cv.imshow('Park', img)

gray = cv.cvtColor(img, cv.COLOR_BGR2GRAY)
cv.imshow('Gray', gray)

# Laplacian: It calculates the second derivative of the image. It highlights regions of rapid intensity change and is often used for edge detection.
lap = cv.Laplacian(gray, cv.CV_64F)
lap = np.uint8(np.absolute(lap))
cv.imshow('Laplacian', lap)

# Sobel: It calculates the first derivative of the image in both x and y directions. It is used to find edges in images.
sobel_x = cv.Sobel(gray, cv.CV_64F, 1, 0)
sobel_y = cv.Sobel(gray, cv.CV_64F, 0, 1)
sobel_x = np.uint8(np.absolute(sobel_x))
sobel_y = np.uint8(np.absolute(sobel_y))
sobel_combined = cv.bitwise_or(sobel_x, sobel_y)

cv.imshow('Sobel X', sobel_x)
cv.imshow('Sobel Y', sobel_y)

# Display the combined Sobel image
cv.imshow('Sobel Combined', sobel_combined)

canny = cv.Canny(gray, 125, 175)
cv.imshow('Canny Edges', canny)

cv.waitKey(0)
cv.destroyAllWindows()