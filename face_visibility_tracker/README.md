# Face Visibility Tracker

AI-powered candidate monitoring system developed using OpenCV, MediaPipe, and Python.

## Overview

Face Visibility Tracker is an interview monitoring solution that tracks candidate visibility throughout a session and generates analytical reports.

The system measures:

- Face Visibility Percentage
- Attention Score
- Focus Score
- Looking Away Events
- Absence Events
- Multiple Face Detection Events
- Compliance Score
- Risk Level

It also generates:

- Session Logs (CSV)
- JSON Reports
- PDF Reports
- Visibility Trend Graphs
- Attention Trend Graphs
- Evidence Screenshots

---

## Features

### Face Detection

Detects candidate faces in real-time using MediaPipe.

### Visibility Monitoring

Tracks:

- Total Session Duration
- Visible Duration
- Visibility Percentage

Example:

```json
{
    "visibility_percentage": 93.4
}
````

---

### Attention Analysis

Measures whether the candidate remains near the center of the screen.

Metrics:

* Attention Score (%)

---

### Head Pose Tracking

Uses facial landmarks to estimate:

* LEFT
* RIGHT
* CENTER

Head movement is used to evaluate candidate focus.

---

### Focus Analysis

Tracks:

* Focus Percentage
* Looking Away Events

Example:

```json
{
    "focus_percentage": 88.4,
    "looking_away_events": 4
}
```

---

### Risk Assessment

Risk levels:

| Visibility | Risk   |
| ---------- | ------ |
| >90%       | LOW    |
| 70-90%     | MEDIUM |
| <70%       | HIGH   |

Additional penalties:

* Absences
* Multiple Face Events
* Looking Away Events

---

### Compliance Scoring

Overall candidate compliance score based on:

* Visibility
* Attention
* Focus
* Absence Events
* Multiple Face Events
* Looking Away Events

Range:

0 – 100

---

### Evidence Collection

Automatically captures screenshots when:

* Long absence detected
* Multiple faces detected

Stored in:

```text
evidence/screenshots/
```

---

### Reports Generated

#### JSON Report

```text
reports/report.json
```

#### PDF Report

```text
reports/interview_report.pdf
```

#### Session Logs

```text
reports/session_log.csv
```

#### Graphs

```text
reports/visibility_graph.png
reports/attention_graph.png
```

---

## Project Structure

```text
face_visibility_tracker/

│
├── analytics/
│   ├── attention_analyzer.py
│   ├── compliance_calculator.py
│   ├── event_tracker.py
│   ├── focus_analyzer.py
│   ├── risk_assessor.py
│   └── visibility_analyzer.py
│
├── detectors/
│   ├── face_detector.py
│   └── head_pose_detector.py
│
├── evidence/
│   └── evidence_manager.py
│
├── logging_system/
│   ├── csv_logger.py
│   └── json_reporter.py
│
├── reporting/
│   └── pdf_generator.py
│
├── visualization/
│   └── graph_generator.py
│
├── reports/
│
├── main.py
│
└── requirements.txt
```

---

## Installation

### Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/face_visibility_tracker.git
```

```bash
cd face_visibility_tracker
```

---

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Run

```bash
python main.py
```

Press:

```text
Q
```

to end the session.

---

## Sample Output

```json
{
    "visibility_percentage": 92.45,
    "attention_score": 62.17,
    "compliance_score": 82.15,
    "risk_level": "LOW",
    "absence_count": 1,
    "focus_percentage": 85.61
}
```

---

## Technologies Used

* Python
* OpenCV
* MediaPipe
* Matplotlib
* ReportLab

---

## Future Improvements

* Eye Gaze Tracking
* Mobile Phone Detection
* Browser Activity Monitoring
* Emotion Analysis
* Real-time Web Dashboard
* Multi-Candidate Monitoring

---

## Author

Vijaya Lakshmi Mandadapu
