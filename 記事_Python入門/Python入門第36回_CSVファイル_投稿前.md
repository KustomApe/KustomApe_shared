# PythonでCSVを読み書きする｜DictReaderとnewline=""の意味（投稿前）

作成日：2026-07-30
公開先：Zenn
記事タイプ：動画連動（Python入門シリーズ 第36回「CSVファイルを扱う」）
元素案：`Python入門_全50回_概要欄_投稿前.md` 第36回

## 未確定の項目（公開時に差し替え）

- `[第35回の動画ID]` / `[第36回の動画ID]`：本文末尾の動画URLと前の回のリンク
- `topics`：`["python", "beginner", "csv", "初心者"]` で仮置き。**投稿画面のサジェストで実在と表記を確認する**
- `published`：原稿段階は `false`。公開時に `true`
- スラッグ `python-csv-read-write`：Zennリポジトリ内で重複していないか確認
- **未検証**：`newline=""` を省いたときの「空行が1行おきに入る」現象はWindows固有で、macOS環境では再現できていない。本文では**Windowsで起きる**と明記し、macOSでの実出力もあわせて掲載している
- **未検証**：Excelで開いたときの文字化けは、Excel実機で確認していない。`utf-8-sig` でBOMが付くことのみ実行確認済み

## 1. タイトル案

**推奨：** 案1（CSV操作の検索を拾いつつ、実務で必須の2点を提示できるため）

| # | タイトル案 | 文字数 | 狙い |
|---|---|---|---|
| 1 | PythonでCSVを読み書きする｜DictReaderとnewline=""の意味 | 38 | 検索狙い＋実務の必須事項 |
| 2 | 出力したCSVに空行が入るのはなぜか｜Pythonのnewline="" | 34 | 症状起点 |
| 3 | ExcelでCSVを開くと文字化けする｜Pythonのutf-8-sig | 32 | 症状起点。業務系に刺さる |
| 4 | csv.readerとcsv.DictReaderの違い｜Pythonでの使い分け | 34 | 比較を探している人向け |

## 2. メタ情報

- スラッグ：`python-csv-read-write`（21字・半角英小文字とハイフンのみ）
- ディスクリプション（113字）：PythonでCSVファイルを読み書きする方法を実行結果つきで解説します。csv.readerとDictReaderの違い、ヘッダー行の扱い、読み込んだデータの集計、writerとDictWriterでの書き出し、newline=""の意味とExcelでの文字化け対策を扱います。
- トピック：python / beginner / csv / 初心者（最大5個、上記の通り要確認）
- 想定読者：Excel作業を自動化したい人。出力したCSVに空行が入って困った人
- 狙う検索語：`Python CSV` / `Python DictReader` / `Python csv newline` / `Python CSV 文字化け Excel` / `Python CSV 書き出し`

---

## 3. 本文（Zenn）

以下をそのまま `articles/python-csv-read-write.md` に貼る。

`````markdown
---
title: "PythonでCSVを読み書きする｜DictReaderとnewline=\"\"の意味"
emoji: "🧾"
type: "tech"
topics: ["python", "beginner", "csv", "初心者"]
published: false
---

業務でPythonを使い始めると、最初に扱うデータはたいていCSVです。Excelから書き出せて、システムからも出力される、いちばん身近な形式です。

第35回で学んだ `open()` でも読めますが、**カンマで区切るだけでは足りません。** 値の中にカンマが入っていたり、引用符で囲まれていたりするからです。`csv` モジュールは、その面倒を全部引き受けてくれます。

この記事では、読み込み・集計・書き出しまでを一通り扱います。あわせて、**必ず引っかかる `newline=""` の意味**と、**ExcelでCSVを開いたときの文字化け対策**も確認します。

動画版（Python入門シリーズ 第36回）もあります。リンクは記事の最後に置いています。

## 前提

- この記事のコードは **Python 3.14.2 / macOS** で実行結果を確認しています
- ファイルの読み書き（第35回）と辞書（第21回）が分かっている前提で進めます
- `csv` は標準ライブラリなので、インストールは不要です

## 扱うCSVファイル

次の内容の `sales.csv` を用意します。

```
date,product,quantity,price
2026-01-15,ノートPC,2,128000
2026-01-22,マウス,10,3200
2026-02-03,ノートPC,1,128000
```

1行目が**ヘッダー行**（列の名前）、2行目以降がデータです。Excelで開けば、そのまま表として表示されます。

Pythonで作る場合は次のとおりです。

```py:make_csv.py
with open("sales.csv", "w", encoding="utf-8", newline="") as f:
    f.write("date,product,quantity,price\n")
    f.write("2026-01-15,ノートPC,2,128000\n")
    f.write("2026-01-22,マウス,10,3200\n")
    f.write("2026-02-03,ノートPC,1,128000\n")
