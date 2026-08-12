# Pythonのfor文とrange()｜range(5)が5を含まない理由（投稿前）

作成日：2026-07-30
公開先：Zenn
記事タイプ：動画連動（Python入門シリーズ 第12回「for文とrange()」）
元素案：`Python入門_全50回_概要欄_投稿前.md` 第12回

## 未確定の項目（公開時に差し替え）

- `[第11回の動画ID]` / `[第12回の動画ID]`：本文末尾の動画URLと前の回のリンク
- `topics`：`["python", "beginner", "初心者"]` で仮置き。**投稿画面のサジェストで実在と表記を確認する**
- `published`：原稿段階は `false`。公開時に `true`
- スラッグ `python-for-range`：Zennリポジトリ内で重複していないか確認

## 1. タイトル案

**推奨：** 案1（「Python for range」の検索を拾いつつ、最も多い誤解を先に提示できるため）

| # | タイトル案 | 文字数 | 狙い |
|---|---|---|---|
| 1 | Pythonのfor文とrange()｜range(5)が5を含まない理由 | 30 | 検索狙い＋誤解の解消 |
| 2 | enumerate()で番号付きループを書く｜Pythonのfor文 | 30 | 具体的な機能から入る |
| 3 | `for i in range(len(items))` をやめる｜Pythonらしいループ | 40 | 書き方の改善狙い |
| 4 | Pythonのrange()の引数3つ｜開始・終了・ステップの意味 | 32 | 引数の意味を探している人向け |

## 2. メタ情報

- スラッグ：`python-for-range`（16字・半角英小文字とハイフンのみ）
- ディスクリプション（106字）：Pythonのfor文とrange()を実行結果つきで整理します。range()の3つの書き方、リストや文字列を1つずつ処理する方法、enumerate()での番号付きループ、for文とwhile文の使い分けまでを扱います。
- トピック：python / beginner / 初心者（最大5個、上記の通り要確認）
- 想定読者：`while` は書けるが、`for` と `range()` の引数の意味が曖昧な人
- 狙う検索語：`Python for` / `Python range` / `Python enumerate` / `Python ループ 番号` / `Python for while 違い`

---

## 3. 本文（Zenn）

以下をそのまま `articles/python-for-range.md` に貼る。

`````markdown
---
title: "Pythonのfor文とrange()｜range(5)が5を含まない理由"
emoji: "🔂"
type: "tech"
topics: ["python", "beginner", "初心者"]
published: false
---

Pythonで最もよく使う繰り返しが `for` 文です。`while` と違ってカウンタ変数を自分で進める必要がなく、**進め忘れによる無限ループが起きません。**

つまずきどころは `range()` の引数です。`range(5)` は5回繰り返しますが、出てくる値は `0` から `4` までで、`5` は含まれません。ここを曖昧にしたままだと、1つ多い・1つ少ないという間違いを繰り返します。

この記事では、`for` の基本、`range()` の3つの書き方、`enumerate()` での番号付きループまでを実行結果つきで確認します。

動画版（Python入門シリーズ 第12回）もあります。リンクは記事の最後に置いています。

## 前提

- この記事のコードは **Python 3.14.2** で実行結果を確認しています
- Python 3.8以降であれば同じように動きます
- `while` 文（第11回）が分かっている前提で進めます
- リストは第16回で詳しく扱います。この記事では「複数の値がまとまったもの」として使います

## for文の基本

```py:for_basic.py
for i in range(3):
    print(f"{i}回目")
```

```
0回目
1回目
2回目
```

形は次のとおりです。

```
for 変数 in 繰り返すもの:
    繰り返す処理
```

`while` と違って、**カウンタを進める行がありません。** `for` が自動で次の値を取り出してくれます。

`i` という変数名は慣例です（index の頭文字）。中身が分かるなら `count` でも `number` でも構いません。

## range()の3つの書き方

`range()` は「連続した数値の並び」を作ります。中身を確認するには `list()` で包みます。

### 1. 終了値だけを渡す

```py:range1.py
print(list(range(5)))
```

```
[0, 1, 2, 3, 4]
```

**0から始まり、5の手前まで**です。`5` は含まれません。

これは第5回のスライスと同じ考え方です。「終わりの値は含まない」という決まりで統一されています。

なぜこうなっているかというと、**`range(5)` の要素数がそのまま5個**になるからです。「5回繰り返したい」と思ったら `range(5)` と書けます。

### 2. 開始値と終了値を渡す

```py:range2.py
print(list(range(2, 6)))
```

```
[2, 3, 4, 5]
```

2から始まり、6の手前までです。要素数は `6 - 2` で4個になります。

1から10までを扱いたいときは `range(1, 11)` と書きます。**終了値は「欲しい最後の値 + 1」**です。

```py:range_sum.py
total = 0

