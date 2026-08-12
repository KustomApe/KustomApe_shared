# Pythonのクラス変数とインスタンス変数の違い｜@classmethodとclsの意味（投稿前）

作成日：2026-07-30
公開先：Zenn
記事タイプ：動画連動（Python入門シリーズ 第42回「クラス変数とクラスメソッド」）
元素案：`Python入門_全50回_概要欄_投稿前.md` 第42回

## 未確定の項目（公開時に差し替え）

- `[第41回の動画ID]` / `[第42回の動画ID]`：本文末尾の動画URLと前の回のリンク
- `topics`：`["python", "beginner", "oop", "初心者"]` で仮置き。**投稿画面のサジェストで実在と表記を確認する**
- `published`：原稿段階は `false`。公開時に `true`
- スラッグ `python-class-variable-classmethod`：Zennリポジトリ内で重複していないか確認

## 1. タイトル案

**推奨：** 案1（「クラス変数 インスタンス変数 違い」と「classmethod」という2つの検索需要を1本で拾えるため）

| # | タイトル案 | 文字数 | 狙い |
|---|---|---|---|
| 1 | Pythonのクラス変数とインスタンス変数の違い｜@classmethodとclsの意味 | 39 | 検索狙い（2語） |
| 2 | クラス変数を共有して事故る話｜Pythonで気付きにくい落とし穴 | 30 | 事故起点 |
| 3 | @classmethod と @staticmethod はいつ使うのか｜Pythonの3種類のメソッド | 41 | 使い分け起点 |
| 4 | Pythonのclsとselfは何が違うのか | 19 | 疑問形・短い |

## 2. メタ情報

- スラッグ：`python-class-variable-classmethod`（33字・半角英小文字とハイフンのみ）
- ディスクリプション（116字）：Pythonのクラス変数とインスタンス変数の違いを、共有されることで起きる事故から解説します。`@classmethod` の `cls` の意味、`@staticmethod` の使いどころ、3種類のメソッドの使い分けまで実行結果つきで確認します。
- トピック：python / beginner / oop / 初心者（最大5個、上記の通り要確認）
- 想定読者：クラスの基本は書けるが、クラス変数とインスタンス変数の区別が曖昧な人。`@classmethod` を見かけて意味が分からなかった人
- 狙う検索語：`Python クラス変数` / `Python classmethod` / `Python cls self 違い` / `Python staticmethod` / `Python クラス変数 インスタンス変数 違い`

---

## 3. 本文（Zenn）

以下をそのまま `articles/python-class-variable-classmethod.md` に貼る。

`````markdown
---
title: "Pythonのクラス変数とインスタンス変数の違い｜@classmethodとclsの意味"
emoji: "🏷️"
type: "tech"
topics: ["python", "beginner", "oop", "初心者"]
published: false
---

クラス変数は、書き方だけなら5秒で覚わります。`__init__` の外に変数を置くだけです。

問題は**その後**です。ある日、片方のインスタンスに追加したはずのデータが、なぜか全部のインスタンスに入っている。原因が分からず、`print()` を撒いてやっと気付く。この事故はクラスを使い始めた人がかなりの確率で踏みます。

この記事では、クラス変数とインスタンス変数の違いを**その事故を再現しながら**確認します。あわせて `@classmethod` と `@staticmethod` を扱い、「3種類のメソッドをいつ使い分けるのか」の判断基準まで持ち帰れる形にします。

動画版（Python入門シリーズ 第42回）もあります。リンクは記事の最後に置いています。

## 前提

- この記事のコードは **Python 3.14.2** で実行結果を確認しています。文法自体は Python 3.8 以降であれば同じように動きます
- 第40回・第41回の内容（`class` の定義、`__init__`、`self`）を前提にしています
- 第26回の「デフォルト引数に可変オブジェクトを置く落とし穴」を知っていると、この回の落とし穴と同じ構造だと気付けます

## クラス変数を定義する

クラス変数は、`__init__` の外側、`class` のすぐ下に書きます。

```py:species.py
class Dog:
    species = "イヌ"

    def __init__(self, name):
        self.name = name

