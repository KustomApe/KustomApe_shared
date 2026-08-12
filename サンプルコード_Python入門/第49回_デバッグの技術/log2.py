import logging

logging.basicConfig(
    level=logging.DEBUG,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
)

logging.debug("デバッグ情報")
logging.info("処理を開始します")
logging.warning("在庫が少なくなっています")
logging.error("ファイルが見つかりません")
