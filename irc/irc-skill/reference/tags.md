# メッセージタグ

出典: 出典: <a href="https://www.rfc-editor.org/rfc/rfc1459.txt">RFC 1459</a>、<a href="https://www.rfc-editor.org/rfc/rfc2812.txt">RFC 2812</a>、<a href="https://modern.ircdocs.horse/">Modern IRC Client Protocol（modern.ircdocs.horse）</a>、<a href="https://ircv3.net/">IRCv3 仕様群（ircv3.net）</a>。このリファレンスは上記原典だけから組み立てたもので、仕様の意味は原典によります。原典に無い細部は補っていません。の各項目の出典欄を参照してください。
原典範囲: IRC リファレンス分類「メッセージタグ」（13 項目）。項目は原典の節の順序です。

## @time タグ
<!-- slug: tag-time -->
**分類:** メッセージタグ
**タグ名:** @time
**種別:** サーバー付与タグ
**定義仕様:** server-time Extension
**出典:** IRCv3: server-time Extension https://ircv3.net/specs/extensions/server-time

### 書式

```
@time=2011-10-19T16:40:51.620Z
```

### 引数

タグ値の形式は原典の「説明」に記載されています。

### 説明

Clients indicate support for the extension by requesting a capability server-time as per the IRC Client Capabilities Extension.

When enabled, the server-time extension enables optional `time` message tag which can be used in messages from server to client.
The value of the tag MUST have the following syntax:

It represents a calendar date and time of day in UTC using extended format, as specified by ISO 8601:2004(E) 4.3.2.
Precision of the time is one millisecond.

If the `time` is presented in a message received from a server, a client SHOULD treat the message as having occurred at the given time instead of its current time.

Servers MAY include the timestamp in messages when they see fit but MUST NOT do so before acknowledging the client capability using `CAP ACK`.
Clients MAY choose to simplify parsing by accepting timestamps at any point in the connection (e.g. even before `CAP REQ`).

Servers offering this capability for all messages SHOULD also offer the `echo-message` capability to allow clients to keep a consistent chronology of events.

### 使用例

```
CAP REQ :server-time
```

### 関連項目

- server-time Extension（IRCv3 拡張仕様）
- Tags（メッセージタグの書式）（基盤・書式・接続登録）

---

## @msgid タグ
<!-- slug: tag-msgid -->
**分類:** メッセージタグ
**タグ名:** @msgid
**種別:** サーバー付与タグ
**定義仕様:** Message IDs
**出典:** IRCv3: Message IDs https://ircv3.net/specs/extensions/message-ids

### 書式

```
@msgid=63E1033A051D4B41B1AB1FA3CF4B243E
```

### 引数

タグ値の形式は原典の「説明」に記載されています。

### 説明

This specification adds the `msgid` tag, which has a required value.

Servers MAY attach this tag on any event. If this tag is being used, it SHOULD be attached to all `PRIVMSG` and `NOTICE` events.
     
#### 
          Tag value 
     

The tag value MUST be a unique ID chosen by the originating server. Uniqueness in this context means that any other message transmitted on the entire network at any time MUST NOT share the same value.

To allow their use outside the tag space, e.g. as command parameters, message IDs MUST NOT start with a colon (`:`) and MUST NOT contain any of `SPACE`, `CR`, `LF`.

However, if a message is re-transmitted as-is, for example with the `chathistory` batch type, the ID SHOULD be reused. As a result, clients MUST accept shared IDs.

Clients MUST treat the ID as a case sensitive opaque identifier. Clients MUST NOT use case folding or normalization when comparing IDs.

### 使用例

原典に記述例はありません。

### 関連項目

- Message IDs（IRCv3 拡張仕様）
- Tags（メッセージタグの書式）（基盤・書式・接続登録）

---

## @account タグ
<!-- slug: tag-account -->
**分類:** メッセージタグ
**タグ名:** @account
**種別:** サーバー付与タグ
**定義仕様:** account-tag Extension
**出典:** IRCv3: account-tag Extension https://ircv3.net/specs/extensions/account-tag

### 書式

```
@account
```

### 引数

タグ値の形式は原典の「説明」に記載されています。

### 説明

The `account-tag` capability causes the server to add a message tag containing
the command sender’s services account to commands sent to the client that has
requested this capability. It supersedes the `identify-msg` extension.

