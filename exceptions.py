import time
import functools
import logging
from typing import Callable, Any, Type

logger = logging.getLogger(__name__)

class NetworkError(Exception):
    """Base exception for wallet network failures."""
    pass

def retry_network_op(exceptions: tuple[Type[Exception], ...], retries: int = 3, delay: float = 1.0):
    """
    Decorator for retrying unstable network operations.
    
    Args:
        exceptions: Tuple of exceptions to catch.
        retries: Number of attempts before giving up.
        delay: Seconds to wait between attempts.
    """
    def decorator(func: Callable):
        @functools.wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            last_ex = None
            for attempt in range(retries):
                try:
                    return func(*args, **kwargs)
                except exceptions as e:
                    last_ex = e
                    logger.warning(f"Attempt {attempt + 1} failed: {e}. Retrying...")
                    if attempt < retries - 1:
                        time.sleep(delay * (2 ** attempt))
            logger.error(f"Max retries reached. Final error: {last_ex}")
            raise last_ex
        return wrapper
    return decorator