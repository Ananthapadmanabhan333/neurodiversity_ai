from typing import Dict, Any

# Defensive imports: provide clear errors if optional deps are missing
try:
    import cv2
except Exception:
    cv2 = None

try:
    import mediapipe as mp
except Exception:
    mp = None

try:
    import numpy as np
except Exception:
    np = None

if mp is not None:
    mp_face = mp.solutions.face_mesh
    mp_pose = mp.solutions.pose
else:
    mp_face = mp_pose = None


def process_video(video_path: str) -> Dict[str, Any]:
    """Process video and return simple engagement/movement ratios.

    Returns a dict with keys:
      - eye_contact_ratio (0.0-1.0)
      - movement_ratio (0.0-1.0)
      - frames (int)

    Raises RuntimeError with a helpful message if required libraries are missing.
    """

    if cv2 is None:
        raise RuntimeError("OpenCV (cv2) is required but not installed. Install `opencv-python` from requirements.txt")
    if mp is None:
        raise RuntimeError("MediaPipe (mediapipe) is required but not installed. Install `mediapipe` from requirements.txt")

    cap = cv2.VideoCapture(video_path)
    if not cap.isOpened():
        # File missing or can't be opened — return zeroed metrics instead of crashing
        return {"eye_contact_ratio": 0.0, "movement_ratio": 0.0, "frames": 0}

    eye_contacts = []
    movements = []

    # Use context managers for MediaPipe solution objects (they close resources on exit)
    with mp_face.FaceMesh(static_image_mode=False) as face_mesh, mp_pose.Pose() as pose:
        while True:
            ret, frame = cap.read()
            if not ret or frame is None:
                break

            # Defensive: ensure frame has expected shape before cvtColor
            try:
                rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            except Exception:
                # Skip malformed frame
                continue

            face_results = face_mesh.process(rgb)
            pose_results = pose.process(rgb)

            eye_contacts.append(1 if getattr(face_results, "multi_face_landmarks", None) else 0)
            movements.append(1 if getattr(pose_results, "pose_landmarks", None) else 0)

    cap.release()

    frames = len(eye_contacts)
    if frames > 0:
        if np is not None:
            eye_ratio = float(np.mean(eye_contacts))
            movement_ratio = float(np.mean(movements))
        else:
            # Fallback if numpy isn't available
            eye_ratio = float(sum(eye_contacts) / frames)
            movement_ratio = float(sum(movements) / frames)
    else:
        eye_ratio = 0.0
        movement_ratio = 0.0

    return {"eye_contact_ratio": eye_ratio, "movement_ratio": movement_ratio, "frames": frames}