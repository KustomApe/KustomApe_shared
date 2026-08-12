# Pythonの関数入門｜defとreturn、returnを書かないとNoneになる（投稿前）

作成日：2026-07-30
公開先：Zenn
記事タイプ：動画連動（Python入門シリーズ 第25回「関数の基本（def・引数・戻り値）」）
元素案：`Python入門_全50回_概要欄_投稿前.md` 第25回

## 未確定の項目（公開時に差し替え）

- `[第24回の動画ID]` / `[第25回の動画ID]`：本文末尾の動画URLと前の回のリンク
- `topics`：`["python", "beginner", "初心者"]` で仮置き。**投稿画面のサジェストで実在と表記を確認する**
- `published`：原稿段階は `false`。公開時に `true`
- スラッグ `python-function-basics`：Zennリポジトリ内で重複していないか確認

## 1. タイトル案

**推奨：** 案1（「Python 関数」の検索を拾いつつ、この回で最も多い詰まり（`None`）を先に示せるため）

| # | タイトル案 | 文字数 | 狙い |
|---|---|---|---|
| 1 | Pythonの関数入門｜defとreturn、returnを書かないとNoneになる | 38 | 検索狙い＋典型的な詰まり |
| 2 | printとreturnは何が違うのか｜Pythonの関数でつまずく所 | 32 | 最頻出の疑問に絞る |
| 3 | 同じコードをコピペするのをやめる｜Pythonの関数の作り方 | 29 | 悩み起点 |
| 4 | TypeError: missing 1 required positional argument の直し方 | 55 | エラー起点 |

## 2. メタ情報

- スラッグ：`python-function-basics`（22字・半角英小文字とハイフンのみ）
- ディスクリプション（110字）：Pythonの関数を実行結果つきで解説します。defによる定義と呼び出し、引数で値を渡す方法、returnで結果を返す仕組み、returnを書かない関数がNoneを返すこと、printとreturnの違い、定義より前に呼べない理由を扱います。
- トピック：python / beginner / 初心者（最大5個、上記の通り要確認）
- 想定読者：同じ処理を何度もコピペしている人。関数の作り方が分からない人
- 狙う検索語：`Python 関数` / `Python def` / `Python return` / `Python return print 違い` / `Python 関数 None`

---

## 3. 本文（Zenn）

以下をそのまま `articles/python-function-basics.md` に貼る。

`````markdown
---
title: "Pythonの関数入門｜defとreturn、returnを書かないとNoneになる"
emoji: "🧰"
type: "tech"
topics: ["python", "beginner", "初心者"]
published: false
---

第24回で書いた集計コードは、上から下まで一直線でした。動きますが、「商品別に集計する部分」を別の場所でも使いたくなったら、コピペするしかありません。コピペした先で1か所だけ直し忘れる——バグの典型的な作り方です。

処理にまとまりを作り、名前を付けるのが関数です。**同じコードを何度も書かなくて済むようになり、プログラムの規模を一段上げられます。**

この記事では、関数の定義と呼び出し、引数、`return` までを実行結果つきで確認します。特に**`print` と `return` の違い**は、この回でいちばん質問が多いところなので、丁寧に扱います。

動画版（Python入門シリーズ 第25回）もあります。リンクは記事の最後に置いています。

## 前提

- この記事のコードは **Python 3.14.2** で実行結果を確認しています
- Python 3.8以降であれば同じように動きます
- リスト・辞書・ループ（第24回まで）が分かっている前提で進めます

## 関数を使わないと何が困るか

税込価格を3か所で計算するコードです。

```py:no_function.py
price_a = 1000
print(f"A商品：{int(price_a * 1.1)}円")

price_b = 2500
print(f"B商品：{int(price_b * 1.1)}円")

price_c = 480
print(f"C商品：{int(price_c * 1.1)}円")
```

```
A商品：1100円
B商品：2750円
C商品：528円
```

動きますが、`* 1.1` が3か所に散らばっています。税率が変わったら3か所直す必要があり、**1か所忘れるとそこだけ古い税率で計算されます。**

第3回で変数を導入したときと同じ問題です。あのときは「値」を1か所にまとめました。今度は「**処理**」を1か所にまとめます。

## 関数を定義して呼び出す

`def` で定義します。

```py:def_basic.py
def greet():
    print("こんにちは")


greet()
greet()
```

```
こんにちは
こんにちは
```

形は次のとおりです。

```
def 関数名():
    処理
```

- `def` のあとに関数名、丸カッコ、コロン
- 次の行から**字下げした範囲が関数の中身**

`if` や `for` と同じで、**字下げが範囲を作ります。**

定義しただけでは実行されません。`greet()` と**カッコを付けて呼び出して**はじめて動きます。

関数名は、変数と同じルール（小文字とアンダースコア）です。加えて、**動詞から始める**のが慣習です。`greet`、`calc_tax`、`get_user` のように、「何をするか」が分かる名前にします。

## 引数で値を渡す

呼び出すたびに違う値を使いたいときは、カッコの中に受け取る名前を書きます。

```py:def_arg.py
def greet(name):
    print(f"こんにちは、{name}さん")


