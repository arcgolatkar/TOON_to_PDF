"""
Simple test script to verify the library works correctly.

Run this after installing the library to test basic functionality.
"""

from argparse import ArgumentParser
from pathlib import Path

from toon_to_pdf import generate_from_toon, generate_from_toon_file

OUTPUT_DIR = Path("generated_examples")


def _prepare_output_path(path: Path) -> Path:
    """Ensure the destination directory exists and return the path."""
    path.parent.mkdir(parents=True, exist_ok=True)
    return path

def test_hello_world():
    """Test generating a PDF from a TOON string."""
    print("Testing generate_from_toon...")
    
    toon_content = """
(
  schemas: [
    (
      content: ( type: "text", text: "Hello World from TOON!" )
      position: ( x: 50, y: 50 )
    )
  ]
  basePdf: "blank"
)
"""
    
    output_path = _prepare_output_path(OUTPUT_DIR / "test_output.pdf")
    generate_from_toon(toon_content, output_path)
    
    if Path(output_path).exists():
        print(f"✓ Successfully created {output_path}")
        return True
    else:
        print(f"✗ Failed to create {output_path}")
        return False

def test_from_file(example_file: Path, output_path: Path | None = None) -> bool:
    """Test generating a PDF from a TOON file."""
    print("\nTesting generate_from_toon_file...")

    if not example_file.exists():
        print(f"✗ Example file not found: {example_file}")
        return False

    if output_path is None:
        output_path = OUTPUT_DIR / f"{example_file.stem}_output.pdf"
    else:
        output_path = Path(output_path)

    output_path = _prepare_output_path(output_path)

    generate_from_toon_file(example_file, output_path)

    if output_path.exists():
        print(f"✓ Successfully created {output_path}")
        return True
    else:
        print(f"✗ Failed to create {output_path}")
        return False

def _parse_args():
    parser = ArgumentParser(
        description="Run sample TOON-to-PDF conversions for smoke testing."
    )
    parser.add_argument(
        "--example",
        default="examples/simple_invoice.toon",
        help="Path to a TOON file to run through generate_from_toon_file (default: %(default)s)",
    )
    parser.add_argument(
        "--output",
        default=None,
        help="Optional output PDF path for the example file test "
        "(default: <example stem>_output.pdf)",
    )
    return parser.parse_args()


if __name__ == "__main__":
    args = _parse_args()
    example_path = Path(args.example)
    output_path = Path(args.output) if args.output else None

    print("Running TOON to PDF tests...\n")

    result1 = test_hello_world()
    result2 = test_from_file(example_path, output_path)

    if result1 and result2:
        print("\n✓ All tests passed!")
    else:
        print("\n✗ Some tests failed")