```

## csv.readerで読み込む

```py:csv_reader.py
import csv

with open("sales.csv", "r", encoding="utf-8", newline="") as f:
    reader = csv.reader(f)
    for row in reader:
        print(row)
```

```
['date', 'product', 'quantity', 'price']
['2026-01-15', 'ノートPC', '2', '128000']
['2026-01-22', 'マウス', '10', '3200']
['2026-02-03', 'ノートPC', '1', '128000']
```

**1行が1つのリスト**になります。値はすべて文字列です。数値として使うには `int()` で変換します（第7回）。

`with` の書き方は第35回と同じで、`encoding="utf-8"` と `newline=""` を追加しています。

### ヘッダー行を飛ばす

1行目は列名なので、データとしては使いません。

```py:csv_header.py
import csv

with open("sales.csv", "r", encoding="utf-8", newline="") as f:
    reader = csv.reader(f)
    header = next(reader)
    print("ヘッダー:", header)

    for row in reader:
        print(row[1], row[2])
```

```
ヘッダー: ['date', 'product', 'quantity', 'price']
ノートPC 2
マウス 10
ノートPC 1
```

`next(reader)` で**1行だけ読み進めます。** そのあとの `for` は2行目から始まります。

ただし、この書き方には弱点があります。`row[1]` が商品名、`row[2]` が数量——という対応を**自分で覚えておく必要があります。** 列が増減すると全部書き直しです。

## DictReaderで辞書として読む

`csv.DictReader` を使うと、**ヘッダー行をキーにした辞書**として読み込めます。

```py:csv_dictreader.py
import csv

with open("sales.csv", "r", encoding="utf-8", newline="") as f:
    reader = csv.DictReader(f)
    for row in reader:
        print(row)
```

```
{'date': '2026-01-15', 'product': 'ノートPC', 'quantity': '2', 'price': '128000'}
{'date': '2026-01-22', 'product': 'マウス', 'quantity': '10', 'price': '3200'}
{'date': '2026-02-03', 'product': 'ノートPC', 'quantity': '1', 'price': '128000'}
```

**ヘッダー行は自動で処理されます。** `next()` は不要です。

取り出し方が変わります。

```py:csv_dict_access.py
import csv

with open("sales.csv", "r", encoding="utf-8", newline="") as f:
    reader = csv.DictReader(f)
    for row in reader:
        print(row["product"], row["quantity"])
```

```
ノートPC 2
マウス 10
ノートPC 1
```

`row[1]` ではなく `row["product"]` です。**何番目かを覚える必要がなく、列の順番が変わっても壊れません。**

| | `csv.reader` | `csv.DictReader` |
|---|---|---|
| 1行の形 | リスト | 辞書 |
| 取り出し方 | `row[1]` | `row["product"]` |
| ヘッダー | 自分で `next()` | 自動 |
| 向いている場面 | ヘッダーが無い、列が多すぎる | **ほとんどの場合** |

**迷ったら `DictReader`** です。第21回で扱った「リストの中に辞書」の形に、そのままなります。

## 読み込んだデータを集計する

第24回でやったことが、そのままCSVに対してできます。

```py:csv_aggregate.py
import csv

with open("sales.csv", "r", encoding="utf-8", newline="") as f:
    rows = list(csv.DictReader(f))

total = 0
by_product = {}

for row in rows:
    amount = int(row["quantity"]) * int(row["price"])
    total += amount

    name = row["product"]
    by_product[name] = by_product.get(name, 0) + amount

