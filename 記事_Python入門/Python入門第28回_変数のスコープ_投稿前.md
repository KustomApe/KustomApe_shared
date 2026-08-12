# Pythonの変数スコープ｜UnboundLocalErrorとglobalを使わない書き方（投稿前）

作成日：2026-07-30
公開先：Zenn
記事タイプ：動画連動（Python入門シリーズ 第28回「変数のスコープ」）
元素案：`Python入門_全50回_概要欄_投稿前.md` 第28回

## 未確定の項目（公開時に差し替え）

- `[第27回の動画ID]` / `[第28回の動画ID]`：本文末尾の動画URLと前の回のリンク
- `topics`：`["python", "beginner", "初心者"]` で仮置き。**投稿画面のサジェストで実在と表記を確認する**
- `published`：原稿段階は `false`。公開時に `true`
- スラッグ `python-variable-scope`：Zennリポジトリ内で重複していないか確認

## 1. タイトル案

**推奨：** 案1（`UnboundLocalError` はこの回で最も検索される語で、`global` を使わない書き方まで示せるため）

| # | タイトル案 | 文字数 | 狙い |
|---|---|---|---|
| 1 | Pythonの変数スコープ｜UnboundLocalErrorとglobalを使わない書き方 | 41 | 検索狙い＋実践的な結論 |
| 2 | 関数の中で変数を変えたのに反映されない｜Pythonのスコープ | 31 | 症状起点 |
| 3 | 読めるのに書けない｜Pythonの関数と外側の変数の関係 | 27 | 核心のルールに絞る |
| 4 | globalを使うべきでない理由｜Pythonで安全に値を受け渡す | 30 | 設計起点 |

## 2. メタ情報

- スラッグ：`python-variable-scope`（21字・半角英小文字とハイフンのみ）
- ディスクリプション（113字）：Pythonの変数スコープを実行結果つきで解説します。ローカル変数とグローバル変数の違い、関数の中から外の変数は読めるが書けないというルール、UnboundLocalErrorの原因、global宣言を使わない書き方、リストを渡したときの挙動を扱います。
- トピック：python / beginner / 初心者（最大5個、上記の通り要確認）
- 想定読者：関数の中で変数を変えたのに反映されず困った人。`NameError` の原因が分からなかった人
- 狙う検索語：`Python スコープ` / `UnboundLocalError` / `Python global` / `Python 関数 変数 反映されない` / `Python ローカル変数`

---

## 3. 本文（Zenn）

以下をそのまま `articles/python-variable-scope.md` に貼る。

`````markdown
---
title: "Pythonの変数スコープ｜UnboundLocalErrorとglobalを使わない書き方"
emoji: "🔒"
type: "tech"
topics: ["python", "beginner", "初心者"]
published: false
---

関数の中でカウンタを1増やしたのに、外で見たら0のまま。あるいは `UnboundLocalError` という見慣れないエラーで止まる——関数を書き始めると、必ずここに当たります。

原因は、変数に**有効範囲（スコープ）**があることです。関数の中で作った変数は外から見えず、外の変数は**読めるけれど書き換えられません。** この非対称なルールが、混乱の元になっています。

この記事では、スコープのルールを実行結果で確認し、`global` を使わずに値をやり取りする書き方まで扱います。第18回で見た「リストを渡すと中が変わる」問題も、ここで整理します。

動画版（Python入門シリーズ 第28回）もあります。リンクは記事の最後に置いています。

## 前提

- この記事のコードは **Python 3.14.2** で実行結果を確認しています
- `UnboundLocalError` のメッセージ文面は Python 3.11 前後で変わっています。3.14.2 の出力を掲載しています
- 関数と引数（第27回まで）、リストの参照（第18回）が分かっている前提で進めます

## 関数の中の変数は外から見えない

```py:local_var.py
def calc():
    result = 100
    print(result)


calc()
print(result)
```

```
100
NameError: name 'result' is not defined
```

関数の中で作った `result` は、**関数を抜けると消えます。** これを**ローカル変数**と呼びます。

一見不便ですが、これは安全のための仕組みです。関数ごとに変数が独立しているので、**別の関数で同じ名前を使っても衝突しません。**

```py:local_independent.py
def func_a():
    value = "Aの値"
    print(value)


