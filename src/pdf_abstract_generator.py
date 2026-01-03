#!/usr/bin/env python3
"""
Clean PDF Abstract Generator - Core Functionality Only
"""

import sys
from pathlib import Path
from typing import Optional

class PDFAbstractGenerator:
    """Clean PDF text extraction and abstract generation"""

    def __init__(self):
        self.config = {
            'max_abstract_length': 500,
            'min_text_length': 10,  # Reasonable minimum for short abstracts
            'quality_threshold': 0.1
        }

    def extract_text_from_pdf(self, pdf_path: Path) -> Optional[str]:
        """Extract text from PDF using available methods"""
        if not pdf_path.exists():
            return None

        # Try PyPDF2 first
        try:
            import PyPDF2
            with open(pdf_path, 'rb') as file:
                pdf_reader = PyPDF2.PdfReader(file)
                text = ""
                for page in pdf_reader.pages[:5]:  # First 5 pages
                    text += page.extract_text() + "\n"
                return text.strip()
        except:
            pass

        # Try pdfplumber
        try:
            import pdfplumber
            with pdfplumber.open(pdf_path) as pdf:
                text = ""
                for page in pdf.pages[:5]:  # First 5 pages
                    page_text = page.extract_text()
                    if page_text:
                        text += page_text + "\n"
                return text.strip()
        except:
            pass

        return None

    def validate_text_quality(self, text: str) -> bool:
        """Validate extracted text quality"""
        if not text or len(text) < self.config['min_text_length']:
            return False

        alpha_count = sum(1 for c in text if c.isalpha())
        alpha_ratio = alpha_count / len(text)
        return alpha_ratio >= self.config['quality_threshold']

    def generate_abstract(self, text: str, source_path: Path) -> dict:
        """Generate abstract from text"""
        sentences = text.split('.')[:3]  # First 3 sentences
        abstract = '. '.join(sentences) + '.'

        if len(abstract) > self.config['max_abstract_length']:
            abstract = abstract[:self.config['max_abstract_length']] + '...'

        return {
            'abstract': abstract,
            'source_file': str(source_path),
            'quality_score': len(abstract) / max(len(text), 1)
        }

    def process_pdf(self, pdf_path: Path) -> dict:
        """Process single PDF file"""
        text = self.extract_text_from_pdf(pdf_path)
        if not text:
            return {'status': 'no_text_extracted', 'file': str(pdf_path)}

        if not self.validate_text_quality(text):
            return {'status': 'poor_quality', 'file': str(pdf_path)}

        result = self.generate_abstract(text, pdf_path)
        result['status'] = 'success'
        return result

def main():
    """Main entry point"""
    if len(sys.argv) < 2:
        print("Usage: python src/pdf_abstract_generator.py <pdf_file>")
        return

    pdf_file = Path(sys.argv[1])
    generator = PDFAbstractGenerator()

    result = generator.process_pdf(pdf_file)

    if result['status'] == 'success':
        print(f"Abstract: {result['abstract']}")
    else:
        print(f"Error: {result['status']}")

if __name__ == "__main__":
    main()
