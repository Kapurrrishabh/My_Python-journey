import face_recognition
import cv2
import numpy as np
import csv
import datetime

# Initialize video capture
video_capture = cv2.VideoCapture(0)

# Load known images and get their face encodings
def get_face_encoding(image_path):
    # Load the image
    image = face_recognition.load_image_file(image_path)
    # Detect face encodings
    face_encodings = face_recognition.face_encodings(image)
    if face_encodings:
        return face_encodings[0]
    else:
        print(f"No face encodings found in the image: {image_path}")
        return None

# Load known faces
rishabh_encoding = get_face_encoding("face recognition/known faces/rishabh.png")
aditya_encoding = get_face_encoding("face recognition/known faces/aditya.png")

known_face_encodings = [rishabh_encoding, aditya_encoding]
known_face_names = ["rishabh", "aditya"]

# Prepare to record attendance
now = datetime.datetime.now()
current_date = now.strftime("%y-%m-%d")
attendance_file = f"{current_date}.csv"

# Open the CSV file for writing
with open(attendance_file, "w+", newline="") as f:
    lnwriter = csv.writer(f)
    lnwriter.writerow(["Name", "Timestamp"])  # Write header

    while True:
        # Capture frame-by-frame
        ret, frame = video_capture.read()
        if not ret:
            break

        # Resize frame for faster processing
        small_frame = cv2.resize(frame, (0, 0), fx=0.25, fy=0.25)
        rgb_small_frame = cv2.cvtColor(small_frame, cv2.COLOR_BGR2RGB)

        # Find all face locations and encodings in the current frame
        face_locations = face_recognition.face_locations(rgb_small_frame)
        face_encodings = face_recognition.face_encodings(rgb_small_frame, face_locations)

        # Loop through each face found in the frame
        for face_encoding in face_encodings:
            # Check if the face matches any known faces
            matches = face_recognition.compare_faces(known_face_encodings, face_encoding)
            name = "Unknown"

            
            face_distances = face_recognition.face_distance(known_face_encodings, face_encoding)
            best_match_index = np.argmin(face_distances)

            if matches[best_match_index]:
                name = known_face_names[best_match_index]
                # Record attendance
                lnwriter.writerow([name, now.strftime("%Y-%m-%d %H:%M:%S")])
                # print(f"Attendance recorded for: {name}")

            # Display the name on the frame
            cv2.rectangle(frame, (0, 0), (300, 150), (255, 255, 255), cv2.FILLED)
            cv2.putText(frame, name, (20, 70), cv2.FONT_HERSHEY_SIMPLEX, 2, (0, 0, 0), 2)

       
        cv2.imshow("Attendance", frame)

       
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

video_capture.release()
cv2.destroyAllWindows()