# 第25回：関数の基本（def・引数・戻り値）

対応するブログ記事：`../../ブログ_Zenn_Python入門第25回_関数の基本_投稿前.md`
検証環境：Python 3.14.2

処理をひとまとまりにして名前を付ける「関数」を学びます。同じコードを何度も書かなくて済むようになり、プログラムの規模を一段大きくできるようになる重要な回です。

## この回でわかること

- 関数を定義する（def）と呼び出す
- 引数で値を渡す
- return で結果を返す
- return がない関数はNoneを返す、という話
- 関数を使うメリット（重複をなくす・名前で意図を表す）
- 定義より前に呼び出せない、という注意点

## サンプルファイル

上から順にブログ記事に登場する順番です。記事本文と合わせて読み進めてください。

- `no_function.py`
- `def_basic.py`
- `def_arg.py`
- `def_args.py`
- `def_return.py`
- `return_use.py`
- `tax_function.py`
- `print_vs_return.py`
- `no_return.py`
- `return_exit.py`
- `early_return.py`
- `multi_return.py`
- `aggregate_function.py`
- `aggregate_reuse.py`
- `no_paren.py`
- `after_return.py`
- `print_no_return.py`

## 実行方法

```bash
python no_function.py
```

他の `.py` ファイルも同様に `python ファイル名` で実行できます。

## まとめ

- `def 関数名():` で定義し、`関数名()` で呼び出す。**字下げした範囲が関数の中身**
- 引数はカッコの中に書く。渡した値が**順番に**対応する
- `return` で値を返すと、**呼び出し部分がその値に置き換わる**
- **`print` は表示するだけ、`return` は値を渡す。** 役割が違う
- `return` を書かない関数は `None` を返す
- `return` を実行した時点で関数は終わる。`else` 無しで早めに返せる
- カンマ区切りで `return` すると複数の値（タプル）を返せる
- **定義より前では呼び出せない。** 関数は上、実行は下
- 関数名は**動詞から**始める

---

詳しい解説はブログ記事、または動画本編（Python入門シリーズ 第25回）を参照してください。
