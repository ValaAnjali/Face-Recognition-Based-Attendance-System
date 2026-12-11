
import tkinter as tk
from tkinter import *
import os
import sys
import cv2
import shutil
import csv
import numpy as np
from PIL import ImageTk, Image
import pandas as pd
import datetime
import time
import tkinter.font as font
import pyttsx3
import threading

# Project modules
import show_attendance
import takeImage
import trainImage
import automaticAttedance


# -------------------------------- PATH MANAGEMENT --------------------------------

def resource_path(relative_path):
    """Read bundled resources from PyInstaller or source folder."""
    if getattr(sys, "frozen", False):
        base_path = sys._MEIPASS
    else:
        base_path = os.path.dirname(os.path.abspath(__file__))

    return os.path.join(base_path, relative_path)


def data_path(relative_path):
    """Store permanent application data beside the EXE."""
    if getattr(sys, "frozen", False):
        base_path = os.path.dirname(sys.executable)
    else:
        base_path = os.path.dirname(os.path.abspath(__file__))

    return os.path.join(base_path, relative_path)


# -------------------------------- APPLICATION PATHS --------------------------------

haarcasecade_path = resource_path(
    "haarcascade_frontalface_default.xml"
)

trainimagelabel_path = data_path(
    "TrainingImageLabel/Trainner.yml"
)

trainimage_path = data_path("TrainingImage")

studentdetail_path = data_path(
    "StudentDetails/studentdetails.csv"
)

attendance_path = data_path("Attendance")

# Create writable directories
os.makedirs(trainimage_path, exist_ok=True)
os.makedirs(os.path.dirname(trainimagelabel_path), exist_ok=True)
os.makedirs(os.path.dirname(studentdetail_path), exist_ok=True)
os.makedirs(attendance_path, exist_ok=True)


# -------------------------------- TEXT TO SPEECH --------------------------------

def text_to_speech(user_text):
    try:
        engine = pyttsx3.init()
        engine.say(user_text)
        engine.runAndWait()
    except Exception as e:
        print("Speech Error:", e)


# -------------------------------- MAIN WINDOW --------------------------------

window = Tk()
window.title("Face Recognizer")
window.geometry("1280x720")
window.configure(background="#1c1c1c")

dialog_title = "QUIT"
dialog_text = "Are you sure want to close?"


# -------------------------------- ERROR SCREEN --------------------------------

def del_sc1():
    sc1.destroy()


def err_screen():
    global sc1

    sc1 = tk.Toplevel(window)
    sc1.geometry("400x110")

    try:
        sc1.iconbitmap(resource_path("AMS.ico"))
    except Exception:
        pass

    sc1.title("Warning!!")
    sc1.configure(background="#1c1c1c")
    sc1.resizable(0, 0)

    tk.Label(
        sc1,
        text="Enrollment & Name required!!!",
        fg="yellow",
        bg="#1c1c1c",
        font=("Verdana", 16, "bold"),
    ).pack()

    tk.Button(
        sc1,
        text="OK",
        command=del_sc1,
        fg="yellow",
        bg="#333333",
        width=9,
        height=1,
        activebackground="red",
        font=("Verdana", 16, "bold"),
    ).place(x=110, y=50)


def testVal(inStr, acttyp):
    if acttyp == "1":
        if not inStr.isdigit():
            return False
    return True


# -------------------------------- IMAGE LOADER --------------------------------

def load_image_safe(filename, size=None):
    try:
        image_file = resource_path(
            os.path.join("UI_Image", filename)
        )

        img = Image.open(image_file).convert("RGBA")

        if size:
            img = img.resize(size, Image.LANCZOS)

        return ImageTk.PhotoImage(img)

    except Exception as e:
        print(f"Image loading error ({filename}): {e}")
        return None


# -------------------------------- HEADER --------------------------------

logo1 = load_image_safe("0001.png", (50, 47))

titl = tk.Label(
    window,
    bg="#1c1c1c",
    relief=RIDGE,
    bd=10,
    font=("Verdana", 30, "bold"),
)
titl.pack(fill=X)

if logo1:
    l1 = tk.Label(window, image=logo1, bg="#1c1c1c")
    l1.image = logo1
    l1.place(x=470, y=10)


titl = tk.Label(
    window,
    text="ATTENDANCE SYSTEM (FACE RECO)",
    bg="#1c1c1c",
    fg="yellow",
    font=("Verdana", 27, "bold"),
)
titl.place(x=525, y=12)


welcome = tk.Label(
    window,
    text="Welcome to ATTENDANCE SYSTEM",
    bg="#1c1c1c",
    fg="yellow",
    bd=10,
    font=("Verdana", 35, "bold"),
)
welcome.pack()


# -------------------------------- MAIN UI IMAGES --------------------------------

ri = load_image_safe("register.png", (200, 200))

if ri:
    label1 = Label(window, image=ri, bg="#1c1c1c")
    label1.image = ri
    label1.place(x=100, y=270)


ai = load_image_safe("attendance.png", (200, 200))

if ai:
    label2 = Label(window, image=ai, bg="#1c1c1c")
    label2.image = ai
    label2.place(x=980, y=270)


vi = load_image_safe("verifyy.png", (200, 200))

if vi:
    label3 = Label(window, image=vi, bg="#1c1c1c")
    label3.image = vi
    label3.place(x=600, y=270)


# -------------------------------- REGISTER STUDENT --------------------------------

