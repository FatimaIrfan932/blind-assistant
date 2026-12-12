from ultralytics import YOLO
import cv2

# YOLOv8 - COCO dataset pe trained ML model
model = YOLO("yolov8n.pt")

cap = cv2.VideoCapture(0)
print("Camera chal gaya! Q dabao band karne ke liye")
while True:
    ret, frame = cap.read()
    if not ret:
        break
    results = model(frame, verbose=False)
    for r in results:
        for box in r.boxes:
            name = model.names[int(box.cls[0])]
            conf = float(box.conf[0])
            if conf > 0.5:
                x1,y1,x2,y2 = map(int, box.xyxy[0])
                cv2.rectangle(frame,(x1,y1),(x2,y2),(0,110,47),2)
                cv2.putText(frame, name, (x1,y1-10), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0,110,47), 2)
    cv2.imshow("Step 2 - ML Detection", frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break
cap.release()
cv2.destroyAllWindows()