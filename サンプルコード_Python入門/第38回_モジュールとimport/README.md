# 第38回：モジュールとimport

対応するブログ記事：`../../ブログ_Zenn_Python入門第38回_モジュールとimport_投稿前.md`
検証環境：Python 3.14.2

コードを複数のファイルに分けて管理する方法を学びます。自作モジュールの作り方と、importの書き方のバリエーションを整理します。

## この回でわかること

- モジュールとは何か／ファイルを分けるメリット
- import の書き方3種（import / from〜import / as）
- 自作モジュールを作って読み込む
- import時にモジュール全体が実行される、という仕組み
- `if __name__ == "__main__":` がここで効いてくる理由
- パッケージ（フォルダ単位のまとまり）の基本

## サンプルファイル

上から順にブログ記事に登場する順番です。記事本文と合わせて読み進めてください。

- `calculator.py`
- `main.py`
- `import_basic.py`
- `import_from.py`
- `import_as.py`
- `import_from_as.py`
- `greeter.py`
- `use_greeter.py`
- `import_twice.py`
- `calculator_bad.py`
- `main_bad.py`
- `calculator_2.py`
- `main_2.py`
- `show_name.py`
- `dir_module.py`
- `help_module.py`
- `use_package.py`
- `use_package_dot.py`
- `use_package_from.py`
- `stdlib_same.py`
- `name_conflict.py`
- `reload_issue.py`
- `star_import_danger.py`
- `path_in_module.py`

## 実行方法

```bash
python calculator.py
```

他の `.py` ファイルも同様に `python ファイル名` で実行できます。

## まとめ

- **Pythonのファイル1つがモジュール。** 特別な記述は要らない
- `import` の書き方は3つ。**迷ったら `import モジュール`**（どこから来たか分かる）
- `from モジュール import *` は**使わない**
- **`import` すると、そのファイル全体が上から実行される。** 2回目以降は再実行されない
- だから `if __name__ == "__main__":` で「直接実行したときだけ」を囲む
- フォルダにまとめればパッケージ。`__init__.py` を置く
- `dir()` と `help()` で、モジュールの中身と説明を確認できる
- **標準ライブラリと同じ名前のファイルを作らない**（`random.py` など）

---

詳しい解説はブログ記事、または動画本編（Python入門シリーズ 第38回）を参照してください。
