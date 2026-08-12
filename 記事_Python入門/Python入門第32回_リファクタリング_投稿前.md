# Pythonのリファクタリング入門｜長いコードを関数に分ける手順と`if __name__`（投稿前）

作成日：2026-07-30
公開先：Zenn
記事タイプ：動画連動（Python入門シリーズ 第32回「【実践】関数に分けてリファクタリング」）
元素案：`Python入門_全50回_概要欄_投稿前.md` 第32回

## 未確定の項目（公開時に差し替え）

- `[第31回の動画ID]` / `[第32回の動画ID]`：本文末尾の動画URLと前の回のリンク
- `topics`：`["python", "beginner", "refactoring", "初心者"]` で仮置き。**投稿画面のサジェストで実在と表記を確認する**
- `published`：原稿段階は `false`。公開時に `true`
- スラッグ `python-refactoring-functions`：Zennリポジトリ内で重複していないか確認
- 実行例の答えは `random.seed()` を固定して再現。**読者の実行時は毎回変わる**旨を本文に明記済み

## 1. タイトル案

**推奨：** 案1（リファクタリングの検索と、単独で検索需要の大きい `if __name__` の両方を拾えるため）

| # | タイトル案 | 文字数 | 狙い |
|---|---|---|---|
| 1 | Pythonのリファクタリング入門｜長いコードを関数に分ける手順と`if __name__` | 44 | 検索狙い。2つのテーマを併記 |
| 2 | `if __name__ == "__main__":` は何のために書くのか | 33 | 単独検索を拾う。需要が大きい |
| 3 | どこで関数に区切るか｜Pythonで1つの関数は1つの仕事 | 29 | 判断基準に絞る |
| 4 | 動いているコードをきれいにする｜Pythonのリファクタリング実践 | 32 | 概念起点 |

## 2. メタ情報

- スラッグ：`python-refactoring-functions`（28字・半角英小文字とハイフンのみ）
- ディスクリプション（113字）：数当てゲームを題材に、長いPythonコードを関数へ分割する手順を解説します。どこで区切るかの判断基準、1関数1仕事の原則、動詞から始める命名、main()への集約、`if __name__ == "__main__":`の意味と、壊さずに進める確認方法を扱います。
- トピック：python / beginner / refactoring / 初心者（最大5個、上記の通り要確認）
- 想定読者：コードが長くなると手が付けられなくなる人。関数への分け方が分からない人
- 狙う検索語：`Python リファクタリング` / `Python 関数 分ける` / `if __name__ == "__main__"` / `Python main関数` / `Python 関数 命名`

---

## 3. 本文（Zenn）

以下をそのまま `articles/python-refactoring-functions.md` に貼る。

`````markdown
---
title: "Pythonのリファクタリング入門｜長いコードを関数に分ける手順と`if __name__`"
emoji: "🧹"
type: "tech"
topics: ["python", "beginner", "refactoring", "初心者"]
published: false
---

動くコードが書けるようになると、次に困るのは「長くなったコードが手に負えなくなる」ことです。60行を超えたあたりから、どこに何が書いてあるか分からなくなり、直すのが怖くなります。

**リファクタリング**は、動作を変えずにコードの構造を整えることです。機能追加でもバグ修正でもなく、**読みやすさと変更しやすさだけを改善します。**

この記事では、第15回で作った数当てゲームを題材に、実際に関数へ分割していきます。どこで区切るかの判断基準、命名のルール、そして `if __name__ == "__main__":` の意味まで扱います。

動画版（Python入門シリーズ 第32回）もあります。リンクは記事の最後に置いています。

## 前提

- この記事のコードは **Python 3.14.2** で実行結果を確認しています
- 関数・引数・型ヒント（第31回まで）が分かっている前提で進めます
- **実行例の答えは記事用に固定**しています。実際に動かすと毎回変わります

## 整理前のコードを眺める

第15回で完成した数当てゲームです。

```py:guess_before.py
import random

MAX_TRIES = 5

answer = random.randint(1, 100)
count = 0

print("1〜100の数字を当ててください。")
print(f"チャンスは{MAX_TRIES}回です。")

while count < MAX_TRIES:
    value = input(f"[{count + 1}/{MAX_TRIES}] 数字を入力：")

    if not value.isdigit():
        print("1〜100の半角数字を入力してください。")
        continue

    guess = int(value)

    if not 1 <= guess <= 100:
        print("1〜100の範囲で入力してください。")
        continue

    count += 1

    if guess == answer:
        print(f"正解です！ {count}回で当たりました。")
        break

    if guess < answer:
        print("もっと大きい数字です。")
    else:
        print("もっと小さい数字です。")
