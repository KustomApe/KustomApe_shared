import logging

logging.basicConfig(level=logging.WARNING, format="[%(levelname)s] %(message)s")
logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)

logger.debug("このモジュールだけ DEBUG")
logging.getLogger("other").debug("other は出ない")