a = Dog("ポチ")
b = Dog("ハチ")
print(a.species, b.species, Dog.species)
print(a.name, b.name)
```

```
イヌ イヌ イヌ
ポチ ハチ
```

`species` はどのインスタンスから見ても同じ値です。しかも**インスタンスを1つも作らずに `Dog.species` で読める**のがポイントです。クラスそのものが持っている変数だからです。

一方 `name` はインスタンスごとに違います。こちらはインスタンス変数です。

### 書き分けの基準

| | 書く場所 | 誰のものか | 例 |
|---|---|---|---|
| クラス変数 | `class` の直下 | クラス全体で1つ | 消費税率、種族名、上限値、作った数 |
| インスタンス変数 | `__init__` の中（`self.` 付き） | インスタンスごとに1つ | 名前、メールアドレス、残高 |

判断はシンプルです。**「個体によって変わるか」**だけを考えます。犬の名前は個体で変わるのでインスタンス変数、犬という種族は変わらないのでクラス変数です。

```py:tax.py
class Product:
    tax_rate = 0.1

    def __init__(self, name, price):
        self.name = name
        self.price = price

    def price_with_tax(self):
        return int(self.price * (1 + Product.tax_rate))

p = Product("マウス", 1980)
print(p.price_with_tax())
```

```
2178
```

税率のような「全体で共通の設定値」は、クラス変数の代表的な使い方です。値を変えたいときに1か所で済みます。

## インスタンス変数との違い

ここから本題です。クラス変数への代入とインスタンス変数への代入は、**似た見た目で全く違う動作**をします。

まずクラス側を書き換えてみます。

```py:overwrite_class.py
class Dog:
    species = "イヌ"

    def __init__(self, name):
        self.name = name

a = Dog("ポチ")
b = Dog("ハチ")

Dog.species = "犬"
print(a.species, b.species)
```

```
犬 犬
```

`Dog.species` を変えたら、すでに作ってあったインスタンスの見え方も変わりました。両方とも同じ1つの変数を見ているからです。

次に、インスタンス側から代入してみます。

```py:overwrite_instance.py
class Dog:
    species = "イヌ"

    def __init__(self, name):
        self.name = name

a = Dog("ポチ")
b = Dog("ハチ")

a.species = "柴犬"
print(a.species, b.species, Dog.species)
print(a.__dict__)
print(b.__dict__)
```

```
柴犬 イヌ イヌ
{'name': 'ポチ', 'species': '柴犬'}
{'name': 'ハチ'}
```

**`a.species = ...` はクラス変数を書き換えていません。** `a` に `species` という**新しいインスタンス変数を作った**のです。

`__dict__` を見ると分かります。`a` には `species` が入りましたが、`b` には入っていません。`b.species` を読むと、インスタンスに無いのでクラスまで探しに行き、`"イヌ"` を見つけます。

### 属性を探す順番

Pythonが `a.species` を読むときの順番は決まっています。

1. インスタンス自身（`a.__dict__`）を探す
2. 無ければクラス（`Dog.__dict__`）を探す
3. 無ければ親クラスを探す（継承。第43回で扱います）
4. どこにも無ければ `AttributeError`

**読むときはクラスまで探しに行くが、書くときはインスタンスに作る。** この非対称さが、次の落とし穴の原因になります。

## 共有されることによる落とし穴

事故の再現です。「チーム」クラスにメンバーのリストを持たせます。

```py:team_bug.py
class Team:
    members = []

    def __init__(self, name):
        self.name = name

    def add(self, m):
        self.members.append(m)

t1 = Team("Aチーム")
t2 = Team("Bチーム")
t1.add("さとう")
print(t1.members, t2.members)
```

```
['さとう'] ['さとう']
```

**Aチームにだけ追加したのに、Bチームにも入っています。**

原因は `self.members.append(m)` です。ここは**代入していません**。`self.members` を読んで（＝クラス変数のリストを見つけて）、そのリストに追加しています。リストは1つしか存在しないので、全チームで共有されます。

:::message alert
`self.members = []` のような**代入**ならインスタンス変数が作られます。しかし `self.members.append(...)` は**読み取り＋変更**です。代入ではないのでインスタンス変数は作られず、クラス変数そのものが変更されます。

この区別が、クラス変数に絡む事故のほぼ全てです。**リストや辞書をクラス変数に置くときは、必ず「共有したいのか」を確認してください。**
:::

正しく書くとこうです。

```py:team_fixed.py
class Team:
    def __init__(self, name):
        self.name = name
        self.members = []

    def add(self, m):
        self.members.append(m)

