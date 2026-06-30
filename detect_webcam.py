import cv2
import winsound
from ultralytics import YOLO

# Load model using relative path
model = YOLO('best.pt') 

cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # Perform inference
    results = model.predict(source=frame, conf=0.7)

    # Check if any detection occurred (fire/smoke)
    # The 'boxes' object contains detection data
    if len(results[0].boxes) > 0:
        # Trigger alarm asynchronously (non-blocking)
        # SND_ASYNC ensures the video doesn't freeze during the sound
        winsound.PlaySound('alarm.wav', winsound.SND_FILENAME | winsound.SND_ASYNC)

    # Display results
    annotated_frame = results[0].plot()
    cv2.imshow('Fire and Smoke Detection', annotated_frame)

    if cv2.waitKey(1) == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()