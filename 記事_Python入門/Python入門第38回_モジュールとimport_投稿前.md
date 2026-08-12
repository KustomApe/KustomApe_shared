# Pythonのモジュールとimport｜自作ファイルを読み込む3つの書き方（投稿前）

作成日：2026-07-30
公開先：Zenn
記事タイプ：動画連動（Python入門シリーズ 第38回「モジュールとimport」）
元素案：`Python入門_全50回_概要欄_投稿前.md` 第38回

## 未確定の項目（公開時に差し替え）

- `[第37回の動画ID]` / `[第38回の動画ID]`：本文末尾の動画URLと前の回のリンク
- `topics`：`["python", "beginner", "初心者"]` で仮置き。**投稿画面のサジェストで実在と表記を確認する**
- `published`：原稿段階は `false`。公開時に `true`
- スラッグ `python-modules-import`：Zennリポジトリ内で重複していないか確認

## 1. タイトル案

**推奨：** 案1（`import` の検索を拾いつつ、記事の範囲（自作モジュール＋3つの書き方）が明確なため）

| # | タイトル案 | 文字数 | 狙い |
|---|---|---|---|
| 1 | Pythonのモジュールとimport｜自作ファイルを読み込む3つの書き方 | 34 | 検索狙い＋範囲の明示 |
| 2 | ModuleNotFoundError の直し方｜Pythonのimportが通らないとき | 41 | エラー起点 |
| 3 | import と from〜import はどちらを使うべきか｜Pythonの使い分け | 40 | 比較を探している人向け |
| 4 | 1つのファイルが長すぎる｜Pythonでコードを分割する | 27 | 悩み起点 |

## 2. メタ情報

- スラッグ：`python-modules-import`（21字・半角英小文字とハイフンのみ）
- ディスクリプション（112字）：Pythonのモジュールとimportを実行結果つきで解説します。ファイルを分けるメリット、import・from〜import・asの3つの書き方、自作モジュールの作り方、import時にファイル全体が実行される仕組み、パッケージの基本までを扱います。
- トピック：python / beginner / 初心者（最大5個、上記の通り要確認）
- 想定読者：1つのファイルが長くなりすぎている人。`import` の書き方の違いが分からない人
- 狙う検索語：`Python import` / `Python モジュール 自作` / `Python from import 違い` / `ModuleNotFoundError` / `Python パッケージ`

---

## 3. 本文（Zenn）

以下をそのまま `articles/python-modules-import.md` に貼る。

`````markdown
---
title: "Pythonのモジュールとimport｜自作ファイルを読み込む3つの書き方"
emoji: "📦"
type: "tech"
topics: ["python", "beginner", "初心者"]
published: false
---

`import random` や `import json` は、ここまで何度も書いてきました。あれは「他のファイルに書かれた機能を持ってくる」という意味です。

同じことが、**自分で書いたファイルに対してもできます。** 500行のファイルを1つ抱えるのではなく、機能ごとに分けて、必要なものだけ読み込む——これができると、コードの規模を一段上げられます。

この記事では、`import` の3つの書き方、自作モジュールの作り方、そして**`import` した瞬間に何が起きているか**を確認します。第32回で書いた `if __name__ == "__main__":` の意味が、ここで完全に繋がります。

動画版（Python入門シリーズ 第38回）もあります。リンクは記事の最後に置いています。

## 前提

- この記事のコードは **Python 3.14.2** で実行結果を確認しています
- 関数（第32回まで）が分かっている前提で進めます
- 複数のファイルを**同じフォルダに置いて**実行します

## モジュールとは何か

**Pythonのファイル1つ**が、そのままモジュールです。特別な記述は要りません。`calculator.py` というファイルを作れば、それは `calculator` モジュールになります。

ファイルを分けるメリットは3つです。

1. **探しやすい**。「税の計算はどこ？」→ `calculator.py`
2. **再利用できる**。別のプログラムから読み込める
3. **影響範囲が分かる**。1つのファイルを直しても、他は変わらない

第32回で関数に分けたのと同じ発想を、**ファイル単位に広げたもの**です。

## 自作モジュールを作る

`calculator.py` を作ります。

```py:calculator.py
"""税込価格の計算をまとめたモジュール。"""

TAX_RATE = 0.1


def calc_tax_included(price: int) -> int:
    """税込価格を返す。"""
    return int(price * (1 + TAX_RATE))


