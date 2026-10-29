import json
import sys
from pathlib import Path

CELL_MARKER = ""


def lines_of(cell):
    src = cell.get("source", [])
    if isinstance(src, list):
        src = "".join(src)
    return src.splitlines()


def comment(line):
    return ("# " + line).rstrip()


def code_line(line):
    return comment(line) if line.lstrip().startswith(("%", "!")) else line


def translate(cell):
    if cell["cell_type"] == "code":
        body = map(code_line, lines_of(cell))
    else:
        body = map(comment, lines_of(cell))
    return CELL_MARKER + "\n".join(body) + "\n"


def is_exercise(cell):
    lines = lines_of(cell)
    return cell["cell_type"] == "markdown" and bool(lines) and "# Ćwiczenie" in lines[0]


def main():
    if len(sys.argv) != 2:
        sys.exit(f"Użycie: python {sys.argv[0]} plik.ipynb")

    src = Path(sys.argv[1])
    if not src.exists():
        sys.exit(f"Nie ma pliku: {src}")

    with open(src, encoding="utf-8") as f:
        cells = json.load(f)["cells"]

    texts = list(map(translate, cells))
    with open(src.with_suffix(".py"), "w", encoding="utf-8") as f:
        print(*texts, file=f, sep="\n")

    count = sum(1 for _ in filter(is_exercise, cells))
    print("Liczba ćwiczeń:", count)


if __name__ == "__main__":
    main()
