import tkinter as tk
from tkinter import filedialog, Label, Button
from PIL import Image, ImageTk
import cv2
from ultralytics import YOLO
import pyttsx3
import threading

# Training wala model - currency-model-2 wala
try:
    model = YOLO("runs/detect/currency-model-2/weights/best.pt")
    print("Currency model mil gaya!")
except:
    model = YOLO("yolov8n.pt")
    print("Abhi normal model chal raha hai")

engine = pyttsx3.init()
engine.setProperty('rate', 150)

def bolo(text):
    threading.Thread(target=lambda: [engine.say(text), engine.runAndWait()], daemon=True).start()

root = tk.Tk()
root.title("Blind Assistant - Photo Test")
root.geometry("900x650")
root.configure(bg="#1a1a2e")

Label(root, text="📸 PHOTO SE TEST KARO", font=("Arial", 22, "bold"), bg="#1a1a2e", fg="white").pack(pady=10)
Label(root, text="Kisi note ki photo select karo, ye bata dega konsa note hai", font=("Arial", 11), bg="#1a1a2e", fg="#00ffcc").pack()

img_label = Label(root, bg="black", width=80, height=22)
img_label.pack(pady=10)

result = Label(root, text="Abhi koi photo nahi hai...", font=("Arial", 16, "bold"), bg="#1a1a2e", fg="yellow")
result.pack(pady=5)

def choose_photo():
    path = filedialog.askopenfilename(filetypes=[("Images", "*.jpg *.jpeg *.png")])
    if not path:
        return
    frame = cv2.imread(path)
    results = model(frame, verbose=False)
    found = ""
    for r in results:
        for box in r.boxes:
            if float(box.conf[0]) > 0.25:
                name = model.names[int(box.cls[0])]
                found = name
                x1, y1, x2, y2 = map(int, box.xyxy[0])
                cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 200), 3)
                cv2.putText(frame, f"{name} - {float(box.conf[0])*100:.0f}%", (x1, y1-10), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 255, 200), 2)
    if found:
        result.config(text=f"Ye hai: {found} Rupee Note - {float(box.conf[0])*100:.0f}% Sure")
        
        bolo(f"This is {found} rupee note")
    else:
        result.config(text="Kuch nahi mila, dosri photo try karo")

    img = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    img = Image.fromarray(img)
    img = img.resize((640, 400))
    imgtk = ImageTk.PhotoImage(image=img)
    img_label.imgtk = imgtk
    img_label.configure(image=imgtk)

Button(root, text="📂 PHOTO CHUNO", font=("Arial", 14, "bold"), bg="#00ff88", fg="black", width=20, command=choose_photo).pack(pady=10)

root.mainloop()