#!/usr/bin/env python3
"""Μετατρέπει όλα τα .pptx ενός φακέλου σε .pdf και αργό _eclass.gif (3.5s/διαφάνεια)."""
import glob
import os
import subprocess
import sys
from PIL import Image


def convert_folder(folder: str, delay_ms: int = 3500) -> None:
    pptx_files = sorted(glob.glob(os.path.join(folder, "*.pptx")))
    if not pptx_files:
        print(f"Δεν βρέθηκαν αρχεία .pptx στον φάκελο: {folder}")
        return

    for pptx in pptx_files:
        base = os.path.splitext(os.path.basename(pptx))[0]
        subprocess.run(
            ["libreoffice", "--headless", "--convert-to", "pdf", "--outdir", folder, pptx],
            check=True,
        )
        pdf_path = os.path.join(folder, f"{base}.pdf")
        prefix = os.path.join(folder, f"__tmp_{base}")
        subprocess.run(["pdftoppm", "-png", "-r", "150", pdf_path, prefix], check=True)

        slide_pngs = sorted(glob.glob(f"{prefix}-*.png"))
        frames = [Image.open(p).convert("RGB").resize((1280, 720), Image.Resampling.LANCZOS) for p in slide_pngs]
        gif_path = os.path.join(folder, f"{base}_eclass.gif")
        frames[0].save(
            gif_path,
            save_all=True,
            append_images=frames[1:],
            duration=delay_ms,
            loop=0,
            optimize=True,
        )
        for p in slide_pngs:
            os.remove(p)
        print(f"OK: {base} -> PDF + {base}_eclass.gif ({len(frames)} διαφάνειες @ {delay_ms/1000:.1f}s)")


if __name__ == "__main__":
    target = sys.argv[1] if len(sys.argv) > 1 else os.getcwd()
    convert_folder(target)
