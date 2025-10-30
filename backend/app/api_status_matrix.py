import threading
from pathlib import Path
from datetime import datetime
import json

MATRIX_FILE = Path('api_status_matrix.json')
lock = threading.Lock()

# The in-memory status
status = {}

def _save():
    with lock:
        with open(MATRIX_FILE, 'w') as f:
            json.dump(status, f, indent=2, default=str)

def _load():
    global status
    if MATRIX_FILE.exists():
        with open(MATRIX_FILE, 'r') as f:
            status.clear()
            status.update(json.load(f))

def log_start(endpoint: str):
    _load()
    now = datetime.now().isoformat()
    status[endpoint] = {"status": "in_progress", "start": now, "message": ""}
    _save()

def log_success(endpoint: str):
    _load()
    now = datetime.now().isoformat()
    status[endpoint] = {"status": "success", "end": now, "message": ""}
    _save()

def log_failure(endpoint: str, error: str):
    _load()
    now = datetime.now().isoformat()
    status[endpoint] = {"status": "failed", "end": now, "message": error}
    _save()

def get_status():
    _load()
    return dict(status)
