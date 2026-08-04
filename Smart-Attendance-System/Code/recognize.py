import datetime
import os
import time
import cv2
import pandas as pd


def recognize_attendence():

    recognizer = cv2.face.LBPHFaceRecognizer_create()

    recognizer.read(
        "TrainingImageLabel" + os.sep + "Trainner.yml"
    )

    harcascadePath = "haarcascade_default.xml"

    faceCascade = cv2.CascadeClassifier(harcascadePath)

    df = pd.read_csv(
        "StudentDetails" + os.sep + "StudentDetails.csv"
    )

    df['Id'] = df['Id'].astype(int)

    font = cv2.FONT_HERSHEY_SIMPLEX

    col_names = ['Id', 'Name', 'Date', 'Time']

    attendance = pd.DataFrame(columns=col_names)

    cam = cv2.VideoCapture(0)

    cam.set(3, 640)
    cam.set(4, 480)

    minW = 0.1 * cam.get(3)
    minH = 0.1 * cam.get(4)

    while True:

        ret, im = cam.read()

        if not ret:
            print("Failed to access camera")
            break

        gray = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY)

        faces = faceCascade.detectMultiScale(
            gray,
            scaleFactor=1.2,
            minNeighbors=5,
            minSize=(int(minW), int(minH))
        )

        for (x, y, w, h) in faces:

            cv2.rectangle(
                im,
                (x, y),
                (x + w, y + h),
                (10, 159, 255),
                2
            )

            Id, conf = recognizer.predict(
                gray[y:y + h, x:x + w]
            )

            confidence = round(100 - conf)

            aa = "Unknown"

            try:

                result = df.loc[df['Id'] == int(Id)]

                if not result.empty:
                    aa = result.iloc[0]['Name']

            except:
                pass

            if aa != "Unknown" and confidence > 50:

                ts = time.time()

                date = datetime.datetime.fromtimestamp(ts).strftime('%Y-%m-%d')

                timeStamp = datetime.datetime.fromtimestamp(ts).strftime('%H:%M:%S')

                if Id not in attendance['Id'].values:

                    attendance.loc[len(attendance)] = [
                        Id,
                        aa,
                        date,
                        timeStamp
                    ]

                display_text = f"{Id} - {aa}"

                color = (0, 255, 0)

            else:

                display_text = "Unknown"

                color = (0, 0, 255)

            cv2.putText(
                im,
                display_text,
                (x + 5, y - 5),
                font,
                1,
                color,
                2
            )

            cv2.putText(
                im,
                f"{confidence}%",
                (x + 5, y + h - 5),
                font,
                1,
                color,
                1
            )

        cv2.imshow('Attendance System', im)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    os.makedirs("Attendance", exist_ok=True)

    ts = time.time()

    date = datetime.datetime.fromtimestamp(ts).strftime('%Y-%m-%d')

    timeStamp = datetime.datetime.fromtimestamp(ts).strftime('%H-%M-%S')

    fileName = (
        "Attendance"
        + os.sep
        + "Attendance_"
        + date
        + "_"
        + timeStamp
        + ".csv"
    )

    attendance.to_csv(fileName, index=False)

    print("\nAttendance Saved Successfully")

    cam.release()

    cv2.destroyAllWindows()
    