"""CV-001 Image Basics Toolkit: starter CLI.

Usage examples (run from the project folder):
    python src/main.py --input data/photo.jpg --op info
    python src/main.py --input data/photo.jpg --op resize --width 400 --output out/small.jpg
    python src/main.py --input data/photo.jpg --op gray --output out/gray.jpg
    python src/main.py --input data/photo.jpg --op rotate --angle 90 --output out/rot.jpg
Milestones 1–3 ask you to add: crop, flip, HSV conversion and histogram plots.
"""
import argparse
import sys
from pathlib import Path

import cv2
import numpy as np


def load(path: str) -> np.ndarray:
    img = cv2.imread(path)
    if img is None:
        raise FileNotFoundError(f"Could not read image: {path}")
    return img


def info(img: np.ndarray) -> str:
    h, w = img.shape[:2]
    channels = 1 if img.ndim == 2 else img.shape[2]
    return f"size={w}x{h} channels={channels} dtype={img.dtype} min={img.min()} max={img.max()} mean={img.mean():.1f}"


def resize(img: np.ndarray, width: int) -> np.ndarray:
    h, w = img.shape[:2]
    height = round(h * width / w)  # keep the aspect ratio
    return cv2.resize(img, (width, height), interpolation=cv2.INTER_AREA)


def to_gray(img: np.ndarray) -> np.ndarray:
    return cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)


def rotate(img: np.ndarray, angle: int) -> np.ndarray:
    codes = {90: cv2.ROTATE_90_CLOCKWISE, 180: cv2.ROTATE_180, 270: cv2.ROTATE_90_COUNTERCLOCKWISE}
    if angle not in codes:
        raise ValueError("angle must be 90, 180 or 270")
    return cv2.rotate(img, codes[angle])


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Image Basics Toolkit")
    ap.add_argument("--input", required=True)
    ap.add_argument("--op", choices=["info", "resize", "gray", "rotate"], required=True)
    ap.add_argument("--output")
    ap.add_argument("--width", type=int, default=400)
    ap.add_argument("--angle", type=int, default=90)
    a = ap.parse_args(argv)
    try:
        img = load(a.input)
    except FileNotFoundError as e:
        print(e, file=sys.stderr)
        return 1
    if a.op == "info":
        print(info(img))
        return 0
    result = {"resize": lambda: resize(img, a.width), "gray": lambda: to_gray(img), "rotate": lambda: rotate(img, a.angle)}[a.op]()
    if not a.output:
        print(info(result))
        return 0
    Path(a.output).parent.mkdir(parents=True, exist_ok=True)
    cv2.imwrite(a.output, result)
    print(f"saved {a.output}: {info(result)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
