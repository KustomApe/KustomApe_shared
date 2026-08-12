# 第47回：仮想環境とpip・外部ライブラリ

対応するブログ記事：`../../ブログ_Zenn_Python入門第47回_仮想環境とpip_投稿前.md`
検証環境：Python 3.14.2

Pythonの強みである豊富な外部ライブラリを使えるようにします。pipでのインストールと、プロジェクトごとに環境を分ける仮想環境の使い方を解説します。

## この回でわかること

- 外部ライブラリとは何か／標準ライブラリとの違い
- pip install でライブラリを導入する
- 仮想環境（venv）を作る理由と作り方
- 仮想環境の有効化・無効化
- requirements.txt で環境を再現する
- requestsライブラリを使ってWebから情報を取得してみる

## サンプルファイル

上から順にブログ記事に登場する順番です。記事本文と合わせて読み進めてください。

- `requirements.txt`
- `zipcode.py`
- `inspect_res.py`
- `zipcode_safe.py`
- `err_404.py`

## 実行方法

```bash
pip install -r requirements.txt
python zipcode.py
```

他の `.py` ファイルも同様に `python ファイル名` で実行できます。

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

---

詳しい解説はブログ記事、または動画本編（Python入門シリーズ 第47回）を参照してください。
