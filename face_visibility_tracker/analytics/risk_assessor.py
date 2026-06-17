class RiskAssessor:

    @staticmethod
    def calculate(
        visibility,
        absence_count,
        multiple_face_events,
        focus_percentage,
        looking_away_events
    ):

        risk_score = 0

        if visibility < 85:
            risk_score += 2

        if visibility < 70:
            risk_score += 3

        risk_score += (
            absence_count * 1
        )

        risk_score += (
            multiple_face_events * 2
        )

        if focus_percentage < 75:
            risk_score += 2

        if focus_percentage < 50:
            risk_score += 3

        risk_score += (
            looking_away_events * 0.05
        )

        if risk_score <= 4:
            return "LOW"

        elif risk_score <= 8:
            return "MEDIUM"

        return "HIGH"