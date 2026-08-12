# Pythonの@propertyとカプセル化｜アンダースコアの意味と名前マングリング（投稿前）

作成日：2026-07-30
公開先：Zenn
記事タイプ：動画連動（Python入門シリーズ 第45回「プロパティとカプセル化」）
元素案：`Python入門_全50回_概要欄_投稿前.md` 第45回

## 未確定の項目（公開時に差し替え）

- `[第44回の動画ID]` / `[第45回の動画ID]`：本文末尾の動画URLと前の回のリンク
- `topics`：`["python", "beginner", "oop", "初心者"]` で仮置き。**投稿画面のサジェストで実在と表記を確認する**
- `published`：原稿段階は `false`。公開時に `true`
- スラッグ `python-property-encapsulation`：Zennリポジトリ内で重複していないか確認

## 1. タイトル案

**推奨：** 案1（`@property` とアンダースコアの意味はどちらも検索需要が大きく、記事の主題が両方であるため）

| # | タイトル案 | 文字数 | 狙い |
|---|---|---|---|
| 1 | Pythonの@propertyとカプセル化｜アンダースコアの意味と名前マングリング | 38 | 検索狙い（2語） |
| 2 | Pythonにprivateは無い｜それでもデータを守る書き方 | 27 | 意外性のある切り口 |
| 3 | `_name` と `__name` は何が違うのか｜Pythonのアンダースコアの慣習 | 38 | 記号の疑問起点 |
| 4 | 変な値を入れられないクラスを作る｜Pythonの@property入門 | 31 | 目的起点 |

## 2. メタ情報

- スラッグ：`python-property-encapsulation`（30字・半角英小文字とハイフンのみ）
- ディスクリプション（114字）：Pythonのカプセル化を、属性を直接書き換えられてしまう問題から解説します。`_name` と `__name` の違い、名前マングリングの実際の挙動、`@property` と setter で代入時に検証を入れる方法を実行結果つきで確認します。
- トピック：python / beginner / oop / 初心者（最大5個、上記の通り要確認）
- 想定読者：クラスに変な値を入れられないようにしたい人。`_` から始まる変数名の意味が気になっていた人。他言語の `private` との違いを知りたい人
- 狙う検索語：`Python property` / `Python カプセル化` / `Python private` / `Python アンダースコア 変数` / `Python 名前マングリング`

---

## 3. 本文（Zenn）

以下をそのまま `articles/python-property-encapsulation.md` に貼る。

`````markdown
---
title: "Pythonの@propertyとカプセル化｜アンダースコアの意味と名前マングリング"
emoji: "🔐"
type: "tech"
topics: ["python", "beginner", "oop", "初心者"]
published: false
---

他の言語からPythonに来た人が最初に驚くのは、**`private` が無い**ことです。

クラスの属性は、外から誰でも読めて、誰でも書き換えられます。銀行口座クラスを作って残高を守ろうとしても、`a.balance = -5000` と書かれたら通ってしまいます。

Pythonはこの問題を、言語の強制ではなく**慣習と `@property`** で解決します。この記事では、アンダースコアで始まる変数名の意味、`__` を付けたときに実際に何が起きているのか（名前マングリング）、そして `@property` で代入時に検証を入れる方法を扱います。

読み終わると、「Pythonにprivateが無いのは手抜きではない」という設計思想まで含めて納得できるはずです。

動画版（Python入門シリーズ 第45回）もあります。リンクは記事の最後に置いています。

## 前提

- この記事のコードは **Python 3.14.2** で実行結果を確認しています。文法自体は Python 3.8 以降であれば同じように動きます
- 第40回から第44回の内容（クラス定義、`__init__`、`self`、継承、特殊メソッド）を前提にしています
- 第33回の例外処理（`raise` と `try`/`except`）を使います

## 属性を直接書き換えられる問題

問題を具体的に見ます。銀行口座のクラスです。

```py:account_bad.py
class Account:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    def withdraw(self, amount):
        if amount > self.balance:
            raise ValueError("残高不足です")
        self.balance -= amount

