import csv
import cv2
import os


def is_number(s):
    try:
        int(s)
        return True
    except:
        return False


def takeImages():

    Id = input("Enter Your ID: ").strip()
    name = input("Enter Your Name: ").strip()

    # remove spaces
    name = name.replace(" ", "")

    if is_number(Id) and name.isalpha():

        cam = cv2.VideoCapture(0)

        harcascadePath = "haarcascade_default.xml"

        detector = cv2.CascadeClassifier(harcascadePath)

        sampleNum = 0

        # Create folders
        os.makedirs("TrainingImage", exist_ok=True)
        os.makedirs("StudentDetails", exist_ok=True)

        while True:

            ret, img = cam.read()

            if not ret:
                print("Camera not working")
                break

            gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

            faces = detector.detectMultiScale(
                gray,
                scaleFactor=1.3,
                minNeighbors=5,
                minSize=(30, 30)
            )

            for (x, y, w, h) in faces:

                sampleNum += 1

                cv2.rectangle(
                    img,
                    (x, y),
                    (x + w, y + h),
                    (10, 159, 255),
                    2
                )

                # FIXED FILE FORMAT
                fileName = f"TrainingImage{os.sep}{Id}.{name}.{sampleNum}.jpg"

                cv2.imwrite(
                    fileName,
                    gray[y:y + h, x:x + w]
                )

                cv2.imshow('Taking Images', img)

            if cv2.waitKey(1) & 0xFF == ord('q'):
                break

            elif sampleNum >= 100:
                break

        cam.release()
        cv2.destroyAllWindows()

        print(f"\nImages Saved for ID : {Id} Name : {name}")

        file_path = f"StudentDetails{os.sep}StudentDetails.csv"

        file_exists = os.path.isfile(file_path)

        with open(file_path, 'a', newline='') as csvFile:

            writer = csv.writer(csvFile)

            if not file_exists:
                writer.writerow(['Id', 'Name'])

            writer.writerow([Id, name])

    else:

        if not name.isalpha():
            print("Enter Alphabetical Name Only")

        if not is_number(Id):
            print("Enter Numeric ID Only")