t1 = Team("Aチーム")
t2 = Team("Bチーム")
t1.add("さとう")
print(t1.members, t2.members)
```

```
['さとう'] []
```

`__init__` の中で毎回新しいリストを作るので、インスタンスごとに別物になります。

**結論として、リスト・辞書・集合をクラス変数に置くのは、意図して全体で共有したいときだけにしてください。** 数値や文字列（変更できない型）なら、この事故は起きません。

## クラスメソッドとcls

「インスタンスの数を数える」という機能を考えます。数えた結果はクラス全体で1つなので、クラス変数に持たせます。

```py:count_bug.py
class User:
    count = 0

    def __init__(self, name):
        self.name = name
        self.count += 1

User("さとう")
User("たなか")
print(User.count)
```

```
0
```

増えていません。`self.count += 1` は `self.count = self.count + 1` なので、**代入**です。つまり各インスタンスに `count` が1つずつ作られただけで、クラス変数は0のままです。

`User.count += 1` と書けば意図通りになります。

```py:count_ok.py
class User:
    count = 0

    def __init__(self, name):
        self.name = name
        User.count += 1

User("さとう")
User("たなか")
print(User.count)
```

```
2
```

ここで「クラス変数を扱う専用のメソッド」が欲しくなります。それが `@classmethod` です。

```py:classmethod_basic.py
class User:
    count = 0

    def __init__(self, name):
        self.name = name
        User.count += 1

    @classmethod
    def how_many(cls):
        return cls.count

User("さとう")
User("たなか")
print(User.count, User.how_many())
```

```
2 2
```

ポイントは3つです。

- `@classmethod` を上に書く（デコレータと呼びます）
- 第1引数は `self` ではなく **`cls`**
- **インスタンスを作らずに `User.how_many()` で呼べる**

`cls` には**クラスそのもの**が入ります。`self` がインスタンスだったのに対して、`cls` はクラスです。名前は `cls` でなくても動きますが、`self` と同じく慣習として必ず `cls` と書きます。

### 実用例：別の形式からインスタンスを作る

`@classmethod` が一番よく使われるのは、**インスタンスの別の作り方を提供する**場面です。ファクトリメソッドと呼ばれます。

```py:from_csv.py
class User:
    count = 0

    def __init__(self, name):
        self.name = name
        User.count += 1

    @classmethod
    def from_csv(cls, line):
        name, email = line.split(",")
        u = cls(name)
        u.email = email
        return u

u = User.from_csv("さとう,taro@example.com")
print(u.name, u.email)
```

```
さとう taro@example.com
```

`cls(name)` が `User(name)` と同じ意味になっています。`__init__` は1つしか定義できないので、**「CSVの1行から作る」「辞書から作る」といった入口を増やしたいときに `@classmethod` を使う**わけです。

`cls` を使う理由は継承です。`User` を継承したクラスから呼んだとき、`cls` はその子クラスになります。

```py:cls_inherit.py
class Animal:
    def __init__(self, name):
        self.name = name

    @classmethod
    def create(cls, name):
        return cls(name)

class Dog(Animal):
    pass

d = Dog.create("ポチ")
print(type(d))
```

```
<class '__main__.Dog'>
```

`Animal.create` の中に書いてあるのは `cls(name)` だけですが、`Dog` から呼べば `Dog` のインスタンスが返ります。ここを `Animal(name)` と直接書いてしまうと、子クラスから呼んでも `Animal` が返ってしまいます。継承は第43回で詳しく扱います。

## スタティックメソッド

3つ目が `@staticmethod` です。`self` も `cls` も受け取りません。

```py:staticmethod.py
class Validator:
    @staticmethod
    def is_valid_email(s):
        return "@" in s

