# 第6回：文字列メソッドとf-string

対応するブログ記事：`../../ブログ_Zenn_Python入門第06回_文字列メソッドとfstring_投稿前.md`
検証環境：Python 3.14.2

文字列を加工する便利なメソッドと、変数を文字列に埋め込むf-stringを解説します。実務でも毎日使う、使用頻度の非常に高い内容です。

## この回でわかること

- よく使う文字列メソッド（upper、lower、strip、replace、split、join）
- find / in で文字列を検索する
- startswith / endswith による判定
- f-stringで変数を文字列に埋め込む
- f-stringの書式指定（桁揃え、小数点以下の桁数、カンマ区切り）

## サンプルファイル

上から順にブログ記事に登場する順番です。記事本文と合わせて読み進めてください。

- `method_intro.py`
- `method_immutable.py`
- `case.py`
- `strip.py`
- `strip2.py`
- `strip_arg.py`
- `replace.py`
- `split.py`
- `split_default.py`
- `join.py`
- `contains.py`
- `find.py`
- `index_method.py`
- `startswith.py`
- `fstring.py`
- `fstring_compare.py`
- `fstring_expr.py`
- `fstring_debug.py`
- `format_number.py`
- `format_align.py`
- `format_percent.py`
- `no_assign.py`
- `assign_fix.py`
- `join_fix.py`
- `brace.py`
- `quote_conflict.py`

## 実行方法

```bash
python method_intro.py
```

他の `.py` ファイルも同様に `python ファイル名` で実行できます。

## まとめ

- 文字列メソッドは `値.メソッド()` の形。**元の文字列は変わらず、新しい文字列が返る**ので戻り値を受け取る
- `strip()` は前後の空白を取り除く。入力データの整形で必須
- `replace()` は置き換え。空文字列を渡せば削除になる
- `split()` で文字列をリストに、`join()` でリストを文字列に。`join()` は区切り文字にドットを付ける
- 有無の判定は `in`、位置は `find()`（無ければ `-1`）
- f-stringは `f"{変数}"`。`str()` が不要で、`{}` の中に式も書ける
- 書式指定は `{値:,.2f}` の形。カンマ区切り・桁数・桁揃え・パーセントを指定できる

---

詳しい解説はブログ記事、または動画本編（Python入門シリーズ 第6回）を参照してください。
