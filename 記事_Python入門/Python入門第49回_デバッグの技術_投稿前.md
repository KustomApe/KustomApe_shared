# Pythonのデバッグ入門｜breakpoint()とloggingでprintデバッグを卒業する（投稿前）

作成日：2026-07-30
公開先：Zenn
記事タイプ：動画連動（Python入門シリーズ 第49回「デバッグの技術（pdb・ログ）」）
元素案：`Python入門_全50回_概要欄_投稿前.md` 第49回

## 未確定の項目（公開時に差し替え）

- `[第48回の動画ID]` / `[第49回の動画ID]`：本文末尾の動画URLと前の回のリンク
- `topics`：`["python", "debug", "logging", "vscode"]` で仮置き。**投稿画面のサジェストで実在と表記を確認する**
- `published`：原稿段階は `false`。公開時に `true`
- スラッグ `python-debug-pdb-logging`：Zennリポジトリ内で重複していないか確認
- **VS Codeのデバッガの節はUIの説明であり、実行検証をしていない。** キー割り当て（F5・F10・F11）とパネル名は拡張機能のバージョンで変わる可能性がある。**公開前に実機で確認するか、スクリーンショットを添える**
- pdbの出力は Python 3.14.2 のもの。3.13でも同じ表示を確認したが、**3.12以前では `breakpoint()` の停止位置の表示が異なる可能性がある**（本文で「バージョンによって表示が異なる場合がある」と記載）
- ログの日時（`2026-07-30 09:46:49,922`）は実行時点のもの。本文でその旨を明記済み

## 1. タイトル案

**推奨：** 案1（`breakpoint()` と `logging` の両方を含み、「printデバッグを卒業」で読者の現状に接続できるため）

| # | タイトル案 | 文字数 | 狙い |
|---|---|---|---|
| 1 | Pythonのデバッグ入門｜breakpoint()とloggingでprintデバッグを卒業する | 41 | 検索狙い＋現状からの移行 |
| 2 | printを大量に仕込んでいる人へ｜Pythonのデバッガの使い方 | 29 | 自覚のある読者に刺す |
| 3 | バグの原因を10分で特定する｜Pythonのpdbとログの手順 | 28 | 効果起点 |
| 4 | Python pdb 入門｜breakpoint()で処理を止めて中身を調べる | 34 | 機能起点 |

## 2. メタ情報

- スラッグ：`python-debug-pdb-logging`（24字・半角英小文字とハイフンのみ）
- ディスクリプション（117字）：Pythonのデバッグを、printデバッグの限界から解説します。`breakpoint()` によるpdbの使い方と基本コマンド、VS Codeのデバッガ、loggingモジュールのログレベルと使い分け、バグを再現・特定・修正する手順まで扱います。
- トピック：python / debug / logging / vscode（最大5個、上記の通り要確認）
- 想定読者：バグの原因を探すのに時間がかかる人。`print` を大量に仕込んでしまう人。実務での問題解決の進め方を知りたい人
- 狙う検索語：`Python デバッグ` / `Python pdb 使い方` / `Python breakpoint` / `Python logging 使い方` / `Python ログレベル`

---

## 3. 本文（Zenn）

以下をそのまま `articles/python-debug-pdb-logging.md` に貼る。

`````markdown
---
title: "Pythonのデバッグ入門｜breakpoint()とloggingでprintデバッグを卒業する"
emoji: "🔎"
type: "tech"
topics: ["python", "debug", "logging", "vscode"]
published: false
---

プログラムが思った通りに動かないとき、あなたは何をしていますか。

おそらく `print()` を入れます。値を表示して、まだ分からなければもう1つ入れる。それでも分からないので、また入れる。最終的に `print("ここまで来た")` が10個並び、直したあとに消し忘れる。

**この方法は間違っていません。** ただ、遅いです。

デバッガを使えば、`print` を1行も書かずに、その場で全ての変数を見られます。ログを使えば、動かしながら記録を残せます。この記事ではその2つを扱い、最後に**バグを追い詰める手順**をまとめます。

「エラーの原因を探すのに1時間かかる」状態から抜け出すための回です。

動画版（Python入門シリーズ 第49回）もあります。リンクは記事の最後に置いています。

## 前提

- この記事のコードは **Python 3.14.2** で実行結果を確認しています。`breakpoint()` は Python 3.7 以降で使えます
- 第8回（エラーメッセージの読み方）、第33回（例外処理）を前提にしています
- pdbの画面表示はPythonのバージョンによって細部が異なる場合があります
- VS Codeの節はUI操作の説明です。バージョンによってメニュー名やキー割り当てが変わることがあります
- ログに出る日時は実行した時点のものです

## printデバッグの限界

題材を用意します。テストの平均点を集計するプログラムで、エラーが出ています。

```py:buggy.py
def average(scores):
    total = 0
    for s in scores:
        total += s
    return total / len(scores)


