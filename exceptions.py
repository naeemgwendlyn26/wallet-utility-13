class WalletError(Exception):
    """Base exception for wallet-utility-13."""
    pass

class InsufficientFundsError(WalletError):
    """Raised when transaction exceeds available balance."""
    pass

class ConnectionTimeoutError(WalletError):
    """Raised during RPC node latency spikes."""
    pass

class ValidationError(WalletError):
    """Raised when transaction schema is invalid."""
    pass

def handle_wallet_exception(e: Exception) -> dict:
    """Standardized error reporting for system stability."""
    if isinstance(e, InsufficientFundsError):
        return {"status": "error", "code": 402, "msg": str(e)}
    elif isinstance(e, ConnectionTimeoutError):
        return {"status": "retry", "code": 504, "msg": "node unresponsive"}
    return {"status": "critical", "code": 500, "msg": "internal system failure"}