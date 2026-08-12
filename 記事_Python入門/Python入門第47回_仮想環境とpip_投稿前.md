# Pythonの仮想環境（venv）とpipの使い方｜requirements.txtで環境を再現する（投稿前）

作成日：2026-07-30
公開先：Zenn
記事タイプ：動画連動（Python入門シリーズ 第47回「仮想環境とpip・外部ライブラリ」）
元素案：`Python入門_全50回_概要欄_投稿前.md` 第47回

## 未確定の項目（公開時に差し替え）

- `[第46回の動画ID]` / `[第47回の動画ID]`：本文末尾の動画URLと前の回のリンク
- `topics`：`["python", "pip", "venv", "初心者"]` で仮置き。**投稿画面のサジェストで実在と表記を確認する**
- `published`：原稿段階は `false`。公開時に `true`
- スラッグ `python-venv-pip-requirements`：Zennリポジトリ内で重複していないか確認
- **Windowsの記述は未検証**：`py -m venv`、`.venv\Scripts\activate`、PowerShellの実行ポリシーエラー（`スクリプトの実行が無効`）は本文で「Windowsでは〜」と記載しているが、macOSでの検証のみ。**公開前にWindows機で確認する**
- `requests` のバージョン（2.34.2）と依存パッケージのバージョンは執筆時点のもの。本文中でその旨を明記済み
- 郵便番号検索API（zipcloud）の仕様変更・停止に注意。**公開前に再度アクセスして動くことを確認する**
- `uv` / `Poetry` などのモダンなツールへの言及は「名前だけ紹介」に留めている。別記事にするか要検討

## 1. タイトル案

**推奨：** 案1（`venv` `pip` `requirements.txt` の3語を含み、この回の検索需要をまとめて拾えるため）

| # | タイトル案 | 文字数 | 狙い |
|---|---|---|---|
| 1 | Pythonの仮想環境（venv）とpipの使い方｜requirements.txtで環境を再現する | 43 | 検索狙い（3語） |
| 2 | pip installがエラーになる人へ｜Pythonの仮想環境から始める | 31 | 症状起点 |
| 3 | なぜPythonでは仮想環境を作るのか｜1台のPCで環境を分ける理由 | 32 | 疑問形 |
| 4 | 外部ライブラリの導入手順｜Pythonでrequestsを使うまで | 28 | ゴール起点 |

## 2. メタ情報

- スラッグ：`python-venv-pip-requirements`（28字・半角英小文字とハイフンのみ）
- ディスクリプション（119字）：Pythonの仮想環境（venv）とpipの使い方を、なぜ環境を分けるのかという理由から解説します。作成・有効化・無効化、requirements.txtでの再現、requestsで実際にWeb APIを叩くところまで実行結果つきで確認します。
- トピック：python / pip / venv / 初心者（最大5個、上記の通り要確認）
- 想定読者：ライブラリのインストール方法が分からない人。`pip install` でエラーが出た人。プロジェクトごとに環境を分けたい人
- 狙う検索語：`Python 仮想環境` / `Python venv 使い方` / `pip install 使い方` / `requirements.txt` / `Python externally-managed-environment`

---

## 3. 本文（Zenn）

以下をそのまま `articles/python-venv-pip-requirements.md` に貼る。