else:
    print(f"残念、時間切れです。答えは{answer}でした。")
```

動きます。**動くコードを直すのがリファクタリング**なので、まずこれが正しく動くことが前提です。

問題は次の点です。

1. **全部がひとかたまり**。「入力チェック」だけを他で使いたくても取り出せない
2. **`while` の中身が深い**。`continue` と `break` が混ざり、流れを追うのに集中力がいる
3. **テストできない**。「25を入力したら『もっと大きい』が出るか」を確認するには、毎回実行して手で入力するしかない
4. **数字が直接書かれている**。`1` と `100` が複数箇所に散っている

3つ目が特に重要です。**部品に分かれていないコードは、部品ごとの確認ができません。**

## どこで区切るか考える

判断の基準は**「日本語で1文にできるか」**です。

コードを上から読んで、やっていることを書き出します。

1. 答えを決める
2. ルールを説明する
3. 入力を受け取る
4. 入力が妥当か確かめる
5. 答えと比べる
6. ヒントを出す
7. 3〜6を繰り返す
8. 結果を伝える

**「〜する」で言い切れる単位が、そのまま関数の候補**です。逆に「入力を受け取って妥当か確かめて答えと比べる」のように「〜して〜して」と繋がるなら、まだ分けられます。

### 1つの関数は1つの仕事

これが原則です。判断に迷ったら、次を確認してください。

- **関数名に「と」や「して」が入る** → 分けられる（`input_and_check` は2つの仕事）
- **中身が20行を超える** → だいたい2つ以上のことをしている
- **説明に「まず〜、次に〜」が必要** → 分けられる

逆に、**分けすぎ**にも注意します。1行の関数が10個並ぶと、全体の流れが逆に見えなくなります。**「他の場所でも使うか」「単体で確認したいか」**が無いなら、無理に分ける必要はありません。

## 関数に切り出していく

上から順に、1つずつ切り出します。**1つ切り出すたびに実行して、動作が変わっていないことを確認します。**

### 定数を先に整理する

コードに直接書かれた数字（マジックナンバー）を、名前付きの定数にします。

```py:constants.py
MIN_NUMBER = 1
MAX_NUMBER = 100
MAX_TRIES = 5

print(f"{MIN_NUMBER}〜{MAX_NUMBER}の数字を当ててください。")
```

```
1〜100の数字を当ててください。
```

**範囲を変えたくなったときに、直すのが1か所**になります。第26回で扱ったとおり、変わらない値は大文字で書きます。

### 判定を切り出す

いちばん切り出しやすいのは、**入力と出力がはっきりしている部分**です。

```py:judge_function.py
def judge(guess: int, answer: int) -> str:
    """入力と答えを比較し、'correct' / 'low' / 'high' を返す。"""
    if guess == answer:
        return "correct"
    if guess < answer:
        return "low"
    return "high"


print(judge(5, 10))
print(judge(10, 10))
print(judge(15, 10))
```

```
low
correct
high
```

**この関数だけを、実行せずに確認できるようになりました。** 元のコードでは、毎回ゲームを起動して数字を入力する必要がありました。

判定の結果を `print` ではなく**文字列で返している**点が重要です。第25回で書いたとおり、「計算する関数」と「表示する関数」は分けます。

### 入力チェックを切り出す

```py:validate_function.py
MIN_NUMBER = 1
MAX_NUMBER = 100


def is_valid(value: str) -> bool:
    """入力文字列が1〜100の整数として妥当かを判定する。"""
    if not value.isdigit():
        return False
    return MIN_NUMBER <= int(value) <= MAX_NUMBER


print(is_valid("50"))
print(is_valid("abc"))
print(is_valid("200"))
print(is_valid("0"))
print(is_valid(""))
```

```
True
False
False
False
False
```

**5パターンを一度に確認できました。** 元のコードでこれを確かめるには、ゲームを5回起動する必要があります。

`is_` から始まる名前は、**真偽値を返す関数**の慣習です。`if is_valid(value):` と書いたときに、英語の文として読めます。

### 入力を受け取る部分を切り出す

```py:ask_function.py
MIN_NUMBER = 1
MAX_NUMBER = 100
MAX_TRIES = 5


def is_valid(value: str) -> bool:
    """入力文字列が1〜100の整数として妥当かを判定する。"""
    if not value.isdigit():
        return False
    return MIN_NUMBER <= int(value) <= MAX_NUMBER


def ask_number(attempt: int) -> int:
    """妥当な数字が入力されるまで聞き直し、整数として返す。"""
    while True:
        value = input(f"[{attempt}/{MAX_TRIES}] 数字を入力：")
        if is_valid(value):
            return int(value)
        print(f"{MIN_NUMBER}〜{MAX_NUMBER}の半角数字を入力してください。")
