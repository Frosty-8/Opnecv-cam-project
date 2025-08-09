import cv2
from utils.logger import log_event
from gaze_analyzer import estimate_gaze_direction
from head_pose_estimator import estimate_head_turn
from vision.face_landmarks import get_landmarks_from_frame, draw_landmarks

def run_attention_tracker():
    cap = cv2.VideoCapture(0)

    while True:
        success, frame = cap.read()
        if not success:
            break

        face_landmarks_obj, annotated_frame = get_landmarks_from_frame(frame)

        if face_landmarks_obj:
            # draw_landmarks(annotated_frame, face_landmarks_obj)

            landmark_list = face_landmarks_obj.landmark

            gaze = estimate_gaze_direction(landmark_list)
            head = estimate_head_turn(landmark_list)

            if gaze != "Looking Center":
                log_event(gaze)
            if head != "Head Center":
                log_event(head)

            cv2.putText(annotated_frame, f"Gaze: {gaze}", (30, 30),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)
            cv2.putText(annotated_frame, f"Head: {head}", (30, 60),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)

        cv2.imshow("Cheat Detector", annotated_frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    run_attention_tracker()