def TakeImageUI():

    ImageUI = tk.Toplevel(window)
    ImageUI.title("Take Student Image..")
    ImageUI.geometry("820x580")
    ImageUI.configure(background="#1c1c1c")
    ImageUI.resizable(0, 0)

    titl = tk.Label(
        ImageUI,
        bg="#1c1c1c",
        relief=RIDGE,
        bd=10,
        font=("Verdana", 30, "bold"),
    )
    titl.pack(fill=X)

    titl = tk.Label(
        ImageUI,
        text="Register Your Face",
        bg="#1c1c1c",
        fg="green",
        font=("Verdana", 30, "bold"),
    )
    titl.place(x=270, y=12)

    a = tk.Label(
        ImageUI,
        text="Enter the details",
        bg="#1c1c1c",
        fg="yellow",
        bd=10,
        font=("Verdana", 24, "bold"),
    )
    a.place(x=280, y=75)

    lbl1 = tk.Label(
        ImageUI,
        text="Enrollment No",
        width=15,
        height=2,
        bg="#1c1c1c",
        fg="yellow",
        bd=5,
        relief=RIDGE,
        font=("Verdana", 14),
    )
    lbl1.place(x=120, y=130)

    txt1 = tk.Entry(
        ImageUI,
        width=17,
        bd=5,
        validate="key",
        bg="#333333",
        fg="yellow",
        relief=RIDGE,
        font=("Verdana", 18, "bold"),
    )
    txt1.place(x=320, y=130)
    txt1["validatecommand"] = (
        txt1.register(testVal), "%P", "%d"
    )

    lbl2 = tk.Label(
        ImageUI,
        text="Name",
        width=15,
        height=2,
        bg="#1c1c1c",
        fg="yellow",
        bd=5,
        relief=RIDGE,
        font=("Verdana", 14),
    )
    lbl2.place(x=120, y=200)

    txt2 = tk.Entry(
        ImageUI,
        width=17,
        bd=5,
        bg="#333333",
        fg="yellow",
        relief=RIDGE,
        font=("Verdana", 18, "bold"),
    )
    txt2.place(x=320, y=200)

    lbl3 = tk.Label(
        ImageUI,
        text="Notification",
        width=15,
        height=2,
        bg="#1c1c1c",
        fg="yellow",
        bd=5,
        relief=RIDGE,
        font=("Verdana", 14),
    )
    lbl3.place(x=120, y=270)

    message = tk.Label(
        ImageUI,
        text="",
        width=32,
        height=2,
        bd=5,
        bg="#333333",
        fg="yellow",
        relief=RIDGE,
        font=("Verdana", 14, "bold"),
    )
    message.place(x=320, y=270)

    def take_image_threaded():

        l1 = txt1.get()
        l2 = txt2.get()

        t = threading.Thread(
            target=takeImage.TakeImage,
            args=(
                l1,
                l2,
                haarcasecade_path,
                trainimage_path,
                message,
                err_screen,
                text_to_speech,
            ),
            daemon=True,
        )
        t.start()

        txt1.delete(0, "end")
        txt2.delete(0, "end")

    takeImg = tk.Button(
        ImageUI,
        text="Take Image",
        command=take_image_threaded,
        bd=10,
        font=("Verdana", 18, "bold"),
        bg="#333333",
        fg="yellow",
        height=2,
        width=12,
        relief=RIDGE,
    )
    takeImg.place(x=130, y=350)

    def train_image_threaded():

        message.configure(text="Training started...")

        t = threading.Thread(
            target=trainImage.TrainImage,
            args=(
                haarcasecade_path,
                trainimage_path,
                trainimagelabel_path,
                message,
                text_to_speech,
            ),
            daemon=True,
        )
        t.start()

    trainImg = tk.Button(
        ImageUI,
        text="Train Image",
        command=train_image_threaded,
        bd=10,
        font=("Verdana", 18, "bold"),
        bg="#333333",
        fg="yellow",
        height=2,
        width=12,
        relief=RIDGE,
    )
    trainImg.place(x=460, y=350)


# -------------------------------- REGISTER BUTTON --------------------------------

r = tk.Button(
    window,
    text="Register a new student",
    command=TakeImageUI,
    bd=10,
    font=("Verdana", 16),
    bg="black",
    fg="yellow",
    height=2,
    width=20,
)
r.place(x=100, y=520)


# -------------------------------- AUTOMATIC ATTENDANCE --------------------------------

def automatic_attedance_threaded():

    t = threading.Thread(
        target=automaticAttedance.subjectChoose,
        args=(text_to_speech,),
        daemon=True,
    )
    t.start()


r = tk.Button(
    window,
    text="Take Attendance",
    command=automatic_attedance_threaded,
    bd=10,
    font=("Verdana", 16),
    bg="black",
    fg="yellow",
    height=2,
    width=17,
)
r.place(x=600, y=520)


# -------------------------------- VIEW ATTENDANCE --------------------------------

def view_attendance():

    t = threading.Thread(
        target=show_attendance.subjectchoose,
        args=(text_to_speech,),
        daemon=True,
    )
    t.start()


r = tk.Button(
    window,
    text="View Attendance",
    command=view_attendance,
    bd=10,
    font=("Verdana", 16),
    bg="black",
    fg="yellow",
    height=2,
    width=17,
)
r.place(x=1000, y=520)


# -------------------------------- EXIT BUTTON --------------------------------

r = tk.Button(
    window,
    text="EXIT",
    bd=10,
    command=window.quit,
    font=("Verdana", 16),
    bg="black",
    fg="yellow",
    height=2,
    width=17,
)
r.place(x=600, y=660)


# -------------------------------- MAIN LOOP --------------------------------

window.mainloop()
