# Pythonのリスト入門｜append・insert・remove・popの使い分け（投稿前）

作成日：2026-07-30
公開先：Zenn
記事タイプ：動画連動（Python入門シリーズ 第16回「リストの基本」）
元素案：`Python入門_全50回_概要欄_投稿前.md` 第16回

## 未確定の項目（公開時に差し替え）

- `[第15回の動画ID]` / `[第16回の動画ID]`：本文末尾の動画URLと前の回のリンク
- `topics`：`["python", "beginner", "list", "初心者"]` で仮置き。**投稿画面のサジェストで実在と表記を確認する**
- `published`：原稿段階は `false`。公開時に `true`
- スラッグ `python-list-basics`：Zennリポジトリ内で重複していないか確認

## 1. タイトル案

**推奨：** 案1（「Python リスト」の検索を拾いつつ、迷いやすい4メソッドを列挙して記事の中身を示せるため）

| # | タイトル案 | 文字数 | 狙い |
|---|---|---|---|
| 1 | Pythonのリスト入門｜append・insert・remove・popの使い分け | 42 | 検索狙い。メソッド名を並べる |
| 2 | 変数を name1、name2 と作るのをやめる｜Pythonのリスト | 32 | 悩み起点 |
| 3 | IndexError: list index out of range の直し方 | 38 | エラー起点 |
| 4 | removeとpopとdelの違い｜Pythonでリストから要素を消す3つの方法 | 42 | 削除方法の比較を探している人向け |

## 2. メタ情報

- スラッグ：`python-list-basics`（18字・半角英小文字とハイフンのみ）
- ディスクリプション（109字）：Pythonのリストの基本を実行結果つきで整理します。作り方、インデックスでの取り出しと書き換え、append・insert・remove・pop・delによる追加と削除、for文との組み合わせ、IndexErrorの直し方までを扱います。
- トピック：python / beginner / list / 初心者（最大5個、上記の通り要確認）
- 想定読者：変数を1つずつ作っていて、複数データの扱いに困っている人
- 狙う検索語：`Python リスト` / `Python リスト 追加` / `Python リスト 削除` / `Python pop remove 違い` / `IndexError list index out of range`

---

## 3. 本文（Zenn）

以下をそのまま `articles/python-list-basics.md` に貼る。

`````markdown
---
title: "Pythonのリスト入門｜append・insert・remove・popの使い分け"
emoji: "📋"
type: "tech"
topics: ["python", "beginner", "list", "初心者"]
published: false
---

3人分の点数を扱うだけなら、変数を3つ作れば済みます。では30人分は。100人分は。しかも人数が実行するまで分からないとしたら——変数を1つずつ用意する方針は、そこで完全に破綻します。

複数の値をまとめて1つの変数で扱うのがリストです。Pythonでデータを扱う場面の中心にあり、**ここから先はほぼ毎回登場します。**

この記事では、リストの作り方から、取り出し・書き換え・追加・削除、`for` との組み合わせまでを実行結果つきで確認します。読み終わると、「削除は `remove` と `pop` と `del` のどれを使うか」を自分で選べるようになります。

動画版（Python入門シリーズ 第16回）もあります。リンクは記事の最後に置いています。

## 前提

- この記事のコードは **Python 3.14.2** で実行結果を確認しています
- Python 3.8以降であれば同じように動きます
- `for` 文とインデックス（第14回まで）が分かっている前提で進めます

## リストを作る

角カッコで囲み、カンマで区切ります。

```py:list_create.py
fruits = ["りんご", "みかん", "ぶどう"]

print(fruits)
print(type(fruits))
```

```
['りんご', 'みかん', 'ぶどう']
<class 'list'>
```

型は `list` です。表示するとクォート付きで出ますが、これは中身が文字列であることを示しています。

**型が違う値を混ぜても構いません。**

```py:list_mixed.py
mixed = [1, "文字列", 3.14, True]

print(mixed)
```

```
[1, '文字列', 3.14, True]
```

ただし実務では、**同じ種類の値を並べる**のが基本です。混ざっていると、あとで並べ替えや集計ができなくなります。

空のリストも作れます。あとから要素を追加していく場面で使います。

```py:list_empty.py
empty = []

print(empty, len(empty))
```

```
[] 0
```

要素数は `len()` で数えます。

```py:list_len.py
fruits = ["りんご", "みかん", "ぶどう"]

print(len(fruits))
```

```
3
```

## 要素を取り出す・書き換える

第5回の文字列と同じく、**0から数えます。**

```py:list_index.py
fruits = ["りんご", "みかん", "ぶどう"]

print(fruits[0])
print(fruits[-1])
print(fruits[1:3])
```

```
りんご
ぶどう
['みかん', 'ぶどう']
```

- `[0]` が先頭、`[-1]` が末尾
- スライスも使え、**終了位置は含まれません**
- スライスの結果は**リスト**です（1要素でも `['みかん']` のようにリストになります）

文字列と違うのは、**書き換えられる**ことです。

```py:list_assign.py
fruits = ["りんご", "みかん", "ぶどう"]