The tag MUST be named `account`, and contain the sender’s current services
username. (If the user is not identified to any services account, the tag MUST
NOT be sent.)

The tag MUST be added by the ircd to all commands sent by a user (e.g. PRIVMSG,
MODE, NOTICE, and all others). The tag also SHOULD be added by the ircd to all
numerics directly caused by the sender. For example, if the target user has
“caller ID” enabled (e.g. user modes +R or +g in Charybdis), the tag SHOULD be
added to numerics indicating blocked message attempts (numeric 718 aka
`RPL_UMODEGMSG`).

Example (demonstrated using the `account-notify` capability):

### 使用例

```
<-- :user PRIVMSG #atheme :Hello everyone.
<-- :user ACCOUNT hax0r
<-- @account=hax0r :user PRIVMSG #atheme :Now I'm logged in.
<-- @account=hax0r :user ACCOUNT bob
<-- @account=bob :user PRIVMSG #atheme :I switched accounts.
```

### 関連項目

- account-tag Extension（IRCv3 拡張仕様）
- Tags（メッセージタグの書式）（基盤・書式・接続登録）

---

## @bot タグ
<!-- slug: tag-bot -->
**分類:** メッセージタグ
**タグ名:** @bot
**種別:** サーバー付与タグ
**定義仕様:** Bot Mode
**出典:** IRCv3: Bot Mode https://ircv3.net/specs/extensions/bot-mode

### 書式

```
@bot=someFutureValueHere=2343
```

### 引数

タグ値の形式は原典の「説明」に記載されています。

### 説明

The `bot` tag indicates that the given user is a bot. This tag SHOULD be added by the server to all commands sent by a bot (e.g. `PRIVMSG`, `JOIN`, `MODE`, `NOTICE`, and all others). The tag SHOULD also be added by the ircd to all numerics directly caused by the bot. This tag MUST only be sent to users who have requested the `message-tags` capability. Servers MUST NOT send this tag with a value, and clients MUST ignore any value if it exists.

### 使用例

原典に記述例はありません。

### 関連項目

- Bot Mode（IRCv3 拡張仕様）
- Tags（メッセージタグの書式）（基盤・書式・接続登録）

---

## @label タグ
<!-- slug: tag-label -->
**分類:** メッセージタグ
**タグ名:** @label
**種別:** サーバー付与タグ
**定義仕様:** Labeled Responses
**出典:** IRCv3: Labeled Responses https://ircv3.net/specs/extensions/labeled-response

### 書式

```
@label=pQraCjj82e
```

### 引数

タグ値の形式は原典の「説明」に記載されています。

### 説明

This specification adds the `label` message tag, which has a required value.

This tag MAY be sent by a client for any messages that need to be correlated with a response from the server.

For any message received from a client that includes this tag, the server MUST include the same tag and value in any response required from this message where it is feasible to do so. Servers MUST include the tag in exactly one logical message.

If a response consists of more than one message, a batch MUST be used to group them into a single logical response. The start of the batch MUST be tagged with the `label` tag. The batch type MUST be one of:

 
- An existing type applicable to the entire response
 
- `labeled-response`

When a client sends a message to itself, the server MUST NOT include the label tag, except for any acknowledgment sent with the `echo-message` mechanism. This allows clients to differentiate between the echoed message response, and the delivered message.
     
#### 
          Tag value 
     

The tag value is chosen by the client and MUST be treated as an opaque identifier. The client SHOULD NOT reuse a tag value until it has received a complete response for that value from the server. The value MUST NOT exceed 64 bytes.

### 使用例

原典に記述例はありません。

### 関連項目

- Labeled Responses（IRCv3 拡張仕様）
- Tags（メッセージタグの書式）（基盤・書式・接続登録）

---

## @batch タグ
<!-- slug: tag-batch -->
**分類:** メッセージタグ
**タグ名:** @batch
**種別:** サーバー付与タグ
**定義仕様:** batch Extension
**出典:** IRCv3: batch Extension https://ircv3.net/specs/extensions/batch

### 書式

```
@batch=yXNAbvnRHTRBv
```

### 引数

タグ値の形式は原典の「説明」に記載されています。

### 説明

