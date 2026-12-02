import hashlib
from decimal import Decimal, ROUND_HALF_UP

def format_crypto_amount(amount: str, decimals: int = 8) -> str:
    """Formats crypto amounts to specified precision."""
    return str(Decimal(amount).quantize(Decimal(f'1.{"0" * decimals}'), rounding=ROUND_HALF_UP))

def generate_address_checksum(address: str) -> str:
    """Creates basic checksum for address integrity verification."""
    hashed = hashlib.sha256(address.lower().encode()).hexdigest()
    return hashed[:8]

def is_valid_transaction_hash(tx_hash: str) -> bool:
    """Checks hexadecimal format and length for transaction identifiers."""
    return len(tx_hash) == 64 and all(c in '0123456789abcdefABCDEF' for c in tx_hash)

def convert_to_satoshi(amount: float) -> int:
    """Converts float decimal amount to integer satoshi units."""
    return int(Decimal(str(amount)) * Decimal('100000000'))

def mask_address(address: str, visible: int = 6) -> str:
    """Masks middle section of wallet address for logging."""
    if len(address) <= visible * 2:
        return address
    return f"{address[:visible]}...{address[-visible:]}"