greet("さとう")
greet("たなか")
```

```
こんにちは、さとうさん
こんにちは、たなかさん
```

`name` を**引数（ひきすう）**と呼びます。呼び出すときに渡した値が入ります。

引数は何個でも書けます。

```py:def_args.py
def introduce(name, age):
    print(f"{name}さんは{age}歳です")


introduce("さとう", 28)
```

```
さとうさんは28歳です
```

**順番に対応します。** `introduce(28, "さとう")` と書くと、`name` に28、`age` に「さとう」が入ってしまいます。順番を気にせず渡す方法は第26回で扱います。

## returnで値を返す

ここが関数の本質です。

```py:def_return.py
def add(a, b):
    return a + b


result = add(3, 5)
print(result)
```

```
8
```

`return` で返した値が、`add(3, 5)` の**呼び出し部分そのものに置き換わります。** だから変数に代入したり、そのまま計算に使ったりできます。

```py:return_use.py
def add(a, b):
    return a + b


print(add(10, 20) * 2)
print(add(add(1, 2), 3))
```

```
60
6
```

最初の税込計算を関数にしてみます。

```py:tax_function.py
def calc_tax(price):
    return int(price * 1.1)


print(f"A商品：{calc_tax(1000)}円")
print(f"B商品：{calc_tax(2500)}円")
print(f"C商品：{calc_tax(480)}円")
```

```
A商品：1100円
B商品：2750円
C商品：528円
```

**税率を変えるときに直すのは1か所だけ**になりました。しかも `calc_tax` という名前が、何をしているかを説明しています。

### printとreturnの違い

この回で最も混乱するところです。

```py:print_vs_return.py
def show(name):
    print(name)


def give(name):
    return name


a = show("さとう")
b = give("さとう")

print(a)
print(b)
```

```
さとう
None
さとう
```

出力を1行ずつ追います。

1. `show("さとう")` の中の `print(name)` が `さとう` を表示
2. `print(a)` が `None` を表示
3. `print(b)` が `さとう` を表示

**`print` は画面に出すだけ、`return` は値を呼び出し元に渡す**——役割がまったく違います。

`show()` は画面に出しますが、**何も返していません。** だから `a` には `None` が入ります。

判断の基準はこうです。

- **その場で表示するだけでいい** → `print`
- **結果をあとで使う（計算する・保存する・別の関数に渡す）** → `return`

実務では、**計算する関数は `return`、表示する関数は `print`** と役割を分けるのが基本です。1つの関数で両方やると、再利用しにくくなります。

### returnがないとNoneが返る

```py:no_return.py
def do_nothing():
    pass


print(do_nothing())
```

```
None
```

`return` を書かない関数は、**自動的に `None` を返します。** 第16回で `append()` の戻り値が `None` だったのと同じです。

「関数を呼んだのに `None` になる」ときは、`return` を書き忘れていないか確認してください。

### returnはそこで関数を終える

```py:return_exit.py
def check(age):
    if age >= 18:
        return "成人"
    return "未成年"


print(check(20))
print(check(15))
```

```
成人
未成年
```

`return` が実行された時点で、**関数はそこで終わります。** `else` を書かなくても、上の `return` を通った場合は下まで到達しません。

第9回で触れた「例外的なケースを先に処理する」書き方が、これで書けるようになります。

```py:early_return.py
def check_entry(age, has_ticket):
    if age < 18:
        return "入場できません"
    if not has_ticket:
        return "チケットを購入してください"
    return "入場できます"


print(check_entry(20, True))
print(check_entry(15, True))
```

```
入場できます
入場できません
```

ネストが深くならず、条件と結果の対応が読み取りやすくなります。

### 複数の値を返す

第19回のとおり、カンマ区切りで書くとタプルが返ります。

```py:multi_return.py
def get_stats(nums):
    return sum(nums), max(nums), min(nums)


total, maximum, minimum = get_stats([1, 5, 3])

print(total, maximum, minimum)
```

```
9 5 1
```

受け取る側でアンパックすれば、3つの変数として扱えます。

## 実際に使ってみる

第24回の集計コードの一部を関数にしてみます。

```py:aggregate_function.py
def aggregate(rows, key_name):
    result = {}
    for row in rows:
        key = row[key_name]
        result[key] = result.get(key, 0) + row["amount"]
    return result


sales = [
    {"date": "2026-01-15", "product": "ノートPC", "amount": 256000},
    {"date": "2026-01-22", "product": "マウス", "amount": 32000},
    {"date": "2026-02-03", "product": "ノートPC", "amount": 128000},
]

print(aggregate(sales, "product"))
```

```
{'ノートPC': 384000, 'マウス': 32000}
```

集計の軸を引数にしたので、**同じ関数で別の集計もできます。**

```py:aggregate_reuse.py
def aggregate(rows, key_name):
    result = {}
    for row in rows:
        key = row[key_name]
        result[key] = result.get(key, 0) + row["amount"]
    return result


sales = [
    {"date": "2026-01-15", "product": "ノートPC", "amount": 256000},
    {"date": "2026-01-22", "product": "マウス", "amount": 32000},
    {"date": "2026-02-03", "product": "ノートPC", "amount": 128000},
]

