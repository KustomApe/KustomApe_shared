# Pythonの変数とデータ型｜type()で確かめながら理解する（投稿前）

作成日：2026-07-30
公開先：Zenn
記事タイプ：動画連動（Python入門シリーズ 第3回「変数とデータ型」）
元素案：`Python入門_全50回_概要欄_投稿前.md` 第3回

## 未確定の項目（公開時に差し替え）

- `[第2回の動画ID]` / `[第3回の動画ID]`：本文末尾の動画URLと前の回のリンク
- `topics`：`["python", "beginner", "初心者"]` で仮置き。**投稿画面のサジェストで実在と表記を確認する**
- `published`：原稿段階は `false`。公開時に `true`
- スラッグ `python-variables-and-types`：Zennリポジトリ内で重複していないか確認

## 1. タイトル案

**推奨：** 案1（「Python 変数」「データ型」の2語を素の形で含み、`type()` で確認する記事だと分かるため）

| # | タイトル案 | 文字数 | 狙い |
|---|---|---|---|
| 1 | Pythonの変数とデータ型｜type()で確かめながら理解する | 30 | 検索狙い。主要キーワード2つを前半に |
| 2 | Pythonの変数名の付け方｜動くけれど読みにくい名前をやめる | 30 | 命名で悩んでいる人向け |
| 3 | 「'年齢：' + age」がTypeErrorになる理由｜Pythonの型の話 | 39 | エラー起点 |
| 4 | int・float・str・bool｜Pythonの基本4型を1本で整理する | 36 | 型の一覧を探している人向け |

## 2. メタ情報

- スラッグ：`python-variables-and-types`（26字・半角英小文字とハイフンのみ）
- ディスクリプション（109字）：Pythonの変数とデータ型を、実行結果を確認しながら整理します。値に名前を付ける仕組み、命名のルールと読みやすい付け方、int・float・str・boolの違い、type()での確認、再代入で型が変わることまでを扱います。
- トピック：python / beginner / 初心者（最大5個、上記の通り要確認）
- 想定読者：`print()` は書けるが、変数と型がまだピンと来ていない人
- 狙う検索語：`Python 変数` / `Python データ型` / `Python type 関数` / `Python 変数名 ルール` / `Python 再代入`

---

## 3. 本文（Zenn）

以下をそのまま `articles/python-variables-and-types.md` に貼る。

`````markdown
---
title: "Pythonの変数とデータ型｜type()で確かめながら理解する"
emoji: "📦"
type: "tech"
topics: ["python", "beginner", "初心者"]
published: false
---

`print()` で文字を出せるようになると、次に出てくるのが変数です。「値に名前を付けるもの」と説明されますが、それが何の役に立つのかは、実際に困る場面を見ないと分かりません。型についても同じで、`int` や `str` という言葉だけ覚えても使いどころが見えません。

この記事では、**同じ値を何度も書く不便さ**から出発して、変数を導入します。そのうえで、Pythonが扱う基本のデータ型を `type()` で確認しながら整理します。読み終わると、`'年齢：' + age` がエラーになる理由を自分で説明できるようになります。

動画版（Python入門シリーズ 第3回）もあります。リンクは記事の最後に置いています。

## 前提

- この記事のコードは **Python 3.14.2** で実行結果を確認しています
- Python 3.8以降であれば同じように動きます。エラーメッセージの文面はバージョンによって多少変わります
- `print()` が使えて、`.py` ファイルを実行できる状態を前提にしています

## 変数が無いとどうなるか

商品の値段を3か所で使うコードを、変数なしで書いてみます。

```py:no_variable.py
print("単価は120円です")
print("3個で" + str(120 * 3) + "円です")
print("10個で" + str(120 * 10) + "円です")
```

```
単価は120円です
3個で360円です
10個で1200円です
```

動きます。しかし値段が130円に変わったら、**3か所すべてを直す**ことになります。1か所直し忘れると、そこだけ古い値段のまま表示されます。

値に名前を付けて、1か所で管理するのが変数です。

```py:with_variable.py
price = 120

print("単価は" + str(price) + "円です")
print("3個で" + str(price * 3) + "円です")
print("10個で" + str(price * 10) + "円です")
```

```
単価は120円です
3個で360円です
10個で1200円です
```

出力は同じですが、値段を変えるときに直すのは `price = 120` の1行だけになりました。

`=` は「等しい」ではなく、**右側の値を左側の名前に入れる**という意味です。数学の等号と読み方が違う点に注意してください。

## 変数を作って使う

作り方は `名前 = 値` の1行だけです。宣言や型の指定は要りません。

```py:variable_basic.py
name = "佐藤"
age = 28

