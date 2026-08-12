try:
    処理()
except SomeError:
    logger.exception("何をしようとして失敗したか")
    # 必要ならここで再送出するか、代替処理をする
