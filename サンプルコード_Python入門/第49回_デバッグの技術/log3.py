import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    filename="app.log",
    encoding="utf-8",
)

logger = logging.getLogger(__name__)


def average(scores):
    logger.debug("average に入りました scores=%s", scores)
    if not scores:
        logger.warning("空のリストが渡されました")
        return 0
    return sum(scores) / len(scores)


logger.info("処理を開始します")
print(average([80, 90, 70]))
print(average([]))

try:
    1 / 0
except ZeroDivisionError:
    logger.exception("計算に失敗しました")

logger.info("処理を終了します")
