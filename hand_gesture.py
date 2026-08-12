import cv2, os, pyautogui
import mediapipe as mp
from mediapipe.tasks import python
from mediapipe.tasks.python import vision

# Load models
hand_detector = vision.HandLandmarker.create_from_options(
    vision.HandLandmarkerOptions(
        base_options=python.BaseOptions(model_asset_path="hand_landmarker.task"),
        running_mode=vision.RunningMode.IMAGE, num_hands=1
    )
)
gesture_recognizer = vision.GestureRecognizer.create_from_options(
    vision.GestureRecognizerOptions(
        base_options=python.BaseOptions(model_asset_path="gesture_recognizer.task"),
        running_mode=vision.RunningMode.IMAGE
    )
)

HAND_CONNECTIONS = [
    (0,1),(1,2),(2,3),(3,4),(0,5),(5,6),(6,7),(7,8),
    (0,9),(9,10),(10,11),(11,12),(0,13),(13,14),(14,15),(15,16),
    (0,17),(17,18),(18,19),(19,20)
]

# Shortened action function
def perform_action(name):
    if name == "Thumb_Up": pyautogui.press("volumeup")
    elif name == "Thumb_Down": pyautogui.press("volumedown")
    elif name == "Open_Palm": os._exit(0)

cap = cv2.VideoCapture(0)
while cap.isOpened():
    ret, frame = cap.read()
    if not ret: break

    h, w = frame.shape[:2]
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb)

    hands = hand_detector.detect(mp_image)
    gestures = gesture_recognizer.recognize(mp_image)

    # Draw landmarks (short version)
    for lm in hands.hand_landmarks or []:
        pts = [(int(p.x*w), int(p.y*h)) for p in lm]
        [cv2.circle(frame, p, 3, (0,255,0), -1) for p in pts]
        [cv2.line(frame, pts[s], pts[e], (255,0,0), 2) for s,e in HAND_CONNECTIONS]

    # Show gestures + perform actions
    if gestures.gestures:
        y = 40
        for gl in gestures.gestures:
            for g in gl:
                cv2.putText(frame, f"{g.category_name} ({g.score:.2f})",
                            (30,y), cv2.FONT_HERSHEY_SIMPLEX, 0.8,(0,0,255),2)
                y += 30
                if g.score > 0.7: perform_action(g.category_name)

    cv2.imshow("Hand + Gesture", frame)
    if cv2.waitKey(1) & 0xFF == ord('c'): break

cap.release()
cv2.destroyAllWindows()
