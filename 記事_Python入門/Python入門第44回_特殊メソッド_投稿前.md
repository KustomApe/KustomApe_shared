# Pythonの特殊メソッド入門｜__str__・__repr__・__eq__を実装する（投稿前）

作成日：2026-07-30
公開先：Zenn
記事タイプ：動画連動（Python入門シリーズ 第44回「特殊メソッド（`__str__`・`__eq__`）」）
元素案：`Python入門_全50回_概要欄_投稿前.md` 第44回

## 未確定の項目（公開時に差し替え）

- `[第43回の動画ID]` / `[第44回の動画ID]`：本文末尾の動画URLと前の回のリンク
- `topics`：`["python", "beginner", "oop", "初心者"]` で仮置き。**投稿画面のサジェストで実在と表記を確認する**
- `published`：原稿段階は `false`。公開時に `true`
- スラッグ `python-dunder-str-repr-eq`：Zennリポジトリ内で重複していないか確認
- 第43回の記事（`python-class-inheritance-super`）は作成済み。公開後に「参考・関連」の前の回リンクを実IDへ差し替える

## 1. タイトル案

**推奨：** 案1（`__str__` / `__repr__` / `__eq__` はいずれも単独で検索需要があり、3つ並べることで検索の入口を増やせるため）

| # | タイトル案 | 文字数 | 狙い |
|---|---|---|---|
| 1 | Pythonの特殊メソッド入門｜__str__・__repr__・__eq__を実装する | 38 | 検索狙い（3語） |
| 2 | printしたら`<object at 0x...>`と出た人へ｜Pythonの__str__の使い方 | 44 | 具体的な症状起点 |
| 3 | ダンダーメソッドとは何か｜Pythonの文法と自作クラスをつなぐ仕組み | 33 | 概念起点 |
| 4 | 自作クラスを == で比較できるようにする｜Pythonの__eq__と__hash__ | 38 | 機能限定 |

## 2. メタ情報

- スラッグ：`python-dunder-str-repr-eq`（25字・半角英小文字とハイフンのみ）
- ディスクリプション（117字）：Pythonの特殊メソッド（ダンダーメソッド）を、`__str__` で表示を整えるところから解説します。`__repr__` との使い分け、`__eq__` での比較、`__len__`、`__add__` による演算子オーバーロードまで実行結果つきで確認します。
- トピック：python / beginner / oop / 初心者（最大5個、上記の通り要確認）
- 想定読者：自作クラスを `print` して謎の表示になった人。ライブラリのコードで `__` から始まるメソッドを見て意味が分からなかった人
- 狙う検索語：`Python __str__` / `Python __repr__ 違い` / `Python 特殊メソッド` / `Python __eq__` / `Python ダンダーメソッド`

---

## 3. 本文（Zenn）

以下をそのまま `articles/python-dunder-str-repr-eq.md` に貼る。

