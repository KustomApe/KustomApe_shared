# Pythonのtry / except入門｜except Exceptionで全部捕まえてはいけない（投稿前）

作成日：2026-07-30
公開先：Zenn
記事タイプ：動画連動（Python入門シリーズ 第33回「例外処理 try / except」）
元素案：`Python入門_全50回_概要欄_投稿前.md` 第33回

## 未確定の項目（公開時に差し替え）

- `[第32回の動画ID]` / `[第33回の動画ID]`：本文末尾の動画URLと前の回のリンク
- `topics`：`["python", "beginner", "初心者"]` で仮置き。**投稿画面のサジェストで実在と表記を確認する**
- `published`：原稿段階は `false`。公開時に `true`
- スラッグ `python-try-except`：Zennリポジトリ内で重複していないか確認

## 1. タイトル案

**推奨：** 案1（`try / except` の検索を拾いつつ、初学者が最初に覚えてしまう悪習に正面から触れられるため）

| # | タイトル案 | 文字数 | 狙い |
|---|---|---|---|
| 1 | Pythonのtry / except入門｜except Exceptionで全部捕まえてはいけない | 43 | 検索狙い＋重要な注意 |
| 2 | 変な入力でも落ちないプログラムにする｜Pythonの例外処理 | 30 | 目的起点 |
| 3 | if文で入力チェックするのをやめる｜Pythonのtry / except | 33 | 書き換え起点 |
| 4 | ValueErrorとZeroDivisionErrorを書き分ける｜Pythonの例外処理 | 41 | 具体的な例外名で拾う |

## 2. メタ情報

- スラッグ：`python-try-except`（17字・半角英小文字とハイフンのみ）
- ディスクリプション（112字）：Pythonの例外処理を実行結果つきで解説します。try / exceptの基本、例外の種類を指定して捕まえる書き方、複数の例外の書き分け、asでエラー内容を取得する方法、そしてexcept Exceptionで全部捕まえることの危険性を扱います。
- トピック：python / beginner / 初心者（最大5個、上記の通り要確認）
- 想定読者：エラーでプログラムが止まるのを防ぎたい人。入力チェックを `if` で頑張っている人
- 狙う検索語：`Python try except` / `Python 例外処理` / `Python エラー 止めない` / `Python except Exception` / `Python ValueError 対処`

---

## 3. 本文（Zenn）

以下をそのまま `articles/python-try-except.md` に貼る。

`````markdown
---
title: "Pythonのtry / except入門｜except Exceptionで全部捕まえてはいけない"
emoji: "🛟"
type: "tech"
topics: ["python", "beginner", "初心者"]
published: false
---

第15回の数当てゲームでは、数字以外が入力されても落ちないように `isdigit()` でチェックしました。しかしこの方法では、マイナスや小数を受け付けられません。条件を足していくほど、チェックのコードが膨らんでいきます。

**例外処理**は、発想を逆にします。事前に完璧なチェックをするのではなく、**とりあえずやってみて、失敗したら受け止める**という書き方です。

この記事では `try` / `except` の基本と、例外の種類の指定、エラー内容の取得までを扱います。あわせて、初学者がまず覚えてしまいがちな **`except Exception` で全部捕まえる書き方の危険性**も、実際に動かして確認します。

動画版（Python入門シリーズ 第33回）もあります。リンクは記事の最後に置いています。

## 前提

- この記事のコードは **Python 3.14.2** で実行結果を確認しています
- Python 3.8以降であれば同じように動きます
- 関数とエラーメッセージの読み方（第32回まで、および第8回）が分かっている前提で進めます

## エラーで止まるプログラムを見る

```py
value = input("数字を入力：")
number = int(value)
print(number * 2)
```

```
数字を入力：abc
ValueError: invalid literal for int() with base 10: 'abc'
```

第7回で見た `ValueError` です。**プログラムはここで終了し、その後の処理は一切実行されません。**

自分で使うだけなら「気をつければいい」で済みますが、人に渡すツールでは通用しません。

## try / exceptで捕まえる

```py:try_basic.py
try:
    n = int("abc")
except ValueError:
    print("数字を入力してください")

print("続きが実行される")
```

```
数字を入力してください
続きが実行される
```

**プログラムが止まりませんでした。**

形は次のとおりです。

```
try:
    エラーが起きるかもしれない処理
except エラーの種類:
    エラーが起きたときの処理
