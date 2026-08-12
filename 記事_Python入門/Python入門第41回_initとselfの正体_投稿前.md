# Pythonのselfとは何か｜__init__の役割を実行順序から理解する（投稿前）

作成日：2026-07-30
公開先：Zenn
記事タイプ：動画連動（Python入門シリーズ 第41回「`__init__`・属性・メソッド」）
元素案：`Python入門_全50回_概要欄_投稿前.md` 第41回

## 未確定の項目（公開時に差し替え）

- `[第40回の動画ID]` / `[第41回の動画ID]`：本文末尾の動画URLと前の回のリンク
- `topics`：`["python", "beginner", "oop", "初心者"]` で仮置き。**投稿画面のサジェストで実在と表記を確認する**
- `published`：原稿段階は `false`。公開時に `true`
- スラッグ `python-init-self`：Zennリポジトリ内で重複していないか確認

## 1. タイトル案

**推奨：** 案1（検索語として最も多い「Python self」を頭に置きつつ、「実行順序から理解する」で他記事との差を出す形のため）

| # | タイトル案 | 文字数 | 狙い |
|---|---|---|---|
| 1 | Pythonのselfとは何か｜__init__の役割を実行順序から理解する | 35 | 検索狙い＋切り口の明示 |
| 2 | selfをコピペで書いている人へ｜Pythonの__init__とメソッドの仕組み | 38 | 自覚のある読者に刺す |
| 3 | Python __init__ 入門｜インスタンスごとに値を持たせる | 30 | 機能起点 |
| 4 | なぜPythonのメソッドには必ずselfが要るのか | 24 | 疑問形 |

## 2. メタ情報

- スラッグ：`python-init-self`（16字・半角英小文字とハイフンのみ）
- ディスクリプション（113字）：Pythonの `__init__` と `self` を、いつ呼ばれ何が渡されるのかという実行順序から解説します。初期値の受け渡し、self を書き忘れたときのエラー、インスタンスごとに属性が独立する仕組みまでを実行結果つきで確認します。
- トピック：python / beginner / oop / 初心者（最大5個、上記の通り要確認）
- 想定読者：クラスの形は書けるが `self` の意味が説明できない人。`__init__` をコピペしている人
- 狙う検索語：`Python self` / `Python __init__` / `Python self とは` / `Python self 引数` / `Python クラス 初期化`

---

## 3. 本文（Zenn）

以下をそのまま `articles/python-init-self.md` に貼る。

`````markdown
---
title: "Pythonのselfとは何か｜__init__の役割を実行順序から理解する"
emoji: "🪞"
type: "tech"
topics: ["python", "beginner", "oop", "初心者"]
published: false
---

クラスを覚えるとき、多くの人が同じところで止まります。**`self` です。**

「メソッドの第1引数に書くもの」という説明は読める。でも自分が呼ぶときには書いていない。なのに書き忘れるとエラーになる。この非対称さが気持ち悪くて、結局「そう書くもの」として暗記したまま先に進むことになります。

この記事では `self` を暗記させません。**`__init__` がいつ呼ばれるのか、そのとき何が渡されるのか**という実行の順番を追います。順番が見えると `self` は自動的に理解できます。

動画版（Python入門シリーズ 第41回）もあります。リンクは記事の最後に置いています。

## 前提

- この記事のコードは **Python 3.14.2** で実行結果を確認しています。文法自体は Python 3.8 以降であれば同じように動きます
- 第40回の内容（`class` で定義する、インスタンスを作る、属性とメソッドがある）を前提にしています
- エディタは何でも構いません。ファイルに保存して `python ファイル名.py` で実行します

## `__init__` はいつ呼ばれるのか

まず、呼ばれるタイミングを目で確認します。`__init__` の中に `print()` を1行入れるだけです。

```py:init_timing.py
class User:
    def __init__(self, name, email):
        print("__init__ が呼ばれました")
        self.name = name
        self.email = email

u = User("さとう", "taro@example.com")
print(u.name)
```

実行します。

```
__init__ が呼ばれました
さとう
```

注目してほしいのは、**`u.name` を呼ぶ前にすでにメッセージが出ている**ことです。つまり `__init__` は `User(...)` と書いた瞬間に、自動で1回呼ばれています。

「`__init__` を呼ぶコード」はどこにも書いていません。それでも呼ばれます。ここが `__init__` の性質です。

### 名前の読み方

`__init__` は前後にアンダースコアが2つずつ付いています。読み方は「アンダースコア、アンダースコア、イニット」でも通じますが、実際の現場では**「ダンダーイニット」**と呼ぶことが多いです。dunder は double underscore の略です。

前後をアンダースコア2つで挟んだ名前は、Pythonが決まったタイミングで自動的に呼ぶ特別なメソッドです。この仲間は他にもたくさんあり、第44回でまとめて扱います。

:::message
`__init__` は「コンストラクタ」と呼ばれることもあります。厳密にはインスタンスを作る処理は別（`__new__`）で、`__init__` は作られた直後の初期化を担当します。ただ、入門段階では「インスタンスを作るときに自動で呼ばれる初期化の処理」と理解しておけば十分です。
:::

## インスタンス作成時に初期値を渡す

`__init__` の引数は、`User(...)` のカッコに書いた値がそのまま入ってきます。だから**インスタンスごとに違う初期値**を渡せます。

```py:counter.py
class Counter:
    def __init__(self, start=0):
        self.value = start

    def add(self, n=1):
        self.value += n
        return self.value

