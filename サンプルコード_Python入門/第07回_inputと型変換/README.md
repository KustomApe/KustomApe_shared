# 第7回：inputで入力を受け取る・型変換

対応するブログ記事：`../../ブログ_Zenn_Python入門第07回_inputと型変換_投稿前.md`
検証環境：Python 3.14.2

キーボードからの入力を受け取るinput関数を使い、対話するプログラムを作ります。あわせて、初心者が必ずつまずく「input()の戻り値は文字列」という点と型変換を解説します。

## この回でわかること

- input()でユーザーの入力を受け取る
- input()は必ず文字列を返す、という重要な性質
- int() / float() / str() による型変換
- 数値として計算するための変換の流れ
- 変換できない文字を入れたときのエラー（ValueError）

## サンプルファイル

上から順にブログ記事に登場する順番です。記事本文と合わせて読み進めてください。

- `input_basic.py`
- `input_str.py`
- `input_concat.py`
- `input_int.py`
- `input_int_short.py`
- `input_float.py`
- `to_str.py`
- `int_detail.py`
- `input_error.py`
- `float_then_int.py`
- `tax.py`
- `split_input.py`
- `zenkaku.py`
- `scope_mistake.py`

## 実行方法

```bash
python input_basic.py
```

他の `.py` ファイルも同様に `python ファイル名` で実行できます。

## まとめ

- `input("メッセージ")` で入力を受け取る。Enterが押されるまでプログラムは止まる
- **`input()` は必ず文字列（`str`）を返す。** 数字を入力しても文字列
- 計算に使うには `int()` か `float()` で変換する
- `int()` は小数点以下を切り捨てる。文字列の `"3.14"` は直接 `int()` にできず、`float()` を経由する
- 変換できない文字列を渡すと `ValueError` になる。空Enterも同じ
- 文字として使うだけなら変換は要らない。**計算に使うかどうかで判断する**

---

詳しい解説はブログ記事、または動画本編（Python入門シリーズ 第7回）を参照してください。
