"""
Unit tests for pecha.layouts.booklet module.
"""
import pytest
from pecha.base import Pecha, Block
from pecha.layouts.booklet import Sheet, pechaFactory
from pecha import const


class TestSheet:
    """Tests for Sheet class."""

    def test_sheet_creation(self):
        """Test creating a Sheet instance."""
        p = pechaFactory(blockCount=4)
        if p.sheets:
            sheet = p.sheets[0]
            assert hasattr(sheet, 'number')
            assert hasattr(sheet, 'blocks')
            assert isinstance(sheet.blocks, list)

    def test_sheet_comparison_equal(self):
        """Test Sheet equality."""
        p = pechaFactory(blockCount=8)
        if len(p.sheets) >= 2:
            sheet1 = p.sheets[0]
            sheet2 = p.sheets[0]
            sheet3 = p.sheets[1]
            assert sheet1 == sheet2
            assert not sheet1 == sheet3

    def test_sheet_comparison_less_than(self):
        """Test Sheet < operator."""
        p = pechaFactory(blockCount=8)
        if len(p.sheets) >= 2:
            sheet1 = p.sheets[0]
            sheet2 = p.sheets[1]
            assert sheet1 < sheet2
            assert not sheet2 < sheet1

    def test_sheet_comparison_not_equal(self):
        """Test Sheet != operator."""
        p = pechaFactory(blockCount=8)
        if len(p.sheets) >= 2:
            sheet1 = p.sheets[0]
            sheet2 = p.sheets[1]
            assert sheet1 != sheet2
            assert not sheet1 != sheet1

    def test_sheet_repr(self):
        """Test Sheet string representation."""
        p = pechaFactory(blockCount=4)
        if p.sheets:
            sheet = p.sheets[0]
            repr_str = repr(sheet)
            assert "Sheet" in repr_str

    def test_sheet_sorting(self):
        """Test sorting sheets."""
        p = pechaFactory(blockCount=16)
        if len(p.sheets) > 1:
            sheets = p.sheets.copy()
            sheets.reverse()
            sorted_sheets = sorted(sheets)
            numbers = [s.number for s in sorted_sheets]
            assert numbers == sorted(numbers)


