"""
NomoreFogos — Dashboard de Deteção em Tempo Real
Real-time fire and smoke detection dashboard
"""
import cv2
import threading
import time
import json
import queue
import os
import socket
import numpy as np
from flask import Flask, Response, render_template, request, jsonify
from datetime import datetime

app = Flask(__name__)

# ─── Global State ─────────────────────────────────────────────────────────────
state = {
    'rtmp_url': '',
    'conf': 0.25,
    'running': True,
    'connected': False,
    'detection_count': {'smoke': 0, 'fire': 0},
    'session_start': datetime.now().isoformat(),
    'model_loaded': False,
    'model_path': '',
    'last_error': '',
}

frame_lock   = threading.Lock()
latest_frame = None
detection_queue  = queue.Queue(maxsize=300)
reconnect_event  = threading.Event()
model = None

# ─── Raw frame pipeline (capture → inference decoupled) ───────────────────────
raw_frame      = None
raw_frame_lock = threading.Lock()
raw_frame_event = threading.Event()

# ─── FPS counters ─────────────────────────────────────────────────────────────
class FPSCounter:
    def __init__(self, window_sec=2.0):
        self._times = []
        self._window = window_sec
        self._lock = threading.Lock()

    def tick(self):
        now = time.time()
        with self._lock:
            self._times.append(now)
            cutoff = now - self._window
            self._times = [t for t in self._times if t >= cutoff]

    @property
    def fps(self):
        with self._lock:
            if len(self._times) < 2:
                return 0.0
            span = self._times[-1] - self._times[0]
            return (len(self._times) - 1) / span if span > 0 else 0.0

capture_fps   = FPSCounter()
inference_fps = FPSCounter()

CLASS_CONFIG = {
    0: {'key': 'smoke', 'name_pt': 'Fumo',  'name_en': 'Smoke', 'color': (0, 165, 255)},
    1: {'key': 'fire',  'name_pt': 'Fogo',  'name_en': 'Fire',  'color': (0, 0, 255)},
}

# ─── Model ────────────────────────────────────────────────────────────────────
def load_model(path):
    global model
    from ultralytics import YOLO
    try:
        model = YOLO(path)
        state['model_loaded'] = True
        state['model_path'] = os.path.abspath(path)
        state['last_error'] = ''
        print(f"✓ Model loaded: {path}")
        return True
    except Exception as e:
        state['model_loaded'] = False
        state['last_error'] = str(e)
        print(f"✗ Model error: {e}")
        return False

