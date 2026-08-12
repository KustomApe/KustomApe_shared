# Pythonのファイル読み書き｜with文とencoding="utf-8"は必ず書く（投稿前）

作成日：2026-07-30
公開先：Zenn
記事タイプ：動画連動（Python入門シリーズ 第35回「ファイルの読み書き（with文）」）
元素案：`Python入門_全50回_概要欄_投稿前.md` 第35回

## 未確定の項目（公開時に差し替え）

- `[第34回の動画ID]` / `[第35回の動画ID]`：本文末尾の動画URLと前の回のリンク
- `topics`：`["python", "beginner", "初心者"]` で仮置き。**投稿画面のサジェストで実在と表記を確認する**
- `published`：原稿段階は `false`。公開時に `true`
- スラッグ `python-file-read-write`：Zennリポジトリ内で重複していないか確認
- **未検証**：Windowsでの既定エンコーディング（cp932）による文字化けは、macOS環境では再現できていない。挙動の説明のみ記載し、実行結果は載せていない

## 1. タイトル案

**推奨：** 案1（ファイル操作の検索を拾いつつ、初心者が必ず落とす2点を先に提示できるため）

| # | タイトル案 | 文字数 | 狙い |
|---|---|---|---|
| 1 | Pythonのファイル読み書き｜with文とencoding="utf-8"は必ず書く | 39 | 検索狙い＋2つの必須事項 |
| 2 | `w`モードでファイルが消えた｜Pythonのモード r / w / a の違い | 38 | 事故起点。実害が大きい |
| 3 | 日本語ファイルが文字化けするとき｜Pythonのencoding指定 | 31 | 症状起点 |
| 4 | なぜwith文を使うのか｜Pythonのファイルの閉じ忘れを防ぐ | 30 | `with` の理由に絞る |

## 2. メタ情報

- スラッグ：`python-file-read-write`（22字・半角英小文字とハイフンのみ）
- ディスクリプション（112字）：Pythonでテキストファイルを読み書きする方法を実行結果つきで解説します。with文を使う理由、r / w / a モードの違いとwの上書き事故、1行ずつの読み込み、書き込みと追記、そしてencoding="utf-8"による文字化け対策を扱います。
- トピック：python / beginner / 初心者（最大5個、上記の通り要確認）
- 想定読者：実行するたびにデータが消えるのが不便な人。日本語ファイルで文字化けした人
- 狙う検索語：`Python ファイル 読み込み` / `Python ファイル 書き込み` / `Python with open` / `Python encoding utf-8` / `Python 追記 モード`

---

## 3. 本文（Zenn）

以下をそのまま `articles/python-file-read-write.md` に貼る。

`````markdown
---
title: "Pythonのファイル読み書き｜with文とencoding=\"utf-8\"は必ず書く"
emoji: "💾"
type: "tech"
topics: ["python", "beginner", "初心者"]
published: false
---

ここまでのプログラムは、実行を終えるとデータが消えていました。第15回の数当てゲームで最高記録を残したくても、変数は保存されません。

ファイルに書き込めるようになると、**プログラムの外にデータを残せます。** 作れるものの幅が一気に広がる回です。

一方、ファイル操作には初心者が必ず落ちる穴が2つあります。**`w` モードでファイルの中身が消える**ことと、**エンコーディング指定を省いて文字化けする**ことです。この記事では、それを避ける書き方から入ります。

動画版（Python入門シリーズ 第35回）もあります。リンクは記事の最後に置いています。

## 前提

- この記事のコードは **Python 3.14.2 / macOS** で実行結果を確認しています
- 例外処理（第34回まで）が分かっている前提で進めます
- ファイルは、実行する `.py` ファイルと同じフォルダに作られます

## with文でファイルを開く

**まずこの形を覚えてください。**

```py:write_basic.py
with open("sample.txt", "w", encoding="utf-8") as f:
    f.write("1行目\n")
    f.write("2行目\n")
    f.write("3行目\n")
