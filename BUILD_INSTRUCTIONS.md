# Building and Distributing TOON to PDF

## Prerequisites

Make sure you have the following installed:
- Python 3.8 or higher
- `build` package (for building the package)
- `twine` package (for uploading to PyPI)

## Installation for Development

```bash
# Install the package in editable mode with development dependencies
pip install -e ".[dev]"
```

## Building the Package

### 1. Install build tools

```bash
pip install build twine
```

### 2. Build the distribution packages

```bash
python -m build
```

This will create:
- `dist/toon_to_pdf-0.1.0.tar.gz` (source distribution)
- `dist/toon_to_pdf-0.1.0-py3-none-any.whl` (wheel distribution)

## Testing the Build Locally

Before publishing, test the built package:

```bash
# Install from the built wheel
pip install dist/toon_to_pdf-0.1.0-py3-none-any.whl

# Or install from source distribution
pip install dist/toon_to_pdf-0.1.0.tar.gz

# Test it
python test_example.py
```

## Publishing to PyPI

### 1. Test on Test PyPI first (recommended)

```bash
# Upload to Test PyPI
python -m twine upload --repository testpypi dist/*

# Test installation from Test PyPI
pip install --index-url https://test.pypi.org/simple/ toon-to-pdf
```

### 2. Publish to PyPI

```bash
# Upload to PyPI
python -m twine upload dist/*
```

You'll need to provide your PyPI credentials. You can also use an API token.

## Version Management

To update the version, edit `pyproject.toml`:

```toml
[project]
version = "0.1.1"  # Update version number
```

Also update `__version__` in `toon_to_pdf/__init__.py`:

```python
__version__ = "0.1.1"
```

## Project Structure

```
TOON_to_PDF/
├── toon_to_pdf/          # Main package
│   ├── __init__.py
│   └── converter.py      # Core conversion logic
├── examples/              # Example TOON files
│   ├── hello_world.toon
│   └── simple_invoice.toon
├── pyproject.toml         # Project configuration
├── README.md              # Documentation
├── LICENSE                # MIT License
├── MANIFEST.in            # Files to include in distribution
└── test_example.py        # Test script
```