def summarize(records):
    result = {}
    for r in records:
        name = r["name"]
        result[name] = average(r["scores"])
    return result


records = [
    {"name": "さとう", "scores": [80, 90, 70]},
    {"name": "たなか", "scores": []},
]
print(summarize(records))
```

実行します。

```
Traceback (most recent call last):
  File "/Users/you/debug/buggy.py", line 20, in <module>
    print(summarize(records))
          ~~~~~~~~~^^^^^^^^^
  File "/Users/you/debug/buggy.py", line 12, in summarize
    result[name] = average(r["scores"])
                   ~~~~~~~^^^^^^^^^^^^^
  File "/Users/you/debug/buggy.py", line 5, in average
    return total / len(scores)
           ~~~~~~^~~~~~~~~~~~~
ZeroDivisionError: division by zero
```

第8回で扱った通り、トレースバックは**下から読みます**。5行目の `total / len(scores)` でゼロ除算。つまり `len(scores)` が0です。

ここまでは分かります。では**どのレコードで起きたのか**。`print` で調べるとこうなります。

```py:print_debug.py
def average(scores):
    print("scores =", scores)          # ← 追加
    total = 0
    for s in scores:
        total += s
    print("total =", total)            # ← 追加
    return total / len(scores)
```

分かります。ただ、この方法には限界があります。

1. **知りたい変数を先に決めないといけない。** 表示していない変数が原因だったら、また書き足して実行し直す
2. **実行し直しが必要。** 時間のかかる処理だと1回ごとに数分待つ
3. **消し忘れる。** 本番のログに `print("ここ")` が残る事故は実際に起きます
4. **ループの中だと出力が埋もれる。** 1万回回るループで `print` すると、追えなくなります

デバッガはこの4つを全部解決します。**「その時点で止めて、あらゆる変数を後から好きなだけ調べる」**ことができるからです。

## breakpoint()で止める

Pythonには標準でデバッガが入っています。`pdb` です。使い方は1行書くだけです。

```py:bp.py
def average(scores):
    breakpoint()
    total = 0
    for s in scores:
        total += s
    return total / len(scores)

print(average([80, 90, 70]))
```

実行すると、プログラムがそこで止まって対話モードに入ります。

```
> /Users/you/debug/bp.py(2)average()
-> breakpoint()
(Pdb) 
```

- 1行目は「いま `bp.py` の2行目、`average()` の中にいる」という現在地
- 2行目 `->` は次に実行する行
- `(Pdb)` がプロンプトです。ここにコマンドを打ちます

**この状態で、その関数のあらゆる変数を見られます。**

```
(Pdb) p scores
[80, 90, 70]
```

`p` は print の略で、値を表示します。`print(scores)` を書いてから実行し直す代わりに、**止まった状態で好きなだけ聞ける**わけです。

:::message
`breakpoint()` は Python 3.7 で追加されました。それ以前は `import pdb; pdb.set_trace()` と書く必要がありました。**古い記事やコードでこの書き方を見かけますが、意味は同じです。** 今は `breakpoint()` を使ってください。1行で済み、環境変数で無効化できるという利点もあります。
:::

## pdbのコマンドを使う

覚えるコマンドは6つで足ります。

| コマンド | 略さない形 | 意味 |
|---|---|---|
| `l` | list | 現在地の周辺のコードを表示 |
| `p 式` | print | 式の値を表示 |
| `n` | next | 次の行へ（関数の中には入らない） |
| `s` | step | 次の行へ（関数の中に入る） |
| `c` | continue | 次のbreakpointまで一気に進む |
| `q` | quit | デバッガを終了 |

実際の流れを見ます。まず `l` で現在地を確認します。

```
(Pdb) l
  1  	def average(scores):
  2  ->	    breakpoint()
  3  	    total = 0
  4  	    for s in scores:
  5  	        total += s
  6  	    return total / len(scores)
  7  	
  8  	print(average([80, 90, 70]))
