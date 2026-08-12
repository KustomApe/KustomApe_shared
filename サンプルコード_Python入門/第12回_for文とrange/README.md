# 第12回：for文とrange()

対応するブログ記事：`../../ブログ_Zenn_Python入門第12回_for文とrange_投稿前.md`
検証環境：Python 3.14.2

Pythonで最もよく使う繰り返しであるfor文を、range()関数とあわせて解説します。「決まった回数繰り返す」「リストの中身を1つずつ処理する」という2つの基本パターンを身につけます。

## この回でわかること

- for文の基本の書き方
- range()の3つの使い方（終了値だけ / 開始と終了 / ステップ指定）
- リストや文字列を1つずつ取り出して処理する
- enumerate()で番号付きループを書く
- for文とwhile文の使い分け

## サンプルファイル

上から順にブログ記事に登場する順番です。記事本文と合わせて読み進めてください。

- `for_basic.py`
- `range1.py`
- `range2.py`
- `range_sum.py`
- `range3.py`
- `range_empty.py`
- `for_list.py`
- `for_str.py`
- `enumerate_basic.py`
- `enumerate_start.py`
- `range_len.py`
- `for_vs_while.py`
- `builtin_agg.py`
- `sum_range.py`
- `offbyone.py`
- `loop_var.py`
- `modify_in_loop.py`
- `modify_safe.py`

## 実行方法

```bash
python for_basic.py
```

他の `.py` ファイルも同様に `python ファイル名` で実行できます。

## まとめ

- `for 変数 in 繰り返すもの:` の形。**カウンタを自分で進めなくてよい**
- `range(5)` は `0` から `4`。**終了値は含まれない**ので、要素数がそのまま5個になる
- `range(開始, 終了)` と `range(開始, 終了, ステップ)` も使える。ステップにマイナスで逆順
- リストや文字列は `range()` を使わず、そのまま `for` に渡せる
- 番号が欲しいときは `enumerate()`。`range(len(...))` は基本的に不要
- 回数が決まっているなら `for`、決まっていないなら `while`
- 合計・最大・最小は `sum()` `max()` `min()` で済む

---

詳しい解説はブログ記事、または動画本編（Python入門シリーズ 第12回）を参照してください。
