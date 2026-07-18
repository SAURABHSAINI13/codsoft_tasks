import os
import cv2
import numpy as np
import json
import urllib.request

# --- Haar/DNN Face Detector ---
class FaceDetector:
    def __init__(self, method="haar"):
        self.method = method.lower()
        
        if self.method == "haar":
            # Load Haar cascade from OpenCV
            cascade_path = os.path.join(cv2.data.haarcascades, "haarcascade_frontalface_default.xml")
            self.cascade = cv2.CascadeClassifier(cascade_path)
            if self.cascade.empty():
                raise RuntimeError("Could not load Haar cascade")
                
        elif self.method == "dnn":
            # Download and load DNN model if needed
            self._download_dnn_model()
            proto_path = "models/deploy.prototxt"
            model_path = "models/res10_300x300_ssd_iter_140000.caffemodel"
            self.net = cv2.dnn.readNetFromCaffe(proto_path, model_path)
            
        else:
            raise ValueError("Use 'haar' or 'dnn' for detection method")

    def _download_dnn_model(self):
        os.makedirs("models", exist_ok=True)
        proto_url = "https://raw.githubusercontent.com/opencv/opencv/master/samples/dnn/face_detector/deploy.prototxt"
        model_url = "https://raw.githubusercontent.com/opencv/opencv_3rdparty/dnn_samples_face_detector_20170830/res10_300x300_ssd_iter_140000.caffemodel"
        
        if not os.path.exists("models/deploy.prototxt"):
            print("Downloading DNN prototxt...")
            urllib.request.urlretrieve(proto_url, "models/deploy.prototxt")
        if not os.path.exists("models/res10_300x300_ssd_iter_140000.caffemodel"):
            print("Downloading DNN model...")
            urllib.request.urlretrieve(model_url, "models/res10_300x300_ssd_iter_140000.caffemodel")

    def detect(self, img):
        # Detect faces and return list of (x, y, width, height)
        if self.method == "haar":
            gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            gray = cv2.equalizeHist(gray)
            faces = self.cascade.detectMultiScale(gray, 1.1, 5, minSize=(40,40))
            return list(faces)
            
        elif self.method == "dnn":
            h, w = img.shape[:2]
            blob = cv2.dnn.blobFromImage(cv2.resize(img, (300,300)), 1.0, (300,300), (104.0,177.0,123.0))
            self.net.setInput(blob)
            detections = self.net.forward()
            
            boxes = []
            for i in range(detections.shape[2]):
                confidence = detections[0,0,i,2]
                if confidence > 0.6:
                    box = detections[0,0,i,3:7] * np.array([w,h,w,h])
                    x1,y1,x2,y2 = box.astype(int)
                    x1,y1 = max(0,x1), max(0,y1)
                    x2,y2 = min(w-1,x2), min(h-1,y2)
                    boxes.append((x1, y1, x2-x1, y2-y1))
            return boxes


# --- LBPH Face Recognizer (Simple ML) ---
class LBPHRecognizer:
    def __init__(self):
        self.model = cv2.face.LBPHFaceRecognizer_create()
        self.label_to_name = {}

    def _preprocess(self, img):
        # Convert to grayscale and resize for training/prediction
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        return cv2.resize(gray, (200,200))

    def train(self, dataset_dir):
        faces = []
        labels = []
        current_label = 0
        
        # Iterate over each person's folder
        for person_name in os.listdir(dataset_dir):
            person_folder = os.path.join(dataset_dir, person_name)
            if not os.path.isdir(person_folder):
                continue
                
            self.label_to_name[current_label] = person_name
            
            # Iterate over each image of the person
            for img_name in os.listdir(person_folder):
                img_path = os.path.join(person_folder, img_name)
                img = cv2.imread(img_path)
                if img is not None:
                    faces.append(self._preprocess(img))
                    labels.append(current_label)
            
            current_label += 1

        # Train and save model
        self.model.train(faces, np.array(labels))
        os.makedirs("models", exist_ok=True)
        self.model.save("models/lbph_model.yml")
        with open("models/labels.json", "w") as f:
            json.dump(self.label_to_name, f)

        print(f"Trained LBPH model on {len(faces)} images of {len(self.label_to_name)} people")

    def load(self):
        self.model.read("models/lbph_model.yml")
        with open("models/labels.json", "r") as f:
            self.label_to_name = json.load(f)
            # Convert keys back to integers
            self.label_to_name = {int(k): v for k, v in self.label_to_name.items()}

    def predict(self, face_img):
        # Return (name, confidence)
        processed = self._preprocess(face_img)
        label, distance = self.model.predict(processed)
        
        if distance < 80 and label in self.label_to_name:
            return (self.label_to_name[label], distance)
        else:
            return ("Unknown", distance)


