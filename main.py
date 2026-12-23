from pathlib import Path


MESSAGE = (
    "dad i know i said i didn’t want you at the hospital but she’s here "
    "and i really want my dad, room 406."
)


def main():
    output = Path("/output")
    try:
        output.mkdir(exist_ok=True)
        (output / "entry.txt").write_text(MESSAGE + "\n", encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(MESSAGE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
