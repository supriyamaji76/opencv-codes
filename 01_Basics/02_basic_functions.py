import cv2 as cv

# 1. Read and view an image
img = cv.imread('../Resources/Photos/cat.jpg')
cv.imshow('Cat', img)

# 2. Convert the image to grayscale
gray = cv.cvtColor(img, cv.COLOR_BGR2GRAY)
cv.imshow('Gray Cat', gray)

# 3. Blur the image
blur = cv.GaussianBlur(img, (3, 3), cv.BORDER_DEFAULT)
cv.imshow('Blurred Cat', blur)

# 4. Edge detection using Canny
canny = cv.Canny(img, 125, 175)
cv.imshow('Canny Cat', canny)

# 5. Dilate: increases the white regions in the image
dilated = cv.dilate(canny, (7, 7), iterations=3)
cv.imshow('Dilated Cat', dilated)

# 6. Erode: reduces the white regions in the image
eroded = cv.erode(dilated, (7, 7), iterations=3)
cv.imshow('Eroded Cat', eroded)

# 7. Resize the image
resized = cv.resize(img, (500, 500), interpolation=cv.INTER_CUBIC)
cv.imshow('Resized Cat', resized)

# 8. Crop the image
cropped = img[50:200, 200:400]
cv.imshow('Cropped Cat', cropped)

cv.waitKey(0)
cv.destroyAllWindows()