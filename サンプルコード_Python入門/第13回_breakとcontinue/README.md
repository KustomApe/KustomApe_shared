# 第13回：break・continue・ループのelse

対応するブログ記事：`../../ブログ_Zenn_Python入門第13回_breakとcontinue_投稿前.md`
検証環境：Python 3.14.2

ループの途中で抜ける・スキップするといった、繰り返し処理の細かい制御を学びます。あまり知られていない「for〜else」の使い方も紹介します。

## この回でわかること

- breakでループを途中で抜ける
- continueでその回だけスキップする
- 探しているものが見つかったら止める、という定番パターン
- ループに付けるelse（breakされなかったときだけ実行される）
- pass の使いどころ

## サンプルファイル

上から順にブログ記事に登場する順番です。記事本文と合わせて読み進めてください。

- `break_basic.py`
- `continue_basic.py`
- `continue_vs_if.py`
- `continue_multi.py`
- `search_break.py`
- `search_flag.py`
- `for_else.py`
- `for_else2.py`
- `while_else.py`
- `pass_basic.py`
- `pass_todo.py`
- `pass_condition.py`
- `mistake.py`
- `nested_break.py`
- `continue_safe.py`
- `empty_else.py`

## 実行方法

```bash
python break_basic.py
```

他の `.py` ファイルも同様に `python ファイル名` で実行できます。

## まとめ

- `break` は**ループを終了**する。残りの回は実行されない
- `continue` は**その回だけ飛ばす**。ループは続く
- 検索処理では、見つかった時点で `break` すると無駄な処理が減る
- `for〜else` の `else` は、**`break` されずに回りきったとき**に実行される。フラグ変数を省ける
- `pass` は何もしない命令。空のブロックが書けないための穴埋め
- 多重ループの `break` は**内側しか抜けない**
- `while` で `continue` を使うときは、カウンタを進める処理を先に置く

---

詳しい解説はブログ記事、または動画本編（Python入門シリーズ 第13回）を参照してください。
