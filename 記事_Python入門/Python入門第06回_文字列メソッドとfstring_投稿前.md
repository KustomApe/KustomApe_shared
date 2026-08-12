# Pythonの文字列メソッドとf-string｜strip・split・joinと書式指定（投稿前）

作成日：2026-07-30
公開先：Zenn
記事タイプ：動画連動（Python入門シリーズ 第6回「文字列メソッドとf-string」）
元素案：`Python入門_全50回_概要欄_投稿前.md` 第6回

## 未確定の項目（公開時に差し替え）

- `[第5回の動画ID]` / `[第6回の動画ID]`：本文末尾の動画URLと前の回のリンク
- `topics`：`["python", "beginner", "string", "初心者"]` で仮置き。**投稿画面のサジェストで実在と表記を確認する**
- `published`：原稿段階は `false`。公開時に `true`
- スラッグ `python-string-methods-fstring`：Zennリポジトリ内で重複していないか確認

## 1. タイトル案

**推奨：** 案1（`strip` `split` `join` `f-string` という個別の検索語をまとめて拾えるため）

| # | タイトル案 | 文字数 | 狙い |
|---|---|---|---|
| 1 | Pythonの文字列メソッドとf-string｜strip・split・joinと書式指定 | 41 | 検索狙い。頻出メソッド名を並べる |
| 2 | f-stringの書式指定まとめ｜桁揃え・小数点以下・カンマ区切り | 32 | 書式指定だけを探している人向け |
| 3 | 文字列を「+」で組み立てるのをやめる｜Pythonのf-string入門 | 35 | 悩み起点 |
| 4 | Pythonのsplitとjoin｜文字列とリストを行き来する | 29 | 対の操作として理解したい人向け |

## 2. メタ情報

- スラッグ：`python-string-methods-fstring`（29字・半角英小文字とハイフンのみ）
- ディスクリプション（113字）：Pythonでよく使う文字列メソッド（upper・strip・replace・split・join・find）と、f-stringによる変数の埋め込み・書式指定を実行結果つきでまとめます。カンマ区切りや桁揃え、小数点以下の桁数の指定まで扱います。
- トピック：python / beginner / string / 初心者（最大5個、上記の通り要確認）
- 想定読者：文字列を `+` で組み立てていて、書きづらさを感じ始めた人
- 狙う検索語：`Python 文字列 メソッド` / `Python strip` / `Python split join` / `Python f-string 書式` / `Python 数値 カンマ区切り`

---

## 3. 本文（Zenn）

以下をそのまま `articles/python-string-methods-fstring.md` に貼る。

`````markdown
---
title: "Pythonの文字列メソッドとf-string｜strip・split・joinと書式指定"
emoji: "🧵"
type: "tech"
topics: ["python", "beginner", "string", "初心者"]
published: false
---

文字列を組み立てるとき、`"名前：" + name + "／年齢：" + str(age) + "歳"` のような書き方をしていると、クォートと `+` のどちらかを落として毎回エラーになります。読むのも大変です。

Pythonにはこれを解決するf-stringがあり、加工用のメソッドも一通り揃っています。**実務でいちばん使用頻度が高い回**です。

この記事では、よく使う文字列メソッドと、f-stringの書き方・書式指定を実行結果つきでまとめます。読み終わると、入力データの空白を取り除いて整え、数値をカンマ区切りで表示する、といった処理が書けるようになります。

動画版（Python入門シリーズ 第6回）もあります。リンクは記事の最後に置いています。

## 前提

- この記事のコードは **Python 3.14.2** で実行結果を確認しています
- f-stringはPython 3.6以降で使えます
- 文字列のインデックスとスライス（第5回）までは分かっている前提で進めます

## メソッドとは何か

`len(word)` のように関数に渡す形ではなく、`word.upper()` のように**値の後ろにドットを付けて呼ぶ**関数をメソッドと呼びます。

```py:method_intro.py
word = "python"

