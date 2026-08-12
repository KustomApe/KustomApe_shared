# 【実践】Pythonのクラスで在庫管理を作る｜責務の分け方から設計する（投稿前）

作成日：2026-07-30
公開先：Zenn
記事タイプ：動画連動（Python入門シリーズ 第46回「【実践】クラスで在庫管理を作る」）
元素案：`Python入門_全50回_概要欄_投稿前.md` 第46回

## 未確定の項目（公開時に差し替え）

- `[第45回の動画ID]` / `[第46回の動画ID]`：本文末尾の動画URLと前の回のリンク
- `topics`：`["python", "beginner", "oop", "初心者"]` で仮置き。**投稿画面のサジェストで実在と表記を確認する**
- `published`：原稿段階は `false`。公開時に `true`
- スラッグ `python-oop-inventory-app`：Zennリポジトリ内で重複していないか確認
- 完成コードをGitHubに置く場合、記事末尾にリポジトリURLの行を追加する（現状は記事内に全文掲載のみ）

## 1. タイトル案

**推奨：** 案1（「Python クラス 実践」「クラス 設計」の検索を拾い、この回の主題が文法ではなく設計であることを示せるため）

| # | タイトル案 | 文字数 | 狙い |
|---|---|---|---|
| 1 | 【実践】Pythonのクラスで在庫管理を作る｜責務の分け方から設計する | 34 | 検索狙い＋主題の明示 |
| 2 | クラスの文法は分かったが設計ができない人へ｜在庫管理アプリを作る | 32 | 悩み起点 |
| 3 | Pythonのオブジェクト指向を全部使う｜在庫管理アプリの作り方 | 30 | 総合性 |
| 4 | 何をクラスにするか｜Pythonで在庫管理を設計する手順 | 26 | 判断基準起点 |

## 2. メタ情報

- スラッグ：`python-oop-inventory-app`（24字・半角英小文字とハイフンのみ）
- ディスクリプション（118字）：Pythonのクラスで在庫管理アプリを作ります。何をクラスにするかの判断、商品クラスと在庫管理クラスへの責務の分け方、コンポジション、継承での種類追加、自作例外、JSONでの永続化までを実行結果つきで組み立てます。
- トピック：python / beginner / oop / 初心者（最大5個、上記の通り要確認）
- 想定読者：クラスの文法は分かったが設計ができない人。学んだオブジェクト指向を実際に使ってみたい人。ポートフォリオの題材を探している人
- 狙う検索語：`Python クラス 実践` / `Python クラス設計` / `Python オブジェクト指向 サンプル` / `Python 在庫管理` / `Python コンポジション`

---

## 3. 本文（Zenn）

以下をそのまま `articles/python-oop-inventory-app.md` に貼る。

`````markdown
---
title: "【実践】Pythonのクラスで在庫管理を作る｜責務の分け方から設計する"
emoji: "📦"
type: "tech"
topics: ["python", "beginner", "oop", "初心者"]
published: false
---

クラスの文法を覚えても、いざ何かを作ろうとすると手が止まります。

`class` の書き方は分かる。`__init__` も `self` も継承も分かる。でも**「このアプリで何をクラスにすればいいのか」**が分からない。文法書には書いていない部分です。

この記事では在庫管理アプリを作りますが、主題は文法ではありません。**設計の判断をどう下すか**です。「まず辞書で書いてみて、どこが辛くなったらクラスにするのか」「1つのクラスに詰め込むか2つに分けるか」といった判断を、実際に手を動かしながら決めていきます。

第40回から第45回までのオブジェクト指向をすべて使います。完成コードは記事内に全文掲載しています。

動画版（Python入門シリーズ 第46回）もあります。リンクは記事の最後に置いています。

## 前提

- この記事のコードは **Python 3.14.2** で実行結果を確認しています。文法自体は Python 3.8 以降であれば同じように動きます
- 使う知識：クラス（第40〜42回）／継承（第43回）／特殊メソッド（第44回）／プロパティ（第45回）／例外処理（第33〜34回）／JSON（第37回）／モジュール（第38回）
- 外部ライブラリは使いません。標準ライブラリの `json` のみ使います
- ファイルは `inventory.py` と `main.py` の2つを同じフォルダに作ります

## 作るものと設計を考える

### 仕様を決める

作るのはコマンドラインの在庫管理です。必要な機能を先に書き出します。

- 商品を登録する（商品名・価格・在庫数）
- 入荷する（在庫を増やす）
- 出荷する（在庫を減らす。足りなければエラー）
- 在庫一覧と在庫金額の合計を表示する
- 在庫が少ない商品を抽出する
- ファイルに保存して、次回起動時に読み込む

### まず辞書で書いてみる

いきなりクラスを設計しません。**第24回でやったように辞書とリストで書いてみて、辛くなる場所を確認します。**

```py:dict_version.py
products = [
    {"name": "マウス", "price": 1980, "stock": 5},
    {"name": "キーボード", "price": 4800, "stock": 2},
]

