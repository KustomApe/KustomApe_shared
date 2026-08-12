# 第22回：集合（set）

対応するブログ記事：`../../ブログ_Zenn_Python入門第22回_集合set_投稿前.md`
検証環境：Python 3.14.2

重複を許さないデータの集まりである「集合（set）」を学びます。重複削除や共通要素の抽出が驚くほど簡単に書けるようになります。

## この回でわかること

- 集合の作り方と、重複が自動的に消える性質
- リストから重複を取り除く定番テクニック
- 和集合・積集合・差集合の求め方
- 要素の追加（add）と削除（discard / remove）
- 順序がない、という集合の注意点
- 「含まれるか」の判定が高速な理由

## サンプルファイル

上から順にブログ記事に登場する順番です。記事本文と合わせて読み進めてください。

- `set_create.py`
- `set_dedup.py`
- `set_empty.py`
- `dedup.py`
- `dedup_loop.py`
- `dedup_ordered.py`
- `set_operations.py`
- `set_methods.py`
- `set_use_case.py`
- `set_add.py`
- `set_remove.py`
- `set_order.py`
- `set_loop.py`
- `set_speed.py`
- `subset.py`
- `subset_use.py`
- `empty_trap.py`
- `order_trap.py`
- `tuple_in_set.py`
- `list_to_set_op.py`

## 実行方法

```bash
python set_create.py
```

他の `.py` ファイルも同様に `python ファイル名` で実行できます。

## まとめ

- 集合は `{値, 値}`。**重複は自動的に消える**
- 空の集合は `set()`。**`{}` は辞書**
- `list(set(リスト))` で重複削除。ただし**順序は保証されない**
- 順序を保ちたいなら `list(dict.fromkeys(リスト))`
- `|` 和集合、`&` 積集合、`-` 差集合、`^` 対称差
- 追加は `add()`（重複してもエラーにならない）。削除は `remove()`（無いとエラー）と `discard()`（無くてもOK）
- **番号での取り出しはできない。** 表示前に `sorted()` を通す
- `in` の判定が**要素数によらず速い**。大量データの所属判定では集合を使う

---

詳しい解説はブログ記事、または動画本編（Python入門シリーズ 第22回）を参照してください。