print(len(word))
print(word.upper())
```

```
6
PYTHON
```

「その値に対する操作」がメソッドとしてまとまっている、と捉えてください。VS Codeで文字列の変数のあとに `.` を打つと、使えるメソッドの一覧が出ます。

**重要な性質が1つあります。文字列メソッドは元の文字列を変更しません。** 第5回で見たとおり文字列はイミュータブルなので、加工した**新しい文字列が返ってくる**だけです。

```py:method_immutable.py
word = "python"

word.upper()
print(word)

word = word.upper()
print(word)
```

```
python
PYTHON
```

1回目は結果を捨てているので、`word` は変わりません。**戻り値を受け取る**必要があります。

## 大文字・小文字を変換する

```py:case.py
name = "python programming"

print(name.upper())
print(name.lower())
print(name.title())
print(name.capitalize())
```

```
PYTHON PROGRAMMING
python programming
Python Programming
Python programming
```

- `upper()` … すべて大文字
- `lower()` … すべて小文字
- `title()` … 単語ごとに先頭だけ大文字
- `capitalize()` … 文全体の先頭だけ大文字

`lower()` は、入力の表記ゆれを吸収する場面で使います。「YES」でも「Yes」でも「yes」でも同じ扱いにしたいときは、比較する前に `lower()` を通します。

## strip / replace で整える

### strip：前後の空白を取り除く

フォームやファイルから読み込んだ文字列には、余計な空白や改行が付いていることがよくあります。

```py:strip.py
raw = "  さとう たろう\n"

print(repr(raw))
```

```
'  さとう たろう\n'
```

`repr()` を通して表示しています。そのまま `print()` すると空白も改行も目に見えないので、**確認したいときは `repr()` を挟む**と分かりやすくなります。

前後を削るメソッドは3つあります。

```py:strip2.py
raw = "  さとう たろう\n"

print(repr(raw.strip()))
print(repr(raw.lstrip()))
print(repr(raw.rstrip()))
```

```
'さとう たろう'
'さとう たろう\n'
'  さとう たろう'
```

- `strip()` … 前後の両方
- `lstrip()` … 左（前）だけ
- `rstrip()` … 右（後ろ）だけ

**間の空白は削られません。** 対象は前後だけです。

引数を渡すと、その文字を削ります。

```py:strip_arg.py
print("---price---".strip("-"))
```

```
price
```

### replace：置き換える

```py:replace.py
text = "2026/07/30"

print(text.replace("/", "-"))
print("あいうえお".replace("う", ""))
```

```
2026-07-30
あいえお
```

置き換え先を空文字列にすると、削除になります。

第5回で見たとおり `text[4] = "-"` はエラーになりますが、`replace()` なら書けます。**新しい文字列が返る**という点は変わりません。

## split と join

### split：文字列をリストに分ける

```py:split.py
print("a,b,c".split(","))
print("2026-07-30".split("-"))
```

```
['a', 'b', 'c']
['2026', '07', '30']
```

角カッコで囲まれた形が返ります。これはリスト（第16回で扱います）です。いまは「複数の値がまとまったもの」と考えてください。

引数を省略すると、**空白（スペース・タブ・改行）で分割**します。連続した空白はまとめて扱われます。

```py:split_default.py
print("さとう たろう".split())
print("a\nb\nc".splitlines())
```

```
['さとう', 'たろう']
['a', 'b', 'c']
```

改行で分けたいときは `splitlines()` が確実です。

### join：リストを文字列にまとめる

`split()` の逆です。書き方が少し独特で、**区切り文字のほうにドットを付けます。**

```py:join.py
print("-".join(["2026", "07", "30"]))
print("、".join(["りんご", "みかん"]))
```

```
2026-07-30
りんご、みかん
```

`["2026", "07", "30"].join("-")` ではありません。「この区切り文字で、渡されたものを繋ぐ」と読んでください。

:::message
`join()` に渡せるのは文字列だけです。数値が混ざっていると `TypeError` になります。後半の「つまずきポイント」で扱います。
:::

## 文字列を検索する

### in で含まれるかを調べる

```py:contains.py
mail = "taro@example.com"