print(Validator.is_valid_email("taro@example.com"))
print(Validator.is_valid_email("example.com"))
```

```
True
False
```

インスタンスの状態もクラスの状態も使わない、**ただの関数**です。ではなぜクラスの中に入れるのか。理由は**関連する処理をまとめて置きたいから**です。

メールアドレスの検証は `User` に関係する処理なので、`User.is_valid_email(...)` と書けたほうが探しやすい。それだけの理由です。実際、モジュールの直下に普通の関数として置いても機能は同じです。

:::message
「`@staticmethod` を使うくらいなら普通の関数にすればいい」という意見も現場にはあります。実際その通りの場面が多いです。ただ、**そのクラスと強く結び付いた小さな処理**であれば、クラスの中に置いたほうが読み手が探しやすくなります。判断は「他の場所から単体で使いたいか」で決めると迷いません。
:::

## 使い分けの基準

3種類を1つの表にまとめます。

| | 第1引数 | 触れるもの | 呼び方 | 使う場面 |
|---|---|---|---|---|
| インスタンスメソッド | `self` | インスタンス変数・クラス変数 | `u.method()` | 個体のデータを使う処理（ほとんどがこれ） |
| クラスメソッド | `cls` | クラス変数のみ | `User.method()` | 全体の集計、別の作り方の提供 |
| スタティックメソッド | なし | どちらも触らない | `User.method()` | 関連するけど状態を使わない補助処理 |

迷ったときの手順はこうです。

1. **インスタンスのデータ（`self.○○`）を使うか？** → 使うなら普通のメソッド
2. **クラス変数を使うか、インスタンスを作って返すか？** → `@classmethod`
3. **どちらも使わないか？** → `@staticmethod`（または普通の関数）

**迷ったら普通のインスタンスメソッドで書いてください。** 実務のコードも9割以上はインスタンスメソッドです。`@classmethod` と `@staticmethod` は「必要になったときに使う」もので、最初から使い分けようとする必要はありません。

## クラスメソッドとインスタンスの数を数える実例

学んだことを1つに合わせます。作られたインスタンスの数を数え、上限を超えたら作れないようにします。

```py:seat.py
class Seat:
    capacity = 3
    reserved = 0

    def __init__(self, owner):
        if Seat.is_full():
            raise ValueError("満席です")
        self.owner = owner
        Seat.reserved += 1

    @classmethod
    def is_full(cls):
        return cls.reserved >= cls.capacity

    @classmethod
    def remaining(cls):
        return cls.capacity - cls.reserved

for name in ["さとう", "たなか", "すずき"]:
    Seat(name)
    print(f"{name} を予約しました（残り{Seat.remaining()}席）")

try:
    Seat("やまだ")
except ValueError as e:
    print(f"エラー: {e}")
```

```
さとう を予約しました（残り2席）
たなか を予約しました（残り1席）
すずき を予約しました（残り0席）
エラー: 満席です
```

`capacity` と `reserved` は全体で1つなのでクラス変数、`owner` は座席ごとに違うのでインスタンス変数。`is_full()` と `remaining()` はクラス変数だけを見るので `@classmethod`。第33回で扱った例外処理も組み合わせています。

**この判断ができるようになれば、クラス変数の使い方は身に付いたと言えます。**

## つまずきポイント

### インスタンスから代入してもクラス変数は変わらない

最も多い勘違いです。

```py:err_assign.py
class Dog:
    species = "イヌ"

a = Dog()
a.species = "柴犬"
print(Dog.species)
```

```
イヌ
```

`a` に新しいインスタンス変数が作られただけです。クラス変数を変えたいなら `Dog.species = "柴犬"` と書きます。

### TypeError: User.how_many() missing 1 required positional argument: 'cls'

`@classmethod` を書き忘れたときに出ます。

```py:err_forget_decorator.py
class User:
    count = 0

    def how_many(cls):
        return cls.count

print(User.how_many())
```

```
TypeError: User.how_many() missing 1 required positional argument: 'cls'
```

引数名が `cls` でも、`@classmethod` が無ければ普通のメソッドです。だから `self` の位置に何も渡されず怒られます。**デコレータを付け忘れていないか**を確認してください。

### TypeError: User.how_many() takes 0 positional arguments but 1 was given

逆に、`@classmethod` を付けたのに `cls` を書き忘れた場合です。

```py:err_no_cls.py
class User:
    count = 0

    @classmethod
    def how_many():
        return User.count

User.how_many()
```

```
TypeError: User.how_many() takes 0 positional arguments but 1 was given
```

渡された1個は `User` クラスそのものです。`def how_many(cls):` に直します。

### TypeError: Tool.double() missing 1 required positional argument: 'n'

`@staticmethod` なのに `self` を書いてしまった場合です。

```py:err_static_self.py
class Tool:
    @staticmethod
    def double(self, n):
        return n * 2

print(Tool.double(3))
```

```
TypeError: Tool.double() missing 1 required positional argument: 'n'
```

`@staticmethod` は何も自動で渡さないので、`3` が `self` に入ってしまい `n` が足りません。`self` を消します。

### 継承先でクラス変数に代入すると子クラス側に作られる

インスタンスとクラスの関係と全く同じことが、親クラスと子クラスの間でも起きます。

```py:err_inherit.py
class Animal:
    count = 0

