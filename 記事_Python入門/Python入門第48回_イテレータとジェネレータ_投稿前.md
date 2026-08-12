# Pythonのジェネレータとyield入門｜for文の裏側とメモリ節約の仕組み（投稿前）

作成日：2026-07-30
公開先：Zenn
記事タイプ：動画連動（Python入門シリーズ 第48回「イテレータとジェネレータ」）
元素案：`Python入門_全50回_概要欄_投稿前.md` 第48回

## 未確定の項目（公開時に差し替え）

- `[第47回の動画ID]` / `[第48回の動画ID]`：本文末尾の動画URLと前の回のリンク
- `topics`：`["python", "generator", "iterator", "初心者"]` で仮置き。**投稿画面のサジェストで実在と表記を確認する**
- `published`：原稿段階は `false`。公開時に `true`
- スラッグ `python-iterator-generator-yield`：Zennリポジトリ内で重複していないか確認
- メモリ計測値（16.3 MB / 0.1 MB）は**執筆環境での1回の計測**。マシンとPythonのバージョンで変わるため、本文でその旨を明記済み
- ログ集計の件数（`/page3` が724件など）は `random.seed(0)` で固定した生成スクリプトに依存。**記事にそのスクリプトを載せているので読者は同じ結果を得られる**が、Pythonの乱数実装が変わった場合はずれる可能性がある

## 1. タイトル案

**推奨：** 案1（`yield` とジェネレータはどちらも検索需要が大きく、「for文の裏側」で他記事と差が出るため）

| # | タイトル案 | 文字数 | 狙い |
|---|---|---|---|
| 1 | Pythonのジェネレータとyield入門｜for文の裏側とメモリ節約の仕組み | 36 | 検索狙い＋切り口 |
| 2 | yieldが分からない人へ｜returnとの決定的な違いを実行順序で理解する | 36 | 疑問起点 |
| 3 | 巨大なファイルをメモリを圧迫せずに処理する｜Pythonのジェネレータ | 33 | 課題起点 |
| 4 | イテラブルとイテレータの違い｜Pythonのfor文はどう動いているのか | 34 | 用語の整理起点 |

## 2. メタ情報

- スラッグ：`python-iterator-generator-yield`（31字・半角英小文字とハイフンのみ）
- ディスクリプション（116字）：Pythonのジェネレータと `yield` を、for文が裏側で何をしているかから解説します。イテラブルとイテレータの違い、`return` との決定的な差、ジェネレータ式、巨大ファイルをメモリを圧迫せずに処理する実例を扱います。
- トピック：python / generator / iterator / 初心者（最大5個、上記の通り要確認）
- 想定読者：`yield` を見かけて意味が分からなかった人。大量データでメモリ不足になった人。`for` 文の仕組みを深く知りたい人
- 狙う検索語：`Python yield` / `Python ジェネレータ` / `Python イテレータ` / `Python イテラブル 違い` / `Python メモリ 節約`

---

## 3. 本文（Zenn）

以下をそのまま `articles/python-iterator-generator-yield.md` に貼る。

`````markdown
---
title: "Pythonのジェネレータとyield入門｜for文の裏側とメモリ節約の仕組み"
emoji: "🚰"
type: "tech"
topics: ["python", "generator", "iterator", "初心者"]
published: false
---

`yield` は、Pythonの入門段階で最後に残る壁です。

他人のコードで見かける。`return` に似ている。でも動きが違う。説明を読むと「値を返して、そこで一時停止する」と書いてある。**一時停止という言葉が、関数のイメージと噛み合いません。**

この記事では `yield` の説明から始めません。まず**`for` 文が裏側で何をやっているか**を分解します。そこが分かると `yield` は「その仕組みに乗るための道具」として自然に見えてきます。

最後には、7MBのログファイルを**メモリ使用量を160分の1に抑えて**集計する例まで進みます。ここが `yield` を使う実際の理由です。

動画版（Python入門シリーズ 第48回）もあります。リンクは記事の最後に置いています。

## 前提

- この記事のコードは **Python 3.14.2** で実行結果を確認しています。文法自体は Python 3.8 以降であれば同じように動きます
- 第12回（`for` 文）、第23回（リスト内包表記）、第25回（関数）、第35回（ファイル操作）、第40回（クラス）の内容を前提にしています
- メモリの計測値は執筆環境（macOS）での1回の測定です。環境によって変わります

## for文の裏側を覗く

`for` 文はこう書きます。

```py:basic_for.py
for x in [10, 20, 30]:
    print(x)
