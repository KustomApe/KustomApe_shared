# Pythonのデフォルト引数とキーワード引数｜`def f(items=[])`が危険な理由（投稿前）

作成日：2026-07-30
公開先：Zenn
記事タイプ：動画連動（Python入門シリーズ 第26回「デフォルト引数とキーワード引数」）
元素案：`Python入門_全50回_概要欄_投稿前.md` 第26回

## 未確定の項目（公開時に差し替え）

- `[第25回の動画ID]` / `[第26回の動画ID]`：本文末尾の動画URLと前の回のリンク
- `topics`：`["python", "beginner", "初心者"]` で仮置き。**投稿画面のサジェストで実在と表記を確認する**
- `published`：原稿段階は `false`。公開時に `true`
- スラッグ `python-default-keyword-arguments`：Zennリポジトリ内で重複していないか確認

## 1. タイトル案

**推奨：** 案1（引数の書き方の検索と、Python最大級の有名な落とし穴を同時に扱えるため）

| # | タイトル案 | 文字数 | 狙い |
|---|---|---|---|
| 1 | Pythonのデフォルト引数とキーワード引数｜`def f(items=[])`が危険な理由 | 44 | 検索狙い＋有名な罠 |
| 2 | デフォルト引数にリストを書いてはいけない｜Pythonの落とし穴 | 32 | 罠に絞る |
| 3 | 引数の順番を覚えなくていい｜Pythonのキーワード引数 | 27 | 悩み起点 |
| 4 | SyntaxError: parameter without a default follows... の意味 | 55 | エラー起点 |

## 2. メタ情報

- スラッグ：`python-default-keyword-arguments`（32字・半角英小文字とハイフンのみ）
- ディスクリプション（112字）：Pythonのデフォルト引数とキーワード引数を実行結果つきで解説します。省略できる引数の作り方、名前を指定した呼び出し、位置引数と混ぜるときのルール、そしてデフォルト値にリストを使うと起きる有名な不具合とその回避方法を扱います。
- トピック：python / beginner / 初心者（最大5個、上記の通り要確認）
- 想定読者：関数は書けるが、引数の順番や省略で迷う人。ライブラリの関数定義を正しく読みたい人
- 狙う検索語：`Python デフォルト引数` / `Python キーワード引数` / `Python 引数 省略` / `Python デフォルト引数 リスト` / `Python 引数 順番`

---

## 3. 本文（Zenn）

以下をそのまま `articles/python-default-keyword-arguments.md` に貼る。

`````markdown
---
title: "Pythonのデフォルト引数とキーワード引数｜`def f(items=[])`が危険な理由"
emoji: "🎚️"
type: "tech"
topics: ["python", "beginner", "初心者"]
published: false
---

引数が4つも5つもある関数を呼ぶとき、順番を覚えているでしょうか。`create_user("さとう", 28, "東京", True, False)` の最後の2つが何なのか、書いた本人でも1週間後には分かりません。

Pythonには、**省略できる引数**と**名前を指定して渡す方法**があります。どちらもライブラリの関数定義で必ず見る書き方で、意味が分かると読めるコードが増えます。

そして、この回にはPythonで最も有名な落とし穴の1つがあります。**デフォルト値にリストを書くと、呼ぶたびに前回の結果が残る**という挙動です。知らないと必ず踏むので、この記事で実際に動かして確認します。

動画版（Python入門シリーズ 第26回）もあります。リンクは記事の最後に置いています。

## 前提

- この記事のコードは **Python 3.14.2** で実行結果を確認しています
- Python 3.8以降であれば同じように動きます
- 関数の基本（第25回）が分かっている前提で進めます

## デフォルト引数で省略できるようにする

引数に `=値` を付けると、呼び出し時に省略できます。

```py:default_basic.py
def greet(name, message="こんにちは"):
    print(f"{message}、{name}さん")


