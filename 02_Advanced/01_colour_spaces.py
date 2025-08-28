import cv2 as cv
import matplotlib.pyplot as plt

img = cv.imread('../Resources/Photos/park.jpg')
cv.imshow('Park', img)

# plt.imshow(img)
# plt.show()

# Convert to grayscale
gray = cv.cvtColor(img, cv.COLOR_BGR2GRAY)
cv.imshow('Gray', gray)

# Convert to HSV
hsv = cv.cvtColor(img, cv.COLOR_BGR2HSV)
cv.imshow('HSV', hsv)

# Convert to LAB
lab = cv.cvtColor(img, cv.COLOR_BGR2LAB)    # LAB color space: Luminance, A channel (green-red), B channel (blue-yellow)
cv.imshow('LAB', lab)

# Convert to RGB
rgb = cv.cvtColor(img, cv.COLOR_BGR2RGB)
plt.imshow(rgb)
plt.show()

# Convert to YUV
yuv = cv.cvtColor(img, cv.COLOR_BGR2YUV)
cv.imshow('YUV', yuv)

# Convert HSV back to BGR
hsv_bgr = cv.cvtColor(hsv, cv.COLOR_HSV2BGR)
cv.imshow('HSV to BGR', hsv_bgr)

cv.waitKey(0)
cv.destroyAllWindows()