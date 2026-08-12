# Pythonのdocstringと型ヒント｜型ヒントは実行時にチェックされない（投稿前）

作成日：2026-07-30
公開先：Zenn
記事タイプ：動画連動（Python入門シリーズ 第31回「docstringと型ヒント」）
元素案：`Python入門_全50回_概要欄_投稿前.md` 第31回

## 未確定の項目（公開時に差し替え）

- `[第30回の動画ID]` / `[第31回の動画ID]`：本文末尾の動画URLと前の回のリンク
- `topics`：`["python", "beginner", "typing", "初心者"]` で仮置き。**投稿画面のサジェストで実在と表記を確認する**
- `published`：原稿段階は `false`。公開時に `true`
- スラッグ `python-docstring-type-hints`：Zennリポジトリ内で重複していないか確認
- **要判断**：`mypy` のインストール手順を記事に含めるか。現状は「型チェッカーがある」と紹介するにとどめ、実行例は載せていない（記事の範囲が広がりすぎるため）

## 1. タイトル案

**推奨：** 案1（型ヒントの検索を拾いつつ、最も誤解される点を先に提示できるため）

| # | タイトル案 | 文字数 | 狙い |
|---|---|---|---|
| 1 | Pythonのdocstringと型ヒント｜型ヒントは実行時にチェックされない | 36 | 検索狙い＋誤解の解消 |
| 2 | `-> int` は何を意味するのか｜Pythonの型ヒント入門 | 29 | 記号の意味に絞る |
| 3 | 数日前の自分のコードが読めない人へ｜docstringの書き方 | 30 | 悩み起点 |
| 4 | list[str] と dict[str, int]｜Pythonの型ヒントの書き方まとめ | 41 | 書き方一覧を探している人向け |

## 2. メタ情報

- スラッグ：`python-docstring-type-hints`（27字・半角英小文字とハイフンのみ）
- ディスクリプション（113字）：Pythonのdocstringと型ヒントを実行結果つきで解説します。関数の説明をhelp()で表示する仕組み、`def add(a: int, b: int) -> int:`の読み方、listやdictの型ヒント、そして型ヒントが実行時にチェックされないという前提を扱います。
- トピック：python / beginner / typing / 初心者（最大5個、上記の通り要確認）
- 想定読者：数日前に書いた自分のコードが読めなくなる人。他人のコードの `-> int` が気になっていた人
- 狙う検索語：`Python 型ヒント` / `Python docstring` / `Python -> int 意味` / `Python list[str]` / `Python 型注釈`

---

## 3. 本文（Zenn）

以下をそのまま `articles/python-docstring-type-hints.md` に貼る。

`````markdown
---
title: "Pythonのdocstringと型ヒント｜型ヒントは実行時にチェックされない"
emoji: "📘"
type: "tech"
topics: ["python", "beginner", "typing", "初心者"]
published: false
---

3日前に自分で書いた関数を開いて、引数が何なのか分からない——プログラミングを続けていれば必ず経験します。書いた時点では自明でも、記憶が薄れると読み解けなくなります。

Pythonには、コードそのものに説明を埋め込む2つの仕組みがあります。**docstring**（関数の説明文）と**型ヒント**（引数と戻り値の型）です。どちらも実務では標準的に使われており、エディタの補完やエラー検出にも効きます。

ここから先は「動くコード」ではなく「**読めるコード**」の話です。

動画版（Python入門シリーズ 第31回）もあります。リンクは記事の最後に置いています。

## 前提

- この記事のコードは **Python 3.14.2** で実行結果を確認しています
- `list[str]` のような書き方は **Python 3.9以降**で使えます。3.8では `from typing import List` が必要です
- 関数（第30回まで）が分かっている前提で進めます

## 読めないコードの問題

型ヒントもdocstringも無い関数です。

```py:unreadable.py
def calc(a, b, c):
    return int((a - b) * (1 + c))


print(calc(1000, 200, 0.1))
```

```
880
```

動きますが、呼び出す側から見ると分からないことだらけです。

- `a` `b` `c` は何なのか
- 順番はどうだったか
- `c` に `10`（%のつもり）を渡すとどうなるのか
- 戻り値は整数か小数か

**定義を読みに行かないと使えない関数**は、自分で書いたものでも1週間後には他人のコードです。

## docstringを書く

関数の**最初の行に文字列を置く**と、それが説明として扱われます。

```py:docstring_basic.py
def calc_price(price, discount=0, tax_rate=0.1):
    """税込価格を計算する。"""
    return int((price - discount) * (1 + tax_rate))


