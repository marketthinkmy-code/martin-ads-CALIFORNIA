"""READ-ONLY: download Drive videos and print a Chinese transcript of each (faster-whisper).

Used to check whether SG/MY videos mention Malaysia / Singapore places, schools or food
before they are reused for US ads. Input DRIVE_IDS = "label=id,label=id". No writes.
"""
from __future__ import annotations

import os
from pathlib import Path

from adbot.commands import drive_client
from adbot.settings import load_settings

FLAG = ["马来西亚", "馬來西亞", "新加坡", "新马", "新馬", "大马", "大馬", "Milo", "美禄", "美祿", "kaya", "Kaya",
        "华校", "華校", "国中", "國中", "补习", "補習", "令吉", "马币", "馬幣", "SPM", "UPSR", "PSLE"]


def main() -> None:
    s = load_settings()
    dc = drive_client(s)
    from faster_whisper import WhisperModel
    model = WhisperModel(os.environ.get("WHISPER_MODEL", "small"), device="cpu", compute_type="int8")
    for pair in [p for p in os.environ["DRIVE_IDS"].split(",") if p.strip()]:
        label, fid = pair.split("=", 1)
        path = Path("/tmp") / f"{fid}.mp4"
        dc.download_file(fid.strip(), path)
        segs, _ = model.transcribe(str(path), language="zh", vad_filter=True)
        lines = [f"[{x.start:5.1f}] {x.text.strip()}" for x in segs]
        text = " ".join(lines)
        hits = sorted({w for w in FLAG if w in text})
        print(f"\n===== {label.strip()} · flags: {hits or 'none'}", flush=True)
        for ln in lines:
            print(ln, flush=True)
        path.unlink(missing_ok=True)


if __name__ == "__main__":
    main()
