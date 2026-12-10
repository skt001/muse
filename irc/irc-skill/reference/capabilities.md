# CAP 能力

出典: 出典: <a href="https://www.rfc-editor.org/rfc/rfc1459.txt">RFC 1459</a>、<a href="https://www.rfc-editor.org/rfc/rfc2812.txt">RFC 2812</a>、<a href="https://modern.ircdocs.horse/">Modern IRC Client Protocol（modern.ircdocs.horse）</a>、<a href="https://ircv3.net/">IRCv3 仕様群（ircv3.net）</a>。このリファレンスは上記原典だけから組み立てたもので、仕様の意味は原典によります。原典に無い細部は補っていません。の各項目の出典欄を参照してください。
原典範囲: IRC リファレンス分類「CAP 能力」（32 項目）。項目は原典の節の順序です。

## CAP: account-notify
<!-- slug: cap-account-notify -->
**分類:** CAP 能力
**能力名:** account-notify
**定義仕様:** account-notify Extension
**出典:** IRCv3: account-notify Extension https://ircv3.net/specs/extensions/account-notify

### 書式

```
account-notify
```

### 引数

能力名は CAP LS / CAP REQ 等のパラメータとして指定します。書式は CAP コマンドの項目を参照してください。

### 説明

The account-notify client capability allows a client to be notified
when a client’s account name changes.  This capability MUST be
referred to as ‘account-notify’ at capability negotiation time.

Enable the “account-notify” capability at capability negotiation time
during the login handshake.

### 使用例

原典に記述例はありません。

### 関連項目

- account-notify Extension（IRCv3 拡張仕様）
- CAP コマンド（コマンド）
- Capability Negotiation（能力交渉の概念）（基盤・書式・接続登録）

---

## CAP: account-tag
<!-- slug: cap-account-tag -->
**分類:** CAP 能力
**能力名:** account-tag
**定義仕様:** account-tag Extension
**出典:** IRCv3: account-tag Extension https://ircv3.net/specs/extensions/account-tag

### 書式

```
account-tag
```

### 引数

能力名は CAP LS / CAP REQ 等のパラメータとして指定します。書式は CAP コマンドの項目を参照してください。

### 説明

The `account-tag` capability causes the server to add a message tag containing
the command sender’s services account to commands sent to the client that has
requested this capability. It supersedes the `identify-msg` extension.

### 使用例

原典に記述例はありません。

### 関連項目

- account-tag Extension（IRCv3 拡張仕様）
- CAP コマンド（コマンド）
- Capability Negotiation（能力交渉の概念）（基盤・書式・接続登録）

---

## CAP: away-notify
<!-- slug: cap-away-notify -->
**分類:** CAP 能力
**能力名:** away-notify
**定義仕様:** away-notify Extension
**出典:** IRCv3: away-notify Extension https://ircv3.net/specs/extensions/away-notify

### 書式

```
away-notify
```

### 引数

能力名は CAP LS / CAP REQ 等のパラメータとして指定します。書式は CAP コマンドの項目を参照してください。

### 説明

The away-notify client capability allows a client to specify that it
would like to be notified when users are marked/unmarked as away. This
capability is referred to as ‘away-notify’ at capability negotiation
time.

This capability is designed to replace polling of WHO as a more
efficient method of tracking the away state of users in a channel. The
away-notify capability both conserves bandwidth as WHO requests are
not continually sent and allows the client to be notified immediately
upon a user setting, changing or removing their away state (as opposed to when
WHO is next polled).

### 使用例

原典に記述例はありません。

### 関連項目

- away-notify Extension（IRCv3 拡張仕様）
- CAP コマンド（コマンド）
- Capability Negotiation（能力交渉の概念）（基盤・書式・接続登録）

---

## CAP: batch
<!-- slug: cap-batch -->
**分類:** CAP 能力
**能力名:** batch
**定義仕様:** batch Extension
**出典:** IRCv3: batch Extension https://ircv3.net/specs/extensions/batch

### 書式

```
batch
```

### 引数

能力名は CAP LS / CAP REQ 等のパラメータとして指定します。書式は CAP コマンドの項目を参照してください。

### 説明

This client capability MUST be named `batch`.

While batch types are similar to capabilities in this aspect, unlike
capabilities, batch types are not advertised by servers nor explicitly
requested by clients.

### 使用例

```
:irc.host BATCH +yXNAbvnRHTRBv netsplit irc.hub other.host
@batch=yXNAbvnRHTRBv :aji!a@a QUIT :irc.hub other.host
@batch=yXNAbvnRHTRBv :nenolod!a@a QUIT :irc.hub other.host
:nick!user@host PRIVMSG #channel :This is not in batch, so processed immediately
@batch=yXNAbvnRHTRBv :jilles!a@a QUIT :irc.hub other.host
:irc.host BATCH -yXNAbvnRHTRBv
```

