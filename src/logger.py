import logging
from constant import DATETIME, ERROR_MESSAGE

def setup():
    logger = logging.getLogger('shell')
    logger.setLevel(logging.INFO)
    file_handler = logging.FileHandler('shell.log')
    formatter = logging.Formatter(
        '[%(asctime)s] %(message)s',
        datefmt=DATETIME
    )
    file_handler.setFormatter(formatter)
    logger.addHandler(file_handler)

def log_command(command, success=True, error_type="", **kwargs):
    logger = logging.getLogger('shell')
    if success:
        logger.info(command)
    else:
        if not error_type:
            error_type = "unknown_error"
        
        template = ERROR_MESSAGE.get(error_type, "Unknown error")
        
        try:
            # Пробуем именованные параметры
            if kwargs:
                error_message = template.format(**kwargs)
            else:
                error_message = template
        except (IndexError, KeyError):
            error_message = template
            
        logger.error(f"ERROR: {error_message}")