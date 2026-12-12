from ultralytics import YOLO

# YOLO ko hamare currency dataset pe train karo
# Ye hamara apna ML model banega - Pakistani Notes pehchanne wala

model = YOLO("runs/detect/currency-model-3-2/weights/last.pt")
model.train(
    data="data.yaml",
    epochs=5,
    imgsz=320,
    batch=8,
name="currency-model-3")

print("Training ho gayi! Ab currency-model tayyar hai.")