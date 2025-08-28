import cv2 as cv

def detect_faces(image_path):
    # Load the pre-trained Haar Cascade classifier for face detection
    face_cascade = cv.CascadeClassifier('haar_face.xml')

    # Read the image
    image = cv.imread(image_path)
    if image is None:
        print("Error: Could not read the image.")
        return

    # Convert the image to grayscale
    gray_image = cv.cvtColor(image, cv.COLOR_BGR2GRAY)

    # Detect faces in the image
    faces = face_cascade.detectMultiScale(gray_image, scaleFactor=1.1, minNeighbors=6, minSize=(30, 30))

    # Draw rectangles around detected faces
    for (x, y, w, h) in faces:
        cv.rectangle(image, (x, y), (x + w, y + h), (255, 0, 0), 2)

    # Display the output image with detected faces
    cv.imshow('Detected Faces', image)
    cv.waitKey(0)
    cv.destroyAllWindows()

detect_faces("../Resources/Photos/group 2.jpg")