```

動きを整理します。

1. `try` の中を上から実行する
2. エラーが起きなければ `except` は飛ばされる
3. エラーが起きたら、**その時点で `try` の残りを中止**して `except` に移る

3つ目が重要です。`try` の中でエラーが起きると、**その後の行は実行されません。**

```py:try_skip.py
try:
    print("1行目")
    int("abc")
    print("3行目")
except ValueError:
    print("エラーを捕まえた")
```

```
1行目
エラーを捕まえた
```

`3行目` は表示されていません。

## 例外の種類を指定する

`except` のあとに書くのは、**捕まえたいエラーの種類**です。第8回で見た `ValueError` や `ZeroDivisionError` がそれにあたります。

```py:try_zero.py
try:
    result = 10 / 0
except ZeroDivisionError:
    print("0では割れません")
```

```
0では割れません
```

指定と違う種類のエラーは、捕まえられません。

```py
try:
    result = 10 / 0
except ValueError:
    print("値のエラー")
```

```
ZeroDivisionError: division by zero
```

`ValueError` しか見ていないので、`ZeroDivisionError` はそのまま止まります。**これは正しい動作**です。想定していないエラーは、隠さずに表面化させるべきだからです。

入門で使う主な例外を整理します。

| 例外 | 起きる場面 |
|---|---|
| `ValueError` | 型は合っているが値が不適切（`int("abc")`） |
| `TypeError` | 型が違う（`"a" + 1`） |
| `ZeroDivisionError` | 0で割った |
| `IndexError` | リストの範囲外（第16回） |
| `KeyError` | 辞書に無いキー（第20回） |
| `FileNotFoundError` | ファイルが無い（第35回） |

第8回で扱ったエラーが、そのまま `except` に書ける名前になっています。

## 複数の例外を書き分ける

`except` は何個でも並べられます。

```py:try_multi.py
for value in ["10", "abc", "0"]:
    try:
        print(100 / int(value))
    except ValueError:
        print(f"{value}: 数値ではありません")
    except ZeroDivisionError:
        print(f"{value}: 0では割れません")
```

```
10.0
abc: 数値ではありません
0: 0では割れません
```

**エラーの種類ごとに、違う対応ができます。** 上から順に照合され、最初に一致した `except` だけが実行されます。

同じ対応でよければ、タプルでまとめられます。

```py:try_tuple.py
try:
    int("abc")
except (ValueError, TypeError):
    print("ValueErrorまたはTypeError")
```

```
ValueErrorまたはTypeError
```

## asでエラーの内容を取得する

`as` を付けると、エラーオブジェクトを受け取れます。

```py:try_as.py
try:
    int("abc")
except ValueError as e:
    print(f"エラー内容: {e}")
    print(type(e))
```

```
エラー内容: invalid literal for int() with base 10: 'abc'
<class 'ValueError'>
```

`e` を `print()` すると、**トレースバックの最後の行に出ていたメッセージ**が取れます。

エラーの種類の名前も取れます。

```py:try_type_name.py
try:
    [1, 2][5]
except Exception as e:
    print(f"{type(e).__name__}: {e}")
```

```
IndexError: list index out of range
```

ログにエラーを記録するときの定番の書き方です。**握りつぶさずに、記録は残す**——これが後述の鉄則に繋がります。

## except Exceptionで全部捕まえることの危険性

`Exception` はすべての例外の親にあたるので、これを指定すると**何でも捕まえられます。**

```py:catch_all_bad.py
try:
    resutl = 10
    print(result)
except Exception:
    print("何かエラー")
```

```
何かエラー
```

一見「落ちなくなって良い」ように見えます。しかし、これは**変数名のタイプミス（`resutl` と `result`）**です。本来なら `NameError` で即座に気づけたバグが、「何かエラー」という無意味なメッセージに置き換わってしまいました。

さらに悪い書き方がこれです。

```py:catch_all_worse.py
try:
    int("abc")
except:
    pass

print("握りつぶした")
```

```
握りつぶした
```

**何が起きたのか、まったく分かりません。** `except:`（種類を書かない）と `pass`（何もしない）の組み合わせは、**例外を握りつぶす**と呼ばれ、避けるべき書き方の代表です。

数か月後に「なぜかデータが保存されていない」という問題が起きたとき、原因を追う手がかりが1つも残っていません。

### 何を捕まえるべきか

原則は**「予想できて、対処法があるエラーだけを捕まえる」**です。

| 状況 | 対応 |
|---|---|
| ユーザーが数字以外を入力しうる | `except ValueError` で聞き直す |
| ファイルが無いかもしれない | `except FileNotFoundError` で作る |
| **想定していないエラー** | **捕まえない**（止まって知らせるべき） |

「何が起きるか分からないから全部捕まえる」は、**バグを隠す行為**です。止まったほうがましな場面は多くあります。

どうしても広く捕まえる必要があるとき（長時間動くサーバーなど）は、**最低限ログに残します。**

```py:catch_all_ok.py
try:
    int("abc")