```

この関数は「**妥当な数字を必ず返す**」ことを保証します。呼び出す側は、返ってきた値が正しいことを前提にできます。

元のコードにあった `continue` が消えました。**「不正なら聞き直す」という仕事が、この関数の中に閉じ込められた**からです。

第11回の `while True` と、第25回の「`return` で関数を抜ける」を組み合わせた形です。

## 関数名を整える

命名のルールは3つです。

1. **動詞から始める**：`generate_answer`、`ask_number`、`show_hint`
2. **真偽値を返すなら `is_` / `has_` から**：`is_valid`、`has_permission`
3. **具体的に**：`check` より `is_valid`、`get_data` より `load_sales_records`

避けたい名前の例です。

| 悪い例 | 何が問題か | 良い例 |
|---|---|---|
| `func1` | 何をするか分からない | `judge` |
| `check` | 何を確認して、何を返すのか不明 | `is_valid` |
| `input_and_judge` | **2つの仕事をしている**（分けるべき） | `ask_number` / `judge` |
| `process` | 何でも当てはまる | `calc_total` |
| `data` | 動詞がない（関数名は動作） | `load_data` |

**名前が付けにくい関数は、たいてい仕事が2つ以上あります。** 命名で悩んだら、分割を検討する合図です。

## main関数にまとめる

切り出した部品を組み立てる関数を作ります。

```py:play_function.py
def play() -> None:
    """ゲームを1回分進行する。"""
    answer = generate_answer()

    print(f"{MIN_NUMBER}〜{MAX_NUMBER}の数字を当ててください。")
    print(f"チャンスは{MAX_TRIES}回です。")

    for attempt in range(1, MAX_TRIES + 1):
        guess = ask_number(attempt)
        result = judge(guess, answer)

        if result == "correct":
            print(f"正解です！ {attempt}回で当たりました。")
            return

        show_hint(result)

    print(f"残念、時間切れです。答えは{answer}でした。")
```

**この関数を読むだけで、ゲームの流れが分かります。** 細かい処理は各関数の中にあり、`play()` は組み立てに徹しています。

変わった点が2つあります。

- `while count < MAX_TRIES` が **`for attempt in range(...)` になった**。回数が決まっているので `for` が適切です（第12回）。入力チェックが `ask_number` に移り、「不正入力で回数を消費しない」制御が不要になったためです
- `break` と `while〜else` が消え、**`return` で抜ける**形になった。関数だからできることです（第14回で触れた「多重ループから抜けたくなったら関数にする」と同じ考え方）

## 全体のコード

```py:guess_refactored.py
import random

MIN_NUMBER = 1
MAX_NUMBER = 100
MAX_TRIES = 5


def generate_answer() -> int:
    """1〜100の答えをランダムに決めて返す。"""
    return random.randint(MIN_NUMBER, MAX_NUMBER)


def is_valid(value: str) -> bool:
    """入力文字列が1〜100の整数として妥当かを判定する。"""
    if not value.isdigit():
        return False
    return MIN_NUMBER <= int(value) <= MAX_NUMBER


def ask_number(attempt: int) -> int:
    """妥当な数字が入力されるまで聞き直し、整数として返す。"""
    while True:
        value = input(f"[{attempt}/{MAX_TRIES}] 数字を入力：")
        if is_valid(value):
            return int(value)
        print(f"{MIN_NUMBER}〜{MAX_NUMBER}の半角数字を入力してください。")


def judge(guess: int, answer: int) -> str:
    """入力と答えを比較し、'correct' / 'low' / 'high' を返す。"""
    if guess == answer:
        return "correct"
    if guess < answer:
        return "low"
    return "high"


def show_hint(result: str) -> None:
    """判定結果に応じたヒントを表示する。"""
    if result == "low":
        print("もっと大きい数字です。")
    else:
        print("もっと小さい数字です。")


def play() -> None:
    """ゲームを1回分進行する。"""
    answer = generate_answer()

    print(f"{MIN_NUMBER}〜{MAX_NUMBER}の数字を当ててください。")
    print(f"チャンスは{MAX_TRIES}回です。")

    for attempt in range(1, MAX_TRIES + 1):
        guess = ask_number(attempt)
        result = judge(guess, answer)

        if result == "correct":
            print(f"正解です！ {attempt}回で当たりました。")
            return

        show_hint(result)

    print(f"残念、時間切れです。答えは{answer}でした。")


def main() -> None:
    play()


