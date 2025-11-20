# Polymarket httpx Fix

A Python package that patches httpx to fix JSON compatibility issues with the Polymarket API.

## The Problem

The Polymarket API has a quirk where it rejects valid minified JSON (without spaces) with `401 Unauthorized` errors, even when the API credentials are correct. This happens because:

- **httpx** (used by py-clob-client) serializes JSON as: `{"ok":"bye"}` (no spaces)
- **Polymarket API** expects: `{"ok": "bye"}` (with spaces)

When httpx sends minified JSON, Polymarket returns:
```
{"error":"Unauthorized/Invalid api key"}
```

This is particularly problematic for L2 operations like order creation.

**Related Issue:** https://github.com/Polymarket/py-clob-client/issues/164

## The Solution

This package automatically patches httpx to add spaces after colons and commas in JSON output, making it compatible with Polymarket's API requirements.

## Installation

### Option 1: Direct Installation (Recommended)

```bash
pip install polymarket-httpx-fix
```

The patch is automatically applied when you import the package.

### Option 2: Install from GitHub

```bash
pip install git+https://github.com/yourusername/polymarket-httpx-fix.git
```

### Option 3: Manual Installation

```bash
git clone https://github.com/yourusername/polymarket-httpx-fix.git
cd polymarket-httpx-fix
pip install -e .
```

## Usage

### Automatic Patching (Recommended)

Simply import the package before using py-clob-client:

```python
import polymarket_httpx_fix  # This automatically patches httpx
from py_clob_client.client import ClobClient

# Now use py-clob-client as normal
client = ClobClient(host, key=key, chain_id=chain_id)
# ... rest of your code
```

### Manual Patching

If you prefer to control when the patch is applied:

```python
from polymarket_httpx_fix import apply_patch, is_patched

# Check if already patched
if not is_patched():
    apply_patch()

# Now use py-clob-client
from py_clob_client.client import ClobClient
```

### Command Line Usage

You can also run the patcher as a standalone command:

```bash
# Apply the patch
polymarket-httpx-patch

# Check if already patched
python -m polymarket_httpx_fix.patch --check

# Show manual patching instructions
python -m polymarket_httpx_fix.patch --manual
```

## Example

Here's a complete example:

```python
import polymarket_httpx_fix  # Auto-patch httpx

from py_clob_client.client import ClobClient
from py_clob_client.clob_types import OrderArgs, OrderType
from py_clob_client.order_builder.constants import BUY

# Your Polymarket configuration
host = "https://clob.polymarket.com"
key = "0x..."  # Your private key
chain_id = 137
proxy_address = "0x..."  # Your proxy address

# Initialize client
client = ClobClient(
    host,
    key=key,
    chain_id=chain_id,
    signature_type=1,
    funder=proxy_address
)

# Create and set API credentials
creds = client.create_or_derive_api_creds()
client.set_api_creds(creds)

# Create an order (this will now work without 401 errors!)
order_args = OrderArgs(
    price=0.01,
    size=5.0,
    side=BUY,
    token_id="114304586861386186441621124384163963092522056897081085884483958561365015034812"
)

signed_order = client.create_order(order_args)
resp = client.post_order(signed_order, OrderType.GTC)
print(resp)
```

## What Gets Changed?

The package modifies httpx's `encode_json` function in `httpx/_content.py`:

**Before:**
```python
separators=(",", ":")  # Produces: {"ok":"bye"}
```

**After:**
```python
separators=(", ", ": ")  # Produces: {"ok": "bye"}
```

## Verification

To verify the patch is applied:

```python
from polymarket_httpx_fix import is_patched

if is_patched():
    print("✓ httpx is patched and ready for Polymarket")
else:
    print("✗ httpx is not patched")
```

## Troubleshooting

### Permission Denied Error

If you get a permission error during installation:

1. **Use a virtual environment** (recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   pip install polymarket-httpx-fix
   ```

2. **Or install with user flag**:
   ```bash
   pip install --user polymarket-httpx-fix
   ```

### Patch Not Applied

If the patch doesn't seem to work:

1. Check if it's patched:
   ```python
   from polymarket_httpx_fix import is_patched
   print(is_patched())
   ```

2. Manually apply the patch:
   ```python
   from polymarket_httpx_fix import apply_patch
   apply_patch()
   ```

3. Try reinstalling httpx:
   ```bash
   pip uninstall httpx
   pip install httpx
   pip install polymarket-httpx-fix
   ```

## Requirements

- Python >= 3.8
- httpx >= 0.23.0
- py-clob-client >= 0.0.1

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

MIT License - see LICENSE file for details

## Acknowledgments

- Thanks to the py-clob-client maintainers
- Related to [issue #164](https://github.com/Polymarket/py-clob-client/issues/164)

## Disclaimer

This is a workaround for a server-side API issue. Ideally, the Polymarket API should accept valid JSON regardless of whitespace formatting. This package provides a temporary solution until the API is fixed.

## Support

If you encounter any issues or have questions:
1. Check the [Issues](https://github.com/yourusername/polymarket-httpx-fix/issues) page
2. Open a new issue with details about your problem
3. Include your Python version, httpx version, and error messages
