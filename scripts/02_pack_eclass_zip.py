#!/usr/bin/env python3
"""Ελέγχει την τυποποιημένη ονοματολογία και πακετάρει τα αρχεία σε .zip για τα Έγγραφα eClass."""
import os
import zipfile
import yaml

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONFIG_PATH = os.path.join(BASE_DIR, "config", "course.yaml")


def main() -> None:
    with open(CONFIG_PATH, "r", encoding="utf-8") as f:
        cfg = yaml.safe_load(f)

    root_folder = cfg["root_folder"]
    bundle_dir = os.path.join(BASE_DIR, "dist", root_folder)
    if not os.path.isdir(bundle_dir):
        print(f"ΠΡΟΣΟΧΗ: Δεν βρέθηκε ο φάκελος {bundle_dir}. Τοποθετήστε εκεί τους φακέλους ενοτήτων (π.χ. k01/) και ξανατρέξτε.")
        return

    zip_path = os.path.join(BASE_DIR, "dist", f"{root_folder}-yliko-eclass.zip")
    count = 0
    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zf:
        for dirpath, _, filenames in os.walk(bundle_dir):
            for fname in sorted(filenames):
                if " " in fname or not fname.isascii():
                    raise ValueError(f"Μη έγκυρο όνομα αρχείου για eClass (μόνο ASCII χωρίς κενά): {fname}")
                full_path = os.path.join(dirpath, fname)
                rel_path = os.path.relpath(full_path, os.path.join(BASE_DIR, "dist"))
                zf.write(full_path, rel_path)
                count += 1

    print(f"OK: Δημιουργήθηκε το {zip_path} με {count} αρχεία.")


if __name__ == "__main__":
    main()
