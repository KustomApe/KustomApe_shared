# Pythonのクラス入門｜辞書と関数だけでは何が不便なのか（投稿前）

作成日：2026-07-30
公開先：Zenn
記事タイプ：動画連動（Python入門シリーズ 第40回「クラスとインスタンスの基本」）
元素案：`Python入門_全50回_概要欄_投稿前.md` 第40回

## 未確定の項目（公開時に差し替え）

- `[第39回の動画ID]` / `[第40回の動画ID]`：本文末尾の動画URLと前の回のリンク
- `topics`：`["python", "beginner", "oop", "初心者"]` で仮置き。**投稿画面のサジェストで実在と表記を確認する**
- `published`：原稿段階は `false`。公開時に `true`
- スラッグ `python-class-instance-basics`：Zennリポジトリ内で重複していないか確認
- 第43回の記事（`python-class-inheritance-super`）は作成済み。公開後に「関連」へ相互リンクを追加する

## 1. タイトル案

**推奨：** 案1（「Python クラス」の検索を拾いつつ、この回で最も多い疑問「なぜ使うのか」に正面から答える形のため）

| # | タイトル案 | 文字数 | 狙い |
|---|---|---|---|
| 1 | Pythonのクラス入門｜辞書と関数だけでは何が不便なのか | 27 | 検索狙い＋動機の提示 |
| 2 | オブジェクト指向が苦手な人へ｜Pythonのクラスを設計図として理解する | 36 | 苦手意識起点 |
| 3 | classとインスタンスの関係｜Pythonで最初に押さえる3つのこと | 34 | 範囲を明示 |
| 4 | Djangoを学ぶ前に｜Pythonのクラスの基本 | 22 | 目的起点 |

## 2. メタ情報

- スラッグ：`python-class-instance-basics`（28字・半角英小文字とハイフンのみ）
- ディスクリプション（111字）：Pythonのクラスを、辞書と関数で書いたコードの不便さから出発して解説します。クラスとインスタンスの関係、classでの定義、属性とメソッド、インスタンスごとにデータが独立することまでを実行結果つきで確認します。
- トピック：python / beginner / oop / 初心者（最大5個、上記の通り要確認）
- 想定読者：オブジェクト指向に苦手意識がある人。クラスを使う理由が分からない人
- 狙う検索語：`Python クラス` / `Python class 使い方` / `Python インスタンス` / `Python オブジェクト指向` / `Python クラス メリット`

---

## 3. 本文（Zenn）

以下をそのまま `articles/python-class-instance-basics.md` に貼る。

`````markdown
---
title: "Pythonのクラス入門｜辞書と関数だけでは何が不便なのか"
emoji: "🏗️"
type: "tech"
topics: ["python", "beginner", "oop", "初心者"]
published: false
---

「オブジェクト指向」という言葉には、独特の分かりにくさがあります。設計図とか実体とか継承とか、用語の説明は読めるのに、**「で、何が嬉しいのか」**が見えてきません。

原因ははっきりしています。**クラスが無いと不便になる場面を経験していない**からです。

この記事では、第24回で書いたような「辞書と関数」のコードから出発します。それがどこで破綻するのかを確認したうえで、クラスを導入します。読み終わると、クラスを「使うべき場面」が自分で判断できるようになります。

動画版（Python入門シリーズ 第40回）もあります。リンクは記事の最後に置いています。

## 前提

- この記事のコードは **Python 3.14.2** で実行結果を確認しています
- 関数（第32回まで）と辞書（第21回）が分かっている前提で進めます
- `self` と `__init__` は次の第41回で詳しく扱います。ここでは使い方だけ示します

## クラスを使わないと何が不便か

ユーザーの情報を辞書で扱ってみます。

```py:dict_version.py
user = {"name": "さとう", "email": "taro@example.com"}


def format_user(u):
    return f"{u['name']} <{u['email']}>"


print(format_user(user))
```

```
さとう <taro@example.com>
```

これで十分に見えます。問題は、**規模が大きくなったとき**に出ます。

### 1. データと処理が離れている

`user` という辞書と、`format_user` という関数が別々にあります。ファイルが1000行になると、**この辞書を扱う関数がどこにあるのか**を探すことになります。

`format_user`、`validate_user`、`save_user` ——関連する関数が10個できたとき、それらが `user` 辞書のためのものだと示す手段がありません。

### 2. キーのタイプミスに気づけない

```py:dict_typo.py
user = {"name": "さとう", "email": "taro@example.com"}

user["nmae"] = "たなか"

