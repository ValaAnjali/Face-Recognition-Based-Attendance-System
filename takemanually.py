
import tkinter as tk
from tkinter import Message, Text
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
import tkinter.ttk as tkk
import tkinter.font as font


def resource_path(relative_path):
    if getattr(sys, "frozen", False):
        base_path = sys._MEIPASS
    else:
        base_path = os.path.dirname(os.path.abspath(__file__))

    return os.path.join(base_path, relative_path)


def data_path(relative_path):
    if getattr(sys, "frozen", False):
        base_path = os.path.dirname(sys.executable)
    else:
        base_path = os.path.dirname(os.path.abspath(__file__))

    return os.path.join(base_path, relative_path)


ts = time.time()
Date = datetime.datetime.fromtimestamp(ts).strftime("%Y_%m_%d")
timeStamp = datetime.datetime.fromtimestamp(ts).strftime("%H:%M:%S")
Time = datetime.datetime.fromtimestamp(ts).strftime("%H:%M:%S")
Hour, Minute, Second = timeStamp.split(":")

d = {}
index = 0


def manually_fill():
    global sb
    sb = tk.Tk()

    try:
        sb.iconbitmap(resource_path("AMS.ico"))
    except Exception:
        pass

    sb.title("Enter subject name...")
    sb.geometry("580x320")
    sb.configure(background="snow")

    def err_screen_for_subject():
        def ec_delete():
            ec.destroy()

        ec = tk.Toplevel(sb)
        ec.geometry("300x100")
        ec.title("Warning!!")
        ec.configure(background="snow")

        try:
            ec.iconbitmap(resource_path("AMS.ico"))
        except Exception:
            pass

        tk.Label(
            ec,
            text="Please enter subject name!!!",
            fg="red",
            bg="white",
            font=("times", 16, "bold"),
        ).pack()

        tk.Button(
            ec,
            text="OK",
            command=ec_delete,
            fg="black",
            bg="lawn green",
            width=9,
            height=1,
            activebackground="Red",
            font=("times", 15, "bold"),
        ).place(x=90, y=50)

    def fill_attendance():
        global subb
        subb = SUB_ENTRY.get().strip()

        if subb == "":
            err_screen_for_subject()
            return

        sb.destroy()

        MFW = tk.Tk()

        try:
            MFW.iconbitmap(resource_path("AMS.ico"))
        except Exception:
            pass

        MFW.title("Manually attendance of " + str(subb))
        MFW.geometry("880x470")
        MFW.configure(background="snow")

        def err_screen1():
            errsc2 = tk.Toplevel(MFW)
            errsc2.geometry("330x100")
            errsc2.title("Warning!!")
            errsc2.configure(background="snow")

            try:
                errsc2.iconbitmap(resource_path("AMS.ico"))
            except Exception:
                pass

            tk.Label(
                errsc2,
                text="Please enter Student & Enrollment!!!",
                fg="red",
                bg="white",
                font=("times", 16, "bold"),
            ).pack()

            tk.Button(
                errsc2,
                text="OK",
                command=errsc2.destroy,
                fg="black",
                bg="lawn green",
                width=9,
                height=1,
                activebackground="Red",
                font=("times", 15, "bold"),
            ).place(x=90, y=50)

        def testVal(inStr, acttyp):
            if acttyp == "1" and not inStr.isdigit():
                return False
            return True

        ENR = tk.Label(
            MFW,
            text="Enter Enrollment",
            width=15,
            height=2,
            fg="white",
            bg="blue2",
            font=("times", 15, "bold"),
        )
        ENR.place(x=30, y=100)

        STU_NAME = tk.Label(
            MFW,
            text="Enter Student name",
            width=15,
            height=2,
            fg="white",
            bg="blue2",
            font=("times", 15, "bold"),
        )
        STU_NAME.place(x=30, y=200)

        ENR_ENTRY = tk.Entry(
            MFW,
            width=20,
            validate="key",
            bg="yellow",
            fg="red",
            font=("times", 23, "bold"),
        )

        ENR_ENTRY["validatecommand"] = (
            ENR_ENTRY.register(testVal),
            "%P",
            "%d",
        )
        ENR_ENTRY.place(x=290, y=105)

        def remove_enr():
            ENR_ENTRY.delete(0, "end")

        STUDENT_ENTRY = tk.Entry(
            MFW,
            width=20,
            bg="yellow",
            fg="red",
            font=("times", 23, "bold"),
        )
        STUDENT_ENTRY.place(x=290, y=205)

        def remove_student():
            STUDENT_ENTRY.delete(0, "end")

        def enter_data_DB():
            global index, d

            ENROLLMENT = ENR_ENTRY.get().strip()
            STUDENT = STUDENT_ENTRY.get().strip()

            if ENROLLMENT == "" or STUDENT == "":
                err_screen1()
                return

            d[index] = {
                "Enrollment": ENROLLMENT,
                "Name": STUDENT,
                Date: 1,
            }

            index += 1

            ENR_ENTRY.delete(0, "end")
            STUDENT_ENTRY.delete(0, "end")

            print(d)

        def create_csv():
            if not d:
                err_screen1()
                return

            manual_folder = data_path("Attendance(Manually)")
            os.makedirs(manual_folder, exist_ok=True)

            csv_name = os.path.join(
                manual_folder,
                subb + "_" + Date + "_" +
                Hour + "-" + Minute + "-" + Second + ".csv"
            )

            try:
                df = pd.DataFrame.from_dict(d, orient="index")
                df.to_csv(csv_name, index=False)

                Notifi.configure(
                    text="CSV created Successfully",
                    bg="Green",
                    fg="white",
                    width=33,
                    font=("times", 19, "bold"),
                )
                Notifi.place(x=180, y=380)

            except Exception as e:
                Notifi.configure(
                    text=f"CSV Error: {e}",
                    bg="red",
                    fg="white",
                )
                Notifi.place(x=180, y=380)

        Notifi = tk.Label(
            MFW,
            text="CSV created Successfully",
            bg="Green",
            fg="white",
            width=33,
            height=2,
            font=("times", 19, "bold"),
        )

        c1ear_enroll = tk.Button(
            MFW,
            text="Clear",
            command=remove_enr,
            fg="black",
            bg="deep pink",
            width=10,
            height=1,
            activebackground="Red",
            font=("times", 15, "bold"),
        )
        c1ear_enroll.place(x=690, y=100)

        c1ear_student = tk.Button(
            MFW,
            text="Clear",
            command=remove_student,
            fg="black",
            bg="deep pink",
            width=10,
            height=1,
            activebackground="Red",
            font=("times", 15, "bold"),
        )
        c1ear_student.place(x=690, y=200)

        DATA_SUB = tk.Button(
            MFW,
            text="Enter Data",
            command=enter_data_DB,
            fg="black",
            bg="lime green",
            width=20,
            height=2,
            activebackground="Red",
            font=("times", 15, "bold"),
        )
        DATA_SUB.place(x=170, y=300)

        MAKE_CSV = tk.Button(
            MFW,
            text="Convert to CSV",
            command=create_csv,
            fg="black",
            bg="red",
            width=20,
            height=2,
            activebackground="Red",
            font=("times", 15, "bold"),
        )
        MAKE_CSV.place(x=570, y=300)

        def attf():
            folder = data_path("Attendance(Manually)")
            os.makedirs(folder, exist_ok=True)
            os.startfile(folder)

        attf_button = tk.Button(
            MFW,
            text="Check Sheets",
            command=attf,
            fg="black",
            bg="lawn green",
            width=12,
            height=1,
            activebackground="Red",
            font=("times", 14, "bold"),
        )
        attf_button.place(x=730, y=410)

        MFW.mainloop()

    SUB = tk.Label(
        sb,
        text="Enter Subject",
        width=15,
        height=2,
        fg="white",
        bg="blue2",
        font=("times", 15, "bold"),
    )
    SUB.place(x=30, y=100)

    SUB_ENTRY = tk.Entry(
        sb,
        width=20,
        bg="yellow",
        fg="red",
        font=("times", 23, "bold"),
    )
    SUB_ENTRY.place(x=250, y=105)

    fill_manual_attendance = tk.Button(
        sb,
        text="Fill Attendance",
        command=fill_attendance,
        fg="white",
        bg="deep pink",
        width=20,
        height=2,
        activebackground="Red",
        font=("times", 15, "bold"),
    )
    fill_manual_attendance.place(x=250, y=160)

    sb.mainloop()
