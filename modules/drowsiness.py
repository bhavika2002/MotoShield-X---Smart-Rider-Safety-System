import cv2
import mediapipe as mp
import numpy as np

mp_face_mesh = mp.solutions.face_mesh
face_mesh = mp_face_mesh.FaceMesh(refine_landmarks=True)

LEFT_EYE = [33,160,158,133,153,144]
RIGHT_EYE = [362,385,387,263,373,380]

EAR_THRESHOLD = 0.25

def calculate_EAR(landmarks, eye):
    p = [landmarks[i] for i in eye]
    A = np.linalg.norm(np.array(p[1]) - np.array(p[5]))
    B = np.linalg.norm(np.array(p[2]) - np.array(p[4]))
    C = np.linalg.norm(np.array(p[0]) - np.array(p[3]))
    return (A+B)/(2.0*C)

def detect_drowsiness(frame):
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    result = face_mesh.process(rgb)

    if result.multi_face_landmarks:
        landmarks = result.multi_face_landmarks[0].landmark
        h, w, _ = frame.shape
        points = [(int(p.x*w), int(p.y*h)) for p in landmarks]

        left = calculate_EAR(points, LEFT_EYE)
        right = calculate_EAR(points, RIGHT_EYE)

        ear = (left + right)/2

        if ear < EAR_THRESHOLD:
            return "Drowsy"

    return "Awake"