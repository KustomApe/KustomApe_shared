# Pythonのraiseと自作例外｜finallyとelse、例外を握りつぶさない（投稿前）

作成日：2026-07-30
公開先：Zenn
記事タイプ：動画連動（Python入門シリーズ 第34回「raise・自作例外・finally」）
元素案：`Python入門_全50回_概要欄_投稿前.md` 第34回

## 未確定の項目（公開時に差し替え）

- `[第33回の動画ID]` / `[第34回の動画ID]`：本文末尾の動画URLと前の回のリンク
- `topics`：`["python", "beginner", "初心者"]` で仮置き。**投稿画面のサジェストで実在と表記を確認する**
- `published`：原稿段階は `false`。公開時に `true`
- スラッグ `python-raise-custom-exception`：Zennリポジトリ内で重複していないか確認
- 本文中でクラス定義（`class`）を使っている。**Python入門シリーズでクラスを扱うのは第40回**なので、記事では「書き方は第40回で扱う」と明記し、写経で動く形にとどめている

## 1. タイトル案

**推奨：** 案1（`raise` と自作例外の検索を拾いつつ、実務で最重要の原則も示せるため）

| # | タイトル案 | 文字数 | 狙い |
|---|---|---|---|
| 1 | Pythonのraiseと自作例外｜finallyとelse、例外を握りつぶさない | 36 | 検索狙い＋原則の提示 |
| 2 | おかしな値は早めに弾く｜Pythonのraiseによる設計 | 27 | 設計の考え方から入る |
| 3 | try / except / else / finally の実行順を整理する | 36 | 4つの節の関係に絞る |
| 4 | Exceptionを継承した自作例外クラスの作り方｜Python | 30 | 自作例外だけを探している人向け |

## 2. メタ情報

- スラッグ：`python-raise-custom-exception`（29字・半角英小文字とハイフンのみ）
- ディスクリプション（113字）：Pythonの例外処理の応用を解説します。raiseで意図的に例外を発生させる書き方、不正な値を早めに弾く設計、else節とfinally節の実行タイミング、Exceptionを継承した自作例外クラスの作り方、例外を握りつぶさない原則を扱います。
- トピック：python / beginner / 初心者（最大5個、上記の通り要確認）
- 想定読者：関数の中で不正な値を検出したい人。後片付け処理を確実に実行したい人
- 狙う検索語：`Python raise` / `Python 自作例外` / `Python finally` / `Python 例外 クラス` / `Python try else`

---

## 3. 本文（Zenn）

以下をそのまま `articles/python-raise-custom-exception.md` に貼る。

`````markdown
---
title: "Pythonのraiseと自作例外｜finallyとelse、例外を握りつぶさない"
emoji: "🚧"
type: "tech"
topics: ["python", "beginner", "初心者"]
published: false
---

第33回では、起きた例外を受け止める側を扱いました。今回は逆に、**自分で例外を発生させる側**です。

関数の中で「この値はおかしい」と気づいたとき、どうするか。`print()` で警告しても、呼び出し側は気づかずに処理を続けます。`None` を返しても、その `None` がどこか別の場所でエラーになり、原因が分からなくなります。

`raise` を使えば、**その場で処理を止め、何が問題かを呼び出し側に伝えられます。**

この記事では `raise`、`else` と `finally`、自作の例外クラスまでを扱います。最後に、エラー処理でいちばん大事な原則——**例外を握りつぶさない**——を確認します。

動画版（Python入門シリーズ 第34回）もあります。リンクは記事の最後に置いています。

## 前提

- この記事のコードは **Python 3.14.2** で実行結果を確認しています
- Python 3.8以降であれば同じように動きます
- `try` / `except`（第33回）が分かっている前提で進めます
- **後半で `class` を使います。** クラスの書き方はこのシリーズの第40回で扱いますが、自作例外は定型なので、そのまま書けば動きます

## raiseで例外を発生させる

```py:raise_basic.py
def set_age(age):
    if age < 0:
        raise ValueError("年齢に負の数は指定できません")
    return age


