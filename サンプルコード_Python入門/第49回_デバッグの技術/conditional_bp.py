for i, r in enumerate(records):
    if not r["scores"]:        # 空のときだけ止める
        breakpoint()
    result[r["name"]] = average(r["scores"])
