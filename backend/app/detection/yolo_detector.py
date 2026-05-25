from ultralytics import YOLO
import cv2

model = YOLO("yolov8n.pt")

danger_objects = [
    "knife",
    "scissors"
]

def detect_objects(frame):

    results = model(frame)

    threats = []

    for result in results:

        boxes = result.boxes

        for box in boxes:

            cls = int(box.cls[0])

            label = model.names[cls]

            if label in danger_objects:

                threats.append(label)

                x1, y1, x2, y2 = map(int, box.xyxy[0])

                cv2.rectangle(
                    frame,
                    (x1, y1),
                    (x2, y2),
                    (0, 0, 255),
                    3
                )

                cv2.putText(
                    frame,
                    f"Threat: {label}",
                    (x1, y1 - 10),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1,
                    (0, 0, 255),
                    2
                )

    return frame, threats