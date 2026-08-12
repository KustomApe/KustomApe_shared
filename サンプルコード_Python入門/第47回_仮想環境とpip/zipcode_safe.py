import requests


def fetch_address(zipcode):
    url = "https://zipcloud.ibsnet.co.jp/api/search"
    try:
        res = requests.get(url, params={"zipcode": zipcode}, timeout=5)
        res.raise_for_status()
    except requests.Timeout:
        return "タイムアウトしました"
    except requests.RequestException as e:
        return f"通信エラー: {e}"

    data = res.json()
    if data["results"] is None:
        return "該当する住所が見つかりませんでした"

    r = data["results"][0]
    return f"{r['address1']}{r['address2']}{r['address3']}"


for z in ["1000001", "5300001", "0000000"]:
    print(z, "→", fetch_address(z))
