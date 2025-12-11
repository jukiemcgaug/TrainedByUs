import face_recognition
import cv2
import numpy as np
from picamera2 import Picamera2
import time
import pickle
import serial

ser = serial.Serial('/dev/ttyACM0', 9600, timeout=1)
ser.reset_input_buffer()

with open("TrainedByUs/encodings.pickle", "rb") as f:
    data = pickle.loads(f.read())
known_face_encodings = data["encodings"]
known_face_names = data["names"]

picam2 = Picamera2()
picam2.configure(picam2.create_preview_configuration(main={"format": 'XRGB8888', "size": (1920, 1080)}))
picam2.start()

cv_scaler = 4 
face_locations = []
face_encodings = []
face_names = []
without_duplicates = []
frame_count = 0
start_time = time.time()

def send_command(command):
    ser.write(command.encode() + b'\n')
    time.sleep(0.1)
 

def process_frame(frame):
    global face_locations, face_encodings, face_names
    
    resized_frame = cv2.resize(frame, (0, 0), fx=(1/cv_scaler), fy=(1/cv_scaler))
    
    rgb_resized_frame = cv2.cvtColor(resized_frame, cv2.COLOR_BGR2RGB)
    
    face_locations = face_recognition.face_locations(rgb_resized_frame)
    face_encodings = face_recognition.face_encodings(rgb_resized_frame, face_locations, model='large')
    
    face_names = []
    for face_encoding in face_encodings:
        matches = face_recognition.compare_faces(known_face_encodings, face_encoding)
        name = "Unknown"
        
        face_distances = face_recognition.face_distance(known_face_encodings, face_encoding)
        best_match_index = np.argmin(face_distances)
        if matches[best_match_index]:
            name = known_face_names[best_match_index]
        face_names.append(name)
    
    without_duplicates = list(set(face_names))
    return without_duplicates

while True:
    frame = picam2.capture_array()
    without_duplicates = process_frame(frame)
    
    if "Unknown" in without_duplicates and len(without_duplicates) == 1:
        send_command("UNKNOWN")
    elif "Unknown" in without_duplicates and len(without_duplicates) > 1:
        send_command("BOTH")
    elif "Unknown" not in without_duplicates and len(without_duplicates) >= 1:
        send_command("KNOWN")
    elif len(without_duplicates) == 0:
        send_command("NEITHER")