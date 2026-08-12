# Pythonのbreakとcontinue｜for〜elseは何のためにあるのか（投稿前）

作成日：2026-07-30
公開先：Zenn
記事タイプ：動画連動（Python入門シリーズ 第13回「break・continue・ループのelse」）
元素案：`Python入門_全50回_概要欄_投稿前.md` 第13回

## 未確定の項目（公開時に差し替え）

- `[第12回の動画ID]` / `[第13回の動画ID]`：本文末尾の動画URLと前の回のリンク
- `topics`：`["python", "beginner", "初心者"]` で仮置き。**投稿画面のサジェストで実在と表記を確認する**
- `published`：原稿段階は `false`。公開時に `true`
- スラッグ `python-break-continue-else`：Zennリポジトリ内で重複していないか確認

## 1. タイトル案

**推奨：** 案1（`break` / `continue` の検索を拾いつつ、知名度が低く記事価値の高い `for〜else` を副題で出せるため）

| # | タイトル案 | 文字数 | 狙い |
|---|---|---|---|
| 1 | Pythonのbreakとcontinue｜for〜elseは何のためにあるのか | 34 | 検索狙い＋差別化 |
| 2 | breakとcontinueの違い｜Pythonのループを途中で止める・飛ばす | 35 | 違いを探している人向け |
| 3 | 見つかったら止める、を正しく書く｜Pythonの検索処理とflag変数 | 35 | 実用パターン起点 |
| 4 | Pythonのpassはいつ使うのか｜break・continueとの違い | 32 | `pass` 単体の検索を拾う |

## 2. メタ情報

- スラッグ：`python-break-continue-else`（26字・半角英小文字とハイフンのみ）
- ディスクリプション（110字）：Pythonのbreakとcontinueを、検索処理の実例で使い分けられるようにします。ループを抜ける・その回だけ飛ばす動きの違い、flag変数を使わずに書けるfor〜else、passの使いどころまでを実行結果つきで解説します。
- トピック：python / beginner / 初心者（最大5個、上記の通り要確認）
- 想定読者：`for` は書けるが、途中で止める処理をどう書くか迷う人
- 狙う検索語：`Python break` / `Python continue` / `Python break continue 違い` / `Python for else` / `Python pass`

---

## 3. 本文（Zenn）

以下をそのまま `articles/python-break-continue-else.md` に貼る。

`````markdown
---
title: "Pythonのbreakとcontinue｜for〜elseは何のためにあるのか"
emoji: "⏭️"
type: "tech"
topics: ["python", "beginner", "初心者"]
published: false
---

ループを最後まで回す必要がない場面はよくあります。1万件のデータから目的の1件を探すとき、見つかった時点で残りを見るのは無駄です。逆に、条件に合わない要素だけ飛ばして先に進みたいこともあります。

前者が `break`、後者が `continue` です。名前は知っていても、**どちらがどちらか一瞬迷う**という人は多いはずです。

この記事では、2つの違いを実行結果で確認したうえで、Python独特の `for〜else` という書き方まで扱います。読み終わると、「見つからなかった場合」の処理を `found = False` のようなフラグ変数なしで書けるようになります。

動画版（Python入門シリーズ 第13回）もあります。リンクは記事の最後に置いています。

## 前提

- この記事のコードは **Python 3.14.2** で実行結果を確認しています
- Python 3.8以降であれば同じように動きます
- `for` 文と `range()`（第12回）が分かっている前提で進めます

## breakでループを抜ける

```py:break_basic.py
for i in range(1, 6):
    if i == 3:
        break
    print(i)

print("ループを抜けました")
```

```
1
2
ループを抜けました
```

`i` が3になった時点で `break` が実行され、**残りの4と5は処理されません。** `print(i)` にも到達していないので、3自体も表示されていません。

`break` はループそのものを終了させます。ループの後ろの行（`print("ループを抜けました")`）には進みます。

## continueでその回だけ飛ばす

```py:continue_basic.py
for i in range(1, 6):
    if i == 3:
        continue
    print(i)

print("終了")
```

```
1
2
4
5
終了
```

3のときだけ `print(i)` が飛ばされ、**ループ自体は続いています。** 4と5は表示されました。

2つの違いをまとめます。

| | 動き |
|---|---|
| `break` | ループを**終了**する。残りの回は実行されない |
| `continue` | **その回の残りの処理だけ**飛ばして、次の回に進む |

**「break は出口、continue はスキップ」**と覚えてください。

`continue` は、`if` で囲むのと同じことができます。

```py:continue_vs_if.py
for i in range(1, 6):
    if i != 3:
        print(i)