```

実行すると `sample.txt` が作られます。読み込んでみます。

```py:read_basic.py
with open("sample.txt", "r", encoding="utf-8") as f:
    content = f.read()

print(content)
```

```
1行目
2行目
3行目

```

最後に空行が出ているのは、3行目の末尾にも `\n` があるためです。

`open()` に渡しているものを分解します。

```
open("sample.txt", "w", encoding="utf-8")
      ~~~~~~~~~~   ~~~  ~~~~~~~~~~~~~~~~
      ファイル名    モード  文字コード
```

`as f` の `f` は、開いたファイルを操作するための変数です。名前は自由ですが、`f` が慣習です。

### なぜwith文を使うのか

`with` を使わない書き方もあります。

```py:no_with.py
f = open("sample.txt", "r", encoding="utf-8")
print(f.closed)
f.close()
print(f.closed)
```

```
False
True
```

開いたら `close()` で閉じる必要があります。**閉じ忘れると、書き込んだ内容が反映されない**、**ファイルがロックされたままになる**といった問題が起きます。

さらに厄介なのは、途中でエラーが起きた場合です。

```py:no_with_error.py
f = open("sample.txt", "r", encoding="utf-8")
int("abc")
f.close()
```

```
ValueError: invalid literal for int() with base 10: 'abc'
```

**`f.close()` に到達していません。** 第34回の `finally` を使えば書けますが、毎回書くのは面倒です。

`with` を使えば、**ブロックを抜けるときに自動で閉じられます。** エラーが起きても同じです。

```py:with_auto_close.py
with open("sample.txt", "r", encoding="utf-8") as f:
    pass

print(f.closed)
```

```
True
```

`with` は「使い終わったら後片付けする」ことを保証する仕組みです。**ファイルを開くときは常に `with` を使ってください。**

## モードの違い（r / w / a）

`open()` の2つ目の引数です。

| モード | 意味 | ファイルが無いとき | 既存の中身 |
|---|---|---|---|
| `"r"` | 読み込み（既定） | **エラー** | — |
| `"w"` | 書き込み | 新規作成 | **全部消える** |
| `"a"` | 追記 | 新規作成 | 残る（末尾に追加） |
| `"x"` | 新規作成のみ | 新規作成 | 既にあると**エラー** |

:::message alert
**`"w"` は既存の中身を全部消します。** 確認も警告もありません。大事なファイルに `"w"` で開くと、その瞬間に空になります。**追記したいなら必ず `"a"`** を使ってください。
:::

実際に確認します。

```py:mode_append.py
with open("sample.txt", "w", encoding="utf-8") as f:
    f.write("1行目\n")
    f.write("2行目\n")

with open("sample.txt", "a", encoding="utf-8") as f:
    f.write("3行目\n")

with open("sample.txt", "r", encoding="utf-8") as f:
    print(f.read())
```

```
1行目
2行目
3行目

```

`"a"` なので、元の内容が残ったまま追加されました。

```py:mode_write.py
with open("sample.txt", "w", encoding="utf-8") as f:
    f.write("上書きした\n")

with open("sample.txt", "r", encoding="utf-8") as f:
    print(f.read())
```

```
上書きした

```

**3行が消えました。** ログを残す用途では `"a"`、毎回作り直す用途では `"w"` です。

モードを省略すると `"r"` になります。読み込みだけなら `open("sample.txt", encoding="utf-8")` でも構いませんが、**明示したほうが意図が伝わります。**

## 読み込みの3つの方法

### read()：全部を1つの文字列で

```py:read_all.py
with open("sample.txt", "w", encoding="utf-8") as f:
    f.write("1行目\n2行目\n3行目\n")

with open("sample.txt", "r", encoding="utf-8") as f:
    content = f.read()

print(repr(content))
```

```
'1行目\n2行目\n3行目\n'
```

改行も含めて、**まるごと1つの文字列**になります。小さいファイル向けです。

### readlines()：行のリストで

```py:read_lines.py
with open("sample.txt", "r", encoding="utf-8") as f:
    lines = f.readlines()

