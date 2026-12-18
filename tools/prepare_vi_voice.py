"""Build Vietnamese feedback clips. Requires gTTS and internet only when rebuilding."""
from __future__ import annotations

import ast
import hashlib
import json
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

from gtts import gTTS

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "interface" / "static" / "voice-vi"


def collect_messages() -> set[str]:
    from analysis.feedback import feedback_manager

    messages = {feedback_manager.invalid_feedback,
                "Lần tập chưa được tính. Hãy điều chỉnh lại tư thế."}

    def collect(value):
        if isinstance(value, str):
            messages.add(value)
        elif isinstance(value, dict):
            for item in value.values():
                collect(item)

    collect(feedback_manager.feedback_messages)
    collect(getattr(feedback_manager, "issue_messages", {}))
    for path in [*(ROOT / "analysis").glob("*.py"), ROOT / "core" / "workout_manager.py"]:
        tree = ast.parse(path.read_text(encoding="utf-8-sig"))
        for node in ast.walk(tree):
            candidates = []
            if isinstance(node, ast.Dict):
                candidates.extend(v for k, v in zip(node.keys, node.values)
                                  if isinstance(k, ast.Constant) and k.value == "feedback")
            if isinstance(node, (ast.Assign, ast.AnnAssign)):
                targets = node.targets if isinstance(node, ast.Assign) else [node.target]
                if any((isinstance(t, ast.Name) and t.id in {"feedback", "fb", "last_feedback"})
                       or (isinstance(t, ast.Attribute) and t.attr == "last_feedback") for t in targets):
                    candidates.append(node.value)
            if isinstance(node, ast.Call):
                name = node.func.attr if isinstance(node.func, ast.Attribute) else getattr(node.func, "id", "")
                if name == "_out" and node.args:
                    candidates.append(node.args[0])
                if name == "make_result" and len(node.args) > 3:
                    candidates.append(node.args[3])
            for candidate in candidates:
                if candidate:
                    messages.update(n.value for n in ast.walk(candidate)
                                    if isinstance(n, ast.Constant) and isinstance(n.value, str))
    return {s for s in messages if 5 < len(s) < 220 and any(ord(c) > 127 for c in s)
            and not any(c in s for c in "{}\n")}


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    messages = collect_messages()

    def build(text):
        name = hashlib.sha256(text.encode("utf-8")).hexdigest()[:24] + ".mp3"
        path = OUT / name
        if path.exists() and path.stat().st_size > 0:
            return text, name
        for attempt in range(3):
            try:
                import io
                audio = io.BytesIO()
                gTTS(text, lang="vi", timeout=(8, 20)).write_to_fp(audio)
                path.write_bytes(audio.getvalue())
                return text, name
            except Exception:
                if attempt == 2:
                    raise
                time.sleep(attempt + 1)

    manifest = {}
    failures = 0
    with ThreadPoolExecutor(max_workers=5) as pool:
        futures = [pool.submit(build, text) for text in sorted(messages)]
        for future in as_completed(futures):
            try:
                text, name = future.result()
                manifest[text] = name
            except Exception as exc:
                failures += 1
                print("Clip failed:", type(exc).__name__, flush=True)
    (OUT / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Built {len(manifest)} clips, {failures} failures", flush=True)
    if failures:
        raise SystemExit(1)


if __name__ == "__main__":
    import sys
    sys.path.insert(0, str(ROOT))
    main()
