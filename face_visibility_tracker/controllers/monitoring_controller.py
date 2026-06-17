from detectors.face_detector import FaceDetector
from detectors.head_pose_detector import HeadPoseDetector

from analytics.visibility_analyzer import VisibilityAnalyzer
from analytics.attention_analyzer import AttentionAnalyzer
from analytics.focus_analyzer import FocusAnalyzer


class MonitoringController:

    def __init__(self):

        self.face_detector = (
            FaceDetector()
        )

        self.head_pose = (
            HeadPoseDetector()
        )

        self.visibility = (
            VisibilityAnalyzer()
        )

        self.attention = (
            AttentionAnalyzer()
        )

        self.focus = (
            FocusAnalyzer()
        )