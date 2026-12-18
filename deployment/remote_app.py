"""Process browser camera frames for independent, temporary workout sessions."""
from __future__ import annotations

import os
import threading
import time
from dataclasses import dataclass, field
from typing import Any

from fastapi import FastAPI, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from starlette.concurrency import run_in_threadpool

from core.workout_manager import WorkoutManager, _Session, _normalize, normalize_exercise

app = FastAPI(title="Smurf Fitness camera service")
origins = [x.strip() for x in os.getenv(
    "PAGES_ORIGINS", "https://nadte2107.github.io,http://localhost:8000"
).split(",") if x.strip()]
app.add_middleware(CORSMiddleware, allow_origins=origins,
                   allow_methods=["GET", "POST"], allow_headers=["Content-Type"])


@dataclass
class Visitor:
    manager: WorkoutManager = field(default_factory=WorkoutManager)
    lock: Any = field(default_factory=threading.RLock)
    detectors: dict = field(default_factory=dict)
    received: dict = field(default_factory=dict)
    seen: float = field(default_factory=time.monotonic)

    def detector(self, key):
        if key not in self.detectors:
            from camera.pose_detection import PoseDetector
            self.detectors[key] = PoseDetector(complexity=0)
        return self.detectors[key]

    def close(self):
        for detector in self.detectors.values():
            for name in ("landmarker", "pose"):
                resource = getattr(detector, name, None)
                if resource is not None and hasattr(resource, "close"):
                    resource.close()
        self.detectors.clear()


visitors: dict[str, Visitor] = {}
visitors_lock = threading.RLock()


def visitor(sid: str) -> Visitor:
    if not sid or len(sid) > 80 or not all(c.isalnum() or c == "-" for c in sid):
        raise HTTPException(400, "Phiên trình duyệt không hợp lệ.")
    now = time.monotonic()
    with visitors_lock:
        for key in list(visitors):
            item = visitors[key]
            if now - item.seen > 180 and item.lock.acquire(blocking=False):
                try:
                    item.close()
                    del visitors[key]
                finally:
                    item.lock.release()
        if sid not in visitors:
            if len(visitors) >= 12:
                raise HTTPException(503, "Máy chủ đang bận. Vui lòng thử lại sau.")
            visitors[sid] = Visitor()
        item = visitors[sid]
        item.seen = now
        return item


class ExerciseRequest(BaseModel):
    exercise: str = "squat"


class LandmarkFrame(BaseModel):
    poses: list[list[list[float]]]
    width: int
    height: int


class TimedFrame(LandmarkFrame):
    seq: int
    time_ms: float


class LandmarkBatch(BaseModel):
    stream_id: str
    frames: list[TimedFrame]


@app.post("/api/landmarks-batch")
def landmarks_batch(batch: LandmarkBatch, sid: str, mode: str = "workout"):
    import math
    if not batch.stream_id or len(batch.stream_id) > 80 or not 1 <= len(batch.frames) <= 60:
        raise HTTPException(400, "Lô tư thế không hợp lệ.")
    if any(f.seq < 1 or not math.isfinite(f.time_ms) for f in batch.frames):
        raise HTTPException(400, "Thời gian khung không hợp lệ.")
    if any(b.seq <= a.seq or b.time_ms < a.time_ms for a, b in zip(batch.frames, batch.frames[1:])):
        raise HTTPException(400, "Thứ tự khung không hợp lệ.")
    item = visitor(sid)
    with item.lock:
        last = item.received.get(batch.stream_id, 0)
        for frame in batch.frames:
            if frame.seq <= last:
                continue
            result = landmarks_frame(frame, sid, mode, frame.time_ms / 1000)
            last = frame.seq
            item.received[batch.stream_id] = last
        return {"status": item.manager.get_competition_state() if mode == "competition" else item.manager.get_status()}


@app.post("/api/landmarks")
def landmarks_frame(frame: LandmarkFrame, sid: str, mode: str = "workout", frame_time=None):
    count = 2 if mode == "competition" else 1
    if (mode not in ("workout", "competition") or len(frame.poses) != count
            or not 1 <= frame.width <= 4096 or not 1 <= frame.height <= 4096):
        raise HTTPException(400, "Khung tư thế không hợp lệ.")
    import math
    for pose in frame.poses:
        if len(pose) not in (0, 33) or any(
            len(p) != 4 or not all(math.isfinite(v) for v in p) for p in pose
        ):
            raise HTTPException(400, "Tọa độ không hợp lệ.")
    item = visitor(sid)
    with item.lock:
        width = frame.width // count
        poses = [[{"id": i, "x": int(p[0] * width), "y": int(p[1] * frame.height),
                   "z": p[2], "norm_x": p[0], "norm_y": p[1], "visibility": p[3]}
                  for i, p in enumerate(pose)] for pose in frame.poses]
        manager = item.manager
        if mode == "competition":
            prepare_match(manager)
            manager.get_competition_state()
            match = manager._competition
            for index, pose in enumerate(poses):
                if match["active"]:
                    match["results"][index] = _normalize(
                        match["counters"][index].update(pose), match["results"][index], match["exercise"])
                elif not match["finished"]:
                    match["results"][index]["valid"] = bool(pose)
        else:
            manager._feed(poses[0], frame_time=frame_time)
        manager._camera_status = "running"
        manager._camera_error = None
        manager._fps = 10.0
        status = manager.get_competition_state() if mode == "competition" else manager.get_status()
    return {"status": status}


