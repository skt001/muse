# BOT 運用: 基盤・書式・接続登録

出典の原典規定は各項目の「根拠・理由」を参照してください。対応する要素の説明は IRC リファレンス側の同名項目にあります。
対象: BOT 運用分類「基盤・書式・接続登録」（27 項目）。

## Message Format（メッセージ書式）
<!-- slug: message-format -->
**分類:** BOT 運用 / 基盤・書式・接続登録
**区別:** 仕様から決まる

### 書式

```
  message         ::= ['@' <tags> SPACE] [':' <source> SPACE] <command> <parameters> <crlf>
  SPACE           ::=  %x20 *( %x20 )   ; space character(s)
  crlf            ::=  %x0D %x0A        ; "carriage return" "linefeed"
```

### 判断

- クライアント発（下流 → BOT → 上流）: 変換する
- サーバー発（上流 → BOT → 下流）: 変換する

### 根拠・理由

メッセージ書式と長さ制限は接続単位の仕組みです。

### 変換の内容

行の区切り（CR-LF）とタグ部のバイト上限は接続ごとに適用する。タグ付き実装ではクライアント側 8191 バイト・サーバー側 4096 バイトの追加が定められています。

### 関連項目

- IRC リファレンス: Message Format（メッセージ書式）（基盤・書式・接続登録）

---

## Tags（メッセージタグの書式）
<!-- slug: core-tags-syntax -->
**分類:** BOT 運用 / 基盤・書式・接続登録
**区別:** 仕様から決まる

### 書式

```
  <tags>          ::= <tag> [';' <tag>]*
  <tag>           ::= <key> ['=' <escaped value>]
  <key>           ::= [ <client_prefix> ] [ <vendor> '/' ] <sequence of letters, digits, hyphens (`-`)>
  <client_prefix> ::= '+'
  <escaped value> ::= <sequence of any characters except NUL, CR, LF, semicolon (`;`) and SPACE>
  <vendor>        ::= <host>
```

### 判断

- クライアント発（下流 → BOT → 上流）: 変換する
- サーバー発（上流 → BOT → 下流）: 変換する

### 根拠・理由

modern と message-tags 仕様が役割別の上限を定めています。

### 変換の内容

タグ部の長さ制限と未知タグの扱いは接続の役割（クライアント／サーバー）で適用する。

### 関連項目

- IRC リファレンス: Tags（メッセージタグの書式）（基盤・書式・接続登録）
- Capability Negotiation（能力交渉の概念）（基盤・書式・接続登録）

---

## Source（送信元）
<!-- slug: core-source -->
**分類:** BOT 運用 / 基盤・書式・接続登録
**区別:** 仕様から決まる

### 書式

```
  source          ::=  <servername> / ( <nickname> [ "!" <user> ] [ "@" <host> ] )
  nick            ::=  <any characters except NUL, CR, LF, chantype character, and SPACE> <possibly empty sequence of any characters except NUL, CR, LF, and SPACE>
  user            ::=  <sequence of any characters except NUL, CR, LF, and SPACE>
```

### 判断

- クライアント発（下流 → BOT → 上流）: 変換する
- サーバー発（上流 → BOT → 下流）: 中継する

### 根拠・理由

prefix は送信元の登録情報を示すもので、接続ごとに変わります。

### 変換の内容

BOT 自身を指す prefix は下流の名前に置き換え、他ユーザーの prefix は中継する。

### 関連項目

- IRC リファレンス: Source（送信元）（基盤・書式・接続登録）

---

## Command（コマンド要素）
<!-- slug: core-command-part -->
**分類:** BOT 運用 / 基盤・書式・接続登録
**区別:** 仕様から決まる

### 書式

```
  command         ::=  letter* / 3digit
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継する
- サーバー発（上流 → BOT → 下流）: 中継する

### 根拠・理由

メッセージ書式の各要素に従います。

### 変換の内容

基盤書式として両方向に適用します。

### 関連項目

- IRC リファレンス: Command（コマンド要素）（基盤・書式・接続登録）

---

## Parameters（引数要素）
<!-- slug: core-parameters-part -->
**分類:** BOT 運用 / 基盤・書式・接続登録
**区別:** 仕様から決まる

### 書式

```
  parameters      ::=  *( SPACE middle ) [ SPACE ":" trailing ]
  nospcrlfcl      ::=  <sequence of any characters except NUL, CR, LF, colon (`:`) and SPACE>
  middle          ::=  nospcrlfcl *( ":" / nospcrlfcl )
  trailing        ::=  *( ":" / " " / nospcrlfcl )
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継する
- サーバー発（上流 → BOT → 下流）: 中継する

