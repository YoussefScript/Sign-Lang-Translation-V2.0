import os
import pickle
import mediapipe as mp
import cv2
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

DATA_DIR = './data'

# Initialize MediaPipe Hands module
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(static_image_mode=True, min_detection_confidence=0.3)

data = []
labels = []

if not os.path.exists(DATA_DIR) or len(os.listdir(DATA_DIR)) == 0:
    print("[ERROR] No data directory found. Please run 'collect_data.py' first.")
    exit()

print("[INFO] Extracting hand landmarks from images. This may take a moment...")

# Read collected dataset
for class_name in os.listdir(DATA_DIR):
    class_dir = os.path.join(DATA_DIR, class_name)
    if not os.path.isdir(class_dir):
        continue
        
    for img_path in os.listdir(class_dir):
        img_full_path = os.path.join(class_dir, img_path)
        img = cv2.imread(img_full_path)
        if img is None:
            continue
            
        img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        results = hands.process(img_rgb)
        
        # If hands are found in the image
        if results.multi_hand_landmarks:
            data_aux = []
            x_ = []
            y_ = []

            # We'll just extract features for the first hand detected
            hand_landmarks = results.multi_hand_landmarks[0]
            
            # Extract x and y coordinates
            for i in range(len(hand_landmarks.landmark)):
                x = hand_landmarks.landmark[i].x
                y = hand_landmarks.landmark[i].y
                x_.append(x)
                y_.append(y)

            # Normalize coordinates relative to min x, y for scale/position invariance
            for i in range(len(hand_landmarks.landmark)):
                x = hand_landmarks.landmark[i].x
                y = hand_landmarks.landmark[i].y
                data_aux.append(x - min(x_))
                data_aux.append(y - min(y_))

            # Store in our dataset if exactly 42 coordinates (21 landmarks * (x, y))
            if len(data_aux) == 42:
                data.append(data_aux)
                labels.append(class_name)

print(f"[SUCCESS] Extracted features for {len(data)} hand pose samples.")

if len(data) == 0:
    print("[ERROR] No valid hand landmarks were detected. Please run collect_data.py again with clearer hands.")
    exit()

# Convert to arrays and split dataset
x = np.asarray(data)
y = np.asarray(labels)

if len(set(y)) < 2:
    print("[ERROR] You need at least 2 different signs to train.")
    exit()

x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.2, shuffle=True, stratify=y)

print("[INFO] Training Random Forest Classifier...")
model = RandomForestClassifier(n_estimators=200, random_state=42)
model.fit(x_train, y_train)

# Evaluate model
y_predict = model.predict(x_test)
score = accuracy_score(y_predict, y_test)

print(f"\n[INFO] Model trained successfully! Accuracy: {score * 100:.2f}%")

# Save model
model_filename = 'model.p'
with open(model_filename, 'wb') as f:
    pickle.dump({'model': model}, f)
print(f"[SUCCESS] Model saved to '{model_filename}'.")