except Exception as e:
    print(f"想定外のエラー: {type(e).__name__}: {e}")
```

```
想定外のエラー: ValueError: invalid literal for int() with base 10: 'abc'
```

`pass` で消すのではなく、**何が起きたかを残す**——これだけで後の調査がまったく変わります。

## 例外処理を書くべき場所

**`try` の範囲は狭くします。**

```py:try_wide_bad.py
def process(values):
    try:
        total = 0
        for value in values:
            total += int(value)
        average = total / len(values)
        return f"平均は{average}です"
    except ValueError:
        return "エラーが発生しました"


print(process(["1", "2"]))
print(process(["1", "abc"]))
```

```
平均は1.5です
エラーが発生しました
```

動きますが、**`try` が広すぎます。** どの行で失敗したのか分かりません。

```py:try_narrow.py
def process(values):
    total = 0
    for value in values:
        try:
            total += int(value)
        except ValueError:
            print(f"{value} は数値でないため無視します")
    return total


print(process(["1", "abc", "2"]))
```

```
abc は数値でないため無視します
3
```

**失敗しうる1行だけ**を `try` で囲むと、どこで何が起きたかがはっきりし、対応も具体的になります。

### 関数の中で捕まえるか、呼び出し側で捕まえるか

判断の基準は、**「その場で対処できるか」**です。

```py:where_to_catch.py
def to_int(value):
    """変換できなければNoneを返す。"""
    try:
        return int(value)
    except ValueError:
        return None


print(to_int("42"))
print(to_int("abc"))
```

```
42
None
```

この関数は「変換できないこともある」と分かっているので、中で処理して `None` を返しています（第31回の `-> int | None` にあたる形です）。

一方、「変換できないなら処理を続けるべきでない」場合は、**捕まえずに呼び出し側に任せます。** 第34回で扱う `raise` の話に繋がります。

## if文によるチェックとの使い分け

第15回では `isdigit()` で事前にチェックしました。両方を比べます。

```py:check_vs_try.py
def parse_if(value):
    if value.isdigit():
        return int(value)
    return None


def parse_try(value):
    try:
        return int(value)
    except ValueError:
        return None


print(parse_if("42"), parse_try("42"))
print(parse_if("-5"), parse_try("-5"))
print(parse_if("3.14"), parse_try("3.14"))
```

```
42 42
None -5
None None
```

`isdigit()` は**マイナスを弾いてしまいます。** `try` なら、Pythonの `int()` が受け付ける形をそのまま受け付けられます。

使い分けの基準です。

- **`if` によるチェック** … 条件が単純で、自分で完全に判定できる（範囲チェックなど）
- **`try` / `except`** … 判定ロジックが複雑、または**やってみないと分からない**（ファイルが開けるか、変換できるか）

小数も受け付けたいなら `float()` を `try` するだけで済みます。

```py:parse_float.py
def parse_number(value):
    try:
        return float(value)
    except ValueError:
        return None


print(parse_number("3.14"))
print(parse_number("-5"))
print(parse_number("abc"))
```

```
3.14
-5.0
None
```

`if` で同じことを書こうとすると、小数点の個数やマイナスの位置を自分で判定することになります。**「やってみて失敗を受け止める」ほうが確実**です。

## つまずきポイント

### exceptに書いた例外と違うエラーが起きる

```py
try:
    data = {"a": 1}
    print(data["b"])
except ValueError:
    print("値のエラー")
```

```
KeyError: 'b'
```

`except` の指定が違うと捕まえられません。**トレースバックの最後の行に出ている名前**を、そのまま `except` に書いてください（第8回）。

### try の中に何も書いていない

```py
try:
except ValueError:
    print("エラー")
```

```
IndentationError: expected an indented block after 'try' statement on line 1
```

`if` や `for` と同じで、**空のブロックは書けません。** 第13回の `pass` を使うか、処理を書いてください。

### exceptを書き忘れる

```py
try:
    int("abc")
