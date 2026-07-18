import argparse
from face_models import LBPHRecognizer, EmbeddingRecognizer

def main():
    parser = argparse.ArgumentParser(description="Train or register a face recognition model")
    parser.add_argument("--type", default="lbph",
                        choices=["lbph", "face_recognition", "arcface"],
                        help="Type of model to use")
    args = parser.parse_args()

    if args.type == "lbph":
        # Train LBPH model
        print("Training LBPH model...")
        recognizer = LBPHRecognizer()
        recognizer.train("dataset")
        
    else:
        # Register embeddings (face_recognition or ArcFace)
        print(f"Registering {args.type} embeddings...")
        recognizer = EmbeddingRecognizer(backend=args.type)
        recognizer.register("dataset")

if __name__ == "__main__":
    main()