import requests

res = requests.get("https://zipcloud.ibsnet.co.jp/api/nothing-here", timeout=10)
print(res.status_code)
res.raise_for_status()