print(calc_price(1000))
```

```
1100
```

三重クォート `"""` で囲むのが慣習です。第2回で「`"""` はコメントではなく文字列を置いただけ」と書きましたが、**関数の先頭に置いた場合だけ**は docstring として特別に扱われます。

複数行で詳しく書けます。

```py:docstring_full.py
def calc_price(price, discount=0, tax_rate=0.1):
    """税込価格を計算する。

    Args:
        price: 税抜価格（円）
        discount: 割引額（円）。既定は0
        tax_rate: 消費税率。既定は0.1（10%）

    Returns:
        小数点以下を切り捨てた税込価格（円）
    """
    return int((price - discount) * (1 + tax_rate))


print(calc_price(1000, discount=200))
```

```
880
```

書き方の形式はいくつかありますが、上の**Googleスタイル**が読みやすく、広く使われています。

構成は次のとおりです。

1. **1行目**：何をする関数かを1文で。ここだけで用が足りることも多い
2. 空行
3. `Args:` 各引数の説明
4. `Returns:` 戻り値の説明
5. （必要なら）`Raises:` 発生しうる例外（第34回）

短い関数なら1行だけで構いません。**書かないより圧倒的にましです。**

```py:docstring_oneline.py
def one_line(n):
    """2倍にして返す。"""
    return n * 2


print(one_line.__doc__)
```

```
2倍にして返す。
```

## help()で確認する

docstringは `help()` で表示できます。

```py:help_example.py
def calc_price(price, discount=0, tax_rate=0.1):
    """税込価格を計算する。

    Args:
        price: 税抜価格（円）
        discount: 割引額（円）。既定は0
        tax_rate: 消費税率。既定は0.1（10%）

    Returns:
        小数点以下を切り捨てた税込価格（円）
    """
    return int((price - discount) * (1 + tax_rate))


help(calc_price)
```

```
Help on function calc_price in module __main__:

calc_price(price, discount=0, tax_rate=0.1)
    税込価格を計算する。

    Args:
        price: 税抜価格（円）
        discount: 割引額（円）。既定は0
        tax_rate: 消費税率。既定は0.1（10%）

    Returns:
        小数点以下を切り捨てた税込価格（円）
```

これは標準ライブラリでも同じです。`help(print)` や `help(str.strip)` を実行すると、同じ形式で説明が出ます。**あなたが書いた関数も、標準ライブラリと同じ扱いになります。**

VS Codeでは、関数名にマウスを乗せるとこの内容がポップアップで表示されます。**呼び出す側が定義を見に行かなくて済む**——これがdocstringの実利です。

クラスやメソッドにも書けます（第40回以降）。

```py:docstring_class.py
class Sample:
    """サンプルのクラス。"""

    def method(self):
        """メソッドの説明。"""
        pass


print(Sample.__doc__)
print(Sample.method.__doc__)
```

```
サンプルのクラス。
メソッドの説明。
```

## 型ヒントの基本

引数と戻り値に型を書きます。

```py:type_hint_basic.py
def add(a: int, b: int) -> int:
    return a + b


print(add(1, 2))
```

```
3
```

読み方は次のとおりです。

```
def add(a: int, b: int) -> int:
        ~~~~~~  ~~~~~~     ~~~
        引数aはint  引数bはint  戻り値はint
```

- 引数は `名前: 型`
- 戻り値は `-> 型`（矢印はマイナスと不等号）

デフォルト値と組み合わせるときは、型のあとに書きます。

```py:type_hint_default.py
def calc_price(price: int, discount: int = 0, tax_rate: float = 0.1) -> int:
    return int((price - discount) * (1 + tax_rate))


print(calc_price(1000))
```

```
1100
```

**冒頭の読めない関数が、定義を見るだけで分かるようになりました。**

## リストや辞書の型ヒント

中身の型まで書けます。

```py:type_hint_collection.py
def get_names(users: list[dict]) -> list[str]:
    return [u["name"] for u in users]


print(get_names([{"name": "さとう"}]))
```

```
['さとう']
```

主な書き方をまとめます。

| 書き方 | 意味 |
|---|---|
| `list[str]` | 文字列のリスト |
| `dict[str, int]` | キーが文字列、値が整数の辞書 |
| `tuple[int, int]` | 整数2つのタプル |
| `set[str]` | 文字列の集合 |
| `str \| None` | 文字列 または `None` |
| `None` | 戻り値なし |

```py:type_hint_various.py
def show(items: list[str], counts: dict[str, int]) -> None:
    print(items, counts)