```

このとき Python が実際にやっているのは、次の3ステップです。

1. リストに `iter()` を呼んで、**イテレータ**を取り出す
2. イテレータに `next()` を繰り返し呼んで、値を1つずつ受け取る
3. `StopIteration` という例外が出たら、ループを終える

手で再現してみます。

```py:manual_for.py
nums = [10, 20, 30]
it = iter(nums)

print(type(it))
print(next(it))
print(next(it))
print(next(it))

try:
    print(next(it))
except StopIteration:
    print("StopIteration が起きました")
```

```
<class 'list_iterator'>
10
20
30
StopIteration が起きました
```

**`for` 文は、この処理を短く書くための構文でした。** 特別な魔法ではありません。

ここで一番意外なのは3点目です。**ループの終了は例外で伝えられています。** 第33回で学んだ例外処理が、`for` 文の内部で使われているわけです。

`for` 文は `StopIteration` を自動で受け止めてループを抜けます。だから普段この例外を目にしません。

## イテラブルとイテレータ

用語を2つ区別します。ここが曖昧だとエラーメッセージが読めません。

| | 定義 | 持っているメソッド | 例 |
|---|---|---|---|
| **イテラブル**（iterable） | `for` で回せるもの | `__iter__` | リスト、文字列、辞書、集合、range、ファイル |
| **イテレータ**（iterator） | 値を1つずつ出せるもの | `__iter__` と `__next__` | `iter(リスト)` の結果、ジェネレータ |

**「回せる」と「1つずつ出せる」は違う**ということです。リストは回せますが、自分では値を出しません。

```py:iterable_vs_iterator.py
nums = [10, 20, 30]
next(nums)
```

```
TypeError: 'list' object is not an iterator
```

「リストはイテレータではない」と言われています。`iter()` を通せば使えます。

もう1つ重要な違いがあります。

```py:iter_identity.py
nums = [10, 20, 30]
it = iter(nums)

print(iter(nums) is nums)
print(iter(it) is it)
```

```
False
True
```

- リストに `iter()` を呼ぶと**毎回新しいイテレータ**が返る → だから `for` を何度でも回せる
- イテレータに `iter()` を呼ぶと**自分自身**が返る → だから一度使い切ったら終わり

**この違いが、後で出てくる「ジェネレータは1回しか使えない」の正体です。**

### 自作クラスを for で回す

第44回で扱った特殊メソッドを使えば、自作クラスも `for` で回せます。

```py:countdown_class.py
class Countdown:
    def __init__(self, n):
        self.n = n

    def __iter__(self):
        return self

    def __next__(self):
        if self.n <= 0:
            raise StopIteration
        self.n -= 1
        return self.n + 1

for x in Countdown(3):
    print(x, end=" ")
print()
```

```
3 2 1 
```

動きます。ただ、**書く量が多いと感じたはずです。** `__iter__` と `__next__` を用意し、状態を `self.n` で管理し、終わりで例外を投げる。カウントダウンするだけでこの分量です。

これを4行で書けるのが `yield` です。

## yieldでジェネレータを作る

同じものを `yield` で書きます。

```py:countdown_gen.py
def countdown(n):
    while n > 0:
        yield n
        n -= 1

for x in countdown(3):
    print(x, end=" ")
print()
```

```
3 2 1 
```

**クラスが4行の関数になりました。** `__iter__`・`__next__`・`StopIteration`・状態管理を、Pythonが全部やってくれます。

`yield` を含む関数を**ジェネレータ関数**と呼びます。呼び出すと、返ってくるのは値ではありません。

```py:gen_type.py
g = countdown(3)
print(type(g))
print(next(g), next(g), next(g))

try:
    next(g)
except StopIteration:
    print("StopIteration")
```

```
<class 'generator'>
3 2 1
StopIteration
```

**`generator` 型のオブジェクト**が返り、これがイテレータとして機能しています。`next()` で1つずつ取り出せて、尽きたら `StopIteration` になる。手作りしたクラスと同じ振る舞いです。

イテレータなので、イテレータを受け取れる関数にそのまま渡せます。

```py:gen_usage.py
print(list(countdown(5)))
print(sum(countdown(5)))
print(max(countdown(5)))
```

```
[5, 4, 3, 2, 1]
15
5
```

## returnとの違い

ここが核心です。実行の流れを目で追います。

```py:yield_flow.py
def gen():
    print("A")
    yield 1
    print("B")
    yield 2
    print("C")

g = gen()
print("生成しただけ")
print(next(g))
print(next(g))

