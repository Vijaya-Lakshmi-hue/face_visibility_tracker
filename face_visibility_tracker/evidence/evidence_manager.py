import cv2
import os


class EvidenceManager:

    def __init__(self):

        os.makedirs(
            "evidence/screenshots",
            exist_ok=True
        )

    def save_absence(
        self,
        frame,
        count
    ):

        filename = (
            f"evidence/screenshots/"
            f"absence_{count}.jpg"
        )

        cv2.imwrite(
            filename,
            frame
        )

    def save_multiple_face(
        self,
        frame,
        count
    ):

        filename = (
            f"evidence/screenshots/"
            f"multiple_face_{count}.jpg"
        )

        cv2.imwrite(
            filename,
            frame
        )