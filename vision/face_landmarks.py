import cv2
import mediapipe as mp

mp_face_mesh = mp.solutions.face_mesh
mp_drawing = mp.solutions.drawing_utils

face_mesh = mp_face_mesh.FaceMesh(
    refine_landmarks=False,
    max_num_faces=1,
    min_detection_confidence=0.8,
    min_tracking_confidence=0.8
)

def get_landmarks_from_frame(frame):
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = face_mesh.process(rgb)

    if results.multi_face_landmarks:
        return results.multi_face_landmarks[0], frame
    return None, frame

def draw_landmarks(frame, face_landmarks_obj):
    mp_drawing.draw_landmarks(
        frame,
        face_landmarks_obj,
        mp_face_mesh.FACEMESH_TESSELATION,
        mp_drawing.DrawingSpec(thickness=1, circle_radius=1),
        mp_drawing.DrawingSpec(color=(0, 255, 0))
    )