The IRC server will send a `BATCH` verb when it wants the client to begin
batching events together, and send another `BATCH` verb when the transaction
is concluded.

The following syntax MUST be used when starting a batch:

The following syntax MUST be used when ending a batch:

The reference tag MUST be treated as an opaque identifier.
Reference tag MUST contain only ASCII letters, numbers, and/or hyphen, and MUST be case-sensitive.

The `type` parameter indicates how messages are associated.
The meaning of the additional parameters (if any) depend on the type.

The batched events MUST use `batch` message tag referring to the batch’s reference tag.
Messages before start and after end of a batch (including start and end messages of that batch) MUST NOT refer to that batch.

For every started batch, server MUST end that batch.
Client MAY delay processing the batched events until they have received and/or processed the end of the batch.

An empty batch is allowed, and SHOULD be treated as a no-op, unless demanded otherwise
by the specification for that batch type.

Start and end messages of one batch MAY refer to another batch.
If they do, they both MUST have batch tag, and they MUST refer to the same batch.
This means that one batch is nested to another.
Client MAY delay processing messages of inner batches to the end of outermost batch.

### 使用例

```
BATCH +reference-tag type [<parameter 1> [<parameter 2> ... [<parameter n>]]]
```

```
BATCH -reference-tag
```

### 関連項目

- batch Extension（IRCv3 拡張仕様）
- Tags（メッセージタグの書式）（基盤・書式・接続登録）

---

## @+typing タグ
<!-- slug: tag-plus-typing -->
**分類:** メッセージタグ
**タグ名:** @+typing
**種別:** クライアントのみタグ（+）
**定義仕様:** typing client tag
**出典:** IRCv3: typing client tag https://ircv3.net/specs/client-tags/typing

### 書式

```
@+typing=active
```

### 引数

タグ値の形式は原典の「説明」に記載されています。

### 説明

A typing notification is represented by a `TAGMSG` command sent with a `typing` tag using the client-only prefix `+` and possible values of `active`, `paused`, and `done`.

 
- 
   The `typing=active` notification SHOULD be sent by clients **continuously** while the user is making updates to the text-input field and the text is not a “/slash command”.
 
 
- 
   The `typing=paused` notification MAY be sent by clients **once** when the user has paused typing in the text-input field and has not cleared their text.
 
 
- 
   The `typing=done` notification MAY be sent by clients **once** when the user clears the text-input field without sending a message.
 

Input event handlers MUST be throttled so that any `typing` notification is not sent within 3 seconds of another one for a given target.

After receiving a typing notification, clients SHOULD assume the sender is still typing until any of the following conditions is met on the same target (channel or private message):

 
- A message is received from the sender
 
- The sender leaves the channel or quits the server
 
- A `typing=done` notification is received from the sender
 
- At least 30 seconds have elapsed since the last `typing=paused` notification was received
 
- At least 6 seconds have passed since the last `typing=active` notification was received

### 使用例

原典に記述例はありません。

### 関連項目

- typing client tag（IRCv3 拡張仕様）
- Tags（メッセージタグの書式）（基盤・書式・接続登録）

---

## @+reply タグ
<!-- slug: tag-plus-reply -->
**分類:** メッセージタグ
**タグ名:** @+reply
**種別:** クライアントのみタグ（+）
**定義仕様:** reply client tag
**出典:** IRCv3: reply client tag https://ircv3.net/specs/client-tags/reply

### 書式

```
@+reply=123
```

### 引数

タグ値の形式は原典の「説明」に記載されています。

### 説明

The reply tag is sent by a client with the client-only prefix `+` and its value references the server provided ID of another message:

### 使用例

```
+reply=<msgid>
```

### 関連項目

- reply client tag（IRCv3 拡張仕様）
- Tags（メッセージタグの書式）（基盤・書式・接続登録）

---

## @+channel-context タグ
<!-- slug: tag-plus-channel-context -->
**分類:** メッセージタグ
**タグ名:** @+channel-context
**種別:** クライアントのみタグ（+）
**定義仕様:** channel-context client tag
**出典:** IRCv3: channel-context client tag https://ircv3.net/specs/client-tags/channel-context

### 書式

```
@+channel-context=#chan
```

### 引数

タグ値の形式は原典の「説明」に記載されています。

### 説明

The channel-context tag is sent by a client with the client-only prefix `+`. The value MUST be a valid channel name.

