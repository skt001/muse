# モード・プレフィックス

出典: 出典: <a href="https://www.rfc-editor.org/rfc/rfc1459.txt">RFC 1459</a>、<a href="https://www.rfc-editor.org/rfc/rfc2812.txt">RFC 2812</a>、<a href="https://modern.ircdocs.horse/">Modern IRC Client Protocol（modern.ircdocs.horse）</a>、<a href="https://ircv3.net/">IRCv3 仕様群（ircv3.net）</a>。このリファレンスは上記原典だけから組み立てたもので、仕様の意味は原典によります。原典に無い細部は補っていません。の各項目の出典欄を参照してください。
原典範囲: IRC リファレンス分類「モード・プレフィックス」（20 項目）。項目は原典の節の順序です。

## Invisible User Mode
<!-- slug: mode-invisible-user-mode -->
**分類:** モード・プレフィックス
**種別:** ユーザーモード
**モード文字:** i
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#invisible-user-mode

### 書式

```
"+i"
```

### 引数

モードの付与対象とパラメータの要否は原典の節本文に記載されています。「説明」を参照してください。

### 説明

This mode is standard, and the mode letter used for it is `"+i"`.

If a user is set to ‘invisible’, they will not show up in commands such as `WHO` or `NAMES` unless they share a channel with the user that submitted the command. In addition, some servers hide all channels from the `WHOIS` reply of an invisible user they do not share with the user that submitted the command.

### 使用例

原典に記述例はありません。

### 関連項目

- WHO コマンド（コマンド）
- NAMES コマンド（コマンド）
- WHOIS コマンド（コマンド）
- MODE コマンド（コマンド）

---

## Oper User Mode
<!-- slug: mode-oper-user-mode -->
**分類:** モード・プレフィックス
**種別:** ユーザーモード
**モード文字:** o
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#oper-user-mode

### 書式

```
"+o"
```

### 引数

モードの付与対象とパラメータの要否は原典の節本文に記載されています。「説明」を参照してください。

### 説明

This mode is standard, and the mode letter used for is it `"+o"`.

If a user has this mode, this indicates that they are a network operator.

### 使用例

原典に記述例はありません。

### 関連項目

- MODE コマンド（コマンド）

---

## Local Oper User Mode
<!-- slug: mode-local-oper-user-mode -->
**分類:** モード・プレフィックス
**種別:** ユーザーモード
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#local-oper-user-mode

### 書式

```
Local Oper User Mode
```

### 引数

モードの付与対象とパラメータの要否は原典の節本文に記載されています。「説明」を参照してください。

### 説明

This mode is standard, and the mode letter used for it is `"+O"`.

If a user has this mode, this indicates that they are a server operator. A local operator has operator privileges for their server, and not for the rest of the network.

### 使用例

原典に記述例はありません。

### 関連項目

- MODE コマンド（コマンド）

---

## Registered User Mode
<!-- slug: mode-registered-user-mode -->
**分類:** モード・プレフィックス
**種別:** ユーザーモード
**モード文字:** r
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#registered-user-mode

### 書式

```
"+r"
```

### 引数

モードの付与対象とパラメータの要否は原典の節本文に記載されています。「説明」を参照してください。

### 説明

This mode is widely-used, and the mode letter used for it is typically `"+r"`. The character used for this mode, and whether it exists at all, may vary depending on server software and configuration.

If a user has this mode, this indicates that they have logged into a user account.

IRCv3 extensions such as `account-notify`, `account-tag`, and `extended-join` provide the account name of logged-in users, and are more accurate than trying to detect this user mode due to the capability name remaining consistent.

### 使用例

原典に記述例はありません。

### 関連項目

- MODE コマンド（コマンド）

---

## WALLOPS User Mode
<!-- slug: mode-wallops-user-mode -->
**分類:** モード・プレフィックス
**種別:** ユーザーモード
**モード文字:** w
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#wallops-user-mode

### 書式

```
"+w"
```

### 引数

モードの付与対象とパラメータの要否は原典の節本文に記載されています。「説明」を参照してください。

### 説明

This mode is standard, and the mode letter used for it is `"+w"`.

If a user has this mode, this indicates that they will receive `WALLOPS` messages from the server.

### 使用例

原典に記述例はありません。

### 関連項目

- WALLOPS コマンド（コマンド）
- MODE コマンド（コマンド）

---

## Ban Channel Mode
<!-- slug: mode-ban-channel-mode -->
**分類:** モード・プレフィックス
**種別:** チャンネルモード
**モード文字:** b
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#ban-channel-mode

### 書式

```
"+b"
```

### 引数