fruits[1] = "バナナ"
print(fruits)
```

```
['りんご', 'バナナ', 'ぶどう']
```

第5回で `word[0] = "J"` は `TypeError` になりました。**文字列は変更できず（イミュータブル）、リストは変更できる（ミュータブル）**——この違いは第18回のコピーの落とし穴に直結します。

## 要素を追加する

### append：末尾に1つ足す

いちばん使います。

```py:list_append.py
fruits = ["りんご", "みかん"]

fruits.append("ぶどう")
print(fruits)
```

```
['りんご', 'みかん', 'ぶどう']
```

空のリストから育てていくのが定番の使い方です。

```py:list_build.py
scores = []

for i in range(1, 4):
    scores.append(i * 10)

print(scores)
```

```
[10, 20, 30]
```

### insert：位置を指定して足す

```py:list_insert.py
fruits = ["りんご", "みかん", "ぶどう"]

fruits.insert(1, "メロン")
print(fruits)
```

```
['りんご', 'メロン', 'みかん', 'ぶどう']
```

`insert(位置, 値)` で、**指定した位置の手前**に入ります。後ろの要素は1つずつずれます。

要素数が多いと処理に時間がかかるので、**末尾に足すだけなら `append` を使ってください。**

## 要素を削除する

3つの方法があり、使い分けの基準がはっきりしています。

### remove：値を指定して消す

```py:list_remove.py
fruits = ["りんご", "メロン", "ぶどう"]

fruits.remove("メロン")
print(fruits)
```

```
['りんご', 'ぶどう']
```

**何番目かは知らないが、この値を消したい**ときに使います。同じ値が複数あると、**最初の1つだけ**が消えます。

### pop：位置を指定して消し、その値を受け取る

```py:list_pop.py
fruits = ["りんご", "メロン", "ぶどう"]

last = fruits.pop()
print(last, fruits)

second = fruits.pop(0)
print(second, fruits)
```

```
ぶどう ['りんご', 'メロン']
りんご ['メロン']
```

引数を省略すると**末尾**が対象です。`remove` と違い、**消した値が戻り値として返ります。**

「取り出して、使って、リストからは消す」という処理に向いています。

### del：位置を指定して消す（値は受け取らない）

```py:list_del.py
fruits = ["りんご", "メロン", "ぶどう"]

del fruits[0]
print(fruits)
```

```
['メロン', 'ぶどう']
```

`del` はメソッドではなく文です。スライスで範囲削除もできます。

全部消すなら `clear()` です。

```py:list_clear.py
fruits = ["りんご", "メロン"]

fruits.clear()
print(fruits)
```

```
[]
```

### 使い分け

| やりたいこと | 使うもの |
|---|---|
| **値**を指定して消す | `remove(値)` |
| **位置**を指定して消し、値も使う | `pop(位置)` |
| **位置**を指定して消すだけ | `del リスト[位置]` |
| 全部消す | `clear()` |

**「値で消すなら `remove`、位置で消すなら `pop` か `del`」** が第一の分かれ道です。

## for文で全部処理する

リストと `for` の組み合わせが、リストを使う最大の理由です。

```py:list_for.py
scores = [80, 95, 60]

for score in scores:
    print(score)
```

```
80
95
60
```

要素数が3でも300でも、コードは同じです。**変数を1つずつ作っていたら不可能**だったことができます。

番号も欲しいときは第12回の `enumerate()` です。

```py:list_enumerate.py
scores = [80, 95, 60]

for i, score in enumerate(scores, 1):
    print(f"{i}人目：{score}点")
```

```
1人目：80点
2人目：95点
3人目：60点
```

合計は `sum()` で1行です。

```py:list_sum.py
scores = [80, 95, 60]

total = 0
for score in scores:
    total += score

print(total)
print(sum(scores))
```

```
235
235
```

集計系のメソッドは第17回でまとめて扱います。

## リストの中にリストを入れる

第14回で触れた二次元リストです。

```py:list_nested.py
nested = [[1, 2], [3, 4]]

print(nested[0])
print(nested[0][1])
```

```
[1, 2]
2
```

`nested[0]` でリストが取り出され、そこにさらに `[1]` を付けると中の値になります。**カッコを2回付けるだけ**です。

CSVやExcelのような表形式のデータを扱うときの基本形になります。

## つまずきポイント

### IndexError: list index out of range

存在しない位置を指定したときに出ます。**リスト操作でいちばん多いエラー**です。

```py
fruits = ["りんご", "みかん", "ぶどう"]
print(fruits[3])
```

```
IndexError: list index out of range
```

3件のリストで使える番号は `0` `1` `2` です。`len(fruits)` は3ですが、`fruits[3]` は範囲外になります。

第12回のとおり、`for` で回すときに `range(len(fruits) + 1)` と書いてしまう間違いが定番です。

スライスなら範囲外でもエラーになりません。

```py:slice_safe.py
fruits = ["りんご", "みかん", "ぶどう"]

