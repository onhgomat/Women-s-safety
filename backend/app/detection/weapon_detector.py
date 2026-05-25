from ultralytics import YOLO

model = YOLO("yolov8n.pt")

def detect_weapons(frame):

    results = model(frame)

    annotated_frame = results[0].plot()

    return annotated_frame