[EOF]
```

`->` が現在地です。コードを見ながら進められます。

`n` で1行進めて、変数を確認します。

```
(Pdb) n
> /Users/you/debug/bp.py(3)average()
-> total = 0
(Pdb) n
> /Users/you/debug/bp.py(4)average()
-> for s in scores:
(Pdb) p total
0
```

`total = 0` が実行されたので、`total` が0になっています。**1行ずつ進めながら、変数の変化を追える**わけです。

`c` で最後まで進めます。

```
(Pdb) c
80.0
```

### `n` と `s` の違い

これだけは押さえてください。**関数呼び出しの行に来たときの挙動が違います。**

- `n`（next）：関数を実行して、**次の行へ進む**。中身は見ない
- `s`（step）：関数の**中に入る**

`summarize()` の中から `average()` の中に入る例です。

```
(Pdb) s
--Call--
> /Users/you/debug/bp2.py(1)average()
-> def average(scores):
```

`--Call--` と出て、`average()` の中に移動しました。

**使い分けは単純です。** 疑っている関数なら `s`、信用している関数（標準ライブラリなど）は `n`。`s` を使いすぎると、`print()` の内部実装まで潜ってしまいます。

### 便利な3つ

先の6つに慣れたら、これも使えます。

| コマンド | 意味 |
|---|---|
| `w` | where。いまどこから呼ばれてここにいるかを表示（トレースバックと同じもの） |
| `r` | return。今の関数が終わるまで進む |
| `pp 式` | pretty print。辞書やリストを整形して表示 |

`w` を打つと呼び出しの経路が見えます。

```
(Pdb) w
  /Users/you/debug/bp2.py(20)<module>()
-> print(summarize(records))
  /Users/you/debug/bp2.py(12)summarize()
-> result[r["name"]] = average(r["scores"])
> /Users/you/debug/bp2.py(1)average()
-> def average(scores):
```

「モジュール → `summarize` → `average`」という経路です。**エラーが出る前に、トレースバックと同じ情報を見られます。**

:::message alert
`(Pdb)` で**Pythonの式を何でも書けます。** `p len(scores)` も `p [s * 2 for s in scores]` も動きます。変数への代入もできます。

ただし、変数名がpdbのコマンドと衝突すると困ります。`n` や `l` という変数を作ってしまうと、`p n` と書かないと見られません。値を見るときは**必ず `p` を付ける**のが安全です。
:::

### ループの中で条件を絞る

「1万回のループのうち、たまたま失敗する1回」を調べたい場合。`print` では埋もれますが、pdbなら `if` で囲むだけです。

```py:conditional_bp.py
for i, r in enumerate(records):
    if not r["scores"]:        # 空のときだけ止める
        breakpoint()
    result[r["name"]] = average(r["scores"])
