import cv2 as cv
import numpy as np

# 1. Create a blank image
img = np.zeros((500, 500, 3), dtype='uint8')
cv.imshow('Blank', img)

# 2. Paint the image a certain color
img[200:300, 100:400] = 0, 255, 0  # Green rectangle
cv.imshow('Green Rectangle', img)

# 3. Draw a rectangle
cv.rectangle(img, (100, 100), (400, 400), (0, 0, 255), thickness=2)  # Red rectangle
cv.imshow('Red Rectangle', img)

# 4. Draw a circle
cv.circle(img, (img.shape[1]//2, img.shape[0]//2), 200, (255, 0, 0), thickness=2)
cv.imshow('Blue Circle', img)

# 5. Draw a line
cv.line(img, (100, 100), (400, 400), (255, 255, 255), thickness=2)
cv.imshow('White Line', img)

# 6. Write text
cv.putText(img, 'Hello I am Supriya', (100, 100), cv.FONT_HERSHEY_SIMPLEX, 1.0, (200, 255, 100), 2)
cv.imshow('Text', img)


cv.waitKey(0)
cv.destroyAllWindows()