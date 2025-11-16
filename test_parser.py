"""
Test the TOON parser in isolation (without pdfme dependency).
"""

import sys
from toon_to_pdf.converter import _parse_toon

def test_parser():
    """Test the TOON parser with various inputs."""
    
    # Test 1: Simple object with commas
    print("Test 1: Simple object with commas")
    toon1 = '( type: "text", text: "Hello World" )'
    try:
        result = _parse_toon(toon1)
        print(f"✓ Parsed: {result}")
        assert result == {"type": "text", "text": "Hello World"}
        print("  ✓ Result matches expected")
    except Exception as e:
        print(f"✗ Failed: {e}")
        return False
    
    # Test 2: Nested object
    print("\nTest 2: Nested object")
    toon2 = '( content: ( type: "text", text: "Hello" ), position: ( x: 50, y: 50 ) )'
    try:
        result = _parse_toon(toon2)
        print(f"✓ Parsed: {result}")
        assert result["content"]["type"] == "text"
        assert result["position"]["x"] == 50
        print("  ✓ Result matches expected")
    except Exception as e:
        print(f"✗ Failed: {e}")
        return False
    
    # Test 3: List with objects
    print("\nTest 3: List with objects")
    toon3 = '[ ( type: "text", text: "Item 1" ), ( type: "text", text: "Item 2" ) ]'
    try:
        result = _parse_toon(toon3)
        print(f"✓ Parsed: {result}")
        assert len(result) == 2
        assert result[0]["text"] == "Item 1"
        print("  ✓ Result matches expected")
    except Exception as e:
        print(f"✗ Failed: {e}")
        return False
    
    # Test 4: Full hello_world example
    print("\nTest 4: Full hello_world example")
    toon4 = """
(
  schemas: [
    (
      content: ( type: "text", text: "Hello World" )
      position: ( x: 50, y: 50 )
    )
  ]
  basePdf: "blank"
)
"""
    try:
        result = _parse_toon(toon4)
        print(f"✓ Parsed successfully")
        assert "schemas" in result
        assert result["basePdf"] == "blank"
        assert len(result["schemas"]) == 1
        assert result["schemas"][0]["content"]["text"] == "Hello World"
        print("  ✓ Result matches expected structure")
    except Exception as e:
        print(f"✗ Failed: {e}")
        import traceback
        traceback.print_exc()
        return False
    
    print("\n✓ All parser tests passed!")
    return True

if __name__ == "__main__":
    success = test_parser()
    sys.exit(0 if success else 1)