### 根拠・理由

メッセージ書式の各要素に従います。

### 変換の内容

基盤書式として両方向に適用します。

### 関連項目

- IRC リファレンス: Parameters（引数要素）（基盤・書式・接続登録）

---

## Trailing（末尾引数）
<!-- slug: core-trailing -->
**分類:** BOT 運用 / 基盤・書式・接続登録
**区別:** 仕様から決まる

### 書式

```
  Message
      .Tags
      .Source
      .Verb
      .Params (containing all but the trailing param)
      .Trailing (containing just the trailing param)
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継する
- サーバー発（上流 → BOT → 下流）: 中継する

### 根拠・理由

メッセージ書式の各要素に従います。

### 変換の内容

基盤書式として両方向に適用します。

### 関連項目

- IRC リファレンス: Trailing（末尾引数）（基盤・書式・接続登録）

---

## Numeric Replies（numeric 応答の一般形）
<!-- slug: core-numeric-replies -->
**分類:** BOT 運用 / 基盤・書式・接続登録
**区別:** 混合（方向は仕様・具体は運用）

### 書式

```
Numeric Replies（numeric 応答の一般形）
```

### 判断

- クライアント発（下流 → BOT → 上流）: なし
- サーバー発（上流 → BOT → 下流）: 変換する

### 根拠・理由

numeric の一般形は接続の現在の nick を先頭に置く形式です。

### 変換の内容

numeric 分類の各項目の判断を適用する。先頭パラメータ <client> の置き換えも含みます。

### 関連項目

- IRC リファレンス: Numeric Replies（numeric 応答の一般形）（基盤・書式・接続登録）

---

## Wildcard Expressions（ワイルドカード）
<!-- slug: core-wildcard -->
**分類:** BOT 運用 / 基盤・書式・接続登録
**区別:** 運用判断が要る

### 書式

```
  mask        =  *( nowild / noesc wildone / noesc wildmany )
  wildone     =  %x3F
  wildmany    =  %x2A
  nowild      =  %x01-29 / %x2B-3E / %x40-FF
                   ; any octet except NUL, "*", "?"
  noesc       =  %x01-5B / %x5D-FF
                   ; any octet except NUL and "\"

  matchone    =  %x01-FF
                   ; matches wildone
  matchmany   =  *matchone
                   ; matches wildmany
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継する
- サーバー発（上流 → BOT → 下流）: 中継する

### 根拠・理由

ワイルドカードはパラメータ値の表記であり、前方互換の対象です。判定への影響は小さいため運用として扱います。

### 変換の内容

マスクや検索条件のパラメータとしてそのまま中継する。

### 関連項目

- IRC リファレンス: Wildcard Expressions（ワイルドカード）（基盤・書式・接続登録）

---

## Connection Setup（接続）
<!-- slug: connection-setup -->
**分類:** BOT 運用 / 基盤・書式・接続登録
**区別:** 仕様から決まる

### 書式

```
Connection Setup（接続）
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継しない（終端する）
- サーバー発（上流 → BOT → 下流）: 中継しない（終端する）

### 根拠・理由

接続はクライアント・サーバー間のものであり、BOT が両側の端点になります。

### 変換の内容

TCP／TLS 接続は BOT で終端する。下流と上流で別々の接続を持ちます。

### 関連項目

- IRC リファレンス: Connection Setup（接続）（基盤・書式・接続登録）

---

## Server-to-Server Protocol Structure
<!-- slug: s2s-structure -->
**分類:** BOT 運用 / 基盤・書式・接続登録
**区別:** 仕様から決まる

### 書式

```
Server-to-Server Protocol Structure
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継しない
- サーバー発（上流 → BOT → 下流）: 中継しない

### 根拠・理由

modern はサーバー間プロトコルを実装依存として範囲外に置いています。

### 変換の内容

BOT はサーバーネットワークのノードではなく、サーバー間プロトコルに接続しません。

### 関連項目

- IRC リファレンス: Server-to-Server Protocol Structure（基盤・書式・接続登録）

---

## Connection Registration（接続登録）
<!-- slug: connection-registration -->
**分類:** BOT 運用 / 基盤・書式・接続登録
**区別:** 仕様から決まる