def calc_discount(price: int, rate: float) -> int:
    """割引後の価格を返す。"""
    return int(price * (1 - rate))
```

先頭の `"""..."""` は、モジュールの docstring です（第31回）。ファイルの説明を書きます。

同じフォルダに `main.py` を作って読み込みます。

```py:main.py
import calculator

print(calculator.calc_tax_included(1000))
print(calculator.TAX_RATE)
```

```
1100
0.1
```

**`.py` は書きません。** `import calculator` です。

読み込んだあとは、`モジュール名.関数名()` で呼び出します。関数だけでなく、変数（`TAX_RATE`）も使えます。

## importの3つの書き方

### 1. import モジュール名

```py:import_basic.py
import calculator

print(calculator.calc_tax_included(1000))
```

```
1100
```

**毎回 `calculator.` を書く**必要があります。冗長に見えますが、利点があります。

- **どこから来た関数か一目で分かる**
- 名前が衝突しない（自分の `calc_tax_included` があっても大丈夫）

### 2. from モジュール名 import 名前

```py:import_from.py
from calculator import calc_tax_included, TAX_RATE

print(calc_tax_included(2000))
print(TAX_RATE)
```

```
2200
0.1
```

**モジュール名を書かずに使えます。** 短く書けますが、`calc_tax_included` がどこから来たのか、コードを読んだだけでは分かりません。

カンマ区切りで複数指定できます。

:::message alert
**`from モジュール import *` は使わないでください。** モジュール内のすべての名前が取り込まれ、自分が定義した名前を上書きすることがあります。何が読み込まれたか追跡できなくなり、原因不明のバグの元になります。
:::

### 3. as で別名を付ける

```py:import_as.py
import calculator as calc

print(calc.calc_discount(1000, 0.2))
```

```
800
```

長いモジュール名を短くできます。データ分析の分野で `import pandas as pd` のように使われる書き方です。

`from` と組み合わせることもできます。

```py:import_from_as.py
from calculator import calc_tax_included as tax

print(tax(500))
```

```
550
```

### どれを使うか

| 書き方 | 使う場面 |
|---|---|
| `import モジュール` | **基本。** どこから来たか明確にしたい |
| `from モジュール import 名前` | その名前を何度も使う。名前が十分に具体的 |
| `import モジュール as 別名` | モジュール名が長い、慣習がある（`np`、`pd`） |
| `from モジュール import *` | **使わない** |

**迷ったら `import モジュール`** です。行が少し長くなるだけで、読み手にとっての情報量は増えます。

## import時に何が起きているか

**`import` すると、そのファイル全体が上から実行されます。**

```py:greeter.py
print("greeter.py が読み込まれた")


def hello():
    print("こんにちは")


print("関数の定義が終わった")
```

読み込む側です。

```py:use_greeter.py
import greeter

print("--- import 完了 ---")
greeter.hello()
```

```
greeter.py が読み込まれた
関数の定義が終わった
--- import 完了 ---
こんにちは
```

`hello()` を呼ぶ前に、**`greeter.py` の `print()` が実行されています。**

「関数を定義する」という行為自体が実行です。ファイルを上から実行した結果、関数が使える状態になる——そう理解してください。

### 2回importしても1回しか実行されない

```py:import_twice.py
import greeter
import greeter

print("2回importした")
```

```
greeter.py が読み込まれた
関数の定義が終わった
2回importした
```

**読み込みは1回だけ**です。2回目以降は、すでに読み込んだものが使われます。

## `__name__` がここで効いてくる

第32回で書いた `if __name__ == "__main__":` の意味が、ここで完成します。

`calculator.py` に、動作確認用のコードを足してみます。

```py:calculator_bad.py
TAX_RATE = 0.1


def calc_tax_included(price: int) -> int:
    return int(price * (1 + TAX_RATE))


print(calc_tax_included(1000))
```

直接実行すれば動作確認になりますが、**`import` したときにも実行されてしまいます。**

```py:main_bad.py
import calculator_bad

print("main.py の処理")
```

```
1100
main.py の処理
```

**呼んでもいない `1100` が出ました。** 関数を借りたいだけなのに、勝手に処理が走っています。

`if __name__ == "__main__":` で囲めば解決します。

```py:calculator.py
"""税込価格の計算をまとめたモジュール。"""

TAX_RATE = 0.1


def calc_tax_included(price: int) -> int:
    """税込価格を返す。"""
    return int(price * (1 + TAX_RATE))


