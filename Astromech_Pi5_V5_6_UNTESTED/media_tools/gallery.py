"""Create stills from current V5.6 encoded videos and rendered IO views."""
import os
import subprocess
import tempfile
from pathlib import Path

work = Path(os.environ.get("PI5_MEDIA_WORK", str(Path(tempfile.gettempdir()) / "pi5-v56-media")))
out = Path(__file__).resolve().parents[1] / "MakerWorld_Post_Assets"
video = out / "V5_6_Exploded_Fastener_Assembly_UNTESTED.mp4"

def ffmpeg(*args):
    subprocess.run(["ffmpeg", "-v", "error", "-y", *map(str, args)], check=True)

for name, times in [
    ("V5_6_All_16_Insert_Locations_UNTESTED.png", [.3, 3.8, 7.3, 10.8]),
    ("V5_6_Screw_Locations_UNTESTED.png", [14.3, 28.3, 31.8, 35.3]),
]:
    images = []
    for index, timestamp in enumerate(times):
        path = work / f"{name}_{index}.png"
        images.append(path)
        ffmpeg("-ss", timestamp, "-i", video, "-frames:v", 1, path)
    inputs = [arg for image in images for arg in ("-i", image)]
    ffmpeg(*inputs, "-filter_complex", "[0:v][1:v][2:v][3:v]xstack=inputs=4:layout=0_0|w0_0|0_h0|w0_h0:fill=black", "-frames:v", 1, out / name)

font = "/System/Library/Fonts/Supplemental/Arial Bold.ttf"
regular = "/System/Library/Fonts/Supplemental/Arial.ttf"
title = work / "io_title.txt"
note = work / "io_note.txt"
for image, name, title_line in [
    ("io_overview.jpg", "V5_6_All_8_Cable_Heads_Cutaway_UNTESTED.png", "V5.6 • Actual Pi / HAT inside the case"),
    ("io_assembled.jpg", "V5_6_Complete_Rear_IO_UNTESTED.png", "V5.6 • Rear and left IO access"),
]:
    if not (work / image).exists():
        continue
    title.write_text(title_line)
    note.write_text("Rear: USB-C power (dark), 2 micro-HDMI (purple)   •   Left: Ethernet (gold), 4 USB-A (blue)")
    disclaimer = work / "io_disclaimer.txt"
    disclaimer.write_text("Nominal plug-head envelopes; cable tails illustrative. Physical plug fit, latches and cable load remain untested.")
    filters = [
        "scale=1200:900", "pad=1440:1080:120:95:color=0x646A73",
        "drawbox=x=0:y=0:w=iw:h=95:color=0x121A23:t=fill",
        "drawbox=x=0:y=ih-85:w=iw:h=85:color=0x121A23:t=fill",
        f"drawtext=fontfile='{font}':textfile='{title}':x=35:y=32:fontsize=30:fontcolor=white:expansion=none",
        f"drawtext=fontfile='{regular}':textfile='{note}':x=35:y=h-68:fontsize=21:fontcolor=white:expansion=none",
        f"drawtext=fontfile='{regular}':textfile='{disclaimer}':x=35:y=h-35:fontsize=19:fontcolor=0xC2CAD2:expansion=none",
    ]
    ffmpeg("-i", work / image, "-vf", ",".join(filters), "-frames:v", 1, out / name)