a = Account("さとう", 1000)
a.balance = -5000
print(a.balance)
```

```
-5000
```

`withdraw()` には残高チェックを入れました。でも意味がありません。**メソッドを通さずに直接代入されたら、チェックは一切走らない**からです。

残高がマイナスの口座は、このシステムの中で存在してはいけない状態です。それが1行で作れてしまいます。

### なぜこれが問題なのか

「そんな書き方をしなければいい」で済む話ではありません。理由は3つあります。

1. **将来の自分が忘れる。** 3か月後に別の機能を書くとき、`balance` に直接代入してはいけないと覚えていない
2. **他人が読めない。** クラスを使う側から見て、どの属性が触ってよくてどれが駄目なのか分からない
3. **バグの発生場所が分からなくなる。** 残高がマイナスになったとき、原因の代入がコード中のどこにあるか探すことになる

これを防ぐ考え方が**カプセル化**です。「内部のデータは隠し、決められた入口だけを公開する」という設計です。

## アンダースコアの慣習

Pythonの1つ目の答えは、**名前で意思表示する**ことです。

```py:account_underscore.py
class Account:
    def __init__(self, owner, balance):
        self.owner = owner
        self._balance = balance

a = Account("さとう", 1000)
print(a._balance)
```

```
1000
```

`_balance` と書きました。そして**読めています。** アクセス制限は一切かかっていません。

これは仕組みではなく**約束**です。先頭のアンダースコア1つは、「これは内部用です。外から触らないでください」という開発者からのメッセージです。Pythonのスタイルガイド（PEP 8）に明記された慣習で、全世界のPythonコードで守られています。

:::message
アンダースコア1つには、実は1つだけ実際の効果があります。**`from モジュール名 import *` で読み込まれません。**

```py:import_star.py
# mymod.py の中身
# public_value = 1
# _private_value = 2

from mymod import *
print(public_value)
print(_private_value)
```

```
1
NameError: name '_private_value' is not defined
```

第38回で扱った `import *` の話とつながります。ただし通常の `import mymod` を使えば `mymod._private_value` で読めるので、やはり強制力ではありません。
:::

「約束だけで守れるのか」という疑問は当然です。答えは後半の「Pythonらしい設計の考え方」で扱います。

## 名前マングリング

アンダースコア2つで始めると、**動作が変わります。** ここは慣習ではなく言語機能です。

```py:mangling.py
class Account:
    def __init__(self, balance):
        self.__balance = balance

    def show(self):
        print(self.__balance)

a = Account(1000)
a.show()
print(a.__balance)
```

```
1000
AttributeError: 'Account' object has no attribute '__balance'
```

クラスの中からは読めますが、外から `a.__balance` は失敗しました。`private` のように見えます。

しかし中身を覗くと、種が分かります。

```py:mangling_dict.py
a = Account(1000)
print(a.__dict__)
print(a._Account__balance)
```

```
{'_Account__balance': 1000}
1000
```

**属性名が `_Account__balance` に書き換えられていただけです。** クラス名を頭に付けて改名する、これが**名前マングリング（name mangling）**です。

つまり隠されていません。名前を知っていれば読めます。書き換えもできます。**Pythonに真の `private` は存在しない**という結論は変わりません。

### 名前マングリングの本当の目的

では何のための機能なのか。**継承したときに、親と子で属性名が衝突するのを防ぐ**ためです。

```py:mangling_inherit.py
class Parent:
    def __init__(self):
        self.__secret = "親の値"

    def show(self):
        print(self.__secret)

class Child(Parent):
    def __init__(self):
        super().__init__()
        self.__secret = "子の値"

    def show_child(self):
        print(self.__secret)