`````markdown
---
title: "Pythonの特殊メソッド入門｜__str__・__repr__・__eq__を実装する"
emoji: "🎭"
type: "tech"
topics: ["python", "beginner", "oop", "初心者"]
published: false
---

自作クラスを `print()` したことがあれば、この表示を見たはずです。

```
<__main__.Product object at 0x...>
```

中身が何も分かりません。デバッグしたいのに、`print` が使えないのです。

同じ話は比較でも起きます。同じ値を持つインスタンス2つを `==` で比べると `False` が返ってきます。値は同じなのに、です。

どちらも**特殊メソッド（ダンダーメソッド）**を実装すれば解決します。この記事では `__str__` から始めて、`print`・`==`・`len()`・`+` を自作クラスで使えるようにします。読み終わると、ライブラリのソースで `__` から始まるメソッドを見たときに「これは何のために書かれているか」が分かるようになります。

動画版（Python入門シリーズ 第44回）もあります。リンクは記事の最後に置いています。

## 前提

- この記事のコードは **Python 3.14.2** で実行結果を確認しています。文法自体は Python 3.8 以降であれば同じように動きます
- 第40回から第43回の内容（クラス定義、`__init__`、`self`、継承）を前提にしています
- 出力に含まれるメモリアドレスは実行ごとに変わるため、本文中では `0x...` と表記しています

## 特殊メソッドとは

前後をアンダースコア2つで挟んだメソッドを**特殊メソッド**と呼びます。英語では dunder method（double underscore の略）です。すでに1つ知っています。`__init__` です。

特殊メソッドの性質は1つだけです。

**Pythonの文法や組み込み関数が、裏側でこれを呼んでいる。**

| 書くコード | 裏で呼ばれるもの |
|---|---|
| `Product("マウス")` | `__init__` |
| `print(p)` / `str(p)` | `__str__` |
| `repr(p)` / リストの中に入れて表示 | `__repr__` |
| `a == b` | `__eq__` |
| `len(x)` | `__len__` |
| `a + b` | `__add__` |
| `x < y` | `__lt__` |
| `for i in x` | `__iter__`（第48回） |

つまり `print(p)` は「`p` を表示する」のではなく、**「`p.__str__()` を呼んでその結果を表示する」**という動きです。だから `__str__` を自分で定義すれば、`print` の結果を自分で決められます。

組み込み型もこの仕組みで動いています。`int` が持っている特殊メソッドを覗いてみます。

```py:dir_int.py
print(dir(int)[:6])
```

```
['__abs__', '__add__', '__and__', '__bool__', '__ceil__', '__class__']
```

`__add__` があります。`3 + 5` が動くのは、`int` に `__add__` が実装されているからです。**組み込み型と自作クラスの間に特別な差はありません。** 同じ特殊メソッドを実装すれば、同じように振る舞います。

:::message
特殊メソッドは**自分で定義するもの**で、**自分で呼ぶものではありません**。`p.__str__()` と直接書くのは間違いではありませんが、`str(p)` と書くのが作法です。定義したら、あとは普通の文法で使います。
:::

## `__str__` で表示を整える

まず何も定義していない状態を確認します。

```py:no_str.py
class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

p = Product("マウス", 1980)
print(p)
```

```
<__main__.Product object at 0x...>
```

「`__main__` モジュールの `Product` オブジェクト、アドレスは `0x...`」という意味です。デバッグには使えません。

`__str__` を定義します。

```py:with_str.py
class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def __str__(self):
        return f"{self.name}（{self.price:,}円）"

p = Product("マウス", 1980)
print(p)
print(str(p))
print(f"商品は{p}です")
```

```
マウス（1,980円）
マウス（1,980円）
商品はマウス（1,980円）です
```

`print()`・`str()`・f文字列の中、いずれも `__str__` が使われます。**返り値は必ず文字列にしてください。** これが `__str__` の唯一の制約です。

### `__str__` が使われないケース

ところが、リストに入れて表示すると元に戻ります。

```py:in_list.py
p = Product("マウス", 1980)
print([p])
```

```
[<__main__.Product object at 0x...>]
```

`__str__` を定義したのに効いていません。ここで `__repr__` が必要になります。

## `__repr__` との違い

Pythonには「文字列にする方法」が2つあります。

| | 用途 | 想定読者 |
|---|---|---|
| `__str__` | 人間が読むための表示 | エンドユーザー |
| `__repr__` | 開発者がデバッグするための表示 | プログラマ |

組み込み型で違いを見ると一目で分かります。

```py:str_vs_repr.py
print(str(5), repr(5))
print(str("5"), repr("5"))
```

```
5 5
5 '5'
```

文字列の `"5"` は、`str()` だと `5`、`repr()` だと `'5'` になります。**`repr()` はクォートを付ける**、つまり「これは文字列である」という情報を残します。開発者が中身を判断できるようにするためです。

そして**リストや辞書の中身を表示するときは `__repr__` が使われます。** リストの表示は「デバッグ的な文脈」だからです。

両方定義します。

```py:both.py
class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def __str__(self):
        return f"{self.name}（{self.price:,}円）"

    def __repr__(self):
        return f"Product(name={self.name!r}, price={self.price!r})"

