from __future__ import annotations

import io
from dataclasses import dataclass, field

import pdfplumber


@dataclass
class PageResult:
    page_number: int
    text: str
    char_count: int


@dataclass
class ExtractionResult:
    filename: str
    total_pages: int
    total_chars: int
    pages: list[PageResult] = field(default_factory=list)


def extract_pdf(file_obj, filename: str) -> ExtractionResult:
    """
    Extract text from each page of a PDF file-like object.
    Returns a structured ExtractionResult.
    """
    raw = file_obj.read() if hasattr(file_obj, "read") else file_obj
    pages: list[PageResult] = []

    with pdfplumber.open(io.BytesIO(raw)) as pdf:
        for i, page in enumerate(pdf.pages, start=1):
            text = page.extract_text() or ""
            pages.append(
                PageResult(
                    page_number=i,
                    text=text.strip(),
                    char_count=len(text),
                )
            )

    total_chars = sum(p.char_count for p in pages)
    return ExtractionResult(
        filename=filename,
        total_pages=len(pages),
        total_chars=total_chars,
        pages=pages,
    )
