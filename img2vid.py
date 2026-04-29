#!/usr/bin/env python3
"""Create a simple video from a single image using ffmpeg."""

from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
from pathlib import Path


def build_command(image: Path, output: Path, duration: int, fps: int, width: int, height: int) -> list[str]:
    return [
        "ffmpeg",
        "-y",
        "-loop",
        "1",
        "-i",
        str(image),
        "-t",
        str(duration),
        "-vf",
        f"scale={width}:{height}:force_original_aspect_ratio=decrease,pad={width}:{height}:(ow-iw)/2:(oh-ih)/2,format=yuv420p",
        "-r",
        str(fps),
        "-c:v",
        "libx264",
        str(output),
    ]


def main() -> int:
    parser = argparse.ArgumentParser(description="Convert one image into a short MP4 video.")
    parser.add_argument("image", type=Path, help="Path to input image")
    parser.add_argument("-o", "--output", type=Path, default=Path("output.mp4"), help="Output mp4 path")
    parser.add_argument("-d", "--duration", type=int, default=5, help="Video length in seconds")
    parser.add_argument("--fps", type=int, default=30, help="Frames per second")
    parser.add_argument("--width", type=int, default=1280, help="Output width")
    parser.add_argument("--height", type=int, default=720, help="Output height")
    args = parser.parse_args()

    if not args.image.exists():
        print(f"Input image not found: {args.image}", file=sys.stderr)
        return 1

    if shutil.which("ffmpeg") is None:
        print("ffmpeg is required but was not found in PATH.", file=sys.stderr)
        return 1

    cmd = build_command(args.image, args.output, args.duration, args.fps, args.width, args.height)
    print("Running:", " ".join(cmd))
    subprocess.run(cmd, check=True)
    print(f"Video created: {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
