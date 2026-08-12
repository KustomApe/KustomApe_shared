# Pythonの標準ライブラリ入門｜datetime・pathlib・random・math（投稿前）

作成日：2026-07-30
公開先：Zenn
記事タイプ：動画連動（Python入門シリーズ 第39回「標準ライブラリ活用（datetime・pathlib・random）」）
元素案：`Python入門_全50回_概要欄_投稿前.md` 第39回

## 未確定の項目（公開時に差し替え）

- `[第38回の動画ID]` / `[第39回の動画ID]`：本文末尾の動画URLと前の回のリンク
- `topics`：`["python", "beginner", "初心者"]` で仮置き。**投稿画面のサジェストで実在と表記を確認する**
- `published`：原稿段階は `false`。公開時に `true`
- スラッグ `python-standard-library`：Zennリポジトリ内で重複していないか確認
- 乱数の実行例は `random.seed(1)` を固定して再現。**読者の実行時は毎回変わる**旨を本文に明記済み
- 日付の実行例は `2026-07-30` を固定値として使用。`datetime.now()` の出力は実行時点のものになる旨を明記済み

## 1. タイトル案

**推奨：** 案1（主要モジュール名を並べることで、単体の検索（`Python pathlib` など）も拾えるため）

| # | タイトル案 | 文字数 | 狙い |
|---|---|---|---|
| 1 | Pythonの標準ライブラリ入門｜datetime・pathlib・random・math | 41 | 検索狙い。モジュール名を列挙 |
| 2 | 日付の計算を自分で書かない｜Pythonのdatetimeとtimedelta | 35 | 苦戦しやすい領域に絞る |
| 3 | os.pathからpathlibへ｜Pythonのファイルパスの扱い方 | 30 | 移行を探している人向け |
| 4 | 車輪の再発明をやめる｜Pythonに最初から入っている道具 | 28 | 概念起点 |

## 2. メタ情報

- スラッグ：`python-standard-library`（23字・半角英小文字とハイフンのみ）
- ディスクリプション（113字）：Pythonに最初から入っている標準ライブラリを実行結果つきで紹介します。datetimeでの日付計算とフォーマット、pathlibでのパス操作とファイル探索、randomでの乱数と抽選、math・statisticsでの計算、公式ドキュメントの読み方を扱います。
- トピック：python / beginner / 初心者（最大5個、上記の通り要確認）
- 想定読者：日付処理を自分で書こうとして苦戦した人。ファイル整理を自動化したい人
- 狙う検索語：`Python datetime` / `Python 日付 計算` / `Python pathlib` / `Python random shuffle` / `Python 標準ライブラリ`

---

## 3. 本文（Zenn）

以下をそのまま `articles/python-standard-library.md` に貼る。

`````markdown
---
title: "Pythonの標準ライブラリ入門｜datetime・pathlib・random・math"
emoji: "🧰"
type: "tech"
topics: ["python", "beginner", "初心者"]
published: false
---

「30日後の日付を求める」処理を自分で書こうとすると、月末の判定、月ごとの日数、うるう年——と、考えることが際限なく増えます。**そして、それは既に書かれています。**

Pythonには、インストール不要で使える標準ライブラリが大量に付属しています。第38回で見たとおり、使い方は自作モジュールと同じ `import` です。

この記事では、実務で登場頻度の高い4つ——`datetime`、`pathlib`、`random`、`math` / `statistics`——を実行結果つきで確認します。最後に、**知らないモジュールの調べ方**も扱います。

動画版（Python入門シリーズ 第39回）もあります。リンクは記事の最後に置いています。

## 前提

- この記事のコードは **Python 3.14.2 / macOS** で実行結果を確認しています
- モジュールと `import`（第38回）が分かっている前提で進めます
- **乱数は `random.seed()` を固定**して再現しています。実行すると結果が変わります
- 日付の例は `2026-07-30` を固定値として使っています

## datetimeで日付・時刻を扱う

### 現在時刻と日付を取る

```py:datetime_now.py
from datetime import datetime, date

now = datetime.now()
today = date.today()

print(type(now))
print(type(today))
```

```
<class 'datetime.datetime'>
<class 'datetime.date'>
```

（値は実行した時点のものになります）

- `date` … 日付だけ
- `datetime` … 日付と時刻
- `timedelta` … 期間（差）

**「時刻が要るか」で `date` と `datetime` を使い分けます。**

### 特定の日付を作る

```py:datetime_create.py
from datetime import date, datetime

