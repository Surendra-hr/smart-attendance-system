from ultralytics import YOLO

# Load YOLO model
model = YOLO("yolov8n.pt")

def detect_faces(frame):
    results = model(frame)
    boxes = []

    for r in results:
        for box in r.boxes:
            x1, y1, x2, y2 = map(int, box.xyxy[0])
            boxes.append((x1, y1, x2, y2))

    return boxes