print(fruits[3:10])
```

```
[]
```

### ValueError: list.remove(x): x not in list

`remove` に、リストに無い値を渡したときに出ます。

```py
fruits = ["りんご", "みかん"]
fruits.remove("ぶどう")
```

```
ValueError: list.remove(x): x not in list
```

消す前に存在を確認してください。

```py:remove_safe.py
fruits = ["りんご", "みかん"]

if "ぶどう" in fruits:
    fruits.remove("ぶどう")

print(fruits)
```

```
['りんご', 'みかん']
```

### IndexError: pop from empty list

空のリストに `pop()` を使ったときです。

```py
fruits = []
fruits.pop()
```

```
IndexError: pop from empty list
```

ループで取り出し続けるときは、`while fruits:` のように**中身があるかを条件にする**と安全です（第10回の真偽値判定）。

### append()の結果を代入してしまう

```py:append_none.py
fruits = ["りんご"]

fruits = fruits.append("みかん")
print(fruits)
```

```
None
```

`append()` は**元のリストを直接変更し、何も返しません。** 戻り値を代入すると `None` になり、リストが消えてしまいます。

```py:append_correct.py
fruits = ["りんご"]

fruits.append("みかん")
print(fruits)
```

```
['りんご', 'みかん']
```

第6回の文字列メソッドとは**逆**です。文字列メソッドは新しい値を返すので代入が必要、リストのメソッドは直接変更するので代入は不要——この違いは、リストが変更できる（ミュータブル）ことから来ています。

### ループの中でリストから削除する

第12回でも触れた危険な操作です。

```py:remove_in_loop.py
numbers = [1, 2, 2, 3]

for n in numbers:
    if n == 2:
        numbers.remove(n)

print(numbers)
```

```
[1, 2, 3]
```

`2` が2つあるのに、1つしか消えていません。削除で位置がずれ、次の要素が飛ばされたためです。

新しいリストを作るのが安全です。

```py:remove_safe_loop.py
numbers = [1, 2, 2, 3]

result = []
for n in numbers:
    if n != 2:
        result.append(n)

print(result)
```

```
[1, 3]
```

第23回のリスト内包表記を使うと、これが1行で書けるようになります。

## まとめ

- リストは `[値, 値, ...]`。`len()` で要素数、`[0]` で先頭、`[-1]` で末尾
- 文字列と違い、**リストは要素を書き換えられる**
- 追加は `append()`（末尾）と `insert(位置, 値)`
- 削除は**値なら `remove`、位置なら `pop` か `del`**。`pop` は消した値を返す
- `for` と組み合わせると、要素数に関係なく同じコードで処理できる
- `IndexError` は、使える番号が `0` から `len - 1` までであることを思い出す
- **リストのメソッドは元のリストを変更し、`None` を返す。** 戻り値を代入しない

次は、リストの並べ替えや集計に使うメソッドをまとめて扱います。手元では、点数のリストを作って `append` で追加し、`for` で合計を出してみてください。**`fruits = fruits.append(...)` をわざと書いて `None` になることを確認しておく**と、この先の事故が減ります。

## 参考・関連

Python公式ドキュメント（リスト型）：

https://docs.python.org/ja/3/tutorial/datastructures.html#more-on-lists

動画版（Python入門シリーズ 第16回「リストの基本」）：

https://youtu.be/[第16回の動画ID]

前の回（第15回「【実践】数当てゲームを作る」）：

https://youtu.be/[第15回の動画ID]

シリーズ再生リスト（Python入門 全50話）：

https://www.youtube.com/playlist?list=PLtlAG5kWrwM6D_veosgb_I6aqy1XZ-zP8
`````

---

## 4. 動画版との対応（内部メモ・記事には載せない）

| 動画の章 | 記事のH2 |
|---|---|
| リストを作る | リストを作る |
| 要素を取り出す・書き換える | 要素を取り出す・書き換える |
| 要素を追加する | 要素を追加する（H3で append / insert） |
| 要素を削除する | 要素を削除する（H3で remove / pop / del、最後に使い分け表） |
| for文で全部処理する | for文で全部処理する |
| IndexErrorの話 | つまずきポイントの1件目に移動 |
| まとめ | リストの中にリストを入れる ＋ まとめ |

記事だけの追加要素：削除方法の使い分け表（検索で「remove pop 違い」が多いため）と「つまずきポイント」5件。特に `append()` の戻り値が `None` になる件は、第6回の文字列メソッドと対比させて説明している。

検証状況：本文中のコード・実行結果・エラーメッセージはすべて Python 3.14.2（macOS）で実行して得た出力を貼っている。
