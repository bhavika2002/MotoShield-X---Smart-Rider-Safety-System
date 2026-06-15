from ultralytics import YOLO
import cv2

# Load helmet model
model = YOLO("best.pt")

# Confidence threshold
CONF_THRESHOLD = 0.4

def detect_helmet(frame):

    results = model(frame, conf=CONF_THRESHOLD)

    helmet_detected = False

    for r in results:
        boxes = r.boxes

        for box in boxes:

            cls_id = int(box.cls[0])
            conf = float(box.conf[0])

            # Class name
            label = model.names[cls_id]

            print("Detected:", label)

            # Helmet class check
            if "helmet" in label.lower():
                helmet_detected = True

                x1, y1, x2, y2 = map(int, box.xyxy[0])

                cv2.rectangle(frame, (x1, y1), (x2, y2), (0,255,0), 2)

                cv2.putText(
                    frame,
                    f"{label} {conf:.2f}",
                    (x1, y1-10),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.7,
                    (0,255,0),
                    2
                )

    return frame, helmet_detected