#!/usr/bin/env python3
"""Παράγει έτοιμα αρχεία HTML για την αρχική σελίδα και κάθε ενότητα του Open eClass."""
import os
import yaml

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONFIG_PATH = os.path.join(BASE_DIR, "config", "course.yaml")
OUT_DIR = os.path.join(BASE_DIR, "dist", "html")


def load_file(path: str) -> str:
    with open(path, "r", encoding="utf-8") as f:
        return f.read()


def main() -> None:
    with open(CONFIG_PATH, "r", encoding="utf-8") as f:
        cfg = yaml.safe_load(f)

    os.makedirs(OUT_DIR, exist_ok=True)
    homepage_tpl = load_file(os.path.join(BASE_DIR, "templates", "homepage-eclass.html"))
    unit_tpl = load_file(os.path.join(BASE_DIR, "templates", "unit-eclass.html"))

    homepage_html = (
        homepage_tpl.replace("{{ECLASS_CODE}}", str(cfg["eclass_code"]))
        .replace("{{ROOT_FOLDER}}", cfg["root_folder"])
        .replace("{{COURSE_TITLE}}", cfg["course_title"])
        .replace("{{SCHOOL}}", cfg["school"])
        .replace("{{SCHOOL_YEAR}}", cfg["school_year"])
        .replace("{{METHOD}}", cfg["method"])
        .replace("{{SAFETY_NOTE}}", cfg["safety_note"])
    )
    with open(os.path.join(OUT_DIR, "homepage.html"), "w", encoding="utf-8") as f:
        f.write(homepage_html)

    index_lines = [f"# Οδηγός Ενοτήτων Open eClass — {cfg['course_title']}\n"]
    for u in cfg.get("units", []):
        obj_li = "\n".join(f"    <li>{item}</li>" for item in u.get("objectives", []))
        u_html = (
            unit_tpl.replace("{{ECLASS_CODE}}", str(cfg["eclass_code"]))
            .replace("{{ROOT_FOLDER}}", cfg["root_folder"])
            .replace("{{UNIT_ID}}", u["id"])
            .replace("{{SUMMARY}}", u["summary"])
            .replace("{{OBJECTIVES_LI}}", obj_li)
        )
        out_file = os.path.join(OUT_DIR, f"unit_{u['id']}.html")
        with open(out_file, "w", encoding="utf-8") as f:
            f.write(u_html)
        index_lines.append(f"## {u['title']}\n- Ετικέτες: `{u.get('tags', '')}`\n- Αρχείο HTML: `dist/html/unit_{u['id']}.html`\n")

    with open(os.path.join(OUT_DIR, "INDEX.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(index_lines))

    print(f"OK: Δημιουργήθηκαν homepage.html + {len(cfg.get('units', []))} ενότητες στο {OUT_DIR}")


if __name__ == "__main__":
    main()