`````markdown
---
title: "Pythonの仮想環境（venv）とpipの使い方｜requirements.txtで環境を再現する"
emoji: "🧪"
type: "tech"
topics: ["python", "pip", "venv", "初心者"]
published: false
---

ここまで46回、標準ライブラリだけで進めてきました。

しかしPythonが世界中で使われている理由は、標準ライブラリではありません。**外部ライブラリの豊富さ**です。Webサイトから情報を取る、Excelを操作する、機械学習をする。どれも既に誰かが作ったライブラリがあります。

その入口が `pip` です。ただ、`pip install` を打つ前に知っておくべきことが1つあります。**仮想環境**です。これを飛ばすと、環境が壊れて原因が分からなくなるという、初学者が最も時間を溶かすトラブルに入ります。

この記事では「なぜ環境を分けるのか」から始めて、`venv` の作成・有効化、`requirements.txt` での再現、そして `requests` で実際にWeb APIを叩くところまでを扱います。

動画版（Python入門シリーズ 第47回）もあります。リンクは記事の最後に置いています。

## 前提

- この記事のコマンドは **macOS ＋ Python 3.14.2** で実行結果を確認しています。**Windowsでのコマンドは併記していますが、筆者環境では未検証です**（差異のある箇所はその都度示します）
- シェルは `bash` / `zsh` を想定しています。`fish` を使っている場合の違いも記載します
- `venv` は Python 3.3 以降に標準で入っています。追加のインストールは不要です
- 表示されるバージョン番号（`requests 2.34.2` など）は執筆時点のものです。実行する時期によって新しくなります

## 外部ライブラリとは

第39回で扱った標準ライブラリは、Pythonをインストールした時点で使えるものでした。`datetime`、`json`、`csv`、`random` などです。

**外部ライブラリは、別途ダウンロードして追加するもの**です。標準ライブラリとの違いを整理します。

| | 標準ライブラリ | 外部ライブラリ |
|---|---|---|
| 入手 | Pythonに同梱 | `pip` でインストール |
| 例 | `datetime` `json` `os` `re` | `requests` `pandas` `Django` |
| バージョン | Pythonのバージョンに追随 | 個別に管理する |
| 品質 | Python本体の開発チームが保守 | 作者によりさまざま |
| インポート | `import json` | `import requests`（インストール後） |

インポートの書き方は同じです。**インストールさえ済めば、標準ライブラリと区別なく使えます。**

外部ライブラリは PyPI（Python Package Index）という公式のサイトに集められています。`pip` はここからダウンロードしてきます。

https://pypi.org/

:::message
外部ライブラリは誰でも公開できます。**名前が似ているだけの悪意あるパッケージ**が混ざることもあります（`requests` に対する `request` のような形です）。インストールする前に、PyPIのページでダウンロード数とGitHubリポジトリを確認する習慣を付けてください。有名なライブラリなら、公式ドキュメントに書かれている名前をコピーするのが最も安全です。
:::

## pipでインストールする

インストールのコマンドは1行です。

```bash
pip install requests
```

ただし、**この記事ではまだ実行しないでください。** 理由はこの次の節です。まずコマンドの形だけ押さえます。

| コマンド | 意味 |
|---|---|
| `pip install requests` | 最新版をインストール |
| `pip install requests==2.34.2` | バージョンを指定 |
| `pip install -U requests` | アップグレード |
| `pip uninstall requests` | アンインストール |
| `pip list` | インストール済みの一覧 |
| `pip show requests` | 詳細（インストール場所や依存関係） |

`pip` が動かない場合は `python -m pip install requests` と書きます。**こちらのほうが確実です。** 「今使っているPythonに対して pip を実行する」という意味になるので、複数のPythonが入っている環境でも取り違えません。

## 仮想環境が必要な理由

ここが本題です。仮想環境を使わずに `pip install` を続けると、次の問題に必ず当たります。

### 問題1：プロジェクトごとにバージョンが違う

Aというアプリは Django 4系で動いていて、Bというアプリは Django 5系を要求する。**同じPCに1つしかPythonが無いと、どちらかを諦めることになります。**

ライブラリのバージョンは1つしか入れられません。`pip install django` を打った瞬間、もう片方が壊れます。

### 問題2：何を入れたか分からなくなる

半年前に作ったプログラムを動かそうとして、`ModuleNotFoundError` が出る。何を入れれば動くのか、記録がない。**自分のPCでは動くが、他の人のPCでは動かない**プログラムができあがります。

### 問題3：システムのPythonを壊す

macOSやLinuxには、OSが使うためのPythonが入っています。ここに勝手にライブラリを入れると、**OSの機能が動かなくなることがあります。**

だから最近の環境では、そもそも入れさせてくれません。Homebrewで入れたPythonで `pip install` を試すとこうなります。

```
error: externally-managed-environment

× This environment is externally managed
╰─> To install Python packages system-wide, try brew install
    xyz, where xyz is the package you are trying to
    install.

    If you wish to install a Python library that isn't in Homebrew,
    use a virtual environment:

    python3 -m venv path/to/venv
    source path/to/venv/bin/activate
    python3 -m pip install xyz