greet("さとう")
greet("さとう", "おはよう")
```

```
こんにちは、さとうさん
おはよう、さとうさん
```

省略すると `message` に `"こんにちは"` が入ります。渡せばそちらが優先されます。

**「ほとんどの場合はこの値でいい」という引数**に付けます。税率、ページ数、区切り文字などが典型です。

```py:default_multi.py
def calc(price, tax_rate=0.1, discount=0):
    return int((price - discount) * (1 + tax_rate))


print(calc(1000))
print(calc(1000, 0.08))
```

```
1100
1080
```

第2回で使った `print(値, sep="／")` の `sep` も、デフォルト引数です。**既に使っていた仕組み**ということになります。

### デフォルト引数は後ろにまとめる

省略できる引数は、**必ず省略できない引数より後ろ**に書きます。

```py
def f(a, b=1, c):
    pass
```

```
SyntaxError: parameter without a default follows parameter with a default
```

「デフォルト値のある引数のあとに、デフォルト値の無い引数が続いている」という意味です。順番を守れば通ります。

```py:default_order.py
def f(a, c, b=1):
    return a, c, b


print(f(1, 2))
```

```
(1, 2, 1)
```

省略できる引数を途中に置けないのは、**位置で対応させているから**です。`f(1, 2)` の `2` がどの引数か決められなくなります。

## キーワード引数で名前を指定する

呼び出すときに `引数名=値` と書けます。

```py:keyword_basic.py
def calc(price, tax_rate=0.1, discount=0):
    return int((price - discount) * (1 + tax_rate))


print(calc(1000, discount=200))
print(calc(price=1000, discount=200, tax_rate=0.08))
```

```
880
864
```

利点が3つあります。

1. **順番を気にしなくてよい**（`tax_rate` を `discount` より後ろに書いても動く）
2. **途中の引数だけ指定できる**（`tax_rate` を省いて `discount` だけ渡す）
3. **読んで意味が分かる**（`calc(1000, 0, 200)` より `calc(1000, discount=200)`）

3つ目が特に重要です。**呼び出し側のコードが自己説明的になります。**

```py:keyword_readable.py
def create_user(name, age, city="未設定", active=True):
    return {"name": name, "age": age, "city": city, "active": active}


print(create_user("さとう", 28))
print(create_user("たなか", 35, city="大阪", active=False))
```

```
{'name': 'さとう', 'age': 28, 'city': '未設定', 'active': True}
{'name': 'たなか', 'age': 35, 'city': '大阪', 'active': False}
```

`create_user("たなか", 35, "大阪", False)` と書いても同じ結果ですが、**最後の `False` が何を意味するか**は定義を見に行かないと分かりません。

:::message
**`True` / `False` を位置引数で渡すのは避けてください。** 呼び出し側で意味が読み取れないためです。真偽値の引数は、原則キーワードで渡します。
:::

## 位置引数とキーワード引数を混ぜるルール

混ぜられますが、**キーワード引数は必ず後ろ**です。

```py
def f(a, b):
    pass


f(a=1, 2)
```

```
SyntaxError: positional argument follows keyword argument
```

「キーワード引数のあとに位置引数が来ている」という意味です。

同じ引数を2回指定してもエラーです。

```py
def f(a, b):
    pass


f(1, a=2)
```

```
TypeError: f() got multiple values for argument 'a'
```

`1` が位置で `a` に入り、さらに `a=2` でも指定しているためです。

### キーワードでしか渡せない引数を作る

引数リストに `*` を単独で書くと、それより後ろは**キーワード指定が必須**になります。

```py:keyword_only.py
def show(message, *, verbose=False):
    if verbose:
        print(f"[詳細] {message}")
    else:
        print(message)


show("テスト")
show("テスト", verbose=True)
```

```
テスト
[詳細] テスト
```

位置で渡すとエラーになります。

```py
def show(message, *, verbose=False):
    print(verbose)


show("テスト", True)
```

```
TypeError: show() takes 1 positional argument but 2 were given
```

**呼び出し側に意味を書かせたい引数**に使います。`*` の記法は第27回で扱う `*args` と関係しています。

## デフォルト値にリストを使う罠

Pythonで最も有名な落とし穴です。

```py:mutable_default.py
def add_item(item, items=[]):
    items.append(item)
    return items


