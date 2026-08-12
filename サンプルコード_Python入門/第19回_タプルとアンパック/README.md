# 第19回：タプルとアンパック

対応するブログ記事：`../../ブログ_Zenn_Python入門第19回_タプルとアンパック_投稿前.md`
検証環境：Python 3.14.2

リストによく似ているけれど「後から変更できない」タプルを学びます。なぜ変更できないものがわざわざ用意されているのか、その使いどころまで踏み込みます。

## この回でわかること

- タプルの作り方とリストとの違い
- 変更できない（イミュータブル）ことのメリット
- アンパック代入（`a, b = 1, 2`）と変数の入れ替え
- 関数から複数の値を返すときにタプルが使われる話
- 要素が1つのタプルの書き方という落とし穴
- リストとタプルの使い分けの基準

## サンプルファイル

上から順にブログ記事に登場する順番です。記事本文と合わせて読み進めてください。

- `tuple_create.py`
- `tuple_no_paren.py`
- `tuple_access.py`
- `tuple_methods.py`
- `tuple_new.py`
- `constant_tuple.py`
- `tuple_as_key.py`
- `tuple_builtin.py`
- `unpack.py`
- `unpack_tuple.py`
- `unpack_star.py`
- `swap.py`
- `swap_classic.py`
- `unpack_loop.py`
- `multi_return.py`
- `multi_return_unpack.py`
- `one_tuple_wrong.py`
- `one_tuple.py`
- `empty_tuple.py`
- `convert.py`
- `tuple_to_list.py`
- `tuple_inner_list.py`
- `return_no_unpack.py`
- `return_underscore.py`
- `comma_trap.py`

## 実行方法

```bash
python tuple_create.py
```

他の `.py` ファイルも同様に `python ファイル名` で実行できます。

## まとめ

- タプルは `(値, 値)`。**カッコではなくカンマ**がタプルを作る
- 取り出し方（インデックス・スライス・`len()`）はリストと同じ
- **変更できない。** `append` も存在せず、代入は `TypeError`
- 利点は3つ：事故で書き換わらない／辞書のキーに使える／`enumerate` や `zip` が返す形
- アンパック代入で `a, b = 1, 2`、値の入れ替えは `a, b = b, a`
- 関数が複数の値を返すとき、実際には**1つのタプル**が返っている
- 要素1つのタプルは **`(5,)`**。カンマが無いとただの数値
- 迷ったらリスト。**「変えない」という意図を示したいときにタプル**

---

詳しい解説はブログ記事、または動画本編（Python入門シリーズ 第19回）を参照してください。
