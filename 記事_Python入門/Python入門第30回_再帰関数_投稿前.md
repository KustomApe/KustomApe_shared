# Pythonの再帰関数｜終了条件がないとRecursionErrorになる（投稿前）

作成日：2026-07-30
公開先：Zenn
記事タイプ：動画連動（Python入門シリーズ 第30回「再帰関数」）
元素案：`Python入門_全50回_概要欄_投稿前.md` 第30回

## 未確定の項目（公開時に差し替え）

- `[第29回の動画ID]` / `[第30回の動画ID]`：本文末尾の動画URLと前の回のリンク
- `topics`：`["python", "beginner", "algorithm", "初心者"]` で仮置き。**投稿画面のサジェストで実在と表記を確認する**
- `published`：原稿段階は `false`。公開時に `true`
- スラッグ `python-recursion`：Zennリポジトリ内で重複していないか確認
- 実行時間の実測値（`fib(30)` 約0.103秒 / `lru_cache` 版 約0.000014秒）は執筆環境での1回の計測。**環境で変わる旨を本文に明記済み**

## 1. タイトル案

**推奨：** 案1（「Python 再帰」の検索を拾いつつ、最も多いエラーを提示できるため）

| # | タイトル案 | 文字数 | 狙い |
|---|---|---|---|
| 1 | Pythonの再帰関数｜終了条件がないとRecursionErrorになる | 32 | 検索狙い＋核心 |
| 2 | 再帰の呼び出しを1ステップずつ表示して理解する｜Python | 29 | 理解の方法から入る |
| 3 | フィボナッチの再帰が遅い理由｜lru_cacheで速くする | 29 | 性能起点 |
| 4 | 再帰とループ、どちらを使うか｜Pythonでの判断基準 | 26 | 使い分け起点 |

## 2. メタ情報

- スラッグ：`python-recursion`（16字・半角英小文字とハイフンのみ）
- ディスクリプション（111字）：Pythonの再帰関数を、呼び出しの流れを表示しながら理解します。終了条件の重要性、階乗とフィボナッチの実装、RecursionErrorの原因と対処、lru_cacheによる高速化、再帰とループの使い分けまでを実行結果つきで扱います。
- トピック：python / beginner / algorithm / 初心者（最大5個、上記の通り要確認）
- 想定読者：再帰の仕組みが理解できない人。アルゴリズムの学習を始めたい人
- 狙う検索語：`Python 再帰` / `Python 再帰関数` / `RecursionError` / `Python 階乗` / `Python フィボナッチ`

---

## 3. 本文（Zenn）

以下をそのまま `articles/python-recursion.md` に貼る。

`````markdown
---
title: "Pythonの再帰関数｜終了条件がないとRecursionErrorになる"
emoji: "🌀"
type: "tech"
topics: ["python", "beginner", "algorithm", "初心者"]
published: false
---

関数の中から、その関数自身を呼び出す——これが再帰です。最初に見たときは「無限に続くのでは」と感じますが、**止まる条件さえあれば、ちゃんと終わります。**

再帰が向いているのは、「同じ形の小さい問題」に分解できるものです。階乗、フォルダの探索、入れ子になった辞書の走査などが該当します。

この記事では、再帰の呼び出しが**どう積み重なって、どう戻ってくるか**を実際に表示しながら追いかけます。そのうえで、`RecursionError` の原因、フィボナッチが遅い理由と対処、ループとの使い分けまで扱います。

動画版（Python入門シリーズ 第30回）もあります。リンクは記事の最後に置いています。

## 前提

- この記事のコードは **Python 3.14.2** で実行結果を確認しています
- Python 3.8以降であれば同じように動きます
- 関数（第29回まで）が分かっている前提で進めます

## 再帰とは何か

いちばん小さな例です。

```py:countdown.py
def countdown(n):
    if n == 0:
        print("発射")
        return
    print(n)
    countdown(n - 1)


countdown(3)
```

```
3
2
1
発射
```

`countdown` の中で `countdown` を呼んでいます。**呼ぶたびに `n` が1ずつ減り、0になったところで止まります。**

構造は必ず2つの部分に分かれます。

```
def 関数(引数):
    if 終了条件:
        return 答え          ← ベースケース（これ以上分解しない）
    return 関数(小さくした引数)  ← 再帰ケース（自分を呼ぶ）