def ship(products, name, n):
    for p in products:
        if p["name"] == name:
            if p["stock"] < n:
                print("在庫不足")
                return
            p["stock"] -= n
            return
    print("見つかりません")

ship(products, "マウス", 3)
print(products)
```

```
[{'name': 'マウス', 'price': 1980, 'stock': 2}, {'name': 'キーボード', 'price': 4800, 'stock': 2}]
```

動きます。機能としてはこれで足ります。では何が辛いのか。

```py:dict_problem.py
products[0]["stock"] = -100
print(products[0])
```

```
{'name': 'マウス', 'price': 1980, 'stock': -100}
```

**在庫がマイナスの商品が作れてしまいます。** `ship()` にチェックを入れても、直接代入されたら意味がありません。第45回で見た問題そのものです。

辛い点をまとめると3つです。

1. **不正な状態を防げない。** 在庫マイナス、価格0円、キーの打ち間違い（`"stok"`）が全部通る
2. **データと処理が離れている。** `ship()` は商品の中身を知り尽くしているのに、別の場所に書かれている
3. **探すコードが毎回出てくる。** 「名前で商品を見つける」ループを、機能を追加するたびに書く

**この3つが揃ったらクラスにする合図です。**

### 何をクラスにするか

判断の手順は2ステップです。

**手順1：名詞を書き出す。** 仕様の文章から名詞を拾います。「商品」「在庫」「価格」「在庫数」「一覧」。

**手順2：「それ自身が状態を持ち、その状態を使う処理があるか」を問う。**

| 名詞 | 状態を持つか | 処理があるか | 判定 |
|---|---|---|---|
| 商品 | 名前・価格・在庫数 | 入荷、出荷、在庫金額の計算 | **クラスにする** |
| 在庫（全体） | 商品の集まり | 登録、検索、合計、保存 | **クラスにする** |
| 価格 | 数値だけ | 特になし | 属性でよい |
| 在庫数 | 数値だけ | 特になし | 属性でよい |
| 一覧 | 商品の集まり | 在庫全体と同じ | 在庫クラスに含める |

**クラスは2つ**という結論になります。`Product`（商品1件）と `Inventory`（在庫全体）です。

### なぜ2つに分けるのか

「`Inventory` だけでよくないか」と思うところです。ここが設計の核心なので、判断基準を明確にします。

**それぞれが答えるべき質問が違うからです。**

- `Product` が答える質問：「この商品の在庫は足りるか」「この商品の在庫金額はいくらか」
- `Inventory` が答える質問：「マウスという商品はどこか」「全部の在庫金額はいくらか」「在庫が少ない商品はどれか」

1つの商品だけを見て答えられることは `Product` に、全体を見ないと答えられないことは `Inventory` に置きます。これが**責務の分割**です。

分けておくと、あとで「商品の種類を増やす」（＝継承）が `Product` 側だけで済みます。逆に「保存形式をCSVに変える」は `Inventory` 側だけで済みます。**変更の影響範囲が閉じる**のが、分けることの実利です。

## 商品クラスを作る

`Product` から作ります。まず素直な形です。

```py:product_v1.py
class Product:
    def __init__(self, name, price, stock=0):
        self.name = name
        self.price = price
        self.stock = stock

    def __str__(self):
        return f"{self.name}：{self.price:,}円（在庫{self.stock}個）"

    def __repr__(self):
        return f"Product(name={self.name!r}, price={self.price}, stock={self.stock})"

    @property
    def stock_value(self):
        return self.price * self.stock

