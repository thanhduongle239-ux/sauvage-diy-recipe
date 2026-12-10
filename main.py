"""Sauvage at Home: print the DIY recipe entry.

Reads RECIPE.md (the entry) and writes it to /output/entry.txt so the
recipe can be read as plain text, then prints a one-line summary.
"""

import pathlib


def main() -> None:
    recipe_path = pathlib.Path(__file__).with_name("RECIPE.md")
    recipe = recipe_path.read_text(encoding="utf-8")
    out_dir = pathlib.Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(recipe, encoding="utf-8")
    print(
        "Sauvage at Home: one DIY recipe — 200-drop concentrate, "
        "55 ml EDP at 18.2%, 2 weeks maceration + 1 week rest."
    )


if __name__ == "__main__":
    main()
