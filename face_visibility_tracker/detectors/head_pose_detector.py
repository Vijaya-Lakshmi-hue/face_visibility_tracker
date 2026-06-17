import cv2
import mediapipe as mp


class HeadPoseDetector:

    def __init__(self):

        self.mp_face_mesh = (
            mp.solutions.face_mesh
        )

        self.face_mesh = (
            self.mp_face_mesh.FaceMesh(
                static_image_mode=False,
                max_num_faces=1,
                refine_landmarks=True,
                min_detection_confidence=0.5,
                min_tracking_confidence=0.5
            )
        )

    def get_direction(
        self,
        frame
    ):

        rgb = cv2.cvtColor(
            frame,
            cv2.COLOR_BGR2RGB
        )

        results = (
            self.face_mesh.process(
                rgb
            )
        )

        if not results.multi_face_landmarks:
            return None

        landmarks = (
            results
            .multi_face_landmarks[0]
            .landmark
        )

        left_eye = landmarks[33]
        right_eye = landmarks[263]
        nose = landmarks[1]

        eye_mid_x = (
            left_eye.x +
            right_eye.x
        ) / 2

        nose_offset = (
            nose.x -
            eye_mid_x
        )

        if nose_offset < -0.03:

            return "LEFT"

        elif nose_offset > 0.03:

            return "RIGHT"

        return "CENTER"