print(set_age(20))
```

```
20
```

不正な値を渡すと止まります。

```py
def set_age(age):
    if age < 0:
        raise ValueError("年齢に負の数は指定できません")
    return age


set_age(-1)
```

```
ValueError: 年齢に負の数は指定できません
```

書き方は `raise 例外の種類("メッセージ")` です。

発生させた例外は、第33回と同じように受け止められます。

```py:raise_catch.py
def set_age(age):
    if age < 0:
        raise ValueError("年齢に負の数は指定できません")
    return age


try:
    set_age(-1)
except ValueError as e:
    print(f"捕まえた: {e}")
```

```
捕まえた: 年齢に負の数は指定できません
```

**`raise` する側と `except` する側は、別々の場所に書けます。** これが例外の利点です。エラーの検出は関数の中で、対応は呼び出し側で——と役割を分けられます。

### どの例外を使うか

自作しなくても、標準の例外で足りることが多いです。

| 状況 | 使う例外 |
|---|---|
| 値が不適切（範囲外、形式違い） | `ValueError` |
| 型が違う | `TypeError` |
| キー・要素が無い | `KeyError` / `IndexError` |
| まだ実装していない | `NotImplementedError` |
| その他、実行時の問題 | `RuntimeError` |

**メッセージには「何が問題か」を具体的に書いてください。**

```py:raise_message.py
def calc_price(price, discount):
    if discount > price:
        raise ValueError(f"割引額({discount})が価格({price})を超えています")
    return price - discount


print(calc_price(1000, 200))

try:
    calc_price(1000, 2000)
except ValueError as e:
    print(e)
```

```
800
割引額(2000)が価格(1000)を超えています
```

`"エラーです"` ではなく、**実際の値を含める**こと。デバッグの速度がまったく変わります。

## 早めに弾くという考え方

関数の先頭で、引数の妥当性を確認する書き方を**ガード節**と呼びます。

```py:guard_clause.py
def register(name, age, email):
    if not name:
        raise ValueError("名前は必須です")
    if age < 0:
        raise ValueError(f"年齢が不正です: {age}")
    if "@" not in email:
        raise ValueError(f"メールアドレスの形式が不正です: {email}")

    return {"name": name, "age": age, "email": email}


print(register("さとう", 28, "taro@example.com"))
```

```
{'name': 'さとう', 'age': 28, 'email': 'taro@example.com'}
```

利点は3つあります。

1. **不正なデータが先に進まない。** おかしな値のまま処理が続き、遠く離れた場所で意味不明なエラーになるのを防げる
2. **本体の処理が浅い位置に書ける。** 第9回で扱った「例外的なケースを先に処理する」形です
3. **前提が明文化される。** 「この関数は名前が必須」と、コードが自ら語る

`None` を返す設計と比べます。

```py:return_none_bad.py
def register(name, age):
    if age < 0:
        return None
    return {"name": name, "age": age}


user = register("さとう", -1)
print(user)
print(user["name"])
```

```
None
TypeError: 'NoneType' object is not subscriptable
```

**エラーが起きた場所と、原因の場所が離れています。** `register` の中で年齢が不正だったのに、報告されるのは `user["name"]` の行です。`raise` なら、問題の発生源で止まります。

:::message
`None` を返すのが常に悪いわけではありません。第33回の `to_int()` のように、「**見つからない・変換できないのは普通のこと**」なら `None` で構いません。**「あってはならない状態」には `raise`** を使います。
:::

## elseとfinally

`try` には、`except` 以外に2つの節を書けます。

```py:try_else_finally.py
try:
    value = int("42")
except ValueError:
    print("変換失敗")
else:
    print(f"変換成功: {value}")
finally:
    print("必ず実行される")
```

```
変換成功: 42
必ず実行される
```

失敗した場合です。

```py:try_else_finally_error.py
try:
    value = int("abc")
except ValueError:
    print("変換失敗")
else:
    print("ここは実行されない")
finally:
    print("失敗しても実行される")
