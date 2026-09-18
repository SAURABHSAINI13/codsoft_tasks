import cv2
import json
import os

# -----------------------------
# Load trained face recognition model
# -----------------------------

recognizer = cv2.face.LBPHFaceRecognizer_create()

if not os.path.exists("model.yml"):
    print("ERROR: model.yml not found!")
    print("First run: python train.py")
    exit()

recognizer.read("model.yml")


# -----------------------------
# Load names
# -----------------------------

if not os.path.exists("names.json"):
    print("ERROR: names.json not found!")
    print("First run: python train.py")
    exit()

with open("names.json", "r") as file:
    names = json.load(file)


# -----------------------------
# Load Haar Cascade
# -----------------------------

cascade_file = "haarcascade_frontalface_default.xml"

if not os.path.exists(cascade_file):
    print("ERROR: Haar Cascade file not found!")
    print("Make sure haarcascade_frontalface_default.xml")
    print("is in the same folder as recognize.py")
    exit()

face_cascade = cv2.CascadeClassifier(cascade_file)

if face_cascade.empty():
    print("ERROR: Could not load Haar Cascade!")
    exit()


# -----------------------------
# Start webcam
# -----------------------------

camera = cv2.VideoCapture(0)

if not camera.isOpened():
    print("ERROR: Could not open webcam!")
    exit()

print("Face recognition started.")
print("Press Q to quit.")


# -----------------------------
# Face Recognition
# -----------------------------

while True:

    ret, frame = camera.read()

    if not ret:
        print("ERROR: Could not read camera.")
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    faces = face_cascade.detectMultiScale(
        gray,
        scaleFactor=1.1,
        minNeighbors=5,
        minSize=(50, 50)
    )

    for (x, y, w, h) in faces:

        face = gray[y:y+h, x:x+w]

        label, confidence = recognizer.predict(face)

        # Smaller confidence = better match
        if confidence < 80:

            name = names.get(str(label), "Unknown")

        else:

            name = "Unknown"

        # Draw rectangle
        cv2.rectangle(
            frame,
            (x, y),
            (x + w, y + h),
            (0, 255, 0),
            2
        )

        # Display name
        cv2.putText(
            frame,
            name,
            (x, y - 10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (0, 255, 0),
            2
        )

    cv2.imshow(
        "Face Recognition",
        frame
    )

    # Press Q to quit
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break


# -----------------------------
# Close everything
# -----------------------------

camera.release()
cv2.destroyAllWindows()