try:
    next(g)
except StopIteration:
    print("終わり")
```

```
生成しただけ
A
1
B
2
C
終わり
```

順番を確認してください。

- **`gen()` を呼んだ時点では `print("A")` すら実行されていません。** 「生成しただけ」が先に出ています
- 1回目の `next()` で `A` が出て、`yield 1` で**止まります**
- 2回目の `next()` で、**止まった場所の直後から**再開して `B` が出ます
- 3回目の `next()` で `C` まで進み、関数が終わったので `StopIteration` になります

**`yield` は関数を終わらせません。中断します。** 次に呼ばれたら、ローカル変数もその値のまま続きから再開します。

`return` との違いを表にします。

| | `return` | `yield` |
|---|---|---|
| 関数はどうなるか | 終了する | 中断する（また再開できる） |
| 何を返すか | 値そのもの | ジェネレータオブジェクト |
| 何回値を出せるか | 1回 | 何回でも |
| 呼んだ時点で本体は動くか | 動く | **動かない** |
| ローカル変数 | 消える | 保持される |

`return` は2つ書いても2つ目には到達しません。

```py:two_returns.py
def r():
    return 1
    return 2

print(r())
```

```
1
```

`yield` は複数書けます。これが決定的な差です。

### ジェネレータの中の `return`

ジェネレータ関数の中に `return` を書くと、**そこで打ち切る**という意味になります。

```py:gen_return.py
def with_return():
    yield 1
    return "終了"
    yield 2

g = with_return()
print(next(g))

try:
    next(g)
except StopIteration as e:
    print("StopIteration の値:", e.value)
```

```
1
StopIteration の値: 終了
```

`return` の値は `StopIteration` の `value` 属性に入ります。**普通に `for` で回すと捨てられます。** 入門段階では「ジェネレータの `return` は終了の合図」と理解しておけば十分です。

## メモリ使用量を比較する

ここまでは仕組みの話でした。**実際になぜ使うのか**を確認します。

まず数値の二乗を100万個作ります。リストとジェネレータで比べます。

```py:size_compare.py
import sys

lst = [i * i for i in range(1_000_000)]
gen = (i * i for i in range(1_000_000))

print("リスト:", sys.getsizeof(lst), "バイト")
print("ジェネレータ:", sys.getsizeof(gen), "バイト")
```

```
リスト: 8448728 バイト
ジェネレータ: 208 バイト
```

**約8.4MB対208バイト**です。4万倍の差があります。

理由は単純です。リストは100万個の値を**全部メモリに置きます**。ジェネレータは「次にどこから作るか」という情報だけを持ち、**値は要求されたときに1個ずつ計算します**。

合計を出すだけなら、全部を保持する必要はありません。

```py:sum_gen.py
print(sum(i * i for i in range(1_000_000)))
```

```
333332833333500000
```

`sum()` に渡すカッコの中が**ジェネレータ式**です。リスト内包表記の角カッコを丸カッコに変えただけです。

### ファイルを1行ずつ処理する

実務で効くのはファイル処理です。まず検証用のログファイルを作ります。

```py:make_log.py
import random

random.seed(0)

with open("access.log", "w", encoding="utf-8") as f:
    for i in range(200_000):
        code = random.choice([200, 200, 200, 200, 404, 500])
        f.write(f"2026-07-30 10:00:00 GET /page{i % 50} {code}\n")
```

20万行、約7MBのファイルができます。`random.seed(0)` を入れているので、**実行するたびに同じ内容**になります（この記事の集計結果と一致します）。

このファイルから「ステータス500の行数」を数えます。2つの方法で書いて、メモリを測ります。

```py:mem_compare.py
import tracemalloc


def count_500_list(path):
    with open(path, encoding="utf-8") as f:
        lines = f.readlines()
    return sum(1 for line in lines if line.endswith("500\n"))


def count_500_gen(path):
    with open(path, encoding="utf-8") as f:
        return sum(1 for line in f if line.endswith("500\n"))


for name, func in [("readlines", count_500_list), ("ジェネレータ", count_500_gen)]:
    tracemalloc.start()
    result = func("access.log")
    current, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    print(f"{name}: 結果={result} ピークメモリ={peak / 1024 / 1024:.1f} MB")