print("@" in mail)
print("@" not in mail)
```

```
True
False
```

`in` は演算子で、メソッドではありません。**有無を知りたいだけならこれがいちばん読みやすい**です。

### find / index で位置を調べる

```py:find.py
mail = "taro@example.com"

print(mail.find("@"))
print(mail.find("!"))
```

```
4
-1
```

見つからないときは `-1` を返します。`index()` は同じ動きですが、見つからないと `ValueError` で止まります。

```py:index_method.py
mail = "taro@example.com"

print(mail.index("@"))
```

```
4
```

**「無くても続けたいなら `find`、無いのはおかしいなら `index`」** と使い分けます。

### startswith / endswith / count

```py:startswith.py
mail = "taro@example.com"

print(mail.startswith("taro"))
print(mail.endswith(".com"))
print(mail.count("a"))
```

```
True
True
2
```

ファイルの拡張子の判定に `endswith(".csv")` を使う、といった形で頻出します。

## f-stringで変数を埋め込む

文字列の前に `f` を付けると、`{}` の中に変数や式をそのまま書けます。

```py:fstring.py
name = "さとう"
age = 28

print(f"{name}さんは{age}歳です")
```

```
さとうさんは28歳です
```

`+` で繋いだ場合と比べてみます。

```py:fstring_compare.py
name = "さとう"
age = 28

print(name + "さんは" + str(age) + "歳です")
print(f"{name}さんは{age}歳です")
```

```
さとうさんは28歳です
さとうさんは28歳です
```

結果は同じですが、f-stringには **`str()` が要りません。** 数値でもそのまま埋め込めます。

`{}` の中には式も書けます。

```py:fstring_expr.py
age = 28

print(f"来年は{age + 1}歳です")
print(f"税込{int(1000 * 1.1)}円です")
```

```
来年は29歳です
税込1100円です
```

デバッグに便利な書き方も覚えておくと役に立ちます。

```py:fstring_debug.py
value = 7

print(f"{value=}")
```

```
value=7
```

変数名と値が両方出ます。`print()` で中身を確認するとき、変数名を打ち直さずに済みます。

## f-stringの書式指定

`{}` の中でコロンのあとに指定を書くと、表示形式を整えられます。

### カンマ区切りと小数点以下の桁数

```py:format_number.py
price = 1234567.891

print(f"{price:,}")
print(f"{price:,.2f}")
print(f"{price:.0f}")
print(f"{3.14159:.3f}")
```

```
1,234,567.891
1,234,567.89
1234568
3.142
```

- `,` … 3桁ごとにカンマ
- `.2f` … 小数第2位まで（四捨五入ではなく丸め）
- `.0f` … 小数なし

金額の表示は `f"{price:,.0f}円"` が定番です。

### 桁揃え

```py:format_align.py
print(f"[{'左':<10}]")
print(f"[{'右':>10}]")
print(f"[{'中央':^10}]")
print(f"[{42:>5}]")
print(f"[{42:05}]")
```

```
[左         ]
[         右]
[    中央    ]
[   42]
[00042]
```

- `<` … 左寄せ、`>` … 右寄せ、`^` … 中央寄せ
- 数字は幅
- `05` のように0を先頭に置くと、0埋め

表形式で出力するときに使います。ただし**全角文字は幅2つ分に見えるのに1文字として数えられる**ため、日本語混じりの表はきれいに揃いません。そこは割り切ってください。

### パーセント表示

```py:format_percent.py
print(f"{0.256:.1%}")
```

```
25.6%
```

100倍して `%` を付けてくれます。自分で `* 100` を書く必要はありません。

## つまずきポイント

### 文字列メソッドを呼んだのに変わらない

いちばん多い失敗です。

```py:no_assign.py
name = "  さとう  "

name.strip()
print(repr(name))
```

```
'  さとう  '
```

`strip()` は新しい文字列を返すだけで、`name` 自身は変わりません。**戻り値を受け取ってください。**

```py:assign_fix.py
name = "  さとう  "