```

- **ベースケース**：これ以上分解せず、答えを直接返す
- **再帰ケース**：問題を小さくして、自分自身に任せる

「小さくして自分に任せる」を繰り返し、最後にベースケースで止まる——これが再帰の骨格です。

## 終了条件の重要性

ベースケースを書かないとどうなるか。

```py
def countdown(n):
    print(n)
    countdown(n - 1)


countdown(3)
```

```
3
2
1
0
-1
...
RecursionError: maximum recursion depth exceeded
```

止まりません。**第11回の無限ループの、再帰版**です。

Pythonには呼び出しの深さに上限があり、既定では1000程度です。

```py:recursion_limit.py
import sys

print(sys.getrecursionlimit())
```

```
1000
```

上限に達すると `RecursionError` になります。**無限に続くよりはマシ**な設計で、プログラムが固まる代わりにエラーで止まってくれます。

再帰を書いたら、必ず次の2つを確認してください。

1. **ベースケースがあるか**
2. **再帰呼び出しのたびに、ベースケースに近づいているか**

`countdown(n - 1)` は `n` が減るので近づきます。`countdown(n)` と書いてしまうと、条件は書いてあっても永遠に到達しません。

## 階乗を再帰で書く

階乗（`5!` = 5×4×3×2×1）は、再帰の定番です。

数学的な定義がそのまま再帰の形をしています。

```
n! = n × (n-1)!
1! = 1
```

コードにします。

```py:factorial.py
def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)


print(factorial(5))
print(factorial(1))
print(factorial(0))
```

```
120
1
1
```

**定義とコードがほぼ同じ形**です。これが再帰の読みやすさです。

ループで書くとこうなります。

```py:factorial_loop.py
def factorial_loop(n):
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


print(factorial_loop(5))
```

```
120
```

こちらは「1から順にかけていく」という手順を書いています。**再帰は定義を、ループは手順を書く**——同じ結果でも、表現しているものが違います。

## 呼び出しの流れを追う

再帰が分かりにくいのは、**呼び出しが積み重なってから戻ってくる**からです。実際に表示してみます。

```py:factorial_trace.py
def factorial_trace(n, depth=0):
    indent = "  " * depth
    print(f"{indent}factorial({n}) 呼び出し")

    if n <= 1:
        print(f"{indent}→ 1 を返す")
        return 1

    result = n * factorial_trace(n - 1, depth + 1)
    print(f"{indent}→ {result} を返す")
    return result


factorial_trace(3)
```

```
factorial(3) 呼び出し
  factorial(2) 呼び出し
    factorial(1) 呼び出し
    → 1 を返す
  → 2 を返す
→ 6 を返す
```

流れを読み取ります。

1. `factorial(3)` が呼ばれ、`3 * factorial(2)` を計算しようとして**待つ**
2. `factorial(2)` が呼ばれ、`2 * factorial(1)` を計算しようとして**待つ**
3. `factorial(1)` がベースケースに当たり、`1` を返す
4. `factorial(2)` が `2 * 1 = 2` を返す
5. `factorial(3)` が `3 * 2 = 6` を返す

**行きは深く潜り、帰りに計算される**という形です。表示のインデントが、その深さを表しています。

再帰が理解しにくいときは、**この `depth` 付きの表示を自分で書いてみる**のが最も効きます。頭の中で追うより確実です。

## フィボナッチ数列

もう1つの定番です。「前の2つを足す」という定義をそのまま書けます。

```py:fibonacci.py
def fib(n):
    if n <= 1:
        return n
    return fib(n - 1) + fib(n - 2)