print(add_item("a"))
print(add_item("b"))
print(add_item("c"))
```

```
['a']
['a', 'b']
['a', 'b', 'c']
```

毎回空のリストから始まるはずが、**前回の結果が残っています。**

### なぜこうなるのか

**デフォルト値は、関数を定義したときに1回だけ作られます。** 呼び出すたびに作り直されるわけではありません。

つまり `items=[]` のリストは、**すべての呼び出しで共有される同じ1つのリスト**です。第18回で見た「同じものを2つの名札が指している」状態が、関数の呼び出しをまたいで起きています。

確認してみます。

```py:default_id.py
def show_id(items=[]):
    print(id(items))


show_id()
show_id()
```

同じ識別番号が2回表示されます（値は実行のたびに変わりますが、**2回とも同じ値**になります）。

### 回避する書き方

デフォルト値を `None` にして、関数の中で作ります。

```py:mutable_default_fix.py
def add_item(item, items=None):
    if items is None:
        items = []
    items.append(item)
    return items


print(add_item("a"))
print(add_item("b"))
```

```
['a']
['b']
```

`items = []` が**呼び出しのたびに実行される**ので、毎回新しいリストになります。

**ルールとして覚えてください。**

| デフォルト値 | 安全か |
|---|---|
| 数値・文字列・`True` / `False` / `None` | **安全**（変更できないため） |
| リスト・辞書・集合 | **危険**（`None` を使う） |

第18回の「変更できる型／できない型」の区別が、ここで直接効いてきます。

:::message alert
このバグは**エラーが出ません。** テストで1回しか呼ばないと気づかず、本番で複数回呼ばれて初めて発覚します。`def f(items=[])` を見たら、即座に直してください。
:::

## 引数が多い関数を読みやすく呼び出すコツ

引数が4つ以上になったら、次を検討してください。

### 1. キーワードで渡し、改行する

```py:multiline_call.py
def create_user(name, age, city="未設定", active=True, role="member"):
    return {"name": name, "age": age, "city": city, "active": active, "role": role}


user = create_user(
    name="さとう",
    age=28,
    city="東京",
    role="admin",
)

print(user)
```

```
{'name': 'さとう', 'age': 28, 'city': '東京', 'active': True, 'role': 'admin'}
```

1行1引数にすると、差分も読みやすくなります。最後の要素の後ろにカンマを置いておくと、追加時の変更が1行で済みます。

### 2. 辞書にまとめて渡す

```py:dict_arg.py
def create_user(name, age, city="未設定"):
    return {"name": name, "age": age, "city": city}


params = {"name": "さとう", "age": 28, "city": "東京"}

print(create_user(**params))
```

```
{'name': 'さとう', 'age': 28, 'city': '東京'}
```

`**辞書` で、辞書のキーをそのまま引数名として展開できます。第27回で詳しく扱います。

### 3. そもそも引数が多すぎないか疑う

引数が5つを超えたら、**関数が複数の仕事をしている**可能性があります。分割を検討してください（第32回）。

## つまずきポイント

### デフォルト値が関数の外の変数を参照している

```py:default_var.py
tax_rate = 0.1


def calc(price, rate=tax_rate):
    return int(price * (1 + rate))


print(calc(1000))

tax_rate = 0.08
print(calc(1000))
```

```
1100
1100
```

`tax_rate` を変えても結果が変わりません。**デフォルト値は定義時に1回だけ評価される**ためです。リストの罠と同じ原因です。

外の値を毎回見たいなら、リストの場合と同様に `None` を使います。

```py:default_var_fix.py
tax_rate = 0.1


def calc(price, rate=None):
    if rate is None:
        rate = tax_rate
    return int(price * (1 + rate))


print(calc(1000))

tax_rate = 0.08
print(calc(1000))
```

```
1100
1080
```

### SyntaxError: parameter without a default follows parameter with a default

デフォルト引数を途中に書いたときです。**省略できる引数は後ろにまとめてください。**

### TypeError: got an unexpected keyword argument

存在しない引数名を指定したときです。

```py
def greet(name):
    pass


