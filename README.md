# PDF Abstract Generator

A comprehensive tool for automatically extracting text from PDF files and generating intelligent abstracts using advanced NLP processing.

## Features

- **Multi-Method Text Extraction**: Uses PyPDF2 and pdfplumber for robust text extraction
- **Intelligent Abstract Generation**: Creates meaningful summaries with configurable length
- **Quality Validation**: Filters out gibberish and low-quality extractions
- **Batch Processing**: Process entire directories of PDF files
- **Progress Tracking**: Real-time progress bars for long operations
- **Configurable Settings**: YAML/INI configuration for customization
- **Error Handling**: Comprehensive error recovery and logging

## Quick Start

```bash
# Install dependencies
pip install PyPDF2 pdfplumber nltk tqdm pyyaml

# Download NLTK data
python -c "import nltk; nltk.download('punkt'); nltk.download('stopwords')"

# Run the generator
python src/pdf_abstract_generator.py --paths /path/to/pdf/directory
```

## Requirements

- Python 3.8+
- PyPDF2>=3.0.0
- pdfplumber>=0.9.0
- nltk>=3.8
- tqdm>=4.64.0
- pyyaml>=6.0

## License

MIT License

---

**Built with recursive doubt methodology for maximum reliability and truth-seeking AI development.**