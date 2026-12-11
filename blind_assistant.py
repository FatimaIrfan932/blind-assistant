import cv2
import pyttsx3
import threading
import tkinter as tk
from PIL import Image, ImageTk
from ultralytics import YOLO
import time

# --- Load Models ---
note_model = YOLO("runs/detect/currency-model-3-3/weights/best.pt")
things_model = YOLO("yolov8n.pt")

engine = pyttsx3.init()
engine.setProperty('rate', 150)
last_text = ""
last_time = 0

def speak(text):
    global last_text, last_time
    if text != last_text or (time.time() - last_time > 3):
        last_text = text
        last_time = time.time()
        engine.say(text)
        engine.runAndWait()

root = tk.Tk()
root.title("Blind Assistant")
root.geometry("700x600")
root.configure(bg="#0A1F1A")

tk.Label(root, text="BLIND ASSISTANT", font=("Arial", 22, "bold"), bg="#0A1F1A", fg="#FFD700").pack(pady=5)
tk.Label(root, text="Note Detection + Object Detection", font=("Arial", 12), bg="#0A1F1A", fg="white").pack()

cap = None
running = False

def camera_loop():
    global cap, running
    while running:
        ret, frame = cap.read()
        if not ret:
            break
        frame = cv2.resize(frame, (640, 340))
        final_text = ""

        # 1. NOTE DETECTION - Only if 70% Sure
        note_res = note_model(frame, verbose=False)[0]
        note_name = ""
        for box in note_res.boxes:
            conf = float(box.conf[0])
            if conf > 0.70:
                note_name = note_model.names[int(box.cls[0])]
                x1, y1, x2, y2 = map(int, box.xyxy[0])
                cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 3)
                cv2.putText(frame, f"{note_name} {conf:.2f}", (x1, y1-10), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 255, 0), 2)

        # 2. THINGS DETECTION - Only if 70% Sure
        thing_res = things_model(frame, verbose=False)[0]
        things = []
        for box in thing_res.boxes:
            conf2 = float(box.conf[0])
            if conf2 > 0.70:
                name = things_model.names[int(box.cls[0])]
                things.append(name)
                x1, y1, x2, y2 = map(int, box.xyxy[0])
                cv2.rectangle(frame, (x1, y1), (x2, y2), (255, 0, 0), 2)
                cv2.putText(frame, f"{name} {conf2:.2f}", (x1, y1-10), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 0, 0), 2)

        # 3. RESULT IN ENGLISH
        if note_name:
            final_text += f"This is {note_name} Note | "
        if things:
            unique = list(set(things))
            final_text += f"In front: {', '.join(unique)}"

        if final_text:
            result_label.config(text=final_text)
            threading.Thread(target=speak, args=(final_text.replace("|", " and "),), daemon=True).start()
        else:
            result_label.config(text="Nothing Detected...")

        img = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        img = Image.fromarray(img)
        imgtk = ImageTk.PhotoImage(image=img)
        video_label.imgtk = imgtk
        video_label.configure(image=imgtk)

    if cap:
        cap.release()

def start_click():
    global cap, running
    if not running:
        cap = cv2.VideoCapture(0)
        running = True
        btn.config(text="STOP CAMERA", bg="red")
        threading.Thread(target=camera_loop, daemon=True).start()
    else:
        running = False
        btn.config(text="START CAMERA", bg="green")
        result_label.config(text="Camera Stopped")

# --- ONLY 1 BUTTON - ON TOP ---
btn = tk.Button(root, text="START CAMERA", font=("Arial", 16, "bold"), bg="green", fg="white", width=25, height=1, command=start_click)
btn.pack(pady=5)

result_label = tk.Label(root, text="Press START CAMERA", font=("Arial", 12, "bold"), bg="#FFD700", fg="black", width=58, height=1)
result_label.pack(pady=5)

video_label = tk.Label(root, bg="black", width=640, height=340)
video_label.pack(pady=5)

root.mainloop()