p = Product("マウス", 1980, 5)
print(p)
print(repr(p))
print(p.stock_value)
```

```
マウス：1,980円（在庫5個）
Product(name='マウス', price=1980, stock=5)
9900
```

第44回の `__str__` と `__repr__`、第45回の `@property` をそのまま使っています。`stock_value`（在庫金額）は計算で求まる値なので `@property` にしました。

### 在庫を守る

まだ `p.stock = -100` が通ります。ここを塞ぎます。在庫数は「メソッド経由でしか変えられない」形にします。

```py:product_v2.py
class OutOfStockError(Exception):
    pass


class Product:
    def __init__(self, name, price, stock=0):
        self.name = name
        self.price = price
        self._stock = stock

    def __str__(self):
        return f"{self.name}：{self.price:,}円（在庫{self._stock}個）"

    @property
    def stock(self):
        return self._stock

    def add_stock(self, n):
        if n <= 0:
            raise ValueError("入荷数は1以上で指定してください")
        self._stock += n

    def ship(self, n):
        if n <= 0:
            raise ValueError("出荷数は1以上で指定してください")
        if n > self._stock:
            raise OutOfStockError(
                f"{self.name}の在庫が足りません（在庫{self._stock}個・要求{n}個）"
            )
        self._stock -= n


p = Product("マウス", 1980, 5)
p.add_stock(3)
print(p)
p.ship(6)
print(p)

try:
    p.ship(10)
except OutOfStockError as e:
    print(f"OutOfStockError: {e}")

try:
    p.add_stock(0)
except ValueError as e:
    print(f"ValueError: {e}")

print(p.stock)
```

```
マウス：1,980円（在庫8個）
マウス：1,980円（在庫2個）
OutOfStockError: マウスの在庫が足りません（在庫2個・要求10個）
ValueError: 入荷数は1以上で指定してください
2
```

設計上の判断が3つ入っています。

- **`stock` は `@property` で読み取り専用にした。** setter を作らないことで、代入という入口を消しています。第45回の応用です
- **変更は `add_stock()` と `ship()` に限定した。** 名前が業務の言葉になっているので、読む側は何が起きるか分かります
- **例外を投げて `print` はしない。** 「在庫不足でした」と表示するかログに残すかは、呼び出す側が決めることです。`Product` は事実を報告するだけにします

:::message
`print("在庫不足")` で済ませると、この処理をWebアプリやバッチから使えなくなります。第34回で扱った「例外は状況を報告する手段」という考え方が、ここで効いてきます。
:::

## 在庫管理クラスを作る

次に `Inventory` です。**商品をどう保持するか**が最初の判断です。

リストにすると「名前で探す」ループを毎回書くことになります。第20回・第21回で扱った通り、**キーで引くなら辞書**です。商品名をキーにします。

```py:inventory_v1.py
class Inventory:
    def __init__(self):
        self._products = {}

    def __len__(self):
        return len(self._products)

    def __contains__(self, name):
        return name in self._products

    def register(self, product):
        if product.name in self._products:
            raise InventoryError(f"{product.name}は既に登録されています")
        self._products[product.name] = product

    def get(self, name):
        if name not in self._products:
            raise ProductNotFoundError(f"{name}は登録されていません")
        return self._products[name]
```

`__len__` と `__contains__` を実装したので、`len(inv)` と `"マウス" in inv` が使えます。第44回の特殊メソッドが、こういう場面で効きます。

### 集計を @property にする

```py:inventory_v2.py
    @property
    def total_value(self):
        return sum(p.stock_value for p in self._products.values())

    def low_stock(self, threshold=3):
        return [p for p in self._products.values() if p.stock <= threshold]
