"""Restore large assets from repository parts for deployment builds."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PARTS = ROOT / "deployment" / "asset_parts"
ASSETS = {
    "pose_landmarker_lite.task": "camera/pose_landmarker_lite.task",
    "Single_Leg_Romanian_Deadlift.gif": "interface/static/Single_Leg_Romanian_Deadlift.gif",
    "Squats.gif": "interface/static/Squats.gif",
}


def restore():
    for name, relative in ASSETS.items():
        target = ROOT / relative
        parts = sorted(PARTS.glob(name + ".part*"))
        if not parts:
            if target.exists():
                continue
            raise FileNotFoundError(f"Missing asset parts for {name}")
        target.parent.mkdir(parents=True, exist_ok=True)
        with target.open("wb") as output:
            for part in parts:
                output.write(part.read_bytes())


if __name__ == "__main__":
    restore()
