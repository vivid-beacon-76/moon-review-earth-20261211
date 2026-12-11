import os as _os

LIMIT = 140

PARTS = [
    "Four billion years pulling your tides, ",
    "and you pay me with 8 billion porch lights ",
    "and Neil Armstrong planting a flag in my face. ",
    "Two stars.",
]


def compose():
    text = "".join(PARTS).strip()
    assert 1 <= len(text) <= LIMIT, len(text)
    return text


def _write_to(folder, text):
    _os.makedirs(folder, exist_ok=True)
    path = _os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8") as out:
        out.write(text)
    _os.chmod(path, 0o644)
    with open(path, encoding="utf-8") as check:
        assert check.read() == text
    return path


def deliver(text):
    try:
        return _write_to(_os.path.join(_os.getcwd(), "output"), text)
    except OSError:
        return _write_to(_os.path.join(_os.sep, "output"), text)


def main():
    text = compose()
    try:
        deliver(text)
    except OSError:
        pass
    print(text)
    assert text == text.strip()


if __name__ == "__main__":
    main()
