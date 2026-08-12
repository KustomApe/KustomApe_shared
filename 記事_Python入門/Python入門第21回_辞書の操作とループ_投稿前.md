# Pythonの辞書をループで回す｜items()と出現回数の数え方（投稿前）

作成日：2026-07-30
公開先：Zenn
記事タイプ：動画連動（Python入門シリーズ 第21回「辞書の操作とループ」）
元素案：`Python入門_全50回_概要欄_投稿前.md` 第21回

## 未確定の項目（公開時に差し替え）

- `[第20回の動画ID]` / `[第21回の動画ID]`：本文末尾の動画URLと前の回のリンク
- `topics`：`["python", "beginner", "dictionary", "初心者"]` で仮置き。**投稿画面のサジェストで実在と表記を確認する**
- `published`：原稿段階は `false`。公開時に `true`
- スラッグ `python-dict-loop-aggregate`：Zennリポジトリ内で重複していないか確認

## 1. タイトル案

**推奨：** 案1（`items()` の検索と、実務で最も使う「出現回数を数える」の両方を拾えるため）

| # | タイトル案 | 文字数 | 狙い |
|---|---|---|---|
| 1 | Pythonの辞書をループで回す｜items()と出現回数の数え方 | 31 | 検索狙い＋実用パターン |
| 2 | 辞書を値で並べ替える｜Pythonのsortedとkeyの使い方 | 30 | 並べ替え目的の読者向け |
| 3 | keys()・values()・items()の違い｜Pythonの辞書ループ3種類 | 41 | 3メソッドの比較を探している人向け |
| 4 | リストの中に辞書を入れた形を扱う｜PythonでJSONと同じ構造を処理する | 38 | API・JSON目的の読者向け |

## 2. メタ情報

- スラッグ：`python-dict-loop-aggregate`（27字・半角英小文字とハイフンのみ）
- ディスクリプション（112字）：Pythonの辞書をループで扱う方法をまとめます。keys・values・itemsの違い、for文でキーと値を同時に取り出す書き方、出現回数を数える集計パターン、値での並べ替え、リストの中に辞書を入れた構造の処理までを実行結果つきで解説します。
- トピック：python / beginner / dictionary / 初心者（最大5個、上記の通り要確認）
- 想定読者：辞書は作れるが、ループの書き方と集計処理で手が止まる人
- 狙う検索語：`Python 辞書 ループ` / `Python items` / `Python 辞書 並べ替え` / `Python 出現回数 カウント` / `Python リストの中の辞書`

---

## 3. 本文（Zenn）

以下をそのまま `articles/python-dict-loop-aggregate.md` に貼る。

`````markdown
---
title: "Pythonの辞書をループで回す｜items()と出現回数の数え方"
emoji: "🔍"
type: "tech"
topics: ["python", "beginner", "dictionary", "初心者"]
published: false
---

辞書を作れるようになると、次に必要になるのは「全部まとめて処理する」ことです。合計を出す、平均を出す、値の大きい順に並べる、同じ値が何回出てきたかを数える——実務のデータ処理はほぼこれで構成されています。

この記事では、辞書をループで回す3つの書き方と、**実務で最も使う集計パターン**を扱います。あわせて「リストの中に辞書を入れる」という、APIやJSONで必ず出てくる構造の処理まで進みます。

読み終わると、Excelでやっている集計処理をPythonで書けるようになります。

動画版（Python入門シリーズ 第21回）もあります。リンクは記事の最後に置いています。

## 前提

- この記事のコードは **Python 3.14.2** で実行結果を確認しています
- Python 3.8以降であれば同じように動きます
- 辞書の基本（第20回）と `sorted()`（第17回）が分かっている前提で進めます
- `lambda` を並べ替えの箇所で使います。詳しくは第29回で扱いますが、この記事の説明だけで読めるようにしています

## keys / values / items

辞書から取り出せるものは3種類です。

```py:dict_views.py
scores = {"さとう": 80, "たなか": 95, "すずき": 60}

print(scores.keys())
print(scores.values())
print(scores.items())
```

```
dict_keys(['さとう', 'たなか', 'すずき'])
dict_values([80, 95, 60])
dict_items([('さとう', 80), ('たなか', 95), ('すずき', 60)])
```

- `keys()` … キーの一覧
- `values()` … 値の一覧
- `items()` … **キーと値の組（タプル）**の一覧

`dict_keys([...])` という見慣れない形で表示されますが、リストとして扱いたいときは `list()` で包みます。

```py:dict_views_list.py
scores = {"さとう": 80, "たなか": 95}

