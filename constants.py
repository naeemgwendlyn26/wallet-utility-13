from typing import Final, Dict

# Network configuration constants
MAINNET_ID: Final[int] = 1
TESTNET_ID: Final[int] = 5

# Supported cryptocurrency ticker symbols
SUPPORTED_CURRENCIES: Final[list[str]] = ['BTC', 'ETH', 'SOL', 'USDT']

# Default connection timeouts in seconds
DEFAULT_TIMEOUT: Final[float] = 30.0
MAX_RETRIES: Final[int] = 3

# API endpoints for node communication
RPC_ENDPOINTS: Final[Dict[str, str]] = {
    'mainnet': 'https://mainnet.infura.io/v3/',
    'testnet': 'https://sepolia.infura.io/v3/'
}

def get_network_name(network_id: int) -> str:
    """
    Return string representation of the network ID.

    Args:
        network_id: The integer identifier for the blockchain network.

    Returns:
        The name of the network as a string.
    """
    mapping: Dict[int, str] = {
        MAINNET_ID: 'mainnet',
        TESTNET_ID: 'testnet'
    }
    return mapping.get(network_id, 'unknown')