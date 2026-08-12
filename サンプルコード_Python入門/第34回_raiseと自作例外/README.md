# 第34回：raise・自作例外・finally

対応するブログ記事：`../../ブログ_Zenn_Python入門第34回_raiseと自作例外_投稿前.md`
検証環境：Python 3.14.2

例外処理の応用編です。自分でエラーを発生させるraise、必ず実行されるfinally、そして独自の例外クラスの作り方まで扱います。

## この回でわかること

- raise で意図的に例外を発生させる
- 「おかしな値は早めに弾く」という設計の考え方
- else節（例外が起きなかったときだけ実行）
- finally節（例外の有無にかかわらず必ず実行）
- Exceptionを継承した自作例外クラスの作り方
- 例外を握りつぶさない、というエラー処理の鉄則

## サンプルファイル

上から順にブログ記事に登場する順番です。記事本文と合わせて読み進めてください。

- `raise_basic.py`
- `raise_catch.py`
- `raise_message.py`
- `guard_clause.py`
- `return_none_bad.py`
- `try_else_finally.py`
- `try_else_finally_error.py`
- `else_narrow.py`
- `finally_cleanup.py`
- `finally_with_return.py`
- `custom_exception.py`
- `why_custom.py`
- `custom_distinguish.py`
- `exception_with_data.py`
- `swallow_bad.py`
- `swallow_log.py`
- `reraise.py`
- `raise_from.py`
- `raise_not_called.py`
- `finally_return_trap.py`
- `message_compare_bad.py`

## 実行方法

```bash
python raise_basic.py
```

他の `.py` ファイルも同様に `python ファイル名` で実行できます。

## まとめ

- `raise 例外("メッセージ")` で、自分で例外を発生させる
- **メッセージには実際の値を含める。** `"エラーです"` では調べようがない
- 関数の先頭で不正な値を弾く（**ガード節**）と、問題の発生源で止まる
- 「あってはならない状態」は `raise`、「見つからないのは普通」は `None` を返す
- **`else` は例外が起きなかったときだけ、`finally` は必ず**実行される
- `try` には失敗しうる処理だけを書き、成功後の処理は `else` へ
- 自作例外は **`class 名前(Exception): pass`** だけで作れる。名前は `〜Error`
- 自作する理由は「**呼び出し側で種類を区別できる**」こと
- **例外を握りつぶさない。** 記録を残す／`raise` で再送出する／`from e` で原因を残す
- `finally` に `return` を書かない

---

詳しい解説はブログ記事、または動画本編（Python入門シリーズ 第34回）を参照してください。
