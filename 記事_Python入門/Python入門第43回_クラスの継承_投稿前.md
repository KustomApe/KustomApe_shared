# Pythonのクラス継承とsuper()を、動くコードで理解する（投稿前）

作成日：2026-07-29
公開先：Zenn
記事タイプ：動画連動（Python入門シリーズ 第43回「クラスの継承」）
元素案：`20260726_Python入門_全50回_概要欄_投稿前.md` 第43回 ／ `20260726_Python入門_クラスの継承_概要欄_投稿前.md`

## 未確定の項目（公開時に差し替え）

- `[第43回の動画ID]`：本文末尾の動画URL。第43回の公開後に差し替える
- `emoji`：`🐕` で仮置き。シリーズで絵文字の付け方を統一するなら合わせる
- `topics`：`["python", "beginner", "oop", "class"]` で仮置き。**投稿画面のトピック候補（サジェスト）で実在と表記を確認してから確定する**
- `published`：原稿段階は `false`。公開時に `true`
- スラッグ `python-class-inheritance-super`：Zennリポジトリ内で重複していないか確認する
- サンプルコード置き場：Python入門シリーズのサンプルコードは未作成（`PR業務/成果物/Python入門_全50回_サンプルコード/` が無い）。用意する場合は本文末尾にリンク行を追加する。この記事のコードは記事内で完結しているため、無くても公開できる
- 前後回（第42回・第44回）の記事版は未作成。公開したら「関連」に内部リンクを追加する

---

## 1. タイトル案

**推奨：** 案1（「Python クラス 継承」「super()」という検索語をそのまま含み、「動くコード」で記事の性格が伝わるため）

| # | タイトル案 | 文字数 | 狙い |
|---|---|---|---|
| 1 | Pythonのクラス継承とsuper()を、動くコードで理解する | 32 | 検索狙い。主要キーワード2つを前半に配置 |
| 2 | Pythonの継承入門｜親クラス・子クラス・オーバーライドの書き方 | 33 | 概念理解狙い。用語を知らない層が目次代わりに読める |
| 3 | super().\_\_init\_\_()を書き忘れるとAttributeErrorになる理由 | 44 | エラー起点。実際に詰まって検索した人を拾う |
| 4 | 似たクラスをコピペで増やすのをやめる｜Pythonのクラス継承 | 31 | 悩み起点。継承という言葉に辿り着いていない層向け |

## 2. メタ情報

- スラッグ：`python-class-inheritance-super`（30字・半角英小文字とハイフンのみ）
- ディスクリプション（111字）：Pythonのクラス継承を、コードの重複が起きている状態から出発して解説します。親クラスと子クラスの書き方、メソッドのオーバーライド、super()の役割、isinstance()での確認までを実行結果つきで追いかけます。
- トピック：python / beginner / oop / class（最大5個、上記の通り要確認）
- 想定読者：クラスと `__init__` は書けるが、継承と `super()` で止まっている人
- 狙う検索語：`Python 継承` / `Python super()` / `Python クラス 継承 書き方` / `super().__init__ 意味`

---

## 3. 本文（Zenn）

以下をそのまま `articles/python-class-inheritance-super.md` に貼る。

`````markdown
---
title: "Pythonのクラス継承とsuper()を、動くコードで理解する"
emoji: "🐕"
type: "tech"
topics: ["python", "beginner", "oop", "class"]
published: false
---

クラスの書き方は覚えたのに、似たようなクラスをコピペで2つ3つと増やしてしまう。`super()` は見かけるけれど、何をしているのか説明できない。継承はそのあたりで止まりやすいところです。

この記事では、コードが重複している状態から出発して、親クラスと子クラスの書き方、メソッドのオーバーライド、`super()` の役割、`isinstance()` での確認までを、実行結果つきで順番に追いかけます。読み終わると、`super().__init__()` が何を呼んでいるのかを自分の言葉で説明できるようになります。

動画版（Python入門シリーズ 第43回）もあります。リンクは記事の最後に置いています。

## 前提

- この記事のコードは **Python 3.14.2** で実行結果を確認しています
- Python 3.8以降であれば同じように動きます。ただしエラーメッセージの文面はバージョンによって多少変わります
- クラスの定義・`__init__`・インスタンス変数までは分かっている前提で進めます

## 継承を使わないとコードはどうなるか

犬と猫を扱うプログラムを、継承を使わずに書いてみます。

```py:no_inheritance.py
class Dog:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        return f"{self.name}（{self.age}歳）です"

    def speak(self):
        return "ワン"