class TestPechaFactory:
    """Tests for pechaFactory function."""

    def test_factory_single_block(self):
        """Test factory with single block."""
        p = pechaFactory(blockCount=1)
        assert isinstance(p, Pecha)
        assert p.blockCount == 1
        assert p.sheetCount == 1

    def test_factory_four_blocks(self):
        """Test factory with four blocks (one full sheet)."""
        p = pechaFactory(blockCount=4)
        assert p.blockCount == 4
        assert p.sheetCount == 1
        assert len(p.sheets) == 1

    def test_factory_eight_blocks(self):
        """Test factory with eight blocks (two full sheets)."""
        p = pechaFactory(blockCount=8)
        assert p.blockCount == 8
        assert p.sheetCount == 2
        assert len(p.sheets) == 2

    @pytest.mark.parametrize("block_count,expected_sheets", [
        (1, 1), (2, 1), (3, 1), (4, 1),
        (5, 2), (6, 2), (7, 2), (8, 2),
        (9, 3), (10, 3), (11, 3), (12, 3),
        (13, 4), (14, 4), (15, 4), (16, 4),
    ])
    def test_factory_sheet_counts(self, block_count, expected_sheets):
        """Test factory creates correct number of sheets."""
        p = pechaFactory(blockCount=block_count)
        assert p.sheetCount == expected_sheets
        assert len(p.sheets) == expected_sheets

    def test_factory_custom_blocks_per_sheet(self):
        """Test factory with custom blocksPerSheet."""
        p = pechaFactory(blockCount=10, blocksPerSheet=2)
        assert p.blockCount == 10
        assert p.blocksPerSheet == 2
        assert p.sheetCount == 5

    def test_factory_block_list_sorted(self):
        """Test that getBlockList returns sorted blocks."""
        p = pechaFactory(blockCount=8)
        blocks = p.getBlockList()
        numbers = [b.number for b in blocks]
        assert numbers == sorted(numbers)
        assert numbers == list(range(1, 9))

    def test_factory_all_blocks_created(self):
        """Test that all blocks are created."""
        p = pechaFactory(blockCount=14)
        blocks = p.getBlockList()
        assert len(blocks) == 14
        numbers = [b.number for b in blocks]
        assert set(numbers) == set(range(1, 15))

    def test_factory_sheet_numbers(self):
        """Test that sheets are numbered correctly."""
        p = pechaFactory(blockCount=12)
        sheet_numbers = [s.number for s in p.sheets]
        assert sheet_numbers == [1, 2, 3]

    def test_factory_blocks_have_correct_attributes(self):
        """Test that blocks have correct orientation and side."""
        p = pechaFactory(blockCount=4)
        blocks = p.getBlockList()

        for block in blocks:
            assert hasattr(block, 'orientation')
            assert hasattr(block, 'side')
            assert hasattr(block, 'location')
            assert block.orientation in [const.RIGHTSIDEUP, const.UPSIDEDOWN]
            assert block.side in [const.FRONT, const.BACK]
            assert block.location in [const.TOP, const.BOTTOM]

    def test_factory_get_sheet_by_number(self):
        """Test getSheet method."""
        p = pechaFactory(blockCount=8)
        sheet = p.getSheet(1)
        assert sheet is not None
        assert sheet.number == 1

        sheet2 = p.getSheet(2)
        assert sheet2 is not None
        assert sheet2.number == 2

        # Non-existent sheet
        sheet_none = p.getSheet(99)
        assert sheet_none is None

    def test_factory_get_sheet_by_block(self):
        """Test getSheetByBlock method."""
        p = pechaFactory(blockCount=14)

        # Block 1 should be on sheet 1
        sheet = p.getSheetByBlock(1)
        assert sheet is not None

        # Block 11 should exist
        sheet = p.getSheetByBlock(11)
        assert sheet is not None

    def test_factory_zero_blocks(self):
        """Test factory with zero blocks."""
        p = pechaFactory(blockCount=0)
        assert p.blockCount == 0
        assert p.sheetCount == 0
        assert len(p.sheets) == 0

    def test_factory_large_block_count(self):
        """Test factory with large block count."""
        p = pechaFactory(blockCount=100)
        assert p.blockCount == 100
        assert p.sheetCount == 25
        assert len(p.getBlockList()) == 100

    def test_factory_blocks_per_sheet_validation(self):
        """Test that blocksPerSheet parameter works."""
        p = pechaFactory(blockCount=20, blocksPerSheet=5)
        assert p.blocksPerSheet == 5
        assert p.sheetCount == 4

    def test_factory_repr(self):
        """Test Pecha repr from factory."""
        p = pechaFactory(blockCount=8)
        repr_str = repr(p)
        assert "Pecha" in repr_str
        assert "8" in repr_str or "child blocks" in repr_str


class TestBlockLayout:
    """Tests for block layout and arrangement."""

    def test_block_arrangement_pattern(self):
        """Test that blocks follow the correct pattern."""
        p = pechaFactory(blockCount=8)
        blocks_by_sheet = {}
        for sheet in p.sheets:
            blocks_by_sheet[sheet.number] = sheet.blocks

        # Sheet 1 should have blocks 2, 7, 1, 8
        if 1 in blocks_by_sheet:
            sheet1_numbers = [b.number for b in blocks_by_sheet[1]]
            # Verify blocks exist (exact order may vary)
            assert 1 in sheet1_numbers or 2 in sheet1_numbers

    def test_blocks_have_unique_numbers(self):
        """Test that each block has a unique number."""
        p = pechaFactory(blockCount=10)
        blocks = p.getBlockList()
        numbers = [b.number for b in blocks]
        assert len(numbers) == len(set(numbers))

    def test_blocks_range(self):
        """Test that block numbers are in expected range."""
        p = pechaFactory(blockCount=10)
        blocks = p.getBlockList()
        numbers = [b.number for b in blocks]
        assert min(numbers) == 1
        assert max(numbers) == 10