c = Child()
c.show()
c.show_child()
print(c.__dict__)
```

```
親の値
子の値
{'_Parent__secret': '親の値', '_Child__secret': '子の値'}
```

同じ `__secret` という名前を書いているのに、両方が生き残っています。`_Parent__secret` と `_Child__secret` に分かれているからです。

もしマングリングが無ければ、子クラスの `__init__` が親の値を上書きして、`show()` が「子の値」を表示していました。**親クラスの内部実装を、子クラスが知らずに壊すのを防ぐ**のがこの機能の役割です。

:::message alert
**`__` で始まる属性を安易に使わないでください。** 継承を前提にしたライブラリを書く場合を除けば、`_` 1つで十分です。

理由は、マングリングされた属性はデバッグやテストで扱いづらくなるからです。「外から触らせない」意図なら `_` 1つが標準的な選択です。実際のPythonコードで `__` 2つを見かける頻度は、`_` 1つに比べてかなり低いです。
:::

## @propertyを使う

ここまでで分かったのは、「隠すことはできない」ということです。Pythonの本当の解決策は別の方向にあります。

**メソッドを属性のように見せる。** これが `@property` です。

```py:celsius.py
class Celsius:
    def __init__(self, celsius):
        self._celsius = celsius

    @property
    def fahrenheit(self):
        return self._celsius * 9 / 5 + 32

t = Celsius(25)
print(t.fahrenheit)
```

```
77.0
```

`fahrenheit` は `def` で定義したメソッドですが、**呼び出しのカッコがありません。** `t.fahrenheit()` ではなく `t.fahrenheit` です。`@property` を付けると、アクセスされた瞬間にメソッドが実行されて返り値が渡されます。

これの何が嬉しいのか。**計算で求まる値を、属性と同じ書き方で公開できる**ことです。

```py:order_total.py
class Order:
    def __init__(self, price, quantity):
        self.price = price
        self.quantity = quantity

    @property
    def total(self):
        return self.price * self.quantity

o = Order(1980, 3)
print(o.total)
o.quantity = 5
print(o.total)
```

```
5940
9900
```

`quantity` を変えたら `total` も追随しています。`__init__` の中で `self.total = price * quantity` と計算して保存していたら、こうはなりません。**「常に最新の計算結果」を返せる**のが `@property` の強みです。

### 読み取り専用になる

`@property` で定義した属性は、**代入できません。**

```py:readonly.py
t = Celsius(25)
t.fahrenheit = 100
```

```
AttributeError: property 'fahrenheit' of 'Celsius' object has no setter
```

「setter が無い」と言われました。裏を返せば、**setter を定義すれば代入できる**ということです。これが次の話です。

## setterで値をチェックする

`@property` で公開しつつ、代入時に検証を挟みます。

```py:account_property.py
class Account:
    def __init__(self, balance=0):
        self.balance = balance

    @property
    def balance(self):
        return self._balance

    @balance.setter
    def balance(self, value):
        if not isinstance(value, int):
            raise TypeError("残高は整数で指定してください")
        if value < 0:
            raise ValueError("残高を負の数にはできません")
        self._balance = value

a = Account(1000)
print(a.balance)

a.balance = 2000
print(a.balance)

try:
    a.balance = -1
except ValueError as e:
    print(f"ValueError: {e}")

try:
    a.balance = "x"
except TypeError as e:
    print(f"TypeError: {e}")

print(a.balance)
```

```
1000
2000
ValueError: 残高を負の数にはできません
TypeError: 残高は整数で指定してください
2000
```

**不正な値は弾かれ、残高は 2000 のまま守られました。** しかも使う側のコードは `a.balance = 2000` という普通の代入のままです。

書き方のポイントを整理します。

- getter に `@property`、setter に **`@プロパティ名.setter`** を付ける
- **getter と setter は同じ名前**にする（ここでは両方 `balance`）
- 実際のデータは `_balance` のように別の名前で保持する
- getter を先に書く。`@balance.setter` は `balance` プロパティが既にある前提なので、順序を逆にすると `NameError` になる

### `__init__` の中も setter を通る

先ほどのコードで見落としやすい点があります。`__init__` が `self._balance = balance` ではなく **`self.balance = balance`** になっています。

これは意図的です。`self.balance = ...` と書くと setter が呼ばれるので、**インスタンスを作る時点でも検証が走ります。**

```py:init_validate.py
try:
    Account(-100)