モードの付与対象とパラメータの要否は原典の節本文に記載されています。「説明」を参照してください。

### 説明

This mode is standard, and the mode letter used for it is `"+b"`.

This channel mode controls a list of client masks that are ‘banned’ from joining or speaking in the channel. If this mode has values, each of these values should be a client mask.

If this mode is set on a channel, and a client sends a `JOIN` request for this channel, their nickmask (the combination of `nick!user@host`) is compared with each banned client mask set with this mode. If they match one of these banned masks, they will receive an `ERR_BANNEDFROMCHAN` `(474)` reply and the `JOIN` command will fail. See the ban exception mode for more details.

### 使用例

原典に記述例はありません。

### 関連項目

- MODE コマンド（コマンド）

---

## Exception Channel Mode
<!-- slug: mode-exception-channel-mode -->
**分類:** モード・プレフィックス
**種別:** チャンネルモード
**モード文字:** e
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#exception-channel-mode

### 書式

```
"+e"
```

### 引数

モードの付与対象とパラメータの要否は原典の節本文に記載されています。「説明」を参照してください。

### 説明

This mode is used in almost all IRC software today. The standard mode letter used for it is `"+e"`, but it SHOULD be defined in the `EXCEPTS` `RPL_ISUPPORT` parameter on connection.

This channel mode controls a list of client masks that are exempt from the ‘ban’ channel mode. If this mode has values, each of these values should be a client mask.

If this mode is set on a channel, and a client sends a `JOIN` request for this channel, their nickmask is compared with each ‘exempted’ client mask. If their nickmask matches any one of the masks set by this mode, and their nickmask also matches any one of the masks set by the ban channel mode, they will not be blocked from joining due to the ban mode.

### 使用例

原典に記述例はありません。

### 関連項目

- Ban Channel Mode（モード・プレフィックス）
- MODE コマンド（コマンド）
- EXCEPTS パラメータ（ISUPPORT パラメータ）

---

## Client Limit Channel Mode
<!-- slug: mode-client-limit-channel-mode -->
**分類:** モード・プレフィックス
**種別:** チャンネルモード
**モード文字:** l
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#client-limit-channel-mode

### 書式

```
"+l"
```

### 引数

モードの付与対象とパラメータの要否は原典の節本文に記載されています。「説明」を参照してください。

### 説明

This mode is standard, and the mode letter used for it is `"+l"`.

This channel mode controls whether new users may join based on the number of users who already exist in the channel. If this mode is set, its value is an integer and defines the limit of how many clients may be joined to the channel.

If this mode is set on a channel, and the number of users joined to that channel matches or exceeds the value of this mode, new users cannot join that channel. If a client sends a `JOIN` request for this channel, they will receive an `ERR_CHANNELISFULL` `(471)` reply and the command will fail.

Servers MAY allow `INVITE` messages by channel members to exempt a user from the limit.

### 使用例

原典に記述例はありません。

### 関連項目

- INVITE コマンド（コマンド）
- MODE コマンド（コマンド）

---

## Invite-Only Channel Mode
<!-- slug: mode-invite-only-channel-mode -->
**分類:** モード・プレフィックス
**種別:** チャンネルモード
**モード文字:** i
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#invite-only-channel-mode

### 書式

```
"+i"
```

### 引数

モードの付与対象とパラメータの要否は原典の節本文に記載されています。「説明」を参照してください。

### 説明

This mode is standard, and the mode letter used for it is `"+i"`.

This channel mode controls whether new users need to be invited to the channel before being able to join.

If this mode is set on a channel, a user must have received an `INVITE` for this channel before being allowed to join it. If they have not received an invite, they will receive an `ERR_INVITEONLYCHAN` `(473)` reply and the command will fail.

### 使用例

原典に記述例はありません。

### 関連項目

- INVITE コマンド（コマンド）
- MODE コマンド（コマンド）

---

## Invite-Exception Channel Mode
<!-- slug: mode-invite-exception-channel-mode -->
**分類:** モード・プレフィックス
**種別:** チャンネルモード
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#invite-exception-channel-mode

### 書式

```
Invite-Exception Channel Mode
```

### 引数

モードの付与対象とパラメータの要否は原典の節本文に記載されています。「説明」を参照してください。

### 説明

This mode is used in almost all IRC software today. The standard mode letter used for it is `"+I"`, but it SHOULD be defined in the `INVEX` `RPL_ISUPPORT` parameter on connection.

This channel mode controls a list of channel masks that are exempt from the invite-only channel mode. If this mode has values, each of these values should be a client mask.