if __name__ == "__main__":
    main()
```

実行結果です。

```
1〜100の数字を当ててください。
チャンスは5回です。
[1/5] 数字を入力：abc
1〜100の半角数字を入力してください。
[1/5] 数字を入力：200
1〜100の半角数字を入力してください。
[1/5] 数字を入力：25
もっと大きい数字です。
[2/5] 数字を入力：75
もっと小さい数字です。
[3/5] 数字を入力：50
正解です！ 3回で当たりました。
```

**動作は元と同じ**です。これがリファクタリングの成功条件です。

行数は増えました。しかし、**読む単位が小さくなり、部品ごとに確認できるようになっています。** リファクタリングは短くすることではなく、**扱いやすくすること**です。

## `if __name__ == "__main__":` とは

最後の2行の意味です。

`__name__` は、Pythonが自動で用意する変数です。中身は**そのファイルがどう動かされたか**で変わります。

```py:mymod.py
print("モジュールが読み込まれた")


def hello():
    print("こんにちは")


print(f"__name__ = {__name__}")

if __name__ == "__main__":
    print("直接実行された")
```

直接実行した場合です。

```
モジュールが読み込まれた
__name__ = __main__
直接実行された
```

別のファイルから `import` した場合です。

```py:use_mymod.py
import mymod
```

```
モジュールが読み込まれた
__name__ = mymod
```

**`直接実行された` が出ていません。**

- 直接実行 → `__name__` は `"__main__"`
- `import` された → `__name__` はモジュール名（ファイル名）

つまり `if __name__ == "__main__":` は、**「このファイルが直接実行されたときだけ動かす」**という意味です。

### なぜ必要なのか

第38回で扱いますが、Pythonでは他のファイルの関数を `import` して使えます。そのとき、**`import` した瞬間にファイル全体が実行されます。**

もしこの `if` が無いと、`judge` 関数だけ使いたくて `import` したのに、**ゲームが起動してしまいます。**

```py:import_problem.py
import mymod

mymod.hello()
```

```
モジュールが読み込まれた
__name__ = mymod
こんにちは
```

`hello()` を呼びたいだけなのに、上の2行が勝手に実行されました。`if __name__ == "__main__":` の中に入れておけば、これを防げます。

**「実行するときだけやること」と「読み込まれたときもやること」を分ける仕切り**、と理解してください。

### main()を分ける理由

`if __name__ == "__main__":` の中に処理を全部書くこともできますが、`main()` にまとめるのが一般的です。

- **中身に名前が付く**。`main()` を見れば入口が分かる
- **後から引数を渡せる**（コマンドライン引数など）
- **テストから呼べる**

書き方は定型なので、**このまま覚えて構いません。**

## 壊さずに進める方法

リファクタリング中に動かなくなるのが、いちばん困ります。次を守ってください。

### 1. 動く状態から始める

**バグがある状態でリファクタリングしない。** 「整理しながら直す」と、どちらの作業で壊れたか分からなくなります。先にバグを直し、動くことを確認してから整理します。

### 2. 1つ切り出すたびに実行する

10個まとめて切り出してから実行すると、動かなくなったときに原因が特定できません。**1つ切り出す → 実行 → 確認**を繰り返します。

### 3. 元のコードを残しておく

ファイルをコピーして `guess_before.py` として残すか、Gitでコミットしてから始めます。**戻せる状態を作ってから触る**のが鉄則です。

### 4. 出力を比較する

切り出した関数だけを確認できるようになったら、期待値と比べます。

```py:verify.py
def judge(guess: int, answer: int) -> str:
    if guess == answer:
        return "correct"
    if guess < answer:
        return "low"
    return "high"


print(judge(5, 10) == "low")
print(judge(10, 10) == "correct")
print(judge(15, 10) == "high")
```

```
True
True
True
```

これは簡易的な確認ですが、考え方は自動テストと同じです。本格的なテストの書き方はこのシリーズの範囲を超えますが、**「期待値と比べる」という発想はここから始まります。** 関数に分けたからこそ書ける確認である、という点が重要です。

## つまずきポイント

### 関数に分けたら動かなくなった

**変数がグローバルからローカルに変わった**ことが原因のことが多いです（第28回）。

```py:scope_break.py
answer = 50


def judge(guess):
    return guess == answer


print(judge(50))
```

```
True
```

これは動きますが、**関数が外の `answer` に依存しています。** 一見便利ですが、`answer` の名前を変えたり、別の場所で使ったりすると壊れます。

```py:scope_fix.py
def judge(guess, answer):
    return guess == answer