c1 = Counter()
c2 = Counter(10)
print(c1.value, c2.value)
print(c1.add(), c2.add(5))
```

```
0 10
1 15
```

`start=0` のように**デフォルト引数**が使えます。これは第26回で扱った関数のデフォルト引数と全く同じ仕組みです。`Counter()` は0から、`Counter(10)` は10から始まります。

つまり `__init__` は「特別な文法」ではなく、**呼ばれるタイミングが自動になっただけの普通の関数**です。第25回から第28回までで学んだ引数の知識はすべてそのまま使えます。

:::message alert
デフォルト引数にリストや辞書を書くと、第26回で扱った落とし穴がそのまま出ます。`def __init__(self, name, tags=[])` と書くと、`tags` のリストが全インスタンスで共有されます。

```py:mutable_default.py
class Item:
    def __init__(self, name, tags=[]):
        self.name = name
        self.tags = tags

a = Item("A")
b = Item("B")
a.tags.append("新着")
print(a.tags, b.tags)
```

```
['新着'] ['新着']
```

`a` にだけ追加したはずのタグが `b` にも入っています。`tags=None` を受け取り、`__init__` の中で `self.tags = tags if tags is not None else []` とするのが定石です。
:::

## selfの正体

ここが本題です。結論から書きます。

**`self` には、そのメソッドを呼び出したインスタンス自身が入っています。**

`u.display()` と書いたとき、Pythonは内部で `User.display(u)` として実行しています。つまりドットの左側にあるものが、第1引数として渡されているのです。

この対応を実際に見てみます。

```py:self_is.py
class Dog:
    def __init__(self, name):
        self.name = name

    def bark(self):
        print(f"{self.name}: ワン")

d = Dog("ポチ")
d.bark()
Dog.bark(d)
```

```
ポチ: ワン
ポチ: ワン
```

**`d.bark()` と `Dog.bark(d)` は同じ結果になります。** 前者は後者の省略記法です。

省略されているのは呼び出す側だけで、定義する側では省略されません。だから「定義には書くのに、呼び出しには書かない」という非対称が生まれます。気持ち悪さの正体はこれです。

### `self` という名前は決まりではない

実は `self` という名前自体はPythonの文法で決められたものではありません。第1引数の名前を `me` にしても動きます。

ただし**絶対に `self` と書いてください。** Pythonのコードは全世界で `self` と書かれています。ここを変えると、あなたのコードだけが読めなくなります。公式のスタイルガイド（PEP 8）にも `self` を使うと明記されています。

### メソッドを取り出して確認する

もう一歩踏み込みます。クラスから直接メソッドを取り出した場合と、インスタンスから取り出した場合を並べます。

```py:bound.py
class Dog:
    def __init__(self, name):
        self.name = name

    def bark(self):
        print(f"{self.name}: ワン")

d = Dog("ポチ")
print(Dog.bark)
print(d.bark)
```

```
<function Dog.bark at 0x...>
<bound method Dog.bark of <__main__.Dog object at 0x...>>
```

（`0x...` の部分は実行のたびに変わるアドレスなので、ここでは省略して表記しています）

クラスから取り出したものは単なる**関数**です。インスタンスから取り出したものは `bound method`、つまり**インスタンスと結び付いた（bind された）メソッド**になっています。この結び付きが `self` の自動渡しを実現しています。

## なぜselfが必要なのか

「Pythonが自動で渡すなら、書かせなくてもいいのでは」と思うところです。ここには理由があります。

**メソッドの中から、自分自身の属性にアクセスする手段が必要だから**です。

```py:why_self.py
class Dog:
    def __init__(self, name):
        self.name = name

    def bark(self):
        print(f"{name}: ワン")

