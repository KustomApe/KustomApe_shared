# 第28回：変数のスコープ

対応するブログ記事：`../../ブログ_Zenn_Python入門第28回_変数のスコープ_投稿前.md`
検証環境：Python 3.14.2

「関数の中で作った変数が外から見えない」という、変数の有効範囲＝スコープの話です。原因不明のNameErrorや「値が変わらない」バグの正体がここで分かります。

## この回でわかること

- ローカル変数とグローバル変数の違い
- 関数の中から外の変数を読める／書けないというルール
- global宣言と、それを使うべきでない理由
- 関数にリストを渡すと中身が変わってしまうケース（ミュータブルの話）
- スコープを意識した安全な関数の書き方

## サンプルファイル

上から順にブログ記事に登場する順番です。記事本文と合わせて読み進めてください。

- `local_var.py`
- `local_independent.py`
- `return_value.py`
- `global_read.py`
- `read_vs_write.py`
- `assign_after_read.py`
- `global_stmt.py`
- `no_global.py`
- `testable.py`
- `mutable_arg.py`
- `reassign_arg.py`
- `safe_function.py`
- `nonlocal_example.py`
- `unbound_fix.py`
- `accidental_mutation.py`
- `accidental_fix.py`
- `shadow_builtin.py`
- `loop_scope.py`
- `same_name.py`

## 実行方法

```bash
python local_var.py
```

他の `.py` ファイルも同様に `python ファイル名` で実行できます。

## まとめ

- 関数の中で作った変数（**ローカル変数**）は、外から見えない。使いたいなら `return`
- 外の変数（**グローバル変数**）は**読める**。探す順番は内側から外側へ
- **代入があると、その変数は関数全体でローカル扱い**になる。だから `count = count + 1` は `UnboundLocalError`
- `global` を使えば書き換えられるが、**追跡できなくなるので使わない**
- 代わりに**引数で受け取り、`return` で返す**
- **リストを渡すと、関数の中で中身を変更できてしまう。** `items.append()` は外に影響し、`items = [...]` は影響しない
- 変更したくないなら `copy()` を取るか、`sorted()` のように新しく作る関数を使う

---

詳しい解説はブログ記事、または動画本編（Python入門シリーズ 第28回）を参照してください。
