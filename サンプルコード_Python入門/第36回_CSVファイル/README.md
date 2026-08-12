# 第36回：CSVファイルを扱う

対応するブログ記事：`../../ブログ_Zenn_Python入門第36回_CSVファイル_投稿前.md`
検証環境：Python 3.14.2

Excelでもおなじみのcsvファイルを、Pythonで読み書きします。業務データの自動処理に直結する、実用性の高い回です。

## この回でわかること

- csvモジュールでファイルを読み込む
- csv.readerとcsv.DictReaderの違い
- ヘッダー行の扱い方
- csv.writer / DictWriter で書き出す
- newline="" を指定する理由（余計な空行を防ぐ）
- Excelで開いたときの文字化け対策

## サンプルファイル

上から順にブログ記事に登場する順番です。記事本文と合わせて読み進めてください。

- `make_csv.py`
- `csv_reader.py`
- `csv_header.py`
- `csv_dictreader.py`
- `csv_dict_access.py`
- `csv_aggregate.py`
- `csv_writer.py`
- `csv_writerows.py`
- `csv_dictwriter.py`
- `newline_mac.py`
- `csv_bom.py`
- `read_bom.py`
- `csv_quoting.py`
- `csv_quoting_read.py`
- `csv_str_number.py`
- `dictreader_once.py`
- `header_mixed.py`
- `header_space.py`
- `header_space_fix.py`

## 実行方法

```bash
python make_csv.py
```

他の `.py` ファイルも同様に `python ファイル名` で実行できます。

## まとめ

- CSVは `csv` モジュールで扱う。**`split(",")` では、値に含まれるカンマを処理できない**
- `csv.reader` は1行をリストで、`csv.DictReader` は**ヘッダーをキーにした辞書**で返す
- **迷ったら `DictReader`。** 列の順番に依存せず、第21回の「リストの中の辞書」になる
- 読み込んだ値は**すべて文字列**。計算前に `int()` / `float()` で変換する
- 書き出しは `csv.writer` の `writerow()` / `writerows()`、辞書なら `DictWriter`
- **`newline=""` を読み書きの両方に必ず指定する**（Windowsでの空行対策）
- **Excelで開くなら `encoding="utf-8-sig"`**（BOM付きUTF-8）
- `DictReader` は1度読むと空になる。**`with` の中で `list()` にする**

---

詳しい解説はブログ記事、または動画本編（Python入門シリーズ 第36回）を参照してください。
