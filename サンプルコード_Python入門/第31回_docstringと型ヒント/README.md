# 第31回：docstringと型ヒント

対応するブログ記事：`../../ブログ_Zenn_Python入門第31回_docstringと型ヒント_投稿前.md`
検証環境：Python 3.14.2

「動くコード」から「読めるコード」へ進む回です。関数の説明を書くdocstringと、引数や戻り値の型を明示する型ヒントを解説します。実務では標準的に使われている書き方です。

## この回でわかること

- docstringの書き方と、help()での表示
- エディタで関数の説明が出るようになる仕組み
- 型ヒントの基本（`def add(a: int, b: int) -> int:`）
- list / dict などの型ヒントの書き方
- 型ヒントは実行時にチェックされない、という重要な前提
- 読みやすいコードを書くメリット

## サンプルファイル

上から順にブログ記事に登場する順番です。記事本文と合わせて読み進めてください。

- `unreadable.py`
- `docstring_basic.py`
- `docstring_full.py`
- `docstring_oneline.py`
- `help_example.py`
- `docstring_class.py`
- `type_hint_basic.py`
- `type_hint_default.py`
- `type_hint_collection.py`
- `type_hint_various.py`
- `type_hint_optional.py`
- `type_not_checked.py`
- `annotations.py`
- `comment_vs_docstring.py`
- `docstring_position.py`
- `comment_not_docstring.py`
- `missing_arrow.py`
- `old_style.py`
- `stale_docstring.py`

## 実行方法

```bash
python unreadable.py
```

他の `.py` ファイルも同様に `python ファイル名` で実行できます。

## まとめ

- docstringは**関数の最初の文**に `"""` で書く。`#` のコメントでは docstring にならない
- 1行目に「何をする関数か」。詳しく書くなら `Args:` `Returns:` を続ける（Googleスタイル）
- `help(関数名)` で表示でき、**VS Codeではポップアップに出る**
- 型ヒントは `def f(a: int, b: str = "x") -> int:` の形
- `list[str]`、`dict[str, int]`、`str | None`、`-> None` を覚えれば入門は足りる
- **型ヒントは実行時にチェックされない。** 違う型を渡しても動く
- 価値は「人が読める」「エディタが補完する」「型チェッカーで検査できる」の3つ
- docstringは**使う人**のため、コメントは**直す人**のため
- **実装を直したら、docstringも直す**

---

詳しい解説はブログ記事、または動画本編（Python入門シリーズ 第31回）を参照してください。
