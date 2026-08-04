import os
import check_camera
import capture_image
import train_image
import recognize


def title_bar():

    os.system('cls' if os.name == 'nt' else 'clear')

    print("\n\t***** Face Recognition Attendance System *****\n")


def checkCamera():

    try:

        check_camera.camer()

    except Exception as e:

        print("\nError in Camera Module:")
        print(e)

    input("\nPress Enter to return to Main Menu...")


def CaptureFaces():

    try:

        capture_image.takeImages()

    except Exception as e:

        print("\nError in Capture Module:")
        print(e)

    input("\nPress Enter to return to Main Menu...")


def Trainimages():

    try:

        train_image.TrainImages()

    except Exception as e:

        print("\nError in Training Module:")
        print(e)

    input("\nPress Enter to return to Main Menu...")


def recognizeFaces():

    try:

        recognize.recognize_attendence()

    except Exception as e:

        print("\nError in Recognition Module:")
        print(e)

    input("\nPress Enter to return to Main Menu...")


def mainMenu():

    while True:

        title_bar()

        print("********** WELCOME MENU **********")
        print("[1] Check Camera")
        print("[2] Capture Faces")
        print("[3] Train Images")
        print("[4] Recognize & Attendance")
        print("[5] Auto Mail")
        print("[6] Quit")

        try:

            choice = input("\nEnter Choice: ").strip()

            if not choice.isdigit():

                print("\nPlease enter a valid number.")
                input("Press Enter to continue...")
                continue

            choice = int(choice)

            if choice == 1:

                checkCamera()

            elif choice == 2:

                CaptureFaces()

            elif choice == 3:

                Trainimages()

            elif choice == 4:

                recognizeFaces()

            elif choice == 5:

                try:

                    os.system("python automail.py")

                except Exception as e:

                    print("\nError in Auto Mail:")
                    print(e)

                input("\nPress Enter to continue...")

            elif choice == 6:

                print("\nThank You for Using the System.")
                break

            else:

                print("\nInvalid Choice. Please enter between 1 to 6.")
                input("Press Enter to continue...")

        except Exception as e:

            print("\nUnexpected Error:")
            print(e)

            input("\nPress Enter to continue...")


if __name__ == "__main__":

    mainMenu()