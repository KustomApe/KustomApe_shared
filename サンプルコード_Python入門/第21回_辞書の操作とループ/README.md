# 第21回：辞書の操作とループ

対応するブログ記事：`../../ブログ_Zenn_Python入門第21回_辞書の操作とループ_投稿前.md`
検証環境：Python 3.14.2

辞書をループで回して集計する方法を扱います。「リストの中に辞書を入れる」という実務で最頻出のデータ構造もここで登場します。

## この回でわかること

- keys() / values() / items() の違い
- for文で辞書のキーと値を同時に取り出す
- 辞書を値で並べ替える（sorted と key）
- 出現回数を数える集計パターン
- リストの中に辞書を入れた構造（JSONと同じ形）を扱う
- 辞書の中に辞書を入れたネスト構造

## サンプルファイル

上から順にブログ記事に登場する順番です。記事本文と合わせて読み進めてください。

- `dict_views.py`
- `dict_views_list.py`
- `loop_keys.py`
- `loop_values.py`
- `loop_items.py`
- `dict_aggregate.py`
- `in_values.py`
- `count_manual.py`
- `count_get.py`
- `count_counter.py`
- `sort_by_value.py`
- `sort_by_value_desc.py`
- `sort_to_dict.py`
- `sort_keys.py`
- `list_of_dict.py`
- `extract_field.py`
- `filter_dict.py`
- `nested_dict.py`
- `nested_dict_loop.py`
- `safe_delete.py`
- `items_forgot.py`
- `dict_order.py`
- `lambda_explain.py`

## 実行方法

```bash
python dict_views.py
```

他の `.py` ファイルも同様に `python ファイル名` で実行できます。

## まとめ

- 取り出せるのは `keys()` / `values()` / `items()` の3種類
- ループの基本形は **`for key, value in 辞書.items():`**
- 値の集計は `sum(辞書.values())` などで書ける。値の存在確認は `in 辞書.values()`
- **出現回数は `counts[x] = counts.get(x, 0) + 1`。** `collections.Counter` でも書ける
- 値で並べ替えるのは `sorted(辞書.items(), key=lambda x: x[1])`。`x[0]` にすればキー順
- **リストの中に辞書**がJSON・API・CSVの標準形。外でループ、中でキー指定
- ループ中に辞書のキーを増減させると `RuntimeError`。`list(辞書.keys())` を回す

---

詳しい解説はブログ記事、または動画本編（Python入門シリーズ 第21回）を参照してください。
