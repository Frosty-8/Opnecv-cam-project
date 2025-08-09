def get_eye_landmarks(landmarks, indices):
    return [(landmarks[i].x, landmarks[i].y) for i in indices]

def estimate_gaze_direction(landmarks):
    LEFT_EYE = [33, 133]
    RIGHT_EYE = [362, 263]

    left_eye = get_eye_landmarks(landmarks, LEFT_EYE)
    right_eye = get_eye_landmarks(landmarks, RIGHT_EYE)

    left_center = sum([x for x, _ in left_eye]) / len(left_eye)
    right_center = sum([x for x, _ in right_eye]) / len(right_eye)
    gaze_center = (left_center + right_center) / 2

    if gaze_center < 0.55:
        return "Looking Left"
    elif gaze_center > 0.55:
        return "Looking Right"
    else:
        return "Looking Center"