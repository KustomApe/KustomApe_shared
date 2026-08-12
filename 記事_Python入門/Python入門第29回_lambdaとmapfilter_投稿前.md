# Pythonのlambda入門｜`key=lambda x: x[1]` が読めるようになる（投稿前）

作成日：2026-07-30
公開先：Zenn
記事タイプ：動画連動（Python入門シリーズ 第29回「lambdaとsorted・map・filter」）
元素案：`Python入門_全50回_概要欄_投稿前.md` 第29回

## 未確定の項目（公開時に差し替え）

- `[第28回の動画ID]` / `[第29回の動画ID]`：本文末尾の動画URLと前の回のリンク
- `topics`：`["python", "beginner", "初心者"]` で仮置き。**投稿画面のサジェストで実在と表記を確認する**
- `published`：原稿段階は `false`。公開時に `true`
- スラッグ `python-lambda-map-filter`：Zennリポジトリ内で重複していないか確認
- `map` オブジェクトの表示に含まれるメモリアドレスは実行のたびに変わる。**本文では `0x...` に置き換えている**

## 1. タイトル案

**推奨：** 案1（`key=lambda x: x[1]` は「読めない」で検索される定番の形で、記事の到達点が明確なため）

| # | タイトル案 | 文字数 | 狙い |
|---|---|---|---|
| 1 | Pythonのlambda入門｜`key=lambda x: x[1]` が読めるようになる | 39 | 検索狙い＋到達点の提示 |
| 2 | 辞書のリストを複数条件で並べ替える｜Pythonのsortedとkey | 33 | 実用目的から入る |
| 3 | mapとfilterと内包表記、どれを使うか｜Pythonの選び方 | 31 | 使い分け起点 |
| 4 | 関数を引数として渡す、という考え方｜Pythonのlambda | 29 | 概念理解狙い |

## 2. メタ情報

- スラッグ：`python-lambda-map-filter`（24字・半角英小文字とハイフンのみ）
- ディスクリプション（112字）：Pythonのlambda式を、sortedのkey引数を軸に解説します。defとの違い、辞書のリストを特定の項目で並べ替える書き方、複数条件での並べ替え、mapによる変換とfilterによる絞り込み、内包表記との使い分けまでを扱います。
- トピック：python / beginner / 初心者（最大5個、上記の通り要確認）
- 想定読者：`key=lambda x: x[1]` のような書き方が読めない人。複雑な条件で並べ替えたい人
- 狙う検索語：`Python lambda` / `Python sorted key` / `Python 辞書 リスト 並べ替え` / `Python map filter` / `Python ラムダ式`

---

## 3. 本文（Zenn）

以下をそのまま `articles/python-lambda-map-filter.md` に貼る。

`````markdown
---
title: "Pythonのlambda入門｜`key=lambda x: x[1]` が読めるようになる"
emoji: "🪄"
type: "tech"
topics: ["python", "beginner", "初心者"]
published: false
---

他人のコードを読んでいると `sorted(items, key=lambda x: x[1])` のような1行が出てきます。並べ替えているのは分かりますが、`lambda` の部分が何をしているのかは、説明されないと分かりません。

`lambda`（ラムダ式）は、**名前を付けずにその場で作る小さな関数**です。難しい概念ではなく、`def` の短縮形と考えて構いません。

この記事では、`lambda` の書き方を確認したあと、実際に最も使われる `sorted()` の `key` を軸に扱います。`map()` と `filter()`、そして内包表記との使い分けまで進みます。

動画版（Python入門シリーズ 第29回）もあります。リンクは記事の最後に置いています。

## 前提

- この記事のコードは **Python 3.14.2** で実行結果を確認しています
- Python 3.8以降であれば同じように動きます
- 関数（第28回まで）とリスト内包表記（第23回）が分かっている前提で進めます

## lambda式とは

まず `def` で書いた関数です。

```py:def_double.py
def double(x):
    return x * 2


print(double(5))
```

```
10
```

これを `lambda` で書くとこうなります。

```py:lambda_double.py
double = lambda x: x * 2

print(double(5))
```

```
10
```

対応を並べます。

```
def double(x):
    return x * 2

     lambda x: x * 2
       ↑    ↑   ↑
      def  引数  return の中身
```

- `def` と関数名が `lambda` に置き換わる
- コロンの後ろが**`return` される値**（`return` とは書かない）
- **1つの式しか書けない**（`if` 文や `for` 文は書けない）

引数が複数でも書けます。

```py:lambda_multi.py
add = lambda a, b: a + b