print(name)
print(age)
```

```
佐藤
28
```

作った変数は、計算にもそのまま使えます。

```py:variable_calc.py
price = 120
count = 3
total = price * count

print(total)
```

```
360
```

`total` には計算した結果の `360` が入っています。**`price * count` という式が保存されているわけではありません。** あとで `count` を変えても、`total` は自動では変わりません。ここは最初のうち勘違いしやすいところです。

## 変数の名前の付け方

守らないと動かないルールと、守ると読みやすくなる習慣があります。

### 動かなくなるルール

- **数字から始められない**

```py
1st = 10
```

```
SyntaxError: invalid decimal literal
```

- **予約語は使えない**。`class` `if` `for` `return` などPythonが文法で使う語です

```py
class = "3年A組"
```

```
SyntaxError: invalid syntax
```

予約語の一覧はこれで確認できます。

```py:keywords.py
import keyword

print(keyword.kwlist)
```

```
['False', 'None', 'True', 'and', 'as', 'assert', 'async', 'await', 'break', 'class', 'continue', 'def', 'del', 'elif', 'else', 'except', 'finally', 'for', 'from', 'global', 'if', 'import', 'in', 'is', 'lambda', 'nonlocal', 'not', 'or', 'pass', 'raise', 'return', 'try', 'while', 'with', 'yield']
```

- **大文字と小文字は別の変数として扱われる**

```py
name = "さとう"
print(Name)
```

```
NameError: name 'Name' is not defined. Did you mean: 'name'?
```

Pythonは「もしかして」まで教えてくれます。エラーメッセージは最後まで読む価値があります。

### 読みやすくするための習慣

- **すべて小文字、単語の区切りはアンダースコア**（スネークケース）：`user_name`、`total_price`
- **中身が分かる名前にする**：`a` や `data` ではなく `price`、`user_count`
- **短くしすぎない**：`usr_nm` より `user_name` のほうが、3日後の自分に優しい

```py:naming.py
# 読みにくい
a = 120
b = 3
c = a * b

# 読みやすい
unit_price = 120
quantity = 3
total_price = unit_price * quantity

print(c, total_price)
```

```
360 360
```

どちらも同じ結果です。**コンピュータには違いがなく、人間にだけ違いがある**というのが、命名の本質です。

## Pythonの主なデータ型

値には種類があります。入門で使うのは主に4つです。

| 型 | 何を表すか | 例 |
|---|---|---|
| `int` | 整数 | `10`、`-3`、`0` |
| `float` | 小数 | `3.14`、`-0.5`、`5.0` |
| `str` | 文字列 | `"こんにちは"`、`'A'` |
| `bool` | 真偽値（はい／いいえ） | `True`、`False` |

もう1つ、「値が無い」ことを表す `None` があります。

```py:types.py
count = 10
height = 170.5
name = "さとう"
is_member = True
result = None

print(count)
print(height)
print(name)
print(is_member)
print(result)
```

```
10
170.5
さとう
True
None
```

`True` と `False` は**先頭が大文字**です。`true` と書くとエラーになります。

## type()で型を調べる

値がどの型なのかは `type()` で確認できます。

```py:check_type.py
print(type(10))
print(type(3.14))
print(type("こんにちは"))
print(type(True))
print(type(None))
```

```
<class 'int'>
<class 'float'>
<class 'str'>
<class 'bool'>
<class 'NoneType'>
```

`<class 'int'>` の `int` の部分が型の名前です。`class` という語が出てきますが、いまは気にしなくて構いません（第40回で扱います）。

見た目が似ていても型が違う、という例を見ておきます。

```py:type_diff.py
print(type(10))
print(type("10"))
print(type(10.0))
```

```
<class 'int'>
<class 'str'>
<class 'float'>
```

`10` と `"10"` は別物です。クォートで囲むと、**数値ではなく文字として**扱われます。この区別が、次の章のエラーの正体です。

計算に使うとこうなります。

```py:type_calc.py
print(10 + 5)
print("10" + "5")
print(10 * 3)
print("10" * 3)
```

```
15
105
30
101010
```

`+` は、数値なら足し算、文字列ならつなげる操作になります。`*` も、文字列に対しては繰り返しになります。**同じ記号でも、型によって意味が変わる**ということです。

## 再代入と、型が変わること

変数の中身は何度でも上書きできます。

```py:reassign.py
age = 28
print(age)

age = 29
print(age)

age = age + 1
print(age)
```

```
28
29
30
```

3つ目の `age = age + 1` は、右側で「いまの `age`（29）に1を足した値」を計算し、それを `age` に入れ直しています。**右側を先に計算してから左に入れる**という順番で読んでください。

Pythonでは、入れる値の型が変わっても構いません。

```py:retype.py
x = 10
print(type(x))

