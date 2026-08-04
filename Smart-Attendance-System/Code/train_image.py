import os
import time
import cv2
import numpy as np
from PIL import Image


def getImagesAndLabels(path):

    imagePaths = [
        os.path.join(path, f)
        for f in os.listdir(path)
        if f.endswith(".jpg")
    ]

    faces = []
    Ids = []

    for imagePath in imagePaths:

        try:

            pilImage = Image.open(imagePath).convert('L')

            imageNp = np.array(pilImage, 'uint8')

            # FIXED ID EXTRACTION
            fileName = os.path.split(imagePath)[-1]

            Id = int(fileName.split(".")[0])

            faces.append(imageNp)
            Ids.append(Id)

        except Exception as e:

            print(f"Skipping File: {imagePath}")
            print(e)

    return faces, Ids


def counter_img(path):

    imgcounter = 1

    imagePaths = [
        os.path.join(path, f)
        for f in os.listdir(path)
        if f.endswith(".jpg")
    ]

    for imagePath in imagePaths:

        print(str(imgcounter) + " Images Trained", end="\r")

        time.sleep(0.008)

        imgcounter += 1


def TrainImages():

    recognizer = cv2.face.LBPHFaceRecognizer_create()

    harcascadePath = "haarcascade_default.xml"

    detector = cv2.CascadeClassifier(harcascadePath)

    faces, Id = getImagesAndLabels("TrainingImage")

    if len(faces) == 0:
        print("No Images Found For Training")
        return

    recognizer.train(faces, np.array(Id))

    os.makedirs("TrainingImageLabel", exist_ok=True)

    recognizer.save(
        "TrainingImageLabel" + os.sep + "Trainner.yml"
    )

    counter_img("TrainingImage")

    print("\nAll Images Trained Successfully")