except ValueError as e:
    print(f"ValueError: {e}")
```

```
ValueError: 残高を負の数にはできません
```

最初から不正な口座は作れません。`__init__` で `self._balance = balance` と書いてしまうと検証を飛ばすことになるので、**プロパティを作ったら `__init__` でもプロパティ経由で代入する**のが定石です。

### 後から追加できるのが最大の利点

`@property` の実用上の価値は、ここにあります。

最初は普通の属性として `self.balance = balance` と書いておきます。あとで検証が必要になったら、`@property` と setter を足します。**このとき、クラスを使っている側のコードは1行も変えなくて済みます。**

```py:before_after.py
# 最初のバージョン
class Account:
    def __init__(self, balance=0):
        self.balance = balance

# あとから検証を追加したバージョン（使う側は変更不要）
class Account:
    def __init__(self, balance=0):
        self.balance = balance

    @property
    def balance(self):
        return self._balance

    @balance.setter
    def balance(self, value):
        if value < 0:
            raise ValueError("残高を負の数にはできません")
        self._balance = value
```

どちらも `a.balance` で読み、`a.balance = 500` で書けます。

**だから Python では、最初から getter/setter を用意する必要がありません。** 素直に属性として公開しておき、必要になった時点で `@property` に差し替える。これがPythonの標準的な進め方です。

:::message
他の言語で「フィールドは全部 private にして getter/setter を書く」という習慣があるのは、あとから変更するとクラスを使う側のコードを全部書き換えることになるからです。Pythonは `@property` があるのでその心配がなく、**先回りして書く必要がない**という違いになります。
:::

### deleter もある

`del a.balance` に対応する `@balance.deleter` も定義できます。ただ使う場面は限られるので、存在だけ知っておけば十分です。

## Pythonらしい設計の考え方

最初の疑問に戻ります。**「約束だけで守れるのか」**です。

Pythonの立場はこうです。

> We are all consenting adults here.（ここにいるのは皆、分かっている大人だ）

これは Python コミュニティで長く使われてきた言い方です。**内部用と書いてあるものを触るなら、それは触った人の責任**という考え方です。

この方針には実利があります。

- **デバッグしやすい。** 動かないライブラリの内部状態を、いざというときに覗ける
- **テストしやすい。** 内部の値を直接差し替えて条件を再現できる
- **拡張しやすい。** ライブラリ作者が想定していなかった使い方を、利用者が実現できる

言語が禁止すると、これらは全部できなくなります。Pythonは「間違った使い方を防ぐこと」より「必要なときに手を伸ばせること」を優先しました。

### 実務での判断基準

まとめると、こう使い分けます。

| やりたいこと | 書き方 |
|---|---|
| 普通に公開する属性 | `self.name`（何も付けない） |
| 内部用だと伝える | `self._name`（アンダースコア1つ） |
| 継承時の名前衝突を防ぐ | `self.__name`（2つ。使う場面は限定的） |
| 計算結果を属性として見せる | `@property` |
| 代入時に検証したい | `@property` ＋ `@名前.setter` |

**迷ったら「何も付けない」から始めてください。** 最初から `_` を付けたり `@property` で囲んだりすると、コードが読みにくくなる割に得るものが少ないことが多いです。「守る必要が出てきたら足す」で間に合います。

## つまずきポイント

### AttributeError: property 'xxx' of 'Yyy' object has no setter

`@property` だけ定義して代入した場合です。

```
AttributeError: property 'fahrenheit' of 'Celsius' object has no setter
```

読み取り専用にしたいならこのままで正しい動作です。代入したいなら `@fahrenheit.setter` を追加します。

**setter の名前を間違えている**場合も同じエラーになります。

```py:err_setter_name.py
class A:
    def __init__(self):
        self._v = 0

    @property
    def value(self):
        return self._v

    @value.setter
    def val(self, v):    # ← 名前が value ではない
        self._v = v