```

```
readlines: 結果=33137 ピークメモリ=16.3 MB
ジェネレータ: 結果=33137 ピークメモリ=0.1 MB
```

（数値は執筆環境での1回の計測です。マシンやPythonのバージョンで変わります）

**結果は同じで、メモリは160分の1です。**

差の理由は `readlines()` です。これは全行をリストにしてメモリに載せます。一方 `for line in f:` は**ファイルオブジェクト自身がイテレータ**なので、1行ずつ読んでは捨てます。

`tracemalloc` は標準ライブラリで、メモリ使用量を測れます（第39回）。

:::message
7MBなら `readlines()` でも問題ありません。しかし**7GBのファイル**になると、`readlines()` は物理メモリを超えて落ちます。ジェネレータ側は7GBでも0.1MBのままです。

**ファイルを扱うときは、素直に `for line in f:` と書いてください。** これだけで大きなファイルに耐えるコードになります。第35回で `readlines()` より `for line in f:` を推した理由がここです。
:::

## ジェネレータ式

丸カッコで書く形をもう少し整理します。第23回のリスト内包表記との対比です。

```py:comprehension_compare.py
squares_list = [i * i for i in range(5)]
squares_gen = (i * i for i in range(5))

print(squares_list)
print(squares_gen)
print(sum(squares_gen))
print(sum(squares_gen))
```

```
[0, 1, 4, 9, 16]
<generator object <genexpr> at 0x...>
30
0
```

（`0x...` の部分は実行ごとに変わるアドレスなので省略して表記しています）

最後の行に注目してください。**2回目の `sum()` が 0 になっています。**

ジェネレータは**1回しか使えません**。1回目で全部取り出したので、2回目は空です。冒頭で確認した「イテレータに `iter()` を呼ぶと自分自身が返る」という性質の結果です。

```py:one_shot.py
g = (i for i in range(3))
print(list(g))
print(list(g))
```

```
[0, 1, 2]
[]
```

**エラーになりません。空の結果が返ります。** これが厄介な点です。「なぜか2回目のループが動かない」というバグの原因になります。

2回使いたいなら、リストにしてから使います。

### 使い分けの基準

| 状況 | 使うもの |
|---|---|
| 1回だけ回す | ジェネレータ式 |
| 何度も使う／`len()` が必要／添字で取る | リスト内包表記 |
| データが巨大、または無限 | ジェネレータ式（必須） |
| 要素数が数十〜数百程度 | どちらでもよい（リストが読みやすい） |

**関数の引数として1回渡すだけなら、カッコを省略できます。**

```py:no_extra_paren.py
print(sum(i * i for i in range(10)))
print(max(len(w) for w in ["python", "yield", "generator"]))
print(any(n < 0 for n in [3, -1, 5]))
```

```
285
9
True
```

`sum([i * i for ...])` と書いてもよいのですが、**角カッコを外すとリストを作る手間が消えます。** 特に `any()` と `all()` は、条件を満たした時点で打ち切るので効率が良くなります。

### 無限に続くジェネレータ

ジェネレータは終わらなくても構いません。**リストでは絶対にできないこと**です。

```py:infinite.py
def infinite():
    n = 1
    while True:
        yield n
        n += 1

for x in infinite():
    if x > 5:
        break
    print(x, end=" ")
print()
```

```
1 2 3 4 5 
```

`while True` の中に `yield` があるので、要求されるたびに次の値を作り続けます。`break` するまで止まりません。

`itertools.islice()` を使えば、必要な個数だけ取り出せます。

```py:islice.py
import itertools

def infinite():
    n = 1
    while True:
        yield n
        n += 1

print(list(itertools.islice(infinite(), 5)))
```

```
[1, 2, 3, 4, 5]
```

:::message alert
無限ジェネレータを `list()` に渡すと**プログラムが止まりません。** メモリを食い尽くすまで動き続けます。

```py:danger.py
# これは実行しないでください
print(list(infinite()))
```

止めるには `Ctrl+C` を押します。無限ジェネレータには必ず `break` か `islice()` を組み合わせてください。
:::

### ジェネレータをつなげる

ジェネレータの実用的な使い方は、**小さいものを連結する**ことです。

```py:pipeline.py
import collections


def read_lines(path):
    with open(path, encoding="utf-8") as f:
        for line in f:
            yield line.rstrip("\n")


def only_500(lines):
    for line in lines:
        if line.endswith("500"):
            yield line


def take_path(lines):
    for line in lines:
        yield line.split(" ")[3]


