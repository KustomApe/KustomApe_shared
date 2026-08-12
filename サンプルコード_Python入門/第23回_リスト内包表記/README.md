# 第23回：リスト内包表記

対応するブログ記事：`../../ブログ_Zenn_Python入門第23回_リスト内包表記_投稿前.md`
検証環境：Python 3.14.2

Pythonらしいコードの代表格である「内包表記」を学びます。3〜4行のfor文が1行になる強力な書き方ですが、使いすぎると読みにくくなるため、その線引きも解説します。

## この回でわかること

- for文をリスト内包表記に書き換える手順
- if を付けて条件で絞り込む
- if〜else を組み合わせて値を変換する
- 辞書内包表記・集合内包表記
- ネストした内包表記と、その可読性の限界
- 内包表記を使うべきでない場面

## サンプルファイル

上から順にブログ記事に登場する順番です。記事本文と合わせて読み進めてください。

- `for_version.py`
- `comp_version.py`
- `comp_strip.py`
- `comp_if.py`
- `for_if.py`
- `comp_if_transform.py`
- `comp_ifelse.py`
- `comp_compare.py`
- `comp_both.py`
- `dict_comp.py`
- `dict_comp_swap.py`
- `dict_comp_from_list.py`
- `set_comp.py`
- `generator.py`
- `generator_sum.py`
- `comp_flatten.py`
- `for_flatten.py`
- `comp_nested.py`
- `matrix_init.py`
- `too_long.py`
- `multi_action.py`
- `side_effect_bad.py`
- `ifelse_fix.py`
- `comp_scope.py`
- `generator_once.py`
- `comp_no_mutate.py`
- `comp_empty.py`

## 実行方法

```bash
python for_version.py
```

他の `.py` ファイルも同様に `python ファイル名` で実行できます。

## まとめ

- 内包表記は `[結果 for 変数 in 元]`。**`append()` の中身を先頭に持ってくる**だけ
- **絞り込みの `if` は `for` の後ろ**（要素数が減る）
- **変換の `if〜else` は `for` の前**（要素数は減らない）
- `{k: v for ...}` で辞書、`{v for ...}` で集合、`(v for ...)` でジェネレータ式
- ネストは `for` を並べる。順序は `for` 文と同じで外側が先
- **1行が長い／複数のことをする／副作用が目的／3段ネスト**なら `for` 文に戻す
- 内包表記の変数は外に漏れない

---

詳しい解説はブログ記事、または動画本編（Python入門シリーズ 第23回）を参照してください。