show(["a"], {"a": 1})
```

```
['a'] {'a': 1}
```

`-> None` は「値を返さない」という意味です。第25回で見たとおり、`return` の無い関数は `None` を返すので、それを明示しています。

「見つからないこともある」関数には `| None` を使います。

```py:type_hint_optional.py
def find(name: str) -> str | None:
    if name == "さとう":
        return "見つかりました"
    return None


print(find("さとう"))
print(find("たなか"))
```

```
見つかりました
None
```

**`| None` が付いていたら、呼び出し側で `None` の確認が必要**だと分かります。第20回の `get()` を使う関数などがこれにあたります。

:::message
`list[str]` の書き方は **Python 3.9以降**です。3.8以前では `from typing import List` として `List[str]` と書く必要がありました。古い記事で `List` や `Dict` を見かけたら、この事情です。`str | None` は **3.10以降**で、それ以前は `Optional[str]` でした。
:::

## 型ヒントは実行時にチェックされない

**この回で最も重要な点です。**

```py:type_not_checked.py
def add(a: int, b: int) -> int:
    return a + b


print(add(1, 2))
print(add("a", "b"))
```

```
3
ab
```

`int` と書いてあるのに、文字列を渡しても**エラーになりません。** そのまま実行され、文字列の連結が行われました。

Pythonは型ヒントを**注釈として保持するだけ**で、実行時には見ていません。

```py:annotations.py
def add(a: int, b: int) -> int:
    return a + b


print(add.__annotations__)
```

```
{'a': <class 'int'>, 'b': <class 'int'>, 'return': <class 'int'>}
```

情報としては残っていますが、**動作には影響しません。**

### では何のためにあるのか

3つの用途があります。

1. **人間が読むため**。これがいちばん大きい
2. **エディタの補完とエラー表示**。VS Codeは型ヒントを見て、`.` を打ったときの候補を出し、明らかな型の不一致に波線を表示する
3. **型チェッカーで検査するため**。`mypy` や `pyright` といったツールを実行すると、型の不一致を実行前に検出できる

型チェッカーは、コードを実行せずに問題を見つけます。実務では、テストと並んで標準的に使われています。

**入門段階では、1と2だけで十分に元が取れます。** ツールの導入は、チーム開発やある程度大きいコードを書くようになってからで構いません。

:::message alert
型ヒントを**入力値の検証だと思わないでください。** ユーザーからの入力や外部データを扱う関数では、型ヒントとは別に、値の妥当性を確認する処理（第34回の例外処理など）が必要です。
:::

## どこまで書くか

すべてに完璧に書く必要はありません。**優先順位**を付けてください。

| 対象 | docstring | 型ヒント |
|---|---|---|
| 他の人が呼ぶ関数・公開する関数 | **必須** | **必須** |
| 自分だけが使うが、後で読み返す関数 | 1行だけでも書く | 書く |
| 3行で終わる自明な関数 | 不要なことも | 書いておくと補完が効く |
| その場限りの `lambda` | 書けない | 書けない |

**「引数の意味が名前だけで分からない関数」には必ず書く**、という基準が現実的です。

コメントとの使い分けも整理しておきます。

- **docstring** … 「この関数は何をするか」（**使う人**のための情報）
- **コメント（`#`）** … 「なぜこう書いたか」（**直す人**のための情報）

```py:comment_vs_docstring.py
def calc_tax(price: int) -> int:
    """税込価格を計算する。"""
    # 端数は切り捨て（経理部の指定による）
    return int(price * 1.1)


print(calc_tax(1005))
```

```
1105
```

docstringに「なぜ」を書く必要はなく、コメントに「何をするか」を書く必要もありません。

## つまずきポイント

### docstringの位置が間違っている

```py:docstring_position.py
def calc(n):
    x = n * 2
    """これはdocstringではない"""
    return x


print(calc.__doc__)
```

```
None
```

docstringになるのは、**関数の中の最初の文**だけです。途中に置いた文字列は、ただの式として捨てられます。

### コメントで書いてしまう

```py:comment_not_docstring.py
def calc(n):
    # 2倍にして返す
    return n * 2


print(calc.__doc__)
```

```
None
```

`#` のコメントは docstring になりません。`help()` にも出ず、エディタのポップアップにも出ません。**説明は `"""` で書いてください。**

### 型ヒントを書いたのにエラーが出ないと悩む

