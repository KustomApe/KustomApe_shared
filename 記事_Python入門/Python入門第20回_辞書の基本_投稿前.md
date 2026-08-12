# Pythonの辞書（dict）入門｜KeyErrorをget()で防ぐ（投稿前）

作成日：2026-07-30
公開先：Zenn
記事タイプ：動画連動（Python入門シリーズ 第20回「辞書（dict）の基本」）
元素案：`Python入門_全50回_概要欄_投稿前.md` 第20回

## 未確定の項目（公開時に差し替え）

- `[第19回の動画ID]` / `[第20回の動画ID]`：本文末尾の動画URLと前の回のリンク
- `topics`：`["python", "beginner", "dictionary", "初心者"]` で仮置き。**投稿画面のサジェストで実在と表記を確認する**
- `published`：原稿段階は `false`。公開時に `true`
- スラッグ `python-dictionary-basics`：Zennリポジトリ内で重複していないか確認

## 1. タイトル案

**推奨：** 案1（「Python 辞書」の検索を拾いつつ、この回で最も多いエラーとその解決策を同時に示せるため）

| # | タイトル案 | 文字数 | 狙い |
|---|---|---|---|
| 1 | Pythonの辞書（dict）入門｜KeyErrorをget()で防ぐ | 30 | 検索狙い＋エラー解決 |
| 2 | KeyError: 'age' の直し方｜Pythonの辞書でキーが無いとき | 36 | エラー起点 |
| 3 | リストと辞書はどう使い分けるか｜Pythonのデータ構造の選び方 | 32 | 使い分け起点 |
| 4 | JSONと同じ形でデータを持つ｜Pythonの辞書の基本 | 26 | API・JSON目的の読者向け |

## 2. メタ情報

- スラッグ：`python-dictionary-basics`（24字・半角英小文字とハイフンのみ）
- ディスクリプション（110字）：Pythonの辞書を実行結果つきで整理します。キーと値のペアの作り方、値の取り出しと書き換え、追加と削除、KeyErrorを防ぐget()、inによるキーの存在確認、そしてリストと辞書の使い分けの基準までを扱います。
- トピック：python / beginner / dictionary / 初心者（最大5個、上記の通り要確認）
- 想定読者：データに名前を付けて管理したい人。`KeyError` で止まった人
- 狙う検索語：`Python 辞書` / `Python dict` / `Python KeyError` / `Python get 辞書` / `Python 辞書 リスト 使い分け`

---

## 3. 本文（Zenn）

以下をそのまま `articles/python-dictionary-basics.md` に貼る。

`````markdown
---
title: "Pythonの辞書（dict）入門｜KeyErrorをget()で防ぐ"
emoji: "📕"
type: "tech"
topics: ["python", "beginner", "dictionary", "初心者"]
published: false
---

リストは番号でデータを管理します。`user[0]` が名前で `user[1]` が年齢——と決めておけば動きますが、**番号と中身の対応をコードのどこにも書けません。** 3か月後に読んだとき、`user[2]` が何なのか分からなくなります。

辞書は、番号の代わりに**意味のある名前（キー）**でデータを管理します。`user["name"]` と書けば、説明が要りません。

実務でのデータ処理では、リストと同じかそれ以上に使います。APIから返ってくるJSONも、Pythonでは辞書として扱います。

この記事では、辞書の基本操作と、この回で最も多い `KeyError` の防ぎ方を実行結果つきで確認します。

動画版（Python入門シリーズ 第20回）もあります。リンクは記事の最後に置いています。

## 前提

- この記事のコードは **Python 3.14.2** で実行結果を確認しています
- Python 3.8以降であれば同じように動きます
- リストとタプル（第19回まで）が分かっている前提で進めます

## 辞書を作る

波カッコで囲み、`キー: 値` の形で並べます。

```py:dict_create.py
user = {"name": "さとう", "age": 28, "city": "東京"}

print(user)
print(type(user))
```

```
{'name': 'さとう', 'age': 28, 'city': '東京'}
<class 'dict'>
```

リストで書いた場合と比べます。

```py:list_vs_dict.py
user_list = ["さとう", 28, "東京"]
user_dict = {"name": "さとう", "age": 28, "city": "東京"}

print(user_list[1])
print(user_dict["age"])
```

```
28
28
```

同じ結果ですが、**`user_dict["age"]` は読めば意味が分かります。** これが辞書を使う最大の理由です。

空の辞書も作れます。

```py:dict_empty.py
empty = {}

print(empty, type(empty), len(empty))
```

```
{} <class 'dict'> 0
```

`{}` は空の辞書です。空の集合（第22回）ではありません。

## 値を取り出す・書き換える

角カッコにキーを書きます。

```py:dict_access.py
user = {"name": "さとう", "age": 28}

print(user["name"])
print(user["age"])
```

```
さとう
28
```

書き換えも同じ形です。

```py:dict_update.py
user = {"name": "さとう", "age": 28}

