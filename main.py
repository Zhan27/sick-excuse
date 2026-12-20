"""Funniest one-line excuse for calling in sick: writes it to /output/entry.txt."""
from pathlib import Path

LINE = "I can't come in — I sneezed once this morning and my cat has already started dividing up my belongings."


def main():
    out = Path("/output")
    try:
        out.mkdir(parents=True, exist_ok=True)
    except OSError:
        out = Path.cwd() / "output"
        out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
