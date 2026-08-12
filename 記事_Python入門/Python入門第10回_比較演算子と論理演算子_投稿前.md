# Pythonの比較演算子と論理演算子｜0や空文字が偽になる話まで（投稿前）

作成日：2026-07-30
公開先：Zenn
記事タイプ：動画連動（Python入門シリーズ 第10回「比較演算子と論理演算子」）
元素案：`Python入門_全50回_概要欄_投稿前.md` 第10回

## 未確定の項目（公開時に差し替え）

- `[第9回の動画ID]` / `[第10回の動画ID]`：本文末尾の動画URLと前の回のリンク
- `topics`：`["python", "beginner", "初心者"]` で仮置き。**投稿画面のサジェストで実在と表記を確認する**
- `published`：原稿段階は `false`。公開時に `true`
- スラッグ `python-comparison-logical-operators`：Zennリポジトリ内で重複していないか確認

## 1. タイトル案

**推奨：** 案1（演算子の検索と、この回で最も質問が多い「真偽とみなされる値」の両方を拾えるため）

| # | タイトル案 | 文字数 | 狙い |
|---|---|---|---|
| 1 | Pythonの比較演算子と論理演算子｜0や空文字が偽になる話まで | 32 | 検索狙い＋盲点の提示 |
| 2 | Pythonでは `0 < x < 100` と書ける｜範囲判定の書き方 | 34 | Python特有の書き方から入る |
| 3 | and / or / not の使い分け｜Pythonの条件を読みやすく書く | 34 | 論理演算子だけを探している人向け |
| 4 | `==` と `is` は何が違うのか｜Pythonの比較でつまずく所 | 33 | 疑問起点 |

## 2. メタ情報

- スラッグ：`python-comparison-logical-operators`（35字・半角英小文字とハイフンのみ）
- ディスクリプション（110字）：Pythonの比較演算子と論理演算子をまとめます。`==`と`=`の違い、and / or / notの使い方、`0 < x < 100`と書ける連鎖比較、`in`での判定、そして0や空文字列が偽として扱われる仕組みまでを実行結果つきで解説します。
- トピック：python / beginner / 初心者（最大5個、上記の通り要確認）
- 想定読者：`if` は書けるが、複数条件の組み立てで迷う人
- 狙う検索語：`Python 比較演算子` / `Python and or` / `Python 範囲 条件` / `Python in 判定` / `Python bool 真偽値`

---

## 3. 本文（Zenn）

以下をそのまま `articles/python-comparison-logical-operators.md` に貼る。

`````markdown
---
title: "Pythonの比較演算子と論理演算子｜0や空文字が偽になる話まで"
emoji: "⚖️"
type: "tech"
topics: ["python", "beginner", "初心者"]
published: false
---

`if` の書き方は分かっても、条件そのものを組み立てられないと使えません。「18歳以上65歳未満」「会員かつチケットあり」「リストに含まれていない」——こうした条件をどう書くかが、この記事の内容です。

Pythonには他の言語に無い便利な書き方があり、逆に**知らないと事故になる仕様**もあります。特に「0や空文字列が偽として扱われる」ことは、知らずに書くと意図しない分岐を生みます。

この記事では、比較演算子と論理演算子を一通り確認し、Pythonらしい書き方と落とし穴を実行結果つきで整理します。

動画版（Python入門シリーズ 第10回）もあります。リンクは記事の最後に置いています。

## 前提

- この記事のコードは **Python 3.14.2** で実行結果を確認しています
- Python 3.8以降であれば同じように動きます
- `if` / `elif` / `else`（第9回）が分かっている前提で進めます

## 比較演算子

2つの値を比べて、`True` か `False` を返します。

```py:comparison.py
print(10 == 10)
print(10 != 10)
print(10 > 3)
print(10 <= 3)
```

```
True
False
True
False
```

| 演算子 | 意味 |
|---|---|
| `==` | 等しい |
| `!=` | 等しくない |
| `>` `<` | より大きい／小さい |
| `>=` `<=` | 以上／以下 |

`=` と `==` は別物です。**`=` は代入、`==` は比較**です。`if` の条件に `=` を書くとエラーになります（第9回のつまずきポイント参照）。

`>=` は `=>` ではありません。**不等号が先**です。

### 文字列も比較できる

```py:compare_str.py
print("abc" == "abc")
print("abc" == "ABC")
```

```
True
False
```

大文字と小文字は区別されます。区別したくないときは、第6回の `lower()` を通してから比較します。

### 型が違う場合

```py:compare_type.py
print(1 == 1.0)
print(1 == "1")
```

```
True
False
```

`int` と `float` は、値が同じなら `True` になります。一方、数値と文字列は `False` です。**見た目が同じでも型が違えば別物**です。

第7回で扱ったとおり、`input()` の結果は文字列なので、数値と比べるときは `int()` で変換してください。

## and と or

複数の条件を組み合わせます。

```py:and_or.py
print(True and False)
print(True or False)
```

```
False
True
```

- `and` … **両方**が成立するとき `True`
- `or` … **どちらか一方**でも成立すれば `True`

実際の条件で使うとこうなります。

```py:and_or_use.py
is_member = True
age = 15