```

**エラーメッセージ自体が「仮想環境を使え」と言っています。** これは意地悪ではなく保護機能です。

### 仮想環境が解決すること

仮想環境（virtual environment）は、**プロジェクトのフォルダの中に専用のPythonを1式作る**仕組みです。

```
myproject/
├── .venv/          ← このプロジェクト専用のPythonとライブラリ
│   ├── bin/
│   └── lib/
├── main.py
└── requirements.txt
```

こうすると、

- プロジェクトAは Django 4系、プロジェクトBは Django 5系、を同時に持てる
- 何を入れたかがプロジェクト単位で分かる
- システムのPythonには一切触れない
- 壊れたらフォルダを削除して作り直せる（**これが一番大きい**）

**「壊れたら消して作り直す」ができるのが最大の利点です。** 環境構築で詰まったとき、原因を追わずにやり直せます。

## venvを作って使う

### 作る

プロジェクトのフォルダに移動して、次のコマンドを打ちます。

```bash
python3 -m venv .venv
```

Windowsでは `py -m venv .venv` と書きます（未検証の記述です）。

数秒で終わります。`.venv` というフォルダができています。

```bash
ls .venv
```

```
bin
include
lib
pyvenv.cfg
```

`bin` の中身を見ると、Pythonと pip が入っています。

```bash
ls .venv/bin
```

```
activate
activate.csh
activate.fish
Activate.ps1
pip
pip3
pip3.14
python
python3
python3.14
𝜋thon
```

`activate` から始まる4つが有効化のためのスクリプト（シェルごとに1つ）、残りがこの環境専用のPythonと pip です。

（最後の `𝜋thon` はPython 3.14に入った遊びで、`python` と同じものへのリンクです。3.13以前では出てきません）

**フォルダ名は `.venv` を推奨します。** 理由は3つです。

- 先頭のドットで隠しフォルダになる（普段の作業で目に入らない）
- VS Codeが自動で認識してインタプリタに設定してくれる
- 慣習として最も広く使われている名前で、他の人が見ても分かる

:::message
`.venv` の中には、Python本体のコピーと大量のライブラリが入ります。**Gitで管理してはいけません。**

`venv` は気を利かせて、自分の中に `.gitignore` を作ってくれます。

```
# Created by venv; see https://docs.python.org/3/library/venv.html
*
```

`*` なので、`.venv` の中身すべてが除外されます。つまり**何もしなくてもGitに入りません**（Python 3.13以降の挙動です）。ただしプロジェクト側の `.gitignore` にも `.venv/` を書いておくと、他のツールに対しても明示できて安全です。
:::

### 有効化する

作っただけでは使われません。**有効化（activate）**します。

```bash
source .venv/bin/activate
```

シェルごとに書き方が違います。

| 環境 | コマンド |
|---|---|
| macOS / Linux（bash・zsh） | `source .venv/bin/activate` |
| macOS / Linux（fish） | `source .venv/bin/activate.fish` |
| Windows（コマンドプロンプト） | `.venv\Scripts\activate.bat` |
| Windows（PowerShell） | `.venv\Scripts\Activate.ps1` |

成功すると、**プロンプトの先頭に `(.venv)` が付きます。**

```
(.venv) $
```

この表示が有効化の目印です。どのPythonが使われているか確認します。

```bash
which python
python -V
```

```
/Users/you/myproject/.venv/bin/python
Python 3.14.2
```

プロジェクトの中のPythonを指しています。有効化の実体は**環境変数 `PATH` の先頭に `.venv/bin` を差し込むこと**です。だから `python` と打つと `.venv` の中のものが先に見つかります。

### インストールする

有効化した状態で `pip install` を打ちます。

```bash
pip install requests
```

```
Collecting requests
  Downloading requests-2.34.2-py3-none-any.whl.metadata (4.8 kB)
Collecting charset_normalizer<4,>=2 (from requests)
Collecting idna<4,>=2.5 (from requests)
Collecting urllib3<3,>=1.26 (from requests)
Collecting certifi>=2023.5.7 (from requests)
Installing collected packages: urllib3, idna, charset_normalizer, certifi, requests

