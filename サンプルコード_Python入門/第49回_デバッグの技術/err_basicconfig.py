import logging

logging.info("設定前のINFO")
logging.basicConfig(level=logging.INFO, format="[%(levelname)s] %(message)s")
logging.info("設定後のINFO")
logging.warning("設定後のWARNING")
