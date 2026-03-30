import cv2
import face_recognition
import os
import numpy as np

from core.config import FACE_DB_PATH


# ==========================
# LOAD KNOWN FACES
# ==========================

def load_known_faces():

    encodings = []
    names = []

    if not os.path.exists(FACE_DB_PATH):
        os.makedirs(FACE_DB_PATH)

    for file in os.listdir(FACE_DB_PATH):

        path = os.path.join(FACE_DB_PATH, file)

        image = face_recognition.load_image_file(path)

        face_encoding = face_recognition.face_encodings(image)

        if face_encoding:

            encodings.append(face_encoding[0])

            names.append(file.split(".")[0])

    return encodings, names


# ==========================
# REGISTER NEW FACE
# ==========================

def register_face(name):

    cam = cv2.VideoCapture(0)

    print("Look at camera...")

    ret, frame = cam.read()

    if ret:

        path = os.path.join(

            FACE_DB_PATH,

            f"{name}.jpg"

        )

        cv2.imwrite(path, frame)

        print("Face saved:", path)

    cam.release()
    cv2.destroyAllWindows()


# ==========================
# FACE LOGIN
# ==========================

def face_login():

    known_encodings, known_names = load_known_faces()

    if not known_encodings:

        print("No faces registered")

        return False


    cam = cv2.VideoCapture(0)

    print("Scanning face...")

    while True:

        ret, frame = cam.read()

        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        faces = face_recognition.face_locations(rgb)

        encodings = face_recognition.face_encodings(rgb, faces)


        for encoding in encodings:

            matches = face_recognition.compare_faces(

                known_encodings,

                encoding

            )

            if True in matches:

                index = matches.index(True)

                name = known_names[index]

                print("Welcome", name)

                cam.release()

                cv2.destroyAllWindows()

                return True


        cv2.imshow("ARES FACE LOGIN", frame)

        if cv2.waitKey(1) == 27:

            break


    cam.release()
    cv2.destroyAllWindows()

    return False