import cv2 as cv
import numpy as np

# 1. Image Read
img = cv.imread('../Resources/Photos/lady.jpg')
cv.imshow('Lady', img)

resized_img = cv.resize(img, (300, 300))
h = np.hstack([resized_img, resized_img])
v = np.vstack([h, h])
cv.imshow('Stacked Image', v)

# 2. Reading a video
# capture = cv.VideoCapture('../Resources/Videos/dog.mp4')
# while True:
#     isTrue, frame = capture.read()
#     if not isTrue:
#         break  # Exit the loop if no frame is read

#     cv.imshow('Dog Video', frame)

#     if cv.waitKey(20) & 0xFF == ord('d'):  # Press 'd' to exit
#         break

# capture.release()

cv.waitKey(0)
cv.destroyAllWindows()