```
:irc.host BATCH +1 example.com/foo
@batch=1 :nick!user@host PRIVMSG #channel :Message 1
:irc.host BATCH +2 example.com/foo
@batch=1 :nick!user@host PRIVMSG #channel :Message 2
@batch=2 :nick!user@host PRIVMSG #channel :Message 4
@batch=1 :nick!user@host PRIVMSG #channel :Message 3
:irc.host BATCH -1
@batch=2 :nick!user@host PRIVMSG #channel :Message 5
:irc.host BATCH -2
```

### 関連項目

- batch Extension（IRCv3 拡張仕様）
- CAP コマンド（コマンド）
- Capability Negotiation（能力交渉の概念）（基盤・書式・接続登録）

---

## CAP: chghost
<!-- slug: cap-chghost -->
**分類:** CAP 能力
**能力名:** chghost
**定義仕様:** chghost Extension
**出典:** IRCv3: chghost Extension https://ircv3.net/specs/extensions/chghost

### 書式

```
chghost
```

### 引数

能力名は CAP LS / CAP REQ 等のパラメータとして指定します。書式は CAP コマンドの項目を参照してください。

### 説明

The `chghost` capability allows servers to send a notification when clients change their username or host. This mechanism avoids simulating a reconnect of the client. This is useful for servers that implement virtual hosts or cloaks, and helps to reduce clutter in client UI.

When a client username or host is changed, servers MUST send the `CHGHOST` message to other clients who share channels with the target client and who have enabled the `chghost` capability. Servers SHOULD also send the `CHGHOST` message to the client whose own username or host changed, if that client also supports the `chghost` capability.

### 使用例

原典に記述例はありません。

### 関連項目

- chghost Extension（IRCv3 拡張仕様）
- CAP コマンド（コマンド）
- Capability Negotiation（能力交渉の概念）（基盤・書式・接続登録）

---

## CAP: echo-message
<!-- slug: cap-echo-message -->
**分類:** CAP 能力
**能力名:** echo-message
**定義仕様:** echo-message Extension
**出典:** IRCv3: echo-message Extension https://ircv3.net/specs/extensions/echo-message

### 書式

```
echo-message
```

### 引数

能力名は CAP LS / CAP REQ 等のパラメータとして指定します。書式は CAP コマンドの項目を参照してください。

### 説明

This client capability MUST be named `echo-message`.

In the following examples, `example!ex@example.com` presents a client
that has enabled the `echo-message` capability.

### 使用例

原典に記述例はありません。

### 関連項目

- echo-message Extension（IRCv3 拡張仕様）
- CAP コマンド（コマンド）
- Capability Negotiation（能力交渉の概念）（基盤・書式・接続登録）

---

## CAP: extended-join
<!-- slug: cap-extended-join -->
**分類:** CAP 能力
**能力名:** extended-join
**定義仕様:** extended-join Extension
**出典:** IRCv3: extended-join Extension https://ircv3.net/specs/extensions/extended-join

### 書式

```
extended-join
```

### 引数

能力名は CAP LS / CAP REQ 等のパラメータとして指定します。書式は CAP コマンドの項目を参照してください。

### 説明

The extended-join capability extends the JOIN message to include the
account name, or a placeholder if the user hasn’t identified with
services. This capability MUST be referred to as ‘extended-join’ at
capability negotiation time.

### 使用例

原典に記述例はありません。

### 関連項目

- extended-join Extension（IRCv3 拡張仕様）
- CAP コマンド（コマンド）
- Capability Negotiation（能力交渉の概念）（基盤・書式・接続登録）

---

## CAP: invite-notify
<!-- slug: cap-invite-notify -->
**分類:** CAP 能力
**能力名:** invite-notify
**定義仕様:** invite-notify Extension
**出典:** IRCv3: invite-notify Extension https://ircv3.net/specs/extensions/invite-notify

### 書式

```
invite-notify
```

### 引数

能力名は CAP LS / CAP REQ 等のパラメータとして指定します。書式は CAP コマンドの項目を参照してください。

### 説明

The `invite-notify` client capability allows a client to specify that it
would like to be notified when users are invited to channels.

This client capability MUST be named `invite-notify`.

### 使用例

原典に記述例はありません。

### 関連項目

- invite-notify Extension（IRCv3 拡張仕様）
- CAP コマンド（コマンド）
- Capability Negotiation（能力交渉の概念）（基盤・書式・接続登録）

---

## CAP: labeled-response
<!-- slug: cap-labeled-response -->
**分類:** CAP 能力
**能力名:** labeled-response
**定義仕様:** Labeled Responses
**出典:** IRCv3: Labeled Responses https://ircv3.net/specs/extensions/labeled-response

### 書式

```
labeled-response
```

### 引数

能力名は CAP LS / CAP REQ 等のパラメータとして指定します。書式は CAP コマンドの項目を参照してください。

### 説明

This specification adds the `labeled-response` capability.

### 使用例

```
Client: @label=mGhe5V7RTV WHOIS nick
Server: @label=mGhe5V7RTV :irc.example.com BATCH +NMzYSq45x labeled-response
Server: @batch=NMzYSq45x :irc.example.com 311 client nick ~ident host * :Name
...
Server: @batch=NMzYSq45x :irc.example.com 318 client nick :End of /WHOIS list.
Server: :irc.example.com BATCH -NMzYSq45x
```