class Dog(Animal):
    pass

Dog.count += 1
print(Animal.count, Dog.count)
```

```
0 1
```

`Dog.count += 1` は「`Animal.count` を読んで、`Dog` に `count` を作って代入」という動きになります。親側は0のままです。全体で1つのカウンタにしたいなら、親クラス名を明示して `Animal.count += 1` と書きます。

### クラスメソッドはインスタンスからも呼べる

これはエラーではありませんが、知らないと混乱します。

```py:from_instance.py
class User:
    count = 0

    @classmethod
    def how_many(cls):
        return cls.count

u = User()
print(u.how_many())
```

```
0
```

インスタンス経由でも呼べます。ただし `cls` に入るのは `u` ではなく `User` クラスです。**読み手が誤解するので、クラスメソッドはクラス名から呼ぶ**のが基本です。

## まとめ

- クラス変数は `class` の直下に書き、クラス全体で1つ。インスタンス変数は `__init__` の中で `self.` を付けて書き、個体ごとに1つ
- 判断基準は「個体によって変わるか」だけ。変わらないならクラス変数
- 属性を**読む**ときはインスタンス → クラス → 親クラスの順に探す。**書く**ときはインスタンスに作られる
- `self.list.append(...)` は代入ではないので、クラス変数のリストを全インスタンスで共有してしまう。**リスト・辞書・集合をクラス変数に置くのは意図して共有したいときだけ**
- `self.count += 1` はクラス変数を増やさない。`User.count += 1` と書く
- `@classmethod` の第1引数は `cls` でクラスそのものが入る。全体の集計と、`from_csv()` のような別の作り方の提供に使う
- `@staticmethod` は `self` も `cls` も受け取らない。関連はあるが状態を使わない補助処理に使う
- 3種類のうち実務で圧倒的に多いのはインスタンスメソッド。**迷ったら `self` で書く**

次回は「クラスの継承」です。似たクラスを何個もコピペで作らずに済ませる仕組みで、オブジェクト指向の中心にある考え方です。今回出てきた `cls` の意味も、継承を知るとさらにはっきりします。

手元では、`Seat` クラスの `capacity` を子クラスで変えてみてください。`class VIPSeat(Seat): capacity = 10` と書いたとき、`Seat.remaining()` と `VIPSeat.remaining()` がどうなるかを予想してから実行すると、クラス変数の探し方が体で分かります。

## 参考・関連

Python公式ドキュメント（クラスとインスタンス変数）：

https://docs.python.org/ja/3/tutorial/classes.html#class-and-instance-variables

Python公式ドキュメント（classmethod）：

https://docs.python.org/ja/3/library/functions.html#classmethod

動画版（Python入門シリーズ 第42回「クラス変数とクラスメソッド」）：

https://youtu.be/[第42回の動画ID]

前の回（第41回「`__init__`・属性・メソッド」）：

https://youtu.be/[第41回の動画ID]

シリーズ再生リスト（Python入門 全50話）：

https://www.youtube.com/playlist?list=PLtlAG5kWrwM6D_veosgb_I6aqy1XZ-zP8
`````

---

## 4. 動画版との対応（内部メモ・記事には載せない）

| 動画の章 | 記事のH2 |
|---|---|
| クラス変数を定義する | クラス変数を定義する（H3で書き分けの基準の表） |
| インスタンス変数との違い | インスタンス変数との違い（H3で属性を探す順番） |
| 共有されることによる落とし穴 | 共有されることによる落とし穴（`Team` の事故を再現） |
| クラスメソッドとcls | クラスメソッドとcls（H3でファクトリメソッド、継承時の `cls`） |
| スタティックメソッド | スタティックメソッド |
| 使い分けの基準 | 使い分けの基準（3種類の比較表＋判断手順） |
| まとめ | クラスメソッドとインスタンスの数を数える実例 ＋ つまずきポイント ＋ まとめ |

記事だけの追加要素：`__dict__` を表示して「インスタンス側に作られている」ことを可視化、`self.count += 1` が増えない実演、`Seat` クラスの総合例（第33回の例外処理と組み合わせ）、「つまずきポイント」6件。特に「継承先でクラス変数に代入すると子クラス側に作られる」は第43回への橋渡しとして入れている。

検証状況：本文中のコード・実行結果・エラーメッセージはすべて Python 3.14.2（macOS）で実行して得た出力を貼っている。非決定的な出力を含むコードは無い。
