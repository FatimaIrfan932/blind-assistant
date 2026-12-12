# BLIND ASSISTANT

### Empowering the Visually Impaired with Machine Learning

Blind Assistant is a Machine Learning based project that helps blind and visually impaired people to recognize Pakistani Currency Notes and Everyday Objects in real-time using a camera, and gives Voice Output so the user can understand what is in front of them.

This project was developed for the CS Department 2026 Exhibition.

---

## Key Features

- Currency Detection - Recognizes Pakistani Notes: 10, 20, 50, 100, 500, 1000, 5000
- Object Detection - Detects everyday objects like Person, Chair, Bottle, Mobile, Door etc.
- Real-Time Recognition - Live camera detection with YOLOv8
- Voice Output - Speaks the detected result aloud for blind users
- Easy to Use - Just open the camera, no need to touch anything
- High Accuracy - Trained on custom dataset using YOLOv8

---

## How It Works - Flow Diagram

Camera Input -> YOLOv8 Detection -> Currency + Object Recognition -> Voice Output -> Blind User

1. Camera Input: Live camera captures the image
2. YOLOv8 Detection: Model detects notes and objects
3. Recognition: System identifies currency value and object name
4. Voice Output: Result is spoken through speaker using pyttsx3

---

## Technologies Used

- Python
- YOLOv8 (Ultralytics)
- OpenCV
- pyttsx3 (Text-to-Speech)
- Pillow
- Machine Learning - Object Detection

---

## How To Run

Install Required Libraries:
pip install ultralytics opencv-python pyttsx3 pillow

Run the Project:
python blind_assistant.py

For Currency App Only:
python currency_app.py

For Main App:
python app.py

---

## Project Structure

Blind_Assistant/
app.py
blind_app.py
blind_assistant.py
currency_app.py
ui_app.py
train.py
data.yaml
README.md

---

## Presented By

- Fatima Irfan
- Samreen Sabir
- Bisma Anjum

Instructor: Mr. Muhammad Zulqarnain
Subject: Machine Learning
Department: CS Department 2026 Exhibition

---

## Exhibition

This project is presented in the CS Department 2026 Exhibition as a Machine Learning Innovation for helping visually impaired people to live more independently.
