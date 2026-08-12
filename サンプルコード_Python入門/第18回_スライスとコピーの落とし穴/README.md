# 第18回：スライスとコピーの落とし穴

対応するブログ記事：`../../ブログ_Zenn_Python入門第18回_スライスとコピーの落とし穴_投稿前.md`
検証環境：Python 3.14.2

リストのスライスを扱ったあと、初心者が高確率でハマる「コピーしたつもりが元も変わってしまう」問題を解説します。バグの原因になりやすい重要な回です。

## この回でわかること

- リストのスライスで一部を取り出す
- `list_b = list_a` では複製されない理由
- copy() や `[:]` による浅いコピー
- 入れ子のリストで浅いコピーが破綻するケース
- copy.deepcopy() による深いコピー
- 二次元リスト（リストの中のリスト）の基本

## サンプルファイル

上から順にブログ記事に登場する順番です。記事本文と合わせて読み進めてください。

- `list_slice.py`
- `list_slice_step.py`
- `slice_assign.py`
- `copy_trap.py`
- `number_no_trap.py`
- `string_no_trap.py`
- `is_check.py`
- `shallow_copy.py`
- `shallow_fail.py`
- `shallow_fail_check.py`
- `multiply_trap.py`
- `deep_copy.py`
- `matrix_correct.py`
- `function_mutate.py`
- `function_safe.py`
- `slice_shallow.py`
- `eq_vs_is.py`
- `dict_trap.py`
- `tuple_trap.py`

## 実行方法

```bash
python list_slice.py
```

他の `.py` ファイルも同様に `python ファイル名` で実行できます。

## まとめ

- リストのスライスは文字列と同じ。**終了位置は含まれない。** スライスへの代入もできる
- Pythonの変数は**値の場所を指す名札**。`b = a` では中身が複製されない
- 数値・文字列で問題が起きないのは、それらが**変更できない**から
- 複製するには `copy()` / `[:]` / `list()`。どれも**浅いコピー**
- **入れ子のリストは共有される。** 中まで複製するには `copy.deepcopy()`
- 二次元リストは `[[0] * 3 for _ in range(3)]` で作る。`[[0] * 3] * 3` は使わない
- 同じものかを確かめるのは `is`。`==` は中身の比較

---

詳しい解説はブログ記事、または動画本編（Python入門シリーズ 第18回）を参照してください。