```

`total_value` は**全商品の `stock_value` を合計する**だけです。個々の計算は `Product` に任せています。これが責務を分けた効果です。もし `Inventory` の中で `p.price * p.stock` と書いていたら、価格計算のルールが2か所に散ります。

`low_stock()` は第23回のリスト内包表記です。`threshold` にデフォルト値を付けたので、`inv.low_stock()` と `inv.low_stock(5)` の両方で呼べます（第26回）。

### 委譲する

`Inventory` から在庫を動かすメソッドも用意します。

```py:inventory_v3.py
    def add_stock(self, name, n):
        self.get(name).add_stock(n)

    def ship(self, name, n):
        self.get(name).ship(n)
```

1行だけです。**商品を探して、あとは `Product` に丸投げしています。** これを**委譲**と呼びます。

在庫数を減らすロジックは `Product.ship()` にしかありません。`Inventory` は「どの商品か」を解決するだけです。役割が重なっていないので、在庫のルールを変えたいときに直す場所は1か所です。

## クラスを組み合わせる

ここまでの関係を整理します。`Inventory` が `Product` を**持っている**（has-a）関係です。これを**コンポジション**と呼びます。

継承（is-a）との違いはこうです。

| | 関係 | 例 |
|---|---|---|
| 継承 | 〜の一種である（is-a） | 生鮮食品**は**商品**の一種** |
| コンポジション | 〜を持っている（has-a） | 在庫管理**は**商品**を持っている** |

在庫管理は商品の一種ではないので、`class Inventory(Product)` は誤りです。**「一種か、持っているか」で日本語にしてみると、ほぼ間違えません。**

`Inventory` にレポート機能を足して、通しで動かします。

```py:report.py
    def report(self):
        lines = [
            f"登録商品数：{len(self)}件",
            f"在庫金額の合計：{self.total_value:,}円",
        ]
        for p in self._products.values():
            lines.append(f"  - {p}")
        return "\n".join(lines)
```

`f"  - {p}"` の `{p}` が `Product.__str__()` を呼びます。**`Inventory` は商品の表示方法を知らなくていい**わけです。

## 継承で種類を増やす

「賞味期限のある商品」を追加します。ここで第43回の継承を使います。

判断の基準は先ほどの表の通りです。生鮮食品は**商品の一種**なので継承が適切です。

```py:perishable.py
class PerishableProduct(Product):
    def __init__(self, name, price, stock=0, expiry=""):
        super().__init__(name, price, stock)
        self.expiry = expiry

    def __str__(self):
        return f"{super().__str__()}／賞味期限 {self.expiry}"
```

書いたのは6行です。`add_stock()`・`ship()`・`stock_value` は親から受け継ぐので、書く必要がありません。

`__str__` の中で `super().__str__()` を呼んでいるのがポイントです。**親の表示に追記する形**なので、親側の表示形式を変えたときに子も自動で追随します。

`Inventory` 側は**1文字も変えていません。** `register()` は `Product` かどうかを問わず受け取り、`report()` は `__str__` を呼ぶだけです。これが継承の効果です。

### `__repr__` を型名に対応させる

親クラスで `__repr__` に `"Product(...)"` とハードコードすると、子クラスでも `Product(...)` と表示されてしまいます。`type(self).__name__` を使えば解決します。

```py:repr_type.py
    def __repr__(self):
        return (
            f"{type(self).__name__}"
            f"(name={self.name!r}, price={self.price}, stock={self._stock})"
        )
```

第42回で扱った `cls` と同じ考え方です。**自分の型を実行時に見に行く**ので、子クラスでは子クラス名が出ます。

## エラー処理を入れる

例外の設計を整えます。第34回で扱った自作例外を、階層構造にします。

```py:exceptions.py
class InventoryError(Exception):
    """在庫管理で起きるエラーの共通の親。"""


class OutOfStockError(InventoryError):
    """在庫が足りないときに送出する。"""


class ProductNotFoundError(InventoryError):
    """商品が登録されていないときに送出する。"""
```

共通の親を1つ作るのが定石です。理由は**呼び出す側が粒度を選べる**ことです。

```py:catch_levels.py
# 在庫不足だけを特別扱いしたい
try:
    inv.ship("マウス", 99)
except OutOfStockError as e:
    print(f"入荷してください: {e}")

