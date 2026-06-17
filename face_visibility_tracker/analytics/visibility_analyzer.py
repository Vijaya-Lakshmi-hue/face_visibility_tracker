class VisibilityAnalyzer:

    def __init__(self):

        self.visible_time = 0
        self.total_time = 0

    def update(
        self,
        face_present,
        elapsed
    ):

        self.total_time += elapsed

        if face_present:
            self.visible_time += elapsed

    def get_percentage(self):

        if self.total_time == 0:
            return 0

        return (
            self.visible_time
            / self.total_time
        ) * 100