# PythonでJSONを扱う｜ensure_ascii=Falseで日本語をそのまま保存する（投稿前）

作成日：2026-07-30
公開先：Zenn
記事タイプ：動画連動（Python入門シリーズ 第37回「JSONを扱う」）
元素案：`Python入門_全50回_概要欄_投稿前.md` 第37回

## 未確定の項目（公開時に差し替え）

- `[第36回の動画ID]` / `[第37回の動画ID]`：本文末尾の動画URLと前の回のリンク
- `topics`：`["python", "beginner", "json", "初心者"]` で仮置き。**投稿画面のサジェストで実在と表記を確認する**
- `published`：原稿段階は `false`。公開時に `true`
- スラッグ `python-json-handling`：Zennリポジトリ内で重複していないか確認

## 1. タイトル案

**推奨：** 案1（JSON操作の検索を拾いつつ、日本語が `さ` になる症状の解決策を提示できるため）

| # | タイトル案 | 文字数 | 狙い |
|---|---|---|---|
| 1 | PythonでJSONを扱う｜ensure_ascii=Falseで日本語をそのまま保存する | 41 | 検索狙い＋定番の解決策 |
| 2 | 保存したJSONの日本語が `さ` になるとき｜Pythonの対処 | 36 | 症状起点 |
| 3 | json.load と json.loads の違い｜sの有無で何が変わるか | 33 | 混同しやすい点に絞る |
| 4 | 設定を外部ファイルに出す｜PythonのJSON設定ファイル入門 | 30 | 用途起点 |

## 2. メタ情報

- スラッグ：`python-json-handling`（20字・半角英小文字とハイフンのみ）
- ディスクリプション（112字）：PythonでJSONを読み書きする方法を実行結果つきで解説します。辞書との対応関係、json.loadとloads・dumpとdumpsの使い分け、ensure_ascii=Falseによる日本語の保存、indentでの整形、設定ファイルとして使う実践例を扱います。
- トピック：python / beginner / json / 初心者（最大5個、上記の通り要確認）
- 想定読者：Web APIを使ってみたい人。設定を外部ファイルに持たせたい人
- 狙う検索語：`Python JSON` / `Python json.dumps 日本語` / `Python ensure_ascii` / `Python json load loads 違い` / `Python 設定ファイル JSON`

---

## 3. 本文（Zenn）

以下をそのまま `articles/python-json-handling.md` に貼る。

`````markdown
---
title: "PythonでJSONを扱う｜ensure_ascii=Falseで日本語をそのまま保存する"
emoji: "🗂️"
type: "tech"
topics: ["python", "beginner", "json", "初心者"]
published: false
---

第36回のCSVは表形式のデータでした。行と列があり、Excelで開ける代わりに、**入れ子の構造は表せません。** 「1人のユーザーが複数のタグを持つ」といったデータは、CSVでは扱いにくくなります。

JSONは、その入れ子を素直に書ける形式です。Web APIのレスポンスも、多くのツールの設定ファイルもJSONです。そして**Pythonの辞書とほぼ同じ構造**なので、変換が非常に簡単です。

この記事では、辞書とJSONの相互変換、日本語が `さ` になる問題の解決、設定ファイルとしての使い方までを扱います。

動画版（Python入門シリーズ 第37回）もあります。リンクは記事の最後に置いています。

## 前提

- この記事のコードは **Python 3.14.2** で実行結果を確認しています
- 辞書（第21回）とファイルの読み書き（第35回）が分かっている前提で進めます
- `json` は標準ライブラリなので、インストールは不要です

## JSONとは何か

**データを文字列として表すための形式**です。実際に見たほうが早いです。

```json
{
  "name": "さとう",
  "age": 28,
  "active": true,
  "tags": ["python", "django"],
  "address": {
    "city": "東京",
    "zip": "100-0001"
  },
  "note": null
}
```

Pythonの辞書とほぼ同じに見えます。実際、対応関係はこうなっています。

| JSON | Python |
|---|---|
| オブジェクト `{}` | 辞書 `dict` |
| 配列 `[]` | リスト `list` |
| 文字列 `"..."` | `str` |
| 数値 | `int` / `float` |
| `true` / `false` | `True` / `False` |
| `null` | `None` |

**違いは3点だけ**です。

1. `true` / `false` / `null` が**小文字**（Pythonは `True` / `False` / `None`）
2. 文字列は**必ずダブルクォート**（Pythonはシングルでも可）
3. **末尾のカンマを書けない**（Pythonは書ける）

この違いがあるので、辞書をそのままファイルに書いてもJSONにはなりません。変換が必要です。

## 辞書をJSONに変換する（dumps）

```py:json_dumps.py
import json

