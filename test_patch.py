"""
Test script to verify the polymarket-httpx-fix package works correctly
"""

import sys


def test_import():
    """Test that the package can be imported"""
    print("Testing package import...")
    try:
        import polymarket_httpx_fix
        print("✓ Package imported successfully")
        return True
    except ImportError as e:
        print(f"✗ Failed to import package: {e}")
        return False


def test_patch_functions():
    """Test that patch functions are available"""
    print("\nTesting patch functions...")
    try:
        from polymarket_httpx_fix import apply_patch, is_patched
        print("✓ Patch functions available")
        return True
    except ImportError as e:
        print(f"✗ Failed to import patch functions: {e}")
        return False


def test_is_patched():
    """Test is_patched function"""
    print("\nTesting is_patched function...")
    try:
        from polymarket_httpx_fix import is_patched
        result = is_patched()
        print(f"✓ is_patched() returned: {result}")
        return True
    except Exception as e:
        print(f"✗ is_patched() failed: {e}")
        return False


def test_httpx_import():
    """Test that httpx can be imported"""
    print("\nTesting httpx import...")
    try:
        import httpx
        print(f"✓ httpx version: {httpx.__version__}")
        return True
    except ImportError as e:
        print(f"✗ Failed to import httpx: {e}")
        return False


def test_json_encoding():
    """Test that JSON encoding includes spaces"""
    print("\nTesting JSON encoding format...")
    try:
        import httpx._content
        from json import dumps as json_dumps

        # Test data
        test_data = {"ok": "bye", "nested": {"key": "value"}}

        # Encode using httpx
        headers, stream = httpx._content.encode_json(test_data)

        # Get the actual bytes
        body = b""
        for chunk in stream:
            body += chunk

        # Decode to string
        json_string = body.decode('utf-8')

        print(f"Encoded JSON: {json_string}")

        # Check if spaces are present
        has_spaces = ': ' in json_string and ', ' in json_string

        if has_spaces:
            print("✓ JSON encoding includes spaces (patch is working)")
            return True
        else:
            print("✗ JSON encoding does not include spaces (patch may not be applied)")
            return False

    except Exception as e:
        print(f"✗ JSON encoding test failed: {e}")
        return False


def test_py_clob_client():
    """Test that py-clob-client can be imported"""
    print("\nTesting py-clob-client import...")
    try:
        from py_clob_client.client import ClobClient
        print("✓ py-clob-client imported successfully")
        return True
    except ImportError as e:
        print(f"✗ Failed to import py-clob-client: {e}")
        print("  Note: This is optional. Install with: pip install py-clob-client")
        return None  # Not a failure, just optional


def run_all_tests():
    """Run all tests"""
    print("="*70)
    print("Running polymarket-httpx-fix tests")
    print("="*70)

    tests = [
        test_import,
        test_patch_functions,
        test_httpx_import,
        test_is_patched,
        test_json_encoding,
        test_py_clob_client,
    ]

    results = []
    for test in tests:
        result = test()
        results.append(result)

    print("\n" + "="*70)
    print("Test Results Summary")
    print("="*70)

    passed = sum(1 for r in results if r is True)
    failed = sum(1 for r in results if r is False)
    skipped = sum(1 for r in results if r is None)

    print(f"Passed:  {passed}")
    print(f"Failed:  {failed}")
    print(f"Skipped: {skipped}")
    print(f"Total:   {len(results)}")

    if failed == 0:
        print("\n✓ All tests passed!")
        return 0
    else:
        print(f"\n✗ {failed} test(s) failed")
        return 1


if __name__ == "__main__":
    sys.exit(run_all_tests())