### 関連項目

- Labeled Responses（IRCv3 拡張仕様）
- CAP コマンド（コマンド）
- Capability Negotiation（能力交渉の概念）（基盤・書式・接続登録）

---

## CAP: message-tags
<!-- slug: cap-message-tags -->
**分類:** CAP 能力
**能力名:** message-tags
**定義仕様:** Message Tags
**出典:** IRCv3: Message Tags https://ircv3.net/specs/extensions/message-tags

### 書式

```
message-tags
```

### 引数

能力名は CAP LS / CAP REQ 等のパラメータとして指定します。書式は CAP コマンドの項目を参照してください。

### 説明

The `message-tags` capability allows clients to indicate support for
receiving any well-formed tag, whether or not it is recognised or used. It also frees servers from having to filter individual message tags for each client response.

The `message-tags` capability is the only guarantee that an implementation supports the full tag format. Following the robustness principle, implementations that use tags MUST support the full message tag format. However, implementations SHOULD NOT assume support for all tags when an individual tag capability is negotiated.

### 使用例

原典に記述例はありません。

### 関連項目

- Message Tags（IRCv3 拡張仕様）
- CAP コマンド（コマンド）
- Capability Negotiation（能力交渉の概念）（基盤・書式・接続登録）

---

## CAP: multi-prefix
<!-- slug: cap-multi-prefix -->
**分類:** CAP 能力
**能力名:** multi-prefix
**定義仕様:** multi-prefix Extension
**出典:** IRCv3: multi-prefix Extension https://ircv3.net/specs/extensions/multi-prefix

### 書式

```
multi-prefix
```

### 引数

能力名は CAP LS / CAP REQ 等のパラメータとして指定します。書式は CAP コマンドの項目を参照してください。

### 説明

When requested, the multi-prefix client capability will cause the IRC server to send
all possible prefixes which apply to a user in NAMES, WHO and WHOIS output.

### 使用例

原典に記述例はありません。

### 関連項目

- multi-prefix Extension（IRCv3 拡張仕様）
- CAP コマンド（コマンド）
- Capability Negotiation（能力交渉の概念）（基盤・書式・接続登録）

---

## CAP: sasl
<!-- slug: cap-sasl -->
**分類:** CAP 能力
**能力名:** sasl
**定義仕様:** IRCv3.1 SASL Authentication
**出典:** IRCv3: IRCv3.1 SASL Authentication https://ircv3.net/specs/extensions/sasl-3.1

### 書式

```
sasl
```

### 引数

能力名は CAP LS / CAP REQ 等のパラメータとして指定します。書式は CAP コマンドの項目を参照してください。

### 説明

Support for SASL authentication is indicated with the “sasl” capability.
The client MUST enable the sasl capability before using the AUTHENTICATE
command defined by this specification.

The AUTHENTICATE command MUST be used before registration is complete and
with the sasl capability enabled. To enforce the former, it is RECOMMENDED
to only send CAP END when the SASL exchange is completed or needs to be
aborted. Clients SHOULD be prepared for timeouts at all times during the SASL
authentication.

### 使用例

```
C: CAP REQ :sasl
C: NICK jilles
C: USER jilles cheetah.stack.nl 1 :Jilles Tjoelker
S: NOTICE AUTH :*** Processing connection to jaguar.test
S: NOTICE AUTH :*** Looking up your hostname...
S: NOTICE AUTH :*** Checking Ident
S: NOTICE AUTH :*** No Ident response
S: NOTICE AUTH :*** Found your hostname
S: :jaguar.test CAP jilles ACK :sasl
C: AUTHENTICATE PLAIN
S: AUTHENTICATE +
C: AUTHENTICATE amlsbGVzAGppbGxlcwBzZXNhbWU=
S: :jaguar.test 900 jilles jilles!jilles@localhost.stack.nl jilles :You are now logged in as jilles
S: :jaguar.test 903 jilles :SASL authentication successful
C: CAP END
S: :jaguar.test 001 jilles :Welcome to the jillestest Internet Relay Chat Network jilles
(usual welcome messages)
```

