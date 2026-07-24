from fastapi import FastAPI
from pydantic import BaseModel

import cv2
import base64
import numpy as np

import mediapipe as mp

app = FastAPI()

detector = mp.solutions.face_detection.FaceDetection(
    min_detection_confidence=0.7
)


class FaceRequest(BaseModel):
    image: str


@app.post("/detect")
def detect_face(data: FaceRequest):
    try:
        image_data = data.image.split(",")[1]
        decoded = base64.b64decode(image_data)
        np_array = np.frombuffer(decoded, np.uint8)
        image = cv2.imdecode(np_array, cv2.IMREAD_COLOR)

        rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
        results = detector.process(rgb)

        if results.detections:
            return {
                "success": True,
                "message": "Face Detected"
            }

        return {
            "success": False,
            "message": "No Face Found"
        }
    except Exception as e:
        return {
            "success": False,
            "message": str(e)
        }


# from fastapi import FastAPI
# from pydantic import BaseModel

# app = FastAPI()


# class FaceRequest(BaseModel):
#     image: str


#     @app.get("/")
#     def home():
#         return {
#     "message": "Face Service Running"
# }


# @app.post("/detect")
# def detect_face(data: FaceRequest):

#         print("Received Image:", data.image)

#         # Temporary testing mode
#         return {
#     "success": True,
#     "message": "Face Detected (Testing Mode)"
# }