```

```
変換失敗
失敗しても実行される
```

整理します。

| 節 | 実行されるタイミング |
|---|---|
| `try` | 常に（最初に） |
| `except` | **例外が起きたとき**だけ |
| `else` | **例外が起きなかったとき**だけ |
| `finally` | **例外の有無にかかわらず必ず** |

第13回の `for〜else` と同じで、`else` は「問題が起きなかったとき」を意味します。

### elseの使いどころ

「`try` の中に全部書けばいいのでは」と思うかもしれません。`else` の価値は、**`try` の範囲を狭く保てる**ことです（第33回）。

```py:else_narrow.py
data = {"count": "42"}

try:
    value = int(data["count"])
except (ValueError, KeyError):
    print("読み込みに失敗しました")
else:
    print(f"読み込み成功。2倍は{value * 2}です")
```

```
読み込み成功。2倍は84です
```

`value * 2` を `try` の中に書くと、そこで別の例外が起きたときも「読み込みに失敗」と表示されてしまいます。**`try` には失敗しうる処理だけ、成功後の処理は `else` へ**——これで責任範囲がはっきりします。

### finallyの使いどころ

**後片付け**です。例外が起きても確実に実行されます。

```py:finally_cleanup.py
def process():
    print("処理を開始")
    try:
        int("abc")
    except ValueError:
        print("エラーが起きた")
    finally:
        print("後片付け（接続を閉じる、一時ファイルを消す、など）")


process()
```

```
処理を開始
エラーが起きた
後片付け（接続を閉じる、一時ファイルを消す、など）
```

`return` があっても実行されます。

```py:finally_with_return.py
def f():
    try:
        return "returnした"
    finally:
        print("finallyはreturnより先に実行される")


print(f())
```

```
finallyはreturnより先に実行される
returnした
```

`return` で関数を抜ける直前に `finally` が割り込みます。**「必ず」というのは、本当に必ず**です。

:::message
ファイルを閉じる用途では、第35回で扱う **`with` 文のほうが簡潔**です。`finally` を手で書く場面は、`with` に対応していない後片付けに限られます。
:::

## 自作の例外クラスを作る

標準の例外で足りないとき、独自の例外を定義できます。**`Exception` を継承したクラス**を作るだけです。

```py:custom_exception.py
class InsufficientBalanceError(Exception):
    """残高不足を表す例外。"""
    pass


def withdraw(balance, amount):
    if amount > balance:
        raise InsufficientBalanceError(f"残高{balance}円に対し{amount}円の出金")
    return balance - amount


print(withdraw(1000, 300))

try:
    withdraw(1000, 5000)
except InsufficientBalanceError as e:
    print(f"{type(e).__name__}: {e}")
```

```
700
InsufficientBalanceError: 残高1000円に対し5000円の出金
```

`class 名前(Exception):` と書き、中身は `pass`（第13回）だけで構いません。**これだけで動きます。**

命名は **`〜Error` で終える**のが慣習です。標準の例外もすべてそうなっています。

### なぜ自作するのか

`ValueError` で済ませた場合と比べます。

```py:why_custom.py
def withdraw(balance, amount):
    if amount > balance:
        raise ValueError("残高不足")
    if amount <= 0:
        raise ValueError("金額が不正")
    return balance - amount


try:
    withdraw(1000, 5000)
except ValueError as e:
    print(f"何かの値が不正: {e}")
```

```
何かの値が不正: 残高不足
```

**呼び出し側で「残高不足」と「金額が不正」を区別できません。** メッセージの文字列を比較するしかなく、脆い書き方になります。

自作例外なら、種類で分けられます。

```py:custom_distinguish.py
class InsufficientBalanceError(Exception):
    pass


class InvalidAmountError(Exception):
    pass


def withdraw(balance, amount):
    if amount <= 0:
        raise InvalidAmountError(f"金額が不正です: {amount}")
    if amount > balance:
        raise InsufficientBalanceError(f"残高{balance}円に対し{amount}円")
    return balance - amount