def func_b():
    value = "Bの値"
    print(value)


func_a()
func_b()
```

```
Aの値
Bの値
```

もしすべての変数が共有されていたら、関数を1つ追加するたびに「この名前は他で使っていないか」を確認する必要があります。**ローカル変数のおかげで、関数の中身を独立して考えられます。**

外で使いたい値は、第25回のとおり `return` します。

```py:return_value.py
def calc():
    result = 100
    return result


value = calc()
print(value)
```

```
100
```

## 外の変数を読むことはできる

関数の外で定義された変数を**グローバル変数**と呼びます。関数の中から**読むことはできます。**

```py:global_read.py
tax_rate = 0.1


def show_rate():
    print(tax_rate)


show_rate()
```

```
0.1
```

関数の中に `tax_rate` が無いので、Pythonは外を探しに行きます。

探す順番は決まっていて、**内側から外側へ**です。

1. 関数の中（ローカル）
2. 外側の関数の中（囲っている関数がある場合）
3. モジュールの全体（グローバル）
4. 組み込み（`print` や `len` など）

この順番は頭文字を取って **LEGB** と呼ばれます。「近いところから探す」と覚えておけば十分です。

## 書き換えようとするとどうなるか

読めるなら書けそうに見えますが、**できません。**

```py
count = 0


def increment():
    count = count + 1


increment()
```

```
UnboundLocalError: cannot access local variable 'count' where it is not associated with a value
```

「ローカル変数 `count` に、値が入る前にアクセスした」という意味です。

### なぜこうなるのか

**関数の中で1度でも代入している変数は、その関数のローカル変数として扱われます。** 実行前に、関数全体を見て判断されます。

`count = count + 1` には代入があるので、`count` はローカル変数だと決まります。すると右側の `count` も**ローカルの `count`** を指すことになりますが、その時点ではまだ値が入っていません。だからエラーです。

読めるコードと比べると違いが分かります。

```py:read_vs_write.py
value = 10


def read_only():
    print(value)


read_only()
```

```
10
```

代入が無いので、`value` はグローバルを指します。**代入が1行あるかどうかで、意味が変わります。**

```py:assign_after_read.py
value = 10


def read_then_assign():
    print(value)
    value = 20


try:
    read_then_assign()
except UnboundLocalError as e:
    print("エラー:", e)
```

```
エラー: cannot access local variable 'value' where it is not associated with a value
```

`print(value)` は代入の**前**にありますが、それでもエラーになります。**関数全体を見てローカルかどうかを決めている**からです。

## global宣言と、それを使うべきでない理由

`global` を書けば、外の変数を書き換えられます。

```py:global_stmt.py
count = 0


def increment():
    global count
    count += 1


increment()
increment()

print(count)
```

```
2
```

動きますが、**入門段階では使わないでください。** 理由は3つあります。

1. **どこで変わったか追えなくなる**。関数を呼ぶたびに外の値が変わるので、問題が起きたとき全部の呼び出しを確認することになる
2. **関数を単体でテストできなくなる**。外の状態に依存するため、呼ぶ順番で結果が変わる
3. **同じ関数を別の場所で再利用できない**。特定のグローバル変数と癒着しているため

第25回で「関数は処理を再利用するための仕組み」と書きました。`global` はその利点を打ち消します。

### 代わりに引数と戻り値を使う

```py:no_global.py
def increment(n):
    return n + 1


count = 0
count = increment(count)
count = increment(count)

print(count)
```

```
2
```

**入口（引数）と出口（`return`）がはっきりしている**ので、関数の中だけを見れば動作が分かります。テストも簡単です。

```py:testable.py
def increment(n):
    return n + 1


print(increment(0))
print(increment(100))
print(increment(-1))
```

```
1
101
0
```

外の状態に依存しないので、**どこで呼んでも同じ結果**になります。

:::message
定数（変わらない値）をグローバルに置くのは問題ありません。`TAX_RATE = 0.1` のように大文字で書き、**読むだけ**にしてください。問題になるのは「書き換える」ときです。
:::

## リストを渡したときの挙動

ここが第18回との接続点です。**引数で渡したリストは、関数の中で変更できてしまいます。**

```py:mutable_arg.py
def add_item(items):
    items.append("追加")


