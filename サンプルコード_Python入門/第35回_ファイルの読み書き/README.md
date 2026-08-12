# 第35回：ファイルの読み書き（with文）

対応するブログ記事：`../../ブログ_Zenn_Python入門第35回_ファイルの読み書き_投稿前.md`
検証環境：Python 3.14.2

テキストファイルの読み込みと書き込みを学びます。プログラムの外にデータを保存できるようになり、作れるものの幅が大きく広がる回です。

## この回でわかること

- open()でファイルを開く／閉じる
- with文を使うべき理由（閉じ忘れを防ぐ）
- モードの違い（r / w / a）と、wの上書きに注意
- read / readlines / 1行ずつのループによる読み込み
- write / writelines による書き込み
- 文字化けを防ぐencoding指定（utf-8）

## サンプルファイル

上から順にブログ記事に登場する順番です。記事本文と合わせて読み進めてください。

- `write_basic.py`
- `read_basic.py`
- `no_with.py`
- `no_with_error.py`
- `with_auto_close.py`
- `mode_append.py`
- `mode_write.py`
- `read_all.py`
- `read_lines.py`
- `read_loop.py`
- `read_loop_strip.py`
- `read_comprehension.py`
- `write_newline.py`
- `write_with_newline.py`
- `writelines.py`
- `write_join.py`
- `encoding_cp932.py`
- `file_try.py`
- `file_exists.py`
- `log_example.py`
- `show_cwd.py`
- `not_closed.py`
- `read_twice.py`
- `read_once.py`
- `strip_compare.py`
- `write_number.py`

## 実行方法

```bash
python write_basic.py
```

他の `.py` ファイルも同様に `python ファイル名` で実行できます。

## まとめ

- **ファイルは必ず `with open(...) as f:` で開く。** 自動で閉じられ、エラーが起きても安全
- モードは `"r"`（読み込み）、`"w"`（**上書き・中身が消える**）、`"a"`（追記）
- **追記したいなら `"a"`。** `"w"` は警告なしに中身を消す
- 読み込みは `read()`（全部）、`readlines()`（リスト）、`for line in f:`（1行ずつ・推奨）
- 読み込んだ行には `\n` が付く。**`rstrip()` で外す**
- `write()` は**自動で改行しない**。`\n` を自分で書く
- **`encoding="utf-8"` を必ず指定する。** 省略すると環境依存の文字化けが起きる
- 無いファイルを `"r"` で開くと `FileNotFoundError`。`try` で受け止めるのが確実
- `read()` は**1度読むと末尾まで進む**。使い回すなら変数に入れる

---

詳しい解説はブログ記事、または動画本編（Python入門シリーズ 第35回）を参照してください。