```

```
SyntaxError: expected 'except' or 'finally' block
```

`try` だけでは成立しません。`except` か `finally`（第34回）が必要です。

### 例外を捕まえた後も処理が続いてしまう

```py:continue_after_except.py
def divide(a, b):
    try:
        result = a / b
    except ZeroDivisionError:
        print("0では割れません")
    return result


print(divide(10, 2))
```

```
5.0
```

`b` が0の場合は `result` が作られないまま `return result` に到達し、`UnboundLocalError` になります（第28回）。

**`except` の中で `return` するか、既定値を用意してください。**

```py:continue_after_except_fix.py
def divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        print("0では割れません")
        return 0


print(divide(10, 2))
print(divide(10, 0))
```

```
5.0
0では割れません
0
```

### ループ全体をtryで囲んで1件目で止まる

```py:loop_try_bad.py
values = ["1", "abc", "2"]

try:
    for value in values:
        print(int(value))
except ValueError:
    print("エラー")
```

```
1
エラー
```

`abc` で `try` を抜けたので、**`2` が処理されていません。** 1件ずつ処理を続けたいなら、`try` をループの**中**に置きます。

```py:loop_try_good.py
values = ["1", "abc", "2"]

for value in values:
    try:
        print(int(value))
    except ValueError:
        print(f"{value}: スキップ")
```

```
1
abc: スキップ
2
```

### KeyboardInterruptまで捕まえてしまう

```py
try:
    while True:
        pass
except Exception:
    print("エラー")
```

`Ctrl + C` で止めようとしたときの `KeyboardInterrupt` は `Exception` の子ではないので、この例では捕まりません。しかし `except:`（種類なし）と書くと**捕まえてしまい、止められなくなります。**

**`except:` を種類なしで書かない**理由の1つです。

## まとめ

- `try` の中でエラーが起きたら、**残りを中止して `except` に移る**
- `except エラーの種類:` で、捕まえる種類を指定する。**指定と違うエラーは止まる（正しい動作）**
- `except` は複数書ける。同じ対応なら `except (A, B):` とまとめられる
- `as e` でエラーオブジェクトを受け取れる。`{e}` でメッセージ、`type(e).__name__` で種類の名前
- **`except Exception` や `except:` で全部捕まえない。** バグを隠すことになる
- 捕まえるのは「**予想できて、対処法があるエラー**」だけ
- **`try` の範囲は狭く。** 失敗しうる行だけを囲む
- 判定が複雑なチェックは、`if` より `try` のほうが確実で短い

次は例外処理の応用として、自分でエラーを発生させる `raise`、必ず実行される `finally`、自作の例外クラスを扱います。手元では、第15回の数当てゲームの `isdigit()` によるチェックを、`try` / `except` に書き換えてみてください。**マイナスや小数も扱えるようになる**ことが実感できます。

## 参考・関連

Python公式ドキュメント（例外の処理）：

https://docs.python.org/ja/3/tutorial/errors.html#handling-exceptions

動画版（Python入門シリーズ 第33回「例外処理 try / except」）：

https://youtu.be/[第33回の動画ID]

前の回（第32回「【実践】関数に分けてリファクタリング」）：

https://youtu.be/[第32回の動画ID]

シリーズ再生リスト（Python入門 全50話）：

https://www.youtube.com/playlist?list=PLtlAG5kWrwM6D_veosgb_I6aqy1XZ-zP8
`````

---

## 4. 動画版との対応（内部メモ・記事には載せない）

| 動画の章 | 記事のH2 |
|---|---|
| エラーで止まるプログラムを見る | エラーで止まるプログラムを見る |
| try / except で捕まえる | try / exceptで捕まえる |
| 例外の種類を指定する | 例外の種類を指定する（主な例外の表） |
| 複数の例外を書き分ける | 複数の例外を書き分ける |
| 全部捕まえることの危険性 | except Exceptionで全部捕まえることの危険性（H3「何を捕まえるべきか」） |
| エラー内容を取得する | asでエラーの内容を取得する |
| まとめ | 例外処理を書くべき場所 ＋ if文によるチェックとの使い分け ＋ まとめ |

記事だけの追加要素：「if文によるチェックとの使い分け」（第15回の `isdigit()` からの接続。マイナス・小数が扱えるようになる実利を示す）と「つまずきポイント」6件。

検証状況：本文中のコード・実行結果・エラーメッセージはすべて Python 3.14.2（macOS）で実行して得た出力を貼っている。
