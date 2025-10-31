
from .utils.config import settings
from .utils.logging import get_logger

logger = get_logger(__name__)

def main():
    logger.info("Cyber SA Project arrancando...")
    logger.info("DATA_DIR = %s", settings.DATA_DIR)
    # Aquí iría tu lógica principal (ingesta, normalización, reglas, reportes, etc.)

if __name__ == "__main__":
    main()
