from ultralytics import YOLO
import cv2
import time
import os

# Load YOLO model
model = YOLO("yolov8n.pt")

# Camera start
cap = cv2.VideoCapture(0)

last_beep_time = 0

while True:
    ret, frame = cap.read()

    if not ret:
        break

    # Run YOLO
    results = model(frame)

    for result in results:

        boxes = result.boxes

        for box in boxes:

            # Box coordinates
            x1, y1, x2, y2 = map(int, box.xyxy[0])

            # Confidence
            conf = float(box.conf[0])

            # Class ID
            cls = int(box.cls[0])

            # Label
            label = model.names[cls]

            if conf > 0.5:

                # Object width
                width = x2 - x1

                # Distance estimation
                # Bigger width = closer object
                distance = int(1000 / width)

                # Danger condition
                if distance < 3:

                    color = (0, 0, 255)  # RED

                    status = "DANGER"

                    current_time = time.time()

                    # Beep every 2 sec
                    if current_time - last_beep_time > 2:

                        os.system('say "Warning object very close"')

                        last_beep_time = current_time

                else:

                    color = (0, 255, 0)  # GREEN
                    status = "SAFE"

                # Draw rectangle
                cv2.rectangle(frame,
                              (x1, y1),
                              (x2, y2),
                              color, 3)

                # Display text
                text = f"{label} | {distance}m | {status}"

                cv2.putText(frame,
                            text,
                            (x1, y1 - 10),
                            cv2.FONT_HERSHEY_SIMPLEX,
                            0.7,
                            color,
                            2)

    # Show output
    cv2.imshow("MotoShield X AI", frame)

    # Quit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()