```
C: CAP REQ :sasl
C: NICK jilles
C: USER jilles cheetah.stack.nl 1 :Jilles Tjoelker
S: NOTICE AUTH :*** Processing connection to jaguar.test
S: NOTICE AUTH :*** Looking up your hostname...
S: NOTICE AUTH :*** Checking Ident
S: NOTICE AUTH :*** No Ident response
S: NOTICE AUTH :*** Found your hostname
S: :jaguar.test CAP jilles ACK :sasl
C: AUTHENTICATE SCRAM-SHA-1
S: AUTHENTICATE +
C: AUTHENTICATE bixhPWppbGxlcyxuPWppbGxlcyxyPWM1UnFMQ1p5MEw0ZkdrS0FaMGh1akZCcw==
S: AUTHENTICATE cj1jNVJxTENaeTBMNGZHa0tBWjBodWpGQnNYUW9LY2l2cUN3OWlEWlBTcGIscz01bUpPNmQ0cmpDbnNCVTFYLGk9NDA5Ng==
C: AUTHENTICATE Yz1iaXhoUFdwcGJHeGxjeXc9LHI9YzVScUxDWnkwTDRmR2tLQVowaHVqRkJzWFFvS2NpdnFDdzlpRFpQU3BiLHA9T1ZVaGdQdTh3RW0yY0RvVkxmYUh6VlVZUFdVPQ==
S: AUTHENTICATE dj1aV1IyM2M5TUppcjBaZ2ZHZjVqRXRMT242Tmc9
C: AUTHENTICATE +
S: :jaguar.test 900 jilles jilles!jilles@localhost.stack.nl jilles :You are now logged in as jilles
S: :jaguar.test 903 jilles :SASL authentication successful
C: CAP END
S: :jaguar.test 001 jilles :Welcome to the jillestest Internet Relay Chat Network jilles
(usual welcome messages)
```

### 関連項目

- IRCv3.1 SASL Authentication（IRCv3 拡張仕様）
- CAP コマンド（コマンド）
- Capability Negotiation（能力交渉の概念）（基盤・書式・接続登録）

---

## CAP: server-time
<!-- slug: cap-server-time -->
**分類:** CAP 能力
**能力名:** server-time
**定義仕様:** server-time Extension
**出典:** IRCv3: server-time Extension https://ircv3.net/specs/extensions/server-time

### 書式

```
server-time
```

### 引数

能力名は CAP LS / CAP REQ 等のパラメータとして指定します。書式は CAP コマンドの項目を参照してください。

### 説明

Clients indicate support for the extension by requesting a capability server-time as per the IRC Client Capabilities Extension.

### 使用例

```
CAP REQ :server-time
```

### 関連項目

- server-time Extension（IRCv3 拡張仕様）
- CAP コマンド（コマンド）
- Capability Negotiation（能力交渉の概念）（基盤・書式・接続登録）

---

## CAP: setname
<!-- slug: cap-setname -->
**分類:** CAP 能力
**能力名:** setname
**定義仕様:** setname Extension
**出典:** IRCv3: setname Extension https://ircv3.net/specs/extensions/setname

### 書式

```
setname
```

### 引数

能力名は CAP LS / CAP REQ 等のパラメータとして指定します。書式は CAP コマンドの項目を参照してください。

### 説明

The `setname` client capability allows clients to change their realname
(GECOS) on an active connection. It also allows servers to directly inform
clients about such a change.
This avoids a client reconnect when updating this value.

This capability MUST be referred to as `setname` at capability
negotiation time.

### 使用例

原典に記述例はありません。

### 関連項目

- setname Extension（IRCv3 拡張仕様）
- CAP コマンド（コマンド）
- Capability Negotiation（能力交渉の概念）（基盤・書式・接続登録）

---

## CAP: standard-replies
<!-- slug: cap-standard-replies -->
**分類:** CAP 能力
**能力名:** standard-replies
**定義仕様:** Standard Replies
**出典:** IRCv3: Standard Replies https://ircv3.net/specs/extensions/standard-replies

### 書式

```
standard-replies
```

### 引数

能力名は CAP LS / CAP REQ 等のパラメータとして指定します。書式は CAP コマンドの項目を参照してください。

### 説明

This specification adds the `standard-replies` capability. This capability allows servers to send arbitrary standard replies other than ones enabled by a specific specification. It also allows clients to indicate support for receiving any well-formed standard reply, whether or not it is recognised and used.

### 使用例

原典に記述例はありません。

### 関連項目

- Standard Replies（IRCv3 拡張仕様）
- CAP コマンド（コマンド）
- Capability Negotiation（能力交渉の概念）（基盤・書式・接続登録）

---

## CAP: sts
<!-- slug: cap-sts -->
**分類:** CAP 能力
**能力名:** sts
**定義仕様:** Strict Transport Security
**出典:** IRCv3: Strict Transport Security https://ircv3.net/specs/extensions/sts

### 書式

```
sts
```

### 引数

能力名は CAP LS / CAP REQ 等のパラメータとして指定します。書式は CAP コマンドの項目を参照してください。

### 説明

The name of the STS capability is `sts`.

When enabled, the capability has a REQUIRED value: a comma (`,`) (0x2C) separated list of tokens. Each token consists of a key which might have a value attached. If there is a value attached, the value is separated from the key by an equals sign (`=`) (0x3D). That is, `<key>[=<value>][,<key2>[=<value2>][,<keyN>[=<valueN>]]]`. Keys specified in this document MUST only occur at most once.

### 使用例

```
  Insecure Client: CAP LS 302
           Server: CAP * LS :sts=port=6697
```

```
Secure Client: CAP LS 302
       Server: CAP * LS :sts=duration=15552000
```

### 関連項目