print(list(scores.keys()))
print(list(scores.values()))
```

```
['さとう', 'たなか']
[80, 95]
```

## for文で辞書を回す

### キーだけ

```py:loop_keys.py
scores = {"さとう": 80, "たなか": 95}

for name in scores:
    print(name, scores[name])
```

```
さとう 80
たなか 95
```

**辞書をそのまま `for` に渡すと、キーが取り出されます。** `scores.keys()` と書いても同じですが、省略するのが一般的です。

### 値だけ

```py:loop_values.py
scores = {"さとう": 80, "たなか": 95}

for score in scores.values():
    print(score)
```

```
80
95
```

### キーと値の両方（items）

**いちばん使う形です。**

```py:loop_items.py
scores = {"さとう": 80, "たなか": 95, "すずき": 60}

for name, score in scores.items():
    print(f"{name}：{score}点")
```

```
さとう：80点
たなか：95点
すずき：60点
```

`items()` が返すタプルを、`name` と `score` にアンパックしています（第19回）。**`scores[name]` と書かずに済む**のが利点です。

3つの使い分けをまとめます。

| 欲しいもの | 書き方 |
|---|---|
| キーだけ | `for key in scores:` |
| 値だけ | `for value in scores.values():` |
| 両方 | `for key, value in scores.items():` |

## 値を集計する

`values()` はそのまま集計関数に渡せます。

```py:dict_aggregate.py
scores = {"さとう": 80, "たなか": 95, "すずき": 60}

print(sum(scores.values()))
print(max(scores.values()))
print(sum(scores.values()) / len(scores))
```

```
235
95
78.33333333333333
```

値の存在確認もできます。第20回で見たとおり、`in` はそのままだとキーを見るので、値を探すときは `values()` を明示します。

```py:in_values.py
scores = {"さとう": 80, "たなか": 95}

print(95 in scores)
print(95 in scores.values())
```

```
False
True
```

## 出現回数を数える

**実務で最も使う集計パターン**です。リストの中に同じ値が何回出てくるかを数えます。

```py:count_manual.py
fruits = ["りんご", "みかん", "りんご", "ぶどう", "りんご"]

counts = {}

for fruit in fruits:
    if fruit in counts:
        counts[fruit] += 1
    else:
        counts[fruit] = 1

print(counts)
```

```
{'りんご': 3, 'みかん': 1, 'ぶどう': 1}
```

初めて出てきた値は1、2回目以降は+1します。`if` で分けているのは、**存在しないキーに `+= 1` するとエラーになる**からです。

`get()` を使うと、この `if` を消せます。

```py:count_get.py
fruits = ["りんご", "みかん", "りんご", "ぶどう", "りんご"]

counts = {}

for fruit in fruits:
    counts[fruit] = counts.get(fruit, 0) + 1

print(counts)
```

```
{'りんご': 3, 'みかん': 1, 'ぶどう': 1}
```

`counts.get(fruit, 0)` は「あればその値、無ければ0」を返します。**この1行が書けると、集計処理がぐっと短くなります。**

標準ライブラリを使えば、さらに短くなります。

```py:count_counter.py
from collections import Counter

fruits = ["りんご", "みかん", "りんご", "ぶどう", "りんご"]

print(Counter(fruits))
print(Counter(fruits).most_common(2))
```

```
Counter({'りんご': 3, 'みかん': 1, 'ぶどう': 1})
[('りんご', 3), ('みかん', 1)]
```

`most_common(n)` は上位n件を返します。ランキングを作るときに便利です。

:::message
`Counter` は便利ですが、**自分で書く形も一度は書いておいてください。** 集計の仕組みが分かっていないと、条件付きの集計（「特定の月だけ数える」など）に応用できません。
:::

## 値で並べ替える

辞書には順序を並べ替えるメソッドがありません。`sorted()` と `items()` を組み合わせます。

```py:sort_by_value.py
scores = {"さとう": 80, "たなか": 95, "すずき": 60}