print(add(3, 4))
```

```
7
```

定義してすぐ呼ぶこともできます。

```py:lambda_immediate.py
print((lambda x: x * 2)(5))
```

```
10
```

:::message alert
**`double = lambda x: x * 2` のように、`lambda` に名前を付けるのは推奨されません。** それなら `def` で書くべきです（PEP 8でも明記されています）。`lambda` の価値は「**名前を付けずにその場で渡せる**」ことにあります。以降はその使い方を見ていきます。
:::

## sortedのkeyに使う

第17回で `sorted(words, key=len)` という書き方を見ました。`key` には**関数を渡します。**

```py:sort_key_len.py
words = ["banana", "Apple", "cherry"]

print(sorted(words, key=len))
```

```
['Apple', 'banana', 'cherry']
```

`len` に**カッコが付いていない**点に注目してください。`len(words)` なら「実行する」ですが、`len` だけなら「**関数そのものを渡す**」という意味になります。

`sorted()` は受け取った関数を、**各要素に対して1回ずつ呼び出し**、その戻り値を基準に並べ替えます。

既存の関数で足りないときに `lambda` の出番です。

```py:sort_key_lambda.py
words = ["banana", "Apple", "cherry"]

print(sorted(words, key=lambda w: w.lower()))
```

```
['Apple', 'banana', 'cherry']
```

`lambda w: w.lower()` は「渡された `w` を小文字にして返す」関数です。これを基準に並べるので、大文字小文字を区別しない並びになります。

`def` で書いても同じです。

```py:sort_key_def.py
def to_lower(w):
    return w.lower()


words = ["banana", "Apple", "cherry"]

print(sorted(words, key=to_lower))
```

```
['Apple', 'banana', 'cherry']
```

**1回しか使わない、名前を付けるほどでもない関数**なら `lambda`、それ以外は `def` ——これが判断の基準です。

## 辞書のリストを並べ替える

実務でいちばん使う形です。第21回・第24回で出てきた「リストの中の辞書」を並べ替えます。

```py:sort_dict_list.py
users = [
    {"name": "さとう", "age": 28, "score": 80},
    {"name": "たなか", "age": 35, "score": 95},
    {"name": "すずき", "age": 22, "score": 80},
]

by_age = sorted(users, key=lambda u: u["age"])

print([u["name"] for u in by_age])
```

```
['すずき', 'さとう', 'たなか']
```

`lambda u: u["age"]` は「渡された辞書から `age` を取り出す」関数です。**「何を基準に並べるか」をそのまま書けます。**

降順にするなら `reverse=True` です。

```py:sort_dict_desc.py
users = [
    {"name": "さとう", "score": 80},
    {"name": "たなか", "score": 95},
    {"name": "すずき", "score": 80},
]

by_score = sorted(users, key=lambda u: u["score"], reverse=True)

print([u["name"] for u in by_score])
```

```
['たなか', 'さとう', 'すずき']
```

`さとう` と `すずき` は同点ですが、**元の順序が保たれています。** Pythonの並べ替えは安定なので、同じ値の要素は元の順番のままです。

### 複数条件で並べ替える

タプルを返すと、**1つ目で比べ、同じなら2つ目で比べる**という並べ替えになります。

```py:sort_multi_key.py
users = [
    {"name": "さとう", "age": 28, "score": 80},
    {"name": "たなか", "age": 35, "score": 95},
    {"name": "すずき", "age": 22, "score": 80},
]

result = sorted(users, key=lambda u: (-u["score"], u["age"]))

print([u["name"] for u in result])
```

```
['たなか', 'すずき', 'さとう']
```

「点数の高い順、同点なら年齢の低い順」という並びです。

**`-u["score"]` のマイナスに注目してください。** `reverse=True` は全部の条件に効いてしまうので、片方だけ降順にしたいときは**値の符号を反転**させます。この手は数値にしか使えません。

第21回で使った辞書の並べ替えも、同じ形です。

```py:sort_dict_items.py
scores = {"さとう": 80, "たなか": 95}

print(sorted(scores.items(), key=lambda x: x[1], reverse=True))
```

```
[('たなか', 95), ('さとう', 80)]
```

`items()` が返すタプルの1番目（値）を基準にしています。**これで冒頭の `key=lambda x: x[1]` が読めるようになりました。**

## map()で変換する

すべての要素に同じ処理を適用します。

```py:map_basic.py
nums = [1, 2, 3, 4]