p = Product("マウス", 1980)
print(p)
print(repr(p))
print([Product("A", 100), Product("B", 200)])
```

```
マウス（1,980円）
Product(name='マウス', price=1980)
[Product(name='A', price=100), Product(name='B', price=200)]
```

リストの中でも読めるようになりました。

### `!r` という書き方

`f"{self.name!r}"` の `!r` は、**その値を `repr()` で文字列化する**という指定です。第6回で扱ったf文字列の機能です。これがあるおかげで文字列にクォートが付き、`Product(name='マウス', ...)` という表示になります。

### `__repr__` の書き方の慣習

`__repr__` の返り値は、**そのままコードとして貼れば同じインスタンスが作れる形**にするのが慣習です。

```
Product(name='マウス', price=1980)
```

この文字列をエディタに貼れば、実際に同じ商品が作れます。デバッグ中にログから状態を再現できるので、この慣習は実用的です。

:::message
**どちらか1つだけ定義するなら `__repr__` にしてください。** `__str__` が未定義のとき、Pythonは `__repr__` を代わりに使います。逆はしてくれません。つまり `__repr__` だけ書けば `print()` もリスト表示も両方読める形になります。

「人間向けの表示を別に用意したい」と思ったときに `__str__` を足せば十分です。
:::

## `__eq__` で比較できるようにする

値が同じインスタンス2つを比較します。

```py:no_eq.py
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

a = Point(1, 2)
b = Point(1, 2)
print(a == b)
print(a == a)
```

```
False
True
```

`a == b` が `False` です。デフォルトの `==` は**同一のオブジェクトかどうか**を見ます。`a` と `b` は別々に作った別物なので `False`、`a == a` は同じものなので `True` になります。

「中身が同じなら等しい」としたいなら `__eq__` を定義します。

```py:with_eq.py
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __eq__(self, other):
        return self.x == other.x and self.y == other.y

a = Point(1, 2)
b = Point(1, 2)
print(a == b)
print(a != b)
print(Point(1, 2) in [Point(0, 0), Point(1, 2)])
```

```
True
False
True
```

3つとも意図通りです。注目してほしいのは2つ目と3つ目です。

- **`!=` は自動で付いてきます。** `__ne__` を定義しなくても、`__eq__` の反対として扱われます
- **`in` も `__eq__` を使います。** リストの中を探す処理は内部で `==` を使っているからです。第16回で扱った `in` が自作クラスでも使えるようになります

### 型が違う相手が来たとき

さきほどの `__eq__` には穴があります。`other` が `Point` でない場合、`other.x` でエラーになります。

```py:eq_type.py
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __eq__(self, other):
        if not isinstance(other, Point):
            return NotImplemented
        return self.x == other.x and self.y == other.y

p = Point(1, 2)
print(p == "abc")
print(p == 5)
```

```
False
False
```

`NotImplemented` を返すと、Pythonは「相手側に聞いてみる」動きをして、それも駄目なら `False` にします。**`False` を直接返すのではなく `NotImplemented` を返すのが作法です。**

理由は、相手のクラスが「自分と `Point` は等しい」と判断できる場合に、その判断を尊重できるからです。`False` を返してしまうと、その可能性を潰します。

### `__eq__` を定義すると集合と辞書で使えなくなる

これは知らないと必ず詰まります。

```py:eq_hash_err.py
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __eq__(self, other):
        return self.x == other.x and self.y == other.y

