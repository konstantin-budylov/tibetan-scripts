#!/usr/bin/env python3
"""
Test runner for Tibetan Scripts project.
Ensures proper PYTHONPATH setup before running pytest.
"""
import sys
import os
from pathlib import Path

# Get project root
project_root = Path(__file__).parent.absolute()

# Add project root to Python path
if str(project_root) not in sys.path:
    sys.path.insert(0, str(project_root))

# Set PYTHONPATH environment variable
os.environ['PYTHONPATH'] = str(project_root)

# Change to project directory
os.chdir(project_root)

print(f"Project root: {project_root}")
print(f"PYTHONPATH: {os.environ.get('PYTHONPATH')}")
print()

# Verify imports work
print("Verifying imports...")
try:
    from pecha.base import Pecha, Block
    from pecha.util import toUpper
    from pecha.layouts.booklet import pechaFactory
    print("✅ All imports successful\n")
except ImportError as e:
    print(f"❌ Import error: {e}")
    print("\nPlease ensure you're in the project root directory.")
    sys.exit(1)

# Run pytest
print("Running pytest...\n")
print("=" * 70)

import pytest

# Get arguments from command line (skip script name)
args = sys.argv[1:] if len(sys.argv) > 1 else ["test/", "-v"]

# Add default options if not specified
if "--tb" not in " ".join(args):
    args.append("--tb=short")

exit_code = pytest.main(args)
sys.exit(exit_code)