```

**条件を満たしたときだけ止まります。** これができると、再現しにくいバグの調査時間が大きく変わります。

## エラーが出てから調べる（事後デバッグ）

`breakpoint()` を仕込む場所が分からない場合があります。そのときは**落ちた瞬間の状態を後から調べられます。**

```bash
python3 -m pdb buggy.py
```

`c` を打つとプログラムが走り、エラーで落ちた場所でデバッガに入ります。

```
ZeroDivisionError: division by zero
Uncaught exception. Entering post mortem debugging
Running 'cont' or 'step' will restart the program
> /Users/you/debug/buggy.py(5)average()
-> return total / len(scores)
(Pdb) p scores
[]
(Pdb) p len(scores)
0
```

**「落ちた瞬間の `scores` が空だった」ことが確認できました。** これで原因が確定します。

この方法を**事後デバッグ（post-mortem debugging）**と呼びます。「1行も書き換えずに原因を特定できる」ので、最初に試す価値があります。

なお、`q` で抜けようとすると確認されます。

```
(Pdb) q
Quitting pdb will kill the process. Quit anyway? [y/n]
```

`y` を打てば終了します。

## VS Codeのデバッガ

pdbはターミナルだけで完結する強みがありますが、**画面で見るほうが速い**場面も多いです。VS Codeにはデバッガが組み込まれています。

基本の流れは3ステップです。

1. **行番号の左側をクリックする。** 赤い丸が付きます。これがブレークポイントです
2. **F5 を押す。** 「Python ファイル」を選ぶとデバッグ実行が始まります
3. **赤い丸の行で止まります。** 左側のパネルに、その時点の全変数が一覧で表示されます

pdbとの対応はこうです。

| pdb | VS Code |
|---|---|
| `breakpoint()` を書く | 行番号の左をクリック |
| `n`（next） | ステップオーバー（F10） |
| `s`（step） | ステップイン（F11） |
| `c`（continue） | 続行（F5） |
| `p 変数` | 変数パネルを見る／デバッグコンソールに式を打つ |
| `w`（where） | コールスタックのパネルを見る |

**最大の違いは「変数を見るために何も打たなくていい」ことです。** その場のすべての変数が常に表示されているので、`p` を繰り返す必要がありません。

条件付きブレークポイントも設定できます。赤い丸を右クリックして条件式を書くと、その条件を満たしたときだけ止まります。先ほどの `if not r["scores"]: breakpoint()` と同じことを、コードを変えずにできます。

:::message
**どちらを使うかは状況で決めます。**

- **VS Code**：自分のPCで開発しているとき。変数の一覧が見えるので圧倒的に速い
- **pdb**：サーバ上で動いているとき、Dockerの中、SSH接続先。**エディタが無い環境でも必ず使える**

pdbを覚えておく価値は「どこでも使える」ことです。本番環境の調査では、これしか選択肢がない場面があります。
:::

（VS Codeの画面や操作名は、拡張機能のバージョンによって変わることがあります。詳細は公式ドキュメントを参照してください）

## loggingでログを残す

デバッガは「止めて調べる」道具です。しかし止められない場面もあります。

- 毎晩自動で動くバッチ処理
- Webサーバのように動き続けるプログラム
- 「1週間に1回だけ失敗する」という問題

こういうときは**記録を残します**。それが `logging` です。標準ライブラリなのでインストールは不要です。

まず何も設定せずに使ってみます。

```py:log1.py
import logging

logging.debug("デバッグ情報")
logging.info("処理を開始します")
logging.warning("在庫が少なくなっています")
logging.error("ファイルが見つかりません")
logging.critical("システムを停止します")
```

```
WARNING:root:在庫が少なくなっています
ERROR:root:ファイルが見つかりません
CRITICAL:root:システムを停止します
```

**5行書いたのに3行しか出ていません。** `debug` と `info` が消えています。これがログレベルの仕組みです。

### ログレベルの使い分け

5段階あります。**下に行くほど深刻**です。

| レベル | 数値 | 使う場面 | 例 |
|---|---|---|---|
| `DEBUG` | 10 | 開発中に中身を追う | `関数に入りました value=3` |
| `INFO` | 20 | 正常な動作の記録 | `処理を開始しました` `10件を保存しました` |
| `WARNING` | 30 | 問題ではないが注意 | `在庫が3個を下回りました` |
| `ERROR` | 40 | 処理が失敗した | `ファイルが開けませんでした` |
| `CRITICAL` | 50 | 続行できない | `DBに接続できません。停止します` |

**初期設定は `WARNING` です。** だから `debug` と `info` が出ませんでした。

判断の基準はこうです。

- **人間が対応すべきか** → する必要があるなら `ERROR` 以上
- **正常な流れの記録か** → `INFO`
- **開発中だけ見たいか** → `DEBUG`

`DEBUG` と `INFO` の線引きに迷ったら、**「本番でも残したい情報か」**を考えてください。残したいなら `INFO` です。

### 設定を書く

`basicConfig()` で出力先と書式を決めます。

```py:log2.py
import logging

logging.basicConfig(
    level=logging.DEBUG,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
)