# 在庫管理で起きたエラーなら何でもまとめて扱いたい
try:
    inv.ship("モニタ", 1)
except InventoryError as e:
    print(f"在庫管理エラー: {e}")
```

```
入荷してください: マウスの在庫が足りません（在庫2個・要求99個）
在庫管理エラー: モニタは登録されていません
```

細かく捕まえたいときは個別のクラス、まとめて扱いたいときは親クラス。**片方に決める必要がありません。**

`Exception` を直接使っていたら、`except Exception` で他のあらゆるバグまで飲み込むことになります。自作例外を作る理由はここです。

## ファイルに保存する

最後に永続化です。第37回のJSONを使います。

問題は「インスタンスは `json.dump()` できない」ことです。辞書に変換するメソッドを用意します。

```py:to_dict.py
    def to_dict(self):
        return {
            "type": type(self).__name__,
            "name": self.name,
            "price": self.price,
            "stock": self._stock,
        }
```

`"type"` を入れているのが重要です。**読み込むときに `Product` か `PerishableProduct` かを判断する材料**になります。これが無いと、保存した瞬間に種類の情報が消えます。

子クラス側は親の結果に追記します。

```py:to_dict_child.py
    def to_dict(self):
        d = super().to_dict()
        d["expiry"] = self.expiry
        return d
```

保存と読み込みは `Inventory` の担当です。

```py:save_load.py
    def save(self, path):
        data = [p.to_dict() for p in self._products.values()]
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

    @classmethod
    def load(cls, path):
        inv = cls()
        with open(path, encoding="utf-8") as f:
            data = json.load(f)
        for d in data:
            kind = d.pop("type", "Product")
            if kind == "PerishableProduct":
                inv.register(PerishableProduct(**d))
            else:
                inv.register(Product(**d))
        return inv
```

設計上の判断を2つ説明します。

**`load()` を `@classmethod` にした理由。** 「ファイルから `Inventory` を作る」という処理なので、インスタンスができる前に呼びたいのです。第42回のファクトリメソッドそのままの形です。`inv = Inventory.load("stock.json")` と書けます。

**`Product(**d)` の書き方。** 第27回で扱った辞書のアンパックです。`{"name": "マウス", "price": 1980, "stock": 2}` が `Product(name="マウス", price=1980, stock=2)` になります。キー名を引数名と揃えて設計しているので、この1行で済みます。

`ensure_ascii=False` は日本語をそのまま書き出すための指定です（第37回）。

## 完成コードと実行

`inventory.py` の全文です。

```py:inventory.py
import json


class InventoryError(Exception):
    """在庫管理で起きるエラーの共通の親。"""


class OutOfStockError(InventoryError):
    """在庫が足りないときに送出する。"""


class ProductNotFoundError(InventoryError):
    """商品が登録されていないときに送出する。"""


class Product:
    """商品1件を表す。在庫数の変更はメソッド経由のみ。"""

    def __init__(self, name, price, stock=0):
        self.name = name
        self.price = price
        self._stock = stock

    def __str__(self):
        return f"{self.name}：{self.price:,}円（在庫{self._stock}個）"

    def __repr__(self):
        return (
            f"{type(self).__name__}"
            f"(name={self.name!r}, price={self.price}, stock={self._stock})"
        )

    @property
    def stock(self):
        return self._stock

    @property
    def stock_value(self):
        return self.price * self._stock

    def add_stock(self, n):
        if n <= 0:
            raise ValueError("入荷数は1以上で指定してください")
        self._stock += n

    def ship(self, n):
        if n <= 0:
            raise ValueError("出荷数は1以上で指定してください")
        if n > self._stock:
            raise OutOfStockError(
                f"{self.name}の在庫が足りません（在庫{self._stock}個・要求{n}個）"
            )
        self._stock -= n

    def to_dict(self):
        return {
            "type": type(self).__name__,
            "name": self.name,
            "price": self.price,
            "stock": self._stock,
        }


class PerishableProduct(Product):
    """賞味期限を持つ商品。"""

    def __init__(self, name, price, stock=0, expiry=""):
        super().__init__(name, price, stock)
        self.expiry = expiry

    def __str__(self):
        return f"{super().__str__()}／賞味期限 {self.expiry}"

    def to_dict(self):
        d = super().to_dict()
        d["expiry"] = self.expiry
        return d


