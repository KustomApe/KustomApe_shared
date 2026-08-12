# 第14回：多重ループとネスト

対応するブログ記事：`../../ブログ_Zenn_Python入門第14回_多重ループとネスト_投稿前.md`
検証環境：Python 3.14.2

ループの中にループを書く「多重ループ」を扱います。九九の表や図形の描画を題材に、外側と内側のループがどう動いているかを1ステップずつ追いかけます。

## この回でわかること

- 二重ループの動く順番（内側が何度回るか）
- 九九の表を出力する
- 記号で三角形やピラミッドを描く
- 多重ループの中でのbreakはどこまで効くのか
- ネストが深くなりすぎたときの整理の仕方

## サンプルファイル

上から順にブログ記事に登場する順番です。記事本文と合わせて読み進めてください。

- `nested_basic.py`
- `kuku_simple.py`
- `kuku.py`
- `triangle.py`
- `pyramid.py`
- `matrix.py`
- `matrix_nested.py`
- `nested_break.py`
- `break_flag.py`
- `break_return.py`
- `extract_function.py`
- `flatten_continue.py`
- `builtin_flat.py`
- `same_var.py`
- `newline_wrong.py`
- `count_iterations.py`
- `init_trap.py`
- `init_correct.py`

## 実行方法

```bash
python nested_basic.py
```

他の `.py` ファイルも同様に `python ファイル名` で実行できます。

## まとめ

- 多重ループでは、**外側が1回進む間に内側が最後まで回りきる**
- 実行回数は外側 × 内側。**書いたらかけ算して見積もる**
- 表を出力するときは `end=""` で横に並べ、内側のループが終わったあとに `print()` で改行する
- 図形は「行番号と個数の関係」を式にする
- **`break` は内側のループしか抜けない。** 外まで抜けたいならフラグ変数か、関数にして `return`
- ネストが3段になったら、内側を関数に切り出すか `continue` で早めに飛ばす
- 二次元リストの初期化に `[[0] * 3] * 3` を使わない

---

詳しい解説はブログ記事、または動画本編（Python入門シリーズ 第14回）を参照してください。