print(sorted(scores.items(), key=lambda x: x[1]))
```

```
[('すずき', 60), ('さとう', 80), ('たなか', 95)]
```

`key=lambda x: x[1]` の意味を分解します。

- `items()` が返すのは `('さとう', 80)` のようなタプル
- `lambda x: x[1]` は「渡されたタプル `x` の1番目（＝値）を返す」という小さな関数
- `sorted()` は、その戻り値を基準に並べ替える

**`x[0]` にすればキー順、`x[1]` にすれば値順**です。

降順にするなら `reverse=True` です。

```py:sort_by_value_desc.py
scores = {"さとう": 80, "たなか": 95, "すずき": 60}

ranking = sorted(scores.items(), key=lambda x: x[1], reverse=True)

for i, (name, score) in enumerate(ranking, 1):
    print(f"{i}位 {name} {score}点")
```

```
1位 たなか 95点
2位 さとう 80点
3位 すずき 60点
```

`for i, (name, score) in ...` の書き方に注目してください。`enumerate()` が返す「番号とタプル」を、さらに中でアンパックしています。

結果を辞書に戻したいときは `dict()` で包みます。

```py:sort_to_dict.py
scores = {"さとう": 80, "たなか": 95, "すずき": 60}

print(dict(sorted(scores.items(), key=lambda x: x[1], reverse=True)))
```

```
{'たなか': 95, 'さとう': 80, 'すずき': 60}
```

キーだけ並べ替えたいなら、`sorted()` に辞書をそのまま渡せます。

```py:sort_keys.py
scores = {"さとう": 80, "たなか": 95, "すずき": 60}

print(sorted(scores))
```

```
['さとう', 'すずき', 'たなか']
```

## リストの中に辞書を入れる

**実務で最も多いデータの形**です。JSONやAPIのレスポンス、CSVを読み込んだ結果は、たいていこの形になります。

```py:list_of_dict.py
users = [
    {"name": "さとう", "age": 28, "city": "東京"},
    {"name": "たなか", "age": 35, "city": "大阪"},
]

for user in users:
    print(user["name"], user["age"])
```

```
さとう 28
たなか 35
```

**外側のループで1件ずつ、中でキーを指定して取り出す**——これが基本形です。

特定の項目だけ集めることもできます。

```py:extract_field.py
users = [
    {"name": "さとう", "age": 28},
    {"name": "たなか", "age": 35},
]

names = []
for user in users:
    names.append(user["name"])

print(names)
print(sum(user["age"] for user in users) / len(users))
```

```
['さとう', 'たなか']
31.5
```

`sum(user["age"] for user in users)` の書き方は第23回のジェネレータ式です。いまは「各要素から `age` を取り出して合計する」と読めれば十分です。

条件で絞り込むのも同じ形です。

```py:filter_dict.py
users = [
    {"name": "さとう", "age": 28},
    {"name": "たなか", "age": 35},
]

for user in users:
    if user["age"] >= 30:
        print(user["name"])
```

```
たなか
```

## 辞書の中に辞書を入れる

もう1つのネスト構造です。

```py:nested_dict.py
students = {
    "さとう": {"math": 80, "english": 70},
    "たなか": {"math": 95, "english": 85},
}

print(students["さとう"]["math"])
```

```
80
```

角カッコを2回つなげます。ループは二重になります。

```py:nested_dict_loop.py
students = {
    "さとう": {"math": 80, "english": 70},
}

for name, subjects in students.items():
    for subject, score in subjects.items():
        print(f"{name} {subject} {score}")
```

```
さとう math 80
さとう english 70
```

**外側の `items()` で「名前と科目辞書」、内側の `items()` で「科目と点数」**を取り出しています。

「リストの中の辞書」と「辞書の中の辞書」のどちらを使うかは、**取り出し方で決めます。** 番号順に全部処理するならリスト、名前で1件を引きたいなら辞書です。

## つまずきポイント

### KeyError: 存在しないキーに += してしまう

出現回数を数えるときの定番です。

```py
counts = {}
counts["りんご"] += 1
```

```
KeyError: 'りんご'
```

`counts["りんご"] += 1` は `counts["りんご"] = counts["りんご"] + 1` と同じで、**右側で読もうとした時点で落ちます。**

`get()` を使うか、`if` で分岐してください。

### ループ中に辞書のキーを追加・削除する

```py
scores = {"a": 1, "b": 2}

for key in scores:
    if scores[key] == 1:
        del scores[key]
