# 第39回：標準ライブラリ活用（datetime・pathlib・random）

対応するブログ記事：`../../ブログ_Zenn_Python入門第39回_標準ライブラリ活用_投稿前.md`
検証環境：Python 3.14.2

Pythonに最初から入っている便利な標準ライブラリを一気に紹介します。「これ自分で作らなくていいんだ」と分かるだけで開発効率が大きく変わります。

## この回でわかること

- datetime で日付・時刻を扱う（現在時刻、日付計算、フォーマット）
- pathlib でファイルパスを安全に組み立てる
- os / shutil でフォルダやファイルを操作する
- random で乱数・シャッフル・抽選を作る
- math / statistics で数学・統計の計算をする
- 標準ライブラリの調べ方（公式ドキュメントの読み方）

## サンプルファイル

上から順にブログ記事に登場する順番です。記事本文と合わせて読み進めてください。

- `datetime_now.py`
- `datetime_create.py`
- `strftime.py`
- `filename_date.py`
- `strptime.py`
- `fromisoformat.py`
- `timedelta_calc.py`
- `date_diff.py`
- `weekday.py`
- `pathlib_basic.py`
- `pathlib_parts.py`
- `pathlib_ops.py`
- `pathlib_glob.py`
- `pathlib_file.py`
- `random_various.py`
- `random_choices.py`
- `math_basic.py`
- `statistics_basic.py`
- `help_module.py`
- `datetime_confusion.py`
- `datetime_from.py`
- `shuffle_none.py`
- `path_str.py`
- `seed_fixed.py`
- `math_float.py`

## 実行方法

```bash
python datetime_now.py
```

他の `.py` ファイルも同様に `python ファイル名` で実行できます。

## まとめ

- 標準ライブラリはインストール不要。**使い方は自作モジュールと同じ `import`**
- `datetime` … `strftime` で表示、`strptime` で読み取り、`timedelta` で計算。**月またぎも正しく計算される**
- **`from datetime import datetime` の形が一般的**
- `pathlib` … `/` でパスを繋ぐ。`name` / `stem` / `suffix` / `parent` で部品を取れる。`glob()` でファイル探索
- `random` … `randint` / `choice` / `shuffle` / `sample` / `choices`。**`shuffle` は `None` を返す**
- **セキュリティ用途の乱数は `secrets`** を使う
- `math` / `statistics` … 平均・中央値・標準偏差は自分で実装しない
- **書き始める前に「標準ライブラリで済まないか」を疑う**

---

詳しい解説はブログ記事、または動画本編（Python入門シリーズ 第39回）を参照してください。
