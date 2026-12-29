from pathlib import Path


def read_text_file(file_path: str | Path) -> str:
    """Safely read a UTF-8 text file and return its contents."""
    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"File not found: {path}")
    if not path.is_file():
        raise IsADirectoryError(f"Expected a file, got a directory: {path}")

    try:
        with path.open("r", encoding="utf-8") as f:
            return f.read()
    except UnicodeDecodeError as exc:
        raise ValueError(
            f"Could not decode '{path}' as UTF-8. Check the file encoding."
        ) from exc
    except OSError as exc:
        raise RuntimeError(f"Failed to read '{path}': {exc}") from exc


if __name__ == "__main__":
    sample_path = Path("sample.txt")

    # Create a quick sample file for testing if it doesn't exist yet
    if not sample_path.exists():
        sample_path.write_text(
            "Hello RAG!\nLine 2: UTF-8 check — café, naïve, résumé.\n",
            encoding="utf-8",
        )

    try:
        content = read_text_file(sample_path)
        print(f"Loaded {len(content)} characters from {sample_path}:")
        print("-" * 40)
        print(content)
    except Exception as e:
        print(f"[ERROR] {e}")