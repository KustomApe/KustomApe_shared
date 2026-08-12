# 第17回：リストのメソッドと並べ替え

対応するブログ記事：`../../ブログ_Zenn_Python入門第17回_リストのメソッドと並べ替え_投稿前.md`
検証環境：Python 3.14.2

リストを自在に操るためのメソッドを一通り扱います。並べ替え、集計、検索など、データを扱う場面で毎回登場する操作です。

## この回でわかること

- sort() と sorted() の違い（元のリストを変えるかどうか）
- reverse=True で降順に並べ替える
- sum / max / min / count による集計
- index() で位置を調べる、in で存在を確認する
- extend と + の違い
- 複数のリストを同時にループする zip()

## サンプルファイル

上から順にブログ記事に登場する順番です。記事本文と合わせて読み進めてください。

- `sort_basic.py`
- `sort_str.py`
- `sorted_basic.py`
- `sorted_other.py`
- `sort_desc.py`
- `sort_key.py`
- `sort_key_diff.py`
- `aggregate.py`
- `count.py`
- `search.py`
- `search_safe.py`
- `concat_plus.py`
- `concat_extend.py`
- `extend_vs_append.py`
- `zip_basic.py`
- `zip_list.py`
- `zip_uneven.py`
- `sort_none.py`
- `sort_fix.py`
- `sort_key_int.py`
- `extend_str.py`
- `extend_str_fix.py`
- `average_safe.py`

## 実行方法

```bash
python sort_basic.py
```

他の `.py` ファイルも同様に `python ファイル名` で実行できます。

## まとめ

- `sort()` は**元のリストを並べ替え、`None` を返す**。代入してはいけない
- `sorted()` は**元を変えず、新しいリストを返す**。迷ったらこちら
- 降順は `reverse=True`。基準を変えるなら `key`（`key=str.lower`、`key=len`、`key=int`）
- 集計は `sum()` `max()` `min()` `len()` `count()`。平均は空リストに注意
- 検索は `in` で存在、`index()` で位置。`index()` は無いとエラー
- 結合は `+`（新しいリスト）と `extend()`（元に足す）。`append()` は丸ごと1要素として足す
- `zip()` で複数のリストを同時に回せる。**長さが違うと短いほうで止まる**

---

詳しい解説はブログ記事、または動画本編（Python入門シリーズ 第17回）を参照してください。
