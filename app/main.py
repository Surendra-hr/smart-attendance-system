import sys
import os

# Add project root directory to Python path
ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

if ROOT_DIR not in sys.path:
    sys.path.append(ROOT_DIR)

import cv2
import numpy as np

from models.yolo import detect_faces
from models.facenet import get_embedding
from utils.face_utils import recognize_face
from utils.attendance_logic import mark_attendance


def main():

    # Open webcam
    cap = cv2.VideoCapture(0)

    if not cap.isOpened():
        print("❌ Error: Could not access camera")
        return

    print("✅ System active. Press 'q' to close")

    while True:

        # Read frame
        ret, frame = cap.read()

        if not ret:
            break

        # Detect faces
        faces = detect_faces(frame)

        # Process each detected face separately
        for (x1, y1, x2, y2) in faces:

            # Convert coordinates to integer
            x1, y1, x2, y2 = map(int, [x1, y1, x2, y2])

            # Crop face image
            face_img = frame[y1:y2, x1:x2]

            # Skip invalid face
            if face_img.size == 0:
                continue

            try:

                # Generate embedding
                embedding = get_embedding(face_img)

                if embedding is None:
                    continue

                # Flatten embedding
                embedding = embedding.flatten()

                # Recognize person
                name = recognize_face(embedding)

            except Exception as e:

                print("Recognition Error:", e)
                name = "Unknown"

            # Mark attendance
            if name != "Unknown":
                mark_attendance(name)

            # Green for known face
            # Red for unknown face
            color = (0, 255, 0) if name != "Unknown" else (0, 0, 255)

            # Draw rectangle
            cv2.rectangle(
                frame,
                (x1, y1),
                (x2, y2),
                color,
                2
            )

            # Display name
            cv2.putText(
                frame,
                name,
                (x1, y1 - 10),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                color,
                2
            )

        # Show output window
        cv2.imshow("Smart Attendance System", frame)

        # Press q to exit
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    # Release resources
    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()