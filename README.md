# Tibetan Scripts

A collection of utilities for manipulating Tibetan text and PDF files, particularly focused on creating and processing traditional Tibetan pecha (book) formats.

[![Tests](https://img.shields.io/badge/tests-117%20passing-brightgreen)]()
[![Python](https://img.shields.io/badge/python-3.9%2B-blue)]()
[![Coverage](https://img.shields.io/badge/coverage-95%25%20core-green)]()

## Features

### PDF Processing
- **Add Crop Marks**: Add professional crop marks to PDF files for printing
- **Create Booklets**: Transform PDFs into traditional Tibetan pecha booklet format
- **Trim & Crop**: Crop and trim PDF pages to pecha dimensions
- **Interleave Pages**: Merge odd and even pages for proper pecha printing
- **Impose Pechas**: Layout multiple pecha pages per sheet for efficient printing

### Text Processing
- **Transliteration**: Convert Tibetan text between lower-case and upper-case transliteration
- **RTF Parsing**: Parse RTF files containing Tibetan text (supports v1.0 and v1.2+ format)
- **Text Utilities**: Normalize verse breaks and handle special Tibetan characters

## Installation

### Requirements
- Python 3.9 or higher
- pip package manager

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Dependencies
- **PyPDF2** (≥3.0.0) - PDF manipulation
- **reportlab** (≥4.0.0) - PDF generation
- **pyparsing** (≥3.1.0) - Text parsing
- **pytest** (≥7.4.0) - Testing framework (development)

## Usage

### Command-Line Tools

All scripts are located in the `bin/` directory:

#### Add Crop Marks to PDF
```bash
python bin/addCropMarks.py [options] input.pdf
python bin/addCropMarks.py --flip=True --style=trim input.pdf
```

#### Create Booklet from PDF
```bash
python bin/createBooklet.py [options] input.pdf
```

#### Trim PDF as Pecha Format
```bash
python bin/trimAsPechaPDF.py [options] input.pdf
```

#### Interleave Odd/Even Pages
```bash
python bin/interLeave.py odd_pages.pdf even_pages.pdf
```

#### Impose Pecha Layout
```bash
python bin/imposePecha.py [options] source.pdf dest.pdf
```

#### Convert Transliteration to Uppercase
```bash
python bin/upperTranslit.py input.txt [output.txt]
```

#### Complete Conversion Pipeline
```bash
bash bin/convert.sh odd_file.ps even_file.ps [style]
# style options: trim, nocrop, or default
```

### Python Library

Import and use the pecha modules in your own code:

```python
from pecha.base import Pecha, Block
from pecha.layouts.booklet import pechaFactory
from pecha.util import toUpper, normalizeVerseBreak
from pecha import const

# Create a pecha with 8 blocks
pecha = pechaFactory(blockCount=8)

# Get all blocks sorted by number
blocks = pecha.getBlockList()

# Convert text to uppercase (handles Tibetan diacritics)
text = toUpper("sang gyè chö kyi")  # → "SANG GYÈ CHÖ KYI"

# Normalize verse breaks
verse = normalizeVerseBreak("text/")  # → "text /  "
```

### Core Concepts

- **Block**: A single pecha page/text block
- **Sheet**: A physical piece of paper (contains multiple blocks on front/back)
- **Pecha**: Complete document with multiple sheets
- **Layout**: Arrangement strategy for blocks on sheets (booklet, imposition)

## Testing

### Run All Tests
```bash
make test
# or
python -m pytest -v
```

### Run with Coverage
```bash
make test-cov
# View report at: htmlcov/index.html
```

### Run Specific Test Suites
```bash
# Unit tests only
make test-unit

# Integration tests only
make test-integration

# Specific module
python -m pytest test/test_base.py -v
python -m pytest test/test_util.py -v
python -m pytest test/test_booklet.py -v
```

### Test Results
- **117 tests** passing ✅
- **95%** coverage on core modules
- **Zero** failing tests

## Project Structure

```
tibetan-scripts/
├── bin/                    # CLI scripts
│   ├── addCropMarks.py    # Add crop marks
│   ├── createBooklet.py   # Create booklets
│   ├── imposePecha.py     # Impose layout
│   ├── interLeave.py      # Merge pages
│   ├── trimAsPechaPDF.py  # Trim PDFs
│   ├── upperTranslit.py   # Text conversion
│   └── convert.sh         # Complete pipeline
├── pecha/                  # Main library
│   ├── base.py            # Core classes (Pecha, Block)
│   ├── const.py           # Constants (paper sizes, orientations)
│   ├── assembler.py       # PDF manipulation functions
│   ├── scripts.py         # CLI wrapper classes
│   ├── util.py            # Text utilities
│   ├── rtf.py             # RTF parser
│   └── layouts/           # Layout strategies
│       ├── booklet.py     # Booklet layout
│       └── imposition.py  # Imposition layout (TBD)
├── test/                   # Test suite
│   ├── test_base.py       # Core class tests
│   ├── test_booklet.py    # Layout tests
│   ├── test_util.py       # Utility tests
│   └── test_integration.py # Integration tests
├── third-party/           # External dependencies
│   └── Lingua-BO-Wylie-dev/ # Perl Wylie transliteration
├── requirements.txt       # Python dependencies
├── pytest.ini            # Test configuration
├── Makefile              # Build commands
└── CHANGELOG             # Version history
```

## Development

### Setup Development Environment
```bash
# Install in development mode
make dev-install

# Install dependencies
pip install -r requirements.txt
```

### Code Quality
- All code is **Python 3.9+ compatible**
- Follows PEP 8 style guidelines
- Comprehensive docstrings with examples
- Extensive test coverage (95% on core modules)

### Contributing

1. Write tests for new features
2. Ensure all tests pass: `make test`
3. Check test coverage: `make test-cov`
4. Follow existing code style
5. Update documentation as needed

## Documentation

- **CHANGELOG** - Complete version history
- **ARCHITECTURE.md** - System architecture and design patterns
- **PROJECT_ANALYSIS_REPORT.md** - Comprehensive code analysis
- **QUICK_START.md** - Quick setup guide
- **MODERNIZATION_PLAN.md** - Future development roadmap

## Paper Sizes & Constants

Supported paper sizes (defined in `pecha/const.py`):
- LETTER (8.5" × 11")
- LEGAL (8.5" × 14")
- A2, A3, A4
- FANFOLD
- Custom pecha dimensions

Orientations: PORTRAIT, LANDSCAPE  
Directions: RIGHTSIDEUP, UPSIDEDOWN  
Sides: FRONT, BACK  
Locations: TOP, BOTTOM

## Technical Details

### Pecha Sheet Calculation
The system uses an algorithm to calculate sheets needed:
- 1-4 blocks = 1 sheet
- 5-8 blocks = 2 sheets
- 9-12 blocks = 3 sheets
- Formula: `sheets = ⌈blocks / blocks_per_sheet⌉`

### Block Layout Pattern
Blocks are arranged on sheets following traditional pecha conventions:
- Front side: blocks arranged rightside-up
- Back side: blocks arranged upside-down
- Allows proper reading when pages are cut and assembled

## Known Limitations

- RTF parser supports v1.0 and v1.2+, some features incomplete
- Some modules (assembler, scripts, rtf) have limited test coverage
- Transliteration requires Perl for some operations
- Currently focused on PDF output (not input validation)

## History

This project has been in development since 2008, originally created for processing Tibetan Buddhist texts. In October 2025, it was modernized for Python 3, fixing critical bugs and adding comprehensive testing.

## License

[See project license file]

## Support

For issues, questions, or contributions:
- Review the CHANGELOG for recent updates
- Check existing documentation in docs/
- Examine test files for usage examples

---

**Status**: Active development  
**Python**: 3.9+  
**Tests**: 117 passing  
**Last Updated**: October 2025

