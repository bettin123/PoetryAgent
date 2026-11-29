
import logging
import time
from datetime import datetime
from pathlib import Path

from config import INTERVAL_SECONDS, LOGS_DIR, POEMS_DIR
from generator import generate_poem


# Crear carpetas si todavía no existen
Path(POEMS_DIR).mkdir(parents=True, exist_ok=True)
Path(LOGS_DIR).mkdir(parents=True, exist_ok=True)


# Configurar el sistema de logs
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    handlers=[
        logging.FileHandler(
            Path(LOGS_DIR) / "agent.log",
            encoding="utf-8"
        ),
        logging.StreamHandler()
    ]
)


def save_poem(poem):
    """Guarda el poema en un archivo TXT."""

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"poem_{timestamp}.txt"

    filepath = Path(POEMS_DIR) / filename

    with open(filepath, "w", encoding="utf-8") as file:
        file.write(poem)

    logging.info("Poema guardado: %s", filepath)


def run_agent():
    """Ejecuta el agente periódicamente."""

    logging.info("PoetryAgent iniciado.")
    logging.info("Intervalo configurado: %s segundos.", INTERVAL_SECONDS)

    try:
        while True:
            try:
                logging.info("Iniciando generación de poema...")

                poem = generate_poem()
                save_poem(poem)

                logging.info("Generación completada correctamente.")

            except Exception:
                logging.exception("Error durante la generación del poema.")

            logging.info("Próxima ejecución en %s segundos.", INTERVAL_SECONDS)
            time.sleep(INTERVAL_SECONDS)

    except KeyboardInterrupt:
        logging.info("PoetryAgent detenido por el usuario.")


if __name__ == "__main__":
    run_agent()
