import cv2
from detector import detect_faces

def run_on_webcam():
    cap = cv2.VideoCapture(0)

    if not cap.isOpened():
        print("ERROR: Cannot open webcam.")
        return

    print("Camera started. Press Q to quit.")

    while True:
        ret, frame = cap.read()

        if not ret or frame is None:
            print("Warning: Could not read frame, retrying...")
            continue

        frame, count = detect_faces(frame)

        # Show face count on screen
        cv2.putText(frame, f'Faces: {count}', (10, 30),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

        cv2.imshow('Face Detection', frame)

        # Press Q to quit
        if cv2.waitKey(1) & 0xFF == ord('q'):
            print("Quitting...")
            break

    cap.release()
    cv2.destroyAllWindows()


def run_on_image(image_path):
    image = cv2.imread(image_path)

    if image is None:
        print(f"ERROR: Could not load image from '{image_path}'")
        return

    result, count = detect_faces(image)
    print(f"Total faces found: {count}")

    cv2.imshow('Face Detection - Image', result)
    cv2.imwrite('output_result.jpg', result)
    print("Result saved as output_result.jpg")
    cv2.waitKey(0)
    cv2.destroyAllWindows()


# --- Program Starts Here ---
if __name__ == '__main__':
    print("Choose mode:")
    print("1 - Webcam")
    print("2 - Image")
    choice = input("Enter 1 or 2: ")

    if choice == "1":
        run_on_webcam()
    elif choice == "2":
        path = input("Enter image path: ")
        run_on_image(path)
    else:
        print("Invalid choice. Please enter 1 or 2.")