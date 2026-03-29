"""
Webcam person detection and counting using YOLOv8 and OpenCV.
Only the COCO "person" class is counted; boxes and count are shown on video.
Count is written to count.txt on every processed frame.
"""

from pathlib import Path

import cv2
from ultralytics import YOLO


COUNT_FILE = Path(__file__).resolve().parent / "count.txt"
PERSON_NAME = "person"
# COCO person id; also passed to model() for faster filtering
PERSON_CLASS_ID = 0


def main() -> None:
    model = YOLO("yolov8n.pt")
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        raise SystemExit("Could not open webcam (index 0).")

    try:
        while True:
            ok, frame = cap.read()
            if not ok:
                break

            results = model(frame, classes=[PERSON_CLASS_ID], verbose=False)

            count = 0
            for result in results:
                boxes = result.boxes
                if boxes is None:
                    continue
                for box in boxes:
                    cls_id = int(box.cls[0])
                    if model.names.get(cls_id) != PERSON_NAME:
                        continue
                    count += 1
                    x1, y1, x2, y2 = map(int, box.xyxy[0].tolist())
                    cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)

            cv2.putText(
                frame,
                f"People: {count}",
                (10, 36),
                cv2.FONT_HERSHEY_SIMPLEX,
                1.0,
                (0, 255, 0),
                2,
                cv2.LINE_AA,
            )

            COUNT_FILE.write_text(str(count), encoding="utf-8")

            cv2.imshow("Crowd counter (YOLOv8)", frame)
            if cv2.waitKey(1) & 0xFF == ord("q"):
                break
    finally:
        cap.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