This tag MUST be attached to PRIVMSG and NOTICE messages to users only. Clients MUST ignore this tag if it is not attached to a private PRIVMSG or NOTICE message or if its value is not a valid channel name.

### 使用例

```
+channel-context=<channel>
```

### 関連項目

- channel-context client tag（IRCv3 拡張仕様）
- Tags（メッセージタグの書式）（基盤・書式・接続登録）

---

## @+draft/react タグ
<!-- slug: tag-plus-draft-react -->
**分類:** メッセージタグ
**タグ名:** @+draft/react
**種別:** クライアントのみタグ（+）
**定義仕様:** react client tag
**出典:** IRCv3: react client tag https://ircv3.net/specs/client-tags/react

### 書式

```
@+draft/react
```

### 引数

タグ値の形式は原典の「説明」に記載されています。

### 説明

The react tag is sent by a client with the client-only prefix `+`. The value has no restrictions.

The unreact tag is sent by a client with the client-only prefix `+`. The value has no restrictions.

These tags MAY be attached to an empty message.

The `+draft/react` and `+draft/unreact` tags MUST NOT both be attached to a single message.

### 使用例

```
+draft/react=<reaction>
```

### 関連項目

- react client tag（IRCv3 拡張仕様）
- Tags（メッセージタグの書式）（基盤・書式・接続登録）

---

## @+draft/unreact タグ
<!-- slug: tag-plus-draft-unreact -->
**分類:** メッセージタグ
**タグ名:** @+draft/unreact
**種別:** クライアントのみタグ（+）
**定義仕様:** react client tag
**出典:** IRCv3: react client tag https://ircv3.net/specs/client-tags/react

### 書式

```
@+draft/unreact
```

### 引数

タグ値の形式は原典の「説明」に記載されています。

### 説明

The react tag is sent by a client with the client-only prefix `+`. The value has no restrictions.

The unreact tag is sent by a client with the client-only prefix `+`. The value has no restrictions.

These tags MAY be attached to an empty message.

The `+draft/react` and `+draft/unreact` tags MUST NOT both be attached to a single message.

### 使用例

```
+draft/unreact=<reaction>
```

### 関連項目

- react client tag（IRCv3 拡張仕様）
- Tags（メッセージタグの書式）（基盤・書式・接続登録）

---

## @draft/multiline-concat タグ
<!-- slug: tag-draft-multiline-concat -->
**分類:** メッセージタグ
**タグ名:** @draft/multiline-concat
**種別:** サーバー付与タグ
**定義仕様:** Multiline Messages
**出典:** IRCv3: Multiline Messages https://ircv3.net/specs/extensions/multiline

### 書式

```
@draft/multiline-concat
```

### 引数

タグ値の形式は原典の「説明」に記載されています。

### 説明

This specification adds the `draft/multiline-concat` message tag, which has no value and is used to send message lines that extend beyond the usual byte length limit. Its usage is described below.

### 使用例

原典に記述例はありません。

### 関連項目

- Multiline Messages（IRCv3 拡張仕様）
- Tags（メッセージタグの書式）（基盤・書式・接続登録）

---

## @draft/oper タグ
<!-- slug: tag-draft-oper -->
**分類:** メッセージタグ
**タグ名:** @draft/oper
**種別:** サーバー付与タグ
**定義仕様:** oper-tag Extension
**出典:** IRCv3: oper-tag Extension https://ircv3.net/specs/extensions/oper-tag

### 書式

```
@draft/oper=launchd
```

### 引数

タグ値の形式は原典の「説明」に記載されています。

### 説明

The `draft/oper-tag` capability causes the server to add a message tag to messages sent by a user who is currently an IRC operator.

The tag MUST be named `draft/oper`. The value of the tag, if specified, MUST identify the operator.

The tag MUST be added by the ircd to all commands sent by a user (e.g. PRIVMSG,
MODE, NOTICE, and all others) and SHOULD be added to any numeric replies sent on behalf of the user.

Servers supporting this capability MAY be configured to restrict visibility of this tag or its value.

### 使用例

原典に記述例はありません。

### 関連項目

- oper-tag Extension（IRCv3 拡張仕様）
- Tags（メッセージタグの書式）（基盤・書式・接続登録）

---