d = date(2026, 7, 30)
dt = datetime(2026, 7, 30, 14, 30, 0)

print(d)
print(dt)
print(d.year, d.month, d.day)
```

```
2026-07-30
2026-07-30 14:30:00
2026 7 30
```

`print()` すると、`YYYY-MM-DD` の形で表示されます（ISO 8601形式）。

### 表示形式を変える（strftime）

```py:strftime.py
from datetime import datetime

dt = datetime(2026, 7, 30, 14, 30, 0)

print(dt.strftime("%Y年%m月%d日 %H:%M"))
print(dt.strftime("%Y-%m-%d"))
print(dt.strftime("%A"))
```

```
2026年07月30日 14:30
2026-07-30
Thursday
```

主な書式です。

| 記号 | 意味 |
|---|---|
| `%Y` | 年（4桁） |
| `%m` | 月（2桁） |
| `%d` | 日（2桁） |
| `%H` | 時（24時間） |
| `%M` | 分 |
| `%S` | 秒 |
| `%A` | 曜日（英語） |

`strftime` は **string format time** の略です。ファイル名に日付を入れるときによく使います。

```py:filename_date.py
from datetime import date

d = date(2026, 7, 30)
filename = f"report_{d.strftime('%Y%m%d')}.csv"

print(filename)
```

```
report_20260730.csv
```

### 文字列を日付に変換する（strptime）

```py:strptime.py
from datetime import datetime

parsed = datetime.strptime("2026-07-30", "%Y-%m-%d")

print(parsed)
print(type(parsed))
```

```
2026-07-30 00:00:00
<class 'datetime.datetime'>
```

**元の文字列の形式を、第2引数で指定します。** CSVから読んだ日付を扱うときに使います（第36回）。

`YYYY-MM-DD` 形式に限れば、もっと簡単な方法もあります。

```py:fromisoformat.py
from datetime import date

print(date.fromisoformat("2026-01-01"))
```

```
2026-01-01
```

第24回で `row["date"][:7]` とスライスで月を取り出しましたが、**形式が変わると壊れます。** `datetime` で解釈すれば安全です。

### 日付の計算（timedelta）

```py:timedelta_calc.py
from datetime import date, timedelta

d = date(2026, 7, 30)

print(d + timedelta(days=7))
print(d - timedelta(days=30))
```

```
2026-08-06
2026-06-30
```

**月をまたいでも正しく計算されます。** 月ごとの日数もうるう年も、こちらで意識する必要はありません。

日付どうしを引くと `timedelta` が返ります。

```py:date_diff.py
from datetime import date

d1 = date(2026, 7, 30)
d2 = date(2026, 12, 31)

diff = d2 - d1

print(diff)
print(diff.days)
```

```
154 days, 0:00:00
154
```

`.days` で日数だけ取り出せます。「あと何日」を計算するときの定番です。

`timedelta` には `weeks`、`hours`、`minutes`、`seconds` も指定できます。**「1か月後」は指定できません**（月の長さが一定でないため）。必要なら `dateutil` という外部ライブラリを使います（第47回）。

### 曜日を判定する

```py:weekday.py
from datetime import date

d = date(2026, 7, 30)

print(d.weekday())
print(d.isoweekday())
```

```
3
4
```

- `weekday()` … **月曜が0**、日曜が6
- `isoweekday()` … **月曜が1**、日曜が7

`3` は木曜です。土日の判定は `d.weekday() >= 5` で書けます。

## pathlibでパスを扱う

ファイルのパスを文字列として組み立てると、OSごとの区切り文字（`/` と `\`）の違いで壊れます。`pathlib` はそれを吸収します。

```py:pathlib_basic.py
from pathlib import Path

p = Path("data") / "sales.csv"

print(p)
```

```
data/sales.csv
```

**`/` 演算子でパスを繋げます。** 文字列の結合ではなく、パスの結合です。Windowsでは自動的に `\` になります。

### パスの部品を取り出す

```py:pathlib_parts.py
from pathlib import Path

p = Path("data") / "sales.csv"

