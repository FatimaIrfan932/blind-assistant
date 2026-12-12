import cv2
import tkinter as tk
from tkinter import Label, Button
from PIL import Image, ImageTk
from ultralytics import YOLO
import pyttsx3
import threading

# Training ke baad wala model
try:
    model = YOLO("runs/detect/currency-model/weights/best.pt")
except:
    model = YOLO("yolov8n.pt")

engine = pyttsx3.init()
engine.setProperty('rate', 150)

def bolo(text):
    def _s():
        engine.say(text)
        engine.runAndWait()
    threading.Thread(target=_s, daemon=True).start()

# Window
root = tk.Tk()
root.title("Blind Assistant - Bolne Wala Chashma")
root.geometry("900x650")
root.configure(bg="#1a1a2e")

# Title
title = Label(root, text="👓 BLIND ASSISTANT", font=("Arial", 24, "bold"), bg="#1a1a2e", fg="white")
title.pack(pady=10)

subtitle = Label(root, text="Camera ke samne Note ya Cheez rakho - Ye bol ke batayega", font=("Arial", 12), bg="#1a1a2e", fg="#00ffcc")
subtitle.pack()

# Camera Frame
video_label = Label(root, bg="black", width=80, height=25)
video_label.pack(pady=10)

# Result Label
result_label = Label(root, text="Kuch nahi mila...", font=("Arial", 16, "bold"), bg="#1a1a2e", fg="yellow")
result_label.pack(pady=5)

cap = None
running = False
last_spoken = ""

def start():
    global cap, running
    if running:
        return
    cap = cv2.VideoCapture(0)
    running = True
    update_frame()

def update_frame():
    global last_spoken
    if not running:
        return
    ret, frame = cap.read()
    if not ret:
        return
    results = model(frame, verbose=False)
    found = ""
    for r in results:
        for box in r.boxes:
            if float(box.conf[0]) > 0.5:
                name = model.names[int(box.cls[0])]
                found = name
                x1, y1, x2, y2 = map(int, box.xyxy[0])
                cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 200), 2)
                cv2.putText(frame, name, (x1, y1-10), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 200), 2)
    if found:
        result_label.config(text=f"Mila: {found} Rupee Note")
        if found != last_spoken:
            bolo(f"This is {found} rupee note")
            last_spoken = found
    else:
        result_label.config(text="Kuch nahi mila... Note samne rakho")

    img = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    img = Image.fromarray(img)
    img = img.resize((640, 420))
    imgtk = ImageTk.PhotoImage(image=img)
    video_label.imgtk = imgtk
    video_label.configure(image=imgtk)
    root.after(10, update_frame)

def stop():
    global running
    running = False
    if cap:
        cap.release()
    result_label.config(text="Band ho gaya")

# Buttons
btn_frame = tk.Frame(root, bg="#1a1a2e")
btn_frame.pack(pady=10)

start_btn = Button(btn_frame, text="▶ START CAMERA", font=("Arial", 14, "bold"), bg="#00ff88", fg="black", width=18, command=start)
start_btn.pack(side="left", padx=10)

stop_btn = Button(btn_frame, text="⏹ STOP", font=("Arial", 14, "bold"), bg="#ff4444", fg="white", width=12, command=stop)
stop_btn.pack(side="left", padx=10)

speak_btn = Button(root, text="🔊 Dobara Bolo", font=("Arial", 11), bg="#16213e", fg="white", width=20, command=lambda: bolo(last_spoken + " rupee note" if last_spoken else "Kuch nahi mila"))
speak_btn.pack(pady=5)

root.mainloop()