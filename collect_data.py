import os
import cv2

# Directory to save the collected images
DATA_DIR = './data'
if not os.path.exists(DATA_DIR):
    os.makedirs(DATA_DIR)

print("=== Sign Language Data Collector ===")
class_name = input("Enter the name of the sign you want to collect (e.g., Hello, Yes, No): ")

class_dir = os.path.join(DATA_DIR, class_name)
if not os.path.exists(class_dir):
    os.makedirs(class_dir)

print(f"\n[INFO] Starting webcam for '{class_name}'...")
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("[ERROR] Cannot access webcam.")
    exit()

# Number of images to capture per sign
dataset_size = 200

while True:
    ret, frame = cap.read()
    if not ret:
        continue
    
    cv2.putText(frame, f'Sign: {class_name}', (20, 40), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 0, 0), 2, cv2.LINE_AA)
    cv2.putText(frame, 'Get ready! Press "S" to Start or "Q" to Quit', (20, 80), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2, cv2.LINE_AA)
    cv2.imshow('Data Collector', frame)
    
    key = cv2.waitKey(1)
    if key == ord('s') or key == ord('S'):
        break
    elif key == ord('q') or key == ord('Q'):
        print("[INFO] Exiting...")
        cap.release()
        cv2.destroyAllWindows()
        exit()

print(f"[INFO] Capturing {dataset_size} images. Please move your hand slightly for variation...")
counter = 0
while counter < dataset_size:
    ret, frame = cap.read()
    if not ret:
        continue
        
    cv2.putText(frame, f'Capturing: {counter}/{dataset_size}', (20, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2, cv2.LINE_AA)
    cv2.imshow('Data Collector', frame)
    cv2.waitKey(20) # Small delay to get slightly different frames
    
    cv2.imwrite(os.path.join(class_dir, f'{counter}.jpg'), frame)
    counter += 1

print(f"[SUCCESS] Finished capturing data for '{class_name}'.")
cap.release()
cv2.destroyAllWindows()