print(f"件数：{len(rows)}件")
print(f"総売上：{total:,}円")
print(by_product)
```

```
件数：3件
総売上：416,000円
{'ノートPC': 384000, 'マウス': 32000}
```

**`list()` で包んでいる**点に注目してください。`DictReader` はファイルを1行ずつ読む仕組みなので、`with` を抜けると使えなくなります。何度も使うなら、先にリストにします。

`int()` での変換を忘れると、文字列の連結になってしまいます。**CSVから読んだ値は必ず文字列**——ここは第7回の `input()` と同じ注意点です。

## CSVに書き出す

### csv.writer

```py:csv_writer.py
import csv

by_product = {"ノートPC": 384000, "マウス": 32000}

with open("out.csv", "w", encoding="utf-8", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["商品", "売上"])

    for name, amount in by_product.items():
        writer.writerow([name, amount])

with open("out.csv", "r", encoding="utf-8", newline="") as f:
    print(f.read())
```

```
商品,売上
ノートPC,384000
マウス,32000

```

`writerow()` に**リストを渡す**と、1行として書き出されます。カンマの挿入も改行も自動です。

数値をそのまま渡せる点にも注目してください。第35回の `write()` では `TypeError` になりましたが、`csv.writer` は変換してくれます。

複数行をまとめて書くなら `writerows()` です。

```py:csv_writerows.py
import csv

rows = [["A", 1], ["B", 2]]

with open("out.csv", "w", encoding="utf-8", newline="") as f:
    writer = csv.writer(f)
    writer.writerows(rows)

with open("out.csv", "r", encoding="utf-8", newline="") as f:
    print(f.read())
```

```
A,1
B,2

```

### csv.DictWriter

辞書のリストを書き出すならこちらです。

```py:csv_dictwriter.py
import csv

data = [
    {"name": "さとう", "age": 28},
    {"name": "たなか", "age": 35},
]

with open("users.csv", "w", encoding="utf-8", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=["name", "age"])
    writer.writeheader()
    writer.writerows(data)

with open("users.csv", "r", encoding="utf-8", newline="") as f:
    print(f.read())
```

```
name,age
さとう,28
たなか,35

```

- `fieldnames` で**列の順番**を指定する（必須）
- `writeheader()` でヘッダー行を書く
- `writerows()` で辞書のリストを書く

`fieldnames` に無いキーが辞書に含まれているとエラーになります。列を絞りたいときは、`fieldnames` に必要なものだけ書き、`extrasaction="ignore"` を指定します。

## newline=""を指定する理由

`open()` に `newline=""` を付けているのは、**Windowsで余計な空行が入るのを防ぐため**です。

CSVの行末は `\r\n` で書かれます。Windowsのテキストモードでは、書き込み時に `\n` が `\r\n` に変換されるため、**`\r\r\n` になってしまいます。** 結果として、Excelで開くと1行おきに空行が入ります。

`newline=""` を指定すると、この変換が行われません。

macOSとLinuxでは変換が起きないため、この問題は再現しません。実際、macOSで `newline=""` を省いても正常です。

```py:newline_mac.py
import csv

with open("bad.csv", "w", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["a", "b"])
    writer.writerow(["c", "d"])

with open("bad.csv", "r", encoding="utf-8", newline="") as f:
    print(repr(f.read()))
```

```
'a,b\r\nc,d\r\n'
```

macOSでは問題ありませんが、**同じコードをWindowsで動かすと空行が入ります。**

:::message alert
**`csv` モジュールを使うときは、読み書きの両方で `newline=""` を必ず指定してください。** 公式ドキュメントでも明記されています。自分の環境で問題が出なくても、他の環境で動かしたときに必ず表面化します。
:::

## Excelで開いたときの文字化け対策

UTF-8で書き出したCSVをExcel（特にWindows版）でダブルクリックすると、日本語が文字化けすることがあります。ExcelがUTF-8だと認識できず、Shift_JISとして読んでしまうためです。

対策は、**BOM付きUTF-8（`utf-8-sig`）で書き出す**ことです。

```py:csv_bom.py
import csv

with open("bom.csv", "w", encoding="utf-8-sig", newline="") as f:
    csv.writer(f).writerow(["名前", "点数"])