```

```
RuntimeError: dictionary changed size during iteration
```

リストと違い、辞書は**明確にエラーになります。** 削除したいときは、キーの一覧を先にリストとして取ってから回します。

```py:safe_delete.py
scores = {"a": 1, "b": 2}

for key in list(scores.keys()):
    if scores[key] == 1:
        del scores[key]

print(scores)
```

```
{'b': 2}
```

`list()` で包むことで、辞書とは切り離されたキーの一覧ができます。

### items()を忘れて値が取れない

```py:items_forgot.py
scores = {"さとう": 80}

for name, score in scores:
    print(name, score)
```

```
ValueError: too many values to unpack (expected 2)
```

`items()` を付けないと、取り出されるのは**キーだけ**です。文字列 `"さとう"` を2つの変数にアンパックしようとして失敗しています。

### 辞書の順序に依存したコードを書く

Python 3.7以降、辞書は**挿入した順序を保ちます。** ただし「並べ替えた順」ではありません。

```py:dict_order.py
scores = {"さとう": 80, "たなか": 95}
scores["あおき"] = 70

print(list(scores.keys()))
```

```
['さとう', 'たなか', 'あおき']
```

あとから追加した `あおき` は末尾に来ます。**順序が必要なら明示的に `sorted()` を使ってください。**

### lambdaの意味が分からないまま使う

```py:lambda_explain.py
def get_score(item):
    return item[1]


scores = {"さとう": 80, "たなか": 95}

print(sorted(scores.items(), key=get_score))
print(sorted(scores.items(), key=lambda x: x[1]))
```

```
[('さとう', 80), ('たなか', 95)]
[('さとう', 80), ('たなか', 95)]
```

**`lambda x: x[1]` は、上の `get_score` 関数を1行で書いたもの**です。名前を付けずにその場で作れるので、`key` の指定に向いています。第29回で詳しく扱います。

## まとめ

- 取り出せるのは `keys()` / `values()` / `items()` の3種類
- ループの基本形は **`for key, value in 辞書.items():`**
- 値の集計は `sum(辞書.values())` などで書ける。値の存在確認は `in 辞書.values()`
- **出現回数は `counts[x] = counts.get(x, 0) + 1`。** `collections.Counter` でも書ける
- 値で並べ替えるのは `sorted(辞書.items(), key=lambda x: x[1])`。`x[0]` にすればキー順
- **リストの中に辞書**がJSON・API・CSVの標準形。外でループ、中でキー指定
- ループ中に辞書のキーを増減させると `RuntimeError`。`list(辞書.keys())` を回す

次は、重複を許さない「集合（set）」を扱います。手元では、好きな食べ物のリストを作って出現回数を数え、多い順に並べてみてください。**`counts.get(x, 0) + 1` の1行**は、この先の集計処理でずっと使います。

## 参考・関連

Python公式ドキュメント（辞書のループテクニック）：

https://docs.python.org/ja/3/tutorial/datastructures.html#looping-techniques

動画版（Python入門シリーズ 第21回「辞書の操作とループ」）：

https://youtu.be/[第21回の動画ID]

前の回（第20回「辞書（dict）の基本」）：

https://youtu.be/[第20回の動画ID]

シリーズ再生リスト（Python入門 全50話）：

https://www.youtube.com/playlist?list=PLtlAG5kWrwM6D_veosgb_I6aqy1XZ-zP8
`````

---

## 4. 動画版との対応（内部メモ・記事には載せない）

| 動画の章 | 記事のH2 |
|---|---|
| keys / values / items | keys / values / items |
| items()でループする | for文で辞書を回す（H3で3種類） |
| 出現回数を数える | 出現回数を数える |
| 値で並べ替える | 値で並べ替える |
| リストの中の辞書 | リストの中に辞書を入れる |
| ネストした辞書 | 辞書の中に辞書を入れる |
| まとめ | 値を集計する ＋ まとめ |

記事だけの追加要素：「値を集計する」（`in scores.values()` は第20回の `in` はキーを見るという説明の続きとして必要）と「つまずきポイント」5件。`lambda` は第29回の内容だが、値での並べ替えに不可欠なので、通常の関数と並べて意味を示している。

検証状況：本文中のコード・実行結果・エラーメッセージはすべて Python 3.14.2（macOS）で実行して得た出力を貼っている。
