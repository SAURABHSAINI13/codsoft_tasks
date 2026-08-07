# Face Detection & Recognition App

A complete, runnable pipeline for detecting faces in images/video/webcam and
optionally recognizing *who* each face belongs to, built with OpenCV.

## Architecture

```
capture_faces.py   -> build a labeled dataset from your webcam
train_recognizer.py -> train an LBPH model on that dataset
main.py             -> run detection (+ recognition) on an image, video, or webcam

face_detector.py    -> detection backends: Haar cascade / OpenCV DNN
face_recognizer.py  -> recognition backend: LBPH (classical ML, no GPU needed)
embeddings_recognizer.py -> optional deep-embedding backend (FaceNet/ArcFace-style)
```

**Detection** — two interchangeable backends:
| Method | How it works | Pros | Cons |
|   ---  |---|---|---|
| `haar` | Haar cascade classifier (Viola-Jones), bundled with OpenCV | Zero setup, fast on CPU | More false positives, weaker on angled faces / poor lighting |
| `dnn`  | SSD detector with a ResNet-10 backbone (Caffe model) | Much more robust to pose/lighting | Needs a one-time ~10MB model download |

**Recognition** — two interchangeable backends:
| Method | How it works | Pros | Cons |
|---|---|---|---|
| `LBPH` (default) | Local Binary Pattern histograms + nearest-neighbor match | No extra install, trains in seconds, fully offline | Lower accuracy than deep embeddings, sensitive to pose |
| Deep embeddings (`embeddings_recognizer.py`) | CNN maps each face to a 128-D (dlib) or 512-D (ArcFace) vector; identity = nearest vector by distance | State-of-the-art accuracy, robust to pose/lighting/aging | Needs `face_recognition`/dlib (cmake build) or `insightface`+`onnxruntime` |

The detector and recognizer are decoupled — you can mix any detector with
either recognizer without changing other code.

## Setup

```bash
pip install -r requirements.txt
```

To use the more accurate DNN detector (optional, needs internet once):
```python
from face_detector import download_dnn_model
download_dnn_model()
```

## Usage

### 1. Detection only (no training needed)
```bash
python main.py --source photo.jpg --method haar
python main.py --source photo.jpg --method dnn
```

### 2. Build a face dataset (needs a webcam, run locally)
```bash
python capture_faces.py --name "Saurabh" --num 40
python capture_faces.py --name "Friend"  --num 40
```
This saves cropped faces to `dataset/<name>/*.jpg`. You can also just drop
your own photos into `dataset/<name>/` manually — no webcam required.

### 3. Train the recognizer
```bash
python train_recognizer.py --dataset_dir dataset
```

### 4. Detect + recognize
```bash
# Single image
python main.py --source photo.jpg --recognize

# Live webcam (shows a window, press 'q' to quit)
python main.py --source webcam --recognize --show

# Video file, saving the annotated output
python main.py --source clip.mp4 --recognize --output annotated.mp4
```

## Upgrading to deep embeddings (Siamese / FaceNet / ArcFace-style)

The LBPH path above is deliberately lightweight so it runs anywhere with
just OpenCV. For meaningfully better accuracy — the kind you'd want in a
real product — swap in `embeddings_recognizer.py`, which works the same
conceptual way as FaceNet/ArcFace: a CNN embeds each face into a vector
space where same-identity faces cluster together, and recognition becomes
a nearest-neighbor lookup by distance instead of a histogram comparison.

```bash
pip install face_recognition   # needs cmake + a C++ toolchain (dlib)
```
```python
from embeddings_recognizer import EmbeddingFaceRecognizer

rec = EmbeddingFaceRecognizer(threshold=0.6)
rec.register_from_folder("dataset")   # one-time: builds embeddings DB
rec.load()
results = rec.recognize(frame_rgb)    # [(name, (top,right,bottom,left), distance), ...]
```

If you want true ArcFace embeddings specifically (ResNet + additive angular
margin loss — what most production face-recognition systems use), see the
docstring in `embeddings_recognizer.py` for the `insightface` swap-in.

## Notes on accuracy & limits
- LBPH works well for a handful to a few dozen people with 20-40 photos each
  per person, captured with some variation in angle/lighting/expression.
- Detection quality is the ceiling on recognition quality — a missed or
  badly-cropped face box will hurt recognition regardless of backend.
- For production use, always get informed consent before storing/recognizing
  people's faces — face data is sensitive personal (often biometric) data
  under laws like India's DPDP Act and the EU's GDPR.