Successfully installed certifi-2026.7.22 charset_normalizer-3.4.9 idna-3.18 requests-2.34.2 urllib3-2.7.0
```

（出力は一部を抜粋しています。バージョン番号は実行する時期によって変わります）

`requests` を1つ指定しただけで、5個入りました。`requests` が内部で使っているライブラリ（**依存パッケージ**）も自動で入るからです。この解決を手作業でやらずに済むのが `pip` の役割です。

確認します。

```bash
pip list
```

```
Package            Version
------------------ ---------
certifi            2026.7.22
charset-normalizer 3.4.9
idna               3.18
pip                25.3
requests           2.34.2
urllib3            2.7.0
```

どこに入ったかも見られます。

```bash
pip show requests
```

```
Name: requests
Version: 2.34.2
Summary: Python HTTP for Humans.
Author-email: Kenneth Reitz <me@kennethreitz.org>
License: Apache-2.0
Location: /Users/you/myproject/.venv/lib/python3.14/site-packages
Requires: certifi, charset_normalizer, idna, urllib3
Required-by: 
```

`Location` が `.venv` の中です。**システムのPythonには何も入っていません。** 確かめるには、無効化してからインポートしてみます。

### 無効化する

```bash
deactivate
```

プロンプトの `(.venv)` が消えます。この状態で `requests` を使おうとすると、

```bash
python3 -c "import requests"
```

```
ModuleNotFoundError: No module named 'requests'
```

見つかりません。**仮想環境の中と外が、はっきり分離されています。**

`deactivate` はどのシェルでも共通です。ターミナルを閉じるだけでも解除されます。逆に言うと、**ターミナルを開き直すたびに有効化が必要**です。

:::message alert
最も多いトラブルが**有効化を忘れる**ことです。`ModuleNotFoundError` が出たら、まずプロンプトに `(.venv)` があるかを見てください。無ければ有効化するだけで解決します。

VS Codeを使っている場合は、`.venv` があれば自動で認識されます。画面右下（またはコマンドパレットの「Python: Select Interpreter」）で `.venv` が選ばれているかを確認してください。ターミナルもVS Codeが自動で有効化してくれます。
:::

## requirements.txtで管理する

ここまでで環境は作れました。次は**その環境を他のPC（や将来の自分）で再現する**話です。

### 書き出す

有効化した状態で1行打ちます。

```bash
pip freeze > requirements.txt
```

できたファイルの中身です。

```txt:requirements.txt
certifi==2026.7.22
charset-normalizer==3.4.9
idna==3.18
requests==2.34.2
urllib3==2.7.0
```

`パッケージ名==バージョン` が並んだだけのテキストファイルです。**このファイルはGitで管理します。** `.venv` は管理せず、`requirements.txt` だけを共有するのが原則です。

`pip list` との違いは形式です。`pip list` は人間が読む表、`pip freeze` は機械が読む形です。

### 復元する

新しい環境で使います。

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

`-r` は「このファイルに書かれたものを全部入れる」という指定です。

```bash
pip list
```

```
Package            Version
------------------ ---------
certifi            2026.7.22
charset-normalizer 3.4.9
idna               3.18
pip                25.3
requests           2.34.2
urllib3            2.7.0
```

**元の環境と同じバージョンが揃いました。** バージョンまで固定されているので、「自分の環境では動くのに」という食い違いが起きません。

### プロジェクトのREADMEに書くこと

この3行を書いておくだけで、他の人（と半年後の自分）が環境を再現できます。

````markdown
## セットアップ

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```
````

**Pythonのプロジェクトを公開するときの最低限の作法**です。第46回で作った在庫管理アプリも、外部ライブラリを使い始めたらこの形にします。

:::message
`pip freeze` は依存パッケージまで全部書き出します。自分が直接使っているのは `requests` だけなのに、5行になっているのがそれです。

規模が大きくなると「自分で入れたものだけ管理したい」という需要が出ます。そのために `Poetry` や `uv` といったツールがあります。**ただし入門段階では `requirements.txt` で十分です。** 一番シンプルで、どの環境でも確実に動きます。
:::

## requestsを試してみる

実際に外部ライブラリを使います。`requests` でWebから情報を取ります。

題材は郵便番号検索です。郵便番号を送ると住所を返す公開APIを使います。

```py:zipcode.py
import requests

url = "https://zipcloud.ibsnet.co.jp/api/search"
res = requests.get(url, params={"zipcode": "1000001"}, timeout=10)

print(res.status_code)

data = res.json()
for r in data["results"]:
    print(r["address1"], r["address2"], r["address3"])
```

有効化した状態で実行します。

```
200
東京都 千代田区 千代田
```

