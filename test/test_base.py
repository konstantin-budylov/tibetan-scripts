"""
Unit tests for pecha.base module.
"""
import pytest
from pecha.base import Pecha, Block
from pecha import const


class TestBlock:
    """Tests for Block class."""

    def test_block_creation(self):
        """Test creating a Block instance."""
        block = Block(
            sheet=None,
            orientation=const.RIGHTSIDEUP,
            side=const.FRONT,
            location=const.TOP,
            number=1
        )
        assert block.number == 1
        assert block.orientation == const.RIGHTSIDEUP
        assert block.side == const.FRONT
        assert block.location == const.TOP

    def test_block_default_values(self):
        """Test Block with default values."""
        block = Block(sheet=None)
        assert block.orientation == const.RIGHTSIDEUP
        assert block.side == const.FRONT
        assert block.location == const.TOP
        assert block.number == 1

    def test_block_comparison_less_than(self):
        """Test Block comparison with < operator."""
        block1 = Block(None, number=1)
        block2 = Block(None, number=2)
        assert block1 < block2
        assert not block2 < block1

    def test_block_comparison_greater_than(self):
        """Test Block comparison with > operator."""
        block1 = Block(None, number=1)
        block2 = Block(None, number=2)
        assert block2 > block1
        assert not block1 > block2

    def test_block_comparison_equal(self):
        """Test Block equality."""
        block1 = Block(None, number=1)
        block2 = Block(None, number=1)
        block3 = Block(None, number=2)
        assert block1 == block2
        assert not block1 == block3

    def test_block_comparison_not_equal(self):
        """Test Block inequality."""
        block1 = Block(None, number=1)
        block2 = Block(None, number=2)
        assert block1 != block2
        assert not block1 != block1

    def test_block_comparison_less_equal(self):
        """Test Block <= operator."""
        block1 = Block(None, number=1)
        block2 = Block(None, number=2)
        block3 = Block(None, number=1)
        assert block1 <= block2
        assert block1 <= block3
        assert not block2 <= block1

    def test_block_comparison_greater_equal(self):
        """Test Block >= operator."""
        block1 = Block(None, number=1)
        block2 = Block(None, number=2)
        block3 = Block(None, number=2)
        assert block2 >= block1
        assert block2 >= block3
        assert not block1 >= block2

    def test_block_comparison_with_non_block(self):
        """Test Block comparison with non-Block object."""
        block = Block(None, number=1)
        # Equality returns False when comparing with non-Block
        assert not (block == 1)
        # Ordering comparisons raise TypeError when comparing with non-Block
        with pytest.raises(TypeError):
            block < 1

    def test_block_sorting(self):
        """Test sorting a list of Blocks."""
        blocks = [
            Block(None, number=3),
            Block(None, number=1),
            Block(None, number=2)
        ]
        sorted_blocks = sorted(blocks)
        assert [b.number for b in sorted_blocks] == [1, 2, 3]

    def test_block_repr(self):
        """Test Block string representation."""
        block = Block(None, number=1)
        repr_str = repr(block)
        assert "Block" in repr_str
        assert "1" in repr_str

    def test_block_properties(self):
        """Test Block properties."""
        block = Block(None)

        # Test orientation property
        block.orientation = const.UPSIDEDOWN
        assert block.orientation == const.UPSIDEDOWN

        # Test side property
        block.side = const.BACK
        assert block.side == const.BACK

        # Test location property
        block.location = const.BOTTOM
        assert block.location == const.BOTTOM


class TestPecha:
    """Tests for Pecha class."""

    class FakeLayout:
        """Fake layout class for testing."""
        def __init__(self, document, number, blocks=4, *args, **kwargs):
            self.document = document
            self.number = number
            self.blocks = []

    def test_pecha_creation_basic(self):
        """Test creating a basic Pecha instance."""
        p = Pecha(self.FakeLayout, blockCount=4)
        assert p.blockCount == 4
        assert p.blocksPerSheet == 4
        assert p.sheetCount == 1

    def test_pecha_creation_custom_blocks_per_sheet(self):
        """Test Pecha with custom blocksPerSheet."""
        p = Pecha(self.FakeLayout, blockCount=8, blocksPerSheet=2)
        assert p.blockCount == 8
        assert p.blocksPerSheet == 2
        assert p.sheetCount == 4

    @pytest.mark.parametrize("block_count,expected_sheets", [
        (1, 1), (2, 1), (3, 1), (4, 1),
        (5, 2), (6, 2), (7, 2), (8, 2),
        (9, 3), (10, 3), (11, 3), (12, 3),
        (13, 4), (14, 4), (15, 4), (16, 4),
    ])
    def test_pecha_sheet_count_calculation(self, block_count, expected_sheets):
        """Test sheet count calculation for various block counts."""
        p = Pecha(self.FakeLayout, blockCount=block_count)
        assert p.sheetCount == expected_sheets, \
            f"blockCount={block_count} should have {expected_sheets} sheets"

    def test_pecha_block_count_property(self):
        """Test blockCount property setter and getter."""
        p = Pecha(self.FakeLayout, blockCount=4)
        assert p.blockCount == 4

        p.blockCount = 8
        assert p.blockCount == 8
        assert p.sheetCount == 2

    def test_pecha_repr(self):
        """Test Pecha string representation."""
        p = Pecha(self.FakeLayout, blockCount=4)
        repr_str = repr(p)
        assert "Pecha" in repr_str

    def test_pecha_get_block_list_empty(self):
        """Test getBlockList with no sheets."""
        p = Pecha(self.FakeLayout, blockCount=0)
        blocks = p.getBlockList()
        assert isinstance(blocks, list)

    def test_pecha_get_sheet(self):
        """Test getSheet method."""
        p = Pecha(self.FakeLayout, blockCount=8)
        # FakeLayout should create sheets with proper number attribute
        result = p.getSheet(1)
        assert result is not None
        assert hasattr(result, 'number')
        assert result.number == 1

    def test_pecha_zero_blocks(self):
        """Test Pecha with zero blocks."""
        p = Pecha(self.FakeLayout, blockCount=0)
        assert p.blockCount == 0
        assert p.sheetCount == 0

    def test_pecha_large_block_count(self):
        """Test Pecha with large block count."""
        p = Pecha(self.FakeLayout, blockCount=100)
        assert p.blockCount == 100
        assert p.sheetCount == 25  # 100 / 4 = 25

