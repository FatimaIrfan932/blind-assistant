import cv2
from ultralytics import YOLO
import pyttsx3
import time
import threading

# YOLO Model - ML wala
model = YOLO("yolov8n.pt")

# Bolne wala - English
engine = pyttsx3.init()
engine.setProperty('rate', 150)

def bolo(text):
    def _s():
        engine.say(text)
        engine.runAndWait()
    threading.Thread(target=_s, daemon=True).start()

english = {
 "person": "A person is in front of you",
 "chair": "There is a chair in front, move a little to the side",
 "bottle": "There is a bottle in front of you",
 "cell phone": "There is a mobile phone in front of you",
 "car": "A car is coming, please stop",
 "dog": "There is a dog in front of you",
 "cat": "There is a cat in front of you",
 "book": "There is a book in front of you",
 "laptop": "There is a laptop in front of you",
 "cup": "There is a cup in front of you",
 "bed": "There is a bed in front of you",
 "tv": "There is a TV in front of you",
 "bicycle": "There is a bicycle in front of you",
 "motorbike": "There is a motorcycle in front of you",
 "bus": "A bus is coming, please stop"
}

cap = cv2.VideoCapture(0)
print("Blind Assistant chal gaya! Q dabao band karne ke liye")
last = ""
last_time = 0

while True:
    ret, frame = cap.read()
    if not ret:
        break
    results = model(frame, verbose=False)
    for r in results:
        for box in r.boxes:
            name = model.names[int(box.cls[0])]
            if float(box.conf[0]) > 0.5:
                x1,y1,x2,y2 = map(int, box.xyxy[0])
                cv2.rectangle(frame,(x1,y1),(x2,y2),(0,110,47),2)
                cv2.putText(frame, name, (x1,y1-10), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0,110,47), 2)
                bolna = english.get(name, f"There is a {name} in front of you")
                if bolna != last or (time.time() - last_time > 4):
                    print("BOL RAHA HAI:", bolna)
                    bolo(bolna)
                    last = bolna
                    last_time = time.time()
    cv2.imshow("Blind Assistant - Bolne Wala Chashma", frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()