class Inventory:
    """商品の集まりを管理する。"""

    def __init__(self):
        self._products = {}

    def __len__(self):
        return len(self._products)

    def __contains__(self, name):
        return name in self._products

    def register(self, product):
        if product.name in self._products:
            raise InventoryError(f"{product.name}は既に登録されています")
        self._products[product.name] = product

    def get(self, name):
        if name not in self._products:
            raise ProductNotFoundError(f"{name}は登録されていません")
        return self._products[name]

    def add_stock(self, name, n):
        self.get(name).add_stock(n)

    def ship(self, name, n):
        self.get(name).ship(n)

    @property
    def total_value(self):
        return sum(p.stock_value for p in self._products.values())

    def low_stock(self, threshold=3):
        return [p for p in self._products.values() if p.stock <= threshold]

    def report(self):
        lines = [
            f"登録商品数：{len(self)}件",
            f"在庫金額の合計：{self.total_value:,}円",
        ]
        for p in self._products.values():
            lines.append(f"  - {p}")
        return "\n".join(lines)

    def save(self, path):
        data = [p.to_dict() for p in self._products.values()]
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

    @classmethod
    def load(cls, path):
        inv = cls()
        with open(path, encoding="utf-8") as f:
            data = json.load(f)
        for d in data:
            kind = d.pop("type", "Product")
            if kind == "PerishableProduct":
                inv.register(PerishableProduct(**d))
            else:
                inv.register(Product(**d))
        return inv
```

使う側の `main.py` です。

```py:main.py
from inventory import (
    Inventory,
    Product,
    PerishableProduct,
    OutOfStockError,
    ProductNotFoundError,
)

inv = Inventory()
inv.register(Product("マウス", 1980, 5))
inv.register(Product("キーボード", 4800, 2))
inv.register(PerishableProduct("コーヒー豆", 1200, 10, expiry="2026-09-30"))

print(inv.report())
print("---")

inv.ship("マウス", 3)
inv.add_stock("キーボード", 5)
print(inv.report())
print("---")

print(len(inv), "マウス" in inv, "モニタ" in inv)
print(inv.low_stock())
print("---")

try:
    inv.ship("マウス", 99)
except OutOfStockError as e:
    print(f"OutOfStockError: {e}")

try:
    inv.ship("モニタ", 1)
except ProductNotFoundError as e:
    print(f"ProductNotFoundError: {e}")
print("---")

inv.save("stock.json")
inv2 = Inventory.load("stock.json")
print(inv2.report())
```

実行します。

```
登録商品数：3件
在庫金額の合計：31,500円
  - マウス：1,980円（在庫5個）
  - キーボード：4,800円（在庫2個）
  - コーヒー豆：1,200円（在庫10個）／賞味期限 2026-09-30
---
登録商品数：3件
在庫金額の合計：49,560円
  - マウス：1,980円（在庫2個）
  - キーボード：4,800円（在庫7個）
  - コーヒー豆：1,200円（在庫10個）／賞味期限 2026-09-30
---
3 True False
[Product(name='マウス', price=1980, stock=2)]
---
OutOfStockError: マウスの在庫が足りません（在庫2個・要求99個）
ProductNotFoundError: モニタは登録されていません
---
登録商品数：3件
在庫金額の合計：49,560円
  - マウス：1,980円（在庫2個）
  - キーボード：4,800円（在庫7個）
  - コーヒー豆：1,200円（在庫10個）／賞味期限 2026-09-30