- Strict Transport Security（IRCv3 拡張仕様）
- CAP コマンド（コマンド）
- Capability Negotiation（能力交渉の概念）（基盤・書式・接続登録）

---

## CAP: userhost-in-names
<!-- slug: cap-userhost-in-names -->
**分類:** CAP 能力
**能力名:** userhost-in-names
**定義仕様:** userhost-in-names Extension
**出典:** IRCv3: userhost-in-names Extension https://ircv3.net/specs/extensions/userhost-in-names

### 書式

```
userhost-in-names
```

### 引数

能力名は CAP LS / CAP REQ 等のパラメータとして指定します。書式は CAP コマンドの項目を参照してください。

### 説明

The `userhost-in-names` capability extends the NAMES reply messages
(`RPL_NAMREPLY`) to contain the full hostmask (nick!user@host) of every user
listed.

### 使用例

原典に記述例はありません。

### 関連項目

- userhost-in-names Extension（IRCv3 拡張仕様）
- CAP コマンド（コマンド）
- Capability Negotiation（能力交渉の概念）（基盤・書式・接続登録）

---

## CAP: whox
<!-- slug: cap-whox -->
**分類:** CAP 能力
**能力名:** whox
**定義仕様:** WHOX
**出典:** IRCv3: WHOX https://ircv3.net/specs/extensions/whox

### 書式

```
whox
```

### 引数

能力名は CAP LS / CAP REQ 等のパラメータとして指定します。書式は CAP コマンドの項目を参照してください。

### 説明

Copyright © 2021 Simon Ser <contact@emersion.fr>

Unlimited redistribution and modification of this document is allowed provided that the above copyright notice and this permission notice remains intact.

### 使用例

原典に記述例はありません。

### 関連項目

- WHOX（IRCv3 拡張仕様）
- CAP コマンド（コマンド）
- Capability Negotiation（能力交渉の概念）（基盤・書式・接続登録）

---

## CAP: no-implicit-names
<!-- slug: cap-no-implicit-names -->
**分類:** CAP 能力
**能力名:** no-implicit-names
**定義仕様:** no-implicit-names Extension
**出典:** IRCv3: no-implicit-names Extension https://ircv3.net/specs/extensions/no-implicit-names

### 書式

```
no-implicit-names
```

### 引数

能力名は CAP LS / CAP REQ 等のパラメータとして指定します。書式は CAP コマンドの項目を参照してください。

### 説明

The `no-implicit-names` extension introduces the `no-implicit-names` capability. When negotiated, servers MUST NOT send an implicit `NAMES` reply after sending a `JOIN` message. Servers MUST reply to explicit `NAMES` commands sent by the client as usual.

### 使用例

原典に記述例はありません。

### 関連項目

- no-implicit-names Extension（IRCv3 拡張仕様）
- CAP コマンド（コマンド）
- Capability Negotiation（能力交渉の概念）（基盤・書式・接続登録）

---

## CAP: extended-monitor
<!-- slug: cap-extended-monitor -->
**分類:** CAP 能力
**能力名:** extended-monitor
**定義仕様:** extended-monitor Extension
**出典:** IRCv3: extended-monitor Extension https://ircv3.net/specs/extensions/extended-monitor

### 書式

```
extended-monitor
```

### 引数

能力名は CAP LS / CAP REQ 等のパラメータとして指定します。書式は CAP コマンドの項目を参照してください。

### 説明

The `extended-monitor` capability advertises that the server supports sending
such extended notifications for monitored nicks. When enabled by the client:

### 使用例

原典に記述例はありません。

### 関連項目

- extended-monitor Extension（IRCv3 拡張仕様）
- CAP コマンド（コマンド）
- Capability Negotiation（能力交渉の概念）（基盤・書式・接続登録）

---

## CAP: cap-notify
<!-- slug: cap-cap-notify -->
**分類:** CAP 能力
**能力名:** cap-notify
**定義仕様:** Client Capability Negotiation
**出典:** IRCv3: Client Capability Negotiation https://ircv3.net/specs/extensions/capability-negotiation

### 書式

```
cap-notify
```

### 引数

能力名は CAP LS / CAP REQ 等のパラメータとして指定します。書式は CAP コマンドの項目を参照してください。

### 説明

When CAP version `302` is enabled, the client also implicitly indicates support for the
`cap-notify` capability listed below, and support for the relevant `NEW` and `DEL`
subcommands.
     
### 
          The CAP NEW subcommand 
     

The NEW subcommand MUST ONLY be sent to clients that have negotiated CAP version `302` or
enabled the `cap-notify` capability.

### 使用例

```
Client: CAP LS 302
Server: CAP * LS * :multi-prefix extended-join account-notify batch invite-notify tls
Server: CAP * LS * :cap-notify server-time example.org/dummy-cap=dummyvalue example.org/second-dummy-cap
Server: CAP * LS :userhost-in-names sasl=EXTERNAL,DH-AES,DH-BLOWFISH,ECDSA-NIST256P-CHALLENGE,PLAIN
```

### 関連項目

