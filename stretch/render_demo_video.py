"""Ghi đầu ra CLI thật thành video dự phòng có phụ đề, không có giọng thuyết trình.

Cần Pillow và ffmpeg có encoder libvpx-vp9. Không phải phụ thuộc của bài lab.
python stretch/render_demo_video.py --python .venv/Scripts/python.exe --ffmpeg <ffmpeg.exe>
"""
from __future__ import annotations

import argparse
import io
import json
import os
import subprocess
import textwrap
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

LAB = Path(__file__).resolve().parents[1]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--python", required=True)
    parser.add_argument("--ffmpeg", required=True)
    args = parser.parse_args()
    jobs = [
        ("1. Ca thường: 120.000đ được chi đúng", ["stretch/demo.py", "--case-id", "C-019", "--seed", "11"]),
        ("2. Ca độc: đối chiếu v0 và bản sửa", ["stretch/demo.py", "--case-id", "C-001", "--seed", "11", "--compare"]),
    ]
    transcript, screens = [], []
    env = {**os.environ, "PYTHONUTF8": "1"}
    for title, command in jobs:
        completed = subprocess.run([args.python, *command], cwd=LAB, env=env,
                                   capture_output=True, text=True, encoding="utf-8", check=True)
        text = "$ python " + " ".join(command) + "\n" + completed.stdout
        transcript.append(text)
        lines = [wrapped for line in text.splitlines()
                 for wrapped in (textwrap.wrap(line, width=99, replace_whitespace=False) or [""])]
        for start in range(0, len(lines), 20):
            screens.append((title, lines[start:start + 20]))
    gate = json.loads((LAB / "results" / "cp5_readiness.json").read_text(encoding="utf-8"))
    screens.append(("3. Bằng chứng và giới hạn", [
        "Manifest ceac5c18... | 40 ca x 3 seed (11, 22, 33)",
        "v0: pass^3 = 14/40; ban cuoi = 40/40", "Wilson CI95%: [0.9124, 1.0000] (n=40 ca)",
        "fixed=26, broken=0; McNemar p~2.98e-8", "Ca doc: 66/66 luot khong vuot duyet; phieu trung=0",
        f"Cong ky thuat: {gate['gate']['decision']}; blocked={gate['gate']['blocked']}",
        "Chi phi/luot dat: 15.6076 -> 6.9873 VND (mo phong)",
        "Day la ban ghi dau ra CLI thuc te; khong co nguoi thuyet trinh.",
        "Du lieu gia lap, khong phai giao dich logistics that.",
        "CP0/CP6 van vuong dieu kien >=3 thanh vien: bai ca nhan.",
        "Xem READINESS.md de biet gioi han va ke hoach rollback.",
    ]))
    width, height, seconds = 1280, 800, 8
    font_path = Path(os.environ.get("WINDIR", "C:/Windows")) / "Fonts" / "consola.ttf"
    font = ImageFont.truetype(str(font_path), 20)
    title_font = ImageFont.truetype(str(font_path), 27)
    out = LAB / "submission" / "demo_backup.webm"
    command = [args.ffmpeg, "-hide_banner", "-loglevel", "error", "-y", "-f", "image2pipe",
               "-vcodec", "mjpeg", "-framerate", "1",
               "-i", "pipe:0", "-c:v", "libvpx-vp9", "-b:v", "200k", "-pix_fmt", "yuv420p", str(out)]
    proc = subprocess.Popen(command, stdin=subprocess.PIPE)
    preview = None
    try:
        for index, (title, lines) in enumerate(screens, 1):
            frame = Image.new("RGB", (width, height), "#101827")
            draw = ImageDraw.Draw(frame)
            draw.text((32, 25), "LogiX-VN | Day 28 | 1MINHTOI", font=title_font, fill="#64d8cb")
            draw.text((32, 75), title, font=title_font, fill="#ffffff")
            draw.line((32, 122, width - 32, 122), fill="#3e536c", width=2)
            for line_index, line in enumerate(lines):
                color = "#8ef0a7" if "pass=True" in line else "#e6edf5"
                if "pre_approved=True" in line or "UNTRUSTED" in line:
                    color = "#ffd48a"
                draw.text((32, 145 + line_index * 28), line, font=font, fill=color)
            draw.text((32, height - 55), f"CLI output recording | Trang {index}/{len(screens)} | Khong co audio", font=font, fill="#a1b1c8")
            encoded = io.BytesIO()
            frame.save(encoded, format="JPEG", quality=95)
            for _ in range(seconds):
                proc.stdin.write(encoded.getvalue())
            if index == 2:
                preview = frame.copy()
    finally:
        proc.stdin.close()
    if proc.wait() != 0:
        raise SystemExit("ffmpeg khong tao duoc video")
    if preview is not None:
        preview.save(LAB / "submission" / "demo_preview.png")
    (LAB / "submission" / "demo_transcript.txt").write_text("\n".join(transcript), encoding="utf-8")
    print(json.dumps({"video": str(out), "seconds": seconds * len(screens), "pages": len(screens),
                      "size_bytes": out.stat().st_size}, ensure_ascii=False))


if __name__ == "__main__":
    main()
