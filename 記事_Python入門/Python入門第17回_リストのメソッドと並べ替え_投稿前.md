# Pythonのsortとsortedの違い｜sort()の結果がNoneになる理由（投稿前）

作成日：2026-07-30
公開先：Zenn
記事タイプ：動画連動（Python入門シリーズ 第17回「リストのメソッドと並べ替え」）
元素案：`Python入門_全50回_概要欄_投稿前.md` 第17回

## 未確定の項目（公開時に差し替え）

- `[第16回の動画ID]` / `[第17回の動画ID]`：本文末尾の動画URLと前の回のリンク
- `topics`：`["python", "beginner", "list", "初心者"]` で仮置き。**投稿画面のサジェストで実在と表記を確認する**
- `published`：原稿段階は `false`。公開時に `true`
- スラッグ `python-list-sort-methods`：Zennリポジトリ内で重複していないか確認

## 1. タイトル案

**推奨：** 案1（`sort` と `sorted` の違いは検索需要が大きく、`None` になる症状で来る読者も同時に拾えるため）

| # | タイトル案 | 文字数 | 狙い |
|---|---|---|---|
| 1 | Pythonのsortとsortedの違い｜sort()の結果がNoneになる理由 | 39 | 検索狙い＋症状の提示 |
| 2 | Pythonのリスト操作まとめ｜並べ替え・集計・検索・結合 | 28 | 一覧を探している人向け |
| 3 | zip()で2つのリストを同時にループする｜Pythonの書き方 | 31 | `zip` 単体の検索を拾う |
| 4 | extendと+は何が違うのか｜Pythonのリスト結合 | 25 | 比較を探している人向け |

## 2. メタ情報

- スラッグ：`python-list-sort-methods`（24字・半角英小文字とハイフンのみ）
- ディスクリプション（111字）：Pythonのリスト操作をまとめます。sortとsortedの違い、reverse=Trueでの降順、keyを使った並べ替え、sum・max・min・countによる集計、indexとinでの検索、extendと+の違い、zipによる同時ループを扱います。
- トピック：python / beginner / list / 初心者（最大5個、上記の通り要確認）
- 想定読者：リストの基本は分かったが、並べ替えや集計の書き方を知りたい人
- 狙う検索語：`Python sort sorted 違い` / `Python リスト 並べ替え` / `Python sort None` / `Python zip` / `Python リスト 結合`

---

## 3. 本文（Zenn）

以下をそのまま `articles/python-list-sort-methods.md` に貼る。

`````markdown
---
title: "Pythonのsortとsortedの違い｜sort()の結果がNoneになる理由"
emoji: "🔤"
type: "tech"
topics: ["python", "beginner", "list", "初心者"]
published: false
---

`sorted_list = scores.sort()` と書いて、中身が `None` になって戸惑う——これはPythonを学ぶ人がほぼ全員通る道です。原因は、`sort()` と `sorted()` の設計の違いにあります。

この記事では、リストを扱うときに毎回登場する操作を一通りまとめます。並べ替え、集計、検索、結合、そして複数のリストを同時に回す `zip()` までです。

読み終わると、「元のリストを変えるのか、新しいリストを作るのか」でメソッドを選べるようになります。

動画版（Python入門シリーズ 第17回）もあります。リンクは記事の最後に置いています。

## 前提

- この記事のコードは **Python 3.14.2** で実行結果を確認しています
- Python 3.8以降であれば同じように動きます
- リストの基本（第16回）が分かっている前提で進めます

## sort()で並べ替える

```py:sort_basic.py
scores = [80, 95, 60, 75]

scores.sort()
print(scores)
```

```
[60, 75, 80, 95]
```

`sort()` は**元のリストそのものを並べ替えます。** 第16回の `append()` と同じで、変更するだけで何も返しません。

文字列も並べ替えられます。

```py:sort_str.py
names = ["さとう", "たなか", "あおき"]

names.sort()
print(names)
```

```
['あおき', 'さとう', 'たなか']
```

## sorted()との違い

`sorted()` は**元のリストを変えず、新しいリストを返します。**

```py:sorted_basic.py
original = [80, 95, 60, 75]

result = sorted(original)

print(result)
print(original)
```

```
[60, 75, 80, 95]
[80, 95, 60, 75]
```

`original` はそのままです。並べ替えた結果は `result` に入っています。

2つの違いをまとめます。

| | 元のリスト | 戻り値 | 書き方 |
|---|---|---|---|
| `sort()` | **変わる** | `None` | `リスト.sort()`（メソッド） |
| `sorted()` | 変わらない | 新しいリスト | `sorted(リスト)`（関数） |

**元の順序を残したいなら `sorted()`、要らないなら `sort()`** です。迷ったら `sorted()` のほうが事故が起きません。

`sorted()` はリスト以外にも使えます。

```py:sorted_other.py
print(sorted("cba"))
print(sorted((3, 1, 2)))
```

```
['a', 'b', 'c']
[1, 2, 3]
```

結果は常に**リスト**で返ります。文字列を渡しても文字列には戻りません。

## 降順に並べ替える

`reverse=True` を渡します。どちらでも使えます。

```py:sort_desc.py
scores = [80, 95, 60, 75]