- Client Capability Negotiation（IRCv3 拡張仕様）
- CAP コマンド（コマンド）
- Capability Negotiation（能力交渉の概念）（基盤・書式・接続登録）

---

## CAP: tls
<!-- slug: cap-tls -->
**分類:** CAP 能力
**能力名:** tls
**定義仕様:** tls Extension
**出典:** IRCv3: tls Extension https://ircv3.net/specs/deprecated/tls

### 書式

```
tls
```

### 引数

能力名は CAP LS / CAP REQ 等のパラメータとして指定します。書式は CAP コマンドの項目を参照してください。

### 説明

The tls client capability indicates that the server supports the STARTTLS command.

It is worth noting here that a client may request the tls capability with CAP REQ,
but this won’t affect that client’s ability to later send the STARTTLS command.
The STARTTLS command will always operate on servers which advertise the capability
regardless of if the client requests the capability or not.

### 使用例

原典に記述例はありません。

### 関連項目

- tls Extension（IRCv3 拡張仕様）
- CAP コマンド（コマンド）
- Capability Negotiation（能力交渉の概念）（基盤・書式・接続登録）

---

## CAP: draft/pre-away
<!-- slug: cap-draft-pre-away -->
**分類:** CAP 能力
**能力名:** draft/pre-away
**定義仕様:** pre-away Extension
**出典:** IRCv3: pre-away Extension https://ircv3.net/specs/extensions/pre-away

### 書式

```
draft/pre-away
```

### 引数

能力名は CAP LS / CAP REQ 等のパラメータとして指定します。書式は CAP コマンドの項目を参照してください。

### 説明

This specification introduces a new capability, `draft/pre-away`. Clients wishing to make use of this specification MUST negotiate the capability; this gives the server more information about the context and meaning of the client’s `AWAY` commands.

### 使用例

原典に記述例はありません。

### 関連項目

- pre-away Extension（IRCv3 拡張仕様）
- CAP コマンド（コマンド）
- Capability Negotiation（能力交渉の概念）（基盤・書式・接続登録）

---

## CAP: draft/account-registration
<!-- slug: cap-draft-account-registration -->
**分類:** CAP 能力
**能力名:** draft/account-registration
**定義仕様:** account-registration Extension
**出典:** IRCv3: account-registration Extension https://ircv3.net/specs/extensions/account-registration

### 書式

```
draft/account-registration
```

### 引数

能力名は CAP LS / CAP REQ 等のパラメータとして指定します。書式は CAP コマンドの項目を参照してください。

### 説明

Software implementing this work-in-progress specification MUST NOT use
the unprefixed `account-registration` capability name.
Instead, implementations SHOULD use the `draft/account-registration`
capability name to be interoperable with other software implementing
a compatible work-in-progress version.

This specification adds the `draft/account-registration` capability, whose
presence signifies that the server supports account registration.

### 使用例

```
C: CAP LS 302
S: CAP * LS :draft/account-registration=before-connect,email-required
C: CAP REQ :draft/account-registration
C: CAP END
...
C: REGISTER test tester@example.org hunter2
S: REGISTER VERIFICATION_REQUIRED test :Account created, pending verification; verification code has been sent to tester@example.org
```

```
C: CAP LS 302
C: NICK tester
C: USER tester * * :Tester
S: CAP * LS :draft/account-registration=before-connect,email-required
C: CAP REQ :draft/account-registration
S: CAP * ACK draft/account-registration
C: REGISTER * tester@example.org hunter2
S: REGISTER VERIFICATION_REQUIRED tester :Account created, pending verification; verification code has been sent to tester@example.org
```

### 関連項目

- account-registration Extension（IRCv3 拡張仕様）
- CAP コマンド（コマンド）
- Capability Negotiation（能力交渉の概念）（基盤・書式・接続登録）

---

## CAP: draft/channel-rename
<!-- slug: cap-draft-channel-rename -->
**分類:** CAP 能力
**能力名:** draft/channel-rename
**定義仕様:** Channel Renaming
**出典:** IRCv3: Channel Renaming https://ircv3.net/specs/extensions/channel-rename

### 書式

```
draft/channel-rename
```

### 引数

能力名は CAP LS / CAP REQ 等のパラメータとして指定します。書式は CAP コマンドの項目を参照してください。

### 説明

Software implementing this work-in-progress specification MUST NOT use the unprefixed `channel-rename` capability name. Instead, implementations SHOULD use the `draft/channel-rename` capability name to be interoperable with other software implementing a compatible work-in-progress version.

This specification adds the `draft/channel-rename` capability.

### 使用例

原典に記述例はありません。

### 関連項目

- Channel Renaming（IRCv3 拡張仕様）
- CAP コマンド（コマンド）
- Capability Negotiation（能力交渉の概念）（基盤・書式・接続登録）

---

## CAP: draft/chathistory
<!-- slug: cap-draft-chathistory -->
**分類:** CAP 能力
**能力名:** draft/chathistory
**定義仕様:** chathistory Extension
**出典:** IRCv3: chathistory Extension https://ircv3.net/specs/extensions/chathistory

