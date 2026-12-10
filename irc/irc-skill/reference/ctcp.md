# CTCP

出典: 出典: <a href="https://www.rfc-editor.org/rfc/rfc1459.txt">RFC 1459</a>、<a href="https://www.rfc-editor.org/rfc/rfc2812.txt">RFC 2812</a>、<a href="https://modern.ircdocs.horse/">Modern IRC Client Protocol（modern.ircdocs.horse）</a>、<a href="https://ircv3.net/">IRCv3 仕様群（ircv3.net）</a>。このリファレンスは上記原典だけから組み立てたもので、仕様の意味は原典によります。原典に無い細部は補っていません。の各項目の出典欄を参照してください。
原典範囲: IRC リファレンス分類「CTCP」（13 項目）。項目は原典の節の順序です。

## Message Syntax
<!-- slug: ctcp-message-syntax -->
**分類:** CTCP
**出典:** Modern IRC: CTCP https://modern.ircdocs.horse/ctcp

### 書式

```
  delim   = %x01

  command = 1*( %x02-09 / %x0B-0C / %x0E-1F / %x21-FF )
                ; any octet except NUL, delim, CR, LF, and " "

  params  = 1*( %x02-09 / %x0B-0C / %x0E-FF )
                ; any octet except NUL, delim, CR, and LF

  body    = delim command [ SPACE params ] [ delim ]
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

The `PRIVMSG` and `NOTICE` messages are used to transmit CTCP frames. To create a CTCP message, you simply replace the body (i.e. the `<text to be sent>`) of a `PRIVMSG` / `NOTICE` with the following:

The final `<delim>` MUST be sent, but parsers SHOULD accept incoming messages which lack it (particularly for `CTCP ACTION`). This is due to how some software incorrectly implements message splitting.

CTCP queries are sent with `PRIVMSG`, and replies are sent with `NOTICE`. In addition, CTCP queries sent to channels always generate private replies.

Here are two examples of CTCP queries and replies:

### 使用例

```
  :dx PRIVMSG SaberUK :\x01VERSION\x01
  :SaberUK NOTICE dx :\x01VERSION Snak for Macintosh 4.13 English\x01

  :mt PRIVMSG #ircv3 :\x01PING 1473523796 918320\x01
  :Jobe NOTICE mt :\x01PING 1473523796 918320\x01
```

### 関連項目

- なし

---

## Message Types
<!-- slug: ctcp-message-types -->
**分類:** CTCP
**出典:** Modern IRC: CTCP https://modern.ircdocs.horse/ctcp

### 書式

```
Message Types
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

CTCP messages generally take on one of these types. These message types are defined here for informational purposes only (to simplify understanding), and aren’t specified or differentiated by the protocol itself.

Generally, channel-directed CTCPs should never cause an error reply.

### 使用例

原典に記述例はありません。

### 関連項目

- なし

---

## ACTION
<!-- slug: ctcp-action -->
**分類:** CTCP
**出典:** Modern IRC: CTCP https://modern.ircdocs.horse/ctcp

### 書式

```
  Type:    Extended Formatting
  Params:  ACTION <text>
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

This extended formatting message shows that `<text>` should be displayed as a third-person *action* or *emote*; in clients, it’s generally activated with the command `/me`.

`ACTION` is universally implemented and very commonly used. Clients MUST implement this CTCP message.

*Example:*

### 使用例

```
  Raw:        :dan!user@host PRIVMSG #ircv3 :\x01ACTION writes a specification\x01

  Formatted:  * dan writes a specification
```

### 関連項目

- なし

---

## CLIENTINFO
<!-- slug: ctcp-clientinfo -->
**分類:** CTCP
**出典:** Modern IRC: CTCP https://modern.ircdocs.horse/ctcp

### 書式

```
  Type:   Metadata Query
  Reply:  CLIENTINFO <token>{ <token>}
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

This metadata query returns a list of the CTCP messages that this client supports and implements.

`CLIENTINFO` is widely implemented. Clients SHOULD implement this CTCP message.

*Example:*

### 使用例

```
  Query:     CLIENTINFO
  Response:  CLIENTINFO ACTION DCC CLIENTINFO FINGER PING SOURCE TIME USERINFO VERSION
```

### 関連項目

- なし

---

## FINGER
<!-- slug: ctcp-finger -->
**分類:** CTCP
**出典:** Modern IRC: CTCP https://modern.ircdocs.horse/ctcp

### 書式

```
  Type:   Metadata Query
  Reply:  FINGER <info>
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

This metadata query returns miscellaneous info about the user, typically the same information that’s held in their `realname` field.

However, some implementations return the client name and version instead.

`FINGER` is widely implemented, but largely obsolete. Clients MAY implement this CTCP message.

*Example:*

### 使用例

```
  Query:     FINGER
  Response:  FINGER WeeChat 1.5
```

### 関連項目

- なし

---

## PING
<!-- slug: ctcp-ping -->
**分類:** CTCP
**出典:** Modern IRC: CTCP https://modern.ircdocs.horse/ctcp

### 書式

```
  Type:    Extended Query
  Params:  PING <info>
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

This extended query is used to confirm reachability with other clients and to check latency. When receiving a CTCP PING, the reply must contain exactly the same parameters as the original query.

