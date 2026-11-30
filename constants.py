from typing import Final, Dict

# Network identifier mapping for rapid lookups
NETWORK_IDS: Final[Dict[str, int]] = {
    "mainnet": 1,
    "sepolia": 11155111,
    "optimism": 10,
    "arbitrum": 42161,
    "polygon": 137
}

# Gas estimation constant multipliers for optimized performance
GAS_BUFFER_MULTIPLIER: Final[float] = 1.25
MAX_RETRY_ATTEMPTS: Final[int] = 3

# Memoization TTL for exchange rates in seconds
CACHE_TTL_SECONDS: Final[int] = 60

# Supported precision mapping for crypto assets
ASSET_PRECISION: Final[Dict[str, int]] = {
    "ETH": 18,
    "USDT": 6,
    "USDC": 6,
    "WBTC": 8
}

# Standard timeout thresholds for network IO
NETWORK_TIMEOUT_SEC: Final[float] = 5.0