# --- Embedding Recognizer (Siamese-like or ArcFace) ---
class EmbeddingRecognizer:
    def __init__(self, backend="face_recognition"):
        self.backend = backend.lower()
        self.known_encodings = []
        self.known_names = []
        self.threshold = 0.6  # Adjust based on backend
        
        if self.backend == "face_recognition":
            try:
                import face_recognition
                self.fr = face_recognition
            except ImportError:
                raise ImportError("Install face_recognition: pip install face_recognition")
                
        elif self.backend == "arcface":
            try:
                import insightface
                from insightface.app import FaceAnalysis
                self.arcface = FaceAnalysis(providers=['CPUExecutionProvider'])
                self.arcface.prepare(ctx_id=0, det_size=(640, 640))
            except ImportError:
                raise ImportError("Install insightface: pip install insightface onnxruntime")
                
        else:
            raise ValueError("Use 'face_recognition' or 'arcface' for embedding backend")

    def register(self, dataset_dir):
        self.known_encodings = []
        self.known_names = []
        
        for person_name in os.listdir(dataset_dir):
            person_folder = os.path.join(dataset_dir, person_name)
            if not os.path.isdir(person_folder):
                continue
                
            for img_name in os.listdir(person_folder):
                img_path = os.path.join(person_folder, img_name)
                
                if self.backend == "face_recognition":
                    img = self.fr.load_image_file(img_path)
                    encodings = self.fr.face_encodings(img)
                    if encodings:
                        self.known_encodings.append(encodings[0])
                        self.known_names.append(person_name)
                        
                elif self.backend == "arcface":
                    img = cv2.imread(img_path)
                    if img is not None:
                        faces = self.arcface.get(img)
                        if len(faces) > 0:
                            self.known_encodings.append(faces[0].embedding)
                            self.known_names.append(person_name)

        # Save encodings
        os.makedirs("models", exist_ok=True)
        data = {"names": self.known_names, "encodings": [e.tolist() for e in self.known_encodings]}
        with open("models/embeddings.json", "w") as f:
            json.dump(data, f)
        
        print(f"Registered {len(self.known_names)} embeddings for {len(set(self.known_names))} people")

    def load(self):
        with open("models/embeddings.json", "r") as f:
            data = json.load(f)
            self.known_names = data["names"]
            self.known_encodings = [np.array(e) for e in data["encodings"]]

    def recognize(self, img):
        # Return list of (name, (x,y,w,h), distance)
        results = []
        
        if self.backend == "face_recognition":
            rgb_img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
            locations = self.fr.face_locations(rgb_img)
            encodings = self.fr.face_encodings(rgb_img, locations)
            
            for loc, enc in zip(locations, encodings):
                name = "Unknown"
                best_dist = None
                
                if self.known_encodings:
                    distances = self.fr.face_distance(self.known_encodings, enc)
                    best_idx = np.argmin(distances)
                    best_dist = float(distances[best_idx])
                    
                    if best_dist < self.threshold:
                        name = self.known_names[best_idx]
                
                # Convert (top, right, bottom, left) to (x,y,w,h)
                top, right, bottom, left = loc
                box = (left, top, right-left, bottom-top)
                results.append((name, box, best_dist))
                
        elif self.backend == "arcface":
            faces = self.arcface.get(img)
            
            for face in faces:
                name = "Unknown"
                best_dist = None
                
                if self.known_encodings:
                    # Calculate cosine similarity
                    enc = face.embedding
                    enc_norm = enc / np.linalg.norm(enc)
                    known_norms = [e / np.linalg.norm(e) for e in self.known_encodings]
                    similarities = np.dot(known_norms, enc_norm)
                    best_idx = np.argmax(similarities)
                    best_dist = float(1 - similarities[best_idx])  # Convert to distance
                    
                    if best_dist < self.threshold:
                        name = self.known_names[best_idx]
                
                # Get bounding box
                x1, y1, x2, y2 = face.bbox.astype(int)
                box = (x1, y1, x2-x1, y2-y1)
                results.append((name, box, best_dist))
        
        return results
