import cv2 as cv
import numpy as np

img = cv.imread('../Resources/Photos/cat.jpg')
cv.imshow('Cat', img)

# Average Blurring
average_blur = cv.blur(img, (7, 7)) # Average blurring is done by averaging the pixels in a kernel
cv.imshow('Average Blur', average_blur)

# Gaussian Blurring
gaussian_blur = cv.GaussianBlur(img, (7, 7), 0) # Gaussian blurring uses a Gaussian kernel
cv.imshow('Gaussian Blur', gaussian_blur)

# Median Blurring
median_blur = cv.medianBlur(img, 7) # Median blurring replaces each pixel with the median of the pixels in a kernel
cv.imshow('Median Blur', median_blur)

# Bilateral Blurring
bilateral_blur = cv.bilateralFilter(img, 15, 75, 75) # Bilateral blurring preserves edges while reducing noise
cv.imshow('Bilateral Blur', bilateral_blur)


cv.waitKey(0)
cv.destroyAllWindows()