import cv2
from fer import FER
from collections import Counter

# Initialize detector
detector = FER(mtcnn=True)

# Emotion smoothing
emotion_history = []

def detect_emotion(frame):

    global emotion_history

    try:
        results = detector.detect_emotions(frame)

        if results:

            emotions = results[0]["emotions"]

            # highest score emotion
            emotion = max(emotions, key=emotions.get)

            confidence = emotions[emotion]

            # ignore low confidence
            if confidence < 0.4:
                return "Neutral"

            # smoothing
            emotion_history.append(emotion)

            if len(emotion_history) > 10:
                emotion_history.pop(0)

            stable_emotion = Counter(emotion_history).most_common(1)[0][0]

            return stable_emotion.capitalize()

    except:
        pass

    return "Neutral"