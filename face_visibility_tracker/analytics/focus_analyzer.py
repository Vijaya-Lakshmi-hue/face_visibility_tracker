class FocusAnalyzer:

    def __init__(self):

        self.center_frames = 0
        self.total_frames = 0

        self.looking_away_events = 0

        self.previous_state = "CENTER"

    def update(
        self,
        direction
    ):

        if direction is None:
            return

        self.total_frames += 1

        if direction == "CENTER":

            self.center_frames += 1

        if (
            direction != "CENTER"
            and
            self.previous_state == "CENTER"
        ):

            self.looking_away_events += 1

        self.previous_state = direction

    def get_focus_percentage(self):

        if self.total_frames == 0:
            return 0

        return (
            self.center_frames
            /
            self.total_frames
        ) * 100

    def get_focus_score(self):

        focus_percentage = (
            self.get_focus_percentage()
        )

        penalty = (
            self.looking_away_events
            * 0.3
        )

        score = (
            focus_percentage
            - penalty
        )

        return max(
            0,
            round(score, 2)
        )