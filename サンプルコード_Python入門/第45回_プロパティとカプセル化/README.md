# 第45回：プロパティとカプセル化

対応するブログ記事：`../../ブログ_Zenn_Python入門第45回_プロパティとカプセル化_投稿前.md`
検証環境：Python 3.14.2

クラスの内部データをどう守るか、というカプセル化の考え方を学びます。Python流の「プライベート」の扱い方と、@propertyによるスマートな属性アクセスを解説します。

## この回でわかること

- カプセル化とは何か／なぜ属性を直接触らせないのか
- アンダースコア1つ（`_name`）による慣習的なプライベート
- アンダースコア2つ（`__name`）と名前マングリング
- @property でメソッドを属性のように使う
- setter で代入時にチェックを入れる
- Pythonは「紳士協定」で守る言語、という文化の話

## サンプルファイル

上から順にブログ記事に登場する順番です。記事本文と合わせて読み進めてください。

- `account_bad.py`
- `account_underscore.py`
- `import_star.py`
- `mangling.py`
- `mangling_dict.py`
- `mangling_inherit.py`
- `celsius.py`
- `order_total.py`
- `readonly.py`
- `account_property.py`
- `init_validate.py`
- `before_after.py`
- `err_setter_name.py`
- `err_recursion.py`
- `err_no_decorator.py`
- `err_init_bypass.py`
- `dict_property.py`

## 実行方法

```bash
python account_bad.py
```

他の `.py` ファイルも同様に `python ファイル名` で実行できます。

## まとめ

- Pythonに `private` は存在しない。属性は外から読み書きできる
- **アンダースコア1つ（`_name`）は慣習**。「内部用です」という意思表示で、強制力は無い（`import *` で読み込まれない効果だけある）
- **アンダースコア2つ（`__name`）は名前マングリング**。`_クラス名__name` に改名されるだけで、名前を知れば外からも触れる
- マングリングの目的は隠蔽ではなく、**継承時に親子で属性名が衝突するのを防ぐこと**。安易に使わず、通常は `_` 1つで十分
- `@property` はメソッドを属性のように見せる。**計算結果を常に最新の状態で返せる**
- `@property` だけだと読み取り専用。`@名前.setter` を足すと代入できるようになり、そこに検証を書ける
- getter と setter は**同じ名前**にし、実データは `_名前` で持つ。混同すると `RecursionError` になる
- プロパティを作ったら `__init__` でも `self.名前 = ...` と書いて setter を通す
- **最初から `@property` で囲む必要はない。** 普通の属性で公開しておき、必要になったら差し替えれば使う側のコードは変わらない
- Pythonは「間違った使い方を防ぐ」より「必要なときに手を伸ばせる」を選んだ言語

---

詳しい解説はブログ記事、または動画本編（Python入門シリーズ 第45回）を参照してください。