d = Dog("ポチ")
d.bark()
```

`self.` を外して `{name}` と書きました。実行するとこうなります。

```
NameError: name 'name' is not defined. Did you mean: 'self.name'?
```

`bark` の中に `name` という名前のローカル変数は存在しません。`__init__` で作った `name` は `self` の中に入っているので、`self.name` と辿らないと届かないのです。

Pythonのエラーメッセージが `Did you mean: 'self.name'?` と提案してくれています。3.11以降のバージョンでは、こうした提案が出ます。

### 他の言語との違い

JavaやJavaScriptでは `this` が暗黙に使えて、引数に書きません。Pythonはそれを明示させる方向を選びました。理由は、Pythonの設計方針である「暗黙よりも明示（Explicit is better than implicit）」です。

好き嫌いはありますが、**「メソッドの第1引数は必ず呼び出し元のインスタンス」というルールが一切例外なく成立している**のは、慣れると分かりやすい部分でもあります。

## インスタンスごとの独立性

`self` に入るものがインスタンスごとに違うということは、属性もインスタンスごとに別々だということです。第40回でも触れましたが、`__init__` を理解したうえでもう一度確認します。

```py:independent.py
class Counter:
    def __init__(self, start=0):
        self.value = start

    def add(self, n=1):
        self.value += n
        return self.value

a = Counter()
b = Counter()
a.add()
a.add()
print(a.value, b.value)
```

```
2 0
```

`a` で2回足しても `b` は0のままです。`a.add()` のときの `self` は `a`、`b` から呼べば `self` は `b` になるので、書き換わる `value` も別物です。

これがクラスの中心的な価値です。**同じロジックを使いながら、データは個体ごとに分けて持てる**ということです。

## メソッドから他のメソッドを呼ぶ

メソッドの中から同じインスタンスの別のメソッドを呼ぶときも、`self.` を付けます。

```py:call_method.py
class Dog:
    def __init__(self, name):
        self.name = name

    def bark(self):
        print(f"{self.name}: ワン")

    def bark_twice(self):
        self.bark()
        self.bark()

d = Dog("ポチ")
d.bark_twice()
```

```
ポチ: ワン
ポチ: ワン
```

`bark()` とだけ書くと `NameError` になります。メソッドはクラスの中に属しているので、`self` を経由しないと見つかりません。

これができると、**長い処理を小さなメソッドに分けて組み立てる**書き方ができます。第32回でやったリファクタリングを、クラスの中でも同じようにやれるということです。

```py:order.py
class Order:
    def __init__(self, price, quantity):
        self.price = price
        self.quantity = quantity

    def subtotal(self):
        return self.price * self.quantity

    def tax(self):
        return int(self.subtotal() * 0.1)

    def total(self):
        return self.subtotal() + self.tax()

o = Order(1980, 3)
print(o.subtotal())
print(o.tax())
print(o.total())
```

```
5940
594
6534
```

`total()` が `subtotal()` と `tax()` を呼び、`tax()` がまた `subtotal()` を呼んでいます。税率を変えたいときは `tax()` の1か所だけ直せば済みます。

## つまずきポイント

`self` 周りのエラーは種類が限られています。メッセージを覚えておくと即座に原因が分かります。

### TypeError: Dog.bark() missing 1 required positional argument: 'self'

インスタンスではなく**クラスから直接メソッドを呼んだ**ときに出ます。

```py:err1.py
d = Dog("ポチ")
Dog.bark()
```

```
TypeError: Dog.bark() missing 1 required positional argument: 'self'
```

`Dog.bark()` は「関数を直接呼んだ」形なので、`self` が渡されません。`d.bark()` と書くか、どうしてもクラス経由で呼びたければ `Dog.bark(d)` とします。

### TypeError: Dog.bark() takes 0 positional arguments but 1 was given

逆に、**メソッドの定義で `self` を書き忘れた**ときです。

```py:err2.py
class Dog:
    def __init__(self, name):
        self.name = name

    def bark():
        print("ワン")

d = Dog("ポチ")
d.bark()
```

```
TypeError: Dog.bark() takes 0 positional arguments but 1 was given
```

「0個しか受け取らない関数に1個渡された」というメッセージです。渡された1個は `d` そのものです。定義を `def bark(self):` に直します。

### AttributeError: 'Dog' object has no attribute 'name'

`__init__` の中で `self.` を付け忘れたときに、後から気付く形で出ます。

```py:err3.py
class Dog:
    def __init__(self, name):
        name = name

    def bark(self):
        print(self.name)

