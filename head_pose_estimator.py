def estimate_head_turn(landmarks):
    LEFT_CHEEK = 234
    RIGHT_CHEEK = 454
    NOSE = 1

    left_x = landmarks[LEFT_CHEEK].x
    right_x = landmarks[RIGHT_CHEEK].x
    nose_x = landmarks[NOSE].x

    face_width = right_x - left_x
    center = (left_x + right_x) / 2

    if nose_x < center - face_width * 0.1:
        return "Head Turned Left"
    elif nose_x > center + face_width * 0.1:
        return "Head Turned Right"
    else:
        return "Head Center"