print(aggregate(sales, "product"))
print(aggregate(sales, "date"))
```

```
{'ノートPC': 384000, 'マウス': 32000}
{'2026-01-15': 256000, '2026-01-22': 32000, '2026-02-03': 128000}
```

**コピペせずに再利用できる**——これが関数を使う理由です。

## つまずきポイント

### NameError: 定義より前に呼び出している

```py
greet()

def greet():
    print("こんにちは")
```

```
NameError: name 'greet' is not defined
```

第2回のとおり、**Pythonは上から順に実行**します。`def` の行を通過して初めて関数が作られるので、それより前では呼び出せません。

**関数の定義はファイルの上のほう、実行するコードは下のほう**に書くのが基本形です。第32回で扱う `main()` の書き方が、この整理そのものです。

### TypeError: missing 1 required positional argument

引数の数が足りないときです。

```py
def add(a, b):
    return a + b


print(add(1))
```

```
TypeError: add() missing 1 required positional argument: 'b'
```

**足りない引数の名前（`'b'`）まで書いてあります。** 逆に多いとこうなります。

```py
def add(a, b):
    return a + b


print(add(1, 2, 3))
```

```
TypeError: add() takes 2 positional arguments but 3 were given
```

省略できる引数の作り方は第26回で扱います。

### カッコを付け忘れて関数が実行されない

```py:no_paren.py
def greet():
    print("こんにちは")


greet
print("終了")
```

```
終了
```

`greet` と書いただけでは、**関数そのものを参照しただけ**で実行されません。エラーも出ないので気づきにくい失敗です。

呼び出すには必ず `()` を付けてください。

### 関数の中の変数が外から見えない

```py
def calc():
    result = 100


calc()
print(result)
```

```
NameError: name 'result' is not defined
```

関数の中で作った変数は、**外からは見えません。** 値を外で使いたいなら `return` してください。詳しくは第28回で扱います。

### return のあとに書いたコードが実行されない

```py:after_return.py
def calc():
    return 100
    print("この行は実行されない")


print(calc())
```

```
100
```

`return` で関数が終わるため、その下の行には到達しません。エラーにはならないので、**書いたのに動かない**という形で現れます。

### printしているのに値が使えない

```py:print_no_return.py
def calc_tax(price):
    print(int(price * 1.1))


total = calc_tax(1000) + calc_tax(2000)
```

```
1100
2200
TypeError: unsupported operand type(s) for +: 'NoneType' and 'NoneType'
```

表示はされていますが、返っているのは `None` です。計算に使うなら `return` に変えてください。**「画面に出ている＝値が返っている」ではありません。**

## まとめ

- `def 関数名():` で定義し、`関数名()` で呼び出す。**字下げした範囲が関数の中身**
- 引数はカッコの中に書く。渡した値が**順番に**対応する
- `return` で値を返すと、**呼び出し部分がその値に置き換わる**
- **`print` は表示するだけ、`return` は値を渡す。** 役割が違う
- `return` を書かない関数は `None` を返す
- `return` を実行した時点で関数は終わる。`else` 無しで早めに返せる
- カンマ区切りで `return` すると複数の値（タプル）を返せる
- **定義より前では呼び出せない。** 関数は上、実行は下
- 関数名は**動詞から**始める

次は、省略できる引数（デフォルト引数）と、名前を指定して渡すキーワード引数を扱います。手元では、第24回の集計コードを関数に切り出してみてください。**`print` で終わらせている関数を `return` に書き換えて、結果を変数で受け取る**練習をすると、この回の内容が定着します。

## 参考・関連

Python公式ドキュメント（関数を定義する）：

https://docs.python.org/ja/3/tutorial/controlflow.html#defining-functions

動画版（Python入門シリーズ 第25回「関数の基本（def・引数・戻り値）」）：

https://youtu.be/[第25回の動画ID]

前の回（第24回「【実践】売上データを集計する」）：

https://youtu.be/[第24回の動画ID]

シリーズ再生リスト（Python入門 全50話）：

https://www.youtube.com/playlist?list=PLtlAG5kWrwM6D_veosgb_I6aqy1XZ-zP8
`````

---

## 4. 動画版との対応（内部メモ・記事には載せない）

| 動画の章 | 記事のH2 |
|---|---|
| 関数を使わないと何が困るか | 関数を使わないと何が困るか |
| 関数を定義して呼び出す | 関数を定義して呼び出す |
| 引数を渡す | 引数で値を渡す |
| returnで値を返す | returnで値を返す（H3で print との違い） |
| returnがないとどうなるか | 同上（H3「returnがないとNoneが返る」） |
| 実際に使ってみる | 実際に使ってみる（第24回の集計を関数化） |
| まとめ | まとめ |

記事だけの追加要素：「つまずきポイント」6件。`print` と `return` の混同は動画でも扱うが、記事では単独で検索されるため、H3とつまずきポイントの両方に置いている。

検証状況：本文中のコード・実行結果・エラーメッセージはすべて Python 3.14.2（macOS）で実行して得た出力を貼っている。
