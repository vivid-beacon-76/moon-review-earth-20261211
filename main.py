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


def dest_path():
    directory = _os.path.join(_os.getcwd(), "output")
    _os.makedirs(directory, exist_ok=True)
    return _os.path.join(directory, "entry.txt")


def main():
    text = compose()
    path = dest_path()
    try:
        with open(path, "w", encoding="utf-8") as out:
            out.write(text)
    except OSError:
        print(text)
        raise
    _os.chmod(path, 0o644)
    with open(path, encoding="utf-8") as check:
        assert check.read() == text
    print(text)
    assert text == text.strip()


if __name__ == "__main__":
    main()