### 書式

```
Connection Registration（接続登録）
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継しない（終端する）
- サーバー発（上流 → BOT → 下流）: 生成する

### 根拠・理由

modern の Connection Registration は登録手順と完了時の numeric の順序を接続単位で定めています。

### 変換の内容

登録は両接続で別々に行う。下流の登録完了は BOT が下流向けの 001〜005 を生成して告げ、上流の登録結果は下流の成否に変換する。

### 関連項目

- IRC リファレンス: Connection Registration（接続登録）（基盤・書式・接続登録）
- JOIN コマンド（コマンド）
- PRIVMSG コマンド（コマンド）
- Capability Negotiation（能力交渉の概念）（基盤・書式・接続登録）
- CAP コマンド（コマンド）
- PASS コマンド（コマンド）
- NICK コマンド（コマンド）
- USER コマンド（コマンド）
- AUTHENTICATE コマンド（コマンド）
- PING コマンド（コマンド）
- PONG コマンド（コマンド）
- LUSERS コマンド（コマンド）
- MOTD コマンド（コマンド）
- MODE コマンド（コマンド）

---

## Feature Advertisement（機能広告）
<!-- slug: feature-advertisement -->
**分類:** BOT 運用 / 基盤・書式・接続登録
**区別:** 仕様から決まる

### 書式

```
Feature Advertisement（機能広告）
```

### 判断

- クライアント発（下流 → BOT → 上流）: なし
- サーバー発（上流 → BOT → 下流）: 変換する

### 根拠・理由

ISUPPORT 広告は接続単位です。

### 変換の内容

下流向けの 005 を BOT が生成する（ISUPPORT 項目を参照）。

### 関連項目

- IRC リファレンス: Feature Advertisement（機能広告）（基盤・書式・接続登録）

---

## Capability Negotiation（能力交渉の概念）
<!-- slug: cap-negotiation-concept -->
**分類:** BOT 運用 / 基盤・書式・接続登録
**区別:** 仕様から決まる

### 書式

```
Capability Negotiation（能力交渉の概念）
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継しない（終端する）
- サーバー発（上流 → BOT → 下流）: 生成する

### 根拠・理由

CAP 交渉は接続単位で登録を中断させる仕組みです。

### 変換の内容

CAP 交渉は両接続で別々に行う（capabilities 分類の各項目を参照）。

### 関連項目

- IRC リファレンス: Capability Negotiation（能力交渉の概念）（基盤・書式・接続登録）

---

## Servers（サーバー）
<!-- slug: concept-servers -->
**分類:** BOT 運用 / 基盤・書式・接続登録
**区別:** 運用判断が要る

### 書式

```
                           [ Server 15 ]  [ Server 13 ] [ Server 14 ]
                                 /                \         /
                                /                  \       /
        [ Server 11 ] ------ [ Server 1 ]       [ Server 12 ]
                              /        \          /
                             /          \        /
                  [ Server 2 ]          [ Server 3 ]
                    /       \                      \
                   /         \                      \
           [ Server 4 ]    [ Server 5 ]         [ Server 6 ]
            /    |    \                           /
           /     |     \                         /
          /      |      \____                   /
         /       |           \                 /
 [ Server 7 ] [ Server 8 ] [ Server 9 ]   [ Server 10 ]

                                  :
                               [ etc. ]
                                  :
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継しない
- サーバー発（上流 → BOT → 下流）: 中継しない

### 根拠・理由

これらはプロトコルの要素ではなく説明項目です。

### 変換の内容

概念・付録の項目であり、中継の対象ではありません。BOT の状態管理（casemapping 等）として実装時に参照します。

### 関連項目

- IRC リファレンス: Servers（サーバー）（基盤・書式・接続登録）
- AUTHENTICATE コマンド（コマンド）
- Services（サービス）（基盤・書式・接続登録）

---

## Clients（クライアント）
<!-- slug: concept-clients -->
**分類:** BOT 運用 / 基盤・書式・接続登録
**区別:** 運用判断が要る

### 書式

```
Clients（クライアント）
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継しない
- サーバー発（上流 → BOT → 下流）: 中継しない

### 根拠・理由

これらはプロトコルの要素ではなく説明項目です。

### 変換の内容

概念・付録の項目であり、中継の対象ではありません。BOT の状態管理（casemapping 等）として実装時に参照します。

