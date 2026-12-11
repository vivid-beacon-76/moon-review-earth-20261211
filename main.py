import os as _os

MAX_LEN = 140

TEXT = (
    "I dragged your oceans for four billion years, and I got "
    "8 billion porch lights and a flag Neil Armstrong stuck in my cheek. "
    "One star."
)


def build():
    line = TEXT.strip()
    assert 1 <= len(line) <= MAX_LEN, len(line)
    return line


def target():
    folder = _os.path.join(_os.getcwd(), "output")
    _os.makedirs(folder, exist_ok=True)
    return _os.path.join(folder, "entry.txt")


def run():
    line = build()
    dest = target()
    try:
        with open(dest, "w", encoding="utf-8") as handle:
            handle.write(line)
    except OSError:
        print(line)
        raise
    _os.chmod(dest, 0o644)
    print(line)


if __name__ == "__main__":
    run()
