import logging
import os

def configurar_logging():
    os.makedirs('logs', exist_ok=True)

    logging.basicConfig(
        filename='logs/pipeline.log',
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s'
    )