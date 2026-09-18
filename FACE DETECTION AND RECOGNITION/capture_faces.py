import cv2
import os

name = input("Enter person's name: ")

folder = os.path.join("dataset", name)
os.makedirs(folder, exist_ok=True)

# Load Haar Cascade from project folder
face_cascade = cv2.CascadeClassifier(
    "haarcascade_frontalface_default.xml"
)

if face_cascade.empty():
    print("ERROR: Haar Cascade file not found!")
    exit()

camera = cv2.VideoCapture(0)

count = 0

print("Look at the camera...")
print("Press q to stop.")

while count < 30:

    ret, frame = camera.read()

    if not ret:
        print("ERROR: Could not open camera.")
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

        cv2.imwrite(
            os.path.join(folder, f"{count}.jpg"),
            face
        )

        count += 1

        cv2.rectangle(
            frame,
            (x, y),
            (x+w, y+h),
            (0, 255, 0),
            2
        )

        cv2.putText(
            frame,
            f"Images: {count}/30",
            (10, 30),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (0, 255, 0),
            2
        )

    cv2.imshow("Capture Faces", frame)

    if cv2.waitKey(100) & 0xFF == ord("q"):
        break

camera.release()
cv2.destroyAllWindows()

print("Face images saved successfully!")