print(lines)
```

```
['1行目\n', '2行目\n', '3行目\n']
```

各要素の末尾に **`\n` が付いたまま**です。ここが引っかかりどころです。

### 1行ずつループ：いちばん使う

```py:read_loop.py
with open("sample.txt", "r", encoding="utf-8") as f:
    for line in f:
        print(repr(line))
```

```
'1行目\n'
'2行目\n'
'3行目\n'
```

ファイルオブジェクトは、そのまま `for` で回せます。**1行ずつ読むので、巨大なファイルでもメモリを使いません。**

改行を外すには `rstrip()` を使います（第6回）。

```py:read_loop_strip.py
with open("sample.txt", "r", encoding="utf-8") as f:
    for line in f:
        print(line.rstrip())
```

```
1行目
2行目
3行目
```

リストにまとめたいときは内包表記です（第23回）。

```py:read_comprehension.py
with open("sample.txt", "r", encoding="utf-8") as f:
    lines = [line.rstrip() for line in f]

print(lines)
```

```
['1行目', '2行目', '3行目']
```

**改行を外したリストが欲しいなら、この形が定番**です。

## 書き込みの方法

### write()：文字列を書く

```py:write_newline.py
with open("out.txt", "w", encoding="utf-8") as f:
    f.write("1行目")
    f.write("2行目")

with open("out.txt", "r", encoding="utf-8") as f:
    print(repr(f.read()))
```

```
'1行目2行目'
```

**`write()` は自動で改行しません。** `print()` との大きな違いです。改行したいなら `\n` を自分で書きます。

```py:write_with_newline.py
with open("out.txt", "w", encoding="utf-8") as f:
    f.write("1行目\n")
    f.write("2行目\n")

with open("out.txt", "r", encoding="utf-8") as f:
    print(repr(f.read()))
```

```
'1行目\n2行目\n'
```

数値をそのまま渡すとエラーになります。

```py
with open("out.txt", "w", encoding="utf-8") as f:
    f.write(100)
```

```
TypeError: write() argument must be str, not int
```

`str()` か f-string で文字列にしてください（第7回）。

### writelines()：リストをまとめて書く

```py:writelines.py
lines = ["A\n", "B\n"]

with open("out.txt", "w", encoding="utf-8") as f:
    f.writelines(lines)

with open("out.txt", "r", encoding="utf-8") as f:
    print(repr(f.read()))
```

```
'A\nB\n'
```

名前に反して、**改行は入れてくれません。** 各要素に `\n` が必要です。

改行が無いリストを書くなら、`join()` のほうが分かりやすいです（第6回）。

```py:write_join.py
with open("out.txt", "w", encoding="utf-8") as f:
    f.write("\n".join(["X", "Y", "Z"]))

with open("out.txt", "r", encoding="utf-8") as f:
    print(repr(f.read()))
```

```
'X\nY\nZ'
```

## encoding="utf-8"を必ず書く

**省略しないでください。**

省略すると、OSの既定の文字コードが使われます。macOSやLinuxでは通常UTF-8ですが、**Windowsでは環境によってcp932（Shift_JIS系）になります。**

その結果、次のような問題が起きます。

- Windowsで作ったファイルをmacOSで読むと文字化けする
- 絵文字や一部の漢字を書き込もうとすると `UnicodeEncodeError` になる
- 同じコードなのに、環境によって動いたり動かなかったりする

**読むときも書くときも `encoding="utf-8"` を指定する**——これだけで、環境差による事故がほぼ無くなります。

:::message
Python 3.15以降では、既定のエンコーディングがUTF-8になる方向で進んでいます。それでも**明示するのが確実**です。他人が読んだときにも意図が伝わります。
:::

読み込むファイルがUTF-8でない場合（古いExcelが出力したCSVなど）は、その文字コードを指定します。

```py:encoding_cp932.py
# Windowsで作られたShift_JISのファイルを読む場合
# with open("old.csv", "r", encoding="cp932") as f:
#     print(f.read())
print("エンコーディングは、ファイルを作った側に合わせる")
```

```
エンコーディングは、ファイルを作った側に合わせる
```

第36回のCSVで、この話が実際に効いてきます。

## ファイルの存在を確認する

無いファイルを `"r"` で開くとエラーになります。

```py
with open("nothing.txt", "r", encoding="utf-8") as f:
    pass
