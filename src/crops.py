"""Cuts the part of each wide picture that a phone shows, since a whole desktop screen can't be read at that size.
Run it after adding or replacing a wide picture: python3 src/crops.py. site-groups-s.webp is the same page taken on a phone, so it has no box. Boxes are left, top, right, bottom on a copy 771 wide."""
import pathlib
from PIL import Image

IMG = pathlib.Path(__file__).resolve().parent.parent / "assets/img"
BOXES = {
    "aging": (150, 40, 470, 370), "announcements": (133, 35, 500, 335), "billing-overview": (134, 35, 448, 385), "check-ins": (133, 138, 468, 352),
    "club-calendar": (133, 100, 400, 420), "club-events": (419, 100, 762, 478), "club-page": (0, 0, 448, 482), "coach-shifts": (133, 36, 460, 340),
    "document-review": (134, 36, 450, 330), "event-coverage": (133, 168, 475, 440), "family-calendar": (36, 40, 375, 360), "fee-list": (134, 36, 480, 375),
    "households-list": (133, 36, 500, 403), "lanes-week": (133, 120, 500, 425), "meet-answers": (134, 65, 510, 440), "meet-export": (150, 36, 520, 405),
    "progress-report": (133, 200, 512, 482), "relay-builder": (134, 216, 448, 436), "season-plan": (133, 135, 545, 410), "site-sections": (140, 54, 466, 350), "site-templates": (104, 106, 384, 556), "time-standards": (133, 128, 487, 372),
    "today": (134, 36, 428, 333), "top-times-list": (133, 97, 344, 275), "training-analytics": (133, 130, 470, 352), "training-week": (134, 150, 448, 480),
    "volunteer-hours": (133, 135, 549, 470), "volunteer-shifts": (133, 190, 480, 460)}

if __name__ == "__main__":
    for name, box in BOXES.items():
        im = Image.open(IMG / f"{name}.webp").convert("RGB")
        cut = im.crop([round(v * im.width / 771) for v in box])
        if cut.width > 1000:
            cut = cut.resize((1000, round(cut.height * 1000 / cut.width)), Image.LANCZOS)
        cut.save(IMG / f"{name}-s.webp", quality=82, method=6)
        print(name, cut.size)