print(is_member and age >= 18)
print(is_member or age >= 18)
```

```
False
True
```

日本語の「かつ」「または」と同じ感覚で読めます。

### notで否定する

```py:not_use.py
print(not True)

is_member = True
age = 15

print(not (is_member and age >= 18))
```

```
False
True
```

`not` は続く条件をひっくり返します。カッコを付けないと、`not is_member` だけが否定されてしまうので注意してください。

### 使いどころ

```py:login_check.py
is_logged_in = False
name = ""

if not is_logged_in:
    print("ログインしてください")

if not name:
    print("名前が入力されていません")
```

```
ログインしてください
名前が入力されていません
```

`not` は「〜でないなら」という早期チェックで頻出します。

:::message
`and` と `or` を混ぜるときは、**カッコを付けて意図を明示**してください。`and` のほうが `or` より優先されますが、優先順位に頼ると読み手が誤読します。
:::

## 範囲はそのまま書ける

Python特有の便利な書き方です。

```py:chained.py
age = 25

print(18 <= age and age < 65)
print(18 <= age < 65)
```

```
True
True
```

**`18 <= age < 65` と、数学と同じ形で書けます。** 他の多くの言語ではできません。

条件が短くなり、`age` を2回書かずに済むので、書き間違いも減ります。範囲の判定では積極的に使ってください。

## inで含まれるかを判定する

```py:in_operator.py
fruits = ["りんご", "みかん"]

print("りんご" in fruits)
print("ぶどう" in fruits)
```

```
True
False
```

第6回で文字列に対して使ったのと同じ `in` です。リストにも使えます（リストは第16回で扱います）。

```py:in_string.py
print("Py" in "Python")
print("py" not in "Python")
```

```
True
True
```

`or` を並べるより読みやすくなる場面があります。

```py:in_vs_or.py
x = 5

print(x == 5 or x == 10)
print(x in (5, 10))
```

```
True
True
```

条件が3つ4つと増えるほど、`in` のほうが短く正確になります。

## 真・偽とみなされる値

Pythonでは `True` / `False` 以外の値も、条件として使えます。**その際に「偽」とみなされる値が決まっています。**

```py:truthy.py
print(bool(0))
print(bool(1))
print(bool(""))
print(bool("a"))
print(bool([]))
print(bool([1]))
print(bool(None))
```

```
False
True
False
True
False
True
False
```

偽になるのは次のものです。

- `False`
- `0`、`0.0`
- `""`（空文字列）
- `[]`（空のリスト）、`{}`（空の辞書）、`()`（空のタプル）
- `None`

**「空っぽ・ゼロ・無い」が偽**と覚えると分かりやすいです。それ以外はすべて真になります。

```py:truthy_edge.py
print(bool(" "))
print(bool("0"))
print(bool(0.0))
```

```
True
True
False
```

スペース1つの文字列 `" "` は**空ではない**ので真です。文字列の `"0"` も、中身がある文字列なので真になります。ここは間違えやすいところです。

### 実際の使い方

```py:truthy_use.py
name = ""

if not name:
    print("名前が入力されていません")

items = []

if items:
    print("データがあります")
else:
    print("データがありません")
```

```
名前が入力されていません
データがありません
```

`len(items) == 0` と書かずに `if items:` で済みます。Pythonらしい書き方として広く使われています。

## つまずきポイント

### 「0が入力されたのに未入力扱いになる」

真偽とみなされる値の落とし穴です。

```py:zero_bug.py
count = 0

if count:
    print(f"{count}件あります")
else:
    print("件数が指定されていません")
```

```
件数が指定されていません
```

`0` は偽なので、「0件」と「未指定」を区別できません。**値の有無を確認したいなら、`None` と明示的に比較**します。

```py:zero_fixed.py
count = 0

if count is not None:
    print(f"{count}件あります")
else:
    print("件数が指定されていません")
