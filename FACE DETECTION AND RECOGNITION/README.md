# Face Detection and Recognition

## Project Overview

This project is an AI-based **Face Detection and Recognition** application developed using Python and OpenCV.

The application can:

- Detect faces using a webcam.
- Recognize known faces.
- Display **"Unknown"** for faces that are not in the dataset.
- Use a simple and easy-to-understand machine learning approach.

## Technologies Used

- Python
- OpenCV
- Haar Cascade Classifier
- LBPH Face Recognizer
- NumPy

## How It Works

The project works in four main steps:

```text
Webcam
   ↓
Face Detection
   ↓
Face Dataset
   ↓
LBPH Training
   ↓
Face Recognition
   ↓
Display Name / Unknown
```

### 1. Face Detection

The project uses the **Haar Cascade Classifier** provided by OpenCV to detect faces in images captured from the webcam.

### 2. Face Dataset

The `capture_faces.py` program captures multiple images of a person and stores them in the `dataset` folder.

Example:

```text
dataset/
├── Saurabh/
│   ├── 0.jpg
│   ├── 1.jpg
│   ├── 2.jpg
│   └── ...
│
└── Rahul/
    ├── 0.jpg
    ├── 1.jpg
    ├── 2.jpg
    └── ...
```

### 3. Training

The `train.py` program uses the stored face images to train an **LBPH (Local Binary Patterns Histograms)** face recognition model.

The trained model is saved as:

```text
model.yml
```

The names of the people are saved in:

```text
names.json
```

### 4. Recognition

The `recognize.py` program opens the webcam and detects faces.

It compares each detected face with the trained LBPH model.

If a match is found:

```text
Saurabh
```

If no suitable match is found:

```text
Unknown
```

## Project Structure

```text
FACE DETECTION AND RECOGNITION/
│
├── dataset/
│   ├── Saurabh/
│   └── Rahul/
│
├── face_detection.py
├── capture_faces.py
├── train.py
├── recognize.py
├── model.yml
├── names.json
└── requirements.txt
```

## Installation

### Step 1: Install Python

Make sure Python 3 is installed on your computer.

Check the installation:

```bash
python --version
```

### Step 2: Install Required Libraries

Run:

```bash
pip install -r requirements.txt
```

Or install them directly:

```bash
pip install opencv-contrib-python numpy
```

## Running the Project

### Step 1: Test Face Detection

Run:

```bash
python face_detection.py
```

The webcam will open and detect faces.

Press:

```text
q
```

to close the program.

### Step 2: Capture Face Images

Run:

```bash
python capture_faces.py
```

Enter the person's name:

```text
Enter person's name: Saurabh
```

The program captures 30 face images.

Repeat this process for other people.

### Step 3: Train the Model

Run:

```bash
python train.py
```

After successful training:

```text
Training completed!
Model saved as model.yml
```

### Step 4: Recognize Faces

Run:

```bash
python recognize.py
```

The webcam will open.

Known faces will show their names:

```text
Saurabh
```

Unknown faces will show:

```text
Unknown
```

## Main Features

- Real-time face detection.
- Real-time face recognition.
- Webcam support.
- Multiple-person dataset.
- Simple OpenCV implementation.
- Easy to understand and explain.
- No internet connection required after installation.

## Algorithms Used

### Haar Cascade

Haar Cascade is used for **face detection**.

It identifies facial features in an image and creates a bounding box around the detected face.

### LBPH

LBPH stands for:

**Local Binary Patterns Histograms**

It is used for **face recognition**.

The algorithm extracts patterns from face images and compares them with the trained dataset.

## Advantages

- Simple implementation.
- Fast on normal computers.
- Easy to understand.
- Works offline.
- Requires relatively little training data.
- Suitable for beginner AI/computer vision projects.

## Limitations

- Recognition accuracy can decrease with poor lighting.
- Large changes in face angle can affect recognition.
- It is less accurate than modern deep-learning methods such as ArcFace.
- The system should not be used for high-security identification without proper testing and safeguards.

## Future Improvements

The project can be improved by adding:

- Deep learning face detection.
- ArcFace-based recognition.
- Better accuracy.
- Face masks and pose handling.
- Attendance management.
- Database integration.
- GUI interface.
- Face recognition from uploaded images and videos.

## Conclusion

This project demonstrates how **Artificial Intelligence and Computer Vision** can be used to detect and recognize human faces.

OpenCV's Haar Cascade is used for face detection, while LBPH is used for recognizing known faces.

The project provides a simple introduction to real-time face recognition using Python.

## Author

**Saurabh Saini**

## License

This project is created for **educational and academic purposes**.