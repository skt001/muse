# tools/sstp — さくらスクリプト組み立てツール群

ゴーストが演じるさくらスクリプトを組み立てるための、小さなツール2本。
2026-12-02 の再設計で、形が変わった。
2本とも単体で完結していて、共有モジュールはない。

## 概念

この一式の仕事は、スクリプトを組み立てるところまで。
届けることは一式の仕事ではない。

- 各ツールは、断片を標準出力へ出すだけである。ファイルへは書かない
- スクリプトへの追記は、呼び出し側がリダイレクト（`>> script.txt`）で行う
- 一式は値を持たない。宛先、送信者名、環境の設定は、引数にも
  設定ファイルにも現れない

```
write-tags.py balloontimeout 0 >> script.txt   # スコープなしのタグ
write-sentence.py --main おはよう >> script.txt  # \0 の sentence
write-sentence.py --sub 相方の返事 >> script.txt  # \1 の sentence
write-tags.py e >> script.txt                    # \e を書く
```

script.txt の中身が、完成したスクリプト1本になる：

```
\![set,balloontimeout,0]\0おはよう\1相方の返事\e
```

script.txt は一式のデータではなく、呼び出し側がリダイレクトで作る
ファイルである。名前も置き場所も、呼び出し側が決める。
完成したスクリプトをどうするか（読む、届ける、消す）は呼び出し側の話。

## ツール

### write-sentence.py

スコープを持つ sentence を1つ書き、標準出力へ出す。

```
write-sentence.py --main <text...>   # \0 + エスケープ済みテキスト
write-sentence.py --sub <text...>    # \1 + エスケープ済みテキスト
write-sentence.py -h                 # 使い方を表示（--help / help も同じ）
```

- --main / --sub のどちらか1つが必須。両方、または両方なしは不正
- 引数が無ければ標準入力から読む
- テキストはエスケープされる（`\` → `\\`、`%` → `\%`）。
  改行はさくらスクリプトの改行タグ `\n` になる
- 終了コード：0 成功／2 使い方の誤り（誤りのとき標準出力には何も出ない）

### write-tags.py

スコープを持たないタグを書き、標準出力へ出す。
引数は tag 指定の並びで、指定の名前はこの界面の名前であり、
タグそのものの名前ではない。

```
write-tags.py newline                 # \n（改行）
write-tags.py surface <id>            # \s[<id>]（サーフェス）
write-tags.py wait <ms>               # \_w[<ms>]（ウェイト）
write-tags.py balloontimeout <sec>    # \![set,balloontimeout,<sec>]
write-tags.py e                       # \e
write-tags.py -h                      # 使い方を表示（--help / help も同じ）
```

- 指定は複数並べられ、順序どおりに書かれる
- `surface` の ID は整数（先頭のマイナスは1つまで）
- `e` はスクリプトを終端するタグなので、指定する場合は最後に置く。
  ツールは後続指定を拒否しないため注意
- 終了コード：0 成功／2 使い方の誤り（知らない名前や値の欠落があれば、
  その回は何も出ない）

## ファイル

- `write-sentence.py` / `write-tags.py` — ツール本体（各単体で完結）
- `script.txt` — 呼び出し側がリダイレクトで作る、組み立て中のスクリプト。
  このフォルダに属するファイルではない

## 既存の送信者との関係

- `~/workspace/send_sstp.py`（Muse 側の本線。cron と proactive 通知が使用）
  は、この2本でスクリプトを組み立て、標準出力を連結して受け取る。
  宛先は send_sstp.py 自身が持ち、配送も send_sstp.py が行う。
  停止フラグや 413 分割などの運用ポリシーも、従来どおり send_sstp.py の側
- wsl-hub の `/api/sstp` は今までどおりで、この一式とは無関係
