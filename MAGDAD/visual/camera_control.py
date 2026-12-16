import time
import cv2
import numpy as np
OPENCV_LOG_LEVEL=0

def check_cameras_available():
        all_camera_idx_available = []

        for camera_idx in range(10):
            cam = cv2.VideoCapture(camera_idx)
            if cam.isOpened():
                print(f'Camera index available: {camera_idx}')
                all_camera_idx_available.append(camera_idx)
                cam.release()

#open camera on video
def open_camera_video(n):
    cap = cv2.VideoCapture(n) #webcam
    cap.set(3,1280)
    cap.set(4,720)

    while True:
        success, img = cap.read()
        cv2.imshow('Image',img)

        if cv2.waitKey(1) == 32: #ord(" "):
            break

def take_a_picture(name):
    cam = cv2.VideoCapture(1)
    # Capture one frame
    ret, frame = cam.read()

    if ret:
        cv2.imshow("Captured", frame)
        cv2.imwrite(str(name) + ".png", frame)
        print("image captured")
        cv2.waitKey(0)
        cv2.destroyWindow("Captured")
    else:
        print("Failed to capture image.")

    cam.release()
    return


def take_n_pictures(n, name):
    cam = cv2.VideoCapture(1)
    # Capture one frame
    for i in range(n):
        print("Start")
        ret, frame = cam.read()
        if ret:
            cv2.imshow("Captured", frame)
            cv2.imwrite(str(name) + str(i) + ".png", frame)
            print("image captured" + str(name) + str(i))
            cv2.waitKey(0)
            cv2.destroyWindow("Captured")
        else:
            print("Failed to capture image")
    print("End")
    cam.release()
    return



def take_n_pictures_no_click(n, name):
    cam = cv2.VideoCapture(1)
    # Capture one frame
    for i in range(n):
        print("Start")
        ret, frame = cam.read()
        if ret:
            cv2.imshow("Captured", frame)
            cv2.imwrite(str(name) + str(i) + ".png", frame)
            print("image captured" + str(name) + str(i))
            time.sleep(2)
            cv2.destroyWindow("Captured")
        else:
            print("Failed to capture image")
    print("End")
    cam.release()
    return