### 関連項目

- IRC リファレンス: Clients（クライアント）（基盤・書式・接続登録）

---

## Services（サービス）
<!-- slug: concept-services -->
**分類:** BOT 運用 / 基盤・書式・接続登録
**区別:** 運用判断が要る

### 書式

```
Services（サービス）
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継しない
- サーバー発（上流 → BOT → 下流）: 中継しない

### 根拠・理由

これらはプロトコルの要素ではなく説明項目です。

### 変換の内容

概念・付録の項目であり、中継の対象ではありません。BOT の状態管理（casemapping 等）として実装時に参照します。

### 関連項目

- IRC リファレンス: Services（サービス）（基盤・書式・接続登録）

---

## Channels（チャンネル）
<!-- slug: concept-channels -->
**分類:** BOT 運用 / 基盤・書式・接続登録
**区別:** 運用判断が要る

### 書式

```
Channels（チャンネル）
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継しない
- サーバー発（上流 → BOT → 下流）: 中継しない

### 根拠・理由

これらはプロトコルの要素ではなく説明項目です。

### 変換の内容

概念・付録の項目であり、中継の対象ではありません。BOT の状態管理（casemapping 等）として実装時に参照します。

### 関連項目

- IRC リファレンス: Channels（チャンネル）（基盤・書式・接続登録）
- Feature Advertisement（機能広告）（基盤・書式・接続登録）
- Regular Channels（#）（基盤・書式・接続登録）
- Local Channels（&）（基盤・書式・接続登録）
- JOIN コマンド（コマンド）
- TOPIC コマンド（コマンド）
- CHANLIMIT パラメータ（ISUPPORT パラメータ）
- MOTD コマンド（コマンド）
- KICK コマンド（コマンド）
- MODE コマンド（コマンド）
- INVITE コマンド（コマンド）
- NAMES コマンド（コマンド）
- WHO コマンド（コマンド）
- WHOIS コマンド（コマンド）

---

## 一対一通信
<!-- slug: comm-one-to-one -->
**分類:** BOT 運用 / 基盤・書式・接続登録
**区別:** 混合（方向は仕様・具体は運用）

### 書式

```
一対一通信
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継する
- サーバー発（上流 → BOT → 下流）: 中継する

### 根拠・理由

通信形態とチャンネル種別はサーバーの配送規則であり、BOT はその規則の範囲で中継します。広告する種別は運用です。

### 変換の内容

通信の意味は上流サーバーの配送に従い中継する。チャンネル種別は下流の CHANTYPES 広告と合わせます。

### 関連項目

- IRC リファレンス: 一対一通信（基盤・書式・接続登録）

---

## 一対多通信
<!-- slug: comm-one-to-many -->
**分類:** BOT 運用 / 基盤・書式・接続登録
**区別:** 混合（方向は仕様・具体は運用）

### 書式

```
一対多通信
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継する
- サーバー発（上流 → BOT → 下流）: 中継する

### 根拠・理由

通信形態とチャンネル種別はサーバーの配送規則であり、BOT はその規則の範囲で中継します。広告する種別は運用です。

### 変換の内容

通信の意味は上流サーバーの配送に従い中継する。チャンネル種別は下流の CHANTYPES 広告と合わせます。

### 関連項目

- IRC リファレンス: 一対多通信（基盤・書式・接続登録）

---

## 一斉通信
<!-- slug: comm-one-to-all -->
**分類:** BOT 運用 / 基盤・書式・接続登録
**区別:** 混合（方向は仕様・具体は運用）

### 書式

```
一斉通信
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継する
- サーバー発（上流 → BOT → 下流）: 中継する

### 根拠・理由

通信形態とチャンネル種別はサーバーの配送規則であり、BOT はその規則の範囲で中継します。広告する種別は運用です。

### 変換の内容

通信の意味は上流サーバーの配送に従い中継する。チャンネル種別は下流の CHANTYPES 広告と合わせます。

### 関連項目

- IRC リファレンス: 一斉通信（基盤・書式・接続登録）

---

## Regular Channels（#）
<!-- slug: channel-regular -->
**分類:** BOT 運用 / 基盤・書式・接続登録
**区別:** 混合（方向は仕様・具体は運用）

### 書式

```
Regular Channels（#）
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継する
- サーバー発（上流 → BOT → 下流）: 中継する

### 根拠・理由

