# Pythonの*argsと**kwargs｜受け取る側と渡す側で意味が変わる（投稿前）

作成日：2026-07-30
公開先：Zenn
記事タイプ：動画連動（Python入門シリーズ 第27回「可変長引数（*args・**kwargs）」）
元素案：`Python入門_全50回_概要欄_投稿前.md` 第27回

## 未確定の項目（公開時に差し替え）

- `[第26回の動画ID]` / `[第27回の動画ID]`：本文末尾の動画URLと前の回のリンク
- `topics`：`["python", "beginner", "初心者"]` で仮置き。**投稿画面のサジェストで実在と表記を確認する**
- `published`：原稿段階は `false`。公開時に `true`
- スラッグ `python-args-kwargs`：Zennリポジトリ内で重複していないか確認

## 1. タイトル案

**推奨：** 案1（`*args` `**kwargs` の検索を拾いつつ、理解の鍵である「受け取る側と渡す側」を提示できるため）

| # | タイトル案 | 文字数 | 狙い |
|---|---|---|---|
| 1 | Pythonの*argsと**kwargs｜受け取る側と渡す側で意味が変わる | 34 | 検索狙い＋理解の鍵 |
| 2 | `*` と `**` は何をしているのか｜Pythonのアンパックまとめ | 33 | 記号の意味に絞る |
| 3 | print()に何個でも値を渡せる理由｜Pythonの可変長引数 | 30 | 身近な例から入る |
| 4 | ライブラリのコードの**kwargsが読めるようになる｜Python入門 | 34 | 目的起点 |

## 2. メタ情報

- スラッグ：`python-args-kwargs`（18字・半角英小文字とハイフンのみ）
- ディスクリプション（111字）：Pythonの`*args`と`**kwargs`を実行結果つきで解説します。任意の個数の引数をタプル・辞書として受け取る仕組み、渡す側での`*`と`**`によるアンパック、通常の引数と組み合わせるときの順番のルールまでを扱います。
- トピック：python / beginner / 初心者（最大5個、上記の通り要確認）
- 想定読者：他人のコードの `*args` `**kwargs` が読めない人。ライブラリのソースを読みたい人
- 狙う検索語：`Python args kwargs` / `Python 可変長引数` / `Python アスタリスク 引数` / `Python 辞書 展開 引数` / `Python ** 意味`

---

## 3. 本文（Zenn）

以下をそのまま `articles/python-args-kwargs.md` に貼る。

`````markdown
---
title: "Pythonの*argsと**kwargs｜受け取る側と渡す側で意味が変わる"
emoji: "✳️"
type: "tech"
topics: ["python", "beginner", "初心者"]
published: false
---

ライブラリのソースを開くと、`def something(*args, **kwargs):` という定義がよく出てきます。何かを受け取っているのは分かるものの、具体的に何が入るのかは想像しにくい書き方です。

この記事では、`*args` と `**kwargs` を実際に動かして中身を確認します。理解の鍵は、**`*` が「受け取る側」と「渡す側」で逆の働きをする**ことです。ここを押さえると、一気に読めるようになります。

`print()` に値を何個でも渡せる理由も、この仕組みです。

動画版（Python入門シリーズ 第27回）もあります。リンクは記事の最後に置いています。

## 前提

- この記事のコードは **Python 3.14.2** で実行結果を確認しています
- Python 3.8以降であれば同じように動きます
- 関数の引数（第26回まで）とタプル・辞書が分かっている前提で進めます

## 引数の数が決まらない場面

合計を求める関数を作るとします。

```py:fixed_args.py
def total(a, b, c):
    return a + b + c


print(total(1, 2, 3))
```

```
6
```

引数が4つのときは使えません。かといって `total(a, b, c, d, e, f)` と大量に用意し、全部にデフォルト値を付けるのは現実的ではありません。

`print()` を思い出してください。

```py:print_variadic.py
print("a")
print("a", "b")
print("a", "b", "c", "d")
```

```
a
a b
a b c d
```

**個数の制限がありません。** これを自分の関数でもできるようにするのが可変長引数です。

## *args で任意の個数を受け取る

引数名の前に `*` を付けます。

```py:args_basic.py
def total(*args):
    print(args)
    print(type(args))
    return sum(args)


