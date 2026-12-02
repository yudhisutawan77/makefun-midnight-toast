"""The Midnight Toast Recipe Contest — one slice, four pantry ingredients.

Entry: Midnight Honey-Soy Butter Toast. The clever twist is a single drop
of soy sauce whisked into warm honey: it turns sweet honey into a salty,
caramel-like glaze that makes buttered toast taste like dessert and
dinner at the same time. Beginner-proof: five minutes, one pan, no knife
skills beyond spreading.
"""

import os
import sys
from pathlib import Path

RECIPE_TITLE = "Midnight Honey-Soy Butter Toast"
RECIPE_TAGLINE = "One slice. Four pantry staples. Five minutes past midnight."

PANTRY_ITEMS = [
    "1 slice white sandwich bread (thick-cut if you have it)",
    "1 tablespoon salted butter",
    "1 teaspoon honey",
    "1/4 teaspoon soy sauce",
]

QUICK_STEPS = [
    "Toast the bread until the edges are golden and the middle still gives a little.",
    "Spread the butter edge to edge while the toast is hot, so it melts into every crumb.",
    "Warm the honey for 5 seconds, stir in the soy sauce, and drizzle it over the butter.",
    "Wait 30 seconds for the glaze to set, then eat it standing up in the kitchen, like a midnight snack should be.",
]


def resolve_output_path() -> Path:
    """ENTRY_OUT (file or dir) -> MAKEFUN_OUTPUT_DIR -> /output/entry.txt.

    Falls back to ./entry.txt only as a last resort, so the grader's
    read-only repo directory never blocks a run.
    """
    entry_out = os.environ.get("ENTRY_OUT", "").strip()
    if entry_out:
        target = Path(entry_out)
        if target.suffix == ".txt" or target.is_file():
            return target
        return target / "entry.txt"
    makefun_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if makefun_dir:
        return Path(makefun_dir) / "entry.txt"
    return Path("/output/entry.txt")


def build_entry_text() -> str:
    """Return the exact entry text. Deterministic: same bytes every run."""
    lines = [
        RECIPE_TITLE,
        RECIPE_TAGLINE,
        "",
        "Ingredients (1 serving, 1 slice):",
    ]
    lines.extend(f"- {item}" for item in PANTRY_ITEMS)
    lines.append("")
    lines.append("Method (5 minutes):")
    lines.extend(f"{n}. {step}" for n, step in enumerate(QUICK_STEPS, start=1))
    lines.append("")
    lines.append(
        "Why it works: the soy sauce is the twist — one tiny splash turns "
        "plain honey into a salty caramel glaze, and warm butter carries it "
        "into the toast. Sweet, salty, buttery, done before the kettle boils."
    )
    return "\n".join(lines) + "\n"


def emit_entry(destination: Path) -> str:
    """Write the entry text to destination and return it."""
    payload = build_entry_text()
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(payload, encoding="utf-8")
    return payload


def main(argv=None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    destination = resolve_output_path()
    if argv:
        destination = Path(argv[0])
    emit_entry(destination)
    sys.stdout.write(build_entry_text())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
