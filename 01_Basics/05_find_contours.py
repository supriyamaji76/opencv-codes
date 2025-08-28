import cv2 as cv
import numpy as np

img = cv.imread('../Resources/Photos/cat.jpg')
cv.imshow('Cat', img)

blank = np.zeros(img.shape, dtype='uint8') # Create a blank image with the same shape as the original image
cv.imshow('Blank', blank)

gray = cv.cvtColor(img, cv.COLOR_BGR2GRAY)
cv.imshow('Gray', gray)

blurred = cv.GaussianBlur(gray, (5, 5), cv.BORDER_DEFAULT)
cv.imshow('Blurred', blurred)

canny = cv.Canny(blurred, 125, 175)
cv.imshow('Canny', canny)

# ret, threshold = cv.threshold(gray, 125, 255, cv.THRESH_BINARY)
# cv.imshow('Threshold', threshold)

contours, hierarchies = cv.findContours(canny, cv.RETR_LIST, cv.CHAIN_APPROX_SIMPLE)
print(f'{len(contours)} contours found!')

cv.drawContours(blank, contours, -1, (0, 255, 0), thickness=1)  # -1 to draw all contours
cv.imshow('Contours Drawn', blank)


cv.waitKey(0)
cv.destroyAllWindows()
