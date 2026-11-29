import re
from typing import Optional

def validate_ethereum_address(address: str) -> bool:
    """Validate standard Ethereum hex address format."""
    pattern = r'^0x[a-fA-F0-9]{40}$'
    return bool(re.match(pattern, address))

def validate_amount(amount: str) -> bool:
    """Ensure amount is a valid decimal string for crypto transfers."""
    try:
        value = float(amount)
        return value > 0
    except (ValueError, TypeError):
        return False

def sanitize_input(value: Optional[str]) -> str:
    """Strip whitespace and normalize string input."""
    if not value:
        return ""
    return str(value).strip()

def is_supported_network(network: str, supported: list[str]) -> bool:
    """Verify if network exists in project constants."""
    return network in supported