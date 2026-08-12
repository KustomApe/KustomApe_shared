# 第33回：例外処理 try / except

対応するブログ記事：`../../ブログ_Zenn_Python入門第33回_例外処理_投稿前.md`
検証環境：Python 3.14.2

エラーが起きてもプログラムを止めずに処理を続ける「例外処理」を学びます。ユーザーが変な入力をしても落ちないプログラムが作れるようになります。

## この回でわかること

- try / except の基本の書き方
- 例外の種類を指定して捕まえる（ValueError、ZeroDivisionErrorなど）
- 複数の例外を書き分ける
- `except Exception` で全部捕まえることの危険性
- as でエラーの内容を取得する
- 例外処理を書くべき場所・書くべきでない場所

## サンプルファイル

上から順にブログ記事に登場する順番です。記事本文と合わせて読み進めてください。

- `try_basic.py`
- `try_skip.py`
- `try_zero.py`
- `try_multi.py`
- `try_tuple.py`
- `try_as.py`
- `try_type_name.py`
- `catch_all_bad.py`
- `catch_all_worse.py`
- `catch_all_ok.py`
- `try_wide_bad.py`
- `try_narrow.py`
- `where_to_catch.py`
- `check_vs_try.py`
- `parse_float.py`
- `continue_after_except.py`
- `continue_after_except_fix.py`
- `loop_try_bad.py`
- `loop_try_good.py`

## 実行方法

```bash
python try_basic.py
```

他の `.py` ファイルも同様に `python ファイル名` で実行できます。

## まとめ

- `try` の中でエラーが起きたら、**残りを中止して `except` に移る**
- `except エラーの種類:` で、捕まえる種類を指定する。**指定と違うエラーは止まる（正しい動作）**
- `except` は複数書ける。同じ対応なら `except (A, B):` とまとめられる
- `as e` でエラーオブジェクトを受け取れる。`{e}` でメッセージ、`type(e).__name__` で種類の名前
- **`except Exception` や `except:` で全部捕まえない。** バグを隠すことになる
- 捕まえるのは「**予想できて、対処法があるエラー**」だけ
- **`try` の範囲は狭く。** 失敗しうる行だけを囲む
- 判定が複雑なチェックは、`if` より `try` のほうが確実で短い

---

詳しい解説はブログ記事、または動画本編（Python入門シリーズ 第33回）を参照してください。
