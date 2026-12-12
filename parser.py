"""Plain-text extraction from PDF and DOCX resumes."""
from io import BytesIO
from typing import Any, Iterator

import fitz  # PyMuPDF
from docx import Document
from docx.table import Table


class DocumentParseError(Exception):
    """Raised when a document is corrupt, encrypted or has no text."""


def _require_text(text: str) -> str:
    text = text.strip()
    if not text:
        raise DocumentParseError("No text found. Scanned or image-only files are not supported.")
    return text


def extract_text_from_pdf(file_bytes: bytes) -> str:
    """Return the text of every page of a PDF."""
    try:
        with fitz.open(stream=file_bytes, filetype="pdf") as doc:
            if doc.needs_pass:
                raise DocumentParseError("The PDF is password-protected.")
            text = "\n".join(page.get_text("text", sort=True) for page in doc)
    except DocumentParseError:
        raise
    except Exception as exc:
        raise DocumentParseError("Could not read the PDF. It may be corrupt.") from exc
    return _require_text(text)


def _iter_blocks(container: Any) -> Iterator[str]:
    """Yield paragraph text in body order, including (nested) table cells."""
    for block in container.iter_inner_content():
        if isinstance(block, Table):
            for row in block.rows:
                seen: set[int] = set()
                for cell in row.cells:
                    if id(cell._tc) not in seen:  # merged cells repeat
                        seen.add(id(cell._tc))
                        yield from _iter_blocks(cell)
        else:
            yield block.text


def extract_text_from_docx(file_bytes: bytes) -> str:
    """Return header, paragraph and table text of a DOCX."""
    try:
        doc = Document(BytesIO(file_bytes))
        parts = [p.text for s in doc.sections for p in s.header.paragraphs]
        parts.extend(_iter_blocks(doc))
    except Exception as exc:
        raise DocumentParseError("Could not read the DOCX. It may be corrupt.") from exc
    return _require_text("\n".join(parts))


def extract_text(filename: str, file_bytes: bytes) -> str:
    """Dispatch on file extension."""
    name = filename.lower()
    if name.endswith(".pdf"):
        return extract_text_from_pdf(file_bytes)
    if name.endswith(".docx"):
        return extract_text_from_docx(file_bytes)
    raise DocumentParseError("Unsupported file type. Upload a .pdf or .docx file.")