x = "じつは文字列"
print(type(x))
```

```
<class 'int'>
<class 'str'>
```

型を宣言する言語（JavaやCなど）ではエラーになる書き方です。Pythonは柔軟ですが、**裏を返せば型の間違いに気づきにくい**ということでもあります。だから `type()` で確認する癖が役に立ちます。

## つまずきポイント

### TypeError: can only concatenate str (not "int") to str

文字列と数値を `+` でつなごうとしたときに出ます。入門で最も多いエラーの1つです。

```py
age = 28
print("年齢：" + age)
```

```
TypeError: can only concatenate str (not "int") to str
```

「`str` に連結できるのは `str` だけ（`int` は不可）」と言っています。直し方は2つあります。

```py:fix_typeerror.py
age = 28

# 方法1：数値を文字列に変換する
print("年齢：" + str(age))

# 方法2：カンマで渡す（print()が間を空けてくれる）
print("年齢：", age)
```

```
年齢：28
年齢： 28
```

方法2は自動で半角スペースが入るので、見た目が少し変わります。第6回で扱うf-stringを使うのが最終的にはいちばん楽ですが、いまは `str()` で変換すると覚えておけば十分です。

### NameError: name 'xxx' is not defined

その名前の変数がまだ作られていないときに出ます。原因はほぼタイプミスです。

```py
user_name = "さとう"
print(usre_name)
```

```
NameError: name 'usre_name' is not defined. Did you mean: 'user_name'?
```

`Did you mean:` が候補を出してくれます。**大文字小文字の違い**もこのエラーになるので、変数名は補完機能（VS Codeで途中まで打つと候補が出る）を使って入力すると事故が減ります。

### 変数を上書きしたつもりが、別の変数を作っていた

```py:overwrite.py
total_price = 100
total_prices = 200

print(total_price)
```

```
100
```

エラーが出ないので気づきにくい失敗です。単数形と複数形、`_` の有無は特に混ざりやすいので、**名前は補完で入力する**のが確実です。

### 組み込みの名前を変数名にしてしまう

`list` `str` `type` `sum` などはPythonが用意している関数の名前です。変数名に使っても動きますが、その後で本来の機能が使えなくなります。

```py:shadowing.py
type = "会員"
print(type)
```

```
会員
```

このあと `type(10)` を呼ぶと、文字列を関数として呼び出すことになりエラーになります。**エディタで色が付く名前は避ける**と覚えておくと安全です。

## まとめ

- 変数は `名前 = 値` で作る。`=` は「等しい」ではなく「右の値を左に入れる」
- 変数を使うと、値を1か所で管理できる。直す場所が1つになる
- 変数名は小文字とアンダースコア。数字始まりと予約語は使えず、大文字小文字は区別される
- 基本の型は `int` / `float` / `str` / `bool`。`type()` で確認できる
- `10` と `"10"` は別物。`+` は型によって足し算にも連結にもなる
- 再代入は何度でもでき、型が変わっても構わない

次は、数値の計算に絞って演算子を一通り扱います。まずは手元で `type()` をいろいろな値に対して実行し、**自分が思っている型と一致しているか**を確かめてみてください。`"10" + 10` をわざと実行してエラーを出しておくと、この先の型変換の話が入りやすくなります。

## 参考・関連

Python公式ドキュメント（組み込み型）：

https://docs.python.org/ja/3/library/stdtypes.html

動画版（Python入門シリーズ 第3回「変数とデータ型」）：

https://youtu.be/[第3回の動画ID]

前の回（第2回「printとコメント — プログラムが動く仕組み」）：

https://youtu.be/[第2回の動画ID]

シリーズ再生リスト（Python入門 全50話）：

https://www.youtube.com/playlist?list=PLtlAG5kWrwM6D_veosgb_I6aqy1XZ-zP8
`````

---

## 4. 動画版との対応（内部メモ・記事には載せない）

| 動画の章 | 記事のH2 |
|---|---|
| 変数とは何か | 変数が無いとどうなるか |
| 変数に値を入れて使う | 変数を作って使う |
| 変数の名前の付け方 | 変数の名前の付け方（H3で「動かなくなるルール」「読みやすくするための習慣」） |
| データ型の種類 | Pythonの主なデータ型 |
| type()で型を調べる | type()で型を調べる |
| 再代入してみる | 再代入と、型が変わること |
| まとめ | まとめ |

記事だけの追加要素：「つまずきポイント」4件。`TypeError: can only concatenate str` は検索流入が特に多いため、エラーメッセージを原文で載せている。

検証状況：本文中のコード・実行結果・エラーメッセージはすべて Python 3.14.2（macOS）で実行して得た出力を貼っている。`keyword.kwlist` の内容も 3.14.2 の実出力。
