class ComplianceCalculator:

    @staticmethod
    def calculate(
        visibility,
        attention,
        focus,
        absence_count,
        multiple_face_events,
        looking_away_events
    ):

        score = (

            visibility * 0.40

            +

            attention * 0.25

            +

            focus * 0.35
        )

        score -= (
            absence_count * 2
        )

        score -= (
            multiple_face_events * 4
        )

        score -= (
            looking_away_events * 0.2
        )

        score = max(
            0,
            min(
                100,
                score
            )
        )

        return round(
            score,
            2
        )