for i in range(1, 11):
    total += i

print(total)
```

```
55
```

### 3. ステップを渡す

3つ目の引数で、いくつ飛ばしにするかを指定します。

```py:range3.py
print(list(range(0, 10, 2)))
print(list(range(10, 0, -1)))
```

```
[0, 2, 4, 6, 8]
[10, 9, 8, 7, 6, 5, 4, 3, 2, 1]
```

マイナスを指定すると逆順になります。カウントダウンに使えます。

範囲が成立しないときは、エラーではなく**空**になります。

```py:range_empty.py
print(list(range(0)))
print(list(range(5, 1)))
```

```
[]
[]
```

`for` に渡すと、中の処理が1度も実行されません。「ループが動かない」ときは、`range()` の中身を `list()` で確認してみてください。

:::message
`range()` 自体はリストではありません。必要になった値をその都度作る仕組みなので、`range(10000000)` と書いてもメモリを大量に使いません。中身を見たいときだけ `list()` で変換します。
:::

## リストや文字列を1つずつ処理する

`for` は数値だけでなく、**複数の値がまとまったもの**なら何でも回せます。

```py:for_list.py
fruits = ["りんご", "みかん", "ぶどう"]

for fruit in fruits:
    print(fruit)
```

```
りんご
みかん
ぶどう
```

`range()` を使っていない点に注目してください。**中身が直接1つずつ取り出されます。**

文字列も1文字ずつ取り出せます。

```py:for_str.py
for char in "Python":
    print(char, end=" ")

print()
```

```
P y t h o n 
```

変数名は、中身が分かる単数形にすると読みやすくなります（`fruits` から1つ取り出すので `fruit`）。

## enumerate()で番号を付ける

「何番目か」も一緒に欲しい場面はよくあります。

```py:enumerate_basic.py
fruits = ["りんご", "みかん", "ぶどう"]

for i, fruit in enumerate(fruits):
    print(i, fruit)
```

```
0 りんご
1 みかん
2 ぶどう
```

`enumerate()` は「番号と中身」の組を返します。受け取る変数を2つ書く点がポイントです。

番号は0から始まります。1から始めたいときは、2つ目の引数で開始値を指定します。

```py:enumerate_start.py
fruits = ["りんご", "みかん", "ぶどう"]

for i, fruit in enumerate(fruits, 1):
    print(f"{i}番目：{fruit}")
```

```
1番目：りんご
2番目：みかん
3番目：ぶどう
```

自分で `i + 1` と書くより、こちらのほうが意図が明確です。

### range(len(...))を使わない

初学者がよく書く形と比べます。

```py:range_len.py
fruits = ["りんご", "みかん", "ぶどう"]

for i in range(len(fruits)):
    print(i, fruits[i])
```

```
0 りんご
1 みかん
2 ぶどう
```

結果は同じですが、`fruits[i]` という取り出しが1手間増えています。番号が不要なら、そもそも `for fruit in fruits:` で足ります。**番号が要るなら `enumerate()`** を使ってください。

`range(len(...))` が必要になるのは、ループの中でリストの別の位置を参照する場合など、限られた場面だけです。

## forとwhileの使い分け

| 状況 | 使うもの |
|---|---|
| 繰り返す回数が決まっている | `for` |
| リストや文字列の中身を1つずつ処理する | `for` |
| 何回繰り返すか分からない（条件次第） | `while` |
| ユーザーの入力や外部の状態で終わりが決まる | `while` |

**回数を言えるなら `for`** です。カウンタの進め忘れが起きないぶん、`for` のほうが安全です。

同じ処理を両方で書いて比べます。

```py:for_vs_while.py
count = 1
while count <= 3:
    print(count)
    count += 1

for count in range(1, 4):
    print(count)
```

```
1
2
3
1
2
3
```

`for` は3行が2行になり、`count += 1` を忘れる余地がありません。

## 合計・最大・最小はもっと短く書ける

`for` で自分で計算する前に、標準で用意されている関数を知っておくと楽です。

```py:builtin_agg.py
numbers = [30, 10, 50, 20]