logging.debug("デバッグ情報")
logging.info("処理を開始します")
logging.warning("在庫が少なくなっています")
logging.error("ファイルが見つかりません")
```

```
2026-07-30 09:46:49,752 [DEBUG] root: デバッグ情報
2026-07-30 09:46:49,752 [INFO] root: 処理を開始します
2026-07-30 09:46:49,752 [WARNING] root: 在庫が少なくなっています
2026-07-30 09:46:49,752 [ERROR] root: ファイルが見つかりません
```

（日時は実行した時点のものです）

`level=logging.DEBUG` にしたので全部出ました。**日時が入っている**のが `print` との大きな違いです。「いつ起きたか」は原因調査で最も重要な情報です。

`format` で使える主な項目です。

| 指定 | 内容 |
|---|---|
| `%(asctime)s` | 日時 |
| `%(levelname)s` | レベル名（DEBUG・INFOなど） |
| `%(name)s` | ロガーの名前 |
| `%(message)s` | メッセージ本文 |
| `%(filename)s` | ファイル名 |
| `%(lineno)d` | 行番号 |
| `%(funcName)s` | 関数名 |

原因調査では `%(filename)s:%(lineno)d` を入れておくと、**どの行から出たログか**が分かって便利です。

### ファイルに書き出す

`filename` を指定するとファイルに追記されます。

```py:log3.py
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    filename="app.log",
    encoding="utf-8",
)

logger = logging.getLogger(__name__)


def average(scores):
    logger.debug("average に入りました scores=%s", scores)
    if not scores:
        logger.warning("空のリストが渡されました")
        return 0
    return sum(scores) / len(scores)


logger.info("処理を開始します")
print(average([80, 90, 70]))
print(average([]))

try:
    1 / 0
except ZeroDivisionError:
    logger.exception("計算に失敗しました")

logger.info("処理を終了します")
```

画面に出るのは `print` の結果だけです。

```
80.0
0
```

`app.log` の中身を見ます。

```
2026-07-30 09:46:49,922 [INFO] 処理を開始します
2026-07-30 09:46:49,922 [WARNING] 空のリストが渡されました
2026-07-30 09:46:49,923 [ERROR] 計算に失敗しました
Traceback (most recent call last):
  File "/Users/you/debug/log3.py", line 23, in <module>
    1 / 0
    ~~^~~
ZeroDivisionError: division by zero
2026-07-30 09:46:49,923 [INFO] 処理を終了します
```

**`logger.exception()` がトレースバックを丸ごと記録しています。** これは `except` の中で使う専用のメソッドで、`ERROR` レベルで記録しつつスタックトレースを添えてくれます。

第33回で「例外を握りつぶすな」と書きました。その具体的な作法がこれです。

```py:catch_and_log.py
try:
    処理()
except SomeError:
    logger.exception("何をしようとして失敗したか")
    # 必要ならここで再送出するか、代替処理をする
```

`except: pass` と書く代わりにこれを書けば、**あとから原因を追えます。**

### `getLogger(__name__)` を使う

`logging.info()` と直接書くのではなく、`logger = logging.getLogger(__name__)` を作るのが標準的な書き方です。

```py:log4.py
import logging

logging.basicConfig(level=logging.INFO, format="[%(levelname)s] %(message)s")
logger = logging.getLogger(__name__)

logger.info("モジュール名つきロガー")
```

```
[INFO] モジュール名つきロガー
```

理由は2つです。

- **`%(name)s` にモジュール名が入る。** 第38回で扱った `__name__` が使われます。どのファイルから出たログかが分かります
- **モジュールごとにレベルを変えられる。** 「このモジュールだけ `DEBUG` で見たい」ができます

```py:log6.py
import logging

logging.basicConfig(level=logging.WARNING, format="[%(levelname)s] %(message)s")
logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)

