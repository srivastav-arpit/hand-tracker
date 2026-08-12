# ✋ Hand Gesture Recognition & Control

## 📌 Overview
Real‑time hand gesture recognition using **MediaPipe Tasks** + **OpenCV**.  
Gestures are mapped to system actions via **PyAutoGUI**.

## ⚙️ Features
- 🎥 Webcam‑based hand tracking  
- 🟢 Landmark visualization (green dots + blue lines)  
- 🤖 Gesture recognition with confidence scores  
- ⌨️ System actions:
  - 👍 **Thumb Up** → Volume up  
  - 👎 **Thumb Down** → Volume down  
  - ✋ **Open Palm** → Exit program  

## 🛠️ Requirements
- Python 3.8+  
- Install dependencies:
  ```bash
  pip install opencv-python mediapipe pyautogui
  
  
- MediaPipe model files:
  - hand_landmarker.task
  - gesture_recognizer.task

Place these `.task` files in your project directory.

## ▶️ Usage
Copy & run these steps:

1. Clone/download the repo  
2. Put the `.task` models in the same folder  
3. Run:
   python main.py
4. Show gestures in front of webcam:
   - Thumb Up → Volume up  
   - Thumb Down → Volume down  
   - Open Palm → Exit  

Press `c` anytime to close manually.

## 🖼️ Demo
- Window shows hand landmarks + gesture name + confidence score


⭐ Like this project? Show your support by giving it a star!
