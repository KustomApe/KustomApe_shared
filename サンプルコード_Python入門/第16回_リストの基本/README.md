# 第16回：リストの基本

対応するブログ記事：`../../ブログ_Zenn_Python入門第16回_リストの基本_投稿前.md`
検証環境：Python 3.14.2

複数のデータをまとめて扱う「リスト」を学びます。データを1つずつ別々の変数に入れる不便さから解放される、非常に重要な回です。

## この回でわかること

- リストの作り方と、複数データをまとめる利点
- インデックスで要素を取り出す・書き換える
- len()で要素数を数える
- 要素の追加（append・insert）と削除（remove・pop・del）
- リストとfor文の組み合わせ
- 存在しないインデックスへのアクセス（IndexError）

## サンプルファイル

上から順にブログ記事に登場する順番です。記事本文と合わせて読み進めてください。

- `list_create.py`
- `list_mixed.py`
- `list_empty.py`
- `list_len.py`
- `list_index.py`
- `list_assign.py`
- `list_append.py`
- `list_build.py`
- `list_insert.py`
- `list_remove.py`
- `list_pop.py`
- `list_del.py`
- `list_clear.py`
- `list_for.py`
- `list_enumerate.py`
- `list_sum.py`
- `list_nested.py`
- `slice_safe.py`
- `remove_safe.py`
- `append_none.py`
- `append_correct.py`
- `remove_in_loop.py`
- `remove_safe_loop.py`

## 実行方法

```bash
python list_create.py
```

他の `.py` ファイルも同様に `python ファイル名` で実行できます。

## まとめ

- リストは `[値, 値, ...]`。`len()` で要素数、`[0]` で先頭、`[-1]` で末尾
- 文字列と違い、**リストは要素を書き換えられる**
- 追加は `append()`（末尾）と `insert(位置, 値)`
- 削除は**値なら `remove`、位置なら `pop` か `del`**。`pop` は消した値を返す
- `for` と組み合わせると、要素数に関係なく同じコードで処理できる
- `IndexError` は、使える番号が `0` から `len - 1` までであることを思い出す
- **リストのメソッドは元のリストを変更し、`None` を返す。** 戻り値を代入しない

---

詳しい解説はブログ記事、または動画本編（Python入門シリーズ 第16回）を参照してください。
