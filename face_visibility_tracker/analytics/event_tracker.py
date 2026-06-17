class EventTracker:

    def __init__(self):

        self.absence_count = 0
        self.multiple_face_events = 0

        self.timeline = []

        self.longest_absence = 0

        self.absence_durations = []

    def get_severity(self, duration):

        if duration < 5:
            return "LOW"

        elif duration < 15:
            return "MEDIUM"

        return "HIGH"

    def add_absence(
        self,
        start,
        end,
        duration
    ):

        self.absence_count += 1

        self.absence_durations.append(
            duration
        )

        self.longest_absence = max(
            self.longest_absence,
            duration
        )

        self.timeline.append(
            {
                "event": "ABSENT",
                "start": round(start, 2),
                "end": round(end, 2),
                "duration": round(duration, 2),
                "severity": self.get_severity(duration)
            }
        )

    def add_multiple_face(
        self,
        start,
        end,
        duration
    ):

        self.multiple_face_events += 1

        self.timeline.append(
            {
                "event": "MULTIPLE_FACE",
                "start": round(start, 2),
                "end": round(end, 2),
                "duration": round(duration, 2),
                "severity": self.get_severity(duration)
            }
        )

    def get_average_absence(self):

        if not self.absence_durations:
            return 0

        return (
            sum(self.absence_durations)
            /
            len(self.absence_durations)
        )