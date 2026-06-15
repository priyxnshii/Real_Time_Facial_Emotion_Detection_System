import cv2
from deepface import DeepFace
from datetime import datetime
import os
import csv

os.makedirs("logs",exist_ok=True)

# Load Face Detector
face_detector = cv2.CascadeClassifier(
    cv2.data.haarcascades +
    "haarcascade_frontalface_default.xml"
)

# Variables
frame_count = 0
current_emotion = "Detecting..."
confidence = 0.0


def detect_emotion(face_roi):
    try:
        result = DeepFace.analyze(
            face_roi,
            actions=["emotion"],
            enforce_detection=False
        )

        emotion = result[0]["dominant_emotion"]
        confidence = result[0]["emotion"][emotion]

        return emotion, confidence

    except Exception as e:
        print("Error:", e)
        return "Unknown", 0.0
    
def log_emotion(emotion, confidence,brightness):
    with open(csv_file,"a",newline="") as file:
        writer = csv.writer(file)

        writer.writerow([
            datetime.now(),
            emotion,
            round(confidence,2),
            round(brightness,2)
        ])
    
csv_file = "logs/emotion_log.csv"

if not os.path.exists(csv_file):
    with open(csv_file,"w",newline="") as file:
        writer = csv.writer(file)
        writer.writerow(
            ["timestamp","emotion","confidence","brightness"]
        )


cap = cv2.VideoCapture(0)

while True:

    success, frame = cap.read()

    if not success:
        print("Camera not detected")
        break

    frame_count += 1

    gray = cv2.cvtColor(
        frame,
        cv2.COLOR_BGR2GRAY
    )

    brightness = gray.mean()

    faces = face_detector.detectMultiScale(
        gray,
        scaleFactor=1.1,
        minNeighbors=5
    )

    for (x, y, w, h) in faces:

        face_roi = frame[y:y+h, x:x+w]

        # Analyze every 10th frame
        if frame_count % 10 == 0:
            current_emotion, confidence = detect_emotion(face_roi)

            log_emotion(current_emotion,confidence,brightness)

        # Draw rectangle
        cv2.rectangle(
            frame,
            (x, y),
            (x+w, y+h),
            (0, 255, 0),
            2
        )

        # Create label
        label = f"{current_emotion} ({confidence:.1f}%)"

        # Draw text
        cv2.putText(
            frame,
            label,
            (x, y-10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (0, 255, 0),
            2
        )

        brightness_text = f"Brightness: {brightness:.1f}"

        cv2.putText(
            frame,
            brightness_text,
            (x,y+h+30),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            (255,255,0),
            2
        )

    cv2.imshow(
        "Face Emotion Detection",
        frame
    )

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()