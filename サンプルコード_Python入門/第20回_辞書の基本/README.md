# 第20回：辞書（dict）の基本

対応するブログ記事：`../../ブログ_Zenn_Python入門第20回_辞書の基本_投稿前.md`
検証環境：Python 3.14.2

「名前と値のセット」でデータを管理する辞書を学びます。リストが番号で管理するのに対し、辞書は意味のあるキーで管理できるため、実務でのデータ処理に欠かせません。

## この回でわかること

- 辞書の作り方（キーと値のペア）
- キーを指定して値を取り出す・書き換える
- 新しいキーを追加する、キーを削除する
- get()で「キーが無いときのエラー」を防ぐ
- in でキーの存在を確認する
- リストと辞書の使い分け

## サンプルファイル

上から順にブログ記事に登場する順番です。記事本文と合わせて読み進めてください。

- `dict_create.py`
- `list_vs_dict.py`
- `dict_empty.py`
- `dict_access.py`
- `dict_update.py`
- `dict_add.py`
- `dict_delete.py`
- `dict_len.py`
- `dict_get.py`
- `dict_get_default.py`
- `dict_in.py`
- `dict_in_use.py`
- `dict_constructor.py`
- `dict_update_method.py`
- `dict_keys.py`
- `list_of_dict.py`
- `dict_debug.py`
- `dict_typo.py`
- `get_default_fix.py`
- `dict_copy_trap.py`
- `dict_copy_fix.py`
- `dict_dup_key.py`

## 実行方法

```bash
python dict_create.py
```

他の `.py` ファイルも同様に `python ファイル名` で実行できます。

## まとめ

- 辞書は `{キー: 値}`。**意味のある名前でデータを管理できる**
- 取り出し・書き換え・追加はすべて `辞書[キー]`。**存在しないキーへの代入は追加**になる
- 削除は `del` か `pop()`。`pop()` は消した値を返す
- 無いキーを `[]` で取ると `KeyError`。**`get()` なら `None`**、既定値も指定できる
- **「必ずあるはず」なら `[]`、「無いこともある」なら `get()`**
- `in` は**キー**を見る。値ではない
- キーには変更できない型（文字列・数値・タプル）のみ。リストは使えない
- リストは「同じ種類の並び」、辞書は「1件の属性」。**両方を組み合わせた形が実務では最頻出**

---

詳しい解説はブログ記事、または動画本編（Python入門シリーズ 第20回）を参照してください。