logger.debug("このモジュールだけ DEBUG")
logging.getLogger("other").debug("other は出ない")
```

```
[DEBUG] このモジュールだけ DEBUG
```

全体は `WARNING` のまま、調査したいモジュールだけ `DEBUG` にできました。

### `%s` を使う書き方

ログのメッセージは、f文字列ではなく `%s` と引数で渡すのが推奨です。

```py:log_format.py
logger.info("%s の在庫が %d 個になりました", name, n)
```

```
[INFO] さとう の在庫が 3 個になりました
```

理由は**そのレベルが無効なときに文字列を組み立てなくて済む**ことです。`logger.debug(f"...")` はf文字列を先に評価するので、`DEBUG` が無効でも計算されます。ループの中で大量に呼ぶと差が出ます。

入門段階ではf文字列でも構いませんが、**この書き方が標準**だと知っておくと他人のコードが読めます。

### print と logging の違い

| | `print` | `logging` |
|---|---|---|
| 出力先 | 標準出力 | 標準エラー出力（デフォルト）／ファイル |
| レベル | ない | 5段階。設定で絞れる |
| 日時 | 自分で書く | `format` で自動 |
| 出す場所の情報 | ない | ファイル名・行番号・関数名を自動で付けられる |
| 本番で残すか | 消すべき | **残すもの** |
| 消す手間 | 全部探して削除 | レベルを上げるだけ |

**最後の行が本質です。** `print` は「あとで消すもの」、ログは「残すもの」です。だから `logging` に書き換えると、消す作業そのものが消えます。

## バグを追い詰める手順

道具が揃ったので、順番をまとめます。**この順で進めると、行き当たりばったりにならずに済みます。**

### 1. 再現させる

**確実に再現する手順を作ります。** 「たまに起きる」状態では直せません。直したかどうかも判定できません。

- 入力データを固定する
- 乱数を使っているなら `random.seed()` で固定する（第15回）
- 再現する最小のコードまで削る

**「再現できた」時点で半分は終わりです。** ここに時間を使う価値があります。

### 2. エラーメッセージを最後まで読む

第8回の内容です。**トレースバックは下から読みます。**

- 最下行：例外の種類とメッセージ
- その上：エラーが起きたファイルと行番号
- さらに上：そこに至った呼び出しの経路

`ZeroDivisionError: division by zero` まで読めば、「0で割った」ことは確定しています。**推測する前に読んでください。**

### 3. 範囲を半分に絞る

原因の場所が分からないとき、**コードの真ん中で `breakpoint()` を仕込みます。**

- そこまで正常なら、原因は後半
- そこで既におかしいなら、原因は前半

これを繰り返すと、100行のコードでも7回程度で原因の行に到達します。**闇雲に上から追うより速い**方法です。

### 4. 期待値と実際の値を比べる

止めた場所で、**「ここで変数は何であるべきか」を先に言葉にしてから** `p` で確認します。

```
(Pdb) p scores
[]
```

「3件の点数が入っているはず」→ 実際は空。**この食い違いが見つかった場所が原因です。**

先に期待値を決めるのが大事です。値を見てから「まあこんなものか」と流すと、原因を見逃します。

### 5. 原因を1文で言う

直す前に、原因を1文で書きます。

> 点数が未入力の生徒がいると `scores` が空リストになり、`len(scores)` が0になって割り算で落ちる。

**言えないなら、まだ分かっていません。** ここで曖昧なまま直すと、症状だけ消えて原因が残ります。

### 6. 直して、再現手順で確認する

1で作った再現手順をもう一度実行します。**直ったことを、推測ではなく実行で確認します。**

今回の修正例です。

```py:fixed.py
def average(scores):
    if not scores:
        return 0        # または例外を投げる。仕様として決める
    return sum(scores) / len(scores)
```

`0` を返すか例外を投げるかは**仕様の判断**です。「未入力は0点として扱う」なら前者、「未入力は集計対象外にすべき」なら第34回の自作例外を投げて呼び出し側に決めさせます。

### 7. 同じバグが二度出ないようにする

- 同種の箇所を探す（他にも空リストを割っている場所はないか）
- ログを1行足す（`logger.warning("空のリストが渡されました")`）
- 型ヒントやdocstringに前提を書く（第31回）

**「なぜ気付けなかったか」を1つだけ改善する**のが現実的です。全部やろうとすると続きません。

## つまずきポイント

### `(Pdb)` から抜けられない

`c`（continue）で最後まで実行、`q`（quit）で終了です。`q` の場合は確認が出ます。

```
Quitting pdb will kill the process. Quit anyway? [y/n]
```

`y` で終了します。それでも抜けられない場合は `Ctrl+C` を押してください。

### `breakpoint()` で止まらない

環境変数 `PYTHONBREAKPOINT=0` が設定されていると、`breakpoint()` は**何もしません。**

これは機能です。本番環境で `breakpoint()` が残っていても止まらないようにできます。逆に「止まらない」ときは、この環境変数を確認してください。

```bash
echo $PYTHONBREAKPOINT
```

### pdbで変数を打ったらコマンドとして解釈された

`n` `s` `l` `c` `p` `q` などの1文字の変数名を持っていると起きます。

**`p` を付けて `p n` と書いてください。** どんな変数でも確実に表示されます。式を評価したいだけなら `!n` と書く方法もあります（`!` に続けるとPythonの文として扱われます）。

### logging.basicConfig() が効かない

**最も多い事故です。** 原因は「`basicConfig()` より前にログを出している」ことです。

```py:err_basicconfig.py
import logging