counter = collections.Counter(take_path(only_500(read_lines("access.log"))))
print(counter.most_common(3))
```

```
[('/page3', 724), ('/page13', 723), ('/page18', 718)]
```

**3つの関数を通していますが、中間のリストは1つも作られていません。** 1行がパイプラインを流れて、`Counter` に到達します。20万行のファイルでも、メモリに乗るのは1行分だけです。

工場のベルトコンベアと同じ構造です。「読む」「絞る」「抜き出す」を別々の関数に分けたまま、メモリを使わずにつなげられます。

`collections.Counter` は第39回で扱ったものです。

### `yield from` で別のジェネレータに委譲する

複数のイテラブルをまとめて流すときに使います。

```py:yield_from.py
def gen():
    yield from [1, 2]
    yield from "ab"

print(list(gen()))
```

```
[1, 2, 'a', 'b']
```

`yield from x` は「`x` の中身を1つずつ `yield` する」という意味です。`for` で回して `yield` するのと同じですが、短く書けます。

## つまずきポイント

### TypeError: 'list' object is not an iterator

`next()` にリストを渡した場合です。

```
TypeError: 'list' object is not an iterator
```

リストはイテラブルですがイテレータではありません。`next(iter(nums))` とするか、`for` で回します。

### TypeError: object of type 'generator' has no len()

ジェネレータに `len()` は使えません。

```py:err_len.py
def gen():
    yield 1
    yield 2

print(len(gen()))
```

```
TypeError: object of type 'generator' has no len()
```

**長さを知るには最後まで数える必要があり、それはジェネレータの目的に反します。** どうしても必要なら `len(list(gen()))` としますが、その時点でメモリ節約の利点は消えます。

「個数だけ知りたい」なら `sum(1 for _ in gen())` と書けます。これならメモリを使いません。

### TypeError: 'generator' object is not subscriptable

添字でのアクセスもできません。

```py:err_index.py
g = gen()
print(g[0])
```

```
TypeError: 'generator' object is not subscriptable
```

前から順に取り出すことしかできないからです。`next(g)` で先頭を取るか、`itertools.islice()` を使います。

### 2回目のループが空になる

**最も多い事故です。** エラーにならないので気付きにくいです。

```py:err_twice.py
g = (i for i in range(3))
print(sum(g))
print(sum(g))
```

```
3
0
```

1回目で使い切っています。2回以上使うなら、最初からリストにしてください。

**「一度しか回せないなら関数にしておく」**という対処もあります。`def make_gen(): return (i for i in range(3))` としておけば、必要なたびに新しく作れます。

### `yield` を書いたのに何も実行されない

```py:err_not_called.py
def gen():
    print("処理を開始します")
    yield 1

gen()
```

何も表示されません。**ジェネレータ関数は呼んだだけでは本体が動きません。** `next()` を呼ぶか、`for` で回すか、`list()` に渡した時点で初めて動きます。

「ファイルに書き込むジェネレータを作ったのに書かれていない」というトラブルの原因はこれです。

### `return` と `yield` を混同する

`return` を書いたところで関数は終わります。

```py:err_return_in_loop.py
def wrong(n):
    for i in range(n):
        return i          # ← 1つ返して終わってしまう

def right(n):
    for i in range(n):
        yield i

print(wrong(3))
print(list(right(3)))
```

```
0
[0, 1, 2]
```

「1個だけ返ってくる」という症状なら、`yield` にすべきところを `return` にしていないか確認してください。

### `with` の中で `yield` したときのファイルの閉じ方

これは知っておく価値があります。

```py:with_yield.py
def read_lines(path):
    with open(path, encoding="utf-8") as f:
        for line in f:
            yield line
