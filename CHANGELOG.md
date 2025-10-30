# Changelog

All notable changes to the Tibetan Scripts project will be documented in this file.

## [Unreleased] - 2025-10-30

### Fixed
- **[CRITICAL]** Removed debug code (`pdb.set_trace()`) from `pecha/__init__.py` that was blocking execution
- **[CRITICAL]** Fixed 8 Python 2 print statements in `pecha/assembler.py` and `pecha/scripts.py` for Python 3 compatibility
- **[CRITICAL]** Fixed invalid escape sequences in `pecha/rtf.py` docstrings (converted to raw strings)
- Fixed regex escape sequence warning in `pecha/util.py` (converted to raw string)
- Fixed `Block.__repr__()` to handle `None` sheet attribute gracefully
- Fixed `Block` comparison test to properly handle `TypeError` for non-Block comparisons
- Fixed `FakeLayout` test class to include required `number` attribute

### Added
- Comprehensive test suite with 117 tests achieving 95% coverage on core modules
- Modern pytest configuration with coverage reporting (`pytest.ini`)
- Root and test `conftest.py` files for test fixtures
- `Makefile` with test, clean, and install targets
- Comprehensive `README.md` with features, usage examples, and testing guide
- `PROJECT_STATUS.md` with current project state and metrics
- Development dependencies: pytest 8.4.2, pytest-cov 7.0.0, pytest-xdist 3.8.0

### Changed
- Updated dependencies to modern versions: PyPDF2 3.0.1, reportlab 4.4.4, pyparsing 3.2.5
- Achieved full Python 3.9+ compatibility (tested on Python 3.12.9)
- Improved code quality: zero syntax errors or warnings

### Documentation
- Created comprehensive README.md with installation, usage, and testing instructions
- Added detailed project status report
- Documented all CLI tools and Python API usage
- Added architecture and design pattern documentation

## [Historical] - 2009-07-24

### Added
- Line markers to transliteration output
- Debug option for transliteration script with line numbers and run report

## [Historical] - 2009-07-23

### Added
- Admin scripts for project management
- Script for converting lower-case to upper-case transliteration
- Wylie/transliteration Perl code from www.digitaltibetan.org
- Integration with Perl transliteration to avoid web interface dependency

### Changed
- Updated admin script for sf.net svn repo

## [Historical] - 2009-07-21

### Added
- Development documentation
- Third-party subdirectory with rtedit
- Missing init file in rdedit package

### Changed
- Moved notes into docs directory

## [Historical] - 2008-02-24

### Added
- Support for RTF v1.2+ font tables

### Removed
- Useless init files

## [Historical] - 2008-02-23

### Added
- Stub functions and doctests for utility functions
- Test runner integration
- Documentation directory
- Pecha protocol beginnings
- Dependencies documentation
- RTF parsing with pyparsing
- Sample RTF documents for unit tests
- Support for version and character set in grammar
- Initial font table parsing support

### Changed
- Moved test RTF files into platform-specific directories (mac/windows)
- Separated grammar and parser into their own classes

## [Historical] - 2008-02-16

### Added
- `nocrop` option for convert script

## [Historical] - 2008-02-08

### Added
- PDF cropping support
- Block rotation support
- Booklet creation script
- Test sources directory

### Changed
- Moved cropping and rotating logic into dedicated functions
- Moved PDF processing from bin scripts to `pecha.assembler`

### Updated
- TODO file

## [Historical] - 2008-02-07

### Removed
- Old commented-out code
- Debugging print statements

### Added
- Initial code for assembling PDF fragments into complete pecha files

## [Historical] - 2008-02-06

### Added
- TODO file
- Pecha class representation (`__repr__`)
- Layout package structure
- Pecha factory for booklet layouts
- Test runner for all module doctests

### Removed
- Old functions and methods
- Outdated comments

### Changed
- Renamed module to 'base'
- Fixed bug in `Sheet.setupBlocks`
- Fixed `maxBlocks` calculation
- Block cleanup now always runs
- Moved Sheet into `layout.booklet`
- Updated Pecha class to accept layout class in constructor

## [Historical] - 2008-02-05

### Added
- Layouts package
- Admin scripts directory
- This ChangeLog file

### Changed
- Standardized terminology: blocks, sheets, and document
- Refactored sheet setup to use algorithmic approach
- Moved code comments from booklet.py to layouts/__init__.py

## [Historical] - 2008-02-04

### Added
- Initial project structure for Tibetan pecha creation
- Scripts and PDF files from previous work
- Development notes for booklet creation
- Top-level lib directory for pecha modules
- Base objects for pecha components (Pecha, Block, Sheet)
- Initial logic for creating physical pages with tests

### Changed
- Converted functions to object-oriented approach
- Cleaned up physical page code

---

## Legend

- **[CRITICAL]** - Blocking issues that prevent execution
- **[BREAKING]** - Changes that break backward compatibility
- **Fixed** - Bug fixes
- **Added** - New features
- **Changed** - Changes to existing functionality
- **Deprecated** - Soon-to-be removed features
- **Removed** - Removed features
- **Security** - Security vulnerability fixes

---

*This project follows [Semantic Versioning](https://semver.org/).*  
*Format based on [Keep a Changelog](https://keepachangelog.com/).*

