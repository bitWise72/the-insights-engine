import sys
from loguru import logger

# 1. Remove the default logger that just prints to the console
logger.remove()

# 2. Add a beautifully formatted console logger for local development
logger.add(
    sys.stdout,
    format="<green>{time:YYYY-MM-DD HH:mm:ss}</green> | <level>{level: <8}</level> | <cyan>{name}</cyan>:<cyan>{function}</cyan>:<cyan>{line}</cyan> - <level>{message}</level>",
    level="INFO"
)

# 3. Add the persistent file logger for production (routes to our Docker volume)
logger.add(
    "logs/system.log",
    rotation="10 MB",
    retention="7 days",
    level="DEBUG",
    format="{time:YYYY-MM-DD HH:mm:ss} | {level: <8} | {name}:{function}:{line} - {message}"
)

# 4. Export the configured logger
log = logger