```

```
0件あります
```

`None` との比較は `==` ではなく **`is` を使う**のが慣例です。次の章で扱います。

### `==` と `is` を取り違える

```py:is_vs_eq.py
a = [1, 2, 3]
b = [1, 2, 3]

print(a == b)
print(a is b)
```

```
True
False
```

- `==` … **中身**が等しいか
- `is` … **同じ物**か（メモリ上で同一のオブジェクトか）

`a` と `b` は中身が同じですが、別々に作られた2つのリストなので `is` は `False` です。

**普段の比較は `==` を使ってください。** `is` を使うのは `None` / `True` / `False` との比較だけ、と覚えておけば安全です。

```py:is_none.py
value = None

print(value is None)
print(value is not None)
```

```
True
False
```

### `!=` の代わりに `<>` と書く

Python 2で使えた記法で、**Python 3では削除されています。**

```py
print(1 <> 2)
```

```
SyntaxError: invalid syntax
```

古い記事のコードをそのまま使うと踏むことがあります。`!=` を使ってください。

### `and` / `or` が値を返すことを知らない

`and` と `or` は、`True` / `False` ではなく**判定に使った値そのもの**を返します。

```py:and_or_value.py
print(0 or "デフォルト")
print("入力値" or "デフォルト")
print(1 and 2)
```

```
デフォルト
入力値
2
```

`or` は「左が偽なら右を返す」ため、既定値を設定する書き方として使われます。

```py:default_value.py
name = ""
display_name = name or "名無し"

print(display_name)
```

```
名無し
```

便利ですが、**`0` を有効な値として扱いたい場面では誤動作します**（`0` が偽なので右が返る）。前述の `is not None` と使い分けてください。

### `True` と `1` が等しい

```py:bool_int.py
print(True == 1)
print(False == 0)
print(True + True)
```

```
True
True
2
```

Pythonの `bool` は `int` の一種なので、計算に使えてしまいます。条件が成立した回数を数えるときに使うこともありますが、**意図せず数値として扱われて混乱する**ことのほうが多いです。比較結果を足す書き方は避けてください。

## まとめ

- 比較演算子は `==` `!=` `>` `<` `>=` `<=`。`=`（代入）と `==`（比較）は別物
- `and` は両方、`or` はどちらか、`not` は否定。混ぜるときはカッコを付ける
- **範囲は `18 <= age < 65` とそのまま書ける。** Pythonの強み
- `in` で含まれるかを判定できる。`or` を並べるより読みやすい
- **偽とみなされるのは「空っぽ・ゼロ・無い」**：`False` `0` `""` `[]` `{}` `None`
- `0` を有効な値として扱いたいときは `is not None` で明示的に判定する
- `==` は中身、`is` は同一物。`is` は `None` との比較にだけ使う

次は繰り返し処理に入り、条件が成立する間ずっと実行する `while` 文を扱います。手元では、年齢と会員かどうかを入力させて入場判定をするプログラムを書いてみてください。**`bool()` にいろいろな値を渡して、真偽を確認しておく**と、この先の条件式で迷わなくなります。

## 参考・関連

Python公式ドキュメント（真理値判定）：

https://docs.python.org/ja/3/library/stdtypes.html#truth-value-testing

動画版（Python入門シリーズ 第10回「比較演算子と論理演算子」）：

https://youtu.be/[第10回の動画ID]

前の回（第9回「条件分岐 if / elif / else」）：

https://youtu.be/[第9回の動画ID]

シリーズ再生リスト（Python入門 全50話）：

https://www.youtube.com/playlist?list=PLtlAG5kWrwM6D_veosgb_I6aqy1XZ-zP8
`````

---

## 4. 動画版との対応（内部メモ・記事には載せない）

| 動画の章 | 記事のH2 |
|---|---|
| 比較演算子と == の話 | 比較演算子（H3で文字列比較・型違い） |
| andとor | and と or |
| notで否定する | 同上（H3「notで否定する」「使いどころ」） |
| 範囲をそのまま書ける書き方 | 範囲はそのまま書ける |
| inで含まれるか調べる | inで含まれるかを判定する |
| 真偽とみなされる値 | 真・偽とみなされる値 |
| まとめ | まとめ |

記事だけの追加要素：「つまずきポイント」5件。特に「0が未入力扱いになる」と「`==` と `is`」は実務で踏むバグなので、記事側で厚めに扱っている。

検証状況：本文中のコード・実行結果はすべて Python 3.14.2（macOS）で実行して得た出力を貼っている。`1 <> 2` の `SyntaxError` も実行確認済み。