data = ["元"]
add_item(data)

print(data)
```

```
['元', '追加']
```

`global` を書いていないのに、外のリストが変わりました。

矛盾しているように見えますが、していません。**`items` に代入していないから**です。`items.append(...)` は、`items` が指しているリストそのものを操作しているだけで、`items` という名札は動いていません。

代入するとどうなるか見てみます。

```py:reassign_arg.py
def reassign(items):
    items = ["新しい"]


data = ["元"]
reassign(data)

print(data)
```

```
['元']
```

こちらは変わりません。`items = [...]` は**ローカルの名札を別のリストに付け替えた**だけで、外の `data` には影響しません。

**整理すると次のようになります。**

| 関数の中の操作 | 外への影響 |
|---|---|
| `items.append(x)` / `items[0] = x` | **ある**（中身を変更している） |
| `items = [...]` | **ない**（名札を付け替えただけ） |
| `n = n + 1`（数値・文字列） | **ない**（そもそも変更できない型） |

## 安全な関数の書き方

原則は「**外を変えない**」です。

```py:safe_function.py
def add_item(items):
    new_items = items.copy()
    new_items.append("追加")
    return new_items


data = ["元"]
result = add_item(data)

print(data)
print(result)
```

```
['元']
['元', '追加']
```

コピーを作って、それを返します。呼び出し元は、受け取るかどうかを自分で決められます。

すべての関数をこうする必要はありません。判断の基準はこうです。

- **計算して結果を返すだけの関数**（`calc_tax`、`aggregate`）→ 外を変えない。テストしやすい
- **意図的に変更する関数**（`add_item(items, value)`）→ 変えてよいが、**名前で分かるようにする**

`sort()` と `sorted()` の違い（第17回）が、まさにこの使い分けです。Pythonの標準ライブラリも、**変更するものと新しく返すものを分けて**設計されています。

:::message
関数を書いたら「**この関数は外の何かを変えるか**」を1回自問してください。答えが「変える」なら、それが**意図した設計かどうか**を確認します。意図していないなら、コピーを取るか `return` に変えます。
:::

## nonlocal（参考）

関数の中に関数がある場合、1つ外側の変数を書き換えるのが `nonlocal` です。

```py:nonlocal_example.py
def outer():
    x = "外側"

    def inner():
        nonlocal x
        x = "内側"

    inner()
    print(x)


outer()
```

```
内側
```

入門段階で使う場面はほとんどありません。**「そういうものがある」程度で構いません。** `global` と同じく、外の状態を変える書き方なので、可能なら `return` を使ってください。

## つまずきポイント

### NameError: name 'xxx' is not defined

関数の中の変数を、外で使おうとしたときに出ます。

```py
def calc():
    result = 100


calc()
print(result)
```

```
NameError: name 'result' is not defined
```

`return` で返して、呼び出し側で受け取ってください。

### UnboundLocalError

外の変数を、関数の中で書き換えようとしたときに出ます。

対処は3つあります。**上から順に検討してください。**

1. **引数と `return` を使う**（推奨）
2. 読むだけにする（代入しない）
3. `global` を書く（最後の手段）

```py:unbound_fix.py
count = 0


def increment(n):
    return n + 1


count = increment(count)
print(count)
```

```
1
```

### 関数の中でリストを変更してしまう

```py:accidental_mutation.py
def calc_total(items):
    items.sort()
    return sum(items)


data = [3, 1, 2]
print(calc_total(data))
print(data)
```

```
6
[1, 2, 3]
```

合計を求めるだけのつもりが、**呼び出し元のリストの順序が変わりました。** `sort()` は元を変更するメソッドです（第17回）。

```py:accidental_fix.py
def calc_total(items):
    return sum(sorted(items))