print(total(1, 2, 3))
```

```
(1, 2, 3)
<class 'tuple'>
6
```

渡された値が**タプルにまとめられて**入ります。

```py:args_tuple.py
def total(*args):
    print(args, type(args))
    return sum(args)


print(total(1, 2, 3, 4, 5))
print(total())
```

```
(1, 2, 3, 4, 5) <class 'tuple'>
15
() <class 'tuple'>
0
```

引数を1つも渡さなければ、**空のタプル**になります。エラーにはなりません。

タプルなので、`for` で回すこともインデックスで取り出すこともできます。

```py:args_loop.py
def show_all(*args):
    for i, value in enumerate(args, 1):
        print(f"{i}番目：{value}")


show_all("a", "b", "c")
```

```
1番目：a
2番目：b
3番目：c
```

:::message
`args` という名前は**慣習であって、決まりではありません。** `*numbers` でも `*values` でも動きます。ただし、他の人が読むことを考えると `args` に揃えておくのが無難です。**意味を持っているのは `*` のほう**です。
:::

## **kwargs でキーワード引数を受け取る

`**` を付けると、**キーワード引数を辞書として**受け取ります。

```py:kwargs_basic.py
def show(**kwargs):
    print(kwargs, type(kwargs))
    for key, value in kwargs.items():
        print(f"{key} = {value}")


show(name="さとう", age=28)
```

```
{'name': 'さとう', 'age': 28} <class 'dict'>
name = さとう
age = 28
```

**引数名がキー、値が値**になった辞書です。第21回で扱った `items()` でループできます。

何も渡さなければ空の辞書です。

```py:kwargs_empty.py
def show(**kwargs):
    print(kwargs)


show()
```

```
{}
```

2つを並べると、対応が見えます。

| 記法 | 受け取るもの | 型 |
|---|---|---|
| `*args` | 位置引数（名前なし） | **タプル** |
| `**kwargs` | キーワード引数（名前あり） | **辞書** |

`*` が1つならタプル、2つなら辞書——**アスタリスクの数と型を結び付けて覚えてください。**

## 渡す側でのアンパック

ここが理解の分かれ目です。**同じ `*` を呼び出し側に書くと、逆の働きになります。**

```py:unpack_call.py
def total(*args):
    return sum(args)


nums = [1, 2, 3]

print(total(nums))
```

```
TypeError: unsupported operand type(s) for +: 'int' and 'list'
```

リストを1つの値として渡してしまったので、`args` は `([1, 2, 3],)` になり、合計できません。

`*` を付けて渡すと、**中身がバラされて**渡ります。

```py:unpack_call_fix.py
def total(*args):
    print(args)
    return sum(args)


nums = [1, 2, 3]

print(total(*nums))
```

```
(1, 2, 3)
6
```

`total(*nums)` は `total(1, 2, 3)` と書いたのと同じです。

辞書は `**` でバラします。

```py:unpack_dict.py
def introduce(name, age):
    print(f"{name}さん {age}歳")


data = {"name": "すずき", "age": 40}

introduce(**data)
```

```
すずきさん 40歳
```

`introduce(**data)` は `introduce(name="すずき", age=40)` と同じです。**辞書のキーが引数名になる**ので、キー名が一致している必要があります。

タプルやリストは `*` です。

```py:unpack_tuple_call.py
def introduce(name, age):
    print(f"{name}さん {age}歳")


args = ("あおき", 22)

