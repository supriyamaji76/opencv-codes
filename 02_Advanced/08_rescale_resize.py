import cv2 as cv

img = cv.imread("../Resources/Photos/cat.jpg")
cv.imshow("Cat", img)


# Rescale the frame
def rescaleFrame(frame, scale=0.75):
    width = int(frame.shape[1] * scale)
    height = int(frame.shape[0] * scale)
    dimensions = (width, height)
    return cv.resize(frame, dimensions, interpolation=cv.INTER_AREA)


def changeRes(width, height):
    capture.set(3, width)
    capture.set(4, height)


# Reading videos
capture = cv.VideoCapture("../Resources/Videos/dog.mp4")

if not capture.isOpened():
    print("Error: Could not open video file.")
    exit()

while True:
    isTrue, frame = capture.read()

    if not isTrue:
        print("Stream ended or frame read failed.")
        break

    frame_resized = rescaleFrame(frame, scale=0.2)

    cv.imshow("Video", frame_resized)

    if cv.waitKey(20) & 0xFF == ord("d"):
        break

capture.release()
cv.waitKey(0)
cv.destroyAllWindows()
