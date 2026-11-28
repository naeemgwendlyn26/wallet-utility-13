import logging

logger = logging.getLogger(__name__)

class TransactionProcessor:
    def __init__(self, provider):
        self.provider = provider

    def process_transfer(self, wallet_address: str, amount: float):
        """Executes a crypto transfer with defensive error handling."""
        try:
            if amount <= 0:
                raise ValueError("Transfer amount must be positive")
            
            if not wallet_address.startswith('0x') or len(wallet_address) != 42:
                raise ValueError("Invalid wallet address format")

            tx_hash = self.provider.send_transaction(wallet_address, amount)
            return {"status": "success", "tx": tx_hash}

        except ConnectionError as e:
            logger.error(f"Network failure during transaction: {e}")
            return {"status": "error", "message": "Network connectivity issue"}
            
        except ValueError as e:
            logger.warning(f"Validation error: {e}")
            return {"status": "error", "message": str(e)}

        except Exception as e:
            logger.critical(f"Unexpected system failure: {e}")
            return {"status": "error", "message": "Internal transaction error"}