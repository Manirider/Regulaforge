"""
OCR engine abstractions and implementations.

Provides pluggable OCR backends (Tesseract, PaddleOCR) with a common
``OcrEngine`` interface.  Each engine returns structured results with
per-word bounding boxes and confidence scores.
"""

from regulaforge.document_intelligence.ocr.base import OcrEngine, OcrPageResult, OcrResult, OcrWord
from regulaforge.document_intelligence.ocr.paddle_engine import PaddleOcrEngine
from regulaforge.document_intelligence.ocr.tesseract_engine import TesseractEngine

__all__ = [
    "OcrEngine",
    "OcrPageResult",
    "OcrResult",
    "OcrWord",
    "PaddleOcrEngine",
    "TesseractEngine",
]
