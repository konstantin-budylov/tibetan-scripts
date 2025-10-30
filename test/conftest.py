"""
Pytest configuration and shared fixtures for Tibetan Scripts tests.
"""
import pytest
from pathlib import Path
import tempfile
import shutil


@pytest.fixture
def temp_dir():
    """Create a temporary directory for test files."""
    tmpdir = tempfile.mkdtemp()
    yield Path(tmpdir)
    shutil.rmtree(tmpdir)


@pytest.fixture
def sample_pdf_path():
    """Path to sample PDF file for testing."""
    test_dir = Path(__file__).parent
    sample_pdf = test_dir / "sources" / "1perpage_test.pdf"
    if sample_pdf.exists():
        return sample_pdf
    return None


@pytest.fixture
def mock_pdf_content():
    """Mock PDF content for testing without real PDF files."""
    from io import BytesIO
    # Simple mock PDF structure
    pdf_header = b"%PDF-1.4\n"
    pdf_footer = b"%%EOF\n"
    return BytesIO(pdf_header + b"Mock PDF content\n" + pdf_footer)