print(map(lambda n: n * 2, nums))
print(list(map(lambda n: n * 2, nums)))
```

```
<map object at 0x...>
[2, 4, 6, 8]
```

`map()` は結果を**すぐには作りません**（第23回のジェネレータ式と同じ仕組み）。中身を見るには `list()` で包みます。

既存の関数も渡せます。

```py:map_builtin.py
print(list(map(int, ["1", "2", "3"])))
print(list(map(str, [1, 2, 3])))
```

```
[1, 2, 3]
['1', '2', '3']
```

`map(int, ...)` は、文字列のリストを数値のリストに変換する定番です。第6回の `"-".join(str(n) for n in numbers)` も、`"-".join(map(str, numbers))` と書けます。

複数のリストを同時に処理することもできます。

```py:map_multi.py
print(list(map(lambda a, b: a + b, [1, 2], [10, 20])))
```

```
[11, 22]
```

第17回の `zip()` と似た動きです。

## filter()で絞り込む

条件に合う要素だけを残します。

```py:filter_basic.py
nums = [1, 2, 3, 4]

print(list(filter(lambda n: n % 2 == 0, nums)))
```

```
[2, 4]
```

渡す関数は、**`True` / `False` を返すもの**にします。`True` になった要素だけが残ります。

第1引数に `None` を渡すと、「偽とみなされる値」（第10回）を除去できます。

```py:filter_none.py
print(list(filter(None, [0, 1, "", "a", None])))
```

```
[1, 'a']
```

`0`、空文字列、`None` が消えました。データの掃除に使えます。

## 内包表記との使い分け

`map()` と `filter()` は、**内包表記でも同じことが書けます。**

```py:comprehension_vs.py
nums = [1, 2, 3, 4]

print(list(map(lambda n: n * 2, nums)))
print([n * 2 for n in nums])

print(list(filter(lambda n: n % 2 == 0, nums)))
print([n for n in nums if n % 2 == 0])
```

```
[2, 4, 6, 8]
[2, 4, 6, 8]
[2, 4]
[2, 4]
```

**Pythonでは内包表記のほうが推奨されます。** 理由は次のとおりです。

- `list()` で包む必要がない
- `lambda` を書かなくていいぶん短い
- 変換と絞り込みを1つの式で書ける（`[n * 2 for n in nums if n % 2 == 0]`）

`map()` が有利なのは、**既存の関数をそのまま渡せるとき**です。

```py:map_advantage.py
values = ["1", "2", "3"]

print(list(map(int, values)))
print([int(v) for v in values])
```

```
[1, 2, 3]
[1, 2, 3]
```

`map(int, values)` のほうが短く、意図も明確です。**`lambda` を書く必要があるなら内包表記、既存の関数を渡すだけなら `map`** ——この基準で選んでください。

一方、**`sorted()` の `key` に `lambda` を使うのは、内包表記では代替できません。** ここが `lambda` の主戦場です。

```py:sum_with_map.py
nums = [1, 2, 3, 4]

print(sum(map(lambda n: n ** 2, nums)))
print(sum(n ** 2 for n in nums))
```

```
30
30
```

`sum()` に渡す場合も、ジェネレータ式のほうが読みやすいことが多いです。

## つまずきポイント

### keyに渡すときにカッコを付けてしまう

```py
words = ["banana", "Apple"]

print(sorted(words, key=len()))
```

```
TypeError: len() takes exactly one argument (0 given)
```

`key` に渡すのは**関数そのもの**です。`len` とだけ書きます。`len()` と書くと、その場で実行しようとして失敗します。

`lambda` の場合も同じで、`key=lambda w: w.lower()` は「関数を渡している」形です。`sorted()` が中で呼び出してくれます。

### lambdaに文を書こうとする

```py
f = lambda x: print(x); return x
```

```
SyntaxError: 'return' outside function
```

`lambda` に書けるのは**式1つだけ**です。`return`、`if` 文、`for` 文、複数行は書けません。

条件分岐が必要なら、1行の条件式（第9回）を使います。

```py:lambda_ternary.py
classify = lambda n: "偶数" if n % 2 == 0 else "奇数"

print(classify(4))
```

```
偶数
```

これ以上複雑になるなら、`def` で書いてください。

### mapやfilterの結果をそのまま表示する

```py:map_object.py
nums = [1, 2]

result = map(lambda n: n * 2, nums)
print(result)
```

```
<map object at 0x...>
```

中身が見たいときは `list()` で包みます。第23回のジェネレータと同じで、**1度使うと空になる**点にも注意してください。

```py:map_once.py
nums = [1, 2]

result = map(lambda n: n * 2, nums)

print(list(result))
print(list(result))
```

```
[2, 4]
[]
```

### 並べ替えの基準に文字列を渡してしまう

```py
users = [{"name": "さとう", "age": 28}]

