# 第4回：数値と演算子 — Pythonで計算する

対応するブログ記事：`../../ブログ_Zenn_Python入門第04回_数値と演算子_投稿前.md`
検証環境：Python 3.14.2

Pythonを電卓のように使いながら、四則演算・余り・累乗といった演算子を一通り扱います。初心者がハマりやすい「小数の誤差」や「整数の割り算」についても触れます。

## この回でわかること

- 四則演算と、切り捨て除算（//）・余り（%）・累乗（**）
- 演算子の優先順位とカッコの使い方
- 代入演算子（+=、-= など）で短く書く
- intとfloatの違いと自動変換
- 小数の計算で誤差が出る理由と対処法（round）

## サンプルファイル

上から順にブログ記事に登場する順番です。記事本文と合わせて読み進めてください。

- `arithmetic.py`
- `division_type.py`
- `floor_mod.py`
- `floor_mod_use.py`
- `even_odd.py`
- `negative.py`
- `power.py`
- `precedence.py`
- `power_assoc.py`
- `assign_long.py`
- `assign_op.py`
- `float_error.py`
- `round_fix.py`
- `decimal_fix.py`
- `round_bankers.py`
- `round_half_up.py`
- `index_fix.py`
- `underscore.py`

## 実行方法

```bash
python arithmetic.py
```

他の `.py` ファイルも同様に `python ファイル名` で実行できます。

## まとめ

- `/` の結果は必ず `float`。整数で欲しいときは `//` を使う
- `%` は余り。偶数判定や、時間・分への変換で頻繁に使う
- `//` はマイナスのとき小さい側に寄る。`-7 // 2` は `-4`
- `**` は累乗で、**右から**計算される。迷ったらカッコを付ける
- `+=` などの代入演算子で「いまの値に足して入れ直す」を短く書ける
- 小数には誤差がある。`==` で比較せず、`round()` か `Decimal` を使う

---

詳しい解説はブログ記事、または動画本編（Python入門シリーズ 第4回）を参照してください。