**11行で、Webから住所を取得できました。** 標準ライブラリだけでこれをやると、`urllib.request` を使ってエンコードやデコードを自分で書くことになります。外部ライブラリの威力がここです。

コードを1行ずつ見ます。

- `requests.get(url, params={...})` — GETリクエストを送ります。`params` は自動でURLに `?zipcode=1000001` として組み込まれます
- `timeout=10` — 10秒応答が無ければ諦めます。**これは必ず付けてください。** 付けないと相手が無反応のときに永久に待ちます
- `res.status_code` — HTTPのステータスコード。`200` が成功です
- `res.json()` — 返ってきたJSONを辞書に変換します。第37回で扱った `json.loads()` を内部でやってくれています

返り値の中身を覗くと、第37回の知識がそのまま使えることが分かります。

```py:inspect_res.py
import requests

res = requests.get(
    "https://zipcloud.ibsnet.co.jp/api/search",
    params={"zipcode": "1000001"},
    timeout=10,
)
print(type(res))
print(res.headers["Content-Type"])
print(repr(res.text[:30]))
```

```
<class 'requests.models.Response'>
text/plain;charset=utf-8
'{\n\t"message": null,\n\t"results"'
```

`res` は `Response` というクラスのインスタンスです。第40回から学んだクラスが、ライブラリの中で使われています。`res.text` が文字列、`res.json()` が辞書、`res.headers` が辞書のように引ける、という設計です。

### エラー処理を入れる

通信は失敗します。ネットが切れる、相手のサーバが落ちる、郵便番号が存在しない。第33回の例外処理を組み合わせます。

```py:zipcode_safe.py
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
```

```
1000001 → 東京都千代田区千代田
5300001 → 大阪府大阪市北区梅田
0000000 → 該当する住所が見つかりませんでした
```

3つのポイントがあります。

**`res.raise_for_status()`** — ステータスコードが 400番台・500番台なら例外を投げます。これを書かないと、404が返ってきても処理が続いてしまいます。

```py:err_404.py
import requests

res = requests.get("https://zipcloud.ibsnet.co.jp/api/nothing-here", timeout=10)
print(res.status_code)
res.raise_for_status()
```

```
404
requests.exceptions.HTTPError: 404 Client Error: Not Found for url: https://zipcloud.ibsnet.co.jp/api/nothing-here
```

**`requests.RequestException`** — `requests` の例外はすべてこのクラスを継承しています。第34回・第46回で作った「共通の親を持つ自作例外」と同じ構造です。だから細かく分けたいときは `requests.Timeout`、まとめたいときは `requests.RequestException` で捕まえられます。

**`except` の順番** — `requests.Timeout` を先に書いています。`RequestException` を先に書くと、タイムアウトもそちらで捕まってしまいます。**継承関係のある例外は、子クラスを先に書く**というルールです（第33回）。

:::message alert
公開APIを使うときは相手のサーバに負荷をかけないでください。ループの中で何百回もリクエストを送るような使い方は避け、必要なら `time.sleep(1)` を挟みます（第39回）。

また、APIには利用規約があります。zipcloud のような無料APIも、商用利用や大量アクセスの扱いが定められています。**使う前に提供元のページを読む**習慣を付けてください。
:::

### 次に触ると面白いライブラリ

`requests` が動いたら、方向を決めて1つ選ぶといいです。

| やりたいこと | ライブラリ |
|---|---|
| Webサイトから情報を抽出する | `beautifulsoup4` |
| 表データの集計・分析 | `pandas` |
| Excelファイルの読み書き | `openpyxl` |
| Webアプリを作る | `Django` / `FastAPI` |
| グラフを描く | `matplotlib` |
| コードの書式を自動で整える | `ruff` |

第50回で、それぞれの道筋をもう少し詳しく扱います。

## つまずきポイント

### error: externally-managed-environment

システムのPythonに直接インストールしようとした場合です。

```
error: externally-managed-environment

× This environment is externally managed
```

**仮想環境を作って有効化してから `pip install` してください。** エラーメッセージにも同じことが書かれています。

`--break-system-packages` という強制オプションが検索で出てきますが、**使わないでください。** 名前の通りシステムを壊す可能性があります。

### ModuleNotFoundError: No module named 'requests'

原因は3つに絞れます。上から順に確認してください。

