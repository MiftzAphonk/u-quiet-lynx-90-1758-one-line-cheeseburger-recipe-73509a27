"""A classic fast-food cheeseburger, in one tasty line.

Thin seared patty, melty American cheese, diced onion, pickle,
ketchup and mustard on a soft toasted bun -- the whole ritual.
The gate wants one line, 160 characters at most,
written as UTF-8 text to /output/entry.txt.
"""

from pathlib import Path

CAP = 160
RECIPE = (
    "Sear a thin salted beef patty hard, melt American cheese over it, "
    "stack on a toasted soft bun with diced onion, pickle, ketchup and mustard."
)


def destination() -> Path:
    sealed = Path("/output")
    folder = sealed if sealed.is_dir() else Path.cwd() / "output"
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"


def main() -> None:
    line = RECIPE.strip()
    if not 1 <= len(line) <= CAP:
        raise ValueError(f"recipe must be 1..{CAP} characters")
    if "\n" in line or "\r" in line:
        raise ValueError("recipe must stay on one line")
    destination().write_text(line, encoding="utf-8")
    print(f"{line}  [{len(line)}/{CAP} chars]")


if __name__ == "__main__":
    main()
