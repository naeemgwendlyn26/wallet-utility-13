import hashlib
import hmac
from typing import Optional

def generate_checksum(data: str, secret: str) -> str:
    """Generates HMAC-SHA256 signature for API requests."""
    return hmac.new(
        secret.encode(), 
        data.encode(), 
        hashlib.sha256
    ).hexdigest()

def format_wei_to_eth(wei_value: int) -> float:
    """Converts integer wei amounts to float ETH units."""
    return float(wei_value) / 10**18

def validate_address(address: str) -> bool:
    """Basic validation for hexadecimal ethereum-style addresses."""
    if not address.startswith("0x") or len(address) != 42:
        return False
    try:
        int(address, 16)
        return True
    except ValueError:
        return False

def mask_address(address: str) -> str:
    """Obfuscates address for logging purposes."""
    if not validate_address(address):
        return "invalid_address"
    return f"{address[:6]}...{address[-4:]}"

def calculate_gas_cost(gas_limit: int, gas_price_wei: int) -> float:
    """Computes total gas cost in ETH."""
    total_wei = gas_limit * gas_price_wei
    return format_wei_to_eth(total_wei)