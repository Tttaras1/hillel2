from pathlib import Path


def main() -> None:
    file_path = Path(__file__).resolve().parent / "1.txt"
    print(file_path.read_text(encoding="utf-8"))


if __name__ == "__main__":
    main()