# ─── Placeholder Frame ────────────────────────────────────────────────────────
def make_placeholder(msg_pt='Aguardando stream RTMP...', msg_en='Waiting for RTMP stream...'):
    h, w = 540, 960
    frame = np.full((h, w, 3), 8, dtype=np.uint8)
    for x in range(0, w, 80):
        cv2.line(frame, (x, 0), (x, h), (18, 18, 18), 1)
    for y in range(0, h, 80):
        cv2.line(frame, (0, y), (w, y), (18, 18, 18), 1)

    cx, cy = w // 2, h // 2

    # Flame shape (approximation with circles/ellipses)
    cv2.ellipse(frame, (cx, cy - 60), (28, 40), 0, 0, 360, (30, 45, 60), -1)
    cv2.ellipse(frame, (cx, cy - 55), (18, 28), 0, 0, 360, (20, 60, 80), -1)

    def put_centered(text, y, scale, color, thickness=1):
        (tw, _), _ = cv2.getTextSize(text, cv2.FONT_HERSHEY_SIMPLEX, scale, thickness)
        cv2.putText(frame, text, (cx - tw // 2, y),
                    cv2.FONT_HERSHEY_SIMPLEX, scale, color, thickness, cv2.LINE_AA)

    put_centered(msg_pt, cy + 30, 0.75, (100, 80, 50))
    put_centered(msg_en, cy + 65, 0.60, (55, 45, 30))
    return frame

# ─── Capture Thread (reads stream as fast as possible) ───────────────────────
def capture_thread():
    global raw_frame

    while state['running']:
        reconnect_event.clear()

        if not state['rtmp_url']:
            reconnect_event.wait(timeout=0.5)
            continue

        # Build candidate URLs: HTTP-FLV first, raw RTMP as fallback
        raw_url = state['rtmp_url'].strip()
        candidates = []
        if raw_url.lower().startswith('rtmp://'):
            try:
                path = raw_url.split('1935', 1)[-1]
                if path and not path.startswith('rtmp'):
                    candidates.append(f'http://127.0.0.1:8000{path}.flv')
            except Exception:
                pass
        candidates.append(raw_url)

        os.environ['OPENCV_FFMPEG_CAPTURE_OPTIONS'] = \
            'fflags;nobuffer|flags;low_delay|framedrop;1'

        cap = None
        for url in candidates:
            print(f"→ Trying: {url}")
            _cap = cv2.VideoCapture(url, cv2.CAP_FFMPEG)
            _cap.set(cv2.CAP_PROP_BUFFERSIZE, 1)
            if _cap.isOpened():
                cap = _cap
                print(f"✓ Connected to: {url}")
                break
            _cap.release()

        if cap is None:
            state['connected'] = False
            state['last_error'] = f'Não foi possível conectar ({raw_url})'
            print("✗ Failed to open any candidate URL")
            with frame_lock:
                pass  # inference_thread handles placeholder
            reconnect_event.wait(timeout=5)
            continue

        state['connected'] = True
        state['last_error'] = ''
        print("✓ Stream connected")

        while state['running'] and not reconnect_event.is_set():
            ret, frame = cap.read()
            if not ret:
                state['connected'] = False
                state['last_error'] = 'Stream interrompido'
                break

            capture_fps.tick()

            # Always overwrite with latest — inference picks it up when ready
            with raw_frame_lock:
                raw_frame = frame
            raw_frame_event.set()

        cap.release()
        state['connected'] = False


# ─── Inference Thread (processes latest frame, skips stale ones) ──────────────
def inference_thread():
    global latest_frame

    while state['running']:
        if not state['rtmp_url'] or not state['connected']:
            with frame_lock:
                latest_frame = make_placeholder()
            raw_frame_event.wait(timeout=0.5)
            raw_frame_event.clear()
            continue

        # Wait for a new frame, but don't block forever
        got_new = raw_frame_event.wait(timeout=0.5)
        raw_frame_event.clear()

        with raw_frame_lock:
            frame = raw_frame.copy() if raw_frame is not None else None

        if frame is None:
            continue

        if model and state['model_loaded']:
            try:
                results = model.predict(frame, conf=state['conf'],
                                        verbose=False, imgsz=640)
                for r in results:
                    for box in r.boxes:
                        cls      = int(box.cls)
                        conf_val = float(box.conf)
                        x1, y1, x2, y2 = map(int, box.xyxy[0])
                        cfg   = CLASS_CONFIG.get(cls, CLASS_CONFIG[0])
                        color = cfg['color']

                        cv2.rectangle(frame, (x1, y1), (x2, y2), color, 2)
                        label = f"{cfg['name_en']} {conf_val:.0%}"
                        (tw, th), _ = cv2.getTextSize(
                            label, cv2.FONT_HERSHEY_SIMPLEX, 0.6, 1)
                        cv2.rectangle(frame,
                                      (x1, y1 - th - 10), (x1 + tw + 8, y1),
                                      color, -1)
                        cv2.putText(frame, label, (x1 + 4, y1 - 5),
                                    cv2.FONT_HERSHEY_SIMPLEX, 0.6,
                                    (0, 0, 0), 1, cv2.LINE_AA)

                        key = cfg['key']
                        state['detection_count'][key] = \
                            state['detection_count'].get(key, 0) + 1

                        event = {
                            'type':       'detection',
                            'cls':        key,
                            'name_pt':    cfg['name_pt'],
                            'name_en':    cfg['name_en'],
                            'confidence': round(conf_val, 3),
                            'timestamp':  datetime.now().isoformat(),
                        }
                        try:
                            detection_queue.put_nowait(event)
                        except queue.Full:
                            try:
                                detection_queue.get_nowait()
                            except queue.Empty:
                                pass
                            detection_queue.put_nowait(event)

            except Exception as e:
                print(f"Inference error: {e}")

        inference_fps.tick()

        # Overlay: FPS + timestamp (bottom-right corner)
        h, w = frame.shape[:2]
        ifps = inference_fps.fps
        cfps = capture_fps.fps
        ts   = datetime.now().strftime('%H:%M:%S')
        label_fps = f"{ts}  |  AI {ifps:.0f}fps  stream {cfps:.0f}fps"
        (tw, th), _ = cv2.getTextSize(label_fps, cv2.FONT_HERSHEY_SIMPLEX, 0.42, 1)
        cv2.rectangle(frame, (w - tw - 14, h - th - 16), (w - 2, h - 2),
                      (0, 0, 0), -1)
        cv2.putText(frame, label_fps, (w - tw - 10, h - 7),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.42, (80, 80, 80), 1, cv2.LINE_AA)

        with frame_lock:
            latest_frame = frame

# ─── MJPEG Stream ─────────────────────────────────────────────────────────────
def generate_mjpeg():
    while True:
        with frame_lock:
            frame = latest_frame.copy() if latest_frame is not None \
                else make_placeholder()
        _, buf = cv2.imencode('.jpg', frame, [cv2.IMWRITE_JPEG_QUALITY, 78])
        yield (b'--frame\r\nContent-Type: image/jpeg\r\n\r\n'
               + buf.tobytes() + b'\r\n')
        time.sleep(1 / 25)

# ─── SSE Stream ───────────────────────────────────────────────────────────────
def generate_sse():
    last_hb = time.time()
    while True:
        try:
            event = detection_queue.get(timeout=0.4)
            yield f"data: {json.dumps(event)}\n\n"
        except queue.Empty:
            if time.time() - last_hb >= 1.0:
                hb = {
                    'type':            'heartbeat',
                    'connected':       state['connected'],
                    'detection_count': state['detection_count'],
                    'timestamp':       datetime.now().isoformat(),
                    'model_loaded':    state['model_loaded'],
                    'last_error':      state['last_error'],
                }
                yield f"data: {json.dumps(hb)}\n\n"
                last_hb = time.time()

# ─── Routes ───────────────────────────────────────────────────────────────────
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/video_feed')
def video_feed():
    return Response(generate_mjpeg(),
                    mimetype='multipart/x-mixed-replace; boundary=frame')

@app.route('/events')
def events():
    return Response(generate_sse(),
                    mimetype='text/event-stream',
                    headers={'Cache-Control': 'no-cache',
                             'X-Accel-Buffering': 'no',
                             'Connection': 'keep-alive'})

@app.route('/api/config', methods=['GET', 'POST'])
def config():
    if request.method == 'POST':
        data    = request.json or {}
        new_url = data.get('rtmp_url', state['rtmp_url']).strip()
        if new_url != state['rtmp_url']:
            state['rtmp_url'] = new_url
            state['connected'] = False
            reconnect_event.set()

        state['conf'] = float(
            max(0.05, min(0.95, data.get('conf', state['conf']))))

        new_model = data.get('model_path', '').strip()
        if new_model and new_model != state['model_path'] \
                and os.path.exists(new_model):
            load_model(new_model)

        return jsonify({'success': True})

    return jsonify({
        'rtmp_url':       state['rtmp_url'],
        'conf':           state['conf'],
        'model_loaded':   state['model_loaded'],
        'model_path':     state['model_path'],
        'connected':      state['connected'],
        'detection_count': state['detection_count'],
        'session_start':  state['session_start'],
        'last_error':     state['last_error'],
    })

@app.route('/api/reset', methods=['POST'])
def reset():
    state['detection_count'] = {'smoke': 0, 'fire': 0}
    state['session_start']   = datetime.now().isoformat()
    return jsonify({'success': True})

@app.route('/api/local_ip')
def local_ip():
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(('8.8.8.8', 80))
        ip = s.getsockname()[0]
        s.close()
    except Exception:
        ip = '127.0.0.1'
    return jsonify({'ip': ip, 'rtmp_example': f'rtmp://{ip}:1935/live/drone'})

@app.route('/api/rtmp_server_status')
def rtmp_server_status():
    running = False
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(0.5)
        running = s.connect_ex(('127.0.0.1', 1935)) == 0
        s.close()
    except Exception:
        running = False

    # Try to read active streams from node-media-server API (port 8000)
    streams = []
    try:
        import urllib.request
        with urllib.request.urlopen('http://127.0.0.1:8000/api/streams', timeout=1) as r:
            data = json.loads(r.read())
            for app_name, app_data in data.items():
                for stream_key in app_data.get('streams', {}).keys():
                    streams.append(f'rtmp://127.0.0.1:1935/{app_name}/{stream_key}')
    except Exception:
        pass

    return jsonify({'running': running, 'streams': streams})

# ─── Main ─────────────────────────────────────────────────────────────────────
if __name__ == '__main__':
    candidates = [
        os.path.join(os.path.dirname(__file__), '..', 'best_nano_v1.pt'),
        os.path.join(os.path.dirname(__file__), '..', 'best_v0.pt'),
    ]
    for p in candidates:
        if os.path.exists(p):
            load_model(p)
            break

    if not state['model_loaded']:
        print('⚠  Modelo não encontrado. Coloca best_nano_v1.pt na pasta AI/')

    threading.Thread(target=capture_thread,   daemon=True).start()
    threading.Thread(target=inference_thread, daemon=True).start()

    print('\n' + '═' * 52)
    print('  🔥  NomoreFogos — Dashboard de Deteção')
    print('═' * 52)
    print('  Local:  http://localhost:5000')
    print('  Rede:   http://0.0.0.0:5000')
    print('═' * 52 + '\n')

    app.run(host='0.0.0.0', port=5000, debug=False, threaded=True)
