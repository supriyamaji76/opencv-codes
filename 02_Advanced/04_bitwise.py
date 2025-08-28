import cv2 as cv
import numpy as np

blank = np.zeros((500, 500), dtype='uint8')
cv.imshow('Blank', blank)

rectangle = cv.rectangle(blank.copy(), (30, 30), (370, 370), 255, -1)
circle = cv.circle(blank.copy(), (250, 250), 200, 255, -1)

cv.imshow('Rectangle', rectangle)
cv.imshow('Circle', circle)

# Bitwise AND: intersection of shapes
bitwise_and = cv.bitwise_and(rectangle, circle)
cv.imshow('Bitwise AND', bitwise_and)

# Bitwise OR: union of shapes
bitwise_or = cv.bitwise_or(rectangle, circle)
cv.imshow('Bitwise OR', bitwise_or)

# Bitwise XOR: shapes that are in either shape but not both
bitwise_xor = cv.bitwise_xor(rectangle, circle)
cv.imshow('Bitwise XOR', bitwise_xor)

# Bitwise NOT: inversion of shapes
bitwise_not_rectangle = cv.bitwise_not(rectangle)
bitwise_not_circle = cv.bitwise_not(circle)
cv.imshow('Bitwise NOT Rectangle', bitwise_not_rectangle)
cv.imshow('Bitwise NOT Circle', bitwise_not_circle)
cv.imshow('Bitwise NOT', cv.bitwise_not(blank))


cv.waitKey(0)
cv.destroyAllWindows()