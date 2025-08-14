
import os
from PyPDF2 import PdfReader

def extract_text_from_pdf(path: str) -> str:
    with open(path, 'rb') as f:
        reader = PdfReader(f)
        texts = []
        for page in reader.pages:
            try:
                texts.append(page.extract_text() or '')
            except Exception:
                pass
        return '\n'.join(texts)

def extract_text_from_txt(path: str) -> str:
    with open(path, 'r', encoding='utf-8', errors='ignore') as f:
        return f.read()
