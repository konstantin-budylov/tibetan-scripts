"""
Integration tests for Tibetan Scripts.

These tests verify that different components work together correctly.
"""
import pytest
from pathlib import Path
from io import BytesIO
from pecha.base import Pecha, Block
from pecha.layouts.booklet import pechaFactory
from pecha import util


class TestPechaIntegration:
    """Integration tests for Pecha creation and manipulation."""

    def test_full_pecha_workflow(self):
        """Test complete workflow of creating and using a Pecha."""
        # Create pecha
        p = pechaFactory(blockCount=8)

        # Verify structure
        assert p.blockCount == 8
        assert p.sheetCount == 2
        assert len(p.sheets) == 2

        # Get blocks
        blocks = p.getBlockList()
        assert len(blocks) == 8

        # Verify blocks are sorted
        numbers = [b.number for b in blocks]
        assert numbers == list(range(1, 9))

        # Get specific sheet
        sheet1 = p.getSheet(1)
        assert sheet1 is not None
        assert len(sheet1.blocks) > 0

        # Find sheet by block
        sheet_with_block_1 = p.getSheetByBlock(1)
        assert sheet_with_block_1 is not None

    def test_pecha_with_varying_sizes(self):
        """Test creating pechas of different sizes."""
        sizes = [1, 4, 8, 12, 16, 20]

        for size in sizes:
            p = pechaFactory(blockCount=size)
            assert p.blockCount == size
            assert len(p.getBlockList()) == size

            # Verify all block numbers are unique
            numbers = [b.number for b in p.getBlockList()]
            assert len(numbers) == len(set(numbers))

    def test_pecha_block_properties_consistency(self):
        """Test that block properties are consistent across sheets."""
        p = pechaFactory(blockCount=16)

        blocks = p.getBlockList()
        for block in blocks:
            # Verify block has sheet reference
            assert block.sheet is not None

            # Verify block is in its sheet's blocks
            assert block in block.sheet.blocks

    def test_multiple_pechas_independence(self):
        """Test that multiple pechas don't interfere with each other."""
        p1 = pechaFactory(blockCount=4)
        p2 = pechaFactory(blockCount=8)

        assert p1.blockCount == 4
        assert p2.blockCount == 8

        assert len(p1.sheets) == 1
        assert len(p2.sheets) == 2

        # Verify they're independent
        assert p1.sheets is not p2.sheets


class TestUtilIntegration:
    """Integration tests for util functions."""

    def test_text_processing_pipeline(self):
        """Test combining util functions."""
        # Original text with various characteristics
        text = "  sang gyè / chag dü / chö kyi  "

        # Normalize verse breaks first
        normalized = util.normalizeVerseBreak(text)
        assert " /  " in normalized

        # Then uppercase
        result = util.toUpper(normalized)
        assert "SANG GYÈ" in result
        assert "CHAG DÜ" in result
        assert "CHÖ KYI" in result
        assert " /  " in result

    def test_batch_text_processing(self):
        """Test processing multiple texts."""
        texts = [
            "hello è",
            "world ü",
            "test ö",
        ]

        results = [util.toUpper(t) for t in texts]

        assert "È" in results[0]
        assert "Ü" in results[1]
        assert "Ö" in results[2]

    def test_verse_break_on_multiline(self):
        """Test normalizeVerseBreak on multiline text."""
        text = """LINE ONE /
        LINE TWO /
        LINE THREE /"""

        result = util.normalizeVerseBreak(text)
        # Each line should have normalized slashes
        lines = result.split('\n')
        for line in lines:
            if '/' in line:
                assert ' /  ' in line or line.strip() == ''


@pytest.mark.integration
class TestEndToEnd:
    """End-to-end integration tests."""

    def test_create_and_query_pecha(self):
        """Test creating a pecha and querying its structure."""
        # Create
        p = pechaFactory(blockCount=14)

        # Query structure
        assert p.blockCount == 14
        assert p.sheetCount == 4

        # Get all blocks and verify
        all_blocks = p.getBlockList()
        assert len(all_blocks) == 14

        # Query specific elements
        first_sheet = p.getSheet(1)
        assert first_sheet is not None
        assert len(first_sheet.blocks) > 0

        # Find sheets by blocks
        for i in range(1, 15):
            sheet = p.getSheetByBlock(i)
            assert sheet is not None, f"Could not find sheet for block {i}"

    def test_block_comparison_and_sorting(self):
        """Test that blocks can be compared and sorted correctly."""
        p = pechaFactory(blockCount=10)
        blocks = p.getBlockList()

        # Shuffle blocks
        import random
        shuffled = blocks.copy()
        random.shuffle(shuffled)

        # Sort them
        sorted_blocks = sorted(shuffled)

        # Verify order
        numbers = [b.number for b in sorted_blocks]
        assert numbers == list(range(1, 11))

    def test_pecha_modification(self):
        """Test modifying pecha after creation."""
        p = pechaFactory(blockCount=8)
        original_count = p.blockCount

        # Modify block count
        p.blockCount = 12

        # Verify change
        assert p.blockCount == 12
        assert p.blockCount != original_count
        assert p.sheetCount == 3  # Should recalculate


@pytest.mark.slow
class TestPerformance:
    """Performance-related integration tests."""

    def test_large_pecha_creation(self):
        """Test creating a large pecha doesn't hang."""
        p = pechaFactory(blockCount=1000)
        assert p.blockCount == 1000
        assert len(p.getBlockList()) == 1000

    def test_many_small_pechas(self):
        """Test creating many small pechas."""
        pechas = [pechaFactory(blockCount=4) for _ in range(100)]
        assert len(pechas) == 100
        assert all(p.blockCount == 4 for p in pechas)

    def test_text_processing_performance(self):
        """Test text processing on large text."""
        # Create large text
        large_text = " ".join(["word è ü ö"] * 1000)

        # Process it
        result = util.toUpper(large_text)

        # Verify it worked
        assert "È" in result
        assert len(result) > 0

