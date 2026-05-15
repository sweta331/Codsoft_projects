import cv2

# Load Haar Cascade and verify it loaded correctly
cascade_path = cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
face_cascade = cv2.CascadeClassifier(cascade_path)

# Check if the file loaded successfully
if face_cascade.empty():
    print("ERROR: Could not load Haar Cascade file!")
    print(f"Tried to load from: {cascade_path}")
else:
    print("Haar Cascade loaded successfully!")

def detect_faces(image):
    # Check if frame is valid
    if image is None or image.size == 0:
        return image, 0

    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    faces = face_cascade.detectMultiScale(
        gray,
        scaleFactor=1.1,
        minNeighbors=5,
        minSize=(30, 30)
    )

    face_count = 0

    for (x, y, w, h) in faces:
        cv2.rectangle(image, (x, y), (x + w, y + h), (0, 255, 0), 2)
        cv2.putText(image, 'Face', (x, y - 10),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)
        face_count += 1

    return image, face_count