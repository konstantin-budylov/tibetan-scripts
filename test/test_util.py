"""
Unit tests for pecha.util module.
"""
import pytest
from pecha.util import toUpper, normalizeVerseBreak


class TestToUpper:
    """Tests for toUpper function."""

    def test_basic_uppercase(self):
        """Test basic string uppercasing."""
        assert toUpper("hello") == "HELLO"
        assert toUpper("world") == "WORLD"

    def test_already_uppercase(self):
        """Test string that's already uppercase."""
        assert toUpper("HELLO") == "HELLO"

    def test_mixed_case(self):
        """Test mixed case string."""
        assert toUpper("Hello World") == "HELLO WORLD"

    def test_accented_e(self):
        """Test è to È conversion."""
        assert toUpper("è") == "È"
        assert toUpper("café") == "CAFÉ"

    def test_accented_u(self):
        """Test ü to Ü conversion."""
        assert toUpper("ü") == "Ü"
        assert toUpper("über") == "ÜBER"

    def test_accented_o(self):
        """Test ö to Ö conversion."""
        assert toUpper("ö") == "Ö"
        assert toUpper("schön") == "SCHÖN"

    def test_all_accented_chars(self):
        """Test all accented characters together."""
        result = toUpper("è ü ö")
        assert "È" in result
        assert "Ü" in result
        assert "Ö" in result

    def test_tibetan_example(self):
        """Test with Tibetan transliteration example."""
        data = " Sang gyè\n chag dü\n chö kyi"
        result = toUpper(data)
        assert "SANG GYÈ" in result
        assert "CHAG DÜ" in result
        assert "CHÖ KYI" in result

    def test_empty_string(self):
        """Test with empty string."""
        assert toUpper("") == ""

    def test_whitespace_preserved(self):
        """Test that whitespace is preserved."""
        assert toUpper("  hello  ") == "  HELLO  "
        assert toUpper("hello\nworld") == "HELLO\nWORLD"

    def test_numbers_unchanged(self):
        """Test that numbers are unchanged."""
        assert toUpper("hello123") == "HELLO123"

    def test_special_chars_unchanged(self):
        """Test that special characters are unchanged."""
        assert toUpper("hello!@#$%") == "HELLO!@#$%"


class TestNormalizeVerseBreak:
    """Tests for normalizeVerseBreak function."""

    def test_strip_leading_spaces(self):
        """Test stripping leading spaces."""
        assert normalizeVerseBreak("  TEXT") == "TEXT"

    def test_strip_trailing_spaces(self):
        """Test stripping trailing spaces."""
        assert normalizeVerseBreak("TEXT  ") == "TEXT"

    def test_strip_both_sides(self):
        """Test stripping spaces from both sides."""
        assert normalizeVerseBreak("  TEXT  ") == "TEXT"

    def test_slash_without_spaces(self):
        """Test slash without spaces gets normalized."""
        assert normalizeVerseBreak("TEXT/") == "TEXT /  "

    def test_slash_with_trailing_space(self):
        """Test slash with trailing space."""
        assert normalizeVerseBreak("TEXT/ ") == "TEXT /  "

    def test_slash_with_leading_space(self):
        """Test slash with leading space."""
        assert normalizeVerseBreak("TEXT /") == "TEXT /  "

    def test_slash_with_multiple_spaces(self):
        """Test slash with multiple spaces."""
        assert normalizeVerseBreak("TEXT   /   ") == "TEXT /  "

    def test_multiple_slashes(self):
        """Test multiple slashes in string."""
        result = normalizeVerseBreak("A/B/C")
        # Each slash is normalized: "A /" -> "A /  ", "B /" -> "B /  ", "C" remains
        # The actual behavior strips leading/trailing spaces and normalizes each slash
        assert result == "A /  B /  C"

    def test_example_from_docstring_1(self):
        """Test example 1 from docstring."""
        data = '  CHANG CHUB SEM CHOG RIN PO CHE'
        assert normalizeVerseBreak(data) == 'CHANG CHUB SEM CHOG RIN PO CHE'

    def test_example_from_docstring_2(self):
        """Test example 2 from docstring."""
        data = 'CHANG CHUB SEM CHOG RIN PO CHE /'
        assert normalizeVerseBreak(data) == 'CHANG CHUB SEM CHOG RIN PO CHE /  '

    def test_example_from_docstring_3(self):
        """Test example 3 from docstring."""
        data = 'CHANG CHUB SEM CHOG RIN PO CHE/'
        assert normalizeVerseBreak(data) == 'CHANG CHUB SEM CHOG RIN PO CHE /  '

    def test_example_from_docstring_4(self):
        """Test example 4 from docstring."""
        data = 'CHANG CHUB SEM CHOG RIN PO CHE   /   '
        assert normalizeVerseBreak(data) == 'CHANG CHUB SEM CHOG RIN PO CHE /  '

    def test_example_from_docstring_5(self):
        """Test example 5 from docstring (multiple slashes)."""
        data = 'CHANG CHUB SEM CHOG RIN PO CHE/MA KYE PA NAM KYE GUYR CHIG/'
        expected = 'CHANG CHUB SEM CHOG RIN PO CHE /  MA KYE PA NAM KYE GUYR CHIG /  '
        assert normalizeVerseBreak(data) == expected

    def test_empty_string(self):
        """Test with empty string."""
        assert normalizeVerseBreak("") == ""

    def test_no_slashes(self):
        """Test string without slashes."""
        assert normalizeVerseBreak("HELLO WORLD") == "HELLO WORLD"

    def test_only_slash(self):
        """Test string with only slash."""
        assert normalizeVerseBreak("/") == " /  "

    def test_consecutive_slashes(self):
        """Test consecutive slashes."""
        result = normalizeVerseBreak("TEXT//")
        # Each slash gets normalized independently
        assert " /  " in result