data = {"name": "さとう", "age": 28, "active": True, "note": None}

text = json.dumps(data)

print(text)
print(type(text))
```

```
{"name": "さとう", "age": 28, "active": true, "note": null}
<class 'str'>
```

`True` が `true` に、`None` が `null` になりました。戻り値は**文字列**です。

問題は日本語です。`さとう` が `さとう` になっています。

## ensure_ascii=Falseで日本語をそのまま出す

```py:json_ensure_ascii.py
import json

data = {"name": "さとう", "age": 28}

print(json.dumps(data))
print(json.dumps(data, ensure_ascii=False))
```

```
{"name": "さとう", "age": 28}
{"name": "さとう", "age": 28}
```

`ensure_ascii=False` を付けるだけです。

既定が `True` なのは、**ASCII文字だけで表現すれば、どんな環境でも安全に読める**からです。`さ` は「さ」を表すエスケープで、情報としては失われていません。読み込めば元に戻ります。

とはいえ、**人が見るファイルでは読めたほうがよい**ので、日本語を含むなら `ensure_ascii=False` を付けてください。

## indentで整形する

```py:json_indent.py
import json

data = {"name": "さとう", "tags": ["python", "django"]}

print(json.dumps(data, ensure_ascii=False))
print(json.dumps(data, ensure_ascii=False, indent=2))
```

```
{"name": "さとう", "tags": ["python", "django"]}
{
  "name": "さとう",
  "tags": [
    "python",
    "django"
  ]
}
```

`indent=2` で、2スペースの字下げが入ります。

- **人が読む・編集するファイル** → `indent=2`（または4）
- **通信で送る・機械が読むだけ** → 指定しない（サイズが小さい）

キーを並べ替える `sort_keys=True` もあります。

```py:json_sort.py
import json

print(json.dumps({"b": 2, "a": 1}, indent=4, sort_keys=True))
```

```
{
    "a": 1,
    "b": 2
}
```

差分を比較しやすくなるので、設定ファイルの保存では有効です。

## JSONを辞書に戻す（loads）

```py:json_loads.py
import json

text = '{"a": 1, "b": [1, 2]}'

data = json.loads(text)

print(data)
print(type(data))
print(data["b"][0])
```

```
{'a': 1, 'b': [1, 2]}
<class 'dict'>
1
```

**辞書に戻るので、第21回で扱った操作がそのまま使えます。**

文字列がシングルクォートで書かれているJSONは読めません。

```py
import json

json.loads("{'a': 1}")
```

```
json.decoder.JSONDecodeError: Expecting property name enclosed in double quotes: line 1 column 2 (char 1)
```

「プロパティ名はダブルクォートで囲む必要がある」と言っています。**PythonのコードをそのままJSONとして貼らない**でください。

## ファイルとのやり取り（dump / load）

`s` が付かない `dump` / `load` は、**ファイルを直接扱います。**

```py:json_dump_file.py
import json

data = {"name": "さとう", "tags": ["python", "django"]}

