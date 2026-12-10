# BOT 運用: CTCP

出典の原典規定は各項目の「根拠・理由」を参照してください。対応する要素の説明は IRC リファレンス側の同名項目にあります。
対象: BOT 運用分類「CTCP」（13 項目）。

## Message Syntax
<!-- slug: ctcp-message-syntax -->
**分類:** BOT 運用 / CTCP
**区別:** 混合（方向は仕様・具体は運用）

### 書式

```
  delim   = %x01

  command = 1*( %x02-09 / %x0B-0C / %x0E-1F / %x21-FF )
                ; any octet except NUL, delim, CR, LF, and " "

  params  = 1*( %x02-09 / %x0B-0C / %x0E-FF )
                ; any octet except NUL, delim, CR, and LF

  body    = delim command [ SPACE params ] [ delim ]
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継する
- サーバー発（上流 → BOT → 下流）: 中継する

### 根拠・理由

ctcp 仕様はメッセージタイプとして PRIVMSG 経路での配送を定めます。BOT が応答するかは運用です。

### 変換の内容

CTCP は PRIVMSG・NOTICE の本文（\x01 で囲む形式）として配送されるため、本文の中継に従います。BOT 自身が CTCP に応答する場合は終端します。

### 関連項目

- IRC リファレンス: Message Syntax（CTCP）

---

## Message Types
<!-- slug: ctcp-message-types -->
**分類:** BOT 運用 / CTCP
**区別:** 混合（方向は仕様・具体は運用）

### 書式

```
Message Types
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継する
- サーバー発（上流 → BOT → 下流）: 中継する

### 根拠・理由

ctcp 仕様はメッセージタイプとして PRIVMSG 経路での配送を定めます。BOT が応答するかは運用です。

### 変換の内容

CTCP は PRIVMSG・NOTICE の本文（\x01 で囲む形式）として配送されるため、本文の中継に従います。BOT 自身が CTCP に応答する場合は終端します。

### 関連項目

- IRC リファレンス: Message Types（CTCP）

---

## ACTION
<!-- slug: ctcp-action -->
**分類:** BOT 運用 / CTCP
**区別:** 混合（方向は仕様・具体は運用）

### 書式

```
  Type:    Extended Formatting
  Params:  ACTION <text>
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継する
- サーバー発（上流 → BOT → 下流）: 中継する

### 根拠・理由

ctcp 仕様はメッセージタイプとして PRIVMSG 経路での配送を定めます。BOT が応答するかは運用です。

### 変換の内容

CTCP は PRIVMSG・NOTICE の本文（\x01 で囲む形式）として配送されるため、本文の中継に従います。BOT 自身が CTCP に応答する場合は終端します。

### 関連項目

- IRC リファレンス: ACTION（CTCP）

---

## CLIENTINFO
<!-- slug: ctcp-clientinfo -->
**分類:** BOT 運用 / CTCP
**区別:** 混合（方向は仕様・具体は運用）

### 書式

```
  Type:   Metadata Query
  Reply:  CLIENTINFO <token>{ <token>}
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継する
- サーバー発（上流 → BOT → 下流）: 中継する

### 根拠・理由

ctcp 仕様はメッセージタイプとして PRIVMSG 経路での配送を定めます。BOT が応答するかは運用です。

### 変換の内容

CTCP は PRIVMSG・NOTICE の本文（\x01 で囲む形式）として配送されるため、本文の中継に従います。BOT 自身が CTCP に応答する場合は終端します。

### 関連項目

- IRC リファレンス: CLIENTINFO（CTCP）

---

## FINGER
<!-- slug: ctcp-finger -->
**分類:** BOT 運用 / CTCP
**区別:** 混合（方向は仕様・具体は運用）

### 書式

```
  Type:   Metadata Query
  Reply:  FINGER <info>
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継する
- サーバー発（上流 → BOT → 下流）: 中継する

### 根拠・理由

ctcp 仕様はメッセージタイプとして PRIVMSG 経路での配送を定めます。BOT が応答するかは運用です。

### 変換の内容

CTCP は PRIVMSG・NOTICE の本文（\x01 で囲む形式）として配送されるため、本文の中継に従います。BOT 自身が CTCP に応答する場合は終端します。

### 関連項目

- IRC リファレンス: FINGER（CTCP）

---

## PING
<!-- slug: ctcp-ping -->
**分類:** BOT 運用 / CTCP
**区別:** 混合（方向は仕様・具体は運用）

### 書式

```
  Type:    Extended Query
  Params:  PING <info>
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継する
- サーバー発（上流 → BOT → 下流）: 中継する

### 根拠・理由

ctcp 仕様はメッセージタイプとして PRIVMSG 経路での配送を定めます。BOT が応答するかは運用です。

### 変換の内容

CTCP は PRIVMSG・NOTICE の本文（\x01 で囲む形式）として配送されるため、本文の中継に従います。BOT 自身が CTCP に応答する場合は終端します。

### 関連項目

- IRC リファレンス: PING（CTCP）

---

## SOURCE
<!-- slug: ctcp-source -->
**分類:** BOT 運用 / CTCP
**区別:** 混合（方向は仕様・具体は運用）

### 書式