with open("bom.csv", "rb") as f:
    print(f.read()[:10])
```

```
b'\xef\xbb\xbf\xe5\x90\x8d\xe5\x89\x8d,'
```

先頭の `\xef\xbb\xbf` がBOM（Byte Order Mark）です。これがあると、Excelは「UTF-8だ」と判断できます。

| 用途 | 指定 |
|---|---|
| Pythonや他システムで読む | `encoding="utf-8"` |
| **Excelで開く可能性がある** | `encoding="utf-8-sig"` |

読み込む側でも、BOM付きファイルは `utf-8-sig` を指定します。`utf-8` で読むと、**最初の列名の先頭に `﻿` が付いてしまいます。**

```py:read_bom.py
import csv

with open("bom.csv", "r", encoding="utf-8-sig", newline="") as f:
    reader = csv.reader(f)
    print(next(reader))
```

```
['名前', '点数']
```

`utf-8-sig` は、BOMが無いファイルもそのまま読めます。**日本語CSVを読むときは `utf-8-sig` を既定にしておく**と事故が減ります。

古いシステムが出力したShift_JISのCSVなら、`encoding="cp932"` を指定します。

## カンマを含む値の扱い

CSVを自分で `split(",")` してはいけない理由がこれです。

```py:csv_quoting.py
import csv

with open("q.csv", "w", encoding="utf-8", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["説明", "値"])
    writer.writerow(["カンマ, を含む", 100])

with open("q.csv", "r", encoding="utf-8", newline="") as f:
    print(repr(f.read()))
```

```
'説明,値\r\n"カンマ, を含む",100\r\n'
```

**カンマを含む値は、自動で `"` で囲まれます。** 読むときも正しく戻ります。

```py:csv_quoting_read.py
import csv

with open("q.csv", "r", encoding="utf-8", newline="") as f:
    for row in csv.reader(f):
        print(row)
```

```
['説明', '値']
['カンマ, を含む', '100']
```

`split(",")` で処理していたら、`カンマ` と ` を含む` の2つに分かれてしまいます。**CSVは必ず `csv` モジュールで扱ってください。**

## つまずきポイント

### 出力したCSVに1行おきに空行が入る

**`newline=""` を指定していません。** Windowsで起きます。読み書きの両方に付けてください。

Excelで開いたときに気づくことが多く、原因が分かりにくい問題です。

### ExcelでCSVを開くと日本語が文字化けする

`encoding="utf-8-sig"` で書き出してください。**BOMを付けるだけ**で解決します。

すでに文字化けしたファイルは、Excelの「データ」→「テキストまたはCSVから」で文字コードを指定して読み込めば表示できます。

### 数値の計算ができない

```py:csv_str_number.py
import csv

with open("sales.csv", "r", encoding="utf-8", newline="") as f:
    reader = csv.DictReader(f)
    row = next(reader)

print(row["quantity"] * 2)
print(int(row["quantity"]) * 2)
```

```
22
4
```

**CSVから読んだ値はすべて文字列**です。`"2" * 2` は `"22"` になります（第3回）。計算する前に `int()` か `float()` で変換してください。

### DictReaderの結果を2回使おうとする

```py:dictreader_once.py
import csv

with open("sales.csv", "r", encoding="utf-8", newline="") as f:
    reader = csv.DictReader(f)
    print(len(list(reader)))
    print(len(list(reader)))
```

```
3
0
```

第35回の `read()` と同じで、**1度読むと末尾まで進みます。** 何度も使うなら、先に `list()` でリストにしてください。

`with` を抜けたあとに使おうとすると、別のエラーになります。

```py
import csv

with open("sales.csv", "r", encoding="utf-8", newline="") as f:
    reader = csv.DictReader(f)

for row in reader:
    print(row)
```

```
ValueError: I/O operation on closed file.
```

**ファイルが閉じられているので読めません。** `with` の中で `list()` にしておきます。

### ヘッダー行がデータとして混ざる

`csv.reader` で `next()` を忘れると、1行目もデータとして処理されます。

```py:header_mixed.py
import csv

with open("sales.csv", "r", encoding="utf-8", newline="") as f:
    for row in csv.reader(f):
        print(row[1])
```