print({Point(1, 2)})
```

```
TypeError: cannot use 'Point' as a set element (unhashable type: 'Point')
```

`__eq__` を定義すると、Pythonは `__hash__` を自動で無効化します。「等しさの定義が変わったなら、ハッシュ値の定義も変わるべき」という理屈です。第22回で扱った集合、第20回で扱った辞書のキーは、どちらもハッシュ値を使うので使えなくなります。

`__hash__` も定義すれば解決します。

```py:eq_hash_ok.py
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __eq__(self, other):
        return self.x == other.x and self.y == other.y

    def __hash__(self):
        return hash((self.x, self.y))

    def __repr__(self):
        return f"Point({self.x}, {self.y})"

print({Point(1, 2), Point(1, 2)})
```

```
{Point(1, 2)}
```

同じ座標の2つが1つに畳まれました。集合として正しい動きです。

`__hash__` の書き方は定型です。**`__eq__` で比較している値をタプルにまとめて `hash()` に渡します。** これで「等しいものは同じハッシュ値」という条件が満たされます。

## `__len__` を実装する

`len()` を使えるようにします。

```py:cart_len.py
class Cart:
    def __init__(self):
        self.items = []

    def add(self, item):
        self.items.append(item)

    def __len__(self):
        return len(self.items)

c = Cart()
print(len(c), bool(c))
c.add("マウス")
print(len(c), bool(c))

if c:
    print("カートに商品があります")
```

```
0 False
1 True
カートに商品があります
```

`bool()` にも影響しています。**`__bool__` が未定義のクラスでは、`__len__` が0かどうかで真偽が決まります。** だから `if c:` が「カートが空でなければ」という意味になります。

これは第9回・第16回で扱った「空のリストは偽になる」というルールと同じ仕組みです。リスト自身も `__len__` を持っているからそうなっているわけです。

`__len__` の制約は2つあります。**0以上の整数を返すこと**です。負の数を返すと `ValueError: __len__() should return >= 0`、小数を返すと `TypeError` になります。

## 演算子をオーバーロードする

`+` を使えるようにします。「演算子オーバーロード」と呼ばれる話です。

```py:money_add.py
class Money:
    def __init__(self, yen):
        self.yen = yen

    def __add__(self, other):
        return Money(self.yen + other.yen)

    def __str__(self):
        return f"{self.yen:,}円"

    def __repr__(self):
        return f"Money({self.yen})"

a = Money(1000)
b = Money(500)
print(a + b)
print(repr(a + b))
```

```
1,500円
Money(1500)
```

ポイントは **`__add__` が新しいインスタンスを返している**ことです。`self.yen += other.yen` のように自分を書き換えるのは避けます。`3 + 5` が `3` を書き換えないのと同じで、`+` は新しい値を作る演算子だからです。

### 型チェックを入れる

`Money(1000) + 100` を試すと壊れます。

```
AttributeError: 'int' object has no attribute 'yen'
```

`int` に `yen` は無いので当然です。型で分岐します。

```py:money_add2.py
class Money:
    def __init__(self, yen):
        self.yen = yen

    def __add__(self, other):
        if isinstance(other, Money):
            return Money(self.yen + other.yen)
        if isinstance(other, int):
            return Money(self.yen + other)
        return NotImplemented

    def __str__(self):
        return f"{self.yen:,}円"

print(Money(1000) + 100)
```

```
1,100円
```

対応できない型は `NotImplemented` を返します。すると Python が適切なエラーを出してくれます。

```py:money_err.py
print(Money(1000) + "x")
```

```
TypeError: unsupported operand type(s) for +: 'Money' and 'str'
```

このメッセージは、組み込み型で `1 + "x"` をやったときと同じ形式です。**`NotImplemented` を返すだけで、Pythonらしいエラーメッセージが自動で得られます。**

### 主な演算子と特殊メソッド

| 演算子 | 特殊メソッド |
|---|---|
| `+` | `__add__` |
| `-` | `__sub__` |
| `*` | `__mul__` |
| `/` | `__truediv__` |
| `<` | `__lt__` |
| `<=` | `__le__` |
| `>` | `__gt__` |
| `>=` | `__ge__` |
| `x[i]` | `__getitem__` |
| `x in y` | `__contains__` |

### `__lt__` を定義すると sorted() が使える

比較のうち `__lt__`（less than）は特別に便利です。

```py:temp_sort.py
class Temp:
    def __init__(self, celsius):
        self.celsius = celsius

    def __lt__(self, other):
        return self.celsius < other.celsius

    def __repr__(self):
        return f"Temp({self.celsius})"