def exercise_key(name):
    key = normalize_exercise(name)
    if not key:
        raise HTTPException(400, "Bài tập không hợp lệ.")
    return key


def prepare_match(manager):
    if manager._competition is None:
        result = {"reps": 0, "state": "READY", "feedback": "", "valid": False, "warning": None}
        manager._competition = {"exercise": "squat", "counters": [],
                                "results": [dict(result), dict(result)], "started_at": None,
                                "ends_at": None, "active": False, "finished": False}


def process_frame(item, data, mode):
    import cv2
    import numpy as np

    frame = cv2.imdecode(np.frombuffer(data, np.uint8), cv2.IMREAD_COLOR)
    if frame is None or frame.shape[0] > 1280 or frame.shape[1] > 1280:
        raise HTTPException(400, "Khung hình không hợp lệ.")
    manager = item.manager
    with item.lock:
        if mode == "competition":
            prepare_match(manager)
            half = frame.shape[1] // 2
            crops = [frame[:, :half], frame[:, half:]]
            poses = []
            match = manager._competition
            manager.get_competition_state()  # Update the countdown before counting.
            for index, crop in enumerate(crops):
                detector = item.detector("match-" + str(index))
                detector.find_pose(crop, draw=False)
                landmarks = detector.get_position(crop)
                poses.append([[float(p.x), float(p.y), float(getattr(p, "visibility", 1))] for p in detector.landmarks])
                if match["active"]:
                    match["results"][index] = _normalize(
                        match["counters"][index].update(landmarks),
                        match["results"][index], match["exercise"])
                elif not match["finished"]:
                    match["results"][index]["valid"] = bool(landmarks)
        else:
            detector = item.detector("workout")
            detector.find_pose(frame, draw=False)
            landmarks = detector.get_position(frame)
            poses = [[[float(p.x), float(p.y), float(getattr(p, "visibility", 1))] for p in detector.landmarks]]
            manager._feed(landmarks)
        manager._camera_status = "running"
        manager._camera_error = None
        manager._fps = 5.0
        return {"poses": poses}


@app.get("/")
def health():
    return {"service": "Smurf Fitness", "ready": True}


@app.post("/api/frame")
async def frame(request: Request, sid: str, mode: str = "workout"):
    data = await request.body()
    if len(data) > 1_000_000 or mode not in ("workout", "competition"):
        raise HTTPException(400, "Khung hình không hợp lệ.")
    return await run_in_threadpool(process_frame, visitor(sid), data, mode)


@app.post("/api/camera/warmup")
def warmup(sid: str):
    visitor(sid)
    return {"camera": "stopped"}


@app.post("/api/view")
def open_view(sid: str, mode: str):
    item = visitor(sid)
    with item.lock:
        item.manager._camera_status = "stopped"
        item.manager._fps = 0
        if mode == "competition":
            item.manager.reset_competition()
            prepare_match(item.manager)
        elif mode == "workout":
            item.manager._session = None
    return {"ready": True}


@app.get("/api/state")
def state(sid: str):
    item = visitor(sid)
    with item.lock:
        return item.manager.get_status()


@app.post("/api/session/start")
def start(req: ExerciseRequest, sid: str):
    item = visitor(sid)
    key = exercise_key(req.exercise)
    with item.lock:
        counter, engine = item.manager._make_counter(key)
        item.manager._session = _Session(key, counter, engine)
        item.manager.exercise = key
        return item.manager.get_status()


@app.post("/api/session/pause")
def pause(sid: str):
    item = visitor(sid)
    with item.lock:
        return item.manager.pause_session()


@app.post("/api/session/resume")
def resume(sid: str):
    item = visitor(sid)
    with item.lock:
        return item.manager.resume_session()


@app.post("/api/session/stop")
def stop(sid: str):
    item = visitor(sid)
    with item.lock:
        return item.manager.stop_session() or {}


@app.get("/api/competition/state")
def match_state(sid: str):
    item = visitor(sid)
    with item.lock:
        prepare_match(item.manager)
        return item.manager.get_competition_state()


@app.post("/api/competition/start")
def match_start(req: ExerciseRequest, sid: str):
    item = visitor(sid)
    key = exercise_key(req.exercise)
    with item.lock:
        counters = [item.manager._make_counter(key)[0] for _ in range(2)]
        result = {"reps": 0, "state": "READY", "feedback": "", "valid": False, "warning": None}
        now = time.monotonic()
        item.manager._competition = {"exercise": key, "counters": counters,
                                     "results": [dict(result), dict(result)], "started_at": now,
                                     "ends_at": now + 30, "active": True, "finished": False}
        return item.manager.get_competition_state()


@app.post("/api/competition/stop")
def match_stop(sid: str):
    item = visitor(sid)
    with item.lock:
        return item.manager.stop_competition()
