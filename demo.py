"""Try the app without a browser: open every page, then run the spelling, image and video tools on made-up input.

The YouTube page is only opened, never used, because a download depends on YouTube. Background removal is not tried,
because it needs a remove.bg key.
"""

import importlib.util
import io
import os
import sys
import tempfile
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from PIL import Image
from streamlit.testing.v1 import AppTest

ROOT = Path(__file__).resolve().parent
os.chdir(ROOT)
sys.path.insert(0, str(ROOT / "vita"))


def page(word):
    return next(path for path in sorted((ROOT / "vita").rglob("*.py")) if word in path.name)


def checked(app, path):
    if app.exception:
        sys.exit(f"FAILED: {path.name} shows an error: {app.exception[0].message}")
    return app


def open_page(path):
    return checked(AppTest.from_file(str(path), default_timeout=60).run(), path)


def video_module():
    spec = importlib.util.spec_from_file_location("video_editor", page("Video Editor"))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def seconds(data):
    import moviepy.editor as editor

    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / "clip.mp4"
        path.write_bytes(data)
        with editor.VideoFileClip(str(path)) as clip:
            return clip.duration


def made_up_clip():
    import moviepy.editor as editor

    def frame(moment):
        picture = np.zeros((120, 160, 3), dtype=np.uint8)
        picture[:, : int(40 * moment) + 1] = (40, 120, 220)
        return picture

    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / "clip.mp4"
        editor.VideoClip(frame, duration=4).write_videofile(str(path), fps=10, codec="libx264", audio=False, verbose=False, logger=None)
        return path.read_bytes()


def main():
    pages = [page(word) for word in ("Welcome", "Spelling", "Image Editor", "Video Editor", "YouTube")]
    for path in pages:
        open_page(path)
    print(f"Pages opened without an error: {len(pages)} of {len(pages)}")

    typed = "I havv goood speling"
    app = open_page(page("Spelling"))
    checked(app.text_area[0].set_value(typed).run(), page("Spelling"))
    corrected = app.markdown[-1].value.strip("`")
    print(f"Spelling: {typed!r} -> {corrected!r}")

    from modules.image_ops import invert_image, png_bytes

    picture = Image.new("RGBA", (64, 48), (255, 200, 0, 128))
    inverted = Image.open(io.BytesIO(png_bytes(invert_image(picture))))
    print(f"Image: colour {picture.getpixel((0, 0))} inverted -> {inverted.getpixel((0, 0))}, saved as {inverted.format}")

    clip = made_up_clip()
    faster = video_module().render_uploaded_video(SimpleNamespace(name="clip.mp4", getvalue=lambda: clip), 2)
    before, after = seconds(clip), seconds(faster)
    print(f"Video: {before:.1f} seconds at speed 2 -> {after:.1f} seconds")

    checks = [corrected == "I have good spelling", inverted.getpixel((0, 0)) == (0, 55, 255, 128), abs(after - before / 2) < 0.3]
    if not all(checks):
        sys.exit("FAILED: a tool gave a wrong result")
    print("OK: all pages open, and the 3 tools gave the expected result")


if __name__ == "__main__":
    main()
