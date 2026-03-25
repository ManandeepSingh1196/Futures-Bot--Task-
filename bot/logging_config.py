import logging
import sys

def setup_logger():
    # Logging configuration
    logger = logging.getLogger("bot")
    logger.setLevel(logging.INFO)

    formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')

    # File Handler: Required by assignment to log API requests, responses, and errors
    file_handler = logging.FileHandler("bot.log")
    file_handler.setFormatter(formatter)
    
    # We do not add a StreamHandler here so that Typer/Rich can handle CLI output without double logging, 
    # but we can add one if needed for debugging.
    # stream_handler = logging.StreamHandler(sys.stdout)
    # stream_handler.setFormatter(formatter)
    # logger.addHandler(stream_handler)
    
    logger.addHandler(file_handler)

    return logger

logger = setup_logger()
