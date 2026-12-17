"""Reconstruire la vidéo et ses deux images : python render.py."""

from pathlib import Path
import shutil
import subprocess
import sys


ROOT = Path(__file__).resolve().parent


def main():
    if not shutil.which("ffmpeg"):
        sys.exit("FFmpeg est nécessaire. Installez-le puis relancez python render.py.")
    subprocess.run(
        [sys.executable, "-m", "manim", "-qh", "--fps", "30", "sources/continuite.py", "ImageDifferente"],
        cwd=ROOT, check=True,
    )
    destination = ROOT / "docs/videos/continuite_image_differente.mp4"
    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(ROOT / "media/videos/continuite/1080p30/ImageDifferente.mp4", destination)
    images = ROOT / "docs/images"
    images.mkdir(parents=True, exist_ok=True)
    for name, seek in [("continuite_depart.png", []),
                       ("continuite_bilan.png", ["-sseof", "-0.05"])]:
        subprocess.run(
            ["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", *seek,
             "-i", str(destination), "-frames:v", "1", "-update", "1", str(images/name)],
            check=True,
        )
    print("Vidéo et images créées. Ouvrez docs/index.html pour les consulter.")


if __name__ == "__main__":
    main()