greet(nema="さとう")
```

```
TypeError: greet() got an unexpected keyword argument 'nema'
```

タイプミスか、関数定義の確認漏れです。エラーメッセージに間違えた名前が出るので、定義と見比べてください。

### デフォルト引数を「初期値」だと思って上書きする

```py:default_misuse.py
def append_log(message, logs=None):
    if logs is None:
        logs = []
    logs.append(message)
    return logs


logs = append_log("1件目")
logs = append_log("2件目", logs)

print(logs)
```

```
['1件目', '2件目']
```

正しく蓄積するには、**呼び出し側でリストを持ち回す**必要があります。関数の中に状態を持たせようとすると、リストの罠に戻ってしまいます。

### キーワード引数の名前を関数側で変えると壊れる

```py:rename_break.py
def calc(price, tax_rate=0.1):
    return int(price * (1 + tax_rate))


print(calc(1000, tax_rate=0.08))
```

```
1080
```

ここで関数側の `tax_rate` を `rate` に変えると、`calc(1000, tax_rate=0.08)` は `TypeError` になります。

**引数名は呼び出し側から見える「約束」**です。位置引数と違い、名前を変えると呼び出し側も直す必要があります。公開する関数では、引数名を軽々しく変えないでください。

## まとめ

- `def f(a, b=1)` で**省略できる引数**を作れる。`sep=` や `end=` も同じ仕組み
- デフォルト引数は**必ず後ろにまとめる**。途中に置くと `SyntaxError`
- 呼び出しで `引数名=値` と書けば、順番を気にせず、意味も伝わる
- **キーワード引数は位置引数より後ろ**に書く
- `*` を単独で書くと、それ以降はキーワード指定が必須になる
- **デフォルト値は定義時に1回だけ作られる。** リスト・辞書を書くと呼び出し間で共有される
- 変更できる型をデフォルトにしたいときは **`None` を使い、関数の中で作る**
- 引数が4つを超えたら、キーワードで改行して呼ぶ

次は、引数の数を決めずに受け取る `*args` と `**kwargs` を扱います。手元では、`def add_item(item, items=[])` を実際に3回呼んで、**結果が積み上がることを自分の目で確認してください。** 一度見ておけば、実務でこのバグを書くことはなくなります。

## 参考・関連

Python公式ドキュメント（デフォルト引数値）：

https://docs.python.org/ja/3/tutorial/controlflow.html#default-argument-values

動画版（Python入門シリーズ 第26回「デフォルト引数とキーワード引数」）：

https://youtu.be/[第26回の動画ID]

前の回（第25回「関数の基本（def・引数・戻り値）」）：

https://youtu.be/[第25回の動画ID]

シリーズ再生リスト（Python入門 全50話）：

https://www.youtube.com/playlist?list=PLtlAG5kWrwM6D_veosgb_I6aqy1XZ-zP8
`````

---

## 4. 動画版との対応（内部メモ・記事には載せない）

| 動画の章 | 記事のH2 |
|---|---|
| デフォルト引数を設定する | デフォルト引数で省略できるようにする（H3「後ろにまとめる」） |
| キーワード引数で呼び出す | キーワード引数で名前を指定する |
| 混ぜて使うときのルール | 位置引数とキーワード引数を混ぜるルール（H3「キーワードでしか渡せない引数」） |
| デフォルト値にリストを使う罠 | デフォルト値にリストを使う罠（H3で原因と回避） |
| 読みやすい呼び出し方 | 引数が多い関数を読みやすく呼び出すコツ |
| まとめ | まとめ |

記事だけの追加要素：「つまずきポイント」5件。特に「デフォルト値が外の変数を参照している」は、リストの罠と同じ原因（定義時に1回だけ評価される）であることを示すために追加している。

検証状況：本文中のコード・実行結果・エラーメッセージはすべて Python 3.14.2（macOS）で実行して得た出力を貼っている。`id()` の出力のみ、実行ごとに値が変わるため具体的な数値を載せず、挙動の説明にとどめている。