print(sum(numbers))
print(max(numbers))
print(min(numbers))
print(len(numbers))
```

```
110
50
10
4
```

`range()` にもそのまま使えます。

```py:sum_range.py
print(sum(range(1, 101)))
```

```
5050
```

1から100までの合計が1行で出ます。**ループを書く前に、既にある関数で済まないかを考える**のは、この先ずっと役に立つ習慣です。

## つまずきポイント

### 1つ多い・1つ少ない（オフバイワン）

いちばん多い間違いです。

```py:offbyone.py
print(list(range(1, 10)))
print(list(range(1, 11)))
```

```
[1, 2, 3, 4, 5, 6, 7, 8, 9]
[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
```

**「終了値は含まれない」**を思い出してください。1〜10が欲しければ `range(1, 11)` です。

迷ったら `list(range(...))` で中身を表示して確認するのがいちばん確実です。

### TypeError: 'int' object is not iterable

`range()` を書き忘れて、数値をそのまま渡したときに出ます。

```py
for i in 5:
    print(i)
```

```
TypeError: 'int' object is not iterable
```

`for` に渡せるのは「複数の値がまとまったもの」です。数値そのものは回せません。`range(5)` に直してください。

### IndexError: list index out of range

`range()` の終了値を間違えて、存在しない位置を指定したときに出ます。

```py
fruits = ["りんご", "みかん", "ぶどう"]

for i in range(len(fruits) + 1):
    print(fruits[i])
```

```
りんご
みかん
ぶどう
IndexError: list index out of range
```

3件のリストで使える番号は `0` `1` `2` です。`len(fruits)` は3なので、`range(len(fruits))` がちょうど正しくなります。`+ 1` は不要です。

### ループ変数をループの外で使う

```py:loop_var.py
for i in range(3):
    pass

print(i)
```

```
2
```

`for` を抜けたあとも、変数には**最後の値が残っています。** これは意図的な仕様ですが、後ろのコードで同じ名前を使うと混乱の元です。

ループが1度も実行されなかった場合は、変数自体が存在しません。

```py
for i in range(0):
    pass

print(i)
```

```
NameError: name 'i' is not defined. Did you mean: 'id'?
```

### ループの中でリストを変更する

第16回以降で扱う内容ですが、原因はここにあります。

```py:modify_in_loop.py
numbers = [1, 2, 3, 4]

for n in numbers:
    if n % 2 == 0:
        numbers.remove(n)

print(numbers)
```

```
[1, 3]
```

この例はたまたま正しく見えますが、**回している最中のリストを変更するのは危険**です。要素を削除すると位置がずれ、飛ばされる要素が出ます。

新しいリストを作るのが安全です。

```py:modify_safe.py
numbers = [1, 2, 3, 4]

odd_numbers = []
for n in numbers:
    if n % 2 != 0:
        odd_numbers.append(n)

print(odd_numbers)
```

```
[1, 3]
```

## まとめ

- `for 変数 in 繰り返すもの:` の形。**カウンタを自分で進めなくてよい**
- `range(5)` は `0` から `4`。**終了値は含まれない**ので、要素数がそのまま5個になる
- `range(開始, 終了)` と `range(開始, 終了, ステップ)` も使える。ステップにマイナスで逆順
- リストや文字列は `range()` を使わず、そのまま `for` に渡せる
- 番号が欲しいときは `enumerate()`。`range(len(...))` は基本的に不要
- 回数が決まっているなら `for`、決まっていないなら `while`
- 合計・最大・最小は `sum()` `max()` `min()` で済む

次は、ループを途中で抜ける `break`、その回だけ飛ばす `continue` を扱います。手元では、`range()` の引数をいろいろ変えて `list()` で中身を確認してみてください。**「終了値は含まれない」を目で見て確認しておく**ことが、オフバイワンを防ぐ最短の方法です。

## 参考・関連

Python公式ドキュメント（for 文）：

https://docs.python.org/ja/3/tutorial/controlflow.html#for-statements

動画版（Python入門シリーズ 第12回「for文とrange()」）：

https://youtu.be/[第12回の動画ID]

前の回（第11回「while文で繰り返す」）：

https://youtu.be/[第11回の動画ID]

シリーズ再生リスト（Python入門 全50話）：

https://www.youtube.com/playlist?list=PLtlAG5kWrwM6D_veosgb_I6aqy1XZ-zP8
`````

---

## 4. 動画版との対応（内部メモ・記事には載せない）

| 動画の章 | 記事のH2 |
|---|---|
| for文の基本 | for文の基本 |
| range()を使う | range()の3つの書き方（H3「終了値だけ」） |
| range()の開始・終了・ステップ | 同上（H3「開始値と終了値」「ステップ」） |
| リストや文字列をループする | リストや文字列を1つずつ処理する |
| enumerate()で番号を付ける | enumerate()で番号を付ける（H3「range(len(...))を使わない」） |
| forとwhileの使い分け | forとwhileの使い分け |
| まとめ | 合計・最大・最小はもっと短く書ける ＋ まとめ |

記事だけの追加要素：`sum()` `max()` `min()` の紹介（記事は検索で単発に読まれるため、実務で使う近道を示しておく）と「つまずきポイント」5件。

検証状況：本文中のコード・実行結果・エラーメッセージはすべて Python 3.14.2（macOS）で実行して得た出力を貼っている。