```

```
FileNotFoundError: [Errno 2] No such file or directory: 'nothing.txt'
```

対処は2通りあります。

### try / exceptで受け止める

```py:file_try.py
try:
    with open("nothing.txt", "r", encoding="utf-8") as f:
        print(f.read())
except FileNotFoundError:
    print("ファイルが見つかりません。新規作成します。")
```

```
ファイルが見つかりません。新規作成します。
```

### 事前に確認する

```py:file_exists.py
import os

print(os.path.exists("nothing.txt"))
```

```
False
```

第39回で扱う `pathlib` を使うと、より読みやすく書けます。

**どちらでも構いませんが、`try` のほうが確実**です。「確認した直後にファイルが消される」可能性を排除できます（第33回の「やってみて失敗を受け止める」の考え方）。

## 実践：ログを追記する

第15回のゲームに、記録を残す処理を足す形です。

```py:log_example.py
from datetime import datetime


def write_log(message):
    """ログファイルに1行追記する。"""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open("app.log", "a", encoding="utf-8") as f:
        f.write(f"[{timestamp}] {message}\n")


write_log("ゲームを開始しました")
write_log("3回で正解しました")

with open("app.log", "r", encoding="utf-8") as f:
    print(f.read())
```

```
[2026-07-30 12:00:00] ゲームを開始しました
[2026-07-30 12:00:00] 3回で正解しました

```

（時刻は実行した時点のものになります）

`datetime` は第39回で扱います。ポイントは**`"a"` モードで開いている**ことです。実行するたびに追記され、過去の記録が残ります。

## つまずきポイント

### FileNotFoundError: No such file or directory

原因は主に3つです。

1. **ファイル名のタイプミス**
2. **ファイルが別のフォルダにある**
3. **実行時のカレントディレクトリが想定と違う**

3つ目が分かりにくいところです。ファイル名だけを書いた場合、**「実行したときの現在地」からの相対パス**として扱われます。VS Codeの実行ボタンとターミナルからの実行で、現在地が変わることがあります。

現在地を確認するには次を実行します。

```py:show_cwd.py
import os

print(os.getcwd())
```

（実行した環境のパスが表示されます）

確実にしたいなら、第39回で扱う `pathlib` で絶対パスを組み立てます。

### ファイルの中身が消えた

**`"w"` で開いています。** 追記したいなら `"a"` です。

この事故は取り返しがつかないので、**大事なファイルを扱うコードでは、先にコピーを取る**習慣を付けてください。

### 書き込んだのにファイルが空

```py:not_closed.py
f = open("out.txt", "w", encoding="utf-8")
f.write("書き込んだ")
# close() を忘れている
```

`close()` を呼ぶまで、内容がファイルに反映されないことがあります（バッファリング）。**`with` を使えば起きません。**

### 2回read()すると2回目が空になる

```py:read_twice.py
with open("sample.txt", "w", encoding="utf-8") as f:
    f.write("内容\n")

with open("sample.txt", "r", encoding="utf-8") as f:
    print(repr(f.read()))
    print(repr(f.read()))
```

```
'内容\n'
''
```

ファイルには**現在位置**があり、`read()` で末尾まで進みます。2回目は末尾から読むので空です。

同じ内容を何度も使うなら、**変数に入れて使い回してください。**

```py:read_once.py
with open("sample.txt", "r", encoding="utf-8") as f:
    content = f.read()

print(repr(content))
print(repr(content))
```

```
'内容\n'
'内容\n'
```

`for line in f:` を2回書いた場合も同じです。

### 読み込んだ行に改行が付いたまま比較する

```py:strip_compare.py
line = "さとう\n"

