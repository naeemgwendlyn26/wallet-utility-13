import logging
import sys
from typing import Optional

class WalletLogger:
    """Centralized logging configuration for wallet-utility-13."""
    
    def __init__(self, name: str = "wallet-utility", level: int = logging.INFO):
        self.logger = logging.getLogger(name)
        self.logger.setLevel(level)
        
        if not self.logger.handlers:
            formatter = logging.Formatter(
                "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
            )
            
            console_handler = logging.StreamHandler(sys.stdout)
            console_handler.setFormatter(formatter)
            self.logger.addHandler(console_handler)
            
    def get_logger(self) -> logging.Logger:
        return self.logger

def setup_logger(name: str = "wallet-utility") -> logging.Logger:
    return WalletLogger(name).get_logger()