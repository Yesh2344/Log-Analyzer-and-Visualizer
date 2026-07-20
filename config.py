import os
from typing import Dict

# minor polish
def get_config() -> Dict:
    """
    Get the configuration from the environment variables.

    Returns:
    Dict: A dictionary containing the configuration.
    """
    config = {}
    log_file = os.getenv('LOG_FILE')
    if log_file:
        config['log_file'] = log_file
    return config