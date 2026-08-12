import requests

res = requests.get(
    "https://zipcloud.ibsnet.co.jp/api/search",
    params={"zipcode": "1000001"},
    timeout=10,
)
print(type(res))
print(res.headers["Content-Type"])
print(repr(res.text[:30]))
