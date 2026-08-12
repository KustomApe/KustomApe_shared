# 第48回：イテレータとジェネレータ

対応するブログ記事：`../../ブログ_Zenn_Python入門第48回_イテレータとジェネレータ_投稿前.md`
検証環境：Python 3.14.2

for文が裏側でどう動いているのかを解き明かし、メモリを節約しながら大量データを処理できる「ジェネレータ」を学びます。中級への扉となる回です。

## この回でわかること

- イテラブルとイテレータの違い
- for文の裏側で起きていること（`__iter__` と `__next__`）
- yield を使ったジェネレータ関数の作り方
- return と yield の決定的な違い
- ジェネレータ式（内包表記との違い）
- 巨大ファイルをメモリを圧迫せずに処理する実例

## サンプルファイル

上から順にブログ記事に登場する順番です。記事本文と合わせて読み進めてください。

- `basic_for.py`
- `manual_for.py`
- `iterable_vs_iterator.py`
- `iter_identity.py`
- `countdown_class.py`
- `countdown_gen.py`
- `gen_type.py`
- `gen_usage.py`
- `yield_flow.py`
- `two_returns.py`
- `gen_return.py`
- `size_compare.py`
- `sum_gen.py`
- `make_log.py`
- `mem_compare.py`
- `comprehension_compare.py`
- `one_shot.py`
- `no_extra_paren.py`
- `infinite.py`
- `islice.py`
- `danger.py`
- `pipeline.py`
- `yield_from.py`
- `err_len.py`
- `err_index.py`
- `err_twice.py`
- `err_not_called.py`
- `err_return_in_loop.py`
- `with_yield.py`

## 実行方法

```bash
python basic_for.py
```

他の `.py` ファイルも同様に `python ファイル名` で実行できます。

## まとめ

- `for` 文は内部で `iter()` → `next()` の繰り返し → `StopIteration` で終了、という3ステップを実行している
- **イテラブル**は `for` で回せるもの（`__iter__` を持つ）、**イテレータ**は値を1つずつ出せるもの（`__next__` も持つ）
- リストに `iter()` を呼ぶと毎回新しいイテレータが返るので何度でも回せる。イテレータは自分自身を返すので**一度使い切ったら終わり**
- `yield` を含む関数がジェネレータ関数。呼ぶとジェネレータオブジェクトが返る
- `yield` は関数を**終わらせず中断する**。次に呼ばれたら、ローカル変数を保ったまま続きから再開する
- **呼んだ時点では本体が1行も動かない。** `next()` や `for` で初めて動き出す
- リスト内包表記の角カッコを丸カッコにするとジェネレータ式になる。関数の引数に直接渡すならカッコを省略できる
- 100万要素でリスト約8.4MB対ジェネレータ208バイト。**値を保持しないから小さい**
- ファイルは `readlines()` ではなく `for line in f:` で回す。20万行の集計でメモリ16.3MB対0.1MB（執筆環境での計測）
- ジェネレータは**1回しか使えない**。2回目は空になるがエラーは出ない。2回使うならリストにする
- `len()` と添字アクセスはできない。個数だけ欲しいなら `sum(1 for _ in gen())`
- 無限に続くジェネレータが書ける。`break` か `itertools.islice()` と必ず組み合わせる
- 小さいジェネレータを連結すると、中間のリストを作らずにデータを流せる

---

詳しい解説はブログ記事、または動画本編（Python入門シリーズ 第48回）を参照してください。
