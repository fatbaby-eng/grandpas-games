"""Sort the Gemini batch (December 2026) into the game's asset slots.

Source files live in art/gemini_raw/ (moved there from web/assets/images).
Characters, items, props and UI pieces are cut out of their white backgrounds
with GrabCut; backgrounds are sized to 1280x640.
    python tools/import_gemini.py
"""
import sys
from pathlib import Path
import cv2
import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "art" / "gemini_raw"
IMG = ROOT / "web" / "assets" / "images"
sys.path.insert(0, str(ROOT / "tools"))
from cutout import cutout  # noqa: E402

G = "Gemini_Generated_Image"
# target (relative to web/assets/images), source (relative to art/gemini_raw), flip to face right?
CUTOUTS = [
    # characters (idle + talk)
    ("characters/bill.png", "characters/bill.jfif", True), ("characters/bill_talk.png", "characters/bill_talk.jfif", True),
    ("characters/clam.png", "characters/clam.jfif", False), ("characters/clam_talk.png", "characters/clam_talk.jfif", False),
    ("characters/coral.png", "characters/coral.jfif", False), ("characters/coral_talk.png", "characters/coral_talk.jfif", False),
    ("characters/dj.png", "characters/dj.jfif", True), ("characters/dj_talk.png", "dj_talk.jfif", True),
    ("characters/grandma.png", "characters/grandma.jfif", False), ("characters/grandma_talk.png", "characters/grandma_talk.jfif", False),
    ("characters/pip.png", "characters/pip.jfif", False),
    ("characters/puffer.png", "characters/puffer.jfif", True), ("characters/puffer_talk.png", "characters/puffer_talk.jfif", True),
    ("characters/shelly.png", "characters/shelly.jfif", False), ("characters/shelly_talk.png", "characters/shelly_talk.jfif", False),
    ("characters/sidney.png", "characters/sidney.jfif", False), ("characters/sidney_talk.png", "characters/sidney_talk.jfif", False),
    # items
    ("items/gear.png", "items/gear.jfif", False), ("items/glasses.png", f"{G}_43.jpeg", False),
    ("items/shell_polish.png", f"{G}_42.jpeg", False), ("items/ship_key.png", f"{G}_41.jpeg", False),
    ("items/lantern.png", f"{G}_40.jpeg", False), ("items/crowbar.png", f"{G}_39.jpeg", False),
    ("items/pearl.png", f"{G}_38.jpeg", False), ("items/recipe_page.png", f"{G}_37.jpeg", False),
    ("items/cookie.png", f"{G}_36.jpeg", False), ("items/dance_shoes.png", f"{G}_35.jpeg", False),
    ("items/conch_shell.png", f"{G}_34.jpeg", False), ("items/bubble_helmet.png", f"{G}_32.jpeg", False),
    # props
    ("props/stuck_shell.png", f"{G}_34.jpeg", False),
    ("props/confetti_cannon.png", f"{G}.jpeg", False), ("props/speakers.png", f"{G}_1.jpeg", False),
    ("props/krill.png", f"{G}_11.jpeg", False), ("props/suspicious_rock.png", f"{G}_13.jpeg", False),
    ("props/echo_spot.png", f"{G}_14.jpeg", False), ("props/glow_mushrooms.png", f"{G}_16.jpeg", False),
    ("props/barrel.png", f"{G}_17.jpeg", False), ("props/porthole.png", f"{G}_18.jpeg", False),
    ("props/wheel.png", f"{G}_19.jpeg", False), ("props/snack_stall.png", f"{G}_2.jpeg", False),
    ("props/treasure_room.png", f"{G}_20.jpeg", False), ("props/treasure_door.png", f"{G}_21.jpeg", False),
    ("props/chest_open.png", f"{G}_22.jpeg", False), ("props/chest.png", f"{G}_23.jpeg", False),
    ("props/sleepy_fish.png", f"{G}_24.jpeg", False), ("props/snail.png", f"{G}_25.jpeg", False),
    ("props/to_festival.png", f"{G}_26.jpeg", False), ("props/starfish.png", f"{G}_27.jpeg", False),
    ("props/balloon.png", f"{G}_3.jpeg", False), ("props/tickly_kelp.png", f"{G}_31.jpeg", False),
    ("props/bubble_machine.png", f"{G}_32.jpeg", False), ("props/chatty_clam.png", f"{G}_33.jpeg", False),
    ("props/cookie_table.png", f"{G}_4.jpeg", False), ("props/dance_floor.png", f"{G}_5.jpeg", False),
    ("props/stage.png", f"{G}_6.jpeg", False), ("props/signpost.png", "items/signpost.jfif", False),
    # ui
    ("ui/cursor_arrow.png", f"{G}_10.jpeg", False), ("ui/cursor_talk.png", f"{G}_7.jpeg", False),
    ("ui/cursor_eye.png", f"{G}_8.jpeg", False), ("ui/cursor_hand.png", f"{G}_9.jpeg", False),
    ("ui/logo.png", f"{G}_53.jpeg", False), ("ui/badge.png", "ui/logo.jpeg", False),
]
BACKGROUNDS = [  # target, source, vertical anchor 0=top .. 1=bottom
    ("backgrounds/kelp_forest.jpg", "backgrounds/kelp_forest.jfif", 0.6),
    ("backgrounds/sunken_ship.jpg", "backgrounds/unken_ship.jfif", 0.6),
    ("backgrounds/dark_cave.jpg", "backgrounds/dark_cave.jfif", 0.6),
    ("backgrounds/festival_grounds.jpg", "backgrounds/festival_grounds.jfif", 0.6),
]


def load_rgb(path):
    return np.asarray(Image.open(path).convert("RGB"))[:, :, ::-1].copy()   # BGR for cv2


def cut(src, dst, flip):
    img = load_rgb(src)
    h, w = img.shape[:2]
    m = int(min(w, h) * 0.02)
    tmp = ROOT / "tools" / "_tmp_src.png"
    cv2.imwrite(str(tmp), img)
    out, _ = cutout(str(tmp), (m, m, w - 2 * m, h - 2 * m), iters=6, feather=2)
    tmp.unlink()
    if flip:
        out = cv2.flip(out, 1)
    # trim to a sane size for the web (longest side 1200)
    s = min(1.0, 1200 / max(out.shape[:2]))
    if s < 1:
        out = cv2.resize(out, (int(out.shape[1] * s), int(out.shape[0] * s)), interpolation=cv2.INTER_AREA)
    dst.parent.mkdir(parents=True, exist_ok=True)
    cv2.imwrite(str(dst), out)
    return out.shape[1], out.shape[0]


def background(src, dst, anchor):
    im = Image.open(src).convert("RGB")
    s = 1280 / im.width
    im = im.resize((1280, round(im.height * s)), Image.LANCZOS)
    top = int((im.height - 640) * anchor)
    im.crop((0, top, 1280, top + 640)).save(dst, quality=90)


def main():
    for target, source, flip in CUTOUTS:
        src = RAW / source
        if not src.is_file():
            print("MISSING", source); continue
        w, h = cut(src, IMG / target, flip)
        print(f"{target:34s} <- {source:34s} {w}x{h}{'  (flipped)' if flip else ''}")
    for target, source, anchor in BACKGROUNDS:
        background(RAW / source, IMG / target, anchor); print(f"{target:34s} <- {source}")


if __name__ == "__main__":
    main()