with open("user.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

with open("user.json", "r", encoding="utf-8") as f:
    print(f.read())
```

```
{
  "name": "さとう",
  "tags": [
    "python",
    "django"
  ]
}
```

読み込みも同様です。

```py:json_load_file.py
import json

with open("user.json", "r", encoding="utf-8") as f:
    loaded = json.load(f)

print(type(loaded))
print(loaded["name"])
print(loaded["tags"][0])
```

```
<class 'dict'>
さとう
python
```

**4つの関数を整理します。**

| 関数 | 方向 | 相手 |
|---|---|---|
| `json.dumps(data)` | 辞書 → 文字列 | **文字列** |
| `json.loads(text)` | 文字列 → 辞書 | **文字列** |
| `json.dump(data, f)` | 辞書 → ファイル | **ファイル** |
| `json.load(f)` | ファイル → 辞書 | **ファイル** |

**`s` が付くほうが文字列（string）**——これで覚えられます。混同しやすいので、迷ったらこの表を思い出してください。

ファイルを開くときの `encoding="utf-8"` は第35回のとおり必須です。

## 入れ子のデータを扱う

JSONの強みです。

```py:json_nested.py
import json

text = """
{
  "team": "開発部",
  "members": [
    {"name": "さとう", "skills": ["python", "sql"]},
    {"name": "たなか", "skills": ["javascript"]}
  ]
}
"""

data = json.loads(text)

print(data["team"])

for member in data["members"]:
    print(f"{member['name']}: {', '.join(member['skills'])}")
```

```
開発部
さとう: python, sql
たなか: javascript
```

第21回で扱った「リストの中に辞書」「辞書の中に辞書」が、そのまま出てきます。**JSONを扱うということは、辞書とリストを扱うということ**です。

CSVでこの構造を表そうとすると、テーブルを2つに分けるか、1つのセルに詰め込むことになります。**入れ子ならJSON**です。

## 設定ファイルとして使う

実務でよくある使い方です。

```py:config_write.py
import json

config = {
    "debug": True,
    "max_retry": 3,
    "endpoint": "https://example.com/api",
    "targets": ["sales", "users"],
}

with open("config.json", "w", encoding="utf-8") as f:
    json.dump(config, f, ensure_ascii=False, indent=2)

with open("config.json", "r", encoding="utf-8") as f:
    print(f.read())
```

```
{
  "debug": true,
  "max_retry": 3,
  "endpoint": "https://example.com/api",
  "targets": [
    "sales",
    "users"
  ]
}
```

読み込む側です。

```py:config_read.py
import json


def load_config(path="config.json"):
    """設定ファイルを読み込む。無ければ既定値を返す。"""
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return {"debug": False, "max_retry": 1}


config = load_config()

print(config["debug"])
print(config.get("timeout", 30))
```

```
True
30
```

ポイントが3つあります。

1. **`try` / `except FileNotFoundError`** で、設定ファイルが無くても動く（第33回）
2. **`get()` に既定値**を渡し、項目が増えても古い設定ファイルで動く（第20回）
3. **設定を変えるのにコードを触らなくてよい**

これが「設定を外部ファイルに出す」ことの実利です。

:::message alert
**パスワードやAPIキーを設定ファイルに書いてGitにコミットしないでください。** そうした情報は環境変数や `.env` ファイル（`.gitignore` に追加）で管理します。JSONの設定ファイルには、公開しても問題ない値だけを書きます。
:::

## つまずきポイント

### 保存したJSONの日本語が `さ` になる

`ensure_ascii=False` を指定してください。**読み込めば元に戻る**ので、データが壊れているわけではありません。人が読むファイルなら指定します。

### json.decoder.JSONDecodeError: Expecting property name enclosed in double quotes

シングルクォートを使っています。

```py
import json

json.loads("{'a': 1}")
```

```
json.decoder.JSONDecodeError: Expecting property name enclosed in double quotes: line 1 column 2 (char 1)
```

**JSONの文字列はダブルクォートだけ**です。Pythonの辞書を `print()` した結果をそのまま貼ると、この形になります。文字列に変換するなら `json.dumps()` を使ってください。

末尾のカンマも同じエラーの原因になります。

### TypeError: Object of type set is not JSON serializable

JSONに変換できない型を渡しています。

```py
import json

json.dumps({"data": {1, 2}})
```

```
TypeError: Object of type set is not JSON serializable
```

集合（第22回）や `datetime`（第39回）はJSONの型に対応しません。変換してから渡します。

```py:json_convert_type.py
import json

data = {"data": {1, 2}}

print(json.dumps({"data": sorted(data["data"])}))
```

```
{"data": [1, 2]}
```

集合はリストに、日付は文字列にしてから渡すのが定石です。

### 辞書のキーが文字列に変わる

```py:json_key_str.py
import json

original = {1: "a"}
text = json.dumps(original)
restored = json.loads(text)

print(text)
print(restored)
print(original == restored)
```

```
{"1": "a"}
{'1': 'a'}
False
```

**JSONのキーは文字列しか使えません。** 数値のキーは文字列に変換され、読み込んでも数値には戻りません。

キーに数値を使いたい場合は、読み込み後に自分で変換します。

```py:json_key_restore.py
import json

restored = json.loads('{"1": "a"}')
converted = {int(k): v for k, v in restored.items()}

print(converted)
```

```
{1: 'a'}
```

第23回の辞書内包表記です。

### タプルがリストになる

```py:json_tuple.py
import json

original = {"point": (1, 2)}
restored = json.loads(json.dumps(original))

print(restored)
print(type(restored["point"]))
```

```
{'point': [1, 2]}
<class 'list'>
```

JSONに**タプルはありません**（第19回）。配列として書き出され、リストとして戻ります。往復すると型が変わる点に注意してください。

### ファイルとの読み書きで s を付けてしまう

```py
import json

with open("user.json", "r", encoding="utf-8") as f:
    data = json.loads(f)
```

```
TypeError: the JSON object must be str, bytes or bytearray, not TextIOWrapper
```

`loads` は文字列を受け取ります。ファイルオブジェクトを渡すなら `load`（`s` なし）です。逆に、文字列に `load` を使うと別のエラーになります。

**「`s` が付くほうが文字列」**——迷ったらこれです。

### JSONファイルが空だとエラーになる

```py
import json

with open("empty.json", "w", encoding="utf-8") as f:
    pass

with open("empty.json", "r", encoding="utf-8") as f:
    json.load(f)
```

```
json.decoder.JSONDecodeError: Expecting value: line 1 column 1 (char 0)
```

書き込みの途中でプログラムが止まると、空のファイルが残ることがあります。読み込み側で `json.JSONDecodeError` も捕まえておくと安全です。

```py:json_safe_load.py
import json


def load_json(path):
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return {}


print(load_json("nothing.json"))
```

```
{}
```

## まとめ

- JSONは**Pythonの辞書とほぼ同じ構造**。違いは `true` / `false` / `null` の小文字、ダブルクォート必須、末尾カンマ不可の3点
- 変換は4つ：**`s` が付くほうが文字列**（`dumps` / `loads`）、付かないほうがファイル（`dump` / `load`）
- **日本語をそのまま保存するには `ensure_ascii=False`**
- 人が読むファイルは `indent=2`。通信用なら指定しない
- 入れ子のデータを素直に表せるのがJSONの強み。**CSVは表形式のみ**
- 設定ファイルは、`try` / `except FileNotFoundError` と `get()` の既定値を組み合わせる
- **キーは文字列になる。タプルはリストになる。** 往復で型が変わる
- パスワードやAPIキーを設定ファイルに書いてコミットしない

次は、コードを複数のファイルに分けて管理するモジュールと `import` を扱います。第32回で書いた `if __name__ == "__main__":` の意味が、そこで完全に繋がります。

手元では、自分の設定（名前、好きな色、リストなど）をJSONファイルに保存し、読み込んで表示するプログラムを書いてみてください。**`ensure_ascii=False` の有無を切り替えて、ファイルの中身を比べる**と、この回の要点が体感で分かります。

## 参考・関連

Python公式ドキュメント（json — JSON エンコーダおよびデコーダ）：

https://docs.python.org/ja/3/library/json.html

動画版（Python入門シリーズ 第37回「JSONを扱う」）：

https://youtu.be/[第37回の動画ID]

前の回（第36回「CSVファイルを扱う」）：

https://youtu.be/[第36回の動画ID]

シリーズ再生リスト（Python入門 全50話）：

https://www.youtube.com/playlist?list=PLtlAG5kWrwM6D_veosgb_I6aqy1XZ-zP8
`````

---

## 4. 動画版との対応（内部メモ・記事には載せない）

| 動画の章 | 記事のH2 |
|---|---|
| JSONとは何か | JSONとは何か（対応表と3つの違い） |
| JSONを読み込む | JSONを辞書に戻す（loads） ＋ ファイルとのやり取り（dump / load） |
| 辞書として操作する | 入れ子のデータを扱う |
| JSONとして書き出す | 辞書をJSONに変換する（dumps） |
| 日本語と整形の設定 | ensure_ascii=Falseで日本語をそのまま出す ＋ indentで整形する |
| 設定ファイルとして使う | 設定ファイルとして使う |
| まとめ | まとめ |

記事だけの追加要素：4つの関数の対応表（`dump` / `dumps` の混同は検索需要が大きい）、機密情報をコミットしない注意、「つまずきポイント」7件。

検証状況：本文中のコード・実行結果・エラーメッセージはすべて Python 3.14.2（macOS）で実行して得た出力を貼っている。