introduce(*args)
```

```
あおきさん 22歳
```

**まとめると、こうなります。**

| 書く場所 | `*` の働き |
|---|---|
| **定義側**（`def f(*args)`） | バラバラの引数を**まとめる** |
| **呼び出し側**（`f(*nums)`） | まとまったものを**バラす** |

「集める」と「配る」で逆向きです。同じ記号なので混乱しますが、**どちらに書いてあるか**で判断できます。

## 引数を組み合わせる順番

すべてを1つの関数で使うこともできます。**順番が決まっています。**

```
def f(通常引数, デフォルト引数, *args, キーワード専用引数, **kwargs):
```

```py:combined.py
def mixed(a, b=2, *args, **kwargs):
    print(a, b, args, kwargs)


mixed(1)
mixed(1, 20)
mixed(1, 20, 30, 40)
mixed(1, 20, 30, x=1, y=2)
```

```
1 2 () {}
1 20 () {}
1 20 (30, 40) {}
1 20 (30,) {'x': 1, 'y': 2}
```

読み取れることを整理します。

- `a` は必須。`b` は省略可能
- 3つ目以降の位置引数は、すべて `args` に入る
- 名前付きで渡したものは `kwargs` に入る

実用的な形も見ておきます。

```py:log_function.py
def log(message, *tags, level="INFO"):
    print(f"[{level}] {message} {tags}")


log("開始")
log("開始", "db", "api")
log("開始", "db", level="ERROR")
```

```
[INFO] 開始 ()
[INFO] 開始 ('db', 'api')
[ERROR] 開始 ('db',)
```

**`*tags` より後ろに書いた `level` は、キーワードでしか渡せません。** 第26回で `*` を単独で書いたときと同じ効果です。位置引数はすべて `tags` に吸い込まれるので、`level` を位置で指定する余地がなくなるためです。

## `*` と `**` は関数以外でも使える

同じ記法が、リストや辞書の組み立てにも使えます。

```py:unpack_general.py
print(*[1, 2, 3], sep="-")

first, *rest = [1, 2, 3, 4]
print(first, rest)

combined = [*[1, 2], *[3, 4]]
print(combined)

merged = {**{"a": 1}, **{"b": 2}}
print(merged)
```

```
1-2-3
1 [2, 3, 4]
[1, 2, 3, 4]
{'a': 1, 'b': 2}
```

- `print(*リスト)` … リストの中身を個別の引数として渡す
- `first, *rest = ...` … 第19回で扱ったアンパック
- `[*a, *b]` … リストの結合（`a + b` と同じ）
- `{**a, **b}` … 辞書の結合。**同じキーは後ろが優先**

辞書の結合は、既定値を上書きする書き方として便利です。

```py:dict_merge_default.py
defaults = {"color": "black", "size": "M"}
options = {"size": "L"}

print({**defaults, **options})
```

```
{'color': 'black', 'size': 'L'}
```

## つまずきポイント

### リストをそのまま渡してしまう

```py
def total(*args):
    return sum(args)


print(total([1, 2, 3]))
```

```
TypeError: unsupported operand type(s) for +: 'int' and 'list'
```

`args` が `([1, 2, 3],)` という「リストが1つ入ったタプル」になっています。`total(*[1, 2, 3])` と `*` を付けて渡してください。

逆に、**リストを受け取る関数に `*` を付けて渡す**のも間違いです。

```py
def show(items):
    print(items)


show(*[1, 2, 3])
```

```
TypeError: show() takes 1 positional argument but 3 were given
```

**定義側が `*args` かどうか**を確認してから決めてください。

### **kwargs に位置引数を渡す

```py
def f(**kwargs):
    pass


f(1)
```

```
TypeError: f() takes 0 positional arguments but 1 was given
```

`**kwargs` が受け取れるのは**名前付きの引数だけ**です。位置引数も受け取りたいなら `*args` を併記します。

### *args のあとの引数を位置で渡せない

```py
def f(*args, a):
    pass


f(1, 2)
```

```
TypeError: f() missing 1 required keyword-only argument: 'a'
```

`keyword-only argument`（キーワード専用引数）という表現が出ています。`f(1, 2, a=3)` のように名前で渡してください。

### 辞書のキーが引数名と一致していない

```py
def introduce(name, age):
    pass


