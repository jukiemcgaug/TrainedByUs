import os
from imutils import paths
import face_recognition
import pickle
import cv2

print("[INFO] start processing faces...")
DATASET_PATH = "/home/jukiepi/TrainedByUs/dataset"
imagePaths = list(paths.list_images(DATASET_PATH))
knownEncodings = []
knownNames = []

for (i, imagePath) in enumerate(imagePaths):
    print(f"[INFO] processing image {i + 1}/{len(imagePaths)}")
    print(imagePath)
    name = imagePath.split(os.path.sep)[-2]
    
    image = cv2.imread(imagePath)
    print ("image is : ", type(image))
    rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
    
    boxes = face_recognition.face_locations(rgb, model="hog")
    encodings = face_recognition.face_encodings(rgb, boxes)
    
    for encoding in encodings:
        knownEncodings.append(encoding)
        knownNames.append(name)

print("[INFO] serializing encodings...")
data = {"encodings": knownEncodings, "names": knownNames}
with open("TrainedByUs/encodings.pickle", "wb") as f:
    f.write(pickle.dumps(data))

print("[INFO] Training complete. Encodings saved to 'encodings.pickle'")
