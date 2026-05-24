import cv2
import os

name = input("Enter your name: ")

# Ensure embeddings folder exists
os.makedirs("embeddings", exist_ok=True)

cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("❌ Camera not working")
    exit()

print("Press SPACE to capture your face")

while True:
    ret, frame = cap.read()

    if not ret:
        print("❌ Failed to read camera")
        break

    cv2.imshow("Register Face", frame)

    key = cv2.waitKey(1)

    if key == 32:  # SPACE key
        file_path = f"embeddings/{name}.jpg"
        cv2.imwrite(file_path, frame)
        print(f"✅ Face saved at {file_path}")
        break

    elif key == 27:  # ESC key
        print("❌ Cancelled")
        break

cap.release()
cv2.destroyAllWindows()