logging.info("設定前のINFO")
logging.basicConfig(level=logging.INFO, format="[%(levelname)s] %(message)s")
logging.info("設定後のINFO")
logging.warning("設定後のWARNING")
```

```
WARNING:root:設定後のWARNING
```

**`format` も `level` も効いていません。** 「設定後のINFO」も出ていません。

理由は、最初の `logging.info()` の時点でPythonが自動的にデフォルト設定を入れてしまい、`basicConfig()` が「すでに設定済み」と判断して何もしないからです。

正しい順序に直します。

```py:fixed_basicconfig.py
import logging

logging.basicConfig(level=logging.INFO, format="[%(levelname)s] %(message)s")
logging.info("設定後のINFO")
logging.warning("設定後のWARNING")
```

```
[INFO] 設定後のINFO
[WARNING] 設定後のWARNING
```

**`basicConfig()` は import 直後、ログを1行も出す前に書きます。**

どうしても上書きしたい場合は `force=True` を付けます。

```py:force_basicconfig.py
logging.basicConfig(level=logging.INFO, format="[%(levelname)s] %(message)s", force=True)
```

### `logging.debug()` を書いたのに出ない

デフォルトのレベルが `WARNING` だからです。`basicConfig(level=logging.DEBUG)` を設定してください。

「設定したのに出ない」場合は、上の `basicConfig()` が効いていない問題を確認します。

### ログファイルが文字化けする

Windowsで日本語のログを書くと起きます。`encoding="utf-8"` を指定してください。

```py:log_encoding.py
logging.basicConfig(filename="app.log", encoding="utf-8")
```

`encoding` は Python 3.9 以降で `basicConfig()` に指定できます。第35回・第36回で扱った文字コードの話と同じです。

### ログが画面に出てこない

`filename` を指定した場合、**画面には出ません。** ファイルだけに書かれます。

両方に出したい場合は `handlers` を使いますが、入門段階では「開発中は画面、本番はファイル」と割り切って `filename` を付け外しするのが簡単です。

なお `filename` を指定しない場合、ログは**標準エラー出力**に出ます。`python3 script.py > out.txt` としてもログはファイルに入りません。`2>` でリダイレクトします。

### `except: pass` でエラーを消してしまう

デバッグの話として一番重要な項目です。

```py:err_pass.py
try:
    処理()
except Exception:
    pass        # ← 原因が永久に分からなくなる
```

**これは絶対に避けてください。** 何が起きたのかの記録が残らず、後から追う手段が消えます。せめて1行書きます。

```py:err_log.py
try:
    処理()
except Exception:
    logger.exception("処理に失敗しました")