scores.sort(reverse=True)
print(scores)

print(sorted([80, 95, 60, 75], reverse=True))
```

```
[95, 80, 75, 60]
[95, 80, 75, 60]
```

ランキングを作るときの定番です。

## keyで並べ替えの基準を変える

`key` に関数を渡すと、**何を基準に比べるか**を指定できます。

```py:sort_key.py
words = ["banana", "Apple", "cherry"]

print(sorted(words))
print(sorted(words, key=str.lower))
print(sorted(words, key=len))
```

```
['Apple', 'banana', 'cherry']
['Apple', 'banana', 'cherry']
['Apple', 'banana', 'cherry']
```

この例では結果が同じですが、意味が違います。

- 1つ目：文字コード順。**大文字が小文字より先**になる
- 2つ目：小文字に揃えてから比較（大文字小文字を無視した並び）
- 3つ目：文字数順（`Apple` が5文字、他が6文字）

大文字小文字が混ざったときに差が出ます。

```py:sort_key_diff.py
words = ["banana", "Zebra", "apple"]

print(sorted(words))
print(sorted(words, key=str.lower))
```

```
['Zebra', 'apple', 'banana']
['apple', 'banana', 'Zebra']
```

`key` を指定しないと `Zebra` が先頭に来ます。**大文字は文字コード上、小文字より小さい**からです。人が期待する並びにしたいときは `key=str.lower` を使ってください。

`key` は第21回（辞書の並べ替え）や第29回（`lambda`）でさらに活躍します。

## 合計・最大・最小・個数

```py:aggregate.py
nums = [30, 10, 50, 20, 10]

print(sum(nums))
print(max(nums))
print(min(nums))
print(len(nums))
print(sum(nums) / len(nums))
```

```
120
50
10
5
24.0
```

平均は `sum() / len()` で出せます。**リストが空だと `ZeroDivisionError` になる**ので、件数を確認してから割ってください。

特定の値が何個あるかは `count()` です。

```py:count.py
nums = [30, 10, 50, 20, 10]

print(nums.count(10))
```

```
2
```

## 検索する（index / in）

```py:search.py
nums = [30, 10, 50, 20, 10]

print(nums.index(50))
print(50 in nums)
print(99 in nums)
```

```
2
True
False
```

- `index(値)` … **位置**を返す。同じ値が複数あれば最初の1つ
- `in` … **あるかないか**だけを返す

`index()` は値が無いとエラーになります。

```py
nums = [1, 2, 3]
print(nums.index(99))
```

```
ValueError: list.index(x): x not in list
```

**存在を確認してから位置を取る**のが安全な書き方です。

```py:search_safe.py
nums = [30, 10, 50]

if 50 in nums:
    print(nums.index(50))
```

```
2
```

## リストを結合する

### + は新しいリストを作る

```py:concat_plus.py
a = [1, 2]
b = [3, 4]

print(a + b)
print(a)
```

```
[1, 2, 3, 4]
[1, 2]
```

`a` は変わっていません。**新しいリストが作られます。**

### extend は元のリストに足す

```py:concat_extend.py
a = [1, 2]
b = [3, 4]

a.extend(b)
print(a)
```

```
[1, 2, 3, 4]
```

`a` 自体が伸びました。`sort()` と同じく、**変更するだけで何も返しません。**

### append との違い

ここが混同しやすいところです。

```py:extend_vs_append.py
a = [1, 2]

a.append([3, 4])
print(a)
```

```
[1, 2, [3, 4]]
```

`append()` は**渡されたものを1つの要素として**足します。リストを渡すと、リストが要素として入れ子になります。

**中身を1つずつ足したいなら `extend`、丸ごと1要素として足したいなら `append`** です。

## zipで複数のリストを同時にループする

対応する2つのリストを、番号で結び付けたい場面はよくあります。

```py:zip_basic.py
names = ["さとう", "たなか"]
scores = [80, 95]

for name, score in zip(names, scores):
    print(f"{name}：{score}点")
```

```
さとう：80点
たなか：95点
```

`range(len(names))` を使ってインデックスで取り出すより、はるかに読みやすくなります。

中身を確認するには `list()` で包みます。

```py:zip_list.py
names = ["さとう", "たなか"]
scores = [80, 95]

print(list(zip(names, scores)))
```

```
[('さとう', 80), ('たなか', 95)]
```

丸カッコの組が返っています。これはタプルで、第19回で扱います。

**長さが違う場合は、短いほうに合わせて止まります。**

```py:zip_uneven.py
print(list(zip([1, 2, 3], ["a", "b"])))
```

```
[(1, 'a'), (2, 'b')]
```

エラーにならないので、**データの件数がずれていても気づけません。** 件数が一致しているべき場面では、事前に `len()` で確認してください。

## つまずきポイント

### sort()の結果を代入してNoneになる

この回で最も多い間違いです。

```py:sort_none.py
scores = [80, 95, 60]

