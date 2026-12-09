"""Copy this repository's debugging rule to make.fun's configured output path."""

from pathlib import Path
import os

source = Path(__file__).resolve().parent / "line.txt"
output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def _copy_entry(source_path: Path, output_dir: Path) -> None:
    """Create the destination and preserve the entry file byte for byte."""

    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    # Copy raw bytes to preserve the text and its final newline exactly.
    target.write_bytes(source_path.read_bytes())
    # Make the generated entry readable by everyone.
    target.chmod(0o644)


_copy_entry(source, output_dir)
