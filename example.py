"""
Example usage of polymarket-httpx-fix with py-clob-client

This example demonstrates how to use the patch to fix 401 errors
when interacting with the Polymarket API.
"""

# Import the fix FIRST - this automatically patches httpx
import polymarket_httpx_fix

from py_clob_client.client import ClobClient
from py_clob_client.clob_types import OrderArgs, OrderType
from py_clob_client.order_builder.constants import BUY


def main():
    # Verify the patch is applied
    if polymarket_httpx_fix.is_patched():
        print("✓ httpx is patched for Polymarket compatibility\n")
    else:
        print("✗ Warning: httpx is not patched!")
        print("Applying patch now...")
        polymarket_httpx_fix.apply_patch()
        print()

    # Configuration - Replace with your actual values
    host = "https://clob.polymarket.com"
    key = "0x17a9274ce9e85d8fb4f71695f0843ff6eca331ead7834c47c5e9246bcc637452"  # Your private key
    chain_id = 137
    POLYMARKET_PROXY_ADDRESS = "0x2A7db0c80e42f12bbc3F87fFd721CFe4E9C7a201"  # Your proxy address

    # Initialize client
    print("Initializing Polymarket client...")
    client = ClobClient(
        host,
        key=key,
        chain_id=chain_id,
        signature_type=1,
        funder=POLYMARKET_PROXY_ADDRESS
    )

    # Create API credentials
    print("Creating API credentials...")
    creds = client.create_or_derive_api_creds()
    print(f"✓ API Key: {creds.api_key}")
    client.set_api_creds(creds)

    # Verify wallet address
    from eth_account import Account
    derived_address = Account.from_key(key).address
    print(f"✓ Derived wallet address: {derived_address}")
    print(f"✓ Proxy address: {POLYMARKET_PROXY_ADDRESS}\n")

    # Create an order
    print("Creating order...")
    token_id = "114304586861386186441621124384163963092522056897081085884483958561365015034812"

    order_args = OrderArgs(
        price=0.01,
        size=5.0,
        side=BUY,
        token_id=token_id
    )

    signed_order = client.create_order(order_args)

    # Post the order (this previously caused 401 errors without the patch)
    print("Posting order to Polymarket...")
    try:
        resp = client.post_order(signed_order, OrderType.GTC)
        print("✓ Order posted successfully!")
        print(f"Response: {resp}")
    except Exception as e:
        print(f"✗ Error posting order: {e}")
        print("\nNote: If you get a 'not enough balance/allowance' error,")
        print("this means the patch worked! The 401 error is fixed.")
        print("You just need to fund your wallet or adjust the order size.")


if __name__ == "__main__":
    main()
