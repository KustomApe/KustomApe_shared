# 第42回：クラス変数とクラスメソッド

対応するブログ記事：`../../ブログ_Zenn_Python入門第42回_クラス変数とクラスメソッド_投稿前.md`
検証環境：Python 3.14.2

インスタンスごとに持つ値と、クラス全体で共有する値の違いを解説します。あわせて、クラスメソッドとスタティックメソッドの使い分けも扱います。

## この回でわかること

- インスタンス変数とクラス変数の違い
- クラス変数が共有されることによる注意点
- @classmethod の書き方と cls の意味
- @staticmethod の使いどころ
- 3種類のメソッドの使い分け
- インスタンスの数を数える、といった実用例

## サンプルファイル

上から順にブログ記事に登場する順番です。記事本文と合わせて読み進めてください。

- `species.py`
- `tax.py`
- `overwrite_class.py`
- `overwrite_instance.py`
- `team_bug.py`
- `team_fixed.py`
- `count_bug.py`
- `count_ok.py`
- `classmethod_basic.py`
- `from_csv.py`
- `cls_inherit.py`
- `staticmethod.py`
- `seat.py`
- `err_assign.py`
- `err_forget_decorator.py`
- `err_no_cls.py`
- `err_static_self.py`
- `err_inherit.py`
- `from_instance.py`

## 実行方法

```bash
python species.py
```

他の `.py` ファイルも同様に `python ファイル名` で実行できます。

## まとめ

- クラス変数は `class` の直下に書き、クラス全体で1つ。インスタンス変数は `__init__` の中で `self.` を付けて書き、個体ごとに1つ
- 判断基準は「個体によって変わるか」だけ。変わらないならクラス変数
- 属性を**読む**ときはインスタンス → クラス → 親クラスの順に探す。**書く**ときはインスタンスに作られる
- `self.list.append(...)` は代入ではないので、クラス変数のリストを全インスタンスで共有してしまう。**リスト・辞書・集合をクラス変数に置くのは意図して共有したいときだけ**
- `self.count += 1` はクラス変数を増やさない。`User.count += 1` と書く
- `@classmethod` の第1引数は `cls` でクラスそのものが入る。全体の集計と、`from_csv()` のような別の作り方の提供に使う
- `@staticmethod` は `self` も `cls` も受け取らない。関連はあるが状態を使わない補助処理に使う
- 3種類のうち実務で圧倒的に多いのはインスタンスメソッド。**迷ったら `self` で書く**

---

詳しい解説はブログ記事、または動画本編（Python入門シリーズ 第42回）を参照してください。