class Cat:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        return f"{self.name}（{self.age}歳）です"

    def speak(self):
        return "ニャー"


dog = Dog("ポチ", 3)
cat = Cat("タマ", 5)

print(dog.introduce())
print(dog.speak())
print(cat.introduce())
print(cat.speak())
```

```
ポチ（3歳）です
ワン
タマ（5歳）です
ニャー
```

動きます。ただ、`__init__` と `introduce` が2つのクラスで完全に同じです。違うのは `speak` の戻り値だけ。

このまま鳥・馬・魚と増やしていくと、同じ `__init__` がクラスの数だけ並びます。困るのは書く手間よりも、**あとから直すとき**です。`introduce` の表示を「ポチ（3歳）です」から「名前：ポチ／年齢：3」に変えたくなったら、全部のクラスを同じように直す必要があります。1つ直し忘れると、その動物だけ表示が違う、という形でバグになります。

共通部分を1か所にまとめる仕組みが継承です。

## 親クラスと子クラスの書き方

共通する部分を `Animal` クラスにまとめ、`Dog` と `Cat` はそれを引き継ぎます。書き方は `class 子クラス名(親クラス名):` です。

```py:inheritance.py
class Animal:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        return f"{self.name}（{self.age}歳）です"

    def speak(self):
        return "……"


class Dog(Animal):
    def speak(self):
        return "ワン"


class Cat(Animal):
    def speak(self):
        return "ニャー"


dog = Dog("ポチ", 3)
cat = Cat("タマ", 5)

print(dog.introduce())
print(dog.speak())
print(cat.introduce())
print(cat.speak())
```

```
ポチ（3歳）です
ワン
タマ（5歳）です
ニャー
```

出力は継承を使わなかったときと同じです。しかし `Dog` と `Cat` からは `__init__` も `introduce` も消えました。

`Dog` に `__init__` は書いていないのに `Dog("ポチ", 3)` が動くのは、`Dog` に無いものは親の `Animal` から探されるからです。`dog.introduce()` も同じで、`Dog` に無いので `Animal` の `introduce` が使われます。

`Animal` を **親クラス（スーパークラス、基底クラス）**、`Dog` や `Cat` を **子クラス（サブクラス、派生クラス）** と呼びます。記事や書籍によって呼び方が違うだけで、指しているものは同じです。

### 子クラスだけにメソッドを追加する

引き継ぐだけでなく、その子クラスにしかない機能を足せます。

```py:own_method.py
class Animal:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        return f"{self.name}（{self.age}歳）です"


class Dog(Animal):
    def speak(self):
        return "ワン"

    def fetch(self, item):
        return f"{self.name}は{item}を取ってきた"


class Cat(Animal):
    def speak(self):
        return "ニャー"


dog = Dog("ポチ", 3)
print(dog.fetch("ボール"))
```

```
ポチはボールを取ってきた
```

`fetch` の中で `self.name` が使えている点に注目してください。`name` を作っているのは親の `__init__` ですが、子クラスのメソッドからも普通に参照できます。インスタンスは1つで、そこに `name` が入っているだけだからです。

一方、`fetch` は `Dog` にしかないので、`Cat` からは呼べません。**引き継がれるのは親から子への一方向だけ**です。

## メソッドのオーバーライドで親の処理を上書きする

親から引き継いだメソッドを、子クラスで書き直すことができます。これをオーバーライドと呼びます。特別な構文はなく、**親と同じ名前のメソッドを子クラスで定義するだけ**です。

```py:override.py
class Animal:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        return f"{self.name}（{self.age}歳）です"


class Dog(Animal):
    def introduce(self):
        return f"わたしは犬の{self.name}、{self.age}歳です"


animal = Animal("なにか", 1)
dog = Dog("ポチ", 3)

print(animal.introduce())
print(dog.introduce())
```

```
なにか（1歳）です
わたしは犬のポチ、3歳です
```

`Animal` の `introduce` はそのまま残っていて、`Dog` のインスタンスから呼んだときだけ子クラスの定義が使われます。親を書き換えているわけではありません。

さきほどの `speak` も、実はオーバーライドの例でした。`Animal.speak` の `"……"` を、`Dog` が `"ワン"` で上書きしていたということです。

## super()で親クラスの\_\_init\_\_とメソッドを呼び出す

オーバーライドすると親の処理は消えます。しかし実際には「**親の処理をやったうえで、さらに追加したい**」場面がほとんどです。

たとえば `Dog` に犬種（`breed`）を持たせたいとします。`Dog` で `__init__` を定義すると親の `__init__` は使われなくなるので、`name` と `age` の代入も自分で書き直すことになります。それでは共通化した意味がありません。

ここで使うのが `super()` です。**`super()` は「親クラスとしての自分」を返す関数**で、`super().メソッド名()` の形で親側の処理を呼べます。

```py:use_super.py
class Animal:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        return f"{self.name}（{self.age}歳）です"


