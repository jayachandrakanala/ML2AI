"""Generate a current Markdown inventory of supported local documents."""

from datetime import datetime, timezone
from pathlib import Path

from src.image_store import SUPPORTED_IMAGE_EXTENSIONS

SUPPORTED_DOCUMENT_EXTENSIONS = {
    ".md",
    ".pdf",
    ".txt",
    *SUPPORTED_IMAGE_EXTENSIONS,
}


def generate_document_index(
    documents_directory: str | Path | None = None,
) -> Path:
    """Create or refresh ``documents/index.md`` from supported source files."""
    documents_root = (
        Path(documents_directory)
        if documents_directory is not None
        else Path(__file__).resolve().parent.parent / "documents"
    )
    documents_root.mkdir(parents=True, exist_ok=True)
    index_path = documents_root / "index.md"

    entries = []
    for path in sorted(
        documents_root.rglob("*"), key=lambda item: item.as_posix().casefold()
    ):
        if path.is_symlink() or not path.is_file():
            continue
        relative_path = path.relative_to(documents_root)
        if (
            path == index_path
            or path.suffix.lower() not in SUPPORTED_DOCUMENT_EXTENSIONS
            or any(
                part.startswith(".") or part == "__pycache__"
                for part in relative_path.parts
            )
        ):
            continue
        try:
            file_stat = path.stat()
        except FileNotFoundError:
            continue
        modified = datetime.fromtimestamp(
            file_stat.st_mtime, timezone.utc
        ).strftime("%Y-%m-%d %H:%M:%S.%f UTC")
        entries.append(
            f"- `{relative_path.as_posix()}` | {file_stat.st_size} bytes"
            f" | updated {modified}"
        )

    index_content = [
        "# Laddu Bullodu Document Index",
        "",
        "> Automatically generated from supported files under `documents/`. "
        "Do not edit by hand.",
        "",
        "## Available documents",
        "",
        *(entries or ["- No supported documents are currently available."]),
        "",
    ]
    content = "\n".join(index_content)
    if not index_path.exists() or index_path.read_text(encoding="utf-8") != content:
        index_path.write_text(content, encoding="utf-8")
    return index_path
