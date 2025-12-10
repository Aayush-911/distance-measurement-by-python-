import cv2

# -------- Default values (works fine for demo) --------
KNOWN_WIDTH = 14     # average human face width in cm
FOCAL_LENGTH = 520   # approximate focal length for laptop webcams

def distance_to_camera(knownWidth, focalLength, perWidth):
    return (knownWidth * focalLength) / perWidth

cap = cv2.VideoCapture(0)
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades +
                                     "haarcascade_frontalface_default.xml")

while True:
    ret, frame = cap.read()
    if not ret:
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray, 1.3, 5)

    for (x, y, w, h) in faces:
        distance = distance_to_camera(KNOWN_WIDTH, FOCAL_LENGTH, w)

        cv2.putText(frame, f"Distance: {int(distance)} cm",
                    (x, y - 10),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.8, (0, 255, 0), 2)

        cv2.rectangle(frame, (x, y), (x + w, y + h),
                      (255, 0, 0), 2)

    cv2.imshow("Distance Measurement", frame)

    # press Q to quit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