`PING` is universally implemented. Clients MUST implement this CTCP message.

*Example:*

### 使用例

```
  Query:     PING 1473523721 662865
  Response:  PING 1473523721 662865
  
  Query:     PING foo bar baz
  Response:  PING foo bar baz
```

### 関連項目

- なし

---

## SOURCE
<!-- slug: ctcp-source -->
**分類:** CTCP
**出典:** Modern IRC: CTCP https://modern.ircdocs.horse/ctcp

### 書式

```
  Type:   Metadata Query
  Reply:  SOURCE <info>
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

This metadata query is used to return the location of the source code for the client.

`SOURCE` is rarely implemented. Clients MAY implement this CTCP message.

*Example:*

### 使用例

```
  Query:     SOURCE
  Response:  SOURCE https://weechat.org/download
```

### 関連項目

- なし

---

## TIME
<!-- slug: ctcp-time -->
**分類:** CTCP
**出典:** Modern IRC: CTCP https://modern.ircdocs.horse/ctcp

### 書式

```
  Type:    Extended Query
  Params:  TIME <timestring>
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

This extended query is used to return the client’s local time in an unspecified human-readable format. We recommend ISO 8601 format, but raw `ctime()` output appears to be the most common in practice.

New implementations SHOULD default to UTC time for privacy reasons.

`TIME` is almost universally implemented. Clients SHOULD implement this CTCP message.

*Example:*

### 使用例

```
  Query:     TIME
  Response:  TIME 2016-09-26T00:45:36Z
```

### 関連項目

- なし

---

## VERSION
<!-- slug: ctcp-version -->
**分類:** CTCP
**出典:** Modern IRC: CTCP https://modern.ircdocs.horse/ctcp

### 書式

```
  Type:   Metadata Query
  Reply:  VERSION <verstring>
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

This metadata query is used to return the name and version of the client software in use. There is no specified format for the version string.

`VERSION` is universally implemented. Clients MUST implement this CTCP message.

*Example:*

### 使用例

```
  Query:     VERSION
  Response:  VERSION WeeChat 1.5-rc2 (git: v1.5-rc2-1-gc1441b1) (Apr 25 2016)
```

### 関連項目

- なし

---

## USERINFO
<!-- slug: ctcp-userinfo -->
**分類:** CTCP
**出典:** Modern IRC: CTCP https://modern.ircdocs.horse/ctcp

### 書式

```
  Type:   Metadata Query
  Reply:  USERINFO <info>
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

This metadata query returns miscellaneous info about the user, typically the same information that’s held in their `realname` field.

However, some implementations return `<nickname> (<realname>)` instead.

`USERINFO` is widely implemented, but largely obsolete. Clients MAY implement this CTCP message.

*Example:*

### 使用例

```
  Query:     USERINFO
  Response:  USERINFO fred (Fred Foobar)
```

### 関連項目

- なし

---

## DCC
<!-- slug: ctcp-dcc -->
**分類:** CTCP
**出典:** Modern IRC: CTCP https://modern.ircdocs.horse/ctcp

### 書式

```
  Type:    Extended Query
  Params:  DCC <type> <argument> <address> <port>
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

DCC (Direct Client-to-Client) is used to setup and control connections that go directly between clients, bypassing the IRC server. This is typically used for features that require a large amount of traffic between clients or simply wish to bypass the server itself such as file transfer, direct chat, and voice messages.

Properly implementing the various DCC types requires a document all of its own, and are not described here. 

`DCC` is widely implemented. Clients MAY implement this CTCP message.

### 使用例

原典に記述例はありません。

### 関連項目

- なし

---

## Metadata Query
<!-- slug: ctcp-metadata-query -->
**分類:** CTCP
**出典:** Modern IRC: CTCP https://modern.ircdocs.horse/ctcp

### 書式

```
  :dx PRIVMSG SaberUK :\x01VERSION\x01
  :SaberUK NOTICE dx :\x01VERSION Your Mother 6.9\x01
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

This type of CTCP is used to provide *static* information about the target client, user or connection.

This CTCP takes the form of a query and a response (as a `PRIVMSG` and `NOTICE`, respectively). Due to how bouncers interact with multiple clients, there may sometimes be multiple responses to queries.

Metadata queries MUST NOT require the recipient to implement any side effects (beyond sending the reply itself); if a CTCP message causes side effects by design, it should be categorized as an extended query instead.

**Example:**

### 使用例

原典に記述例はありません。

### 関連項目

- なし

---

## Extended Query
<!-- slug: ctcp-extended-query -->
**分類:** CTCP
**出典:** Modern IRC: CTCP https://modern.ircdocs.horse/ctcp

### 書式

```
  :mt PRIVMSG #ircv3 :\x01PING 1473523796 918320\x01
  :Jobe NOTICE mt :\x01PING 1473523796 918320\x01
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

This type of CTCP is used to provide *dynamic* information or invoke actions from the client.

This CTCP takes the form of a query and a response (as a `PRIVMSG` and `NOTICE`, respectively).

Queries sent to a channel always generate private replies.

**Example:**

### 使用例

原典に記述例はありません。

### 関連項目

- なし

---
