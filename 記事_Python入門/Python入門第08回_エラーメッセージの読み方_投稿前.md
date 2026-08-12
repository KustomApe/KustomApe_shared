# Pythonのエラーメッセージの読み方｜トレースバックはどこから読むか（投稿前）

作成日：2026-07-30
公開先：Zenn
記事タイプ：動画連動（Python入門シリーズ 第8回「エラーメッセージの読み方」）
元素案：`Python入門_全50回_概要欄_投稿前.md` 第8回

## 未確定の項目（公開時に差し替え）

- `[第7回の動画ID]` / `[第8回の動画ID]`：本文末尾の動画URLと前の回のリンク
- `topics`：`["python", "beginner", "debug", "初心者"]` で仮置き。**投稿画面のサジェストで実在と表記を確認する**
- `published`：原稿段階は `false`。公開時に `true`
- スラッグ `python-read-error-messages`：Zennリポジトリ内で重複していないか確認
- 本文中のトレースバックの**ファイルパスは `/Users/you/python-lessons/` に置き換えている**（実行環境の絶対パスをそのまま載せないため）。行番号とメッセージ本文は実出力のまま

## 1. タイトル案

**推奨：** 案1（「Python エラー 読み方」の検索を拾いつつ、記事の核である「どこから読むか」を提示できるため）

| # | タイトル案 | 文字数 | 狙い |
|---|---|---|---|
| 1 | Pythonのエラーメッセージの読み方｜トレースバックはどこから読むか | 34 | 検索狙い＋核心の提示 |
| 2 | Pythonのエラー6種類｜SyntaxError・NameError・TypeErrorの直し方 | 44 | エラー名で検索した人を拾う |
| 3 | エラーが出たら最後の1行から読む｜Pythonのトレースバック入門 | 32 | 結論を先に出す |
| 4 | 赤い文字が出ても大丈夫｜Pythonのエラーと付き合う方法 | 27 | 心理的ハードル起点 |

## 2. メタ情報

- スラッグ：`python-read-error-messages`（26字・半角英小文字とハイフンのみ）
- ディスクリプション（112字）：Pythonのエラーメッセージを読めるようにします。トレースバックのどこを最初に見るか、SyntaxError・NameError・TypeError・ValueError・IndentationErrorはそれぞれ何を意味するかを、実際に発生させた出力とあわせて解説します。
- トピック：python / beginner / debug / 初心者（最大5個、上記の通り要確認）
- 想定読者：エラーが出ると手が止まる人。英語のメッセージを読み飛ばしている人
- 狙う検索語：`Python エラー 読み方` / `Python トレースバック` / `SyntaxError 意味` / `NameError is not defined` / `IndentationError 直し方`

---

## 3. 本文（Zenn）

以下をそのまま `articles/python-read-error-messages.md` に貼る。

`````markdown
---
title: "Pythonのエラーメッセージの読み方｜トレースバックはどこから読むか"
emoji: "🚨"
type: "tech"
topics: ["python", "beginner", "debug", "初心者"]
published: false
---

プログラミングの学習で挫折する原因の多くは、文法の難しさではなく**エラーが出たときに手が止まること**です。赤い文字が何行も出て、英語で、しかもどこを見ればいいか分からない。だから読まずにコードを眺め直し、時間だけが過ぎます。

実際には、Pythonのエラーメッセージは**どこで・何が起きたかを正確に教えてくれています。** 読む順番さえ決まれば、大半は自力で直せます。

この記事では、トレースバックの読み方と、入門で出会う代表的なエラーの意味・直し方を、実際に発生させた出力とあわせて確認します。読み終わると、エラーが出たときに最初に見る場所が分かるようになります。

動画版（Python入門シリーズ 第8回）もあります。リンクは記事の最後に置いています。

## 前提

- この記事のエラー出力は **Python 3.14.2** で実際に発生させたものです
- エラーメッセージの文面と表示の細かさはバージョンによって変わります。3.11以降は矢印（`^^^^`）で該当箇所を示す表示が追加されています
- トレースバック内のファイルパスは `/Users/you/python-lessons/` に置き換えています。実際にはあなたのファイルのパスが表示されます

## エラーは失敗ではなく報告

先に前提を1つ揃えておきます。エラーは「あなたが下手だから出るもの」ではありません。**Pythonが「この指示は実行できないので止まりました」と報告しているだけ**です。

経験を積んだ人が書いてもエラーは出ます。違うのは、出てから直すまでの時間だけです。その時間を縮める唯一の方法が、メッセージを読むことです。

## トレースバックの読み方

複数の関数を経由して失敗したときの、典型的な出力を見ます。

```py:main.py
def greet(name):
    return "こんにちは、" + name