print(judge(50, 50))
```

```
True
```

**必要な値は引数で受け取る**のが原則です。関数を切り出すときは、「この関数が外の何に依存しているか」を確認してください。

### 関数に分けすぎて流れが見えない

```py:too_many_functions.py
def get_min():
    return 1


def get_max():
    return 100


print(get_min(), get_max())
```

```
1 100
```

定数を返すだけの関数は不要です。**`MIN_NUMBER = 1` で十分**です。

「他で使うか」「単体で確認したいか」「名前を付けると読みやすくなるか」——どれも当てはまらないなら、分けなくて構いません。

### 名前が付けられない

`process_data`、`do_something`、`handle` のような名前しか思いつかないときは、**その関数が複数の仕事をしています。** 分割してから名前を付け直してください。

### 動作が変わってしまった

リファクタリングで動作を変えてはいけません。**変えたくなったら、それは別の作業**です。

1. まずリファクタリングだけを完了させ、動作が同じことを確認する
2. そのあとで機能追加やバグ修正を行う

同時にやると、動かなくなったときに原因が分かりません。

### `if __name__ == "__main__":` を書いたら何も動かなくなった

```py:indent_mistake.py
def main():
    print("実行")


if __name__ == "__main__":
    main()
```

```
実行
```

これは動きます。動かない場合は、**`main()` の呼び出しを書き忘れている**か、`if` の中が空になっています。

また、`__name__` のアンダースコアは**前後に2つずつ**です。`_name_` や `__name_` では動きません。

### 元のコードを消してしまった

戻せなくなります。**Gitでコミットしてから始める**か、ファイルをコピーしておいてください。リファクタリングは「戻せる」ことが前提の作業です。

## まとめ

- リファクタリングは**動作を変えずに構造を整える**こと。機能追加とは分ける
- 区切る基準は「**日本語で1文にできるか**」。**1つの関数は1つの仕事**
- 名前に「と」「して」が入る、20行を超える、説明に「まず〜次に〜」が必要——なら分割の合図
- 関数名は**動詞から**。真偽値を返すなら `is_` / `has_` から
- **計算する関数と表示する関数を分ける**。判定結果は `print` せず `return` する
- 組み立て役の `main()` を作ると、全体の流れが1画面で読める
- `if __name__ == "__main__":` は「**直接実行されたときだけ動かす**」という仕切り
- **1つ切り出すたびに実行して確認する。** 元のコードは残しておく
- 分けすぎにも注意。定数を返すだけの関数は不要

次からはエラーとファイルの扱いに入り、まずは例外処理（`try` / `except`）を扱います。これを覚えると、この記事の `is_valid` を `try` で書き直せるようになり、小数やマイナスにも対応できます。

手元では、第24回の売上集計コードを関数に分けてみてください。「商品別に集計する」「ランキングを作る」「表形式で出力する」——**それぞれが1文で言えるので、そのまま関数になります。**

## 参考・関連

Python公式ドキュメント（トップレベルスクリプト環境）：

https://docs.python.org/ja/3/library/__main__.html

動画版（Python入門シリーズ 第32回「【実践】関数に分けてリファクタリング」）：

https://youtu.be/[第32回の動画ID]

前の回（第31回「docstringと型ヒント」）：

https://youtu.be/[第31回の動画ID]

シリーズ再生リスト（Python入門 全50話）：

https://www.youtube.com/playlist?list=PLtlAG5kWrwM6D_veosgb_I6aqy1XZ-zP8
`````

---

## 4. 動画版との対応（内部メモ・記事には載せない）

| 動画の章 | 記事のH2 |
|---|---|
| 整理前のコードを眺める | 整理前のコードを眺める |
| どこで区切るか考える | どこで区切るか考える（H3「1つの関数は1つの仕事」） |
| 関数に切り出していく | 関数に切り出していく（H3で定数・判定・入力チェック・入力受け取り） |
| 関数名を整える | 関数名を整える（悪い例の表） |
| main関数にまとめる | main関数にまとめる ＋ 全体のコード |
| `if __name__ == "__main__":` とは | `if __name__ == "__main__":` とは（H3で理由と `main()` を分ける意味） |
| まとめ | 壊さずに進める方法 ＋ まとめ |

記事だけの追加要素：「壊さずに進める方法」（4項目。動画では収録中の実演で自然に伝わる部分を、記事では明文化）と「つまずきポイント」6件。

検証状況：本文中のコード・実行結果はすべて Python 3.14.2（macOS）で実行して得た出力を貼っている。対話部分は標準入力に値を流し込んで実行し、乱数は `random.seed()` を固定して再現している。`__name__` の挙動は、実際に直接実行と `import` の両方を行って確認済み。
