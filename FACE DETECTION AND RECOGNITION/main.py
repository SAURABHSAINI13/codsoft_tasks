import argparse
import cv2
import os
from face_models import FaceDetector, LBPHRecognizer, EmbeddingRecognizer

def draw_label(img, text, box, color):
    x, y, w, h = box
    cv2.rectangle(img, (x, y), (x + w, y + h), color, 2)
    
    # Draw label background
    font = cv2.FONT_HERSHEY_SIMPLEX
    scale = 0.6
    thickness = 2
    (text_w, text_h), baseline = cv2.getTextSize(text, font, scale, thickness)
    cv2.rectangle(img, (x, y - text_h - 10), (x + text_w + 6, y), color, -1)
    cv2.putText(img, text, (x + 3, y - 6), font, scale, (255, 255, 255), thickness)
    
    return img

def process_image(img_path, detector, recognizer, output_path):
    img = cv2.imread(img_path)
    if img is None:
        print(f"Could not read image: {img_path}")
        return

    if isinstance(recognizer, EmbeddingRecognizer):
        # Embedding recognizer does detection too
        results = recognizer.recognize(img)
        for name, box, dist in results:
            color = (0, 255, 0) if name != "Unknown" else (0, 0, 255)
            label = f"{name} ({dist:.2f})" if dist else name
            draw_label(img, label, box, color)
    else:
        # Use our detector for LBPH or no recognition
        faces = detector.detect(img)
        for (x, y, w, h) in faces:
            if recognizer:
                face_crop = img[y:y + h, x:x + w]
                name, dist = recognizer.predict(face_crop)
                color = (0, 255, 0) if name != "Unknown" else (0, 0, 255)
                label = f"{name} ({dist:.0f})"
            else:
                color = (0, 255, 0)
                label = "Face"
            draw_label(img, label, (x, y, w, h), color)

    cv2.imwrite(output_path, img)
    print(f"Saved result to {output_path}")

def process_video(source, detector, recognizer, show, output_path):
    if source == "webcam":
        cap = cv2.VideoCapture(0)
    else:
        cap = cv2.VideoCapture(source)

    if not cap.isOpened():
        print("Could not open video source")
        return

    writer = None
    if output_path:
        fps = cap.get(cv2.CAP_PROP_FPS) or 20
        w = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
        h = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
        fourcc = cv2.VideoWriter_fourcc(*'mp4v')
        writer = cv2.VideoWriter(output_path, fourcc, fps, (w, h))

    print("Processing video... Press 'q' to quit.")
    while True:
        ret, frame = cap.read()
        if not ret:
            break

        # Process frame
        if isinstance(recognizer, EmbeddingRecognizer):
            results = recognizer.recognize(frame)
            for name, box, dist in results:
                color = (0, 255, 0) if name != "Unknown" else (0, 0, 255)
                label = f"{name} ({dist:.2f})" if dist else name
                draw_label(frame, label, box, color)
        else:
            faces = detector.detect(frame)
            for (x, y, w, h) in faces:
                if recognizer:
                    face_crop = frame[y:y + h, x:x + w]
                    name, dist = recognizer.predict(face_crop)
                    color = (0, 255, 0) if name != "Unknown" else (0, 0, 255)
                    label = f"{name} ({dist:.0f})"
                else:
                    color = (0, 255, 0)
                    label = "Face"
                draw_label(frame, label, (x, y, w, h), color)

        # Write or show
        if writer:
            writer.write(frame)
        if show:
            cv2.imshow("Face Detection & Recognition", frame)
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break

    cap.release()
    if writer:
        writer.release()
    if show:
        cv2.destroyAllWindows()
    print("Done!")

def main():
    parser = argparse.ArgumentParser(description="Face Detection and Recognition")
    parser.add_argument("--source", required=True,
                        help="Path to image/video file, or 'webcam'")
    parser.add_argument("--detector", default="haar",
                        choices=["haar", "dnn"],
                        help="Face detection method (for LBPH or no recognition)")
    parser.add_argument("--recognizer", default=None,
                        choices=["lbph", "face_recognition", "arcface"],
                        help="Face recognition method")
    parser.add_argument("--output", default=None,
                        help="Path to save output image/video")
    parser.add_argument("--show", action="store_true",
                        help="Show live preview window")

    args = parser.parse_args()

    # Initialize detector and recognizer
    detector = None
    recognizer = None

    if not args.recognizer or args.recognizer == "lbph":
        detector = FaceDetector(method=args.detector)
        
    if args.recognizer:
        if args.recognizer == "lbph":
            if not os.path.exists("models/lbph_model.yml"):
                print("No LBPH model found! Run 'python train.py --type lbph' first.")
                return
            recognizer = LBPHRecognizer()
            recognizer.load()
        else:
            if not os.path.exists("models/embeddings.json"):
                print(f"No {args.recognizer} embeddings found! Run 'python train.py --type {args.recognizer}' first.")
                return
            recognizer = EmbeddingRecognizer(backend=args.recognizer)
            recognizer.load()

    # Check if source is image or video
    is_image = args.source != "webcam" and args.source.lower().endswith(('.jpg', '.jpeg', '.png', '.bmp'))
    
    if is_image:
        output = args.output or "output.jpg"
        process_image(args.source, detector, recognizer, output)
    else:
        process_video(args.source, detector, recognizer, args.show, args.output)

if __name__ == "__main__":
    main()
