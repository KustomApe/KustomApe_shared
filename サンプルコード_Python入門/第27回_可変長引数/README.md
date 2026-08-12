# 第27回：可変長引数（*args・**kwargs）

対応するブログ記事：`../../ブログ_Zenn_Python入門第27回_可変長引数_投稿前.md`
検証環境：Python 3.14.2

引数の数を決めずに受け取れる `*args` と `**kwargs` を解説します。他人のコードやライブラリで頻出する記法で、意味が分かると読めるコードが一気に増えます。

## この回でわかること

- `*args` で任意の個数の引数をタプルとして受け取る
- `**kwargs` でキーワード引数を辞書として受け取る
- `*` と `**` によるアンパック（渡す側での展開）
- 通常引数と組み合わせるときの順番のルール
- print()やformat()が柔軟に呼べる理由

## サンプルファイル

上から順にブログ記事に登場する順番です。記事本文と合わせて読み進めてください。

- `fixed_args.py`
- `print_variadic.py`
- `args_basic.py`
- `args_tuple.py`
- `args_loop.py`
- `kwargs_basic.py`
- `kwargs_empty.py`
- `unpack_call.py`
- `unpack_call_fix.py`
- `unpack_dict.py`
- `unpack_tuple_call.py`
- `combined.py`
- `log_function.py`
- `unpack_general.py`
- `dict_merge_default.py`
- `star_position.py`
- `too_generic.py`

## 実行方法

```bash
python fixed_args.py
```

他の `.py` ファイルも同様に `python ファイル名` で実行できます。

## まとめ

- `*args` は位置引数を**タプル**として、`**kwargs` はキーワード引数を**辞書**として受け取る
- **アスタリスク1つ＝タプル、2つ＝辞書**
- `args` / `kwargs` は慣習名。意味を持っているのは `*` のほう
- **呼び出し側に `*` を書くと、逆に中身をバラす**（`total(*nums)` は `total(1, 2, 3)` と同じ）
- 順番は `通常 → デフォルト → *args → キーワード専用 → **kwargs`
- `*args` より後ろの引数は、**キーワードでしか渡せない**
- `[*a, *b]` でリスト結合、`{**a, **b}` で辞書結合（**同じキーは後ろが優先**）
- 何でも `*args, **kwargs` にすると、引数の意味が読めなくなる

---

詳しい解説はブログ記事、または動画本編（Python入門シリーズ 第27回）を参照してください。
