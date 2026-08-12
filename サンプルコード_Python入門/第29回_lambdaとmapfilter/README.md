# 第29回：lambdaとsorted・map・filter

対応するブログ記事：`../../ブログ_Zenn_Python入門第29回_lambdaとmapfilter_投稿前.md`
検証環境：Python 3.14.2

名前を付けずに書ける小さな関数「lambda（ラムダ式）」と、それを使うsorted・map・filterを解説します。データの並べ替えや変換が簡潔に書けるようになります。

## この回でわかること

- lambda式の書き方とdefとの違い
- sorted()のkey引数で並べ替えの基準を指定する
- 辞書のリストを特定の項目で並べ替える
- map()でまとめて変換する
- filter()で条件に合うものだけ取り出す
- lambdaと内包表記、どちらを使うべきか

## サンプルファイル

上から順にブログ記事に登場する順番です。記事本文と合わせて読み進めてください。

- `def_double.py`
- `lambda_double.py`
- `lambda_multi.py`
- `lambda_immediate.py`
- `sort_key_len.py`
- `sort_key_lambda.py`
- `sort_key_def.py`
- `sort_dict_list.py`
- `sort_dict_desc.py`
- `sort_multi_key.py`
- `sort_dict_items.py`
- `map_basic.py`
- `map_builtin.py`
- `map_multi.py`
- `filter_basic.py`
- `filter_none.py`
- `comprehension_vs.py`
- `map_advantage.py`
- `sum_with_map.py`
- `lambda_ternary.py`
- `map_object.py`
- `map_once.py`
- `itemgetter.py`
- `named_lambda.py`
- `multi_sort_stable.py`

## 実行方法

```bash
python def_double.py
```

他の `.py` ファイルも同様に `python ファイル名` で実行できます。

## まとめ

- `lambda 引数: 式` は、**名前を付けない小さな関数**。`def` の短縮形
- 書けるのは**式1つだけ**。`return` も `if` 文も書けない
- **`lambda` に名前を付けるなら `def` で書く。** 価値は「その場で渡せる」こと
- `sorted(items, key=関数)` は、**各要素に関数を適用した結果**で並べ替える
- 辞書のリストは `key=lambda u: u["項目名"]` で並べ替える
- **複数条件はタプルを返す。** 片方だけ降順なら値にマイナスを付ける（数値のみ）
- `map()` は変換、`filter()` は絞り込み。結果は `list()` で包んで確認する
- **`lambda` を書くなら内包表記、既存の関数を渡すだけなら `map`**
- 並べ替えは安定なので、優先度の低い順に複数回並べ替える手も使える

---

詳しい解説はブログ記事、または動画本編（Python入門シリーズ 第29回）を参照してください。
