"""The bot's eyes: read rectangles of the screen as numpy images.

When mss starts, it tells Windows to work in real pixels (DPI awareness),
so the coordinates you measure on a screenshot match the real screen.
"""

from pathlib import Path

import mss
import mss.tools
import numpy as np

# A rectangle on the screen, in real pixels: (left, top, width, height).
Region = tuple[int, int, int, int]

class Screen:
    """Keeps one connection to the screen open and grabs regions from it."""

    def __init__(self) -> None:
        self._sct = mss.MSS()

    def full_region(self) -> Region:
        """The whole primary monitor."""
        monitor = self._sct.primary_monitor
        return monitor["left"], monitor["top"], monitor["width"], monitor["height"]

    def grab(self, region: Region) -> np.ndarray:
        """Return the region as a grayscale image: a 2D array, one number (0-255) per pixel."""
        left, top, width, height = region
        shot = self._sct.grab({"left": left, "top": top, "width": width, "height": height})
        bgra = np.asarray(shot)  # shape (height, width, 4): blue, green, red, alpha
        return bgra[:, :, :3].mean(axis=2).astype(np.uint8)

    def close(self) -> None:
        """Release the connection to the screen."""
        self._sct.close()


def save_png(image: np.ndarray, path: Path) -> None:
    """Save a grayscale image (2D array) as a PNG file."""
    path.parent.mkdir(parents=True, exist_ok=True)
    rgb = np.repeat(image[:, :, np.newaxis], 3, axis=2)  # gray → 3 equal channels
    height, width = image.shape
    mss.tools.to_png(rgb.tobytes(), (width, height), output=str(path))