class Dog(Animal):
    def __init__(self, name, age, breed):
        super().__init__(name, age)
        self.breed = breed

    def introduce(self):
        return super().introduce() + f" 犬種は{self.breed}です"


dog = Dog("ポチ", 3, "柴犬")
print(dog.introduce())
print(dog.name, dog.age, dog.breed)
```

```
ポチ（3歳）です 犬種は柴犬です
ポチ 3 柴犬
```

やっていることを分解すると、こうなります。

- `super().__init__(name, age)` … 親の `__init__` に `name` と `age` を渡して、代入処理を任せる
- `self.breed = breed` … `Dog` に固有の属性だけを自分で追加する
- `super().introduce()` … 親の `introduce` が作った文字列を受け取り、その後ろに犬種を足す

`super().__init__()` を「おまじない」として覚えている状態から抜けるには、**親クラスの `__init__` を、引数を渡して呼んでいるだけ**だと捉え直すのが早道です。呼ばなければ親の代入処理は実行されません（次の章のエラーがこれです）。

:::details 多重継承とMRO（いまは読み飛ばして構いません）
Pythonは親クラスを複数持てます。このとき、同じ名前のメソッドがどちらにもあると、**先に書いたほうが優先**されます。

```py:mro.py
class Walkable:
    def move(self):
        return "歩く"


class Swimmable:
    def move(self):
        return "泳ぐ"


class Duck(Walkable, Swimmable):
    pass


duck = Duck()
print(duck.move())
print([cls.__name__ for cls in Duck.__mro__])
```

```
歩く
['Duck', 'Walkable', 'Swimmable', 'object']
```

`__mro__` に出ている順番が、Pythonがメソッドを探す順番です。これをMRO（Method Resolution Order）と呼びます。`super()` が呼ぶ「親」も、この順番で決まります。

多重継承は継承関係が複雑になりやすく、順番によっては後述のMROエラーも起きます。入門段階では「親は1つ」で書いておくのが無難です。
:::

## isinstance()とissubclass()で継承関係を調べる

そのオブジェクトがどのクラスに属するかは `isinstance()` で調べられます。

```py:check.py
class Animal:
    pass


class Dog(Animal):
    pass


dog = Dog()

print(isinstance(dog, Dog))
print(isinstance(dog, Animal))
print(isinstance(dog, str))

print(issubclass(Dog, Animal))
print(issubclass(Animal, Dog))

print(type(dog) is Dog)
print(type(dog) is Animal)
```

```
True
True
False
True
False
True
False
```

ポイントは3行目までの結果です。`dog` は `Dog` から作ったインスタンスですが、`isinstance(dog, Animal)` も `True` になります。**子クラスのインスタンスは、親クラスの一員としても扱われる**ということです。

`issubclass()` はクラス同士の関係を調べます。`Dog` は `Animal` の子なので `True`、逆向きは `False` です。

最後の `type(dog) is Animal` が `False` になっている点は、`isinstance` との違いとして押さえておくと役に立ちます。`type()` での比較は継承関係を見ないため、親クラスで受け取る書き方をしているコードでは意図しない結果になります。**型を判定したい場面では `isinstance()` を使う**のが基本です。

## つまずきポイント

継承で実際に出やすいエラーを4つ挙げます。エラーメッセージの文面はPythonのバージョンによって多少変わります（以下は3.14.2の実行結果です）。

### AttributeError: 'Dog' object has no attribute 'name'

子クラスで `__init__` を定義したのに、`super().__init__()` を呼んでいないときに出ます。

```py
class Dog(Animal):
    def __init__(self, name, age, breed):
        self.breed = breed  # 親の__init__を呼んでいない


dog = Dog("ポチ", 3, "柴犬")
print(dog.name)
```

```
AttributeError: 'Dog' object has no attribute 'name'
```

`name` を代入しているのは親の `__init__` です。子で `__init__` を定義すると親のものは自動では実行されないため、`self.name` はどこにも作られていません。`super().__init__(name, age)` を先頭に足せば解決します。

引数として `name` を受け取っていることと、`self.name` が存在することは別の話だ、と切り分けて考えてください。

### TypeError: Animal.\_\_init\_\_() takes 3 positional arguments but 4 were given

`super().__init__()` に、子クラス固有の引数まで渡してしまったときに出ます。

```py
class Dog(Animal):
    def __init__(self, name, age, breed):
        super().__init__(name, age, breed)  # breedは親が受け取れない
        self.breed = breed