1. **有効化していない。** プロンプトに `(.venv)` があるか
2. **別の仮想環境を有効化している。** `pip show requests` の `Location` を見る
3. **本当に入っていない。** `pip list` に出てくるか

VS Codeで「ターミナルでは動くのにエディタが赤線を出す」場合は、インタプリタの選択がずれています。「Python: Select Interpreter」で `.venv` を選び直します。

### `pip install` したのに `pip list` に出てこない

`pip` と `python` が別のものを指しています。**`python -m pip install` の形で打ち直してください。**

`python -m pip` は「いま使っている `python` の pip」を確実に指すので、この種の食い違いが起きません。

### venvを作ったフォルダを移動・リネームすると壊れる

`.venv` の中には**絶対パスが書き込まれています。**

```bash
cat .venv/pyvenv.cfg
```

```
home = /Users/you/.pyenv/versions/3.14.2/bin
include-system-site-packages = false
version = 3.14.2
```

だからプロジェクトフォルダの名前を変えたり、別の場所に移動したりすると動かなくなります。

**直そうとせず、作り直してください。** `.venv` を削除して `python3 -m venv .venv` と `pip install -r requirements.txt` を打つだけです。`requirements.txt` を残しておく価値がここにあります。

### Windows（PowerShell）で有効化できない

PowerShellの実行ポリシーによって、スクリプトの実行が拒否されることがあります。

対処としては、コマンドプロンプトを使って `.venv\Scripts\activate.bat` を実行する方法か、実行ポリシーを変更する方法があります。**この項目は筆者環境（macOS）では未検証です。** 実際のメッセージと対処は、公式ドキュメントの `venv` のページを参照してください。

### `.venv` をGitにコミットしてしまう

`.venv` は数百MBになることがあり、環境依存なので他のPCでは動きません。

Python 3.13以降の `venv` は自分の中に `.gitignore` を置いてくれるので、通常はコミットされません。それでもプロジェクト側の `.gitignore` に1行書いておくのが確実です。

```
.venv/
```

すでにコミットしてしまった場合は、`git rm -r --cached .venv` で管理対象から外します。

### ERROR: No matching distribution found for requestss

パッケージ名の打ち間違いです。

```
ERROR: No matching distribution found for requestss
```

`requests` が正しい名前です。**このエラーは「PyPIにその名前が無い」という意味**なので、綴りを確認してください。

なお、打ち間違いに似せた悪意あるパッケージが実在します。エラーにならずにインストールできてしまった場合のほうが危険です。**公式ドキュメントからコマンドをコピーする**のが最も安全な習慣です。

### インストール名とインポート名が違う

これは知らないと必ず詰まります。

| `pip install` する名前 | `import` する名前 |
|---|---|
| `beautifulsoup4` | `bs4` |
| `Pillow` | `PIL` |
| `python-dotenv` | `dotenv` |
| `scikit-learn` | `sklearn` |
| `opencv-python` | `cv2` |

**一致していないライブラリがあります。** インストールできたのにインポートできないときは、公式ドキュメントの最初のサンプルコードを確認してください。

### `pip` のアップグレード通知が出る

```
[notice] A new release of pip is available: 25.3 -> 26.2
```

エラーではありません。`pip` 自身の新しい版があるという案内です。放置しても動きます。気になるなら次を打ちます。

```bash
python -m pip install --upgrade pip
```

## まとめ

- 外部ライブラリはPyPIから `pip` でインストールする。インポートの書き方は標準ライブラリと同じ
- **`pip install` の前に仮想環境を作る。** プロジェクトごとにバージョンを分けられ、システムのPythonを守れる
- 作成は `python3 -m venv .venv`（Windowsは `py -m venv .venv`）。フォルダ名は `.venv` を推奨
- 有効化は `source .venv/bin/activate`（fishは `activate.fish`、Windowsは `.venv\Scripts\activate`）。プロンプトの `(.venv)` が目印
- 無効化は `deactivate`。**ターミナルを開き直すたびに有効化が必要**
- `ModuleNotFoundError` が出たら、まず `(.venv)` があるかを見る
- `pip freeze > requirements.txt` で書き出し、`pip install -r requirements.txt` で復元する。**Gitに入れるのは `requirements.txt` だけ**
- `.venv` は絶対パスを含むので移動・リネームで壊れる。**直さずに作り直す**
- `pip` が期待通り動かないときは `python -m pip` の形に書き換える
- `requests.get()` には**必ず `timeout` を付ける**。`raise_for_status()` でHTTPエラーを例外にする
- `requests` の例外は `RequestException` を共通の親に持つ。細かく捕まえるときは子クラスを先に書く
- インストール名とインポート名が違うライブラリがある（`beautifulsoup4` → `bs4` など）

