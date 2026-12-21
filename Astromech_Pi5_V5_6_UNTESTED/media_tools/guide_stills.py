"""Copy the matching stage stills into the guide illustration directory."""
import os
import tempfile
from pathlib import Path
from shutil import copy2

work = Path(os.environ.get("PI5_MEDIA_WORK", str(Path(tempfile.gettempdir()) / "pi5-v56-media")))
output = Path(__file__).resolve().parents[1] / "MakerWorld_Post_Assets" / "Guide_Illustrations"
frames = {
    "Case_Closing.jpg": ("bare", 143),
    "Complete_Exploded.jpg": ("exterior", 111),
    "Cooler_Installation.jpg": ("bare", 37),
    "Pi_Lowering.jpg": ("bare", 73),
    "Dock_Screws.jpg": ("fasteners", 281),
    "Dome_Screws.jpg": ("fasteners", 352),
    "HAT_Lowering.jpg": ("hat", 142),
    "HAT_Upper_Screws.jpg": ("hat", 179),
    "Hatch_Screws.jpg": ("fasteners", 317),
    "Insert_M2_5_Pi.jpg": ("fasteners", 108),
    "Insert_M3_Bottom.jpg": ("fasteners", 37),
    "Insert_M3_Front.jpg": ("fasteners", 73),
    "Insert_M3_Top.jpg": ("fasteners", 2),
    "Pi_Screws.jpg": ("bare", 107),
    "Pi_Screws_Seated.jpg": ("bare", 139),
    "SSD_Ribbon.jpg": ("hat", 222),
    "Standoffs.jpg": ("hat", 107),
}
for name, (folder, frame) in frames.items():
    copy2(work / folder / f"frame_{frame:04}.jpg", output / name)