if __name__ == "__main__":
    print(calc_tax_included(1000))
```

直接実行した場合です。

```
1100
```

`import` した場合です。

```py:main.py
import calculator

print(calculator.calc_tax_included(2000))
```

```
2200
```

**動作確認のコードは実行されていません。**

`__name__` の値を確認できます。

```py:show_name.py
import calculator

print(calculator.__name__)
print(calculator.__doc__)
```

```
calculator
税込価格の計算をまとめたモジュール。
```

- 直接実行したファイル → `__name__` は `"__main__"`
- `import` されたファイル → `__name__` はモジュール名

**「実行するときだけやること」と「読み込まれたときもやること」を分ける仕切り**——第32回の説明が、ここで実感できます。

## モジュールの中身を調べる

```py:dir_module.py
import calculator

print([name for name in dir(calculator) if not name.startswith("_")])
```

```
['TAX_RATE', 'calc_discount', 'calc_tax_included']
```

`dir()` で、モジュールが持っている名前の一覧が出ます。`_` で始まるものは内部用なので、内包表記（第23回）で除いています。

`help()` も使えます。

```py:help_module.py
import calculator

help(calculator.calc_tax_included)
```

```
Help on function calc_tax_included in module calculator:

calc_tax_included(price: int) -> int
    税込価格を返す。
```

第31回で書いた docstring と型ヒントが、**別のファイルからも読めます。** ファイルを分けるほど、この価値が上がります。

## パッケージの基本

モジュールが増えてきたら、**フォルダにまとめられます。** これがパッケージです。

```
project/
├── main.py
└── mytools/
    ├── __init__.py
    ├── text.py
    └── number.py
```

`mytools/text.py` です。

```py:mytools/text.py
def shout(s):
    return s.upper() + "!"
```

`mytools/number.py` です。

```py:mytools/number.py
def double(n):
    return n * 2
```

`__init__.py` は空のファイルで構いません。「このフォルダはパッケージです」と示す目印です。

使い方です。

```py:use_package.py
from mytools import text, number

print(text.shout("hello"))
print(number.double(21))
```

```
HELLO!
42
```

ドットで階層を辿る書き方もできます。

```py:use_package_dot.py
import mytools.text

print(mytools.text.shout("hi"))
```

```
HI!
```

```py:use_package_from.py
from mytools.number import double

print(double(5))
```

```
10
```

:::message
Python 3.3以降は `__init__.py` が無くてもパッケージとして扱われます（名前空間パッケージ）。ただし、**明示的に置いておくほうが確実**です。パッケージの初期化処理を書く場所にもなります。
:::

## 標準ライブラリも同じ仕組み

ここまで使ってきた `random`、`json`、`csv` も、すべて同じモジュールです。

```py:stdlib_same.py
import math

print(math.sqrt(16))
print(math.__name__)

from math import sqrt, pi

print(sqrt(25))
print(round(pi, 4))
```

```
4.0
math
5.0
3.1416
```

**自作モジュールと標準ライブラリに、使い方の違いはありません。** 第39回では、この標準ライブラリを一気に見ていきます。

## つまずきポイント

### ModuleNotFoundError: No module named 'xxx'

```py
import notexist
```

```
ModuleNotFoundError: No module named 'notexist'
```

原因は主に4つです。

1. **ファイル名のタイプミス**
2. **ファイルが別のフォルダにある**（`import` は原則、同じフォルダか標準の場所を探す）
3. **`.py` を付けて書いている**（`import calculator.py` は誤り）
4. **外部ライブラリをインストールしていない**（第47回の `pip` で扱います）

自作モジュールの場合、**実行するファイルと同じフォルダに置く**のが最も簡単です。

### 自作ファイルの名前が標準ライブラリと衝突する

```py:name_conflict.py
print("自分の random.py を作ってしまうと、import random が壊れる")
```

```
自分の random.py を作ってしまうと、import random が壊れる
```

`random.py`、`json.py`、`csv.py`、`math.py`、`test.py` といった名前でファイルを作ると、**標準ライブラリより自分のファイルが優先されます。** `import random` が自分のファイルを読み込み、`random.randint()` が無いというエラーになります。

**標準ライブラリと同じ名前を避けてください。** 迷ったら `my_random.py` のように接頭辞を付けます。

### 循環インポート

`a.py` が `b.py` を `import` し、`b.py` が `a.py` を `import` する状態です。

```
ImportError: cannot import name 'x' from partially initialized module 'a' (most likely due to a circular import)
```

**「循環インポートが原因の可能性が高い」**とメッセージに書かれています。

設計を見直して、共通部分を3つ目のモジュールに切り出すのが正攻法です。

### import した関数を書き換えても反映されない

```py:reload_issue.py
print("実行中にモジュールのファイルを編集しても、そのプロセスには反映されない")
```

```
実行中にモジュールのファイルを編集しても、そのプロセスには反映されない
```

`import` は1回しか実行されないので、**対話モード（REPL）やJupyterで編集した内容は、再起動するまで反映されません。** 通常のスクリプト実行では、実行のたびに読み直されるので問題ありません。

### `from モジュール import *` で名前が上書きされる

```py:star_import_danger.py
from math import *

