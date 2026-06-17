import cv2
import time

from detectors.head_pose_detector import (
    HeadPoseDetector
)

from analytics.focus_analyzer import (
    FocusAnalyzer
)
from detectors.face_detector import FaceDetector

from analytics.visibility_analyzer import VisibilityAnalyzer
from analytics.attention_analyzer import AttentionAnalyzer
from analytics.compliance_calculator import ComplianceCalculator
from analytics.risk_assessor import RiskAssessor
from analytics.event_tracker import EventTracker

from logging_system.csv_logger import CSVLogger
from logging_system.json_reporter import JSONReporter

from evidence.evidence_manager import EvidenceManager

from visualization.graph_generator import GraphGenerator
from reporting.pdf_generator import PDFGenerator

last_graph_sample = time.time()
face_detector = FaceDetector()
visibility = VisibilityAnalyzer()
attention = AttentionAnalyzer()
focus_detector = HeadPoseDetector()

focus_analyzer = FocusAnalyzer()
event_tracker = EventTracker()

csv_logger = CSVLogger(
    "reports/session_log.csv"
)

evidence = EvidenceManager()

cap = cv2.VideoCapture(0)

session_start = time.time()
previous_time = time.time()
last_face_seen = time.time()

grace_period = 1
ATTENTION_TOLERANCE = 0.10

absence_start = None
multiple_face_start = None
looking_away_start = None

absence_screenshot = False
multiple_face_screenshot = False

visibility_history = []
attention_history = []

