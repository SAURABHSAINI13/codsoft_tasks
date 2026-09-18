import cv2
import os
import json

recognizer = cv2.face.LBPHFaceRecognizer_create()

faces = []
labels = []

names = {}
label_id = 0

dataset = "dataset"

for person in os.listdir(dataset):

    person_folder = os.path.join(dataset, person)

    if not os.path.isdir(person_folder):
        continue

    names[label_id] = person

    for image_name in os.listdir(person_folder):

        image_path = os.path.join(
            person_folder,
            image_name
        )

        image = cv2.imread(
            image_path,
            cv2.IMREAD_GRAYSCALE
        )

        if image is not None:
            faces.append(image)
            labels.append(label_id)

    label_id += 1

# Train model
recognizer.train(
    faces,
    __import__("numpy").array(labels)
)

# Save model
recognizer.save("model.yml")

# Save names
with open("names.json", "w") as file:
    json.dump(names, file)

print("Training completed!")
print("Model saved as model.yml")