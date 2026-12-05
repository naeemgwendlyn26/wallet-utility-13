import hashlib
import os
from typing import Optional

def generate_checksum(data: bytes) -> str:
    """Generates SHA-256 hash for integrity checks."""
    return hashlib.sha256(data).hexdigest()

def secure_random_hex(length: int = 32) -> str:
    """Creates cryptographically secure random strings."""
    return os.urandom(length).hex()

def format_wei_to_eth(wei: int) -> float:
    """Converts raw wei units to readable ether format."""
    return wei / 10**18

def validate_address_format(address: str) -> bool:
    """Checks basic EVM address length and prefix."""
    if not address.startswith('0x'):
        return False
    return len(address) == 42

def mask_address(address: str, visible_chars: int = 6) -> str:
    """Masks sensitive address string for logs."""
    if len(address) <= visible_chars:
        return address
    return f"{address[:visible_chars]}...{address[-4:]}"

def sanitize_input(user_input: Optional[str]) -> str:
    """Cleans raw input strings for processing."""
    if not user_input:
        return ""
    return user_input.strip().lower()