### 書式

```
draft/chathistory
```

### 引数

能力名は CAP LS / CAP REQ 等のパラメータとして指定します。書式は CAP コマンドの項目を参照してください。

### 説明

The `draft/chathistory` capability MUST be negotiated. This allows the server and client to behave differently when history is available and can be queried. In particular, if a client requests this capability, the server (or bouncer) SHOULD NOT play back any history that would otherwise be sent automatically.

If the `batch` capability was negotiated, the server MUST reply to a successful `CHATHISTORY` command using a `batch`. For subcommands that return message history (i.e. all subcommands other than `TARGETS`), the batch MUST have type `chathistory` and take a single additional parameter, the canonical name of the target being queried. For `TARGETS`, the batch MUST have type `draft/chathistory-targets`. If no content exists to return, the server SHOULD return an empty batch in order to avoid the client waiting for a reply.

### 使用例

```
[c] CHATHISTORY LATEST #channel * 50
[s] @draft/chathistory-end :irc.host BATCH +ID chathistory #channel
[s] @batch=ID;msgid=1234;time=2019-01-04T14:33:26.123Z :nick!ident@host PRIVMSG #channel :message
[s] @batch=ID;msgid=1235;time=2019-01-04T14:33:38.123Z :nick!ident@host NOTICE #channel :message
[s] @batch=ID;msgid=1238;time=2019-01-04T14:34:17.123Z;+client-tag=val :nick!ident@host PRIVMSG #channel :ACTION message
[s] :irc.host BATCH -ID
```

```
[c] CHATHISTORY BEFORE bob timestamp=2019-01-04T14:34:17.123Z 50
[s] @draft/chathistory-end :irc.host BATCH +ID chathistory bob
[s] @batch=ID;msgid=1234;time=2019-01-04T14:34:09.123Z :bob!ident@host PRIVMSG alice :hello
[s] @batch=ID;msgid=1235;time=2019-01-04T14:34:10.123Z :alice!ident@host PRIVMSG bob :hi! how are you?
[s] @batch=ID;msgid=1238;time=2019-01-04T14:34:16.123Z; :bob!ident@host PRIVMSG alice :I'm good, thank you!
[s] :irc.host BATCH -ID
```

### 関連項目

- chathistory Extension（IRCv3 拡張仕様）
- CAP コマンド（コマンド）
- Capability Negotiation（能力交渉の概念）（基盤・書式・接続登録）

---

## CAP: draft/extended-isupport
<!-- slug: cap-draft-extended-isupport -->
**分類:** CAP 能力
**能力名:** draft/extended-isupport
**定義仕様:** extended-isupport Extension
**出典:** IRCv3: extended-isupport Extension https://ircv3.net/specs/extensions/extended-isupport

### 書式

```
draft/extended-isupport
```

### 引数

能力名は CAP LS / CAP REQ 等のパラメータとして指定します。書式は CAP コマンドの項目を参照してください。

### 説明

Software implementing this work-in-progress specification MUST NOT use the
unprefixed `extended-isupport` capability name. Instead, implementations SHOULD
use the `draft/extended-isupport` capability name to be interoperable with
other software implementing a compatible work-in-progress version. The final
version of the specification will use unprefixed capability names.

A new `ISUPPORT` command is introduced to request the full `RPL_ISUPPORT` list.
When receiving this command, the server MUST reply with one or more
`RPL_ISUPPORT` messages (grouped inside a `draft/isupport` batch if the `batch`
and `draft/extended-isupport` capabilities are enabled, see below).

### 使用例

```
C: CAP LS 302
S: :irc.example.org CAP * LS :multi-prefix sasl batch draft/extended-isupport
C: CAP REQ batch draft/extended-isupport
S: :irc.example.org CAP * ACK :batch draft/extended-isupport
C: ISUPPORT
S: :irc.example.org BATCH +asdf draft/isupport
S: @batch=asdf :irc.example.org 005 * NETWORK=Example NICKLEN=30 FOO=bar
S: :irc.example.org BATCH -asdf
C: NICK emersion
C: USER emersion 0 * :Simon Ser
C: CAP END
S: 001 emersion :어서 오세요
```

### 関連項目

- extended-isupport Extension（IRCv3 拡張仕様）
- CAP コマンド（コマンド）
- Capability Negotiation（能力交渉の概念）（基盤・書式・接続登録）

---

## CAP: draft/message-redaction
<!-- slug: cap-draft-message-redaction -->
**分類:** CAP 能力
**能力名:** draft/message-redaction
**定義仕様:** Message redaction
**出典:** IRCv3: Message redaction https://ircv3.net/specs/extensions/message-redaction

### 書式

```
draft/message-redaction
```

### 引数

能力名は CAP LS / CAP REQ 等のパラメータとして指定します。書式は CAP コマンドの項目を参照してください。

### 説明

Software implementing this work-in-progress specification MUST NOT use the
unprefixed `message-redaction` capability name.
Instead, implementations SHOULD use the `draft/message-redaction` capability
name to be interoperable with other software implementing a compatible
work-in-progress version.