```

```
TypeError: Animal.__init__() takes 3 positional arguments but 4 were given
```

`Animal.__init__` が受け取れるのは `self` と `name` と `age` の3つです。`breed` は `Animal` の知らない引数なので、親には渡さず子で代入します。

メッセージの「3 arguments」に `self` が含まれている点に注意してください。定義側で書いた引数の数と、メッセージの数が1つずれて見えるのはこのためです。

### AttributeError: 'Cat' object has no attribute 'fetch'

子クラスで定義したメソッドを、別の子クラスや親クラスから呼ぼうとしたときに出ます。

```py
cat = Cat("タマ", 5)
print(cat.fetch("ボール"))
```

```
AttributeError: 'Cat' object has no attribute 'fetch'
```

`fetch` は `Dog` にしかありません。継承は親から子への一方向で、`Dog` と `Cat` は互いに何も共有していません。両方から使いたいなら、`fetch` を親の `Animal` に移します。

### TypeError: Cannot create a consistent method resolution order (MRO)

多重継承で、親クラスを書く順番に矛盾があるときに出ます。

```py
class A:
    pass


class B(A):
    pass


class C(A, B):  # AがBより先に来ている
    pass
```

```
TypeError: Cannot create a consistent method resolution order (MRO) for bases A, B
```

`B` は `A` の子なので、探索順は必ず `B` → `A` になります。ところが `C(A, B)` は `A` を先に探せと指定していて、両立しません。`class C(B, A):` と書けば通ります。

入門のうちは、このエラーが出たら多重継承をやめて設計を見直す、という判断でも構いません。

## まとめ

- 継承は、複数のクラスに共通する処理を親クラス1か所にまとめる仕組み。`class 子(親):` と書く
- 子クラスに無いメソッドや属性は、親クラスから探される
- 親と同じ名前のメソッドを子で定義すると上書きされる（オーバーライド）
- `super()` は親クラスとしての自分を返す。`super().__init__()` は親の初期化処理を呼んでいるだけで、書かなければ親の代入は実行されない
- `isinstance()` は継承関係を見る。`type()` での比較は見ない

次は、手元のコードでコピペになっているクラスを1組だけ探して、共通部分を親クラスに抜き出してみてください。`super().__init__()` を意図的に消してエラーを出してみると、何をしている行なのかが体感で分かります。

## 参考・関連

Python公式ドキュメント：

https://docs.python.org/ja/3/tutorial/classes.html#inheritance

動画版（Python入門シリーズ 第43回「クラスの継承」）：

https://youtu.be/[第43回の動画ID]

シリーズ再生リスト（Python入門 全50話）：

https://www.youtube.com/playlist?list=PLtlAG5kWrwM6D_veosgb_I6aqy1XZ-zP8
`````

---

## 4. 動画版との対応（内部メモ・記事には載せない）

動画の章立てをそのまま記事のH2にせず、検索語ベースに組み替えている。対応関係は以下。

| 動画の章 | 記事のH2 |
|---|---|
| 継承を使わないとどうなるか（コードの重複問題） | 継承を使わないとコードはどうなるか |
| 親クラスと子クラスを作ってみる | 親クラスと子クラスの書き方 |
| 子クラスに独自のメソッドを追加する | 同上（H3「子クラスだけにメソッドを追加する」に格納） |
| メソッドのオーバーライド | メソッドのオーバーライドで親の処理を上書きする |
| super()で親クラスを呼び出す | super()で親クラスの\_\_init\_\_とメソッドを呼び出す |
| 継承関係を確認する（isinstance / issubclass） | isinstance()とissubclass()で継承関係を調べる |
| 多重継承とMROの注意点 | 上記内の `:::details` ＋「つまずきポイント」のMROエラー |
| まとめ | まとめ |

記事だけの追加要素：「つまずきポイント」4件（エラーメッセージ原文つき）。検索流入を狙う目的で、動画には無いセクションとして足している。動画で解説していない内容を「動画で解説しています」とは書いていない。

コードは全て Python 3.14.2 で実行し、記事内の実行結果は実際の出力を貼っている（エラーメッセージ含む）。
