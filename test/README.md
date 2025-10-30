# Testing Guide for Tibetan Scripts

## Test Structure

```
test/
├── conftest.py              # Pytest configuration and fixtures
├── test_base.py            # Unit tests for pecha.base
├── test_util.py            # Unit tests for pecha.util
├── test_booklet.py         # Unit tests for pecha.layouts.booklet
├── test_integration.py     # Integration tests
└── sources/                # Test data files
```

## Running Tests

### Run all tests
```bash
pytest
```

### Run specific test file
```bash
pytest test/test_util.py
```

### Run specific test class
```bash
pytest test/test_util.py::TestToUpper
```

### Run specific test
```bash
pytest test/test_util.py::TestToUpper::test_basic_uppercase
```

### Run with coverage
```bash
pytest --cov=pecha --cov-report=html
```

### Run with verbose output
```bash
pytest -v
```

### Run only unit tests
```bash
pytest -m unit
```

### Run only integration tests
```bash
pytest -m integration
```

### Run excluding slow tests
```bash
pytest -m "not slow"
```

## Test Coverage

Current test coverage includes:

### pecha/base.py
- ✅ Block class (all comparison operators)
- ✅ Block properties
- ✅ Block sorting
- ✅ Pecha class creation
- ✅ Pecha sheet count calculation
- ✅ Pecha block count property

### pecha/util.py
- ✅ toUpper() function (all cases)
- ✅ normalizeVerseBreak() function (all cases)
- ✅ Special character handling
- ✅ Whitespace handling

### pecha/layouts/booklet.py
- ✅ Sheet class comparison
- ✅ pechaFactory() with various block counts
- ✅ Block arrangement and layout
- ✅ Sheet and block relationships

### Integration Tests
- ✅ Full pecha workflow
- ✅ Multiple pecha independence
- ✅ Text processing pipeline
- ✅ End-to-end scenarios

## Test Statistics

- **Total test classes:** 12+
- **Total test methods:** 80+
- **Parameterized tests:** 15+
- **Coverage target:** 80%+

## Writing New Tests

### Unit Test Template

```python
import pytest
from pecha.module import YourClass


class TestYourClass:
    """Tests for YourClass."""
    
    def test_basic_functionality(self):
        """Test basic functionality."""
        obj = YourClass()
        result = obj.method()
        assert result == expected_value
    
    @pytest.mark.parametrize("input,expected", [
        (1, 1),
        (2, 4),
        (3, 9),
    ])
    def test_with_params(self, input, expected):
        """Test with multiple parameters."""
        assert input ** 2 == expected
```

### Integration Test Template

```python
import pytest


@pytest.mark.integration
class TestIntegration:
    """Integration tests."""
    
    def test_workflow(self):
        """Test complete workflow."""
        # Setup
        obj1 = Module1()
        obj2 = Module2()
        
        # Execute
        result = obj1.process(obj2.data())
        
        # Verify
        assert result.is_valid()
```

## Test Fixtures

Available fixtures in `conftest.py`:

- `temp_dir`: Temporary directory for test files
- `sample_pdf_path`: Path to sample PDF file
- `mock_pdf_content`: Mock PDF content for testing

## Continuous Integration

Tests are automatically run on:
- Every commit (via pre-commit hooks)
- Every pull request (via GitHub Actions)
- Before deployment

## Coverage Reports

After running tests with coverage, reports are available:
- **HTML:** `htmlcov/index.html`
- **Terminal:** Displayed after test run
- **XML:** `coverage.xml` (for CI tools)

## Best Practices

1. **One concept per test** - Each test should verify one thing
2. **Descriptive names** - Use clear, descriptive test names
3. **Arrange-Act-Assert** - Follow AAA pattern
4. **Independent tests** - Tests should not depend on each other
5. **Use fixtures** - Share setup code via fixtures
6. **Parametrize** - Use parametrize for similar test cases
7. **Mark tests** - Use markers for categorization

## Troubleshooting

### Tests not discovered
```bash
# Check pytest can find tests
pytest --collect-only
```

### Import errors
```bash
# Ensure PYTHONPATH is set
export PYTHONPATH=/path/to/tibetan-scripts:$PYTHONPATH
pytest
```

### Coverage not working
```bash
# Install coverage plugin
pip install pytest-cov

# Run with explicit source
pytest --cov=pecha --cov-report=term
```

## Performance Testing

For performance-critical code:

```python
@pytest.mark.slow
def test_performance():
    """Test performance."""
    import time
    start = time.time()
    # ... operation ...
    duration = time.time() - start
    assert duration < 1.0  # Should complete in < 1 second
```

## Test Data

Test data files are located in `test/sources/`:
- PDF files for integration tests
- RTF files for parser tests
- Sample text files

## Contributing Tests

When contributing code:
1. Write tests for new functionality
2. Ensure existing tests pass
3. Aim for 80%+ coverage
4. Include both unit and integration tests
5. Update this README if adding new test patterns

## Resources

- [pytest documentation](https://docs.pytest.org/)
- [pytest-cov documentation](https://pytest-cov.readthedocs.io/)
- [Testing Best Practices](https://docs.python-guide.org/writing/tests/)