次回は「イテレータとジェネレータ」です。`for` 文が裏側でどう動いているのかを解き明かし、**巨大なデータをメモリを圧迫せずに処理する**書き方に入ります。中級への入口になる回です。

手元では、`.venv` を一度削除して `requirements.txt` から作り直してみてください。**環境を壊して復元する経験**をしておくと、この先エラーに出会ったときに落ち着いて対処できます。

## 参考・関連

Python公式ドキュメント（venv）：

https://docs.python.org/ja/3/library/venv.html

Python公式チュートリアル（仮想環境とパッケージ）：

https://docs.python.org/ja/3/tutorial/venv.html

requests 公式ドキュメント（日本語）：

https://requests-docs-ja.readthedocs.io/en/latest/

PyPI：

https://pypi.org/

動画版（Python入門シリーズ 第47回「仮想環境とpip・外部ライブラリ」）：

https://youtu.be/[第47回の動画ID]

前の回（第46回「【実践】クラスで在庫管理を作る」）：

https://youtu.be/[第46回の動画ID]

シリーズ再生リスト（Python入門 全50話）：

https://www.youtube.com/playlist?list=PLtlAG5kWrwM6D_veosgb_I6aqy1XZ-zP8
`````

---

## 4. 動画版との対応（内部メモ・記事には載せない）

| 動画の章 | 記事のH2 |
|---|---|
| 外部ライブラリとは | 外部ライブラリとは（比較表＋タイポスクワッティングの注意） |
| pipでインストールする | pipでインストールする（コマンド一覧のみ。実行はvenv作成後に回している） |
| 仮想環境が必要な理由 | 仮想環境が必要な理由（H3で問題3つ＋解決すること） |
| venvを作って使う | venvを作って使う（H3で作る／有効化／インストール／無効化） |
| requirements.txtで管理する | requirements.txtで管理する（H3で書き出し／復元／READMEへの記載） |
| requestsを試してみる | requestsを試してみる（H3でエラー処理／次に触るライブラリ） |
| まとめ | つまずきポイント ＋ まとめ |

記事だけの追加要素：`externally-managed-environment` の実際のエラー全文（Homebrew Pythonで再現）、`.venv/.gitignore` が自動生成される件、`pyvenv.cfg` の中身と「移動すると壊れる」理由、`deactivate` 後に `ModuleNotFoundError` になる実演（分離の証明）、`Response` がクラスのインスタンスであることの確認（第40回との接続）、インストール名とインポート名が違う表、「つまずきポイント」9件。

動画では「pipでインストールする」章で実際にインストールする流れになるが、記事では**仮想環境を作る前にインストールさせない**構成に変えている。記事は上から順にコマンドを打つ読者がいるため、順序を守ると事故が起きない形にした。この差分は動画の章対応表の通り。

検証状況：
- `python3 -m venv .venv` / `pip install requests` / `pip list` / `pip show` / `pip freeze` / `pip install -r requirements.txt` / `deactivate` 後の `ModuleNotFoundError` — すべて macOS ＋ Python 3.14.2（pyenv）で実行し、出力をそのまま貼っている（パスは `/Users/you/myproject/` に置き換え）
- `externally-managed-environment` — Homebrew の Python 3.14 で実際に再現した出力
- `fish` での有効化と `which python` — 実行確認済み
- `requests` を使った3本のスクリプト（`zipcode.py` / `inspect_res.py` / `zipcode_safe.py`）と `err_404.py` — 実際にAPIへアクセスして得た出力
- `ERROR: No matching distribution found for requestss` — 実行して確認
- **未検証：Windowsのコマンドとエラー（`py -m venv`、`.venv\Scripts\activate`、PowerShellの実行ポリシー）。** 本文でも「未検証」と明記し、断定を避けている
- バージョン番号は執筆時点のものである旨を前提セクションに明記
- 検証中にシステム側（pyenv）のPythonへ誤って `requests` を入れたが、`pip uninstall` で元に戻している
