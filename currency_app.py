import cv2
from ultralytics import YOLO
import pyttsx3
import time
import threading

# Training ke baad banne wala hamara apna model
# Pehle yolov8n.pt se chalega, training ke baad best.pt se chalega
try:
    model = YOLO("runs/detect/currency-model/weights/best.pt")
    print("Hamara apna currency model chal raha hai!")
except:
    model = YOLO("yolov8n.pt")
    print("Abhi normal model chal raha hai, training ke baad currency wala chalega")

engine = pyttsx3.init()
engine.setProperty('rate', 150)

def bolo(text):
    def _s():
        engine.say(text)
        engine.runAndWait()
    threading.Thread(target=_s, daemon=True).start()

notes = {
    "10": "This is a 10 rupee note",
    "20": "This is a 20 rupee note",
    "50": "This is a 50 rupee note",
    "100": "This is a 100 rupee note",
    "500": "This is a 500 rupee note",
    "1000": "This is a 1000 rupee note",
    "5000": "This is a 5000 rupee note",
    "75": "This is a 75 rupee commemorative note"
}

cap = cv2.VideoCapture(0)
print("Currency Assistant chal gaya! Q dabao band karne ke liye")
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
                bolna = notes.get(str(name), f"This is {name} rupee note")
                if bolna != last or (time.time() - last_time > 4):
                    print("BOL RAHA HAI:", bolna)
                    bolo(bolna)
                    last = bolna
                    last_time = time.time()
    cv2.imshow("Currency Assistant - Paise Pehchano", frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()