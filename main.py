import cv2 as cv
import os
import mediapipe as mp
import numpy as np


BaseOptions = mp.tasks.BaseOptions
FaceDetector = mp.tasks.vision.FaceDetector
FaceDetectorOptions = mp.tasks.vision.FaceDetectorOptions
VisionRunningMode = mp.tasks.vision.RunningMode


model_path = './models/blaze_face_short_range.tflite'

options = FaceDetectorOptions(
    base_options=BaseOptions(model_asset_path=model_path),
    running_mode=VisionRunningMode.IMAGE
)


def detect_faces(frame):
    mp_image = mp.Image(image_format = mp.ImageFormat.SRGB, data=frame)


    with FaceDetector.create_from_options(options) as detector:
        face_dector_result = detector.detect(mp_image)

    for detector in face_dector_result.detections:
        bbox = detector.bounding_box
        x, y, w , h = bbox.origin_x, bbox.origin_y, bbox.width, bbox.height
        roi = frame[y:y+h, x:x+w] 
        blurred = cv.blur(roi, (50,50))
        frame[y:y+h, x:x+w] = blurred
#read im


cap = cv.VideoCapture(0)

while True: 
    ret, frame = cap.read()
    if ret:
        detect_faces(frame)
        cv.imshow('frame', frame)
        if cv.waitKey(1) == ord('q'):
            break

blurred = 0;




cv.waitKey(0)