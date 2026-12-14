"""Calibration helper: save a screenshot to measure where the dino is.

Usage, from the dino-bot folder, with the game open at 100 % zoom:
    python -m dino_bot.calibrate
Then open captures/screen.png in Paint: the bottom bar shows the
(x, y) coordinates of the pixel under the mouse.
"""

import time
from pathlib import Path

from dino_bot.screen import Screen, save_png

OUTPUT = Path("captures") / "screen.png"
COUNTDOWN_SECONDS = 3


def main() -> None:
    print(f"Switch to the game. Capturing in {COUNTDOWN_SECONDS} seconds...")
    time.sleep(COUNTDOWN_SECONDS)
    screen = Screen()
    try:
        image = screen.grab(screen.full_region())
    finally:
        screen.close()
    save_png(image, OUTPUT)
    print(f"Saved {OUTPUT} ({image.shape[1]}x{image.shape[0]} px)")


if __name__ == "__main__":
    main()