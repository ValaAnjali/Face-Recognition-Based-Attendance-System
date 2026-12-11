# Attendance Management System using Face Recognition

![Python](https://img.shields.io/badge/Python-3.8+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![OpenCV](https://img.shields.io/badge/OpenCV-Computer%20Vision-5C3EE8?style=for-the-badge&logo=opencv&logoColor=white)
![Tkinter](https://img.shields.io/badge/GUI-Tkinter-FF6F00?style=for-the-badge&logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Data-Pandas%20%26%20CSV-150458?style=for-the-badge&logo=pandas&logoColor=white)
![Platform](https://img.shields.io/badge/Platform-Windows%20(.exe)-0078D6?style=for-the-badge&logo=windows&logoColor=white)

A desktop-based automated attendance tracking application built with Python, OpenCV, and Tkinter. The system captures student facial data, trains a recognition model, marks attendance automatically via real-time webcam detection (with manual fallback support), and generates subject-wise CSV attendance reports with percentage calculations.

---

## Table of Contents
- [Features](#features)
- [Tech Stack](#tech-stack)
- [Project Structure](#project-structure)
- [System Architecture & Diagrams](#system-architecture--diagrams)
- [Screenshots](#screenshots)
- [Quick Start (Standalone Executable)](#quick-start-standalone-executable)
- [Installation & Setup (From Source)](#installation--setup-from-source)
- [Usage Guide](#usage-guide)
- [Presentation & Documentation](#presentation--documentation)
- [Author](#author)

---

## Features
- **Student Registration & Face Capture (`takeImage.py`):** Captures facial image datasets via webcam using Haar Cascade face detection and maps student enrollment numbers and names into `StudentDetails/studentdetails.csv`.
- **Model Training (`trainImage.py`):** Processes captured facial images and trains an OpenCV LBPH (Local Binary Patterns Histograms) face recognizer, exporting the trained weights to `TrainingImageLabel/Trainner.yml`.
- **Automated Real-Time Attendance (`automaticAttedance.py`):** Recognizes registered students in real time for a specified subject and logs timestamped attendance sheets (`Attendance/<Subject>/<Subject>_YYYY-MM-DD_HH-MM-SS.csv`).
- **Manual Attendance Entry (`takemanually.py`):** Provides a dedicated GUI interface for manually recording or adjusting attendance when camera capture is unavailable.
- **Attendance Analytics & Viewer (`show_attendance.py`):** Merges subject-wise attendance logs, computes total attendance percentages per student (`Attendance/<Subject>/attendance.csv`), and displays tabular reports inside the GUI.
- **Standalone Windows Executable (`AttendanceApp.spec`):** Packaged into a standalone `.exe` so end users can test and run the software without configuring a Python environment.

---

## Tech Stack
- **Language:** Python 3
- **GUI Framework:** Tkinter (`UI_Image/` assets & custom icon `AMS.ico`)
- **Computer Vision & ML:** OpenCV (`opencv-contrib-python`), Haar Cascade Classifiers (`haarcascade_frontalface_default.xml`, `haarcascade_frontalface_alt.xml`), LBPH Face Recognizer
- **Data Processing:** NumPy, Pandas, CSV
- **Packaging:** PyInstaller (`AttendanceApp.spec`)

---

## Project Structure

```text
AttendanceApp/
├── attendance.py                        # Main GUI entry point & navigation dashboard
├── takeImage.py                         # Webcam face capture & student dataset creation
├── trainImage.py                        # LBPH model training & Trainner.yml generation
├── automaticAttedance.py                # Real-time face recognition & automated CSV logging
├── takemanually.py                      # Manual attendance entry module
├── show_attendance.py                   # Attendance percentage calculation & report viewer
├── cemtest.py                           # Camera / webcam verification utility
├── test.py                              # Module testing script
├── requirements.txt                     # Python dependencies
├── AttendanceApp.spec                   # PyInstaller build specification for .exe
├── AMS.ico                              # Application icon
├── haarcascade_frontalface_default.xml  # Primary Haar Cascade face detection model
├── haarcascade_frontalface_alt.xml      # Alternative Haar Cascade model
├── StudentDetails/
│   └── studentdetails.csv               # Registered student Enrollment IDs & Names
├── TrainingImageLabel/
│   └── Trainner.yml                     # Trained LBPH face recognition model
├── Attendance/
│   └── <Subject>/                       # Subject-wise daily & summary attendance CSVs
├── UI_Image/                            # GUI icons, banners, and interface graphics
├── diagrams/                            # System design & UML diagrams (.drawio & .png)
│   ├── usecase.drawio
│   ├── dfd.drawio
│   ├── dfd2.drawio
│   ├── class_diagram.drawio
│   ├── squence_diagram.drawio
│   └── activity_diagram.drawio
├── screenshot/                          # Application UI screenshots
│   ├── 1.png
│   ├── 3.png
│   ├── 4.png
│   ├── 6.png
│   ├── 7.png
│   ├── 8.png
│   └── 11.png
├── docs/                                # Project PPT & report files
└── dist/                                # Compiled standalone .exe release folder
```

---

## System Architecture & Diagrams

| Use Case Diagram | Class Diagram |
| :---: | :---: |
| <img src="diagrams/usecase.drawio.png" width="405" alt="Use Case Diagram" /> | <img src="diagrams/class_diagram.drawio.png" width="550" alt="Class Diagram" /> |

| Data Flow Diagram (Level 0) | Data Flow Diagram (Level 1) |
| :---: | :---: |
| <img src="diagrams/dfd.drawio.png" width="550" alt="Level 0 DFD" /> | <img src="diagrams/dfd_2.drawio.png" width="450" alt="Level 1 DFD" /> |

| Sequence Diagram | Activity Diagram |
| :---: | :---: |
| <img src="diagrams/sequence_diagram.drawio.png" width="550" alt="Sequence Diagram" /> | <img src="diagrams/activity_diagram.drawio.png" width="450" alt="Activity Diagram" /> |

> *Editable source files for all diagrams are available in [`diagrams/`](diagrams/) (`.drawio` format).*

---

## Screenshots

| Main User Interface | Register Student |
| :---: | :---: |
| <img src="screenshots/1.png" width="450" alt="Main Dashboard" /> | <img src="screenshots/3.png" width="450" alt="Student Registration" /> |

| Capture Student Face | Train Face Model |
| :---: | :---: |
| <img src="screenshots/4.png" width="450" alt="Face Recognition Attendance" /> | <img src="screenshots/6.png" width="450" alt="Attendance Report" /> |

| Subject Wise Attendance | Capture Attendance via Face |
| :---: | :---: |
| <img src="screenshots/7.png" width="450" alt="Face Recognition Attendance" /> | <img src="screenshots/8.png" width="450" alt="Attendance Report" /> |

| Show Attendance Report |
| :---: 
| <img src="screenshots/11.png" width="450" alt="Face Recognition Attendance" /> | 

---

## Quick Start (Standalone Windows .exe)

Want to test the application immediately on Windows without installing Python, OpenCV, or any external resource folders?

[![Download Windows Executable](https://img.shields.io/badge/Download-Standalone%20.exe%20(Windows)-2EA44F?style=for-the-badge&logo=windows&logoColor=white)](https://github.com/ValaAnjali/Face-Recognition-Based-Attendance-System/releases/tag/v1.0.0)

1. Click the **Download Standalone .exe (Windows)** button above (or visit the **[Releases](https://github.com/krunal-viradiya/AttendanceApp/releases)** page) to download **`AttendanceApp.exe`**.
2. Double-click **`AttendanceApp.exe`** directly—all required models, icons, and assets are bundled inside the single executable, and data folders will be created automatically on first run.
3. *(Note: If Windows SmartScreen shows a warning for an unsigned executable, click **More info** -> **Run anyway**.)*

---

## Installation & Setup (From Source)

1. **Clone the repository:**
   ```bash
   git clone https://github.com/ValaAnjali/Face-Recognition-Based-Attendance-System.git
   cd AttendanceApp
   ```

2. **Create and activate a virtual environment (recommended):**
   ```bash
   python -m venv venv
   # Windows
   venv\Scripts\activate
   # Linux/macOS
   source venv/bin/activate
   ```

3. **Install required packages:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application:**
   ```bash
   python attendance.py
   ```

### Building the Executable (Optional)
To rebuild the standalone Windows `.exe` from source using the included PyInstaller spec file:
```bash
pyinstaller AttendanceApp.spec
```

---

## Usage Guide

1. **Register a New Student:**
   - Click **Register a New Student** on the home screen.
   - Enter the student's **Enrollment Number** and **Name**, then click **Take Image** to capture facial samples via webcam.
2. **Train the Model:**
   - Click **Train Image** to process all captured face samples and update `TrainingImageLabel/Trainner.yml`.
3. **Take Automated Attendance:**
   - Click **Take Attendance**, enter the **Subject Name**, and start the camera.
   - The system detects registered faces, logs attendance with a timestamp into `Attendance/<Subject>/`, and saves the session CSV.
4. **Take Manual Attendance (Fallback):**
   - Use the **Manual Attendance** option to enter student attendance directly for a subject without using the camera.
5. **View Attendance Reports:**
   - Click **View Attendance** and enter the **Subject Name** to calculate overall attendance percentages and view the consolidated table.

---

## Presentation & Documentation

- **Project Presentation (PPT):** [View / Download Presentation](docs/Attendance_Management_System.pptx)

---

## Author

**Krunal Viradiya**  
- GitHub: [@valaanjali](https://github.com/valaanjali)