ts = [Temp(30), Temp(10), Temp(20)]
print(sorted(ts))
print(Temp(1) > Temp(2))
```

```
[Temp(10), Temp(20), Temp(30)]
False
```

`sorted()` は内部で `<` だけを使うので、`__lt__` を1つ定義すれば並べ替えができます。第17回で `key=` を使って並べ替えた話の、クラス側からの解決策です。

`>` まで動いているのは、Pythonが**左右を入れ替えて `__lt__` を試す**からです。`Temp(1) > Temp(2)` は `Temp(2) < Temp(1)` として評価されて `False` になっています。

:::message
比較を4種類（`<` `<=` `>` `>=`）すべて自分で書くのは面倒です。`functools.total_ordering` というデコレータを使うと、`__eq__` と `__lt__` の2つから残りを自動生成できます。第39回で扱った標準ライブラリの機能です。
:::

## つまずきポイント

### TypeError: __str__ returned non-string (type int)

`__str__` が文字列以外を返した場合です。

```py:err_str.py
class Bad:
    def __str__(self):
        return 5

print(Bad())
```

```
TypeError: __str__ returned non-string (type int)
```

`return str(5)` または `return f"{5}"` にします。

### TypeError: __str__ returned non-string (type NoneType)

もっと多いのがこちらです。**`return` を書かずに `print` してしまった**ときです。

```py:err_str_print.py
class Bad:
    def __str__(self):
        print(f"値は{self.__class__.__name__}です")

print(Bad())
```

```
値はBadです
TypeError: __str__ returned non-string (type NoneType)
```

`print` した内容が先に出て、そのあとエラーになります。`__str__` は**表示するメソッドではなく、表示用の文字列を返すメソッド**です。`print` を `return` に書き換えます。

### `__str__` を定義したのにリストの中で効かない

前述の通りです。リストや辞書の中身は `__repr__` で表示されます。`__repr__` を定義してください。

**どちらか1つなら `__repr__`** という原則を覚えておけば、この詰まり自体が起きません。

### TypeError: unhashable type

`__eq__` を定義したあとに集合や辞書のキーで使おうとした場合です。

```
TypeError: cannot use 'Point' as a set element (unhashable type: 'Point')
```

`__hash__` を定義します。書き方は `return hash((比較に使う値をタプルで))` です。

なお、インスタンスの中身が後から変わるクラスでは `__hash__` を定義**しない**ほうが安全です。集合に入れたあとに値が変わると、二度と取り出せなくなります。

### ValueError: __len__() should return >= 0

`__len__` が負の数を返した場合です。

```py:err_len.py
class Bad:
    def __len__(self):
        return -1

