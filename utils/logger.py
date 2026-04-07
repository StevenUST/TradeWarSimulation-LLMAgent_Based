import logging
import os

def get_logger(log_file : str):
    logger = logging.getLogger(os.path.basename(log_file))
    logger.setLevel(logging.INFO)

    if logger.handlers:
        logger.handlers.clear()
    
    os.makedirs(os.path.dirname(log_file), exist_ok=True)
    file_handler = logging.FileHandler(log_file, mode='a+')
    file_handler.setLevel(logging.INFO)
    formatter = logging.Formatter('%(message)s')
    file_handler.setFormatter(formatter)
    logger.addHandler(file_handler)
    
    return logger