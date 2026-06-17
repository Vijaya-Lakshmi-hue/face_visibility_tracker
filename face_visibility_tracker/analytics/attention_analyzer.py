class AttentionAnalyzer:

    def __init__(self):

        self.centered_frames = 0
        self.total_frames = 0

    def update(
        self,
        face_center_x,
        frame_center_x,
        tolerance
    ):

        self.total_frames += 1

        if (
            abs(
                face_center_x
                -
                frame_center_x
            )
            <= tolerance
        ):

            self.centered_frames += 1

    def get_score(self):

        if self.total_frames == 0:
            return 0

        return (
            self.centered_frames
            /
            self.total_frames
        ) * 100