"""
Polymarket httpx Fix - Patches httpx to add spaces in JSON for Polymarket API compatibility

This package patches httpx's JSON serialization to include spaces after colons and commas,
fixing the issue where Polymarket API rejects minified JSON with 401 errors.

Related to: https://github.com/Polymarket/py-clob-client/issues/164
"""

__version__ = "0.1.0"

from .patch import apply_patch, is_patched

# Auto-apply patch on import
apply_patch()

__all__ = ["apply_patch", "is_patched"]