data = {"name": "さとう", "years": 28}

introduce(**data)
```

```
TypeError: introduce() got an unexpected keyword argument 'years'
```

`**` で展開する場合、**辞書のキーがそのまま引数名**になります。キー名を合わせるか、必要な項目だけ取り出して渡してください。

### `*` を付ける場所を間違える

```py:star_position.py
def show(*args):
    print(args)


show(*"abc")
```

```
('a', 'b', 'c')
```

文字列も「中身をバラせるもの」なので、`*` を付けると1文字ずつに分かれます。**意図しない展開**が起きることがあるので、何を渡しているか確認してください。

### 何でも `*args, **kwargs` にしてしまう

```py:too_generic.py
def create_user(*args, **kwargs):
    return kwargs


print(create_user(name="さとう", age=28))
```

```
{'name': 'さとう', 'age': 28}
```

動きますが、**何を渡せばいいのかが定義から読み取れません。** エディタの補完も効かず、引数名を間違えてもエラーになりません。

`*args` / `**kwargs` は、**本当に個数が決まらないとき**と、**受け取った引数をそのまま別の関数に渡すとき**（デコレータやラッパー関数）に使ってください。通常の関数は、引数名を明示するほうが良い設計です。

## まとめ

- `*args` は位置引数を**タプル**として、`**kwargs` はキーワード引数を**辞書**として受け取る
- **アスタリスク1つ＝タプル、2つ＝辞書**
- `args` / `kwargs` は慣習名。意味を持っているのは `*` のほう
- **呼び出し側に `*` を書くと、逆に中身をバラす**（`total(*nums)` は `total(1, 2, 3)` と同じ）
- 順番は `通常 → デフォルト → *args → キーワード専用 → **kwargs`
- `*args` より後ろの引数は、**キーワードでしか渡せない**
- `[*a, *b]` でリスト結合、`{**a, **b}` で辞書結合（**同じキーは後ろが優先**）
- 何でも `*args, **kwargs` にすると、引数の意味が読めなくなる

次は、関数の中と外で変数がどう見えるかという「スコープ」を扱います。手元では、`def total(*args)` を作って、リストを `*` 付きと無しで渡し、`args` の中身がどう変わるかを `print()` で確認してみてください。**受け取る側と渡す側で `*` の働きが逆**という一点が、この回の核心です。

## 参考・関連

Python公式ドキュメント（任意引数リスト・引数リストのアンパック）：

https://docs.python.org/ja/3/tutorial/controlflow.html#arbitrary-argument-lists

動画版（Python入門シリーズ 第27回「可変長引数（*args・**kwargs）」）：

https://youtu.be/[第27回の動画ID]

前の回（第26回「デフォルト引数とキーワード引数」）：

https://youtu.be/[第26回の動画ID]

シリーズ再生リスト（Python入門 全50話）：

https://www.youtube.com/playlist?list=PLtlAG5kWrwM6D_veosgb_I6aqy1XZ-zP8
`````

---

## 4. 動画版との対応（内部メモ・記事には載せない）

| 動画の章 | 記事のH2 |
|---|---|
| 引数の数が決まらない場面 | 引数の数が決まらない場面 |
| *args を使う | *args で任意の個数を受け取る |
| **kwargs を使う | **kwargs でキーワード引数を受け取る |
| 渡す側でのアンパック | 渡す側でのアンパック（定義側／呼び出し側の対比表） |
| 引数を組み合わせる順番 | 引数を組み合わせる順番 |
| まとめ | `*` と `**` は関数以外でも使える ＋ まとめ |

記事だけの追加要素：`[*a, *b]` `{**a, **b}` によるリスト・辞書の結合（検索需要があり、第19回のアンパックとも繋がる）と「つまずきポイント」6件。

検証状況：本文中のコード・実行結果・エラーメッセージはすべて Python 3.14.2（macOS）で実行して得た出力を貼っている。