print(len(Bad()))
```

```
ValueError: __len__() should return >= 0
```

長さは0以上の整数です。`max(0, ...)` などで下限を付けます。

### アンダースコアの数を間違える

`_str_`（1つずつ）と書くと、Pythonから見れば普通のメソッドです。**エラーは出ませんが、`print()` の表示も変わりません。** 特殊メソッドが効いていないと感じたら、まずアンダースコアを数えてください。

エディタの補完を使うのが最も確実です。`__` と打ってから候補を出せば間違えません。

### 特殊メソッドを自分で呼んでしまう

```py:err_call.py
p = Product("マウス", 1980)
print(p.__str__())
```

これは動きますが、書き方として避けます。`str(p)` と書いてください。理由は、`str()` のほうが `__str__` が無いクラスにも使えて安全であり、読み手にとっても意図が明確だからです。

## まとめ

- 特殊メソッド（ダンダーメソッド）は、Pythonの文法や組み込み関数が裏で呼ぶメソッド。`__init__` もその1つ
- `__str__` は人間向けの表示、`__repr__` は開発者向けの表示。**どちらか1つなら `__repr__` を定義する**（`__str__` は `__repr__` で代替される）
- リストや辞書の中身の表示には `__repr__` が使われる。`__str__` だけ定義すると効かないように見える
- `__repr__` の返り値は、コードとして貼れば同じインスタンスが作れる形にするのが慣習。`!r` を使うと書きやすい
- `__eq__` を定義すると `==` と `!=`、リストの `in` まで使えるようになる
- 型が違う相手には `False` ではなく `NotImplemented` を返す
- `__eq__` を定義すると集合・辞書のキーで使えなくなる。`__hash__` に `hash((比較する値のタプル))` を書いて対応する
- `__len__` は0以上の整数を返す。`if x:` の真偽判定にも使われる
- `__add__` などは**新しいインスタンスを返す**。対応できない型には `NotImplemented` を返せば適切なエラーが出る
- `__lt__` を定義すれば `sorted()` が使える。`>` は左右を入れ替えて評価される

次回は「プロパティとカプセル化」です。今回は「クラスの外から見た振る舞い」を整えましたが、次回は逆に「外から触ってほしくないデータをどう守るか」を扱います。`@property` を使って、メソッドを属性のように見せる書き方に入ります。

手元では、第42回で作った `Product` クラスに `__eq__` と `__lt__` を足してみてください。「商品名が同じなら等しい」「価格の安い順に並ぶ」という仕様にすると、`sorted()` と `in` が両方使えるクラスになります。

## 参考・関連

Python公式ドキュメント（特殊メソッド名）：

https://docs.python.org/ja/3/reference/datamodel.html#special-method-names

Python公式ドキュメント（functools.total_ordering）：

https://docs.python.org/ja/3/library/functools.html#functools.total_ordering

動画版（Python入門シリーズ 第44回「特殊メソッド（`__str__`・`__eq__`）」）：

https://youtu.be/[第44回の動画ID]

前の回（第43回「クラスの継承」）：

https://youtu.be/[第43回の動画ID]

シリーズ再生リスト（Python入門 全50話）：

https://www.youtube.com/playlist?list=PLtlAG5kWrwM6D_veosgb_I6aqy1XZ-zP8
`````

---

## 4. 動画版との対応（内部メモ・記事には載せない）

| 動画の章 | 記事のH2 |
|---|---|
| 特殊メソッドとは | 特殊メソッドとは（対応表＋`dir(int)` の確認） |
| `__str__` で表示を整える | `__str__` で表示を整える（H3で「使われないケース」） |
| `__repr__` との違い | `__repr__` との違い（H3で `!r`、慣習、どちらか1つなら） |
| `__eq__` で比較できるようにする | `__eq__` で比較できるようにする（H3で型チェック、`__hash__`） |
| `__len__` を実装する | `__len__` を実装する |
| 演算子をオーバーロードする | 演算子をオーバーロードする（H3で型チェック、演算子表、`__lt__` と sorted） |
| まとめ | つまずきポイント ＋ まとめ |

記事だけの追加要素：`dir(int)` で組み込み型も同じ仕組みだと示す、`__eq__` 定義による `__hash__` 無効化（動画では触れない範囲だが実務で必ず踏む）、`NotImplemented` を返す作法、`__lt__` から `>` が導かれる実演、`functools.total_ordering` の紹介、「つまずきポイント」7件。特に「`__str__` の中で `print` して `NoneType` エラー」は初学者に非常に多いため独立させている。

検証状況：本文中のコード・実行結果・エラーメッセージはすべて Python 3.14.2（macOS）で実行して得た出力を貼っている。メモリアドレスを含む出力は本文中で `0x...` と表記し、前提セクションでその旨を明記している。
