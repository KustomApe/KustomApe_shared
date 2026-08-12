# 第10回：比較演算子と論理演算子

対応するブログ記事：`../../ブログ_Zenn_Python入門第10回_比較演算子と論理演算子_投稿前.md`
検証環境：Python 3.14.2

条件分岐をより自由に書くために、比較演算子と and / or / not を扱います。「== と = の違い」や「Pythonらしい範囲の書き方」など、実践的なポイントを押さえます。

## この回でわかること

- 比較演算子（==、!=、<、>、<=、>=）と、= との違い
- 論理演算子 and / or / not の使い方
- Pythonでは `0 < x < 100` と範囲をそのまま書ける
- in / not in でリストや文字列に含まれるか判定する
- 「真」「偽」とみなされる値（空文字・0・空リストの扱い）

## サンプルファイル

上から順にブログ記事に登場する順番です。記事本文と合わせて読み進めてください。

- `comparison.py`
- `compare_str.py`
- `compare_type.py`
- `and_or.py`
- `and_or_use.py`
- `not_use.py`
- `login_check.py`
- `chained.py`
- `in_operator.py`
- `in_string.py`
- `in_vs_or.py`
- `truthy.py`
- `truthy_edge.py`
- `truthy_use.py`
- `zero_bug.py`
- `zero_fixed.py`
- `is_vs_eq.py`
- `is_none.py`
- `and_or_value.py`
- `default_value.py`
- `bool_int.py`

## 実行方法

```bash
python comparison.py
```

他の `.py` ファイルも同様に `python ファイル名` で実行できます。

## まとめ

- 比較演算子は `==` `!=` `>` `<` `>=` `<=`。`=`（代入）と `==`（比較）は別物
- `and` は両方、`or` はどちらか、`not` は否定。混ぜるときはカッコを付ける
- **範囲は `18 <= age < 65` とそのまま書ける。** Pythonの強み
- `in` で含まれるかを判定できる。`or` を並べるより読みやすい
- **偽とみなされるのは「空っぽ・ゼロ・無い」**：`False` `0` `""` `[]` `{}` `None`
- `0` を有効な値として扱いたいときは `is not None` で明示的に判定する
- `==` は中身、`is` は同一物。`is` は `None` との比較にだけ使う

---

詳しい解説はブログ記事、または動画本編（Python入門シリーズ 第10回）を参照してください。
