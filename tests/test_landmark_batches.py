import math
import unittest
import uuid

from deployment.remote_app import (LandmarkBatch, landmarks_batch, start, ExerciseRequest,
                                   visitor, match_start)


def squat_pose(angle):
    points = [[.5, .5, 0, 1] for _ in range(33)]
    theta = math.radians(angle)
    for hip, knee, ankle, x in ((23, 25, 27, 220), (24, 26, 28, 420)):
        points[hip] = [x / 640, 140 / 480, 0, 1]
        points[knee] = [x / 640, 240 / 480, 0, 1]
        points[ankle] = [(x + 100 * math.sin(theta)) / 640,
                         (240 - 100 * math.cos(theta)) / 480, 0, 1]
    return points


class BatchTests(unittest.TestCase):
    def test_competition_counts_players_independently(self):
        sid = str(uuid.uuid4())
        match_start(ExerciseRequest(exercise="squat"), sid)
        frames = []
        for i, angle in enumerate([170] + [115, 90, 110, 165] * 5):
            frames.append(dict(seq=i+1, time_ms=i*100, width=1280, height=480,
                               poses=[squat_pose(angle), squat_pose(170)]))
        landmarks_batch(LandmarkBatch(stream_id="match", frames=frames), sid, "competition")
        results = visitor(sid).manager._competition["results"]
        self.assertEqual([r["reps"] for r in results], [5, 0])

    def test_plank_uses_capture_time(self):
        sid = str(uuid.uuid4())
        start(ExerciseRequest(exercise="plank"), sid)
        pose = [[.5, .5, 0, 1] for _ in range(33)]
        for indices, x in (((11, 12), .2), ((23, 24), .5), ((27, 28), .8)):
            for i in indices:
                pose[i] = [x, .5, 0, 1]
        frames = [dict(seq=i+1, time_ms=i*100, width=640, height=480,
                       poses=[pose]) for i in range(21)]
        landmarks_batch(LandmarkBatch(stream_id="plank", frames=frames), sid)
        self.assertAlmostEqual(visitor(sid).manager.get_status()["verified_seconds"], 2.0)

    def test_squat_batch_and_retry(self):
        sid = str(uuid.uuid4())
        start(ExerciseRequest(exercise="squat"), sid)
        angles = [170] + [115, 90, 110, 165] * 5
        frames = [dict(seq=i+1, time_ms=i*100, width=640, height=480,
                       poses=[squat_pose(a)]) for i, a in enumerate(angles)]
        batch = LandmarkBatch(stream_id="test", frames=frames)
        landmarks_batch(batch, sid)
        landmarks_batch(batch, sid)
        self.assertEqual(visitor(sid).manager.get_status()["reps"], 5)


if __name__ == "__main__":
    unittest.main()