d = Dog("ポチ")
d.bark()
```

```
AttributeError: 'Dog' object has no attribute 'name'
```

`name = name` はローカル変数への代入なので、`__init__` が終わった時点で消えます。インスタンスには何も残りません。`self.name = name` と書きます。

**エラーが出る場所は `__init__` ではなく `bark` の中**という点が厄介です。属性が無いというエラーを見たら、まず `__init__` を疑ってください。

### NameError: name 'name' is not defined. Did you mean: 'self.name'?

メソッドの中で属性を参照するときに `self.` を忘れた形です。前述の通りです。提案が出るので気付きやすいエラーです。

### `__init__` のアンダースコアの数を間違える

`_init_`（1つずつ）や `__init___`（末尾3つ）と書くと、Pythonから見れば**ただのメソッド名**になるので、自動では呼ばれません。エラーも出ません。

```py:err4.py
class Dog:
    def _init_(self, name):
        self.name = name

d = Dog("ポチ")
```

```
TypeError: Dog() takes no arguments
```

「引数を取らない」と言われます。`__init__` が定義されていないクラスは引数なしでしか作れないためです。このメッセージを見たら、アンダースコアの数を数えてください。

### `__init__` で `return` してしまう

`__init__` は値を返す場所ではありません。何か返すと怒られます。

```py:err5.py
class Dog:
    def __init__(self, name):
        self.name = name
        return name

d = Dog("ポチ")
```

```
TypeError: __init__() should return None, not 'str'
```

`__init__` の役割は「作られたインスタンスに属性をセットすること」だけです。返り値は使われません。

## まとめ

- `__init__` は `クラス名(...)` と書いた瞬間に自動で1回呼ばれる。呼ぶコードは書かない
- `__init__` の引数には、カッコに渡した値がそのまま入る。デフォルト引数も普通の関数と同じように使える
- `self` には**そのメソッドを呼び出したインスタンス自身**が入る。`d.bark()` は `Dog.bark(d)` の省略記法
- 定義には `self` を書くが、呼び出しには書かない。この非対称は「省略記法だから」で説明できる
- メソッドの中から属性を触るには `self.属性名`、別のメソッドを呼ぶには `self.メソッド名()`
- 属性はインスタンスごとに独立している。同じロジックでデータだけ分けられるのがクラスの価値
- `self` を書き忘れると `TypeError`、`self.` を付け忘れると `NameError` か `AttributeError` になる
- 可変オブジェクトをデフォルト引数にすると全インスタンスで共有される。`None` を受けて中で作る

次回は「クラス変数とクラスメソッド」です。今回は**インスタンスごとに独立した値**を扱いましたが、**クラス全体で共有したい値**もあります。その書き方と、共有ゆえの落とし穴を見ていきます。

手元では、第40回で作った `User` クラスに `__init__` の引数を1つ増やしてみてください。`age` を受け取り、デフォルトを `None` にして、「年齢が入っていれば表示する」メソッドを書く形です。`self` を意識して書けば、詰まる場所はほとんど無いはずです。

## 参考・関連

Python公式ドキュメント（クラスとインスタンスオブジェクト）：

https://docs.python.org/ja/3/tutorial/classes.html#class-objects

PEP 8（メソッドの第1引数は self とする記述あり）：

https://peps.python.org/pep-0008/#function-and-method-arguments

動画版（Python入門シリーズ 第41回「`__init__`・属性・メソッド」）：

https://youtu.be/[第41回の動画ID]

前の回（第40回「クラスとインスタンスの基本」）：

https://youtu.be/[第40回の動画ID]

シリーズ再生リスト（Python入門 全50話）：

https://www.youtube.com/playlist?list=PLtlAG5kWrwM6D_veosgb_I6aqy1XZ-zP8
`````

---

## 4. 動画版との対応（内部メモ・記事には載せない）

| 動画の章 | 記事のH2 |
|---|---|
| `__init__` の役割 | `__init__` はいつ呼ばれるのか（H3で名前の読み方） |
| 初期値を渡す | インスタンス作成時に初期値を渡す（可変デフォルト引数の警告を追加） |
| selfの正体 | selfの正体（H3で bound method の確認） |
| なぜselfが必要なのか | なぜselfが必要なのか（H3で他言語との違い） |
| インスタンスごとの独立性 | インスタンスごとの独立性 |
| メソッド同士を呼び合う | メソッドから他のメソッドを呼ぶ（`Order` の例を追加） |
| まとめ | つまずきポイント ＋ まとめ |

記事だけの追加要素：`d.bark()` と `Dog.bark(d)` が同じ結果になることの実演、`Dog.bark` と `d.bark` の表示比較（function と bound method）、`Order` クラスによるメソッド分割の例、「つまずきポイント」6件。特にアンダースコアの数を間違えた場合の `TypeError: Dog() takes no arguments` は動画では扱っていないが、実際に多い詰まりなので記事に入れている。

検証状況：本文中のコード・実行結果・エラーメッセージはすべて Python 3.14.2（macOS）で実行して得た出力を貼っている。`bound.py` のメモリアドレスのみ、実行ごとに変わるため本文中で `0x...` と表記し、その旨を明記している。