If this mode is set on a channel, and a client sends a `JOIN` request for that channel, their nickmask is compared with each ‘exempted’ client mask. If their nickmask matches any one of the masks set by this mode, and the channel is in invite-only mode, they do not need to require an `INVITE` in order to join the channel.

### 使用例

原典に記述例はありません。

### 関連項目

- Invite-Only Channel Mode（モード・プレフィックス）
- MODE コマンド（コマンド）
- INVEX パラメータ（ISUPPORT パラメータ）

---

## Key Channel Mode
<!-- slug: mode-key-channel-mode -->
**分類:** モード・プレフィックス
**種別:** チャンネルモード
**モード文字:** k
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#key-channel-mode

### 書式

```
"+k"
```

### 引数

モードの付与対象とパラメータの要否は原典の節本文に記載されています。「説明」を参照してください。

### 説明

This mode is standard, and the mode letter used for it is `"+k"`.

This mode letter sets a ‘key’ that must be supplied in order to join this channel. If this mode is set, its’ value is the key that is required.
Servers may validate the value (eg. to forbid spaces, as they make it harder to use the key in `JOIN` messages). If the value is invalid, they SHOULD return `ERR_INVALIDMODEPARAM`.
However, clients MUST be able to handle any of the following:

  
- `ERR_INVALIDMODEPARAM`
  
- `ERR_INVALIDKEY`
  
- 
`MODE` echoed with a different key (eg. truncated or stripped of invalid characters)
  
- the key changed ignored, and no `MODE` echoed if no other mode change was valid.

If this mode is set on a channel, and a client sends a `JOIN` request for that channel, they must supply `<key>` in order for the command to succeed. If they do not supply a `<key>`, or the key they supply does not match the value of this mode, they will receive an `ERR_BADCHANNELKEY` `(475)` reply and the command will fail.

### 使用例

原典に記述例はありません。

### 関連項目

- MODE コマンド（コマンド）

---

## Moderated Channel Mode
<!-- slug: mode-moderated-channel-mode -->
**分類:** モード・プレフィックス
**種別:** チャンネルモード
**モード文字:** m
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#moderated-channel-mode

### 書式

```
"+m"
```

### 引数

モードの付与対象とパラメータの要否は原典の節本文に記載されています。「説明」を参照してください。

### 説明

This mode is standard, and the mode letter used for it is `"+m"`.

This channel mode controls whether users may freely talk on the channel, and does not have any value.

If this mode is set on a channel, only users who have channel privileges may send messages to that channel. The voice channel mode is designed to let a user talk in a moderated channel without giving them other channel moderation abilities, and users of higher privileges (such as halfops or chanops) may also speak in moderated channels.

### 使用例

原典に記述例はありません。

### 関連項目

- MODE コマンド（コマンド）
- Voice Prefix（モード・プレフィックス）
- Halfop Prefix（モード・プレフィックス）
- Operator Prefix（モード・プレフィックス）

---

## Secret Channel Mode
<!-- slug: mode-secret-channel-mode -->
**分類:** モード・プレフィックス
**種別:** チャンネルモード
**モード文字:** s
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#secret-channel-mode

### 書式

```
"+s"
```

### 引数

モードの付与対象とパラメータの要否は原典の節本文に記載されています。「説明」を参照してください。

### 説明

This mode is standard, and the mode letter used for it is `"+s"`.

This channel mode controls whether the channel is ‘secret’, and does not have any value.

A channel that is set to secret will not show up in responses to the `LIST` or `NAMES` command unless the client sending the command is joined to the channel. Likewise, secret channels will not show up in the `RPL_WHOISCHANNELS` `(319)` numeric unless the user the numeric is being sent to is joined to that channel.

### 使用例

原典に記述例はありません。

### 関連項目

- LIST コマンド（コマンド）
- NAMES コマンド（コマンド）
- MODE コマンド（コマンド）

---

## Protected Topic Mode
<!-- slug: mode-protected-topic-mode -->
**分類:** モード・プレフィックス
**種別:** チャンネルモード
**モード文字:** t
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#protected-topic-mode

### 書式

```
"+t"
```

### 引数

モードの付与対象とパラメータの要否は原典の節本文に記載されています。「説明」を参照してください。

### 説明

This mode is standard, and the mode letter used for it is `"+t"`.

This channel mode controls whether channel privileges are required to set the topic, and does not have any value.

If this mode is enabled, users must have channel privileges such as halfop or operator status in order to change the topic of a channel. In a channel that does not have this mode enabled, anyone may set the topic of the channel using the `TOPIC` command.

### 使用例

原典に記述例はありません。

### 関連項目

- TOPIC コマンド（コマンド）
- MODE コマンド（コマンド）
- Halfop Prefix（モード・プレフィックス）
- Operator Prefix（モード・プレフィックス）