前述のとおり、**実行時にはチェックされません。** 「型ヒントを書いたのに間違った型が通ってしまう」のは仕様です。

検査したいなら `mypy` などの型チェッカーを導入します。

### 戻り値の矢印を書き忘れる

```py:missing_arrow.py
def add(a: int, b: int):
    return a + b


print(add.__annotations__)
```

```
{'a': <class 'int'>, 'b': <class 'int'>}
```

`return` の型が入っていません。エラーにはなりませんが、**呼び出し側は何が返るか分かりません。** `-> int` まで書いてください。

### 古い書き方と混ざる

```py:old_style.py
from typing import List, Optional


def old(items: List[str]) -> Optional[str]:
    return items[0] if items else None


def new(items: list[str]) -> str | None:
    return items[0] if items else None


print(old(["a"]), new([]))
```

```
a None
```

どちらも動きます。**新しく書くなら小文字の `list[str]` と `str | None`** を使ってください。古い記事のコードをコピーすると `typing` からの import が混ざるので、意味は同じだと知っておくと混乱しません。

### 型ヒントに文字列や値を書く

```py
def f(n: 1) -> "整数":
    return n
```

エラーにはなりません。型ヒントは**注釈なので、何でも書けてしまいます。** 意味のあるものを書かないと、読む人を誤解させるだけです。

### docstringを書いたが内容が古い

```py:stale_docstring.py
def calc_price(price: int, tax_rate: float = 0.08) -> int:
    """税込価格を計算する（税率10%固定）。"""
    return int(price * (1 + tax_rate))


print(calc_price(1000))
```

```
1080
```

説明と実装が食い違っています。**間違った説明は、無いより有害です。** 関数を直したら、docstringも一緒に直してください。型ヒントは型チェッカーで検出できますが、docstringの内容は誰も検査してくれません。

## まとめ

- docstringは**関数の最初の文**に `"""` で書く。`#` のコメントでは docstring にならない
- 1行目に「何をする関数か」。詳しく書くなら `Args:` `Returns:` を続ける（Googleスタイル）
- `help(関数名)` で表示でき、**VS Codeではポップアップに出る**
- 型ヒントは `def f(a: int, b: str = "x") -> int:` の形
- `list[str]`、`dict[str, int]`、`str | None`、`-> None` を覚えれば入門は足りる
- **型ヒントは実行時にチェックされない。** 違う型を渡しても動く
- 価値は「人が読める」「エディタが補完する」「型チェッカーで検査できる」の3つ
- docstringは**使う人**のため、コメントは**直す人**のため
- **実装を直したら、docstringも直す**

次は、ここまでの関数の知識を使って、第15回の数当てゲームを関数に分割するリファクタリングを行います。手元では、これまでに書いた関数を1つ選んで、docstringと型ヒントを付けてみてください。**VS Codeで関数名にマウスを乗せて、説明が出ることを確認する**と、書く動機がはっきりします。

## 参考・関連

Python公式ドキュメント（typing — 型ヒントのサポート）：

https://docs.python.org/ja/3/library/typing.html

PEP 257（docstringの規約）：

https://peps.python.org/pep-0257/

動画版（Python入門シリーズ 第31回「docstringと型ヒント」）：

https://youtu.be/[第31回の動画ID]

前の回（第30回「再帰関数」）：

https://youtu.be/[第30回の動画ID]

シリーズ再生リスト（Python入門 全50話）：

https://www.youtube.com/playlist?list=PLtlAG5kWrwM6D_veosgb_I6aqy1XZ-zP8
`````

---

## 4. 動画版との対応（内部メモ・記事には載せない）

| 動画の章 | 記事のH2 |
|---|---|
| 読めないコードの問題 | 読めないコードの問題 |
| docstringを書く | docstringを書く |
| help()で確認する | help()で確認する |
| 型ヒントの基本 | 型ヒントの基本 |
| リストや辞書の型ヒント | リストや辞書の型ヒント |
| 型ヒントの限界 | 型ヒントは実行時にチェックされない |
| まとめ | どこまで書くか ＋ まとめ |

記事だけの追加要素：「どこまで書くか」（優先順位表とコメントとの使い分け）、「つまずきポイント」7件。`typing` の古い書き方との対応は、古い記事をコピーする読者のために記事側で明示している。

検証状況：本文中のコード・実行結果・`help()` の出力はすべて Python 3.14.2（macOS）で実行して得たもの。`mypy` などの型チェッカーは**実行例を載せていない**（記事の範囲を超えるため。「未確定の項目」に記載）。
