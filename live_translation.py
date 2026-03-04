import cv2
import mediapipe as mp
import pickle
import numpy as np
import pyttsx3
import threading
import queue
import time
import os
import pickle

# Load trained Random Forest model
model = None

model_path = "model.p"

if not os.path.exists(model_path):
    print("[ERROR] No trained 'model.p' found.")
    print("Please run training first.")
    input("Press Enter to exit...")
    exit()

try:
    with open(model_path, "rb") as f:
        model_dict = pickle.load(f)
        model = model_dict["model"]

except Exception as e:
    print("[ERROR] Failed to load model.")
    print(str(e))
    input("Press Enter to exit...")
    exit()

# Set up MediaPipe Hand tracking
mp_hands = mp.solutions.hands
mp_drawing = mp.solutions.drawing_utils
mp_drawing_styles = mp.solutions.drawing_styles

hands = mp_hands.Hands(static_image_mode=False, min_detection_confidence=0.5, min_tracking_confidence=0.5)

# Text-to-Speech Engine Worker Queue and Function
speech_queue = queue.Queue()

def speech_worker():
    engine = pyttsx3.init()
    engine.setProperty('rate', 150)
    while True:
        text = speech_queue.get()
        if text is None:
            break
        engine.say(text)
        engine.runAndWait()
        speech_queue.task_done()

# Start Speech Worker Thread to avoid blocking Main App
threading.Thread(target=speech_worker, daemon=True).start()

# Start Video Capture
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("[ERROR] Cannot access webcam.")
    exit()

print("[INFO] Starting Live Translation Engine. Press 'Q' to quit.")

last_spoken = None

prediction_buffer = []
buffer_size = 5

while True:
    data_aux = []
    x_ = []
    y_ = []

    ret, frame = cap.read()
    if not ret:
        continue
        
    H, W, _ = frame.shape
    frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    # Process frame to locate hands
    results = hands.process(frame_rgb)
    
    predicted_character = ""

    if results.multi_hand_landmarks:
        # Loop mainly uses the 1st hand detected (index 0)
        hand_landmarks = results.multi_hand_landmarks[0]
        
        # Draw connections and hand outlines
        mp_drawing.draw_landmarks(
            frame,  # original main image
            hand_landmarks,  # list of landmark coords
            mp_hands.HAND_CONNECTIONS,  # standard bone maps
            mp_drawing_styles.get_default_hand_landmarks_style(),
            mp_drawing_styles.get_default_hand_connections_style()
        )

        for i in range(len(hand_landmarks.landmark)):
            x = hand_landmarks.landmark[i].x
            y = hand_landmarks.landmark[i].y
            x_.append(x)
            y_.append(y)

        # Build feature vector logic mimicking train loop
        for i in range(len(hand_landmarks.landmark)):
            x = hand_landmarks.landmark[i].x
            y = hand_landmarks.landmark[i].y
            data_aux.append(x - min(x_))
            data_aux.append(y - min(y_))

        # Check vector width
        if len(data_aux) == 42:
            try:
                # Predict translation
                prediction = model.predict([np.asarray(data_aux)])
                probabilities = model.predict_proba([np.asarray(data_aux)])

                confidence = np.max(probabilities)
                prediction_buffer.append(prediction[0])

                if len(prediction_buffer) > buffer_size:
                    prediction_buffer.pop(0)

                # Majority voting
                if prediction_buffer.count(prediction[0]) >= 3:
                    predicted_character = prediction[0]
                else:
                    predicted_character = ""

                # Only accept prediction if confidence high enough
                if confidence < 0.80:
                    predicted_character = ""
                
                # Check timeframe limit for identical TTS reads
                if predicted_character != last_spoken:

                    #Clear old speech in queue
                    while not speech_queue.empty():
                        try:
                            speech_queue.get_nowait()
                        except:
                            break
                    
                    speech_queue.put(predicted_character)
                    last_spoken = predicted_character

            except ValueError:
                pass 

        # Visual indicator boundaries 
        if x_ and y_:
            x1 = int(min(x_) * W) - 10
            y1 = int(min(y_) * H) - 10
            x2 = int(max(x_) * W) + 10
            y2 = int(max(y_) * H) + 10

            cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 0, 0), 4)
            cv2.putText(frame, predicted_character, (x1, y1 - 10), cv2.FONT_HERSHEY_SIMPLEX, 1.3, (0, 255, 0), 3, cv2.LINE_AA)

    # Default Top screen header
    cv2.putText(frame, f"Sign Translation: {predicted_character}", (10, 40), cv2.FONT_HERSHEY_SIMPLEX, 1.0, (255, 0, 0), 2, cv2.LINE_AA)
    
    cv2.imshow('Live Sign Translation Engine', frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break       

cap.release()
speech_queue.put(None)
cv2.destroyAllWindows()