This specification adds the `draft/message-redaction` capability.
Clients MUST ignore this capability’s value, if any.

### 使用例

原典に記述例はありません。

### 関連項目

- Message redaction（IRCv3 拡張仕様）
- CAP コマンド（コマンド）
- Capability Negotiation（能力交渉の概念）（基盤・書式・接続登録）

---

## CAP: draft/metadata-2
<!-- slug: cap-draft-metadata-2 -->
**分類:** CAP 能力
**能力名:** draft/metadata-2
**定義仕様:** Metadata
**出典:** IRCv3: Metadata https://ircv3.net/specs/extensions/metadata

### 書式

```
draft/metadata-2
```

### 引数

能力名は CAP LS / CAP REQ 等のパラメータとして指定します。書式は CAP コマンドの項目を参照してください。

### 説明

Software implementing this work-in-progress specification MUST NOT use the
unprefixed `metadata-2` capability name.
Instead, implementations SHOULD use the `draft/metadata-2` capability name to be interoperable with other
software implementing a compatible work-in-progress version.

This specification depends on the `batch` capability which MUST be negotiated to use `draft/metadata-2`. The order of capability negotiation is not significant and MUST NOT be enforced.

### 使用例

```
C: CAP LS 302
S: CAP * LS :userhost-in-names draft/metadata-2=foo,max-subs=50,bar multi-prefix
```

```
C: CAP LS 302
S: CAP * LS :draft/metadata-2=max-subs=25 multi-prefix invite-notify
```

### 関連項目

- Metadata（IRCv3 拡張仕様）
- CAP コマンド（コマンド）
- Capability Negotiation（能力交渉の概念）（基盤・書式・接続登録）

---

## CAP: draft/multiline
<!-- slug: cap-draft-multiline -->
**分類:** CAP 能力
**能力名:** draft/multiline
**定義仕様:** Multiline Messages
**出典:** IRCv3: Multiline Messages https://ircv3.net/specs/extensions/multiline

### 書式

```
draft/multiline
```

### 引数

能力名は CAP LS / CAP REQ 等のパラメータとして指定します。書式は CAP コマンドの項目を参照してください。

### 説明

This specification adds the `draft/multiline` capability.

### 使用例

```
Client: BATCH +123 draft/multiline #channel
Client: @batch=123 PRIVMSG #channel hello
Client: @batch=123 PRIVMSG #channel :
Client: @batch=123 privmsg #channel :how is<SPACE>
Client: @batch=123;draft/multiline-concat PRIVMSG #channel :everyone?
Client: BATCH -123
```

```
Server: @msgid=xxx;account=account :n!u@h BATCH +123 draft/multiline #channel
Server: @batch=123 :n!u@h PRIVMSG #channel hello
Server: @batch=123 :n!u@h PRIVMSG #channel :
Server: @batch=123 :n!u@h PRIVMSG #channel :how is<SPACE>
Server: @batch=123;draft/multiline-concat :n!u@h PRIVMSG #channel :everyone?
Server: BATCH -123
```

### 関連項目

- Multiline Messages（IRCv3 拡張仕様）
- CAP コマンド（コマンド）
- Capability Negotiation（能力交渉の概念）（基盤・書式・接続登録）

---

## CAP: draft/oper-tag
<!-- slug: cap-draft-oper-tag -->
**分類:** CAP 能力
**能力名:** draft/oper-tag
**定義仕様:** oper-tag Extension
**出典:** IRCv3: oper-tag Extension https://ircv3.net/specs/extensions/oper-tag

### 書式

```
draft/oper-tag
```

### 引数

能力名は CAP LS / CAP REQ 等のパラメータとして指定します。書式は CAP コマンドの項目を参照してください。

### 説明

The `draft/oper-tag` capability causes the server to add a message tag to messages sent by a user who is currently an IRC operator.

### 使用例

原典に記述例はありません。

### 関連項目

- oper-tag Extension（IRCv3 拡張仕様）
- CAP コマンド（コマンド）
- Capability Negotiation（能力交渉の概念）（基盤・書式・接続登録）

---

## CAP: draft/read-marker
<!-- slug: cap-draft-read-marker -->
**分類:** CAP 能力
**能力名:** draft/read-marker
**定義仕様:** Read marker
**出典:** IRCv3: Read marker https://ircv3.net/specs/extensions/read-marker

### 書式

```
draft/read-marker
```

### 引数

能力名は CAP LS / CAP REQ 等のパラメータとして指定します。書式は CAP コマンドの項目を参照してください。

### 説明

The `read-marker` extension uses the `draft/read-marker` capability and introduces a new command, `MARKREAD`.

The `draft/read-marker` capability MAY be negotiated, and affects which messages are sent by the server as specified below.

### 使用例

原典に記述例はありません。

### 関連項目

- Read marker（IRCv3 拡張仕様）
- CAP コマンド（コマンド）
- Capability Negotiation（能力交渉の概念）（基盤・書式・接続登録）

---
