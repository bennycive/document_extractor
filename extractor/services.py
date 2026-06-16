from __future__ import annotations

import io
import os
from dataclasses import dataclass, field

import pdfplumber
import pytesseract

# A page with fewer real characters than this is treated as a scanned
# image with no usable text layer, and is OCR'd instead.
MIN_TEXT_CHARS = 20

# OCR render resolution; higher is more accurate but slower.
OCR_RESOLUTION = 300

DEFAULT_WINDOWS_TESSERACT = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

tesseract_cmd = os.environ.get("TESSERACT_CMD")
if not tesseract_cmd and os.path.exists(DEFAULT_WINDOWS_TESSERACT):
    tesseract_cmd = DEFAULT_WINDOWS_TESSERACT
if tesseract_cmd:
    pytesseract.pytesseract.tesseract_cmd = tesseract_cmd


@dataclass
class PageResult:
    page_number: int
    text: str
    char_count: int
    source: str  # "text" or "ocr"


@dataclass
class ExtractionResult:
    filename: str
    total_pages: int
    total_chars: int
    pages: list[PageResult] = field(default_factory=list)


def _ocr_page(page) -> str:
    image = page.to_image(resolution=OCR_RESOLUTION).original
    return pytesseract.image_to_string(image)


def extract_pdf(file_obj, filename: str) -> ExtractionResult:
    """
    Extract text from each page of a PDF file-like object.
    Falls back to OCR for pages that have no embedded text layer
    (i.e. scanned/image-only pages). Returns a structured ExtractionResult.
    """
    raw = file_obj.read() if hasattr(file_obj, "read") else file_obj
    pages: list[PageResult] = []

    with pdfplumber.open(io.BytesIO(raw)) as pdf:
        for i, page in enumerate(pdf.pages, start=1):
            text = page.extract_text() or ""
            source = "text"

            if len(text.strip()) < MIN_TEXT_CHARS:
                ocr_text = _ocr_page(page)
                if len(ocr_text.strip()) > len(text.strip()):
                    text = ocr_text
                    source = "ocr"

            pages.append(
                PageResult(
                    page_number=i,
                    text=text.strip(),
                    char_count=len(text),
                    source=source,
                )
            )

    total_chars = sum(p.char_count for p in pages)
    return ExtractionResult(
        filename=filename,
        total_pages=len(pages),
        total_chars=total_chars,
        pages=pages,
    )