a = A()
a.value = 5
```

```
AttributeError: property 'value' of 'A' object has no setter
```

setter のメソッド名は、**getter と完全に同じ**にしてください。`@value.setter` を付けても、メソッド名が `val` だと `value` プロパティの setter として登録されません。

### RecursionError: maximum recursion depth exceeded

これが最も多い事故です。getter の中で自分自身を返してしまうパターンです。

```py:err_recursion.py
class Bad:
    def __init__(self, value):
        self._value = value

    @property
    def value(self):
        return self.value    # ← _value ではない

b = Bad(1)
print(b.value)
```

```
RecursionError: maximum recursion depth exceeded
```

`b.value` を読むと getter が呼ばれ、その中の `self.value` でまた getter が呼ばれ、無限に続きます。第30回で扱った再帰の暴走と同じ状態です。

**getter が返すのは `self._value`（アンダースコア付き）です。** setter 側で `self.value = value` と書いた場合も同じことが起きます。プロパティ名と内部変数名を必ず変えてください。

### メソッドのアドレスが表示される

`@property` を書き忘れた場合です。

```py:err_no_decorator.py
class Celsius:
    def __init__(self, celsius):
        self._celsius = celsius

    def fahrenheit(self):
        return self._celsius * 9 / 5 + 32

t = Celsius(25)
print(t.fahrenheit)
```

```
<bound method Celsius.fahrenheit of <__main__.Celsius object at 0x...>>
```

（`0x...` の部分は実行ごとに変わるアドレスなので省略して表記しています）

これはエラーになりません。**「メソッド自体」が表示されただけ**です。数値が出るはずのところにこの表示が出たら、`@property` の書き忘れかカッコの付け忘れです。

第44回で見た `bound method` の表示と同じものです。

### `__` 付きの属性が外から見えない

```
AttributeError: 'Account' object has no attribute '__balance'
```

名前マングリングで `_Account__balance` に変わっています。外から読む必要があるなら、そもそも `__` を使うべきではありません。`_` 1つに変えるか、`@property` で読み取り専用に公開してください。

### setter を作ったのに `__init__` で検証が走らない

```py:err_init_bypass.py
class Account:
    def __init__(self, balance=0):
        self._balance = balance    # ← setter を通っていない

    @property
    def balance(self):
        return self._balance

    @balance.setter
    def balance(self, value):
        if value < 0:
            raise ValueError("残高を負の数にはできません")
        self._balance = value

