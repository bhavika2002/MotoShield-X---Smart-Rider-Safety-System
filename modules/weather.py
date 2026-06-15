import cv2
import numpy as np

def detect_weather(frame):
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    brightness = np.mean(gray)

    if brightness < 60:
        return "Night"
    elif brightness > 180:
        return "Sunny"
    elif 100 < brightness < 150:
        return "Cloudy"

    return "Normal"