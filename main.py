import cv2
import time

# Modules import
from modules.emotion import detect_emotion
from modules.drowsiness import detect_drowsiness
from modules.weather import detect_weather
from modules.helmet import detect_helmet

# ⚠️ Voice optional (safe mode)
try:
    from modules.alert import speak
    VOICE_ENABLED = True
except:
    VOICE_ENABLED = False

cap = cv2.VideoCapture(0)

# Alert control
last_alert = ""
last_alert_time = 0
ALERT_INTERVAL = 5   # 5 sec gap (stable)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.resize(frame, (640, 480))

    # Run modules
    emotion = detect_emotion(frame)
    drowsy = detect_drowsiness(frame)
    weather = detect_weather(frame)
    helmet = detect_helmet(frame)

    # Display text
    cv2.putText(frame, f"Emotion: {emotion}", (10, 30),
                cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 0, 0), 2)

    cv2.putText(frame, f"Drowsy: {drowsy}", (10, 60),
                cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)

    cv2.putText(frame, f"Weather: {weather}", (10, 90),
                cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)

    cv2.putText(frame, f"Helmet: {helmet}", (10, 120),
                cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 0), 2)

    # ---------------- ALERT SYSTEM ----------------
    alerts = []

    if helmet == "No Helmet":
        alerts.append("Please wear helmet")

    if drowsy == "Drowsy":
        alerts.append("Be alert")

    if emotion == "Sad":
        alerts.append("Stay focused")

    if emotion == "Angry":
        alerts.append("Drive safely")

    current_time = time.time()

    # 🔥 FIX: Only ONE alert at a time
    if alerts:
        alert_msg = alerts[0]   # take first alert only

        if (alert_msg != last_alert) or (current_time - last_alert_time > ALERT_INTERVAL):

            print("ALERT:", alert_msg)

            # Safe voice call
            if VOICE_ENABLED:
                try:
                    speak(alert_msg)
                except:
                    print("Voice error skipped")

            last_alert = alert_msg
            last_alert_time = current_time

    # ------------------------------------------------

    cv2.imshow("MotoShield X FINAL", frame)

    # FPS control (VERY IMPORTANT)
    time.sleep(0.03)

    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()