a = Account(-100)
print(a.balance)
```

```
-100
```

エラーにならず、不正な値が入ってしまいました。`__init__` を `self.balance = balance` に直せば setter を通ります。

### `@property` を使うとインスタンス変数が増えない

`@property` は**クラスに定義するもの**なので、`vars()` や `__dict__` で見えるのは内部変数の側だけです。

```py:dict_property.py
a = Account(500)
print(a.__dict__)
```

```
{'_balance': 500}
```

`balance` は出てきません。デバッグで `__dict__` を見るときは、プロパティ名ではなく内部変数名で探してください。

## まとめ

- Pythonに `private` は存在しない。属性は外から読み書きできる
- **アンダースコア1つ（`_name`）は慣習**。「内部用です」という意思表示で、強制力は無い（`import *` で読み込まれない効果だけある）
- **アンダースコア2つ（`__name`）は名前マングリング**。`_クラス名__name` に改名されるだけで、名前を知れば外からも触れる
- マングリングの目的は隠蔽ではなく、**継承時に親子で属性名が衝突するのを防ぐこと**。安易に使わず、通常は `_` 1つで十分
- `@property` はメソッドを属性のように見せる。**計算結果を常に最新の状態で返せる**
- `@property` だけだと読み取り専用。`@名前.setter` を足すと代入できるようになり、そこに検証を書ける
- getter と setter は**同じ名前**にし、実データは `_名前` で持つ。混同すると `RecursionError` になる
- プロパティを作ったら `__init__` でも `self.名前 = ...` と書いて setter を通す
- **最初から `@property` で囲む必要はない。** 普通の属性で公開しておき、必要になったら差し替えれば使う側のコードは変わらない
- Pythonは「間違った使い方を防ぐ」より「必要なときに手を伸ばせる」を選んだ言語

次回は「【実践】クラスで在庫管理を作る」です。第40回から今回までのオブジェクト指向を全部使って、商品クラスと在庫管理クラスを設計します。**文法ではなく「何をクラスにするか」という設計の判断**が主題になります。

手元では、第44回で作った `Product` クラスに `price` のプロパティを付けてみてください。「0以下は `ValueError`」「整数以外は `TypeError`」という仕様にして、`__init__` でも検証が走ることを確認すると、この回の内容が定着します。

## 参考・関連

Python公式ドキュメント（property）：

https://docs.python.org/ja/3/library/functions.html#property

Python公式ドキュメント（プライベート変数）：

https://docs.python.org/ja/3/tutorial/classes.html#private-variables

PEP 8（命名規則・アンダースコアの扱い）：

https://peps.python.org/pep-0008/#descriptive-naming-styles

動画版（Python入門シリーズ 第45回「プロパティとカプセル化」）：

https://youtu.be/[第45回の動画ID]

前の回（第44回「特殊メソッド」）：

https://youtu.be/[第44回の動画ID]

シリーズ再生リスト（Python入門 全50話）：

https://www.youtube.com/playlist?list=PLtlAG5kWrwM6D_veosgb_I6aqy1XZ-zP8
`````

---

## 4. 動画版との対応（内部メモ・記事には載せない）

| 動画の章 | 記事のH2 |
|---|---|
| 属性を直接書き換えられる問題 | 属性を直接書き換えられる問題（H3で「なぜ問題か」3点） |
| アンダースコアの慣習 | アンダースコアの慣習（`import *` の効果をメッセージブロックで補足） |
| 名前マングリング | 名前マングリング（H3で「本当の目的」＝継承時の衝突回避） |
| @propertyを使う | @propertyを使う（H3で読み取り専用になること） |
| setterで値をチェックする | setterで値をチェックする（H3で `__init__` も通る、後から追加できる） |
| Pythonらしい設計の考え方 | Pythonらしい設計の考え方（H3で判断基準の表） |
| まとめ | つまずきポイント ＋ まとめ |

記事だけの追加要素：`__dict__` を表示して `_Account__balance` への改名を可視化、親子クラスで `__secret` が両方生き残る実演（マングリングの目的の証明）、`Order.total` による「常に最新の計算結果」の例、「後から追加できる」ことを before/after で示す、`RecursionError` の事故、`@property` 書き忘れで `bound method` が表示される件、「つまずきポイント」7件。

「We are all consenting adults here.」はPythonコミュニティで広く使われている言い方として紹介しており、特定の公式文書の引用としては提示していない。公開前に文脈を再確認する。

検証状況：本文中のコード・実行結果・エラーメッセージはすべて Python 3.14.2（macOS）で実行して得た出力を貼っている。`err_no_decorator.py` のメモリアドレスのみ `0x...` と表記し、その旨を本文に明記している。`import_star.py` は `mymod.py` を別ファイルとして用意して実行確認済み（記事ではコメントで中身を示す形にしている）。