user["age"] = 29
print(user)
```

```
{'name': 'さとう', 'age': 29}
```

## 追加と削除

**存在しないキーに代入すると、新しく追加されます。**

```py:dict_add.py
user = {"name": "さとう", "age": 28}

user["email"] = "taro@example.com"
print(user)
```

```
{'name': 'さとう', 'age': 28, 'email': 'taro@example.com'}
```

書き換えと追加が同じ書き方なので、**タイプミスすると新しいキーが増えます。** リストの `IndexError` のようにエラーで気づけない点に注意してください。

削除は `del` か `pop()` です。

```py:dict_delete.py
user = {"name": "さとう", "age": 28, "email": "taro@example.com"}

del user["age"]
print(user)

removed = user.pop("email")
print(removed)
print(user)
```

```
{'name': 'さとう', 'email': 'taro@example.com'}
taro@example.com
{'name': 'さとう'}
```

`pop()` は**消した値を返します**。リストと同じ性質です。

件数は `len()` です。

```py:dict_len.py
user = {"name": "さとう", "age": 28}

print(len(user))
```

```
2
```

キーと値のペアの数を数えます。

## KeyErrorとget()

無いキーを指定するとエラーになります。

```py
user = {"name": "さとう"}
print(user["age"])
```

```
KeyError: 'age'
```

`del` でも同じです。

```py
user = {"name": "さとう"}
del user["age"]
```

```
KeyError: 'age'
```

**リストの `IndexError` に相当するもの**が、辞書では `KeyError` です。

### get()なら止まらない

```py:dict_get.py
user = {"name": "さとう"}

print(user.get("name"))
print(user.get("phone"))
```

```
さとう
None
```

`get()` は、キーが無いとき `None` を返します。**エラーで止まりません。**

無いときの値も指定できます。

```py:dict_get_default.py
user = {"name": "さとう"}

print(user.get("phone", "未登録"))
```

```
未登録
```

第2引数が既定値です。表示用のデータを組み立てるときに便利です。

### `[]` と `get()` の使い分け

| 状況 | 使うもの |
|---|---|
| そのキーは**必ずある**はず。無いならバグ | `user["name"]` |
| **無いこともある**。無ければ既定値で続けたい | `user.get("phone", "未登録")` |

**「無いのはおかしい」場面で `get()` を使うと、バグを見逃します。** `None` のまま処理が進み、あとで別の場所でエラーになって原因が分かりにくくなるためです。

第6回で `find()` と `index()` を使い分けたのと同じ考え方です。

## キーがあるか確認する

```py:dict_in.py
user = {"name": "さとう", "age": 28}

print("name" in user)
print("phone" in user)
print("さとう" in user)
```

```
True
False
False
```

**`in` はキーを見ます。** 値は見ません。最後の行が `False` になっているのがその証拠です。

値で探したいときは `in user.values()` を使います（第21回で扱います）。

存在確認と組み合わせた安全な書き方です。

```py:dict_in_use.py
user = {"name": "さとう"}

if "age" in user:
    print(user["age"])
else:
    print("年齢は登録されていません")
```

```
年齢は登録されていません
```

## いろいろな作り方

`dict()` を使う書き方もあります。

```py:dict_constructor.py
d1 = dict(name="すずき", age=30)
print(d1)

d2 = dict([("a", 1), ("b", 2)])
print(d2)
```

```
{'name': 'すずき', 'age': 30}
{'a': 1, 'b': 2}
```

まとめて更新する `update()` も覚えておくと便利です。

```py:dict_update_method.py
user = {"name": "さとう", "age": 28}

user.update({"age": 40, "city": "大阪"})
print(user)
```

```
{'name': 'さとう', 'age': 40, 'city': '大阪'}
```

既にあるキーは書き換え、無いキーは追加されます。

## キーに使えるもの

キーには**変更できない型**しか使えません。第19回でタプルの利点として挙げた話です。

```py:dict_keys.py
mixed = {1: "one", "1": "文字の1", (0, 0): "タプル"}

print(mixed)
```

```
{1: 'one', '1': '文字の1', (0, 0): 'タプル'}
```

数値・文字列・タプルは使えます。`1` と `"1"` は**別のキー**として扱われます。

リストは使えません。

```py
d = {}
d[[1, 2]] = "x"
```

```
TypeError: cannot use 'list' as a dict key (unhashable type: 'list')
```

`unhashable`（ハッシュ化できない）とは、「中身が変わりうるので、置き場所を決められない」という意味です。実務では**キーは文字列**であることがほとんどです。

## リストと辞書の使い分け

| 観点 | リスト | 辞書 |
|---|---|---|
| 管理の仕方 | 番号（0, 1, 2…） | キー（意味のある名前） |
| 順序 | 意味がある | 意味を持たせない |
| 向いているデータ | **同じ種類のものの並び** | **1件の中の属性** |
| 例 | 生徒3人の点数 | 生徒1人の名前・点数・クラス |

実務では、**両方を組み合わせた形**が最も多く登場します。

```py:list_of_dict.py
users = [
    {"name": "さとう", "age": 28},
    {"name": "たなか", "age": 35},
]

