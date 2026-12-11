
import csv
import os
import sys
import cv2
import numpy as np
import pandas as pd
import datetime
import time
from PIL import ImageTk, Image


def data_path(relative_path):
    if getattr(sys, "frozen", False):
        base_path = os.path.dirname(sys.executable)
    else:
        base_path = os.path.dirname(os.path.abspath(__file__))

    return os.path.join(base_path, relative_path)


# Train Image
def TrainImage(
    haarcasecade_path,
    trainimage_path,
    trainimagelabel_path,
    message,
    text_to_speech
):
    try:
        recognizer = cv2.face.LBPHFaceRecognizer_create()

        detector = cv2.CascadeClassifier(haarcasecade_path)

        if detector.empty():
            raise Exception("Haar Cascade file not found.")

        faces, Id = getImagesAndLables(trainimage_path)

        if len(faces) == 0:
            raise Exception("No training images found.")

        recognizer.train(faces, np.array(Id))

        model_path = data_path(
            os.path.join("TrainingImageLabel", "Trainner.yml")
        )

        os.makedirs(os.path.dirname(model_path), exist_ok=True)

        recognizer.save(model_path)

        res = "Image Trained successfully"
        message.configure(text=res)
        text_to_speech(res)

    except Exception as e:
        message.configure(text=f"Training Error: {str(e)}")
        text_to_speech(f"Training Error: {str(e)}")


def getImagesAndLables(path):

    if not os.path.exists(path):
        raise Exception("TrainingImage folder not found.")

    newdir = [
        os.path.join(path, d)
        for d in os.listdir(path)
        if os.path.isdir(os.path.join(path, d))
    ]

    image_paths = [
        os.path.join(folder, f)
        for folder in newdir
        for f in os.listdir(folder)
        if f.lower().endswith((".jpg", ".jpeg", ".png"))
    ]

    faces = []
    Ids = []

    for image_path in image_paths:
        pilImage = Image.open(image_path).convert("L")

        imageNp = np.array(pilImage, "uint8")

        Id = int(
            os.path.split(image_path)[-1].split("_")[1]
        )

        faces.append(imageNp)
        Ids.append(Id)

    return faces, Ids
