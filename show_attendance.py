
import pandas as pd
from glob import glob
import os
import sys
import tkinter
import csv
import tkinter as tk
from tkinter import *


def data_path(relative_path):
    if getattr(sys, "frozen", False):
        base_path = os.path.dirname(sys.executable)
    else:
        base_path = os.path.dirname(os.path.abspath(__file__))

    return os.path.join(base_path, relative_path)


def subjectchoose(text_to_speech):

    def calculate_attendance():
        Subject = tx.get().strip()

        if Subject == "":
            text_to_speech("Please enter the subject name.")
            return

        subject_folder = data_path(
            os.path.join("Attendance", Subject)
        )

        if not os.path.isdir(subject_folder):
            text_to_speech("Attendance folder not found.")
            return

        filenames = glob(
            os.path.join(subject_folder, f"{Subject}*.csv")
        )

        if not filenames:
            text_to_speech("No attendance CSV files found.")
            return

        try:
            df_list = [pd.read_csv(f) for f in filenames]

            newdf = df_list[0]

            for df in df_list[1:]:
                newdf = newdf.merge(df, how="outer")

            newdf.fillna(0, inplace=True)
            newdf["Attendance"] = 0

            for i in range(len(newdf)):
                attendance_values = newdf.iloc[i, 2:-1]

                percentage = (
                    attendance_values.mean() * 100
                    if len(attendance_values) > 0 else 0
                )

                newdf.loc[i, "Attendance"] = (
                    str(int(round(percentage))) + "%"
                )

            output_csv = os.path.join(
                subject_folder, "attendance.csv"
            )

            newdf.to_csv(output_csv, index=False)

            root = tkinter.Tk()
            root.title("Attendance of " + Subject)
            root.configure(background="black")

            with open(output_csv, newline="") as file:
                reader = csv.reader(file)

                for r, col in enumerate(reader):
                    for c, value in enumerate(col):
                        label = tkinter.Label(
                            root,
                            width=10,
                            height=1,
                            fg="yellow",
                            font=("times", 15, "bold"),
                            bg="black",
                            text=value,
                            relief=tkinter.RIDGE,
                        )
                        label.grid(row=r, column=c)

            root.mainloop()
            print(newdf)

        except Exception as e:
            text_to_speech(f"Error: {str(e)}")

    subject = Tk()
    subject.title("Subject...")
    subject.geometry("580x320")
    subject.resizable(0, 0)
    subject.configure(background="black")

    titl = tk.Label(
        subject,
        bg="black",
        relief=RIDGE,
        bd=10,
        font=("arial", 30)
    )
    titl.pack(fill=X)

    titl = tk.Label(
        subject,
        text="Which Subject of Attendance?",
        bg="black",
        fg="green",
        font=("arial", 25),
    )
    titl.place(x=100, y=12)

    def Attf():
        sub = tx.get().strip()

        if sub == "":
            text_to_speech("Please enter the subject name.")
            return

        folder = data_path(os.path.join("Attendance", sub))

        if not os.path.isdir(folder):
            text_to_speech("Attendance folder not found.")
            return

        os.startfile(folder)

    attf = tk.Button(
        subject,
        text="Check Sheets",
        command=Attf,
        bd=7,
        font=("times new roman", 15),
        bg="black",
        fg="yellow",
        height=2,
        width=10,
        relief=RIDGE,
    )
    attf.place(x=360, y=170)

    sub = tk.Label(
        subject,
        text="Enter Subject",
        width=10,
        height=2,
        bg="black",
        fg="yellow",
        bd=5,
        relief=RIDGE,
        font=("times new roman", 15),
    )
    sub.place(x=50, y=100)

    tx = tk.Entry(
        subject,
        width=15,
        bd=5,
        bg="black",
        fg="yellow",
        relief=RIDGE,
        font=("times", 30, "bold"),
    )
    tx.place(x=190, y=100)

    fill_a = tk.Button(
        subject,
        text="View Attendance",
        command=calculate_attendance,
        bd=7,
        font=("times new roman", 15),
        bg="black",
        fg="yellow",
        height=2,
        width=12,
        relief=RIDGE,
    )
    fill_a.place(x=195, y=170)

    subject.mainloop()
