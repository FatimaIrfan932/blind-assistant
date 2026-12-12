import cv2
import threading
import time
import tkinter as tk
from PIL import Image, ImageTk
from ultralytics import YOLO
import pyttsx3

# ---------- MODEL ----------
# Naya wala model - currency-model-3-3
model = YOLO("runs/detect/currency-model-3-3/weights/best.pt")

# ---------- SPEAK ----------
engine = pyttsx3.init()
engine.setProperty('rate', 150)
speaking = False

def speak(text):
    global speaking
    if speaking:
        return
    speaking = True
    def _speak():
        global speaking
        try:
            engine.say(text)
            engine.runAndWait()
        except:
            pass
        speaking = False
    threading.Thread(target=_speak, daemon=True).start()

# ---------- UI ----------
root = tk.Tk()
root.title("Blind Currency Detection - For Blind People")
root.geometry("800x650")
root.configure(bg="#0A2E2A")

title = tk.Label(root, text="👁️ Currency Detection for Blind", font=("Arial", 18, "bold"), bg="#0A2E2A", fg="#E8CB90")
title.pack(pady=10)

video_label = tk.Label(root, bg="black")
video_label.pack(pady=5)

status_label = tk.Label(root, text="Camera Shuru Ho Raha Hai...", font=("Arial", 20, "bold"), bg="#0A2E2A", fg="white", wraplength=700)
status_label.pack(pady=10)

info_label = tk.Label(root, text="Note ko camera ke samne rakho", font=("Arial", 12), bg="#0A2E2A", fg="#E8CB90")
info_label.pack()

# ---------- CAMERA ----------
cap = cv2.VideoCapture(0)

# False Positive rokne ke liye variables
last_note = ""
same_count = 0
last_spoken_time = 0
last_spoken_note = ""
no_note_start = None

def update_frame():
    global last_note, same_count, last_spoken_time, last_spoken_note, no_note_start

    ret, frame = cap.read()
    if not ret:
        root.after(10, update_frame)
        return

    frame = cv2.flip(frame, 1)
    h, w = frame.shape[:2]
    frame_area = h * w

    # Confidence 0.65 - 65% se kam sure ho to ignore karo
    results = model.predict(frame, conf=0.65, verbose=False)
    boxes = results[0].boxes

    detected = False

    if len(boxes) > 0:
        # Sab se bari box lo - jo note sab se qareeb hai
        best_box = None
        best_area = 0
        best_conf = 0
        best_note = ""

        for box in boxes:
            conf = float(box.conf[0])
            x1, y1, x2, y2 = box.xyxy[0]
            box_area = float((x2 - x1) * (y2 - y1))

            # Note kam se kam screen ka 5% ho, warna koi choti cheez hai
            if box_area < frame_area * 0.05:
                continue

            if box_area > best_area:
                best_area = box_area
                best_box = box
                best_conf = conf
                best_note = model.names[int(box.cls[0])]

        if best_box is not None:
            detected = True
            no_note_start = None

            # 3 Frame tak same note aaye tab hi confirm karo
            if best_note == last_note:
                same_count += 1
            else:
                last_note = best_note
                same_count = 1

            x1, y1, x2, y2 = map(int, best_box.xyxy[0])
            cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 3)
            cv2.putText(frame, f"{best_note} - {best_conf:.2f}", (x1, y1-10),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 255, 0), 2)

            if same_count >= 3:
                text = f"Ye hai {best_note} Rupee Note"
                status_label.config(text=text, fg="#00FF00")

                # 4 second ke baad hi dobara bolo - baar baar na bole
                now = time.time()
                if best_note != last_spoken_note or (now - last_spoken_time) > 4:
                    speak(text)
                    last_spoken_note = best_note
                    last_spoken_time = now
                    same_count = 0
            else:
                status_label.config(text=f"Note dekh raha hun... {same_count}/3", fg="yellow")

    if not detected:
        # Koi note nahi hai - Reset karo
        last_note = ""
        same_count = 0

        # 1 second tak koi note na aaye to hi "Koi Note Nahi" bolo
        if no_note_start is None:
            no_note_start = time.time()

        if time.time() - no_note_start > 1.0:
            status_label.config(text="Koi Note Nazar Nahi Aa Raha", fg="red")
            # Yahan speak nahi karenge - chup rahega taake tang na kare
        else:
            status_label.config(text="Dekh raha hun...", fg="white")

    # Frame dikhao
    img = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    img = Image.fromarray(img)
    img = img.resize((640, 480))
    imgtk = ImageTk.PhotoImage(image=img)
    video_label.imgtk = imgtk
    video_label.configure(image=imgtk)

    root.after(10, update_frame)

def on_close():
    cap.release()
    root.destroy()

root.protocol("WM_DELETE_WINDOW", on_close)
update_frame()
root.mainloop()