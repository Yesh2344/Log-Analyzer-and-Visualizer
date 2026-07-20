import os
import logging

def get_log_file() -> str:
    """
    Get the log file path from the environment variable.

    Returns:
    str: The log file path.
    """
    log_file = os.getenv('LOG_FILE')
    if not log_file:
        logging.error('LOG_FILE environment variable is not set')
        raise ValueError('LOG_FILE environment variable is not set')
    return log_file