通信形態とチャンネル種別はサーバーの配送規則であり、BOT はその規則の範囲で中継します。広告する種別は運用です。

### 変換の内容

通信の意味は上流サーバーの配送に従い中継する。チャンネル種別は下流の CHANTYPES 広告と合わせます。

### 関連項目

- IRC リファレンス: Regular Channels（#）（基盤・書式・接続登録）
- Protected Topic Mode（モード・プレフィックス）
- No External Messages Mode（モード・プレフィックス）

---

## Local Channels（&）
<!-- slug: channel-local -->
**分類:** BOT 運用 / 基盤・書式・接続登録
**区別:** 混合（方向は仕様・具体は運用）

### 書式

```
Local Channels（&）
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継する
- サーバー発（上流 → BOT → 下流）: 中継する

### 根拠・理由

通信形態とチャンネル種別はサーバーの配送規則であり、BOT はその規則の範囲で中継します。広告する種別は運用です。

### 変換の内容

通信の意味は上流サーバーの配送に従い中継する。チャンネル種別は下流の CHANTYPES 広告と合わせます。

### 関連項目

- IRC リファレンス: Local Channels（&）（基盤・書式・接続登録）

---

## Character Encodings（付録）
<!-- slug: appendix-character-encodings -->
**分類:** BOT 運用 / 基盤・書式・接続登録
**区別:** 運用判断が要る

### 書式

```
Character Encodings（付録）
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継しない
- サーバー発（上流 → BOT → 下流）: 中継しない

### 根拠・理由

これらはプロトコルの要素ではなく説明項目です。

### 変換の内容

概念・付録の項目であり、中継の対象ではありません。BOT の状態管理（casemapping 等）として実装時に参照します。

### 関連項目

- IRC リファレンス: Character Encodings（付録）（基盤・書式・接続登録）

---

## Message Parsing and Assembly（付録）
<!-- slug: appendix-message-parsing -->
**分類:** BOT 運用 / 基盤・書式・接続登録
**区別:** 運用判断が要る

### 書式

```
Message Parsing and Assembly（付録）
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継しない
- サーバー発（上流 → BOT → 下流）: 中継しない

### 根拠・理由

これらはプロトコルの要素ではなく説明項目です。

### 変換の内容

概念・付録の項目であり、中継の対象ではありません。BOT の状態管理（casemapping 等）として実装時に参照します。

### 関連項目

- IRC リファレンス: Message Parsing and Assembly（付録）（基盤・書式・接続登録）

---

## Casemapping（付録）
<!-- slug: appendix-casemapping -->
**分類:** BOT 運用 / 基盤・書式・接続登録
**区別:** 運用判断が要る

### 書式

```
Casemapping（付録）
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継しない
- サーバー発（上流 → BOT → 下流）: 中継しない

### 根拠・理由

これらはプロトコルの要素ではなく説明項目です。

### 変換の内容

概念・付録の項目であり、中継の対象ではありません。BOT の状態管理（casemapping 等）として実装時に参照します。

### 関連項目

- IRC リファレンス: Casemapping（付録）（基盤・書式・接続登録）

---

## Obsolete Commands（付録）
<!-- slug: appendix-obsolete-commands -->
**分類:** BOT 運用 / 基盤・書式・接続登録
**区別:** 運用判断が要る

### 書式

```
Obsolete Commands（付録）
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継しない
- サーバー発（上流 → BOT → 下流）: 中継しない

### 根拠・理由

これらはプロトコルの要素ではなく説明項目です。

### 変換の内容

概念・付録の項目であり、中継の対象ではありません。BOT の状態管理（casemapping 等）として実装時に参照します。

### 関連項目

- IRC リファレンス: Obsolete Commands（付録）（基盤・書式・接続登録）

---

## Obsolete Numerics（付録）
<!-- slug: appendix-obsolete-numerics -->
**分類:** BOT 運用 / 基盤・書式・接続登録
**区別:** 運用判断が要る

### 書式

```
Obsolete Numerics（付録）
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継しない
- サーバー発（上流 → BOT → 下流）: 中継しない

### 根拠・理由

これらはプロトコルの要素ではなく説明項目です。

### 変換の内容

概念・付録の項目であり、中継の対象ではありません。BOT の状態管理（casemapping 等）として実装時に参照します。

### 関連項目

- IRC リファレンス: Obsolete Numerics（付録）（基盤・書式・接続登録）

---
