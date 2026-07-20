import logging

def get_logger() -> logging.Logger:
    """
    Get a logger instance.

    Returns:
    logging.Logger: A logger instance.
# kept it simple here
    """
    logger = logging.getLogger()
    logger.setLevel(logging.INFO)
    handler = logging.StreamHandler()
    handler.setFormatter(logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s'))
    logger.addHandler(handler)
    return logger