```

```
1
2
4
5
```

短い処理ならこちらでも構いません。`continue` が効くのは、**除外条件が複数あるときや、処理が長くて字下げが深くなるとき**です。

```py:continue_multi.py
scores = [80, -1, 95, 0, 60]

total = 0
count = 0

for s in scores:
    if s <= 0:
        continue
    total += s
    count += 1

print(f"{count}件の平均は{total / count:.1f}点です")
```

```
3件の平均は78.3点です
```

「不正な値は飛ばす」を先頭に置くことで、そのあとの処理を素直に書けます。

## 検索処理で使ってみる

`break` の典型的な使い方が検索です。

```py:search_break.py
users = ["さとう", "たなか", "すずき"]
target = "たなか"

for user in users:
    print(f"{user}を確認中")
    if user == target:
        print(f"{target}が見つかりました")
        break
```

```
さとうを確認中
たなかを確認中
たなかが見つかりました
```

`すずき` は確認されていません。**見つかった時点で止まっている**ためです。

件数が多いほど効果が出ます。`break` が無ければ、見つかったあとも最後まで回り続けます。

### 「見つからなかった」を扱う

問題は、見つからなかった場合の処理です。素直に書くと、フラグ用の変数が必要になります。

```py:search_flag.py
users = ["さとう", "たなか", "すずき"]
target = "やまだ"

found = False

for user in users:
    if user == target:
        found = True
        break

if found:
    print(f"{target}が見つかりました")
else:
    print(f"{target}は見つかりませんでした")
```

```
やまだは見つかりませんでした
```

動きますが、`found` という変数を用意し、初期化し、更新し、後で判定する——と手数が多いです。

## ループのelse

Pythonには、この形を短く書ける仕組みがあります。**`for` に `else` を付けられます。**

```py:for_else.py
users = ["さとう", "たなか", "すずき"]

for user in users:
    if user == "やまだ":
        print("見つかりました")
        break
else:
    print("見つかりませんでした")
```

```
見つかりませんでした
```

`break` した場合は `else` が実行されません。

```py:for_else2.py
users = ["さとう", "たなか", "すずき"]

for user in users:
    if user == "たなか":
        print("見つかりました")
        break
else:
    print("見つかりませんでした")
```

```
見つかりました
```

**`else` は「最後まで回りきったとき」に実行されます。** `if` の `else`（条件が成立しなかったとき）とは意味が違うので、ここが分かりにくい原因です。

`else` ではなく **`nobreak`** という名前だったら誤解が無かった、とよく言われます。そう読み替えると理解しやすいです。

`while` にも付けられます。

```py:while_else.py
n = 0

while n < 3:
    n += 1
else:
    print(f"whileのelse: n={n}")
```

```
whileのelse: n=3
```

:::message
`for〜else` は知名度が低く、**チームによっては読み手が戸惑う**ことがあります。使う場合は「break されなかったとき」という意図がはっきりする場面に限り、迷うならフラグ変数のほうが無難です。
:::

## passの使いどころ

`pass` は**何もしない**という命令です。

```py:pass_basic.py
for i in range(3):
    pass

print("passのループ完了")
```

```
passのループ完了
```

「何もしないなら書かなければいい」と思うかもしれませんが、Pythonは**空のブロックを許しません。**

```py
for i in range(3):

print("完了")
```

```
IndentationError: expected an indented block after 'for' statement on line 1
```

そこで、**中身が無いことを明示する**ために `pass` を置きます。

主な用途は2つです。

**1. 後で書く場所の目印**

```py:pass_todo.py
def send_mail(address):
    pass


def save_log(message):
    pass


print("関数の枠だけ用意した")
```

```
関数の枠だけ用意した
```

先に構造だけ作って、中身をあとから埋めていくときに使います。

**2. 条件のうち1つだけ何もしない**

```py:pass_condition.py
for score in [80, 50, 90]:
    if score >= 60:
        pass
    else:
        print(f"{score}点：再試験")
```

```
50点：再試験
```

この例は `if score < 60:` と書けば `pass` は不要です。**`pass` が必要なほうが珍しい**ので、書いたら「本当に必要か」を一度確認してください。

`break` `continue` `pass` の違いをまとめます。

| | 動き |
|---|---|
| `break` | ループを終了する |
| `continue` | 次の回に進む |
| `pass` | **何もしない**（ループの動きに影響しない） |

`pass` はループを制御しません。名前が並ぶので混同されがちですが、性質がまったく違います。

## つまずきポイント

### breakとcontinueを取り違える

「途中で止める」つもりで `continue` を書くと、ループが最後まで回ります。

```py:mistake.py
for i in range(1, 6):
    if i == 3:
        continue
    print(i)