print([fib(i) for i in range(10)])
```

```
[0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
```

ベースケースが `n <= 1` で、`0` と `1` をそのまま返します。

### この書き方は遅い

```py:fib_slow.py
import time

def fib(n):
    if n <= 1:
        return n
    return fib(n - 1) + fib(n - 2)


start = time.perf_counter()
fib(30)
print(f"fib(30): {time.perf_counter() - start:.3f}秒")
```

```
fib(30): 0.103秒
```

`fib(35)` にすると数秒かかります。`fib(40)` は分単位です。

原因は**同じ計算を何度もやり直している**ことです。`fib(5)` を計算するとき、`fib(3)` は2回、`fib(2)` は3回計算されます。`n` が大きくなるほど、この重複が爆発的に増えます。

### lru_cacheで結果を覚えさせる

標準ライブラリで、1行で解決できます。

```py:fib_fast.py
import time
from functools import lru_cache


@lru_cache
def fib_fast(n):
    if n <= 1:
        return n
    return fib_fast(n - 1) + fib_fast(n - 2)


start = time.perf_counter()
fib_fast(30)
print(f"fib_fast(30): {time.perf_counter() - start:.6f}秒")

print(fib_fast(100))
```

```
fib_fast(30): 0.000014秒
354224848179261915075
```

**桁違いに速くなりました**（数値は環境と実行のたびに変わります）。`fib(100)` も一瞬です。

`@lru_cache` は、**一度計算した引数と結果を覚えておき、同じ引数で呼ばれたらそれを返す**仕組みです。`@` から始まる記法はデコレータと呼ばれ、関数に機能を追加します。

:::message
`@lru_cache` が使えるのは、**同じ引数なら必ず同じ結果を返す関数**だけです。ファイルを読む、現在時刻を使う、といった関数には使えません（前回の結果が返ってしまいます）。
:::

## 再帰が本当に向いている場面

階乗もフィボナッチも、実はループのほうが速くて安全です。再帰が本領を発揮するのは、**入れ子の構造を扱うとき**です。

```py:walk_dict.py
data = {"a": 1, "b": {"c": 2, "d": {"e": 3}}}


def walk(d, depth=0):
    for key, value in d.items():
        print("  " * depth + str(key))
        if isinstance(value, dict):
            walk(value, depth + 1)


walk(data)
```

```
a
b
  c
  d
    e
```

**何階層あるか分からない**構造を、ループで書くのは大変です。再帰なら「辞書が出てきたら、また同じ処理をする」と書くだけで済みます。

`isinstance(value, dict)` は「`value` が辞書かどうか」を判定します（第43回で扱う `isinstance` です）。

入れ子のリストの合計も同じ形です。

```py:nested_sum.py
def total_sum(items):
    total = 0
    for item in items:
        if isinstance(item, list):
            total += total_sum(item)
        else:
            total += item
    return total


print(total_sum([1, [2, [3, 4]], 5]))
```

```
15
```

実務では、**フォルダの中のフォルダを辿る**、**JSONの入れ子を処理する**といった場面で使います。

## 再帰とループ、どちらを選ぶか

| 状況 | 選ぶもの |
|---|---|
| 決まった回数の繰り返し | **ループ** |
| リストや辞書を順に処理する | **ループ** |
| 入れ子・階層構造（深さが不明） | **再帰** |
| 木構造の探索、フォルダの走査 | **再帰** |
| 数学的な定義がそのまま再帰の形 | 再帰でもよいが、**速度が必要ならループ** |

**迷ったらループ**です。Pythonの再帰には深さ制限があり、末尾再帰の最適化も行われないため、深い再帰には向きません。

再帰を選ぶのは、**ループで書くと明らかに複雑になるとき**だけで十分です。

## つまずきポイント

### RecursionError: maximum recursion depth exceeded

原因は2つです。

1. **ベースケースが無い、または到達しない**

```py
def f(n):
    return f(n + 1)


f(0)
```

```
RecursionError: maximum recursion depth exceeded
```

`n` が増え続けるので、どんな終了条件も満たしません。

2. **本当に深い再帰が必要**

その場合は、上限を上げるより**ループに書き換える**ほうが確実です。上限を上げると、Pythonのプロセス自体がクラッシュすることがあります。

```py:limit_change.py
import sys

print(sys.getrecursionlimit())
```

```
1000
```

`sys.setrecursionlimit()` で変更できますが、**入門段階では触らないでください。**

### returnを書き忘れる

```py
def factorial(n):
    if n <= 1:
        return 1
    n * factorial(n - 1)


print(factorial(3))
```

```
TypeError: unsupported operand type(s) for *: 'int' and 'NoneType'
```

再帰ケースに `return` が無いので、`factorial(2)` が `None` を返し、`3 * None` で落ちています。第25回のとおり、`return` の無い関数は `None` を返します。**`NoneType` が出てきたら `return` の書き忘れを疑ってください。**

ベースケース側で書き忘れると、症状が変わります。

```py
def factorial(n):
    if n <= 1:
        1
    return n * factorial(n - 1)


print(factorial(3))
```

```
RecursionError: maximum recursion depth exceeded
```

`n` が1以下になっても止まらず、そのまま負の方向へ呼び続けるためです。**`return` の位置1つで、`TypeError` にも `RecursionError` にもなります。**

### 再帰呼び出しの結果を使い忘れる

```py:ignore_result.py
def countup(n):
    if n > 3:
        return
    print(n)
    countup(n + 1)


countup(1)
```

```
1
2
3
```

これは表示が目的なので問題ありません。しかし値を返す再帰では、**戻り値を使わないと結果が消えます。**

```py:ignore_return_bug.py
def total(items):
    result = 0
    for item in items:
        if isinstance(item, list):
            total(item)
        else:
            result += item
    return result


print(total([1, [2, 3], 4]))
```

```
5
```

`[2, 3]` の合計が捨てられ、`1 + 4 = 5` になっています。`result += total(item)` と書く必要があります。

### 引数を小さくしていない

```py
def f(n):
    if n == 0:
        return 0
    return f(n)
```

終了条件は書いてありますが、`f(n)` と同じ値で呼んでいるので永遠に到達しません。**呼び出しのたびに引数が変化しているか**を確認してください。

### デフォルト引数にリストを使う

```py:recursion_default_trap.py
def collect(n, result=[]):
    if n == 0:
        return result
    result.append(n)
    return collect(n - 1, result)


print(collect(3))
print(collect(3))
```

```
[3, 2, 1]
[3, 2, 1, 3, 2, 1]
```

第26回で扱った罠です。**再帰では引数を持ち回すことが多いので、特に踏みやすくなります。** `None` を使ってください。

```py:recursion_default_fix.py
def collect(n, result=None):
    if result is None:
        result = []
    if n == 0:
        return result
    result.append(n)
    return collect(n - 1, result)


print(collect(3))
print(collect(3))
```

```
[3, 2, 1]
[3, 2, 1]
```

### 再帰の途中経過が見えない

`print()` で追うときは、**深さを引数で持ち回してインデントを付ける**と一気に読みやすくなります。この記事の `factorial_trace` がその形です。

より本格的に追いたい場合は、第49回で扱う `pdb` を使います。

## まとめ

- 再帰は**ベースケース**（止まる条件）と**再帰ケース**（自分を呼ぶ）の2つで構成される
- ベースケースが無い、または近づかないと `RecursionError`。**上限は既定で1000程度**
- 階乗のように**定義がそのまま再帰の形**になるものは、コードが読みやすくなる
- 呼び出しは**行きに積み上がり、帰りに計算される**。`depth` 付きの表示で追うと理解が早い
- 素朴なフィボナッチは同じ計算を繰り返して遅い。**`@lru_cache` で劇的に速くなる**
- 再帰が本当に向くのは、**深さが分からない入れ子構造**（辞書・フォルダ・木構造）
- **迷ったらループ。** Pythonの再帰には深さ制限がある
- `return` の書き忘れと、デフォルト引数のリストに注意する

次は、コードを読みやすくするdocstringと型ヒントを扱います。手元では、`factorial_trace` を自分で書いて、**呼び出しが積み上がって戻ってくる様子を目で見てください。** 再帰は「分かった瞬間」がはっきりある題材です。

## 参考・関連

Python公式ドキュメント（functools.lru_cache）：

https://docs.python.org/ja/3/library/functools.html#functools.lru_cache

動画版（Python入門シリーズ 第30回「再帰関数」）：

https://youtu.be/[第30回の動画ID]

前の回（第29回「lambdaとsorted・map・filter」）：

https://youtu.be/[第29回の動画ID]

シリーズ再生リスト（Python入門 全50話）：

https://www.youtube.com/playlist?list=PLtlAG5kWrwM6D_veosgb_I6aqy1XZ-zP8
`````

---

## 4. 動画版との対応（内部メモ・記事には載せない）

| 動画の章 | 記事のH2 |
|---|---|
| 再帰とは何か | 再帰とは何か |
| 終了条件の重要性 | 終了条件の重要性 |
| 階乗を再帰で書く | 階乗を再帰で書く |
| 呼び出しの流れを追う | 呼び出しの流れを追う |
| フィボナッチ数列 | フィボナッチ数列（H3で遅い理由と `lru_cache`） |
| RecursionErrorと限界 | つまずきポイントの1件目に統合 |
| ループとの使い分け | 再帰とループ、どちらを選ぶか |
| まとめ | 再帰が本当に向いている場面 ＋ まとめ |

記事だけの追加要素：「再帰が本当に向いている場面」（入れ子の辞書・リスト。動画では時間の都合で軽く触れる想定だが、記事では実務との接続として厚く扱う）と「つまずきポイント」6件。

検証状況：本文中のコード・実行結果・エラーメッセージはすべて Python 3.14.2（macOS）で実行して得た出力を貼っている。**実行時間は執筆環境での1回の計測**であり、その旨を本文に明記している。`RecursionError` の出力は途中経過を省略して掲載している。