print(user)
```

```
{'name': 'さとう', 'email': 'taro@example.com', 'nmae': 'たなか'}
```

第20回で見たとおり、**辞書は存在しないキーへの代入で新しいキーを作ります。** エラーが出ないので気づけません。

### 3. 決まった形を保証できない

```py:dict_incomplete.py
users = [
    {"name": "さとう", "email": "taro@example.com"},
    {"name": "たなか"},
]

for u in users:
    print(u.get("email", "（未登録）"))
```

```
taro@example.com
（未登録）
```

2件目に `email` がありません。**「ユーザーには必ずnameとemailがある」という決まりを、コードで表現できない**のです。

クラスは、この3つを同時に解決します。

## 設計図と実物のたとえ

クラスとインスタンスの関係は、こう説明されます。

- **クラス** … 設計図（たい焼きの型、家の図面）
- **インスタンス** … 設計図から作った実物（たい焼き1個、建った家）

ポイントは**1つの設計図から何個でも作れる**こと、そして**作られた実物はそれぞれ独立している**ことです。たい焼きの型は1つでも、中身をあんこにするかクリームにするかは、1個ずつ変えられます。

実は、ここまでも既にこの仕組みを使っていました。

```py:builtin_class.py
print(type("abc"))
print(type([1, 2]))
print(type(1))
```

```
<class 'str'>
<class 'list'>
<class 'int'>
```

第3回から見てきた `<class 'str'>` の `class` は、まさにこれです。**`"abc"` は `str` クラスのインスタンス**です。だから `"abc".upper()` のようにメソッドを呼べます。

自分でクラスを作るというのは、**`str` や `list` と同じ立場のものを作る**ということです。

## クラスを定義する

いちばん小さい形です。

```py:class_minimal.py
class User:
    pass


u = User()

print(type(u))
print(isinstance(u, User))
```

```
<class '__main__.User'>
True
```

- `class クラス名:` で定義する
- **クラス名は大文字始まり**（`User`、`ShoppingCart`）。関数とは違う慣習です
- 中身が無いときは `pass`（第13回）
- `User()` と**カッコを付けて呼ぶ**とインスタンスが作られる

`__main__` は「直接実行しているファイル」を指します（第32回・第38回の `__name__` と同じです）。

## 属性を持たせる（__init__）

インスタンスにデータを持たせます。

```py:class_init.py
class User:
    def __init__(self, name, email):
        self.name = name
        self.email = email


u = User("さとう", "taro@example.com")

print(u.name)
print(u.email)
```

```
さとう
taro@example.com
```

`__init__`（アンダースコア2つ、init、アンダースコア2つ）は、**インスタンスが作られるときに自動で呼ばれるメソッド**です。

`User("さとう", "taro@example.com")` と書くと、`__init__` が呼ばれ、`name` と `email` が渡されます。

`self.name = name` は「**このインスタンスの `name` に、渡された値を入れる**」という意味です。`self` の正体は第41回で詳しく扱います。ここでは「自分自身を指す」とだけ押さえてください。

インスタンスが持つデータを**属性**と呼びます。取り出すのは `u.name` です。辞書の `u["name"]` と違い、**角カッコとクォートが要りません。**

## メソッドを定義する

クラスの中に書いた関数を**メソッド**と呼びます。

```py:class_method.py
class User:
    def __init__(self, name, email):
        self.name = name
        self.email = email

    def display(self):
        return f"{self.name} <{self.email}>"


u = User("さとう", "taro@example.com")

print(u.display())
```

```
さとう <taro@example.com>
```

**`format_user(user)` が `u.display()` になりました。**

違いは形だけではありません。

- **データと処理が同じ場所にある。** `User` を読めば、何ができるか分かる
- **引数を渡さなくてよい。** メソッドの中から `self.name` で自分のデータを見られる
- **エディタが補完してくれる。** `u.` と打てば `display` が候補に出る

メソッドの第1引数には必ず `self` を書きます。**書き忘れるとエラーになります**（後述）。

## インスタンスごとに独立している

「設計図から作った実物はそれぞれ独立」を確認します。

```py:class_independent.py
class User:
    def __init__(self, name, email):
        self.name = name
        self.email = email

    def display(self):
        return f"{self.name} <{self.email}>"


a = User("さとう", "taro@example.com")
b = User("たなか", "hanako@example.com")

print(a.display())
print(b.display())
print(a.name, b.name)
```

```
さとう <taro@example.com>
たなか <hanako@example.com>
さとう たなか
```

`a` と `b` は**別々のデータ**を持っています。同じクラスから作られていますが、中身は独立しています。

もう1つ、状態を持つ例です。

```py:class_counter.py
class Counter:
    def __init__(self):
        self.count = 0

    def increment(self):
        self.count += 1

    def show(self):
        print(f"現在の値: {self.count}")