print(pi)


def pi():
    return 3


print(pi())
```

```
3.141592653589793
3
```

この例は自分で上書きしていますが、逆（`import *` が自分の定義を上書きする）も起こります。**何が読み込まれたか分からない**のが最大の問題です。使わないでください。

### 相対パスのファイルが見つからない

モジュール内でファイルを開くとき、**実行時の現在地が基準**になります（第35回）。

```py:path_in_module.py
from pathlib import Path

print("モジュールと同じ場所のファイルを開くには、__file__ を使う")
print(Path(__file__).name)
```

```
モジュールと同じ場所のファイルを開くには、__file__ を使う
path_in_module.py
```

`__file__` はそのファイル自身のパスです。第39回の `pathlib` と組み合わせると、確実にファイルを指定できます。

## まとめ

- **Pythonのファイル1つがモジュール。** 特別な記述は要らない
- `import` の書き方は3つ。**迷ったら `import モジュール`**（どこから来たか分かる）
- `from モジュール import *` は**使わない**
- **`import` すると、そのファイル全体が上から実行される。** 2回目以降は再実行されない
- だから `if __name__ == "__main__":` で「直接実行したときだけ」を囲む
- フォルダにまとめればパッケージ。`__init__.py` を置く
- `dir()` と `help()` で、モジュールの中身と説明を確認できる
- **標準ライブラリと同じ名前のファイルを作らない**（`random.py` など）

次は、Pythonに最初から入っている便利な標準ライブラリを一気に見ていきます。「これ自分で作らなくていいんだ」と分かるだけで、開発の速度が変わります。

手元では、これまでに書いた関数を機能ごとに別ファイルへ移し、`import` して使ってみてください。**`if __name__ == "__main__":` の有無で挙動が変わることを確認する**と、第32回の内容が完全に腑に落ちます。

## 参考・関連

Python公式ドキュメント（モジュール）：

https://docs.python.org/ja/3/tutorial/modules.html

動画版（Python入門シリーズ 第38回「モジュールとimport」）：

https://youtu.be/[第38回の動画ID]

前の回（第37回「JSONを扱う」）：

https://youtu.be/[第37回の動画ID]

シリーズ再生リスト（Python入門 全50話）：

https://www.youtube.com/playlist?list=PLtlAG5kWrwM6D_veosgb_I6aqy1XZ-zP8
`````

---

## 4. 動画版との対応（内部メモ・記事には載せない）

| 動画の章 | 記事のH2 |
|---|---|
| モジュールとは | モジュールとは何か |
| importの3つの書き方 | importの3つの書き方（H3で3種＋使い分け表） |
| 自作モジュールを作る | 自作モジュールを作る |
| import時に何が起きているか | import時に何が起きているか |
| `__name__` の役割 | `__name__` がここで効いてくる |
| パッケージの基本 | パッケージの基本 |
| まとめ | モジュールの中身を調べる ＋ 標準ライブラリも同じ仕組み ＋ まとめ |

記事だけの追加要素：`dir()` / `help()` によるモジュールの調査、標準ライブラリとの同一性（第39回への橋渡し）、「つまずきポイント」6件。特に「自作ファイル名が標準ライブラリと衝突する」（`random.py` 問題）は初学者が高確率で踏むため、記事側で明示している。

検証状況：本文中のコード・実行結果・エラーメッセージはすべて Python 3.14.2（macOS）で実行して得た出力を貼っている。パッケージの例は、実際に `mytools/` フォルダを作成して実行確認済み。循環インポートのエラーメッセージのみ、形式の紹介にとどめている。