print(p.name)
print(p.stem)
print(p.suffix)
print(p.parent)
```

```
sales.csv
sales
.csv
data
```

| 属性 | 意味 |
|---|---|
| `name` | ファイル名（拡張子込み） |
| `stem` | 拡張子を除いたファイル名 |
| `suffix` | 拡張子 |
| `parent` | 親フォルダ |

**文字列操作で `split(".")` する必要がありません。**

### 存在確認とファイル操作

```py:pathlib_ops.py
from pathlib import Path

Path("tmpdir").mkdir(exist_ok=True)

target = Path("tmpdir") / "memo.txt"
target.write_text("メモの内容", encoding="utf-8")

print(target.exists())
print(target.is_dir())
print(target.read_text(encoding="utf-8"))
```

```
True
False
メモの内容
```

- `mkdir(exist_ok=True)` … 既にあってもエラーにしない
- `write_text()` / `read_text()` … **`with open()` を書かずに読み書きできる**（小さいファイル向け）

第35回の `with open()` が不要になるわけではありません。**1回だけ読む・書くなら `pathlib`、行ごとに処理するなら `with open()`** と使い分けます。

### ファイルを探す（glob）

```py:pathlib_glob.py
from pathlib import Path

Path("tmpdir").mkdir(exist_ok=True)
(Path("tmpdir") / "a.txt").write_text("A", encoding="utf-8")
(Path("tmpdir") / "b.txt").write_text("B", encoding="utf-8")

for path in sorted(Path("tmpdir").glob("*.txt")):
    print(path)
```

```
tmpdir/a.txt
tmpdir/b.txt
```

`*.txt` のようなパターンでファイルを探せます。**「フォルダ内のCSVを全部処理する」**といった自動化の入口です。

サブフォルダまで探すなら `rglob()` を使います。

`glob()` は順序を保証しないので、`sorted()` を通しています（第22回の集合と同じ考え方です）。

### モジュール自身の場所を基準にする

```py:pathlib_file.py
from pathlib import Path

print(Path(__file__).name)
print(Path(__file__).parent.name)
```

```
pathlib_file.py
fw
```

（`parent.name` は実行したフォルダ名になります）

第38回で触れた `__file__` との組み合わせです。**実行時の現在地に依存せず**、スクリプトと同じ場所のファイルを確実に指せます。

## randomで乱数を作る

第15回で `randint()` を使いました。他にもよく使うものがあります。

```py:random_various.py
import random

random.seed(1)

print(random.randint(1, 10))
print(random.choice(["A", "B", "C"]))

items = [1, 2, 3, 4, 5]
random.shuffle(items)
print(items)

print(random.sample([1, 2, 3, 4, 5], 3))
print(round(random.random(), 4))
```

```
3
C
[4, 2, 5, 3, 1]
[4, 5, 3]
0.3796
```

| 関数 | 用途 |
|---|---|
| `randint(a, b)` | **a以上b以下**の整数（bを含む） |
| `choice(リスト)` | 1つをランダムに選ぶ |
| `shuffle(リスト)` | **元のリストを並べ替える**（戻り値は `None`） |
| `sample(リスト, n)` | **重複なし**でn個選ぶ |
| `random()` | 0.0以上1.0未満の小数 |

`shuffle()` は第17回の `sort()` と同じで、**元を変更して `None` を返します。** 代入してはいけません。

重み付きの抽選もできます。

```py:random_choices.py
import random

random.seed(1)

print(random.choices(["当", "外"], weights=[1, 9], k=5))
```

```
['外', '外', '外', '外', '外']
```

`choices()` は**重複あり**でk個選びます（`sample()` は重複なし）。`weights` で出やすさを変えられます。

:::message alert
`random` は**セキュリティ用途に使えません。** パスワードやトークンの生成には `secrets` モジュールを使ってください。予測されにくい乱数が得られます。
:::

## math と statistics

```py:math_basic.py
import math

print(math.sqrt(16))
print(math.floor(3.7))
print(math.ceil(3.2))
print(math.pi)
print(math.gcd(12, 18))
```

```
4.0
3
4
3.141592653589793
6
```

- `floor()` … 切り捨て（小さい側）
- `ceil()` … 切り上げ（大きい側）
- `gcd()` … 最大公約数

第4回で扱った `round()` は組み込み関数なので `import` 不要です。**`floor` / `ceil` / `round` の3つは、丸め方が違う**ので使い分けてください。

統計的な計算は `statistics` です。

```py:statistics_basic.py
import statistics

