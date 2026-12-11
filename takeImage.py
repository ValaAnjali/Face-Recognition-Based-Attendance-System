
import csv
import os
import sys
import cv2
import numpy as np
import pandas as pd
import datetime
import time


def resource_path(relative_path):
    """Find bundled resources inside EXE or source project."""
    if getattr(sys, "frozen", False):
        base_path = sys._MEIPASS
    else:
        base_path = os.path.dirname(os.path.abspath(__file__))

    return os.path.join(base_path, relative_path)


def data_path(relative_path):
    """Store changing data beside the EXE."""
    if getattr(sys, "frozen", False):
        base_path = os.path.dirname(sys.executable)
    else:
        base_path = os.path.dirname(os.path.abspath(__file__))

    return os.path.join(base_path, relative_path)


def TakeImage(l1, l2, haarcasecade_path, trainimage_path,
              message, err_screen, text_to_speech):

    if l1 == "" and l2 == "":
        text_to_speech("Please enter your Enrollment Number and Name.")
        return
    elif l1 == "":
        text_to_speech("Please enter your Enrollment Number.")
        return
    elif l2 == "":
        text_to_speech("Please enter your Name.")
        return

    Enrollment = l1
    Name = l2

    folder_name = f"{Enrollment}_{Name}"
    path = os.path.join(trainimage_path, folder_name)

    os.makedirs(path, exist_ok=True)

    try:
        cam = cv2.VideoCapture(0)

        if not cam.isOpened():
            text_to_speech("Camera not detected. Please check your webcam.")
            return

        cascade_file = resource_path(
            "haarcascade_frontalface_default.xml"
        )

        detector = cv2.CascadeClassifier(cascade_file)

        if detector.empty():
            cam.release()
            text_to_speech("Face detection file could not be loaded.")
            return

        sampleNum = 0

        while True:
            ret, img = cam.read()

            if not ret:
                text_to_speech("Unable to capture image from camera.")
                break

            gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            faces = detector.detectMultiScale(gray, 1.3, 5)

            for (x, y, w, h) in faces:
                sampleNum += 1

                cv2.rectangle(
                    img,
                    (x, y),
                    (x + w, y + h),
                    (255, 0, 0),
                    2
                )

                image_name = f"{Name}_{Enrollment}_{sampleNum}.jpg"
                save_path = os.path.join(path, image_name)

                cv2.imwrite(save_path, gray[y:y+h, x:x+w])

            cv2.imshow("Capturing Images - Press Q to Quit", img)

            if cv2.waitKey(1) & 0xFF == ord("q"):
                break

            if sampleNum >= 50:
                break

        cam.release()
        cv2.destroyAllWindows()

        csv_file = data_path(
            os.path.join("StudentDetails", "studentdetails.csv")
        )

        os.makedirs(os.path.dirname(csv_file), exist_ok=True)

        with open(csv_file, "a+", newline="") as csvFile:
            writer = csv.writer(csvFile)
            writer.writerow([Enrollment, Name])

        msg = (
            f"Images Saved for ER No: {Enrollment} "
            f"Name: {Name}"
        )

        message.configure(text=msg)
        text_to_speech(msg)

    except Exception as e:
        try:
            cam.release()
            cv2.destroyAllWindows()
        except Exception:
            pass

        text_to_speech(f"Error: {str(e)}")