for amount in [300, -100, 5000]:
    try:
        print(withdraw(1000, amount))
    except InvalidAmountError as e:
        print(f"入力エラー: {e}")
    except InsufficientBalanceError as e:
        print(f"残高不足: {e}")
```

```
700
入力エラー: 金額が不正です: -100
残高不足: 残高1000円に対し5000円
```

**エラーの種類ごとに対応を変えられます。** 「入力エラーなら聞き直す、残高不足なら別画面へ」といった分岐が自然に書けます。

### 情報を持たせる

例外に属性を追加することもできます。

```py:exception_with_data.py
class ValidationError(Exception):
    def __init__(self, field, message):
        super().__init__(f"{field}: {message}")
        self.field = field


try:
    raise ValidationError("email", "形式が不正です")
except ValidationError as e:
    print(e)
    print(e.field)
```

```
email: 形式が不正です
email
```

`super().__init__(...)` は親クラスの初期化を呼ぶ書き方です（第43回で扱います）。**どの項目でエラーが起きたか**を機械的に取り出せるので、フォームの検証などで役立ちます。

入門段階では、まず `pass` だけの自作例外が書ければ十分です。

## 例外を握りつぶさない

第33回でも触れた、エラー処理の鉄則です。

```py:swallow_bad.py
def load_config():
    try:
        return int("abc")
    except Exception:
        pass


print(load_config())
```

```
None
```

**何が起きたか、まったく分かりません。** 設定の読み込みに失敗したのに、呼び出し側は `None` を受け取るだけです。

守るべきことは3つあります。

### 1. 最低限、記録を残す

```py:swallow_log.py
def load_config():
    try:
        return int("abc")
    except ValueError as e:
        print(f"設定の読み込みに失敗: {e}")
        return None


print(load_config())
```

```
設定の読み込みに失敗: invalid literal for int() with base 10: 'abc'
None
```

本格的には第49回で扱う `logging` を使いますが、**`print()` でも「何も残さない」よりは圧倒的にましです。**

### 2. 対処できないなら再送出する

`except` の中で `raise` とだけ書くと、**捕まえた例外をそのまま投げ直せます。**

```py:reraise.py
def load_config():
    try:
        return int("abc")
    except ValueError:
        print("設定の読み込みに失敗（ログに記録）")
        raise


load_config()
```

```
設定の読み込みに失敗（ログに記録）
ValueError: invalid literal for int() with base 10: 'abc'
```

**記録は残しつつ、プログラムは止める**——「ログだけ取って、判断は呼び出し側に任せる」ときの書き方です。

### 3. 原因を残して別の例外に変える

```py:raise_from.py
def load_config():
    try:
        int("abc")
    except ValueError as e:
        raise RuntimeError("設定の読み込みに失敗") from e


try:
    load_config()
except RuntimeError as e:
    print(e)
    print(f"原因: {e.__cause__}")
```

```
設定の読み込みに失敗
原因: invalid literal for int() with base 10: 'abc'
```

`from e` を付けると、**元の例外が原因として保持されます。** トレースバックにも「The above exception was the direct cause of...」として両方が表示されます。

低レベルのエラーを、意味のある例外に変換して伝えるときの書き方です。

## つまずきポイント

### raiseを書いたのに止まらない

```py:raise_not_called.py
def check(age):
    if age < 0:
        ValueError("負の数です")
    return age


print(check(-1))
```

```
-1
```

`raise` を書き忘れています。`ValueError("...")` は**例外オブジェクトを作っただけ**で、発生させていません。第25回の「関数を呼ばずに書いた」と同じ形の見落としです。

### 例外クラスを継承していない

```py
class MyError:
    pass


raise MyError()
```

```
TypeError: exceptions must derive from BaseException
```

**`Exception` を継承していないクラスは `raise` できません。** `class MyError(Exception):` と書いてください。

### finallyでreturnしてしまう

```py:finally_return_trap.py
def f():
    try:
        return "try"
    finally:
        return "finally"