```
product
ノートPC
マウス
ノートPC
```

`product` という列名が混ざっています。`DictReader` を使えば起きません。

### 列名の前後に空白が入っている

```py:header_space.py
import csv

with open("space.csv", "w", encoding="utf-8", newline="") as f:
    f.write("name, age\n")
    f.write("さとう, 28\n")

with open("space.csv", "r", encoding="utf-8", newline="") as f:
    row = next(csv.DictReader(f))

print(row)
print(row.get("age"))
```

```
{'name': 'さとう', ' age': ' 28'}
None
```

CSVの区切りの後ろに空白があると、**列名にも空白が含まれます。** キーが `" age"` になっているので、`row.get("age")` は `None` を返し、`row["age"]` なら `KeyError` になります。

第6回の `strip()` で整えてから使ってください。

```py:header_space_fix.py
import csv

with open("space.csv", "r", encoding="utf-8", newline="") as f:
    rows = [{k.strip(): v.strip() for k, v in row.items()} for row in csv.DictReader(f)]

print(rows)
```

```
[{'name': 'さとう', 'age': '28'}]
```

第23回の辞書内包表記です。**外部から来たデータは、まず整える**——実務では必須の前処理です。

### FileNotFoundError

第35回と同じです。ファイル名と、実行時の現在地を確認してください。

## まとめ

- CSVは `csv` モジュールで扱う。**`split(",")` では、値に含まれるカンマを処理できない**
- `csv.reader` は1行をリストで、`csv.DictReader` は**ヘッダーをキーにした辞書**で返す
- **迷ったら `DictReader`。** 列の順番に依存せず、第21回の「リストの中の辞書」になる
- 読み込んだ値は**すべて文字列**。計算前に `int()` / `float()` で変換する
- 書き出しは `csv.writer` の `writerow()` / `writerows()`、辞書なら `DictWriter`
- **`newline=""` を読み書きの両方に必ず指定する**（Windowsでの空行対策）
- **Excelで開くなら `encoding="utf-8-sig"`**（BOM付きUTF-8）
- `DictReader` は1度読むと空になる。**`with` の中で `list()` にする**

次は、Web APIや設定ファイルで使われるJSONを扱います。CSVが「表形式」なのに対し、JSONは**入れ子の構造**を表せる形式です。

手元では、Excelで作ったCSVをPythonで読み込んで集計してみてください。**普段の集計作業がそのままコードになる**ことが実感できます。

## 参考・関連

Python公式ドキュメント（csv — CSV ファイルの読み書き）：

https://docs.python.org/ja/3/library/csv.html

動画版（Python入門シリーズ 第36回「CSVファイルを扱う」）：

https://youtu.be/[第36回の動画ID]

前の回（第35回「ファイルの読み書き（with文）」）：

https://youtu.be/[第35回の動画ID]

シリーズ再生リスト（Python入門 全50話）：

https://www.youtube.com/playlist?list=PLtlAG5kWrwM6D_veosgb_I6aqy1XZ-zP8
`````

---

## 4. 動画版との対応（内部メモ・記事には載せない）

| 動画の章 | 記事のH2 |
|---|---|
| CSVファイルとは | 扱うCSVファイル |
| csv.readerで読み込む | csv.readerで読み込む（H3「ヘッダー行を飛ばす」） |
| DictReaderで辞書として読む | DictReaderで辞書として読む（比較表） |
| 読み込んだデータを集計する | 読み込んだデータを集計する |
| CSVに書き出す | CSVに書き出す（H3で writer / DictWriter） |
| 空行と文字化けの対策 | newline=""を指定する理由 ＋ Excelで開いたときの文字化け対策 |
| まとめ | カンマを含む値の扱い ＋ まとめ |

記事だけの追加要素：「カンマを含む値の扱い」（`split(",")` で自作しようとする読者への回答）と「つまずきポイント」7件。特に「列名に空白が入る」は実務データで頻出。

検証状況：本文中のコード・実行結果はすべて Python 3.14.2（macOS）で実行して得た出力を貼っている。**Windowsでの空行問題と、Excelでの文字化けは未検証**（「未確定の項目」に記載）。BOMが付くことはバイト列を確認して検証済み。
