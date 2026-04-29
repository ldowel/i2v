# img2vid

Small utility to turn a single image into a short MP4 video.

## Usage

```bash
python3 img2vid.py path/to/image.jpg -o video.mp4 -d 5 --fps 30 --width 1280 --height 720
```

## Notes

- Requires `ffmpeg` installed and available in `PATH`.
- Keeps aspect ratio and pads to requested output size.
