import requests

url = "https://zipcloud.ibsnet.co.jp/api/search"
res = requests.get(url, params={"zipcode": "1000001"}, timeout=10)

print(res.status_code)

data = res.json()
for r in data["results"]:
    print(r["address1"], r["address2"], r["address3"])