```
  Type:   Metadata Query
  Reply:  SOURCE <info>
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継する
- サーバー発（上流 → BOT → 下流）: 中継する

### 根拠・理由

ctcp 仕様はメッセージタイプとして PRIVMSG 経路での配送を定めます。BOT が応答するかは運用です。

### 変換の内容

CTCP は PRIVMSG・NOTICE の本文（\x01 で囲む形式）として配送されるため、本文の中継に従います。BOT 自身が CTCP に応答する場合は終端します。

### 関連項目

- IRC リファレンス: SOURCE（CTCP）

---

## TIME
<!-- slug: ctcp-time -->
**分類:** BOT 運用 / CTCP
**区別:** 混合（方向は仕様・具体は運用）

### 書式

```
  Type:    Extended Query
  Params:  TIME <timestring>
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継する
- サーバー発（上流 → BOT → 下流）: 中継する

### 根拠・理由

ctcp 仕様はメッセージタイプとして PRIVMSG 経路での配送を定めます。BOT が応答するかは運用です。

### 変換の内容

CTCP は PRIVMSG・NOTICE の本文（\x01 で囲む形式）として配送されるため、本文の中継に従います。BOT 自身が CTCP に応答する場合は終端します。

### 関連項目

- IRC リファレンス: TIME（CTCP）

---

## VERSION
<!-- slug: ctcp-version -->
**分類:** BOT 運用 / CTCP
**区別:** 混合（方向は仕様・具体は運用）

### 書式

```
  Type:   Metadata Query
  Reply:  VERSION <verstring>
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継する
- サーバー発（上流 → BOT → 下流）: 中継する

### 根拠・理由

ctcp 仕様はメッセージタイプとして PRIVMSG 経路での配送を定めます。BOT が応答するかは運用です。

### 変換の内容

CTCP は PRIVMSG・NOTICE の本文（\x01 で囲む形式）として配送されるため、本文の中継に従います。BOT 自身が CTCP に応答する場合は終端します。

### 関連項目

- IRC リファレンス: VERSION（CTCP）

---

## USERINFO
<!-- slug: ctcp-userinfo -->
**分類:** BOT 運用 / CTCP
**区別:** 混合（方向は仕様・具体は運用）

### 書式

```
  Type:   Metadata Query
  Reply:  USERINFO <info>
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継する
- サーバー発（上流 → BOT → 下流）: 中継する

### 根拠・理由

ctcp 仕様はメッセージタイプとして PRIVMSG 経路での配送を定めます。BOT が応答するかは運用です。

### 変換の内容

CTCP は PRIVMSG・NOTICE の本文（\x01 で囲む形式）として配送されるため、本文の中継に従います。BOT 自身が CTCP に応答する場合は終端します。

### 関連項目

- IRC リファレンス: USERINFO（CTCP）

---

## DCC
<!-- slug: ctcp-dcc -->
**分類:** BOT 運用 / CTCP
**区別:** 混合（方向は仕様・具体は運用）

### 書式

```
  Type:    Extended Query
  Params:  DCC <type> <argument> <address> <port>
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継する
- サーバー発（上流 → BOT → 下流）: 中継する

### 根拠・理由

ctcp 仕様はメッセージタイプとして PRIVMSG 経路での配送を定めます。BOT が応答するかは運用です。

### 変換の内容

CTCP は PRIVMSG・NOTICE の本文（\x01 で囲む形式）として配送されるため、本文の中継に従います。BOT 自身が CTCP に応答する場合は終端します。

### 関連項目

- IRC リファレンス: DCC（CTCP）

---

## Metadata Query
<!-- slug: ctcp-metadata-query -->
**分類:** BOT 運用 / CTCP
**区別:** 混合（方向は仕様・具体は運用）

### 書式

```
  :dx PRIVMSG SaberUK :\x01VERSION\x01
  :SaberUK NOTICE dx :\x01VERSION Your Mother 6.9\x01
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継する
- サーバー発（上流 → BOT → 下流）: 中継する

### 根拠・理由

ctcp 仕様はメッセージタイプとして PRIVMSG 経路での配送を定めます。BOT が応答するかは運用です。

### 変換の内容

CTCP は PRIVMSG・NOTICE の本文（\x01 で囲む形式）として配送されるため、本文の中継に従います。BOT 自身が CTCP に応答する場合は終端します。

### 関連項目

- IRC リファレンス: Metadata Query（CTCP）

---

## Extended Query
<!-- slug: ctcp-extended-query -->
**分類:** BOT 運用 / CTCP
**区別:** 混合（方向は仕様・具体は運用）

### 書式

```
  :mt PRIVMSG #ircv3 :\x01PING 1473523796 918320\x01
  :Jobe NOTICE mt :\x01PING 1473523796 918320\x01
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継する
- サーバー発（上流 → BOT → 下流）: 中継する

### 根拠・理由

ctcp 仕様はメッセージタイプとして PRIVMSG 経路での配送を定めます。BOT が応答するかは運用です。

### 変換の内容

CTCP は PRIVMSG・NOTICE の本文（\x01 で囲む形式）として配送されるため、本文の中継に従います。BOT 自身が CTCP に応答する場合は終端します。

### 関連項目

- IRC リファレンス: Extended Query（CTCP）

---