name = name.strip()
print(repr(name))
```

```
'さとう'
```

### TypeError: sequence item 0: expected str instance, int found

`join()` に数値が混ざっているときに出ます。

```py
print("-".join([2026, 7, 30]))
```

```
TypeError: sequence item 0: expected str instance, int found
```

`join()` が繋げるのは文字列だけです。数値を含む場合は変換してから渡します。

```py:join_fix.py
numbers = [2026, 7, 30]

print("-".join(str(n) for n in numbers))
```

```
2026-7-30
```

`str(n) for n in numbers` の書き方は第23回（リスト内包表記）で扱います。いまは「全部を文字列に変換してから渡す」とだけ押さえてください。

### f-stringで中カッコそのものを出したい

`{}` は埋め込みの記号なので、そのまま出すには2つ重ねます。

```py:brace.py
name = "さとう"

print(f"{{{name}}}")
```

```
{さとう}
```

内側の1組が変数、外側の2重が `{` と `}` の表示です。

### f-stringのクォートが衝突する

f-stringの中で辞書のキーを書くときなどに起きます。

```py:quote_conflict.py
user = {"name": "さとう"}

print(f"{user['name']}さん")
```

```
さとうさん
```

外側が `"` なら**内側は `'` を使う**と安全です。Python 3.12以降は同じクォートも使えるようになりましたが、古いバージョンでも動く書き方に揃えておくほうが無難です。

## まとめ

- 文字列メソッドは `値.メソッド()` の形。**元の文字列は変わらず、新しい文字列が返る**ので戻り値を受け取る
- `strip()` は前後の空白を取り除く。入力データの整形で必須
- `replace()` は置き換え。空文字列を渡せば削除になる
- `split()` で文字列をリストに、`join()` でリストを文字列に。`join()` は区切り文字にドットを付ける
- 有無の判定は `in`、位置は `find()`（無ければ `-1`）
- f-stringは `f"{変数}"`。`str()` が不要で、`{}` の中に式も書ける
- 書式指定は `{値:,.2f}` の形。カンマ区切り・桁数・桁揃え・パーセントを指定できる

次は、`input()` でキーボードから値を受け取り、対話するプログラムを作ります。手元では、自分の名前の前後にわざと空白を付けた文字列を `strip()` で整え、f-stringで表示してみてください。**`.upper()` の結果を変数に入れ直さずに実行して、変わらないことを確認しておく**と、メソッドの性質が定着します。

## 参考・関連

Python公式ドキュメント（文字列メソッド）：

https://docs.python.org/ja/3/library/stdtypes.html#string-methods

Python公式ドキュメント（書式指定ミニ言語）：

https://docs.python.org/ja/3/library/string.html#format-specification-mini-language

動画版（Python入門シリーズ 第6回「文字列メソッドとf-string」）：

https://youtu.be/[第6回の動画ID]

前の回（第5回「文字列の基本 — インデックスとスライス」）：

https://youtu.be/[第5回の動画ID]

シリーズ再生リスト（Python入門 全50話）：

https://www.youtube.com/playlist?list=PLtlAG5kWrwM6D_veosgb_I6aqy1XZ-zP8
`````

---

## 4. 動画版との対応（内部メモ・記事には載せない）

| 動画の章 | 記事のH2 |
|---|---|
| 大文字・小文字の変換 | メソッドとは何か ＋ 大文字・小文字を変換する |
| strip / replace で整える | strip / replace で整える |
| split と join | split と join |
| 文字列を検索する | 文字列を検索する（H3で in / find / startswith） |
| f-stringで埋め込む | f-stringで変数を埋め込む |
| f-stringの書式指定 | f-stringの書式指定 |
| まとめ | まとめ |

記事だけの追加要素：「メソッドとは何か」（記事は動画と違い前提を飛ばせないため冒頭に置いた）と「つまずきポイント」4件。特に「メソッドを呼んだのに変わらない」は入門者の詰まりどころなので、動画に無くても記事には必要。

検証状況：本文中のコード・実行結果・エラーメッセージはすべて Python 3.14.2（macOS）で実行して得た出力を貼っている。