```

保存された `stock.json` はこうなっています。

```json:stock.json
[
  {
    "type": "Product",
    "name": "マウス",
    "price": 1980,
    "stock": 2
  },
  {
    "type": "Product",
    "name": "キーボード",
    "price": 4800,
    "stock": 7
  },
  {
    "type": "PerishableProduct",
    "name": "コーヒー豆",
    "price": 1200,
    "stock": 10,
    "expiry": "2026-09-30"
  }
]
```

読み込んだあとのレポートが保存前と一致しています。`PerishableProduct` の賞味期限も復元できています。

## つまずきポイント

### 何をクラスにするか決められない

**辞書で書いてみるのが一番早い解決策です。** 動くものを作ってから、「不正な値が入る」「同じループを何度も書いている」と感じた場所をクラスにします。

最初から完璧に設計しようとして手が止まるより、書き直すほうが速く進みます。**クラス設計は書き直して育てるもの**という前提でいると楽になります。

### 継承とコンポジションを間違える

`class Inventory(Product)` と書いてしまうパターンです。文法エラーにならないので気付きにくいです。

**日本語にして判定してください。** 「在庫管理は商品の一種である」→ 変です。「在庫管理は商品を持っている」→ 自然です。後者ならコンポジションです。

### AttributeError: 'Product' object has no attribute 'stock_value'

`@property` の書き忘れ、または呼び出し側でカッコを付けてしまった場合です。

`stock_value` を `@property` で定義したなら `p.stock_value`、普通のメソッドなら `p.stock_value()` です。第45回で扱った通り、カッコを付けると `bound method` の表示が出るか `TypeError` になります。

### AttributeError: 'Product' object has no attribute '_Product__stock'

`self._stock` を `self.__stock` と書いた場合に起きやすい形です。第45回の名前マングリングにより、子クラスからは親の `__stock` が見えません。

```py:err_mangling.py
class Product:
    def __init__(self, stock):
        self.__stock = stock

class PerishableProduct(Product):
    def show(self):
        print(self.__stock)    # _PerishableProduct__stock を探してしまう
```

**継承する予定のあるクラスでは `__` を使わないでください。** アンダースコア1つの `_stock` にします。

### TypeError: Object of type Product is not JSON serializable

インスタンスをそのまま `json.dump()` に渡した場合です。

```
TypeError: Object of type Product is not JSON serializable
```

`json` が扱えるのは辞書・リスト・文字列・数値・真偽値・`None` だけです（第37回）。`to_dict()` で変換してから渡します。

### 読み込むとすべて親クラスになってしまう

`to_dict()` に `"type"` を入れ忘れた場合です。エラーにならず、`PerishableProduct` だったものが全部 `Product` として復元され、賞味期限が消えます。

**保存形式を設計するときは「復元に必要な情報が全部入っているか」を確認してください。** 型情報は忘れやすい項目です。

### KeyError: 'expiry'

逆に、`Product` のデータを `PerishableProduct(**d)` に渡そうとした場合などに、キーの不整合で起きます。

`load()` の中で `d.pop("type", "Product")` としているのは、`"type"` を辞書から取り除いてから `**d` を渡すためです。取り除かないと `Product(type="Product", ...)` になり、`TypeError: Product.__init__() got an unexpected keyword argument 'type'` になります。

### 保存したファイルが文字化けする

`ensure_ascii=False` を付け忘れると、日本語が `マウス` のようなエスケープ表記で保存されます。読み込みには問題ありませんが、人間が確認できません。第37回の通り、`json.dump()` には `ensure_ascii=False` を付けます。

## 発展課題

動いたら、次の順に手を入れてみてください。**設計の練習として効果が高い順**に並べています。

1. **`price` にも検証を入れる。** `@property` と setter で「0以下は `ValueError`」にする（第45回）
2. **在庫の履歴を残す。** `ship()` と `add_stock()` が呼ばれた記録を持たせる。**このとき「履歴」をクラスにすべきか属性で足りるかを、この記事の判断表で考える**
3. **`__iter__` を実装する。** `for p in inv:` と書けるようにする（第48回の内容）
4. **CSVでの保存に対応する。** `save_csv()` を足す。`Product` 側を変えずに済むかを確認する（第36回）
5. **対話式のメニューを付ける。** `while True` と `input()` でコマンドを受け付ける（第7回・第11回）

3番と4番は、**責務が分かれていれば片方のクラスしか触らずに済む**ことを実感できる課題です。もし両方を書き換える必要が出たら、責務の分け方を見直す合図です。

## まとめ

- **いきなりクラスから始めない。** 辞書とリストで書いて、辛くなる場所を見つけてからクラスにする
- クラスにする判断は「状態を持ち、その状態を使う処理があるか」。名詞を書き出して1つずつ問う
- 責務は「**1件だけ見て答えられるか、全体を見ないと答えられないか**」で分ける。前者が `Product`、後者が `Inventory`
- 継承（is-a）とコンポジション（has-a）は日本語にして判定する。「〜の一種」なら継承、「〜を持っている」ならコンポジション
- 状態を守るには `@property` で読み取り専用にし、変更をメソッドに限定する
- 集計は個々の計算を子オブジェクトに任せる（`total_value` が `stock_value` を合計するだけの形）。ルールが1か所に収まる
- 自作例外は**共通の親を1つ作る**。呼び出す側が細かく捕まえるか、まとめて捕まえるかを選べる
- クラスは `print` せずに例外を投げる。表示の判断は呼び出す側の仕事
- 保存形式には**型情報を含める**。無いと復元時に種類が失われる
- インスタンスの永続化は `to_dict()` を用意し、`load()` は `@classmethod` にする
- 継承する予定のあるクラスでは `__` を使わず `_` 1つにする

次回からは発展編に入ります。第47回は「仮想環境とpip・外部ライブラリ」です。ここまで標準ライブラリだけで進めてきましたが、**Pythonの本当の強みは外部ライブラリの豊富さ**にあります。それを安全に使うための環境の作り方を扱います。

## 参考・関連

Python公式ドキュメント（クラス）：

https://docs.python.org/ja/3/tutorial/classes.html

Python公式ドキュメント（json）：

https://docs.python.org/ja/3/library/json.html

動画版（Python入門シリーズ 第46回「【実践】クラスで在庫管理を作る」）：

https://youtu.be/[第46回の動画ID]

前の回（第45回「プロパティとカプセル化」）：

https://youtu.be/[第45回の動画ID]

シリーズ再生リスト（Python入門 全50話）：

https://www.youtube.com/playlist?list=PLtlAG5kWrwM6D_veosgb_I6aqy1XZ-zP8
`````