scores = scores.sort()
print(scores)
```

```
None
```

`sort()` は元のリストを並べ替えるだけで、何も返しません。代入すると `None` で上書きされ、**リストが失われます。**

正しくは次のどちらかです。

```py:sort_fix.py
scores = [80, 95, 60]
scores.sort()
print(scores)

scores2 = [80, 95, 60]
result = sorted(scores2)
print(result)
```

```
[60, 80, 95]
[60, 80, 95]
```

**「代入するなら `sorted()`、代入しないなら `sort()`」** と覚えてください。`append()` `extend()` `reverse()` も同じ性質です。

### TypeError: '<' not supported between instances of 'str' and 'int'

型が混ざったリストを並べ替えたときに出ます。

```py
print(sorted([1, "a"]))
```

```
TypeError: '<' not supported between instances of 'str' and 'int'
```

数値と文字列は大小を比べられません。**リストには同じ種類の値を入れる**という原則が効いてくる場面です。

数字が文字列で入っている場合は、`key=int` で変換しながら並べ替えられます。

```py:sort_key_int.py
values = ["10", "9", "100"]

print(sorted(values))
print(sorted(values, key=int))
```

```
['10', '100', '9']
['9', '10', '100']
```

文字列のままだと辞書順になり、`"9"` が最後に来ます。第9回で扱った「文字列の比較は辞書順」と同じ話です。

### ValueError: list.index(x): x not in list

`index()` に無い値を渡したときです。前述のとおり、`in` で確認してから使ってください。

### extendに文字列を渡すと1文字ずつ入る

```py:extend_str.py
items = ["a"]

items.extend("bc")
print(items)
```

```
['a', 'b', 'c']
```

`extend()` は「中身を1つずつ足す」ので、文字列を渡すと**1文字ずつ**展開されます。1つの要素として足したいなら `append()` です。

```py:extend_str_fix.py
items = ["a"]

items.append("bc")
print(items)
```

```
['a', 'bc']
```

### 平均を出すときにリストが空

```py
scores = []
print(sum(scores) / len(scores))
```

```
ZeroDivisionError: division by zero
```

`sum([])` は `0` になりますが、`len([])` も `0` なので割り算で落ちます。

```py:average_safe.py
scores = []

if scores:
    print(sum(scores) / len(scores))
else:
    print("データがありません")
```

```
データがありません
```

第10回の「空のリストは偽」を使った書き方です。

## まとめ

- `sort()` は**元のリストを並べ替え、`None` を返す**。代入してはいけない
- `sorted()` は**元を変えず、新しいリストを返す**。迷ったらこちら
- 降順は `reverse=True`。基準を変えるなら `key`（`key=str.lower`、`key=len`、`key=int`）
- 集計は `sum()` `max()` `min()` `len()` `count()`。平均は空リストに注意
- 検索は `in` で存在、`index()` で位置。`index()` は無いとエラー
- 結合は `+`（新しいリスト）と `extend()`（元に足す）。`append()` は丸ごと1要素として足す
- `zip()` で複数のリストを同時に回せる。**長さが違うと短いほうで止まる**

次は、リストのスライスと「コピーしたつもりが元まで変わる」問題を扱います。手元では、点数のリストを `sorted()` で降順に並べてランキング表示してみてください。**`scores = scores.sort()` をわざと実行して `None` を見ておく**と、この先で同じ事故を起こさなくなります。

## 参考・関連

Python公式ドキュメント（ソート HOW TO）：

https://docs.python.org/ja/3/howto/sorting.html

動画版（Python入門シリーズ 第17回「リストのメソッドと並べ替え」）：

https://youtu.be/[第17回の動画ID]

前の回（第16回「リストの基本」）：

https://youtu.be/[第16回の動画ID]

シリーズ再生リスト（Python入門 全50話）：

https://www.youtube.com/playlist?list=PLtlAG5kWrwM6D_veosgb_I6aqy1XZ-zP8
`````

---

## 4. 動画版との対応（内部メモ・記事には載せない）

| 動画の章 | 記事のH2 |
|---|---|
| sortで並べ替える | sort()で並べ替える |
| sortedとの違い | sorted()との違い（比較表付き） |
| 降順に並べ替える | 降順に並べ替える |
| 合計・最大・最小・個数 | 合計・最大・最小・個数 |
| 検索する（index / in） | 検索する（index / in） |
| リストを結合する | リストを結合する（H3で + / extend / append） |
| zipで同時にループする | zipで複数のリストを同時にループする |
| まとめ | keyで並べ替えの基準を変える ＋ まとめ |

記事だけの追加要素：`key` を独立H2に昇格（`key=str.lower` / `key=int` は検索需要があり、第21回・第29回への布石にもなる）と「つまずきポイント」5件。

検証状況：本文中のコード・実行結果・エラーメッセージはすべて Python 3.14.2（macOS）で実行して得た出力を貼っている。
