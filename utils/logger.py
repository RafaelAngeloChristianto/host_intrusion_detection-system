"""
Centralized logging configuration
"""

import logging
import logging.handlers
from config.settings import Settings

def setup_logger():
    """Setup main application logger"""
    settings = Settings()
    
    logger = logging.getLogger('SentinelWatch')
    logger.setLevel(getattr(logging, settings.get('logging.level', 'INFO')))
    
    # Console handler
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO)
    
    # File handler with rotation
    file_handler = logging.handlers.RotatingFileHandler(
        settings.get('logging.file', 'sentinelwatch.log'),
        maxBytes=settings.get('logging.max_size', 10485760),
        backupCount=5
    )
    file_handler.setLevel(logging.DEBUG)
    
    # Formatter
    formatter = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )
    console_handler.setFormatter(formatter)
    file_handler.setFormatter(formatter)
    
    logger.addHandler(console_handler)
    logger.addHandler(file_handler)
    
    return logger

def get_logger(name):
    """Get logger for specific module"""
    return logging.getLogger(f'SentinelWatch.{name}')