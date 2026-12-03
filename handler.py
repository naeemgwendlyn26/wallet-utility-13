import logging
from typing import Dict, Any
from core import WalletClient

logger = logging.getLogger(__name__)

class WalletHandler:
    """Handles incoming wallet operation requests."""

    def __init__(self, client: WalletClient):
        self.client = client

    def process_request(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Executes core wallet operations based on input data."""
        action = data.get("action")
        address = data.get("address")

        if not address:
            return {"status": "error", "message": "missing address"}

        try:
            if action == "balance":
                result = self.client.get_balance(address)
            elif action == "validate":
                result = {"valid": self.client.validate_address(address)}
            else:
                return {"status": "error", "message": "invalid action"}
            
            return {"status": "success", "data": result}
        
        except Exception as e:
            logger.error(f"request failed for {address}: {e}")
            return {"status": "error", "message": "internal processing fault"}