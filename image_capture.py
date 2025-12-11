import sys
import cv2
import os
from datetime import datetime
from picamera2 import Picamera2
import time

def create_folder(name):
    dataset_folder = "TrainedByUs/dataset"
    if not os.path.exists(dataset_folder):
        os.makedirs(dataset_folder)
    
    person_folder = os.path.join(dataset_folder, name)
    if not os.path.exists(person_folder):
        os.makedirs(person_folder)
    return person_folder

def capture_photos(name):
    folder = create_folder(name)
    
    picam2 = Picamera2()
    picam2.configure(picam2.create_preview_configuration(main={"format": 'XRGB8888', "size": (640, 480)}))
    picam2.start()

    time.sleep(2)

    ## nec?
    photo_count = 0
    
    ## nec?
    print("process started")

    while True:
        frame = picam2.capture_array()

        key = input("enter to capture. q to quit. ")
        if key.lower() == 'q':
            break

        photo_count += 1
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"{name}_{timestamp}.jpg"
        filepath = os.path.join(folder, filename)
        cv2.imwrite(filepath, frame)
        print(f"Photo {photo_count} saved: {filepath}")

    picam2.stop()
    print(f"Photo capture completed. {photo_count} photos saved for {name}.")

if __name__ == "__main__":
    participant_name = input("enter participant id: ")
    capture_photos(participant_name)