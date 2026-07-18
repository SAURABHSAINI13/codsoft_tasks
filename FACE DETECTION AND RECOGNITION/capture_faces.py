import cv2
import os
import argparse
from face_models import FaceDetector


def main():
    # Parse command line arguments
    parser = argparse.ArgumentParser(description="Capture face images for dataset")
    parser.add_argument("--name", required=True, help="Name of person to capture")
    parser.add_argument("--num", type=int, default=40, help="Number of images to capture")
    args = parser.parse_args()

    # Create output directory
    output_dir = os.path.join("dataset", args.name)
    os.makedirs(output_dir, exist_ok=True)

    # Initialize face detector
    detector = FaceDetector(method="haar")

    # Open webcam
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("Error: Could not open webcam")
        return

    count = 0
    print(f"Capturing {args.num} images for {args.name}. Press 'q' to quit.")

    while count < args.num:
        # Read frame
        ret, frame = cap.read()
        if not ret:
            break

        # Detect faces
        faces = detector.detect(frame)

        # For each detected face
        for (x, y, w, h) in faces:
            # Draw rectangle on frame
            cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)

            # Save face crop
            face_crop = frame[y:y + h, x:x + w]
            if face_crop.size > 0:
                filename = os.path.join(output_dir, f"{args.name}_{count:03d}.jpg")
                cv2.imwrite(filename, face_crop)
                count += 1
                print(f"Captured {count}/{args.num}")

        # Show frame
        cv2.imshow("Capture Faces", frame)

        # Press q to quit
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    # Cleanup
    cap.release()
    cv2.destroyAllWindows()
    print(f"Done! Saved {count} images to {output_dir}")


if __name__ == "__main__":
    main()