data = [3, 1, 2]
print(calc_total(data))
print(data)
```

```
6
[3, 1, 2]
```

`sorted()` なら新しいリストが作られるので、元は無事です。

### 組み込みの名前をローカル変数で隠す

```py:shadow_builtin.py
def show(list):
    print(list)


show([1, 2])
```

```
[1, 2]
```

動きますが、この関数の中では **`list()` が使えなくなります。** 引数名に `list` `dict` `str` `sum` `id` などを使わないでください（第3回のつまずきポイント）。

### ループ変数が関数の外に残ると思う

```py:loop_scope.py
for i in range(3):
    pass

print(i)


def func():
    for j in range(3):
        pass
    return j


print(func())
```

```
2
2
```

`for` の変数は関数の中でも外でも、**そのスコープ内では残ります**（第12回）。ただし関数の中の `j` は、関数を抜ければ消えます。

第23回で見たとおり、**内包表記の変数だけは外に漏れません。**

### 引数名と外の変数名が同じで混乱する

```py:same_name.py
count = 100


def increment(count):
    count += 1
    return count


print(increment(5))
print(count)
```

```
6
100
```

引数の `count` は**完全に別物**です。外の `count` は影響を受けません。動作としては正しいのですが、読む人が混乱するので、**同じ名前は避ける**ほうが安全です。

## まとめ

- 関数の中で作った変数（**ローカル変数**）は、外から見えない。使いたいなら `return`
- 外の変数（**グローバル変数**）は**読める**。探す順番は内側から外側へ
- **代入があると、その変数は関数全体でローカル扱い**になる。だから `count = count + 1` は `UnboundLocalError`
- `global` を使えば書き換えられるが、**追跡できなくなるので使わない**
- 代わりに**引数で受け取り、`return` で返す**
- **リストを渡すと、関数の中で中身を変更できてしまう。** `items.append()` は外に影響し、`items = [...]` は影響しない
- 変更したくないなら `copy()` を取るか、`sorted()` のように新しく作る関数を使う

次は、名前を付けずに書ける小さな関数「`lambda`」と、それを使う `sorted` / `map` / `filter` を扱います。手元では、`count = count + 1` をわざと関数の中に書いて `UnboundLocalError` を出し、**引数と `return` の形に直す**練習をしてみてください。この書き換えができれば、`global` は必要なくなります。

## 参考・関連

Python公式ドキュメント（スコープと名前空間の例）：

https://docs.python.org/ja/3/tutorial/classes.html#scopes-and-namespaces-example

動画版（Python入門シリーズ 第28回「変数のスコープ」）：

https://youtu.be/[第28回の動画ID]

前の回（第27回「可変長引数（*args・**kwargs）」）：

https://youtu.be/[第27回の動画ID]

シリーズ再生リスト（Python入門 全50話）：

https://www.youtube.com/playlist?list=PLtlAG5kWrwM6D_veosgb_I6aqy1XZ-zP8
`````

---

## 4. 動画版との対応（内部メモ・記事には載せない）

| 動画の章 | 記事のH2 |
|---|---|
| 関数の中の変数は外から見えない | 関数の中の変数は外から見えない |
| 外の変数を読む場合 | 外の変数を読むことはできる（LEGBの説明を追加） |
| 書き換えようとするとどうなるか | 書き換えようとするとどうなるか（H3「なぜこうなるのか」） |
| global宣言とその危険性 | global宣言と、それを使うべきでない理由（H3「代わりに引数と戻り値を使う」） |
| リストを渡したときの挙動 | リストを渡したときの挙動 |
| 安全な書き方 | 安全な関数の書き方 |
| まとめ | nonlocal（参考） ＋ まとめ |

記事だけの追加要素：`nonlocal` の簡単な紹介（検索で来る読者向け。入門では使わない旨を明記）と「つまずきポイント」6件。特に「合計を求める関数が `sort()` で元を変える」は実務で踏むバグなので追加している。

検証状況：本文中のコード・実行結果・エラーメッセージはすべて Python 3.14.2（macOS）で実行して得た出力を貼っている。`UnboundLocalError` のメッセージは 3.11 前後で文面が変わっているため、**3.14.2 の出力である旨を「前提」に明記**した。