print(line == "さとう")
print(line.rstrip() == "さとう")
```

```
False
True
```

ファイルから読んだ行には `\n` が付いています。**比較や辞書のキーに使う前に `rstrip()`** を通してください。第6回で扱った `strip()` の実用場面です。

### io.UnsupportedOperation: not writable

```py
with open("sample.txt", "r", encoding="utf-8") as f:
    f.write("追加")
```

```
io.UnsupportedOperation: not writable
```

読み込みモード（`"r"`）で開いたファイルには書けません。モードを `"a"` か `"w"` に変えてください。

### 数値をwrite()に渡す

前述のとおり `TypeError` になります。f-stringを使うのが簡単です。

```py:write_number.py
count = 42

with open("out.txt", "w", encoding="utf-8") as f:
    f.write(f"{count}\n")

with open("out.txt", "r", encoding="utf-8") as f:
    print(repr(f.read()))
```

```
'42\n'
```

## まとめ

- **ファイルは必ず `with open(...) as f:` で開く。** 自動で閉じられ、エラーが起きても安全
- モードは `"r"`（読み込み）、`"w"`（**上書き・中身が消える**）、`"a"`（追記）
- **追記したいなら `"a"`。** `"w"` は警告なしに中身を消す
- 読み込みは `read()`（全部）、`readlines()`（リスト）、`for line in f:`（1行ずつ・推奨）
- 読み込んだ行には `\n` が付く。**`rstrip()` で外す**
- `write()` は**自動で改行しない**。`\n` を自分で書く
- **`encoding="utf-8"` を必ず指定する。** 省略すると環境依存の文字化けが起きる
- 無いファイルを `"r"` で開くと `FileNotFoundError`。`try` で受け止めるのが確実
- `read()` は**1度読むと末尾まで進む**。使い回すなら変数に入れる

次は、Excelでもおなじみのcsvファイルを扱います。この記事の内容がそのまま土台になり、`encoding` の指定がさらに重要になります。

手元では、`"a"` モードでログを追記するプログラムを書き、**何度か実行して行が増えていくことを確認してください。** そのあと `"w"` に変えて実行すると、`"a"` との違いがはっきり分かります（**大事なファイルでは試さないでください**）。

## 参考・関連

Python公式ドキュメント（ファイルの読み書き）：

https://docs.python.org/ja/3/tutorial/inputoutput.html#reading-and-writing-files

動画版（Python入門シリーズ 第35回「ファイルの読み書き（with文）」）：

https://youtu.be/[第35回の動画ID]

前の回（第34回「raise・自作例外・finally」）：

https://youtu.be/[第34回の動画ID]

シリーズ再生リスト（Python入門 全50話）：

https://www.youtube.com/playlist?list=PLtlAG5kWrwM6D_veosgb_I6aqy1XZ-zP8
`````

---

## 4. 動画版との対応（内部メモ・記事には載せない）

| 動画の章 | 記事のH2 |
|---|---|
| ファイルを開いて読む | with文でファイルを開く |
| with文を使う | 同上（H3「なぜwith文を使うのか」） |
| 1行ずつ読み込む | 読み込みの3つの方法 |
| ファイルに書き込む | 書き込みの方法 |
| 追記モード | モードの違い（r / w / a） |
| 文字化けとencoding | encoding="utf-8"を必ず書く |
| まとめ | ファイルの存在を確認する ＋ 実践：ログを追記する ＋ まとめ |

記事だけの追加要素：「実践：ログを追記する」（記事単独で読んでも使いどころが分かるように）と「つまずきポイント」7件。特に「2回read()すると空になる」「改行が付いたまま比較する」は、記事で自習する読者が確実に踏むため必要。

検証状況：本文中のコード・実行結果・エラーメッセージはすべて Python 3.14.2（macOS）で実行して得た出力を貼っている。**Windowsのcp932による文字化けは未検証**で、説明のみ（「未確定の項目」に記載）。ログの実行例の時刻は、実行時点のものに置き換わる旨を本文に明記している。
