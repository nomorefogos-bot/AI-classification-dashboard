"""
Fire & Smoke Detection — Local Inference Script
Run this on your PC after downloading the trained model from Colab.

Usage:
    python inference.py --video DJI_0077.MP4 --model best.pt
    python inference.py --video DJI_0077.MP4 --model best.pt --sahi
    python inference.py --video DJI_0077.MP4 --model best.pt --conf 0.2 --show

Requirements:
    pip install ultralytics sahi opencv-python
"""

import argparse
import cv2
import os
from pathlib import Path
from datetime import datetime


def run_standard(args):
    from ultralytics import YOLO
    model = YOLO(args.model)

    results = model.predict(
        source=args.video,
        conf=args.conf,
        iou=0.45,
        imgsz=1280,
        save=True,
        save_conf=True,
        line_width=2,
        show=args.show,
        stream=True,
        device='cpu',   # Change to 0 if you have a GPU
    )
    for r in results:
        pass
    print('Done. Output saved by YOLO to runs/detect/')


def run_sahi(args):
    from sahi import AutoDetectionModel
    from sahi.predict import get_sliced_prediction

    detection_model = AutoDetectionModel.from_pretrained(
        model_type='ultralytics',
        model_path=args.model,
        confidence_threshold=args.conf,
        device='cpu',  # Change to 'cuda:0' if you have a GPU
    )

    cap = cv2.VideoCapture(args.video)
    fps = cap.get(cv2.CAP_PROP_FPS)
    w = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    h = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    total = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))

    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    output_path = f'output_sahi_{timestamp}.mp4'
    fourcc = cv2.VideoWriter_fourcc(*'mp4v')
    out = cv2.VideoWriter(output_path, fourcc, fps, (w, h))

    class_colors = {
        'fire': (0, 0, 255),
        'smoke': (0, 165, 255),
    }

    frame_idx = 0
    detections = []

    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break

        if frame_idx % 30 == 0:
            pct = int(100 * frame_idx / total) if total > 0 else 0
            print(f'  Frame {frame_idx}/{total} ({pct}%)', end='\r')

        result = get_sliced_prediction(
            frame,
            detection_model,
            slice_height=640,
            slice_width=640,
            overlap_height_ratio=0.2,
            overlap_width_ratio=0.2,
        )

        annotated = frame.copy()
        for pred in result.object_prediction_list:
            bbox = pred.bbox
            label = pred.category.name
            score = pred.score.value
            x1, y1 = int(bbox.minx), int(bbox.miny)
            x2, y2 = int(bbox.maxx), int(bbox.maxy)
            color = class_colors.get(label, (255, 255, 0))
            cv2.rectangle(annotated, (x1, y1), (x2, y2), color, 2)
            cv2.putText(annotated, f'{label} {score:.2f}',
                        (x1, y1 - 8), cv2.FONT_HERSHEY_SIMPLEX, 0.7, color, 2)
            detections.append({
                'frame': frame_idx,
                'time_s': round(frame_idx / fps, 2),
                'class': label,
                'confidence': round(score, 3),
                'x1': x1, 'y1': y1, 'x2': x2, 'y2': y2,
            })

        if args.show:
            cv2.imshow('Fire/Smoke Detection', annotated)
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break

        out.write(annotated)
        frame_idx += 1

    cap.release()
    out.release()
    if args.show:
        cv2.destroyAllWindows()

    print(f'\nOutput saved to: {output_path}')
    print(f'Total detections: {len(detections)}')

    if detections:
        import csv
        log_path = f'detections_{timestamp}.csv'
        with open(log_path, 'w', newline='') as f:
            writer = csv.DictWriter(f, fieldnames=detections[0].keys())
            writer.writeheader()
            writer.writerows(detections)
        print(f'Detection log saved to: {log_path}')

        # Print summary
        from collections import Counter
        counts = Counter(d['class'] for d in detections)
        print('\nDetection counts:')
        for cls, count in counts.items():
            avg_conf = sum(d['confidence'] for d in detections if d['class'] == cls) / count
            first_time = min(d['time_s'] for d in detections if d['class'] == cls)
            print(f'  {cls}: {count} detections, avg confidence {avg_conf:.2f}, first at {first_time:.1f}s')


def main():
    parser = argparse.ArgumentParser(description='Fire & Smoke Detection Inference')
    parser.add_argument('--video', required=True, help='Path to input video')
    parser.add_argument('--model', required=True, help='Path to trained model (best.pt)')
    parser.add_argument('--conf', type=float, default=0.25, help='Confidence threshold (default: 0.25)')
    parser.add_argument('--sahi', action='store_true', help='Use SAHI for small object detection (recommended)')
    parser.add_argument('--show', action='store_true', help='Show live preview window')
    args = parser.parse_args()

    if not os.path.exists(args.video):
        print(f'Error: Video not found: {args.video}')
        return
    if not os.path.exists(args.model):
        print(f'Error: Model not found: {args.model}')
        return

    print(f'Video: {args.video}')
    print(f'Model: {args.model}')
    print(f'Confidence threshold: {args.conf}')
    print(f'Mode: {"SAHI (sliced)" if args.sahi else "Standard"}')
    print()

    if args.sahi:
        run_sahi(args)
    else:
        run_standard(args)


if __name__ == '__main__':
    main()