c1 = Counter()
c1.increment()
c1.increment()
c1.show()

c2 = Counter()
c2.show()
```

```
現在の値: 2
現在の値: 0
```

`c1` を2回増やしても、`c2` には影響しません。**それぞれが自分の `count` を持っています。**

第28回で扱った「関数の外の変数を書き換える（`global`）」問題が、ここで解決します。**状態をインスタンスの中に閉じ込められる**からです。

## クラスを使うメリット

冒頭の3つの不便が、どう解決したか整理します。

| 不便だったこと | クラスでの解決 |
|---|---|
| データと処理が離れている | **同じクラスにまとまる** |
| キーのタイプミスに気づけない | 存在しない属性は `AttributeError` |
| 決まった形を保証できない | **`__init__` が必須の引数を要求する** |

2つ目と3つ目を確認します。

```py
class User:
    def __init__(self, name, email):
        self.name = name
        self.email = email


u = User("さとう", "taro@example.com")
print(u.age)
```

```
AttributeError: 'User' object has no attribute 'age'
```

辞書の `get()` と違い、**存在しない属性を読むとエラーになります。** タイプミスがその場で分かります。

```py
class User:
    def __init__(self, name, email):
        self.name = name
        self.email = email


u = User("さとう")
```

```
TypeError: User.__init__() missing 1 required positional argument: 'email'
```

**`email` を渡し忘れると作れません。** 「ユーザーには必ずnameとemailがある」という決まりが、コードで強制されました。

### いつクラスを使うか

すべてをクラスにする必要はありません。判断の基準です。

- **データと、それに対する処理がセットである** → クラス
- **同じ形のものを何個も作る** → クラス
- **状態を持って変化する**（カウンタ、ゲームの進行、接続） → クラス
- **入力から出力を計算するだけ** → 関数で十分
- **1回しか使わない、属性が1〜2個** → 辞書で十分

第24回の売上集計は、関数で十分な例です。一方、第46回で作る在庫管理は、**商品が状態（在庫数）を持ち、それを増減する処理がある**のでクラス向きです。

:::message
DjangoやFlaskといったフレームワークは、**クラスを前提に設計されています。** モデル（データベースのテーブル）もビュー（画面の処理）もクラスです。この回の内容が、そのまま入口になります。
:::

## インスタンスの中身を確認する

デバッグに便利な方法です。

```py:class_inspect.py
class User:
    def __init__(self, name, email):
        self.name = name
        self.email = email

    def display(self):
        return f"{self.name} <{self.email}>"


u = User("さとう", "taro@example.com")

print(vars(u))
print([n for n in dir(u) if not n.startswith("_")])
```

```
{'name': 'さとう', 'email': 'taro@example.com'}
['display', 'email', 'name']
```

- `vars()` … 属性を**辞書として**取り出す。中身の確認に便利
- `dir()` … 使える名前の一覧（第38回でモジュールに使ったものと同じ）

`vars()` の結果が辞書になっている点に注目してください。**インスタンスの属性は、内部的には辞書で管理されています。** クラスは辞書を置き換えるものではなく、**辞書に「決まった形」と「処理」を付けたもの**だと考えると腑に落ちます。

## つまずきポイント

### TypeError: missing 1 required positional argument: 'self'

クラス名から直接メソッドを呼んだときに出ます。

```py
class Dog:
    def bark(self):
        print("ワン")


Dog.bark()
```

```
TypeError: Dog.bark() missing 1 required positional argument: 'self'
```

**インスタンスを作ってから呼んでください。**

```py:instance_call.py
class Dog:
    def bark(self):
        print("ワン")


d = Dog()
d.bark()
```

```
ワン
```

`d.bark()` と書くと、`d` が自動的に `self` として渡されます。仕組みは第41回で扱います。

### TypeError: takes 0 positional arguments but 1 was given

メソッドの `self` を書き忘れたときです。

```py
class Dog:
    def bark():
        print("ワン")


Dog().bark()
```

```
TypeError: Dog.bark() takes 0 positional arguments but 1 was given
```

「0個しか受け取れないのに1個渡された」——その1個が `self` です。**メソッドの第1引数には必ず `self` を書いてください。**

### AttributeError: object has no attribute

存在しない属性を読んだときです。原因はタイプミスか、`__init__` で設定し忘れているかです。

`vars(インスタンス)` で、実際に持っている属性を確認してください。

### インスタンスを作らずにクラスを使う

```py:class_not_instance.py
class User:
    def __init__(self, name):
        self.name = name


