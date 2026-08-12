# 第37回：JSONを扱う

対応するブログ記事：`../../ブログ_Zenn_Python入門第37回_JSONを扱う_投稿前.md`
検証環境：Python 3.14.2

Web APIや設定ファイルで標準的に使われるJSON形式を扱います。Pythonの辞書とJSONを相互に変換できるようになると、扱えるデータが一気に広がります。

## この回でわかること

- JSONとは何か／辞書との対応関係
- json.load / json.loads で読み込む
- json.dump / json.dumps で書き出す
- ensure_ascii=False で日本語をそのまま保存する
- indent 指定で見やすく整形する
- 設定ファイルとしてJSONを使う実践例

## サンプルファイル

上から順にブログ記事に登場する順番です。記事本文と合わせて読み進めてください。

- `json_dumps.py`
- `json_ensure_ascii.py`
- `json_indent.py`
- `json_sort.py`
- `json_loads.py`
- `json_dump_file.py`
- `json_load_file.py`
- `json_nested.py`
- `config_write.py`
- `config_read.py`
- `json_convert_type.py`
- `json_key_str.py`
- `json_key_restore.py`
- `json_tuple.py`
- `json_safe_load.py`

## 実行方法

```bash
python json_dumps.py
```

他の `.py` ファイルも同様に `python ファイル名` で実行できます。

## まとめ

- JSONは**Pythonの辞書とほぼ同じ構造**。違いは `true` / `false` / `null` の小文字、ダブルクォート必須、末尾カンマ不可の3点
- 変換は4つ：**`s` が付くほうが文字列**（`dumps` / `loads`）、付かないほうがファイル（`dump` / `load`）
- **日本語をそのまま保存するには `ensure_ascii=False`**
- 人が読むファイルは `indent=2`。通信用なら指定しない
- 入れ子のデータを素直に表せるのがJSONの強み。**CSVは表形式のみ**
- 設定ファイルは、`try` / `except FileNotFoundError` と `get()` の既定値を組み合わせる
- **キーは文字列になる。タプルはリストになる。** 往復で型が変わる
- パスワードやAPIキーを設定ファイルに書いてコミットしない

---

詳しい解説はブログ記事、または動画本編（Python入門シリーズ 第37回）を参照してください。