print(f())
```

```
SyntaxWarning: 'return' in a 'finally' block
finally
```

`finally` の `return` が、`try` の `return` を**上書きします。** 例外が起きていた場合も、その例外がなかったことにされます。

Python 3.14では `SyntaxWarning` が出るようになりました。警告が出るだけで実行はされますが、**`finally` に `return` を書かないでください。** 後片付けだけにとどめます。

### 例外のメッセージだけを見て種類を判断する

```py:message_compare_bad.py
try:
    raise ValueError("残高不足")
except ValueError as e:
    if str(e) == "残高不足":
        print("残高不足の処理")
```

```
残高不足の処理
```

動きますが、**メッセージを変えた瞬間に壊れます。** 種類で分けたいなら自作例外を使ってください。

### elseとexceptの順番を間違える

```py
try:
    pass
else:
    print("else")
except ValueError:
    print("except")
```

```
SyntaxError: expected 'except' or 'finally' block
```

順番は **`try` → `except` → `else` → `finally`** と決まっています。`else` を `except` より前に書けません。

また、`else` は **`except` が1つ以上ある場合のみ**書けます。

### 自作例外を作りすぎる

例外クラスを10個も20個も作ると、呼び出し側が把握しきれません。

**「呼び出し側が対応を変える必要があるか」**が基準です。同じ対応しかしないなら、標準の `ValueError` で十分です。

## まとめ

- `raise 例外("メッセージ")` で、自分で例外を発生させる
- **メッセージには実際の値を含める。** `"エラーです"` では調べようがない
- 関数の先頭で不正な値を弾く（**ガード節**）と、問題の発生源で止まる
- 「あってはならない状態」は `raise`、「見つからないのは普通」は `None` を返す
- **`else` は例外が起きなかったときだけ、`finally` は必ず**実行される
- `try` には失敗しうる処理だけを書き、成功後の処理は `else` へ
- 自作例外は **`class 名前(Exception): pass`** だけで作れる。名前は `〜Error`
- 自作する理由は「**呼び出し側で種類を区別できる**」こと
- **例外を握りつぶさない。** 記録を残す／`raise` で再送出する／`from e` で原因を残す
- `finally` に `return` を書かない

次は、プログラムの外にデータを保存するファイルの読み書きを扱います。`with` 文が、この記事の `finally` を書かずに済ませてくれる仕組みです。

手元では、第32回でリファクタリングした数当てゲームの `is_valid` を、`raise` を使う形に書き換えてみてください。**「弾く」から「知らせる」に変えると、関数の責任範囲がはっきりします。**

## 参考・関連

Python公式ドキュメント（例外を送出する・ユーザー定義例外）：

https://docs.python.org/ja/3/tutorial/errors.html#raising-exceptions

動画版（Python入門シリーズ 第34回「raise・自作例外・finally」）：

https://youtu.be/[第34回の動画ID]

前の回（第33回「例外処理 try / except」）：

https://youtu.be/[第33回の動画ID]

シリーズ再生リスト（Python入門 全50話）：

https://www.youtube.com/playlist?list=PLtlAG5kWrwM6D_veosgb_I6aqy1XZ-zP8
`````

---

## 4. 動画版との対応（内部メモ・記事には載せない）

| 動画の章 | 記事のH2 |
|---|---|
| raiseで例外を発生させる | raiseで例外を発生させる（H3「どの例外を使うか」） |
| 早めに弾くという考え方 | 早めに弾くという考え方 |
| elseとfinally | elseとfinally（H3で使いどころ） |
| 自作の例外クラスを作る | 自作の例外クラスを作る（H3「なぜ自作するのか」「情報を持たせる」） |
| 例外を握りつぶさない | 例外を握りつぶさない（H3で3つの対処） |
| まとめ | まとめ |

記事だけの追加要素：`raise ... from e` による原因の保持、「つまずきポイント」6件。`class` の使用は第40回より前になるため、本文で「定型なのでそのまま書けば動く」と断っている（「未確定の項目」にも記載）。

検証状況：本文中のコード・実行結果・エラーメッセージはすべて Python 3.14.2（macOS）で実行して得た出力を貼っている。再送出の例のトレースバックは、最終行のみを掲載している。
