# Smart Attendance System using OpenCV and Face Recognition

A real-time Smart Attendance System developed using **Python**, **OpenCV**, and **LBPH Face Recognition** for automated student identification and attendance management.

The system captures facial datasets, trains a recognition model, performs real-time face recognition through webcam input, and automatically stores attendance records in CSV format.

---

# Features

- Real-time face detection using Haar Cascade Classifier
- Face recognition using LBPH Face Recognizer
- Automated attendance marking
- Timestamp-based attendance logging
- Dataset generation and model training
- CSV-based attendance storage
- Simple command-line menu interface

---

# Tech Stack

- Python
- OpenCV
- NumPy
- Pandas
- LBPH Face Recognition
- Haar Cascade Classifier

---

# Project Structure

```bash
Smart-Attendance-System/
│
├── Code/
│   ├── Attendance/
│   ├── StudentDetails/
│   ├── TrainingImage/
│   ├── TrainingImageLabel/
│   │
│   ├── main.py
│   ├── capture_image.py
│   ├── train_image.py
│   ├── recognize.py
│   ├── check_camera.py
│   ├── automail.py
│   └── haarcascade_default.xml
```

---

# Workflow

## 1. Capture Faces

- Captures student face images using webcam
- Creates dataset for model training

## 2. Train Images

- Trains LBPH Face Recognition model
- Generates trained model file (`Trainner.yml`)

## 3. Recognize & Attendance

- Detects faces in real time
- Recognizes registered students
- Automatically stores attendance records

---

# Installation

## Clone Repository

```bash
git clone https://github.com/harishurkudkar/SMART-ATTENDANCE.git
```

## Install Required Libraries

```bash
pip install opencv-contrib-python
pip install pandas numpy pillow yagmail
```

---

# How to Run

Open terminal inside `Code/`

```bash
python main.py
```

---

# Main Menu

```bash
[1] Check Camera
[2] Capture Faces
[3] Train Images
[4] Recognize & Attendance
[5] Auto Mail
[6] Quit
```

---

# Attendance Output

Attendance records are automatically stored inside:

```bash
Attendance/
```

Example:

```csv
Id,Name,Date,Time
1,Harish,2026-05-26,14:30:10
```

---

# Face Recognition Pipeline

```text
Webcam Frame
      ↓
Haar Cascade Face Detection
      ↓
Face Cropping & Preprocessing
      ↓
LBPH Face Recognition
      ↓
Attendance Logging
```

---

# Future Improvements

- GUI-based dashboard
- Cloud database integration
- Email-based attendance reports
- Deep learning face recognition
- Live analytics dashboard

---

# Author

## HARISH URKUDKAR

B.Tech Artificial Intelligence  
G.H. Raisoni College of Engineering, Nagpur