while True:

    success, frame = cap.read()

    if not success:
        continue

    current_time = time.time()

    elapsed = current_time - previous_time
    previous_time = current_time

    faces = face_detector.detect(frame)
    direction = (
        focus_detector.get_direction(
            frame
        )
    )

    focus_analyzer.update(
        direction
    )
    if direction in [
        "LEFT",
        "RIGHT"
    ]:

        if looking_away_start is None:

            looking_away_start = current_time

    else:

        looking_away_start = None
    

    face_count = len(faces)
    multiple_faces = face_count > 1

    face_present = False

    if face_count > 0:

        face_present = True
        last_face_seen = time.time()

        for (x, y, w, h) in faces:

            cv2.rectangle(
                frame,
                (x, y),
                (x + w, y + h),
                (0, 255, 0),
                2
            )

            frame_center_x = frame.shape[1] // 2
            face_center_x = x + (w // 2)

            attention.update(
                face_center_x,
                frame_center_x,
                frame.shape[1] * ATTENTION_TOLERANCE
            )

    elif time.time() - last_face_seen < grace_period:
        face_present = True

    if not face_present:

        if absence_start is None:
            absence_start = current_time

    else:

        if absence_start is not None:

            duration = current_time - absence_start

            event_tracker.add_absence(
                absence_start - session_start,
                current_time - session_start,
                duration
            )

            absence_start = None
            absence_screenshot = False

    if multiple_faces:

        if multiple_face_start is None:
            multiple_face_start = current_time

    else:

        if multiple_face_start is not None:

            duration = current_time - multiple_face_start
            if duration >2:
                event_tracker.add_multiple_face(
                    multiple_face_start - session_start,
                    current_time - session_start,
                    duration
                )

            multiple_face_start = None
            multiple_face_screenshot = False

    if absence_start is not None:

        absence_duration = current_time - absence_start

        if absence_duration > 5 and not absence_screenshot:

            evidence.save_absence(
                frame,
                event_tracker.absence_count + 1
            )

            absence_screenshot = True

    if multiple_faces:

        if (
            multiple_face_start is not None
            and
            current_time - multiple_face_start > 2
            and
            not multiple_face_screenshot
        ):

            evidence.save_multiple_face(
                frame,
                event_tracker.multiple_face_events + 1
            )

            multiple_face_screenshot = True

    visibility.update(
        face_present,
        elapsed
    )

    percentage = visibility.get_percentage()
    
    attention_score = attention.get_score()

    focus_percentage = (
        focus_analyzer.get_focus_percentage()
    )

    focus_score = (
        focus_analyzer.get_focus_score()
    )
    if(current_time - last_graph_sample >=1):
        visibility_history.append(percentage)

        attention_history.append(attention_score)

        last_graph_sample = current_time

    compliance_score = ComplianceCalculator.calculate(
        percentage,
        attention_score,
        focus_percentage,
        event_tracker.absence_count,
        event_tracker.multiple_face_events,
        focus_analyzer.looking_away_events
    )

    risk = RiskAssessor.calculate(
        percentage,
        event_tracker.absence_count,
        event_tracker.multiple_face_events,
        focus_percentage,
        focus_analyzer.looking_away_events
    )

    alerts = []

    if multiple_faces:
        alerts.append("MULTIPLE FACE DETECTED")

    if absence_start is not None:
        alerts.append("CANDIDATE ABSENT")

    if attention_score < 60:
        alerts.append("LOW ATTENTION")
    if (
        looking_away_start is not None
        and 
        current_time - looking_away_start > 3
    ):

        alerts.append(
            "LOOKING AWAY"
        )

    status = (
        "VISIBLE"
        if face_present
        else "ABSENT"
    )

    csv_logger.log(
        round(
            current_time - session_start,
            2
        ),
        status
    )
    
    cv2.putText(
        frame,
        status,
        (20, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (0, 255, 0) if face_present else (0, 0, 255),
        2
    )

    cv2.putText(
        frame,
        f"Visibility: {percentage:.2f}%",
        (20, 80),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.6,
        (255, 255, 255),
        2
    )

    cv2.putText(
        frame,
        f"Risk: {risk}",
        (20, 120),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.6,
        (255, 255, 255),
        2
    )

    cv2.putText(
        frame,
        f"Faces: {face_count}",
        (20, 160),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.6,
        (255, 255, 255),
        2
    )

    cv2.putText(
        frame,
        f"Absences: {event_tracker.absence_count}",
        (20, 200),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.6,
        (255, 255, 255),
        2
    )

    cv2.putText(
        frame,
        f"MultiFace: {event_tracker.multiple_face_events}",
        (20, 240),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.6,
        (255, 255, 255),
        2
    )

    cv2.putText(
        frame,
        f"Attention: {attention_score:.1f}%",
        (20, 280),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.6,
        (255, 255, 255),
        2
    )
    cv2.putText(
        frame,
        f"Focus: {focus_percentage:.1f}%",
        (20, 360),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.6,
        (255, 255, 255),
        2
    )

    cv2.putText(
        frame,
        f"Direction: {direction}",
        (20, 400),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.6,
        (255, 255, 255),
        2
    )

    cv2.putText(
        frame,
        f"Away Events: {focus_analyzer.looking_away_events}",
        (20, 440),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.6,
        (255, 255, 255),
        2
    )

    cv2.putText(
        frame,
        f"Compliance: {compliance_score:.1f}",
        (20, 320),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.6,
        (255, 255, 255),
        2
    )

    y_position = 500

    for alert in alerts:

        cv2.putText(
            frame,
            f"ALERT: {alert}",
            (20, y_position),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            (0, 0, 255),
            2
        )

        y_position += 40

    cv2.imshow(
        "Face Visibility Tracker",
        frame
    )

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

report = {

    "visibility_percentage":
        round(
            visibility.get_percentage(),
            2
        ),

    "attention_score":
        round(
            attention.get_score(),
            2
        ),

    "compliance_score":
        compliance_score,

    "risk_level":
        risk,

    "absence_count":
        event_tracker.absence_count,

    "multiple_face_events":
        event_tracker.multiple_face_events,

    "longest_absence_seconds":
        round(
            event_tracker.longest_absence,
            2
        ),

    "average_absence_seconds":
        round(
            event_tracker.get_average_absence(),
            2
        ),

    "timeline":
        event_tracker.timeline,

    "focus_percentage":
        round(
            focus_percentage,
            2
        ),

    "focus_score":
        round(
            focus_score,
            2
        ),

    "looking_away_events":
        focus_analyzer.looking_away_events,
}

JSONReporter.save(
    report,
    "reports/report.json"
)

GraphGenerator.generate_visibility_graph(
    visibility_history,
    "reports/visibility_graph.png"
)

GraphGenerator.generate_attention_graph(
    attention_history,
    "reports/attention_graph.png"
)

PDFGenerator.generate(
    report,
    "reports/interview_report.pdf"
)

csv_logger.close()

cap.release()

cv2.destroyAllWindows()
