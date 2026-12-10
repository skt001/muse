# DCC

出典: 出典: <a href="https://www.rfc-editor.org/rfc/rfc1459.txt">RFC 1459</a>、<a href="https://www.rfc-editor.org/rfc/rfc2812.txt">RFC 2812</a>、<a href="https://modern.ircdocs.horse/">Modern IRC Client Protocol（modern.ircdocs.horse）</a>、<a href="https://ircv3.net/">IRCv3 仕様群（ircv3.net）</a>。このリファレンスは上記原典だけから組み立てたもので、仕様の意味は原典によります。原典に無い細部は補っていません。の各項目の出典欄を参照してください。
原典範囲: IRC リファレンス分類「DCC」（8 項目）。項目は原典の節の順序です。

## Architecture
<!-- slug: dcc-architecture -->
**分類:** DCC
**出典:** Modern IRC: DCC https://modern.ircdocs.horse/dcc#architecture

### 書式

```
Architecture
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

CTCP messages are used to initiate DCC sessions. Specifically, the `DCC` message is used to start and control DCC sessions.

This section details the types of DCC available, and how to open DCC sessions.

### 使用例

原典に記述例はありません。

### 関連項目

- なし

---

## DCC Query Syntax
<!-- slug: dcc-dcc-query-syntax -->
**分類:** DCC
**出典:** Modern IRC: DCC https://modern.ircdocs.horse/dcc#dcc-query-syntax

### 書式

```
DCC <type> <argument> <host> <port>
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

The initial CTCP `DCC` query message has this format:

`<type>` contains the type of DCC being initiated, such as `CHAT` or `SEND`. `<argument>` refers to a type-specific kind of argument, such as a filename. `<host>` represents to the IP address which should be connected to, and `<port>` refers to a valid port on which the connection should be established (the value of this parameter can also be `0`, in which case the rules below apply.

`<host>`, for legacy reasons, uses a ‘fun’ mixture of representations. For IPv4 hosts, this parameter is the string representation of the positive integer that is the IP address in network byte order (e.g. `127.0.0.1` is represented as `2130706433` in this param). For IPv6 hosts, clients instead support the standard, widely-implemented IPv6 hex representation separated by colons (e.g. `::1`).

Note that for DCC queries to work, the querying client MUST know its’ own public host address, or the address that the other client can use to access it. Clients have discovered this in various ways through the years, and this section doesn’t yet describe how to do so. However, clients `MUST NOT` try to discover this through the `RPL_WELCOME` numeric, as the prevalence of spoofed hostnames used today makes this infeasible on most public networks and introduces issues.

### 使用例

原典に記述例はありません。

### 関連項目

- なし

---

## Port 0
<!-- slug: dcc-port-0 -->
**分類:** DCC
**出典:** Modern IRC: DCC https://modern.ircdocs.horse/dcc#port-0

### 書式

```
Port 0
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

When port 0 is advertised on a DCC query, it signals that the sending client wishes to open a connection but cannot (or does not wish to) explicitly offer a listening port. This is commonly called Reverse DCC or Firewall-bypassing DCC (we refer to it as Reverse DCC in this document).

When a client receives a reverse DCC query, it means that the sending client wants the receiving client to establish the connection instead (with a valid port number in the `<port>` parameter). If the receiving client wishes to continue, they’ll send a request back to the client that originally sent them the query.

Reverse DCC interacts a bit strangely with the `RESUME` type, and is outlined below in the specific section.

### 使用例

原典に記述例はありません。

### 関連項目

- なし

---

## DCC CHAT
<!-- slug: dcc-dcc-chat -->
**分類:** DCC
**出典:** Modern IRC: DCC https://modern.ircdocs.horse/dcc#dcc-chat

### 書式

```
DCC CHAT
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

`CHAT` is used to establish chat sessions directly between clients. It should be noted that **plain DCC does not use any form of encryption and SHOULD be avoided.**

### 使用例

原典に記述例はありません。

### 関連項目

- なし

---

## DCC SEND
<!-- slug: dcc-dcc-send -->
**分類:** DCC
**出典:** Modern IRC: DCC https://modern.ircdocs.horse/dcc#dcc-send

### 書式

```
DCC SEND
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

`SEND` is used to send another client a given file. This is done directly between clients to avoid the overhead of having to transfer files through the IRC server. It should be noted that **plain DCC does not use any form of encryption and SHOULD be avoided.**

### 使用例

原典に記述例はありません。

### 関連項目

- なし

---

## DCC RESUME
<!-- slug: dcc-dcc-resume -->
**分類:** DCC
**出典:** Modern IRC: DCC https://modern.ircdocs.horse/dcc#dcc-resume

### 書式

```
DCC RESUME
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

This section is not yet written.

### 使用例

原典に記述例はありません。

### 関連項目

- なし

---

## DCC ACCEPT
<!-- slug: dcc-dcc-accept -->
**分類:** DCC
**出典:** Modern IRC: DCC https://modern.ircdocs.horse/dcc#dcc-accept

### 書式

```
DCC ACCEPT
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

This section is not yet written.

### 使用例

原典に記述例はありません。

### 関連項目

- なし

---

## Secure DCC (SDCC)
<!-- slug: dcc-secure-dcc-sdcc -->
**分類:** DCC
**出典:** Modern IRC: DCC https://modern.ircdocs.horse/dcc#secure-dcc-sdcc

### 書式

```
Secure DCC (SDCC)
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

In this method, the verb `SCHAT` is used instead of `CHAT` and `SSEND` is used instead of `SEND`. When using secure DCC, the direct TCP connection uses TLS rather than plaintext.

Although it uses TLS, the certificate on either side is not verified in any way, which means this is still not secure by today’s standards. However, it can help protect against dragnet data collection so it’s still a definite step up from regular plaintext DCC.

### 使用例

原典に記述例はありません。

### 関連項目

- なし

---