print(sorted(users, key="age"))
```

```
TypeError: 'str' object is not callable
```

`key` は関数を受け取ります。文字列は呼び出せないのでエラーです。`key=lambda u: u["age"]` と書いてください。

`operator.itemgetter` を使う書き方もあります。

```py:itemgetter.py
from operator import itemgetter

users = [
    {"name": "さとう", "age": 28},
    {"name": "たなか", "age": 35},
    {"name": "すずき", "age": 22},
]

print([u["name"] for u in sorted(users, key=itemgetter("age"))])
```

```
['すずき', 'さとう', 'たなか']
```

`lambda` より少し速く、意図も明確です。ただし `import` が必要なので、**まずは `lambda` で書けるようになってから**で構いません。

### lambdaに名前を付けて使う

```py:named_lambda.py
double = lambda x: x * 2

print(double(3))
```

```
6
```

動きますが、**`def` で書くべき場面**です。名前を付けるなら `def` のほうが、エラー時に関数名が表示され、docstring（第31回）も書けます。

### 複数条件の降順でマイナスが使えない

```py
users = [{"name": "さとう", "city": "東京"}]

print(sorted(users, key=lambda u: (-u["city"],)))
```

```
TypeError: bad operand type for unary -: 'str'
```

`-` は数値にしか使えません。文字列を降順にしたい場合は、2回に分けて並べ替えます。

```py:multi_sort_stable.py
users = [
    {"name": "さとう", "city": "東京", "age": 28},
    {"name": "たなか", "city": "大阪", "age": 35},
    {"name": "すずき", "city": "東京", "age": 22},
]

result = sorted(users, key=lambda u: u["age"])
result = sorted(result, key=lambda u: u["city"], reverse=True)

print([(u["city"], u["age"]) for u in result])
```

```
[('東京', 22), ('東京', 28), ('大阪', 35)]
```

**優先度の低い順に並べ替えていく**のがコツです。Pythonの並べ替えは安定なので、前の結果が保たれます。

## まとめ

- `lambda 引数: 式` は、**名前を付けない小さな関数**。`def` の短縮形
- 書けるのは**式1つだけ**。`return` も `if` 文も書けない
- **`lambda` に名前を付けるなら `def` で書く。** 価値は「その場で渡せる」こと
- `sorted(items, key=関数)` は、**各要素に関数を適用した結果**で並べ替える
- 辞書のリストは `key=lambda u: u["項目名"]` で並べ替える
- **複数条件はタプルを返す。** 片方だけ降順なら値にマイナスを付ける（数値のみ）
- `map()` は変換、`filter()` は絞り込み。結果は `list()` で包んで確認する
- **`lambda` を書くなら内包表記、既存の関数を渡すだけなら `map`**
- 並べ替えは安定なので、優先度の低い順に複数回並べ替える手も使える

次は、自分自身を呼び出す「再帰関数」を扱います。手元では、辞書のリストを作って `sorted()` で並べ替えてみてください。**`key=lambda x: x[1]` を自分で書いて動かす**と、他人のコードが読めるようになります。

## 参考・関連

Python公式ドキュメント（ラムダ式）：

https://docs.python.org/ja/3/tutorial/controlflow.html#lambda-expressions

Python公式ドキュメント（ソート HOW TO）：

https://docs.python.org/ja/3/howto/sorting.html

動画版（Python入門シリーズ 第29回「lambdaとsorted・map・filter」）：

https://youtu.be/[第29回の動画ID]

前の回（第28回「変数のスコープ」）：

https://youtu.be/[第28回の動画ID]

シリーズ再生リスト（Python入門 全50話）：

https://www.youtube.com/playlist?list=PLtlAG5kWrwM6D_veosgb_I6aqy1XZ-zP8
`````

---

## 4. 動画版との対応（内部メモ・記事には載せない）

| 動画の章 | 記事のH2 |
|---|---|
| lambda式とは | lambda式とは |
| sortedのkeyに使う | sortedのkeyに使う |
| 辞書のリストを並べ替える | 辞書のリストを並べ替える（H3「複数条件で並べ替える」） |
| map()で変換する | map()で変換する |
| filter()で絞り込む | filter()で絞り込む |
| 内包表記との使い分け | 内包表記との使い分け |
| まとめ | まとめ |

記事だけの追加要素：`operator.itemgetter` の紹介、安定ソートを利用した多段並べ替え、「つまずきポイント」6件。`lambda` に名前を付けない件はPEP 8の指摘なので、本文とつまずきポイントの両方に置いている。

検証状況：本文中のコード・実行結果・エラーメッセージはすべて Python 3.14.2（macOS）で実行して得た出力を貼っている。**`map` オブジェクトの表示に含まれるメモリアドレスのみ `0x...` に置換**している。