def main():
    user = get_user()
    print(greet(user))


def get_user():
    return 123


main()
```

```
Traceback (most recent call last):
  File "/Users/you/python-lessons/main.py", line 14, in <module>
    main()
    ~~~~^^
  File "/Users/you/python-lessons/main.py", line 7, in main
    print(greet(user))
          ~~~~~^^^^^^
  File "/Users/you/python-lessons/main.py", line 2, in greet
    return "こんにちは、" + name
           ~~~~~~~~~~~~~~~^~~~~~
TypeError: can only concatenate str (not "int") to str
```

長く見えますが、構造は単純です。

### 1. まず最後の1行を読む

```
TypeError: can only concatenate str (not "int") to str
```

**何が起きたかは、必ず最後の行に書いてあります。** `エラーの種類: 詳しい説明` という形式です。ここを読まずにコードを眺めるのが、いちばん時間を無駄にするパターンです。

この例なら「文字列に連結できるのは文字列だけで、`int` は連結できない」と言っています。

### 2. 次に、下から2番目のFile行を読む

```
  File "/Users/you/python-lessons/main.py", line 2, in greet
    return "こんにちは、" + name
           ~~~~~~~~~~~~~~~^~~~~~
```

**いちばん下のFile行が、実際に失敗した場所**です。`main.py` の2行目、`greet` 関数の中だと分かります。

その下に、問題のコードと `^` の記号が表示されます。`^` が指しているのは `+ name` の部分です。Python 3.11以降は、こうして**式のどこで失敗したかまで**示してくれます。

### 3. 必要なら上に遡る

`Traceback (most recent call last)` は「直近の呼び出しが最後」という意味です。つまり**上から下へ、呼び出された順に並んでいます。**

この例では、

1. 14行目で `main()` を呼んだ
2. `main` の中の7行目で `greet(user)` を呼んだ
3. `greet` の中の2行目で失敗した

という流れです。

原因を直す場所は、必ずしもいちばん下とは限りません。この例で本当に直すべきなのは、**`get_user()` が数値の `123` を返している**ことです。トレースバックを上に遡って、`user` に何が入っているかを追う必要があります。

**「症状はいちばん下、原因は上のどこか」**——この意識で読むと、直す場所を見つけやすくなります。

## SyntaxError（書き方の間違い）

`SyntaxError` は他のエラーと性質が違います。**プログラムが1行も実行されずに止まります。**

```py:s1.py
name = "さとう"
if name == "さとう"
    print("こんにちは")
```

```
  File "/Users/you/python-lessons/s1.py", line 2
    if name == "さとう"
                    ^