```

```
1
2
4
5
```

止めたいなら `break` です。**出口が `break`** と覚えてください。

### breakが外側のループまで抜けると思っている

多重ループでは、`break` は**いちばん内側のループしか抜けません。**

```py:nested_break.py
for i in range(1, 4):
    for j in range(1, 4):
        if j == 2:
            break
        print(f"i={i}, j={j}")
```

```
i=1, j=1
i=2, j=1
i=3, j=1
```

内側は `j == 2` で毎回抜けていますが、外側は3回とも回っています。外まで抜けたい場合はフラグを使うか、関数にして `return` します。第14回で詳しく扱います。

### continueで無限ループになる

`while` と組み合わせるときの事故です。

```py
count = 0

while count < 5:
    if count == 3:
        continue
    print(count)
    count += 1
```

`count` が3になると `continue` で先頭に戻り、`count += 1` に到達しません。**永遠に3のまま**です。

`while` で `continue` を使うときは、**カウンタを進める処理を `continue` より前に置いてください。**

```py:continue_safe.py
count = 0

while count < 5:
    count += 1
    if count == 3:
        continue
    print(count)
```

```
1
2
4
5
```

### for〜elseのelseが常に実行されると思う

`else` が実行されるのは、**`break` されずに最後まで回りきったとき**です。「条件が成立しなかったとき」ではありません。

繰り返し対象が空の場合も、最後まで回りきった扱いになります。

```py:empty_else.py
for user in []:
    print(user)
else:
    print("elseが実行された")
```

```
elseが実行された
```

### SyntaxError: 'break' outside loop

ループの外に `break` を書いたときに出ます。

```py
if True:
    break
```

```
SyntaxError: 'break' outside loop
```

`break` と `continue` はループの中でしか使えません。`if` の中に書く場合も、その `if` がループの中にある必要があります。

## まとめ

- `break` は**ループを終了**する。残りの回は実行されない
- `continue` は**その回だけ飛ばす**。ループは続く
- 検索処理では、見つかった時点で `break` すると無駄な処理が減る
- `for〜else` の `else` は、**`break` されずに回りきったとき**に実行される。フラグ変数を省ける
- `pass` は何もしない命令。空のブロックが書けないための穴埋め
- 多重ループの `break` は**内側しか抜けない**
- `while` で `continue` を使うときは、カウンタを進める処理を先に置く

次は、ループの中にループを書く多重ループを扱います。手元では、リストから特定の値を探すコードを、フラグ変数版と `for〜else` 版の両方で書いてみてください。**`continue` を `while` の中で使って無限ループを作ってしまう**のも、一度経験しておくと原因が身に付きます。

## 参考・関連

Python公式ドキュメント（break 文と continue 文、およびループの else 節）：

https://docs.python.org/ja/3/tutorial/controlflow.html#break-and-continue-statements

動画版（Python入門シリーズ 第13回「break・continue・ループのelse」）：

https://youtu.be/[第13回の動画ID]

前の回（第12回「for文とrange()」）：

https://youtu.be/[第12回の動画ID]

シリーズ再生リスト（Python入門 全50話）：

https://www.youtube.com/playlist?list=PLtlAG5kWrwM6D_veosgb_I6aqy1XZ-zP8
`````

---

## 4. 動画版との対応（内部メモ・記事には載せない）

| 動画の章 | 記事のH2 |
|---|---|
| breakで抜ける | breakでループを抜ける |
| continueでスキップする | continueでその回だけ飛ばす |
| 検索処理で使ってみる | 検索処理で使ってみる（H3「見つからなかったを扱う」） |
| ループのelse | ループのelse |
| passの使いどころ | passの使いどころ |
| まとめ | まとめ |

記事だけの追加要素：「つまずきポイント」5件。特に「`while` + `continue` で無限ループ」は実害が大きいので記事側に置いている。多重ループの `break` は第14回の内容だが、検索でこの記事に来る読者のために触れておき、詳細は次回へ送っている。

検証状況：本文中のコード・実行結果・エラーメッセージはすべて Python 3.14.2（macOS）で実行して得た出力を貼っている。**`while` + `continue` の無限ループのコードだけ実行結果を載せていない**（止まらないコードのため）。