for user in users:
    print(f"{user['name']}さん（{user['age']}歳）")
```

```
さとうさん（28歳）
たなかさん（35歳）
```

**「同じ形の辞書をリストに並べる」**——これがJSONやAPIのデータと同じ構造です。第21回と第24回で本格的に扱います。

f-stringの中で辞書を使うときは、外側が `"` なら**内側は `'`** にしてください（第6回のつまずきポイント）。

## つまずきポイント

### KeyError: 'キー名'

無いキーを指定したときです。原因は主に3つあります。

1. **タイプミス**（`"name"` を `"nmae"` と書いた）
2. **キーが本当に無い**（データ側の問題）
3. **キーの型が違う**（`d[1]` と `d["1"]` は別物）

確認するには、キーの一覧を表示するのが早いです。

```py:dict_debug.py
user = {"name": "さとう", "age": 28}

print(user.keys())
```

```
dict_keys(['name', 'age'])
```

### 書き換えたつもりが新しいキーを作っている

```py:dict_typo.py
user = {"name": "さとう"}

user["nema"] = "たなか"
print(user)
```

```
{'name': 'さとう', 'nema': 'たなか'}
```

エラーが出ないので気づきにくい失敗です。**辞書の中身を `print()` で確認する**習慣を付けてください。

### get()を使ったのに落ちる

```py
user = {"name": "さとう"}
age = user.get("age")
print(age + 1)
```

```
TypeError: unsupported operand type(s) for +: 'NoneType' and 'int'
```

`get()` 自体は落ちませんが、**返ってきた `None` を計算に使うと落ちます。** 既定値を指定するか、`None` かどうかを確認してください。

```py:get_default_fix.py
user = {"name": "さとう"}

age = user.get("age", 0)
print(age + 1)
```

```
1
```

### 辞書を`b = a`でコピーしてしまう

第18回と同じ問題です。辞書も変更可能なので、参照が共有されます。

```py:dict_copy_trap.py
a = {"x": 1}
b = a

b["y"] = 2
print(a)
```

```
{'x': 1, 'y': 2}
```

複製するには `copy()` を使います。入れ子があるなら `copy.deepcopy()` です。

```py:dict_copy_fix.py
a = {"x": 1}
b = a.copy()

b["y"] = 2
print(a)
print(b)
```

```
{'x': 1}
{'x': 1, 'y': 2}
```

### 同じキーを2回書く

```py:dict_dup_key.py
d = {"a": 1, "a": 2}

print(d)
```

```
{'a': 2}
```

エラーにはならず、**後に書いたほうが残ります。** 長い辞書を手で書くときに起きるので、キーの重複には注意してください。

## まとめ

- 辞書は `{キー: 値}`。**意味のある名前でデータを管理できる**
- 取り出し・書き換え・追加はすべて `辞書[キー]`。**存在しないキーへの代入は追加**になる
- 削除は `del` か `pop()`。`pop()` は消した値を返す
- 無いキーを `[]` で取ると `KeyError`。**`get()` なら `None`**、既定値も指定できる
- **「必ずあるはず」なら `[]`、「無いこともある」なら `get()`**
- `in` は**キー**を見る。値ではない
- キーには変更できない型（文字列・数値・タプル）のみ。リストは使えない
- リストは「同じ種類の並び」、辞書は「1件の属性」。**両方を組み合わせた形が実務では最頻出**

次は、辞書をループで回して集計する方法に入ります。手元では、自分のプロフィールを辞書で作り、`get()` で存在しないキーを取り出して `None` が返ることを確認してみてください。**`KeyError` をわざと出しておく**と、エラーが出たときにすぐ辞書の問題だと分かるようになります。

## 参考・関連

Python公式ドキュメント（辞書）：

https://docs.python.org/ja/3/tutorial/datastructures.html#dictionaries

動画版（Python入門シリーズ 第20回「辞書（dict）の基本」）：

https://youtu.be/[第20回の動画ID]

前の回（第19回「タプルとアンパック」）：

https://youtu.be/[第19回の動画ID]

シリーズ再生リスト（Python入門 全50話）：

https://www.youtube.com/playlist?list=PLtlAG5kWrwM6D_veosgb_I6aqy1XZ-zP8
`````

---

## 4. 動画版との対応（内部メモ・記事には載せない）

| 動画の章 | 記事のH2 |
|---|---|
| 辞書を作る | 辞書を作る |
| 値を取り出す・書き換える | 値を取り出す・書き換える |
| 追加と削除 | 追加と削除 |
| KeyErrorとget() | KeyErrorとget()（H3で `[]` との使い分け表） |
| キーがあるか確認する | キーがあるか確認する |
| リストと辞書の使い分け | リストと辞書の使い分け |
| まとめ | いろいろな作り方 ＋ キーに使えるもの ＋ まとめ |

記事だけの追加要素：「キーに使えるもの」（第19回のタプルの利点と接続させるため）と「つまずきポイント」5件。

検証状況：本文中のコード・実行結果・エラーメッセージはすべて Python 3.14.2（macOS）で実行して得た出力を貼っている。