data = [10, 20, 20, 40]

print(statistics.mean(data))
print(statistics.median(data))
print(statistics.mode(data))
print(round(statistics.stdev(data), 4))
```

```
22.5
20.0
20
12.5831
```

- `mean()` … 平均
- `median()` … 中央値
- `mode()` … 最頻値
- `stdev()` … 標準偏差

第17回では `sum() / len()` で平均を出しましたが、`statistics.mean()` のほうが意図が明確です。**中央値や標準偏差を自分で実装する必要はありません。**

## 他にもある標準ライブラリ

このシリーズで既に使ったものも含めて、代表的なものを挙げます。

| モジュール | 用途 | 扱った回 |
|---|---|---|
| `json` | JSONの読み書き | 第37回 |
| `csv` | CSVの読み書き | 第36回 |
| `collections` | `Counter` などの便利なデータ構造 | 第21回 |
| `functools` | `lru_cache` など | 第30回 |
| `os` / `shutil` | ファイル・フォルダの操作、コピー、削除 | — |
| `re` | 正規表現による検索・置換 | — |
| `logging` | ログ出力 | 第49回 |
| `unittest` | テスト | — |
| `urllib` | HTTP通信 | — |
| `secrets` | 安全な乱数 | — |

**「これを自分で書く必要があるか」を、書き始める前に一度疑ってください。** 標準ライブラリで済むことは、かなり多いです。

## 公式ドキュメントの読み方

知らないモジュールを使うときの手順です。

https://docs.python.org/ja/3/library/index.html

1. **目次から分野を探す**（「日付と時刻」「ファイルとディレクトリ」など）
2. **モジュールのページを開く**
3. **冒頭の説明で、何をするものかを確認する**
4. **サンプルコードを探して、まず動かす**
5. 必要な関数の**引数と戻り値**を読む

全部読む必要はありません。**「何ができるか」だけ把握して、詳細は必要になったときに読む**——これで十分です。

手元でも調べられます。

```py:help_module.py
import statistics

print([name for name in dir(statistics) if not name.startswith("_")][:8])
```

```
['Counter', 'Decimal', 'Fraction', 'LinearRegression', 'NormalDist', 'StatisticsError', 'acos', 'asin']
```

第38回で扱った `dir()` と `help()` です。`help(statistics.mean)` で、その関数の説明が読めます。

## つまずきポイント

### import datetime と from datetime import datetime を混同する

```py:datetime_confusion.py
import datetime

print(datetime.datetime.now().year)
```

（年は実行時点のものになります）

`datetime` は**モジュール名でもクラス名でもあります。** `import datetime` とすると `datetime.datetime.now()` という書き方になります。

```py:datetime_from.py
from datetime import datetime

print(type(datetime.now()))
```

```
<class 'datetime.datetime'>
```

**`from datetime import datetime` のほうが読みやすい**ので、こちらが一般的です。

### strftime と strptime を取り違える

- **`strftime`** … 日付 → **文字列**（format）
- **`strptime`** … 文字列 → 日付（parse）

`f` が format、`p` が parse です。**「pがつくほうが読み取る（parse）」**と覚えてください。

### 書式と実際の文字列が合わない

```py
from datetime import datetime

datetime.strptime("2026/07/30", "%Y-%m-%d")
```

```
ValueError: time data '2026/07/30' does not match format '%Y-%m-%d'
```

区切り文字まで一致させる必要があります。`"%Y/%m/%d"` に直せば通ります。

**エラーメッセージに、渡した文字列と指定した書式の両方が出ている**ので、見比べれば分かります。

### shuffleの結果を代入する

```py:shuffle_none.py
import random

random.seed(1)

items = [1, 2, 3]
items = random.shuffle(items)

print(items)
```

```
None
```

第17回の `sort()` と同じです。**`shuffle()` は元のリストを並べ替えて `None` を返します。** 新しいリストが欲しいなら `random.sample(items, len(items))` を使います。

### pathlibのPathを文字列と混ぜる

```py:path_str.py
from pathlib import Path

p = Path("data")

