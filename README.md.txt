# AI-Based Road Accident Detection & Emergency Response System

## About the Project
This project uses Artificial Intelligence and Computer Vision to detect vehicles and identify possible road accidents using a laptop webcam.

## Features
- Real-time vehicle detection using YOLO11n.
- Vehicle tracking.
- Possible accident detection.
- Automatic accident image saving.
- Emergency sound alert.
- Tkinter-based dashboard.
- Date and time display.

## Technologies Used
- Python
- YOLO11n
- OpenCV
- Tkinter
- Pillow
- Ultralytics

## Installation

1. Clone this repository.
2. Install the required libraries:

```bash
pip install -r requirements.txt
```

3. Keep `yolo11n.pt` in the project folder.
4. Run the application:

```bash
python dashboard.py
```

## How It Works
1. The laptop webcam captures live video.
2. YOLO detects vehicles.
3. The system tracks detected vehicles.
4. It checks possible accident conditions.
5. If a possible accident is detected, an alert is generated and evidence is saved.

## Project Status
Developed as an academic project.

## Author
Ashutosh Tiwari