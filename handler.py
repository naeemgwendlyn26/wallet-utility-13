import re
from typing import Optional

def validate_address(address: str) -> bool:
    """Validate cryptocurrency wallet address format."""
    # Basic regex for standard hex-based addresses
    pattern = r'^0x[a-fA-F0-9]{40}$'
    return bool(re.match(pattern, address))

def validate_amount(amount: str) -> bool:
    """Ensure amount is a positive decimal string."""
    try:
        val = float(amount)
        return val > 0
    except ValueError:
        return False

def process_wallet_operations(data: list):
    """Main processing loop for wallet transactions."""
    for entry in data:
        addr = entry.get('address')
        amt = entry.get('amount')

        if not validate_address(addr):
            print(f"Skipping invalid address: {addr}")
            continue
        
        if not validate_amount(str(amt)):
            print(f"Skipping invalid amount: {amt}")
            continue
            
        # Process transaction logic here
        execute_transfer(addr, float(amt))

def execute_transfer(address: str, amount: float):
    """Mock function for blockchain transfer."""
    print(f"Processing transfer of {amount} to {address}")