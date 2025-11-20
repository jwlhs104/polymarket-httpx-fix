"""
Patch module for httpx JSON serialization

This module patches httpx's encode_json function to use separators with spaces,
fixing compatibility issues with the Polymarket API which incorrectly rejects
valid minified JSON with 401 authentication errors.
"""

import sys
import os
from typing import Any, Tuple


def is_patched() -> bool:
    """Check if httpx has already been patched."""
    try:
        import httpx._content
        import inspect

        # Get the source code of encode_json function
        source = inspect.getsource(httpx._content.encode_json)

        # Check if it uses spaces in separators
        return '(", ", ": ")' in source
    except Exception:
        return False


def apply_patch() -> bool:
    """
    Apply the patch to httpx's JSON encoding.

    Returns:
        bool: True if patch was applied, False if already patched or failed
    """
    try:
        # Check if already patched
        if is_patched():
            print("✓ httpx is already patched for Polymarket compatibility")
            return False

        import httpx._content
        import inspect

        # Get the file path of httpx._content
        httpx_content_file = inspect.getsourcefile(httpx._content)

        if not httpx_content_file:
            print("✗ Could not locate httpx._content module")
            return False

        # Read the current content
        with open(httpx_content_file, 'r') as f:
            content = f.read()

        # Check if the old pattern exists
        old_pattern = 'separators=(",", ":")'
        new_pattern = 'separators=(", ", ": ")'

        if old_pattern not in content:
            print("✗ httpx._content does not contain expected pattern (might be a different version)")
            return False

        # Apply the patch
        patched_content = content.replace(old_pattern, new_pattern)

        # Write back the patched content
        with open(httpx_content_file, 'w') as f:
            f.write(patched_content)

        print("✓ Successfully patched httpx for Polymarket API compatibility")
        print(f"  Patched file: {httpx_content_file}")
        print(f"  Changed: {old_pattern} -> {new_pattern}")

        # Force reload the module to use the patched version
        if 'httpx._content' in sys.modules:
            import importlib
            importlib.reload(httpx._content)

        return True

    except PermissionError:
        print("✗ Permission denied: Cannot write to httpx installation directory")
        print("  Try running with sudo or in a virtual environment where you have write access")
        return False
    except Exception as e:
        print(f"✗ Failed to patch httpx: {e}")
        return False


def manual_patch_instructions():
    """Print manual patching instructions."""
    try:
        import httpx._content
        import inspect

        httpx_content_file = inspect.getsourcefile(httpx._content)

        print("\n" + "="*70)
        print("MANUAL PATCH INSTRUCTIONS")
        print("="*70)
        print(f"\nFile to edit: {httpx_content_file}")
        print("\nFind the line (around line 178):")
        print('    json, ensure_ascii=False, separators=(",", ":"), allow_nan=False')
        print("\nChange it to:")
        print('    json, ensure_ascii=False, separators=(", ", ": "), allow_nan=False')
        print("\nThis adds spaces after commas and colons in JSON output.")
        print("="*70 + "\n")

    except Exception as e:
        print(f"Could not generate manual instructions: {e}")


if __name__ == "__main__":
    # Allow running as a standalone script
    import argparse

    parser = argparse.ArgumentParser(
        description="Patch httpx for Polymarket API compatibility"
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="Check if httpx is already patched"
    )
    parser.add_argument(
        "--manual",
        action="store_true",
        help="Show manual patching instructions"
    )

    args = parser.parse_args()

    if args.check:
        if is_patched():
            print("✓ httpx is patched")
            sys.exit(0)
        else:
            print("✗ httpx is not patched")
            sys.exit(1)
    elif args.manual:
        manual_patch_instructions()
    else:
        success = apply_patch()
        sys.exit(0 if success else 1)