```

この書き方は正しいのですが、**ジェネレータを最後まで回さないとファイルが閉じられません。** 途中で `break` して放置すると、ガベージコレクションが走るまで開いたままです。

短いスクリプトなら問題になりません。長く動くプログラムでは、`for` を最後まで回すか、明示的に `g.close()` を呼びます。

### 無限ループでプログラムが止まらない

無限ジェネレータを `list()`・`sum()`・`sorted()` に渡した場合です。`Ctrl+C` で止めてください。

**無限ジェネレータには必ず `break` か `itertools.islice()` を組み合わせる**というルールで防げます。

## まとめ

- `for` 文は内部で `iter()` → `next()` の繰り返し → `StopIteration` で終了、という3ステップを実行している
- **イテラブル**は `for` で回せるもの（`__iter__` を持つ）、**イテレータ**は値を1つずつ出せるもの（`__next__` も持つ）
- リストに `iter()` を呼ぶと毎回新しいイテレータが返るので何度でも回せる。イテレータは自分自身を返すので**一度使い切ったら終わり**
- `yield` を含む関数がジェネレータ関数。呼ぶとジェネレータオブジェクトが返る
- `yield` は関数を**終わらせず中断する**。次に呼ばれたら、ローカル変数を保ったまま続きから再開する
- **呼んだ時点では本体が1行も動かない。** `next()` や `for` で初めて動き出す
- リスト内包表記の角カッコを丸カッコにするとジェネレータ式になる。関数の引数に直接渡すならカッコを省略できる
- 100万要素でリスト約8.4MB対ジェネレータ208バイト。**値を保持しないから小さい**
- ファイルは `readlines()` ではなく `for line in f:` で回す。20万行の集計でメモリ16.3MB対0.1MB（執筆環境での計測）
- ジェネレータは**1回しか使えない**。2回目は空になるがエラーは出ない。2回使うならリストにする
- `len()` と添字アクセスはできない。個数だけ欲しいなら `sum(1 for _ in gen())`
- 無限に続くジェネレータが書ける。`break` か `itertools.islice()` と必ず組み合わせる
- 小さいジェネレータを連結すると、中間のリストを作らずにデータを流せる

次回は「デバッグの技術」です。`print` を撒く方法を卒業して、デバッガとログで原因を追い詰める手順に入ります。**バグを自力で特定できるようになると、学習速度が変わります。**

手元では、`make_log.py` で作ったログから「ステータスごとの件数」を集計してみてください。ジェネレータを連結する形で書き、`collections.Counter` に渡す形です。中間のリストを1つも作らずに書けるかを意識すると、この回の内容が身に付きます。

## 参考・関連

Python公式ドキュメント（ジェネレータ）：

https://docs.python.org/ja/3/tutorial/classes.html#generators

Python公式ドキュメント（yield 式）：

https://docs.python.org/ja/3/reference/expressions.html#yieldexpr

Python公式ドキュメント（itertools）：

https://docs.python.org/ja/3/library/itertools.html

動画版（Python入門シリーズ 第48回「イテレータとジェネレータ」）：

https://youtu.be/[第48回の動画ID]

前の回（第47回「仮想環境とpip・外部ライブラリ」）：

https://youtu.be/[第47回の動画ID]

シリーズ再生リスト（Python入門 全50話）：

https://www.youtube.com/playlist?list=PLtlAG5kWrwM6D_veosgb_I6aqy1XZ-zP8
`````

---

## 4. 動画版との対応（内部メモ・記事には載せない）

| 動画の章 | 記事のH2 |
|---|---|
| for文の裏側を覗く | for文の裏側を覗く（`iter`/`next`/`StopIteration` を手で再現） |
| イテラブルとイテレータ | イテラブルとイテレータ（H3で自作クラス版のカウントダウン） |
| yieldでジェネレータを作る | yieldでジェネレータを作る（クラス版4行→関数4行の対比） |
| returnとの違い | returnとの違い（実行順序の実演＋比較表、H3でジェネレータ内の `return`） |
| メモリ使用量を比較する | メモリ使用量を比較する（H3でファイル処理・`tracemalloc`） |
| ジェネレータ式 | ジェネレータ式（H3で使い分け／カッコ省略／無限／連結／`yield from`） |
| まとめ | つまずきポイント ＋ まとめ |

記事だけの追加要素：`iter(nums) is nums` と `iter(it) is it` の比較（「1回しか使えない」理由の証明）、自作イテレータクラスを先に見せてから `yield` に移る構成（`yield` の価値が量で分かる）、`tracemalloc` による実測、`random.seed(0)` で再現可能なログ生成スクリプト、ジェネレータのパイプライン（3関数連結＋`Counter`）、`with` の中で `yield` したときのファイルクローズの注意、「つまずきポイント」8件。

第35回で `for line in f:` を推した理由が今回明かされる、という縦の接続を本文中で明示している。

検証状況：本文中のコード・実行結果・エラーメッセージはすべて Python 3.14.2（macOS）で実行して得た出力を貼っている。
- メモリ計測値（8448728バイト／208バイト／16.3MB／0.1MB）は執筆環境での実測。本文で環境依存である旨を明記
- ログ集計結果（`/page3` 724件など、500の件数33137）は `random.seed(0)` 固定の生成スクリプトで再現可能。記事にそのスクリプトを載せている
- ジェネレータオブジェクトの表示に含まれるアドレスのみ `0x...` と表記し、その旨を本文に明記
- `danger.py`（無限ジェネレータの `list()`）は実行していない。本文でも「実行しないでください」と明記している
