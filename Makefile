.PHONY: help test test-unit test-integration test-fast test-cov clean install dev-install

help:
	@echo "Tibetan Scripts - Available Commands:"
	@echo ""
	@echo "  make test             - Run all tests"
	@echo "  make test-unit        - Run only unit tests"
	@echo "  make test-integration - Run only integration tests"
	@echo "  make test-fast        - Run tests without coverage"
	@echo "  make test-cov         - Run tests with coverage report"
	@echo "  make clean            - Clean generated files"
	@echo "  make install          - Install package"
	@echo "  make dev-install      - Install in development mode"
	@echo ""

test:
	@echo "Running all tests..."
	@PYTHONPATH=. python3 runtests.py test/ -v

test-unit:
	@echo "Running unit tests..."
	@PYTHONPATH=. python3 runtests.py -m unit -v

test-integration:
	@echo "Running integration tests..."
	@PYTHONPATH=. python3 runtests.py -m integration -v

test-fast:
	@echo "Running tests (fast mode)..."
	@./run_tests.sh

test-cov:
	@echo "Running tests with coverage..."
	@PYTHONPATH=. python3 -m pytest test/ --cov=pecha --cov-report=html --cov-report=term
	@echo ""
	@echo "Coverage report generated in htmlcov/index.html"

clean:
	@echo "Cleaning generated files..."
	@rm -rf __pycache__ .pytest_cache htmlcov .coverage
	@find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null || true
	@find . -type f -name "*.pyc" -delete
	@echo "Clean complete"

install:
	@echo "Installing package..."
	@pip install .

dev-install:
	@echo "Installing in development mode..."
	@pip install -e .
	@echo "Development install complete"