SyntaxError: expected ':'
```

`Traceback` の行がありません。実行前の読み取り段階で弾かれているからです。

メッセージがそのまま答えになっていることが多いです。この例は「`:` が必要」と言っています。

代表的なものを3つ見ます。

### expected ':'

`if` `for` `while` `def` などの行末にコロンが無いときに出ます。上の例のとおりです。

### '(' was never closed

```py:s2.py
print("こんにちは"
print("さようなら")
```

```
  File "/Users/you/python-lessons/s2.py", line 1
    print("こんにちは"
         ^
SyntaxError: '(' was never closed
```

**エラーの行番号は1行目ですが、書き間違えたと感じるのは2行目**かもしれません。カッコが閉じられていないと、Pythonは次の行も同じ命令の続きだと解釈するためです。

「行番号の行を見ても間違いが無い」ときは、**その1つ前の行**を疑ってください。カッコとクォートの閉じ忘れが定番です。

### Maybe you meant '==' or ':=' instead of '='?

```py:s3.py
age = 20
if age = 20:
    print("20歳")
```

```
  File "/Users/you/python-lessons/s3.py", line 2
    if age = 20:
       ^^^^^^^^
SyntaxError: invalid syntax. Maybe you meant '==' or ':=' instead of '='?
```

代入の `=` と比較の `==` の取り違えです。**Pythonは候補まで提案してくれます。** 第9回の条件分岐で頻出します。

## NameError（名前が見つからない）

```py:n1.py
user_name = "さとう"
print(usre_name)
```

```
NameError: name 'usre_name' is not defined. Did you mean: 'user_name'?
```

その名前の変数や関数が存在しない、という意味です。原因は次のどれかです。

1. **タイプミス**（上の例）
2. **大文字小文字の違い**（`name` と `Name` は別物）
3. **まだ代入していない行で使った**（第2回のとおり、上から順に実行される）
4. **`import` を書いていない**（`math.sqrt()` を使うのに `import math` が無い、など）

`Did you mean:` の提案が出るので、まずそこを見てください。

## TypeError と ValueError

この2つは似ていますが、指しているものが違います。

| エラー | 意味 |
|---|---|
| `TypeError` | **型**が違う。そもそも操作できない組み合わせ |
| `ValueError` | 型は合っているが、**値**が不適切 |

### TypeError

```py:t1.py
age = 28
print("年齢：" + age)
```

```
TypeError: can only concatenate str (not "int") to str
```

`str` と `int` を `+` で繋ごうとしています。**型が違うので操作自体が成立しません。**

第7回で見たとおり、`input()` の戻り値をそのまま計算に使ったときにも出ます。

### ValueError

```py:v1.py
number = int("abc")
```

```
ValueError: invalid literal for int() with base 10: 'abc'
```

`int()` は文字列を受け取れるので、**型としては正しい**です。しかし `"abc"` という値が整数として読めないので失敗しています。

区別の仕方は、「渡したものの**種類**が悪いのか、**中身**が悪いのか」です。

## IndentationError（字下げの間違い）

Pythonでは字下げが文法の一部なので、専用のエラーがあります。

### expected an indented block

```py:i1.py
age = 20
if age >= 18:
print("成人")
```

```
  File "/Users/you/python-lessons/i1.py", line 3
    print("成人")
    ^^^^^
IndentationError: expected an indented block after 'if' statement on line 2
```

「2行目の `if` の後には、字下げしたブロックが必要」と言っています。**何行目の何に対して必要なのかまで書いてある**ので、そのまま直せます。

### unexpected indent

```py:i2.py
age = 20
if age >= 18:
    print("成人")
        print("です")
```

```
  File "/Users/you/python-lessons/i2.py", line 4
    print("です")
IndentationError: unexpected indent
```

必要のない字下げがあるときです。前の行と揃えてください。

### TabError

```
  File "/Users/you/python-lessons/i3.py", line 3
    	print("b")
    ^
TabError: inconsistent use of tabs and spaces in indentation
```

Tab文字と半角スペースが混ざっています。見た目では分かりません。VS Codeの画面右下の「スペース: 4」を押し、「インデントをスペースに変換」で直せます。

## エラーが解決できないときの調べ方

メッセージを読んでも分からない場合の手順です。

### 1. メッセージを英語のまま検索する

日本語に訳して検索しないでください。**エラーメッセージは英語のまま、変数名だけ外して検索する**のが最も速いです。

```
TypeError: can only concatenate str (not "int") to str
```

自分のコード固有の名前（`usre_name` など）は検索の邪魔になるので外します。

### 2. print()で変数の中身を確認する

エラーが出た行の直前で、関係する変数を表示します。

```py:debug_print.py
user = get_user()

print(type(user), user)

print(greet(user))
```

```
<class 'int'> 123
```

**思っている型と違う**ことが、この時点で分かります。第6回の `f"{value=}"` の書き方を使うと、変数名も一緒に出せて便利です。

### 3. 最小のコードで再現させる

長いコードのままでは原因が絞れません。**エラーが出る部分だけを新しいファイルにコピーして**、余計な行を削っていきます。削っていくうちに原因の行に辿り着くことがよくあります。

### 4. 直前に変更した箇所を疑う

さっきまで動いていたなら、原因は**直前に書き足した数行**にあります。エディタの `Ctrl + Z`（元に戻す）で、動いていた状態まで戻して比較するのも有効です。

:::message
エラーメッセージをそのままAIに貼って聞くのも有効です。ただし**「なぜそのエラーになるのか」を自分の言葉で説明できるところまで確認してください。** 直し方だけ受け取ると、同じエラーで何度も止まります。
:::

## つまずきポイント

### エラーの行番号を見ても間違いが無い

`SyntaxError` で特に起きます。カッコやクォートが閉じられていないと、Pythonは次の行も続きだと解釈するため、**報告される行番号が実際の間違いより後ろにずれます。**

行番号の行に問題が見つからないときは、1つ前、2つ前の行を確認してください。

### 大量のトレースバックに圧倒される

外部ライブラリを使い始めると、トレースバックが数十行になることがあります。それでも読み方は同じです。

1. 最後の1行を読む
2. File行のうち、**自分が書いたファイル**を探す

ライブラリの内部で失敗していても、原因はたいてい「自分がライブラリに渡した値」にあります。自分のファイル名が出ている行を優先して見てください。

### 警告（Warning）とエラーを混同する

`DeprecationWarning` などの警告は赤く表示されることがありますが、**プログラムは止まっていません。** 出力の最後にトレースバックが無ければ、それは警告です。

止まっているかどうかは、`Traceback` の文字があるかで判断できます。

### エラーが出ないのに結果が違う

これはエラーではなくバグです。メッセージが出ないぶん、原因の特定に時間がかかります。`print()` で途中の値を確認するのが基本で、より本格的な手段は第49回（`pdb`・ログ）で扱います。

## まとめ

- エラーは失敗の宣告ではなく、**どこで何が起きたかの報告**
- トレースバックは**最後の1行から読む**。`エラーの種類: 説明` が書いてある
- **いちばん下のFile行が失敗した場所**。上に遡ると呼び出し元が分かる
- `SyntaxError` は実行前に弾かれるので `Traceback` が出ない。**行番号がずれることがある**
- `NameError` は名前の不一致。`TypeError` は型違い、`ValueError` は値が不適切
- `IndentationError` は字下げ。何行目の何に対して必要かまで書いてある
- 調べるときは**英語のまま検索**し、変数名は外す

次は制御構文に入り、条件によって処理を分ける `if` を扱います。手元では、この記事のエラーを**わざと発生させて**、出力を目で見ておいてください。**自分で出したエラーは怖くありません。** その状態を作っておくことが、この先いちばん効きます。

## 参考・関連

Python公式ドキュメント（エラーと例外）：

https://docs.python.org/ja/3/tutorial/errors.html

動画版（Python入門シリーズ 第8回「エラーメッセージの読み方」）：

https://youtu.be/[第8回の動画ID]

前の回（第7回「inputで入力を受け取る・型変換」）：

https://youtu.be/[第7回の動画ID]

シリーズ再生リスト（Python入門 全50話）：

https://www.youtube.com/playlist?list=PLtlAG5kWrwM6D_veosgb_I6aqy1XZ-zP8
`````

---

## 4. 動画版との対応（内部メモ・記事には載せない）

| 動画の章 | 記事のH2 |
|---|---|
| エラーは怖くない、という話 | エラーは失敗ではなく報告 |
| トレースバックの読み方 | トレースバックの読み方（H3で3ステップ） |
| SyntaxError | SyntaxError（書き方の間違い） |
| NameError | NameError（名前が見つからない） |
| TypeErrorとValueError | TypeError と ValueError |
| IndentationError | IndentationError（字下げの間違い） |
| 調べ方のコツ | エラーが解決できないときの調べ方 |
| まとめ | まとめ |

記事だけの追加要素：「つまずきポイント」4件（行番号のずれ／長いトレースバック／警告との混同／エラーが出ないバグ）。

検証状況：本文中のエラー出力はすべて Python 3.14.2（macOS）で実際に発生させた実出力。**ファイルパスのみ `/Users/you/python-lessons/` に置換**している（「未確定の項目」に記載）。行番号・`^` の位置・メッセージ本文は実出力のまま。