print(p / "file.csv")
print(str(p / "file.csv"))
```

```
data/file.csv
data/file.csv
```

`print()` では同じに見えますが、`Path` オブジェクトと文字列は別の型です。文字列を要求する古い関数に渡すときは、`str()` で変換します。

`open()` は `Path` をそのまま受け取れるので、通常は変換不要です。

### 相対パスが期待と違う場所を指す

第35回・第38回でも触れた問題です。`Path("data/x.csv")` は**実行時の現在地**からの相対パスです。

スクリプトと同じ場所を基準にしたいなら `Path(__file__).parent` を使ってください。

### randomの結果が毎回同じ

```py:seed_fixed.py
import random

random.seed(1)
print(random.randint(1, 100))

random.seed(1)
print(random.randint(1, 100))
```

```
18
18
```

`seed()` を設定すると、**同じ順序で乱数が出ます。** テストや記事の再現には便利ですが、実際のプログラムでは設定しないでください。設定しなければ、毎回異なる結果になります。

### mathの結果がfloatになる

```py:math_float.py
import math

print(math.sqrt(16))
print(math.pow(2, 10))
print(2 ** 10)
```

```
4.0
1024.0
1024
```

`math` の関数は多くが `float` を返します。整数が欲しいなら `int()` で変換するか、`**` 演算子（第4回）を使ってください。

## まとめ

- 標準ライブラリはインストール不要。**使い方は自作モジュールと同じ `import`**
- `datetime` … `strftime` で表示、`strptime` で読み取り、`timedelta` で計算。**月またぎも正しく計算される**
- **`from datetime import datetime` の形が一般的**
- `pathlib` … `/` でパスを繋ぐ。`name` / `stem` / `suffix` / `parent` で部品を取れる。`glob()` でファイル探索
- `random` … `randint` / `choice` / `shuffle` / `sample` / `choices`。**`shuffle` は `None` を返す**
- **セキュリティ用途の乱数は `secrets`** を使う
- `math` / `statistics` … 平均・中央値・標準偏差は自分で実装しない
- **書き始める前に「標準ライブラリで済まないか」を疑う**

次からはオブジェクト指向に入り、クラスとインスタンスを扱います。ここまでの「データ（辞書）」と「処理（関数）」を1つにまとめる考え方です。

手元では、今日から100日後の日付を `timedelta` で求め、`strftime` で「2026年11月07日」の形式にしてみてください。**自分で日数を数えなくていい**ことが実感できます。

## 参考・関連

Python公式ドキュメント（標準ライブラリ）：

https://docs.python.org/ja/3/library/index.html

Python公式ドキュメント（datetime）：

https://docs.python.org/ja/3/library/datetime.html

動画版（Python入門シリーズ 第39回「標準ライブラリ活用（datetime・pathlib・random）」）：

https://youtu.be/[第39回の動画ID]

前の回（第38回「モジュールとimport」）：

https://youtu.be/[第38回の動画ID]

シリーズ再生リスト（Python入門 全50話）：

https://www.youtube.com/playlist?list=PLtlAG5kWrwM6D_veosgb_I6aqy1XZ-zP8
`````

---

## 4. 動画版との対応（内部メモ・記事には載せない）

| 動画の章 | 記事のH2 |
|---|---|
| datetimeで日付を扱う | datetimeで日付・時刻を扱う（H3で現在時刻・生成） |
| 日付の計算とフォーマット | 同上（H3で strftime / strptime / timedelta / 曜日） |
| pathlibでパスを扱う | pathlibでパスを扱う（H3で部品の取り出し） |
| ファイル・フォルダを操作する | 同上（H3「存在確認とファイル操作」「ファイルを探す」） |
| randomで乱数を作る | randomで乱数を作る |
| mathとstatistics | math と statistics |
| 公式ドキュメントの読み方 | 公式ドキュメントの読み方 |
| まとめ | 他にもある標準ライブラリ ＋ まとめ |

記事だけの追加要素：シリーズで扱ったモジュールの一覧表（記事単体で読む人が全体像を掴めるように）、`secrets` の注意、「つまずきポイント」7件。

検証状況：本文中のコード・実行結果はすべて Python 3.14.2（macOS）で実行して得た出力を貼っている。**乱数は `random.seed()` を固定**、日付は固定値を使用し、`datetime.now()` を含む例では「実行時点のものになる」と明記している（「未確定の項目」に記載）。
