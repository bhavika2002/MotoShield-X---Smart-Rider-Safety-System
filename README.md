MotoShield X - Smart Rider Safety System
Overview
MotoShield X is an AI-based real-time safety system designed to enhance rider safety using computer vision and machine learning. It integrates multiple modules like helmet detection, drowsiness detection, emotion analysis, and weather detection into a single pipeline.
Features
•	Helmet Detection (YOLOv8)
•	Drowsiness Detection (MediaPipe - EAR)
•	Emotion Detection (OpenCV-based)
•	Weather Detection
•	Object Detection (YOLOv8)
•	Voice Alerts (Text-to-Speech)
Technologies Used
•	Python
•	OpenCV
•	YOLOv8 (Ultralytics)
•	MediaPipe
•	NumPy
•	PyTorch
•	pyttsx3
Project Structure
MotoShieldX/
│
├── main.py
├── modules/
│   ├── helmet.py
│   ├── drowsiness.py
│   ├── emotion.py
│   ├── weather.py
│   ├── object_detection.py
│   ├── alert.py
│
├── best.pt
├── yolov8n.pt
Installation & Setup
1. Create Virtual Environment:
python3 -m venv motoenv
source motoenv/bin/activate
2. Install Dependencies:
pip install numpy==1.26.4 torch==2.2.2 ultralytics opencv-python mediapipe==0.10.9 pyttsx3
How to Run
Run the project using:
python main.py
Press ESC to exit.
Alert System
No Helmet → "Please wear helmet"
Drowsy → "Be alert"
Sad → "Stay focused"
Angry → "Drive safely"

Alerts are smooth and repeat after a fixed interval.
Applications
•	Smart helmet systems
•	Rider safety monitoring
•	AI-based traffic systems
•	Accident prevention
Future Enhancements
•	Hindi voice alerts
•	Emergency siren system
•	UI dashboard
•	Cloud integration
Author
Bhavika Sharma
MCA Graduate | AI & Computer Vision Enthusiast