u = User
print(type(u))
```

```
<class 'type'>
```

`User` と `User()` は別物です。**カッコを付けないとクラスそのもの**を指します。第25回の「関数を呼ばずに書いた」と同じ形の間違いです。

### `__init__` の中で return する

```py
class User:
    def __init__(self, name):
        self.name = name
        return name


u = User("さとう")
```

```
TypeError: __init__() should return None, not 'str'
```

`__init__` は**インスタンスを初期化するだけ**で、値を返しません。`return` を書かないでください（`return` 単体で早期に抜けるのは可能です）。

### クラス名を小文字で書く

```py:class_naming.py
class user:
    pass


print(user())
```

（`<__main__.user object at 0x...>` のように表示されます）

動きますが、**慣習に反します。** Pythonでは次のように使い分けます。

| 対象 | 書き方 | 例 |
|---|---|---|
| クラス | **大文字始まり**（パスカルケース） | `User`、`ShoppingCart` |
| 関数・変数 | 小文字とアンダースコア | `calc_tax`、`user_name` |
| 定数 | すべて大文字 | `TAX_RATE` |

読む人が「これはクラスだ」と一目で判断できるようにするためです。

### 属性を`__init__`の外で追加する

```py:attr_outside.py
class User:
    def __init__(self, name):
        self.name = name


u = User("さとう")
u.age = 28

print(vars(u))
```

```
{'name': 'さとう', 'age': 28}
```

**動いてしまいます。** ただし、この `age` は他のインスタンスには存在しないので、辞書のときと同じ「形が保証されない」問題に戻ります。

**属性は `__init__` で全部定義する**——これを守るだけで、クラスの利点が保たれます。

## まとめ

- **クラスは設計図、インスタンスは実物。** 1つのクラスから何個でも作れ、それぞれ独立している
- `class クラス名:` で定義。**クラス名は大文字始まり**
- `__init__` は**インスタンス作成時に自動で呼ばれる**。ここで属性を定義する
- クラスの中の関数を**メソッド**と呼び、第1引数に必ず `self` を書く
- 属性は `インスタンス.属性名` で取り出す（辞書と違い角カッコ不要）
- 利点は3つ：**データと処理がまとまる／タイプミスがエラーになる／必須項目を強制できる**
- **状態を持つものはクラス、計算するだけなら関数**で十分
- `vars()` で属性を辞書として確認できる

次は、この記事で「あとで説明します」とした `self` と `__init__` を掘り下げます。**`self` が分かるとクラスは一気に書けるようになります。**

手元では、第24回の売上データを `Sale` クラスにしてみてください。`__init__` で日付・商品名・単価・数量を受け取り、`amount()` メソッドで金額を返す形です。**辞書で書いたときと比べて、どちらが読みやすいか**を自分で判断してみると、この回の意味がはっきりします。

## 参考・関連

Python公式ドキュメント（クラス）：

https://docs.python.org/ja/3/tutorial/classes.html

動画版（Python入門シリーズ 第40回「クラスとインスタンスの基本」）：

https://youtu.be/[第40回の動画ID]

前の回（第39回「標準ライブラリ活用」）：

https://youtu.be/[第39回の動画ID]

シリーズ再生リスト（Python入門 全50話）：

https://www.youtube.com/playlist?list=PLtlAG5kWrwM6D_veosgb_I6aqy1XZ-zP8
`````

---

## 4. 動画版との対応（内部メモ・記事には載せない）

| 動画の章 | 記事のH2 |
|---|---|
| クラスを使わないと何が不便か | クラスを使わないと何が不便か（H3で3つの不便） |
| 設計図と実物のたとえ | 設計図と実物のたとえ（組み込み型も同じ仕組み） |
| クラスを定義する | クラスを定義する ＋ 属性を持たせる（__init__） |
| インスタンスを作る | インスタンスごとに独立している |
| メソッドを定義する | メソッドを定義する |
| クラスを使うメリット | クラスを使うメリット（H3「いつクラスを使うか」） |
| まとめ | インスタンスの中身を確認する ＋ まとめ |

記事だけの追加要素：`vars()` / `dir()` による確認、「いつクラスを使うか」の判断基準、「つまずきポイント」7件。特に `self` 関連の2つのエラーは、第41回の前提としてここで示している。

検証状況：本文中のコード・実行結果・エラーメッセージはすべて Python 3.14.2（macOS）で実行して得た出力を貼っている。オブジェクトのメモリアドレスを含む表示のみ、本文中で `0x...` と表記している。
