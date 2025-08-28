import cv2 as cv
import numpy as np
import os

image_list = os.listdir('../Resources/Photos/')

# Slide Show Function
def slide_show(images, delay=2000):
    for image in images:
        img = cv.imread(os.path.join('../Resources/Photos/', image))
        if img is not None:
            cv.imshow('Slide Show', img)
            if cv.waitKey(delay) & 0xFF == ord('q'):
                break
    cv.destroyAllWindows()
    
# Start the slide show
slide_show(image_list, delay=2000)
cv.waitKey(0)
cv.destroyAllWindows()