```

「握りつぶす必要がある」場面は実際にありますが、そのときも**ログは残します**。

## まとめ

- `print` デバッグは、知りたい変数を先に決める必要があり、実行し直しが要り、消し忘れる。デバッガはこれを解決する
- `breakpoint()` を1行書くだけでpdbが起動する（Python 3.7以降）。古い `pdb.set_trace()` と同じ意味
- 覚えるコマンドは6つ：`l`（周辺表示）`p`（値を表示）`n`（次の行）`s`（関数に入る）`c`（続行）`q`（終了）
- **`n` は関数に入らない、`s` は入る。** 疑っている関数は `s`、信用している関数は `n`
- `w`（where）で呼び出しの経路が見える。トレースバックと同じ情報を、エラーが出る前に見られる
- `if 条件: breakpoint()` で、**特定の条件のときだけ止められる**。再現しにくいバグの調査に効く
- `python3 -m pdb script.py` ＋ `c` で、**落ちた瞬間の状態を後から調べられる**（事後デバッグ）。コードを1行も書き換えなくてよい
- VS Codeのデバッガは変数が常に一覧で見えるので速い。pdbは**エディタが無い環境でも使える**強みがある
- `logging` は5段階（DEBUG / INFO / WARNING / ERROR / CRITICAL）。**デフォルトは WARNING** なので `debug` と `info` は出ない
- `basicConfig()` は **import 直後、ログを1行も出す前に書く**。順序を間違えると設定が無視される
- `logger = logging.getLogger(__name__)` を作る。ログにモジュール名が入り、モジュールごとにレベルを変えられる
- `except` の中では `logger.exception()` を使う。トレースバックが丸ごと記録される
- `print` は「あとで消すもの」、ログは「残すもの」。書き換えると消す作業自体が無くなる
- バグを追う手順は、**再現 → エラーを読む → 範囲を半分に絞る → 期待値と比べる → 原因を1文で言う → 直す → 再現手順で確認する**
- **原因を1文で言えないなら、まだ分かっていない。** そのまま直すと症状だけ消えて原因が残る

次回はシリーズ最終回、「総まとめと次に学ぶべきこと」です。全50回で扱った内容を1枚のマップに整理し、Web開発・データ分析・業務自動化の3方向について、それぞれ何を学べばいいのかを示します。

手元では、第46回で作った在庫管理アプリに `logging` を入れてみてください。`register()` を `INFO`、在庫不足を `WARNING`、例外を `logger.exception()` で記録する形です。**`print` を1つも増やさずに動きが追える**状態になると、この回の内容が身に付きます。

## 参考・関連

Python公式ドキュメント（pdb）：

https://docs.python.org/ja/3/library/pdb.html

Python公式ドキュメント（logging）：

https://docs.python.org/ja/3/library/logging.html

Python公式ドキュメント（logging クックブック）：

https://docs.python.org/ja/3/howto/logging-cookbook.html

VS Code公式ドキュメント（Pythonのデバッグ）：

https://code.visualstudio.com/docs/python/debugging

動画版（Python入門シリーズ 第49回「デバッグの技術（pdb・ログ）」）：

https://youtu.be/[第49回の動画ID]

前の回（第48回「イテレータとジェネレータ」）：

https://youtu.be/[第48回の動画ID]

シリーズ再生リスト（Python入門 全50話）：

https://www.youtube.com/playlist?list=PLtlAG5kWrwM6D_veosgb_I6aqy1XZ-zP8
`````

---

## 4. 動画版との対応（内部メモ・記事には載せない）

| 動画の章 | 記事のH2 |
|---|---|
| printデバッグの限界 | printデバッグの限界（限界4点を具体化） |
| breakpoint()で止める | breakpoint()で止める |
| pdbのコマンドを使う | pdbのコマンドを使う（H3で `n`/`s` の違い、便利な3つ、条件付き） |
| VS Codeのデバッガ | エラーが出てから調べる（事後デバッグ）＋ VS Codeのデバッガ |
| loggingでログを残す | loggingでログを残す（H3で設定・ファイル出力・`getLogger`・`%s`） |
| ログレベルの使い分け | 同H2内のH3「ログレベルの使い分け」＋「print と logging の違い」 |
| バグを追い詰める手順 | バグを追い詰める手順（7ステップのH3） |
| まとめ | つまずきポイント ＋ まとめ |

記事だけの追加要素：`python3 -m pdb` による事後デバッグ（動画の章には無いが、最初に試すべき方法なので独立させた）、pdbの `w` の実出力、条件付き `breakpoint()`、`PYTHONBREAKPOINT=0` で無効化できる件、`basicConfig()` が効かない問題の実演（最頻出の事故）、`force=True`、`%s` 形式を推す理由、print と logging の比較表、「つまずきポイント」8件。

「バグを追い詰める手順」は7ステップに整理し、動画の1章より詳しくしている。特に「原因を1文で言う」と「範囲を半分に絞る」は記事で強調している部分。

検証状況：
- `buggy.py` のトレースバック、`bp.py` / `bp2.py` でのpdbセッション（`l` `p` `n` `s` `c` `w` `q`）、`python3 -m pdb buggy.py` による事後デバッグ — すべて Python 3.14.2（macOS）で実行し、出力をそのまま貼っている（パスは `/Users/you/debug/` に置き換え）
- `breakpoint()` の停止位置の表示は Python 3.13.14 でも同じであることを確認。**3.12以前は未確認**のため、前提セクションで「バージョンによって細部が異なる場合がある」と記載
- `logging` の6本のスクリプト（`log1` `log2` `log3` `log4` `log6` ＋ `basicConfig` が効かない例と `force=True`）— すべて実行し、出力とログファイルの中身をそのまま貼っている
- **未検証：VS Codeのデバッガの操作。** キー割り当て（F5・F10・F11）とパネル名は一般的な既定値として記載し、本文で「バージョンによって変わることがある」と明記。公開前に実機確認またはスクリーンショット追加を検討
- ログの日時は実行時点のものである旨を前提セクションと本文に明記