---

## 4. 動画版との対応（内部メモ・記事には載せない）

| 動画の章 | 記事のH2 |
|---|---|
| 作るものと設計を考える | 作るものと設計を考える（H3で仕様／辞書版／何をクラスにするか／なぜ2つに分けるか） |
| 商品クラスを作る | 商品クラスを作る（H3で在庫を守る） |
| 在庫管理クラスを作る | 在庫管理クラスを作る（H3で集計と委譲） |
| クラスを組み合わせる | クラスを組み合わせる（is-a / has-a の表） |
| 継承で種類を増やす | 継承で種類を増やす（H3で `type(self).__name__`） |
| エラー処理を入れる | エラー処理を入れる（例外の階層化） |
| ファイルに保存する | ファイルに保存する ＋ 完成コードと実行 |
| まとめ | つまずきポイント ＋ 発展課題 ＋ まとめ |

記事だけの追加要素：辞書版を先に書いて「辞書版が辛くなる3点」を明示（設計の出発点を示す）、名詞を書き出す判断表、`type(self).__name__` による `__repr__` の型対応、例外階層を「呼び出す側が粒度を選べる」形で説明、保存形式に `"type"` を含める理由、発展課題5件（責務の分割が効いているかを検証する課題を含む）、「つまずきポイント」8件。

完成コードは `inventory.py` ＋ `main.py` の2ファイル構成として全文掲載している。GitHubにサンプルを置く場合は末尾にリンク行を追加する。

検証状況：`inventory.py` と `main.py` を実際に作成し、Python 3.14.2（macOS）で `python main.py` を実行した出力をそのまま貼っている。`stock.json` も実際に生成されたファイルの内容。`dict_version.py` `dict_problem.py` `product_v1.py` `product_v2.py` `catch_levels.py` も個別に実行して確認済み。`err_mangling.py` は症状の説明として提示しており実行結果の貼り付けはしていない。本文に掲載した `TypeError: Object of type Product is not JSON serializable` と `TypeError: Product.__init__() got an unexpected keyword argument 'type'` は実行して確認済み。