---

## No External Messages Mode
<!-- slug: mode-no-external-messages-mode -->
**分類:** モード・プレフィックス
**種別:** チャンネルモード
**モード文字:** n
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#no-external-messages-mode

### 書式

```
"+n"
```

### 引数

モードの付与対象とパラメータの要否は原典の節本文に記載されています。「説明」を参照してください。

### 説明

This mode is standard, and the mode letter used for it is `"+n"`.

This channel mode controls whether users who are not joined to the channel can send messages to it, and does not have any value.

If this mode is enabled, users MUST be joined to the channel in order to send private messages and notices to the channel. If this mode is enabled and they try to send one of these to a channel they are not joined to, they will receive an `ERR_CANNOTSENDTOCHAN` `(404)` numeric and the message will not be sent to that channel.

### 使用例

原典に記述例はありません。

### 関連項目

- PRIVMSG コマンド（コマンド）
- NOTICE コマンド（コマンド）
- MODE コマンド（コマンド）

---

## Founder Prefix
<!-- slug: mode-founder-prefix -->
**分類:** モード・プレフィックス
**種別:** プレフィックス
**モード文字:** q
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#founder-prefix

### 書式

```
"+q"
```

### 引数

モードの付与対象とパラメータの要否は原典の節本文に記載されています。「説明」を参照してください。

### 説明

This mode is used in a large number of networks. The prefix and mode letter typically used for it, respectively, are `"~"` and `"+q"`.

This prefix shows that the given user is the ‘founder’ of the current channel and has full moderation control over it – ie, they are considered to ‘own’ that channel by the network. This prefix is typically only used on networks that have the concept of client accounts, and ownership of channels by those accounts.

### 使用例

原典に記述例はありません。

### 関連項目

- MODE コマンド（コマンド）

---

## Protected Prefix
<!-- slug: mode-protected-prefix -->
**分類:** モード・プレフィックス
**種別:** プレフィックス
**モード文字:** a
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#protected-prefix

### 書式

```
"+a"
```

### 引数

モードの付与対象とパラメータの要否は原典の節本文に記載されています。「説明」を参照してください。

### 説明

This mode is used in a large number of networks. The prefix and mode letter typically used for it, respectively, are `"&"` and `"+a"`.

Users with this mode cannot be kicked and cannot have this mode removed by other protected users. In some software, they may perform actions that operators can, but at a higher privilege level than operators. This prefix is typically only used on networks that have the concept of client accounts, and ownership of channels by those accounts.

### 使用例

原典に記述例はありません。

### 関連項目

- MODE コマンド（コマンド）

---

## Operator Prefix
<!-- slug: mode-operator-prefix -->
**分類:** モード・プレフィックス
**種別:** プレフィックス
**モード文字:** o
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#operator-prefix

### 書式

```
"+o"
```

### 引数

モードの付与対象とパラメータの要否は原典の節本文に記載されています。「説明」を参照してください。

### 説明

This mode is standard. The prefix and mode letter used for it, respectively, are `"@"` and `"+o"`.

Users with this mode may perform channel moderation tasks such as kicking users, applying channel modes, and set other users to operator (or lower) status.

### 使用例

原典に記述例はありません。

### 関連項目

- MODE コマンド（コマンド）

---

## Halfop Prefix
<!-- slug: mode-halfop-prefix -->
**分類:** モード・プレフィックス
**種別:** プレフィックス
**モード文字:** h
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#halfop-prefix

### 書式

```
"+h"
```

### 引数

モードの付与対象とパラメータの要否は原典の節本文に記載されています。「説明」を参照してください。

### 説明

This mode is widely used in networks today. The prefix and mode letter used for it, respectively, are `"%"` and `"+h"`.

Users with this mode may perform channel moderation tasks, but at a lower privilege level than operators. Which channel moderation tasks they can and cannot perform varies with server software and configuration.

### 使用例

原典に記述例はありません。

### 関連項目

- MODE コマンド（コマンド）

---

## Voice Prefix
<!-- slug: mode-voice-prefix -->
**分類:** モード・プレフィックス
**種別:** プレフィックス
**モード文字:** v
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#voice-prefix

### 書式

```
"+v"
```

### 引数

モードの付与対象とパラメータの要否は原典の節本文に記載されています。「説明」を参照してください。

### 説明

This mode is standard. The prefix and mode letter used for it, respectively, are `"+"` and `"+v"`.

Users with this mode may send messages to a channel that is moderated.

### 使用例

原典に記述例はありません。

### 関連項目

- Moderated Channel Mode（モード・プレフィックス）
- MODE コマンド（コマンド）

---
