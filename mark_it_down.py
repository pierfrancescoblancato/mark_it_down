import sys
from pathlib import Path

try:
    from markitdown import MarkItDown
except ImportError:
    sys.exit(
        "Error: MarkItDown is not installed in this Python environment.\n"
        f"Run: {sys.executable} -m pip install 'markitdown[pdf,docx,pptx]'"
    )

# --- CONFIGURATION ---
# Paths are relative to the script's folder, not to the terminal's working directory
BASE_DIR = Path(__file__).resolve().parent
INPUT_DIR = BASE_DIR / "file"
OUTPUT_DIR = BASE_DIR / "result"
FORMATS = {".pdf", ".docx", ".pptx"}
# ---------------------


def convert_to_markdown(md: MarkItDown, file_path: Path, destination: Path) -> bool:
    """Convert a file to Markdown. Return True if the conversion succeeds."""
    print(f"Converting '{file_path.name}'...")
    try:
        text = md.convert(str(file_path)).text_content

        if not text or not text.strip():
            print("  Warning: no text extracted. The file may be empty or "
                  "contain only images (OCR is required).")
            return False

        output_file = destination / f"{file_path.stem}_{file_path.suffix[1:].lower()}.md"
        output_file.write_text(text, encoding="utf-8")
    except Exception as error:  # one faulty file must not block the others
        print(f"  Error ({type(error).__name__}): {error}")
        return False

    print(f"  Saved to: {output_file}")
    return True


def main() -> int:
    if not INPUT_DIR.is_dir():
        print(f"Error: the folder '{INPUT_DIR}' does not exist.")
        return 1

    # Comparing against suffix.lower() also matches .PDF, .DOCX and .PPTX
    # Files starting with "~$" are Office temporary files
    files = sorted(
        p for p in INPUT_DIR.iterdir()
        if p.is_file() and p.suffix.lower() in FORMATS and not p.name.startswith("~$")
    )
    if not files:
        print(f"No PDF, Word or PowerPoint files found in '{INPUT_DIR}'.")
        return 1

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    md = MarkItDown()

    succeeded = sum(convert_to_markdown(md, f, OUTPUT_DIR) for f in files)

    print(f"\nDone: {succeeded}/{len(files)} files converted.")
    return 0 if succeeded == len(files) else 1


if __name__ == "__main__":
    sys.exit(main())