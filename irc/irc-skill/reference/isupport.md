# ISUPPORT パラメータ

出典: 出典: <a href="https://www.rfc-editor.org/rfc/rfc1459.txt">RFC 1459</a>、<a href="https://www.rfc-editor.org/rfc/rfc2812.txt">RFC 2812</a>、<a href="https://modern.ircdocs.horse/">Modern IRC Client Protocol（modern.ircdocs.horse）</a>、<a href="https://ircv3.net/">IRCv3 仕様群（ircv3.net）</a>。このリファレンスは上記原典だけから組み立てたもので、仕様の意味は原典によります。原典に無い細部は補っていません。の各項目の出典欄を参照してください。
原典範囲: IRC リファレンス分類「ISUPPORT パラメータ」（35 項目）。項目は原典の節の順序です。

## AWAYLEN パラメータ
<!-- slug: isupport-awaylen -->
**分類:** ISUPPORT パラメータ
**トークン:** AWAYLEN
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#awaylen-parameter

### 書式

```
  Format: AWAYLEN=<number>
```

### 引数

- `Format: AWAYLEN=<number>`

### 説明

The `AWAYLEN` parameter indicates the maximum length for the `<reason>` of an `AWAY` command. If an `AWAY` `<reason>` has more characters than this parameter, it may be silently truncated by the server before being passed on to other clients. Clients MAY receive an `AWAY` `<reason>` that has more characters than this parameter.

The value MUST be specified and MUST be a positive integer.

### 使用例

```
  AWAYLEN=200

  AWAYLEN=307
```

### 関連項目

- AWAY コマンド（コマンド）
- RPL_ISUPPORT (005)（numeric 応答）

---

## CASEMAPPING パラメータ
<!-- slug: isupport-casemapping -->
**分類:** ISUPPORT パラメータ
**トークン:** CASEMAPPING
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#casemapping-parameter

### 書式

```
  Format: CASEMAPPING=<casemap>
```

### 引数

- `Format: CASEMAPPING=<casemap>`

### 説明

The `CASEMAPPING` parameter indicates what method the server uses to compare equality of case-insensitive strings (such as channel names and nicks).

The value MUST be specified and MUST be a string representing the method that the server uses.

The specified casemappings are as follows:

  
- 
**`ascii`**: Defines the characters `a` to `z` to be considered the lower-case equivalents of the characters `A` to `Z` only.
  
- 
**`rfc1459`**: Same as `'ascii'`, with the addition of the characters `'{'`, `'}'`, `'|'`, and `'^'` being considered the lower-case equivalents of the characters `'['`, `']'`, `'\'`, and `'~'` respectively.
  
- 
**`rfc1459-strict`**: Same casemapping as `'ascii'`, with the characters `'{'`, `'}'`, and `'|'` being the lower-case equivalents of `'['`, `']'`, and `'\'`, respectively. Note that the difference between this and `rfc1459` above is that in rfc1459-strict, `'^'` and `'~'` are not casefolded.
  
- 
**`rfc7613`**: Proposed casemapping which defines a method based on PRECIS, allowing additional Unicode characters to be correctly casemapped [link].

The value MUST be specified and is a string. Servers MAY advertise alternate casemappings to those above, but clients MAY NOT be able to understand or perform them. If the parameter is not published by the server at all, clients SHOULD assume `CASEMAPPING=rfc1459`.

Servers SHOULD AVOID using the `rfc1459` casemapping unless explicitly required for compatibility reasons or for linking with servers using it. The equivalency of the extra characters is not necessary nor useful today, and issues such as incorrect implementations and a conflict between matching masks exists.

### 使用例

```
  CASEMAPPING=ascii

  CASEMAPPING=rfc1459
```

### 関連項目

- RPL_ISUPPORT (005)（numeric 応答）

---

## CHANLIMIT パラメータ
<!-- slug: isupport-chanlimit -->
**分類:** ISUPPORT パラメータ
**トークン:** CHANLIMIT
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#chanlimit-parameter

### 書式

```
  Format: CHANLIMIT=<prefixes>:[limit]{,<prefixes>:[limit]}
```

### 引数

- `Format: CHANLIMIT=<prefixes>:[limit]{,<prefixes>:[limit]}`

### 説明

The `CHANLIMIT` parameter indicates the number of channels a client may join.

The value MUST be specified and is a list of `"<prefixes>:<limit>"` pairs, delimited by a comma `(',', 0x2C)`. `<prefixes>` is a list of channel prefix characters as defined in the `CHANTYPES` parameter. `<limit>` is OPTIONAL and if specified is a positive integer indicating the maximum number of these types of channels a client may join. If there is no limit to the number of these channels a client may join, `<limit>` will not be specified.

Clients should not assume other clients are limited to what is specified in the `CHANLIMIT` parameter.

### 使用例

```
  CHANLIMIT=#:25           ; indicates that clients may join 25 '#' channels

  CHANLIMIT=#&:50          ; indicates that clients may join 50 '#' and 50 '&' channels

  CHANLIMIT=#:70,&:        ; indicates that clients may join 70 '#' channels and any
                           number of '&' channels
```

### 関連項目

- RPL_ISUPPORT (005)（numeric 応答）
- CHANTYPES パラメータ（ISUPPORT パラメータ）

---

## CHANMODES パラメータ
<!-- slug: isupport-chanmodes -->
**分類:** ISUPPORT パラメータ
**トークン:** CHANMODES
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#chanmodes-parameter

### 書式

```
  Format: CHANMODES=A,B,C,D[,X,Y...]
```

### 引数

- `Format: CHANMODES=A,B,C,D[,X,Y...]`

### 説明

The `CHANMODES` parameter specifies the channel modes available and which types of arguments they do or do not take when using them with the `MODE` command.

The value lists the channel mode letters of **Type A**, **B**, **C**, and **D**, respectively, delimited by a comma `(',', 0x2C)`. The channel mode types are defined in the the `MODE` message description.

To allow for future extensions, a server MAY send additional types, delimited by a comma `(',', 0x2C)`. However, server authors SHOULD NOT extend this parameter without good reason, and SHOULD CONSIDER whether their mode would work as one of the existing types instead. The behaviour of any additional types is undefined.

Server MUST NOT list modes in this parameter that are also advertised in the `PREFIX` parameter. However, modes within the `PREFIX` parameter may be treated as type B modes.

### 使用例

```
  CHANMODES=b,k,l,imnpst

  CHANMODES=beI,k,l,BCMNORScimnpstz

  CHANMODES=beI,kfL,lj,psmntirRcOAQKVCuzNSMTGZ
```

### 関連項目

- MODE コマンド（コマンド）
- RPL_ISUPPORT (005)（numeric 応答）
- PREFIX パラメータ（ISUPPORT パラメータ）

---

## CHANNELLEN パラメータ
<!-- slug: isupport-channellen -->
**分類:** ISUPPORT パラメータ
**トークン:** CHANNELLEN
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#channellen-parameter

### 書式

```
  Format: CHANNELLEN=<string>
```

### 引数

- `Format: CHANNELLEN=<string>`

### 説明

The `CHANNELLEN` parameter specifies the maximum length of a channel name that a client may join. A client elsewhere on the network MAY join a channel with a larger name, but network administrators should take care to ensure this value stays consistent across the network.

The value MUST be specified and MUST be a positive integer.

### 使用例

```
  CHANNELLEN=32

  CHANNELLEN=50

  CHANNELLEN=64
```

### 関連項目

- RPL_ISUPPORT (005)（numeric 応答）

---

## CHANTYPES パラメータ
<!-- slug: isupport-chantypes -->
**分類:** ISUPPORT パラメータ
**トークン:** CHANTYPES
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#chantypes-parameter

### 書式

```
   Format: CHANTYPES=[string]
  Default: CHANTYPES=#
```

### 引数

- `Format: CHANTYPES=[string]`
- `Default: CHANTYPES=#`

### 説明

The `CHANTYPES` parameter indicates the channel prefix characters that are available on the current server. Common channel types are listed in the Channel Types section.

The value is OPTIONAL; if it is not present, it indicates that no channel types are supported. If the parameter is not published by the server at all, clients SHOULD assume `CHANTYPES=#&`, corresponding to the RFC1459 behavior.

### 使用例

```
  CHANTYPES=#

  CHANTYPES=&#

  CHANTYPES=#&
```

### 関連項目

- RPL_ISUPPORT (005)（numeric 応答）

---

## ELIST パラメータ
<!-- slug: isupport-elist -->
**分類:** ISUPPORT パラメータ
**トークン:** ELIST
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#elist-parameter

### 書式

```
  Format: ELIST=<string>
```

### 引数

- `Format: ELIST=<string>`

### 説明

The `ELIST` parameter indicates that the server supports search extensions to the `LIST` command.

The value MUST be specified, and is a non-delimited list of letters, each of which denote an extension. The letters MUST be treated as being case-insensitive.

The following search extensions are defined:

  
- 
**C**: Searching based on channel creation time, via the `"C<val"` and `"C>val"` modifiers to search for a channel that was created either less than `val` minutes ago, or more than `val` minutes ago, respectively
  
- 
**M**: Searching based on a mask.
  
- 
**N**: Searching based on a non-matching !mask. i.e., the opposite of `M`.
  
- 
**T**: Searching based on topic set time, via the `"T<val"` and `"T>val"` modifiers to search for a topic time that was set less than `val` minutes ago, or more than `val` minutes ago, respectively.
  
- 
**U**: Searching based on user count within the channel, via the `"<val"` and `">val"` modifiers to search for a channel that has less or more than `val` users, respectively.

    A widespread bug in existing implementations is to swap the semantics of `"C<val"` with `"C>val"`, and/or `"T<val"` with `"T>val"`, due to ambiguous legacy specifications. You should check the server you are using implements them as expected.

### 使用例

```
  ELIST=MNUCT

  ELIST=MU

  ELIST=CMNTU
```

### 関連項目

- LIST コマンド（コマンド）
- RPL_ISUPPORT (005)（numeric 応答）

---

## EXCEPTS パラメータ
<!-- slug: isupport-excepts -->
**分類:** ISUPPORT パラメータ
**トークン:** EXCEPTS
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#excepts-parameter

### 書式

```
  Format: EXCEPTS=[character]
   Empty: e
```

### 引数

- `Format: EXCEPTS=[character]`
- `Empty: e`

### 説明

The `EXCEPTS` parameter indicates that the server supports ban exceptions, as specified in the ban exception channel mode section.

The value is OPTIONAL and when not specified indicates that the letter `"e"` is used as the channel mode for ban exceptions. If the value is specified, the character indicates the letter which is used for ban exceptions.

### 使用例

```
  EXCEPTS

  EXCEPTS=e
```

### 関連項目

- RPL_ISUPPORT (005)（numeric 応答）

---

## EXTBAN パラメータ
<!-- slug: isupport-extban -->
**分類:** ISUPPORT パラメータ
**トークン:** EXTBAN
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#extban-parameter

### 書式

```
  Format: EXTBAN=[<prefix>],<types>
```

### 引数

- `Format: EXTBAN=[<prefix>],<types>`

### 説明

The `EXTBAN` parameter indicates the types of “extended ban masks” that the server supports.

`<prefix>` denotes the character that indicates an extban to the server and `<types>` is a list of characters indicating the types of extended bans the server supports. If `<prefix>` does not exist then the server does not require a prefix for extbans, and they should be sent with no prefix.

Extbans may allow clients to issue bans based on account name, SSL certificate fingerprints and other attributes, based on what the server supports.

Extban masks SHOULD also be supported for the ban exception and invite exception modes.

Ensure that extban masks are actually typically supported in ban exception and invite exception modes.

We should include a list of 'typical' extban characters and their associated meaning, but make sure we specify that these are not standardised and may change based on server software. See also the irc-defs `EXTBAN` list.

### 使用例

```
  EXTBAN=~,cqnr

  EXTBAN=~,qjncrRa

  EXTBAN=,ABCNOQRSTUcjmprsz
```

### 関連項目

- Invite-Exception Channel Mode（モード・プレフィックス）
- RPL_ISUPPORT (005)（numeric 応答）

---

## HOSTLEN パラメータ
<!-- slug: isupport-hostlen -->
**分類:** ISUPPORT パラメータ
**トークン:** HOSTLEN
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#hostlen-parameter

### 書式

```
  Format: HOSTLEN=<number>
  Status: Proposed
```

### 引数

- `Format: HOSTLEN=<number>`
- `Status: Proposed`

### 説明

The `HOSTLEN` parameter indicates the maximum length that a hostname may be on the server (whether cloaked, spoofed, or a looked-up domain name). Networks SHOULD be consistent with this value across different servers.

If a looked-up domain name is longer than this length, the server SHOULD opt to use the IP address instead, so that the hostname is underneath this length.

The value MUST be specified and MUST be a positive integer.

### 使用例

```
  HOSTLEN=63
  HOSTLEN=64
```

### 関連項目

- RPL_ISUPPORT (005)（numeric 応答）

---

## INVEX パラメータ
<!-- slug: isupport-invex -->
**分類:** ISUPPORT パラメータ
**トークン:** INVEX
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#invex-parameter

### 書式

```
  Format: INVEX=[character]
   Empty: I
```

### 引数

- `Format: INVEX=[character]`
- `Empty: I`

### 説明

The `INVEX` parameter indicates that the server supports invite exceptions, as specified in the invite exception channel mode section.

The value is OPTIONAL and when not specified indicates that the letter `"I"` is used as the channel mode for invite exceptions. If the value is specified, the character indicates the letter which is used for invite exceptions.

### 使用例

```
  INVEX

  INVEX=I
```

### 関連項目

- Invite-Exception Channel Mode（モード・プレフィックス）
- RPL_ISUPPORT (005)（numeric 応答）

---

## KICKLEN パラメータ
<!-- slug: isupport-kicklen -->
**分類:** ISUPPORT パラメータ
**トークン:** KICKLEN
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#kicklen-parameter

### 書式

```
  Format: KICKLEN=<length>
```

### 引数

- `Format: KICKLEN=<length>`

### 説明

The `KICKLEN` parameter indicates the maximum length for the `<reason>` of a `KICK` command. If a `KICK` `<reason>` has more characters than this parameter, it may be silently truncated by the server before being passed on to other clients. Clients MAY receive a `KICK` `<reason>` that has more characters than this parameter.

The value MUST be specified and MUST be a positive integer.

### 使用例

```
  KICKLEN=255

  KICKLEN=307
```

### 関連項目

- KICK コマンド（コマンド）
- RPL_ISUPPORT (005)（numeric 応答）

---

## MAXLIST パラメータ
<!-- slug: isupport-maxlist -->
**分類:** ISUPPORT パラメータ
**トークン:** MAXLIST
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#maxlist-parameter

### 書式

```
  Format: MAXLIST=<modes>:<limit>{,<modes>:<limit>}
```

### 引数

- `Format: MAXLIST=<modes>:<limit>{,<modes>:<limit>}`

### 説明

The `MAXLIST` parameter specifies how many “variable” modes of type A that have been defined in the `CHANMODES` parameter that a client may set in total on a channel.

The value MUST be specified and is a list of `<modes>:<limit>` pairs, delimited by a comma `(',', 0x2C)`. `<modes>` is a list of type A modes defined in `CHANMODES`. `<limit>` is a positive integer specifying the maximum number of entries that all of the modes in `<modes>`, combined, may set on a channel.

A client MUST NOT make any assumptions on how many mode entries may actually exist on any given channel. This limit only applies to the client setting new modes of the given types, and other clients may have different limits.

### 使用例

```
  MAXLIST=beI:25           ; indicates that a client may set up to a total of 25 of a
                           combination of "b", "e", and "I" modes.

  MAXLIST=b:60,e:60,I:60   ; indicates that a client may set up to 60 "b" modes,
                           "e" modes, and 60 "I" modes.

  MAXLIST=beI:100,q:50     ; indicates that a client may set up to a total of 100 of
                           a combination of "b", "e", and "I" modes, and that they
                           may set up to 50 "q" modes.
```

### 関連項目

- CHANMODES パラメータ（ISUPPORT パラメータ）
- RPL_ISUPPORT (005)（numeric 応答）

---

## MAXTARGETS パラメータ
<!-- slug: isupport-maxtargets -->
**分類:** ISUPPORT パラメータ
**トークン:** MAXTARGETS
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#maxtargets-parameter

### 書式

```
  Format: MAXTARGETS=[number]
```

### 引数

- `Format: MAXTARGETS=[number]`

### 説明

The `MAXTARGETS` parameter specifies the maximum number of targets a `PRIVMSG` or `NOTICE` command may have, and may apply to other commands based on server software.

The value is OPTIONAL and if specified, `[number]` is a positive integer representing the maximum number of targets those commands may have. If there is no limit, then `[number]` MAY not be specified.

The `TARGMAX` parameter SHOULD be advertised instead of or in addition to this parameter. `TARGMAX` is intended to replace `MAXTARGETS` as that parameter is more clear about which commands limits apply to.

### 使用例

```
  MAXTARGETS=4

  MAXTARGETS=20
```

### 関連項目

- PRIVMSG コマンド（コマンド）
- NOTICE コマンド（コマンド）
- RPL_ISUPPORT (005)（numeric 応答）
- TARGMAX パラメータ（ISUPPORT パラメータ）

---

## MODES パラメータ
<!-- slug: isupport-modes -->
**分類:** ISUPPORT パラメータ
**トークン:** MODES
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#modes-parameter

### 書式

```
  Format: MODES=[number]
```

### 引数

- `Format: MODES=[number]`

### 説明

The `MODES` parameter specifies how many ‘variable’ modes may be set on a channel by a single `MODE` command from a client. A ‘variable’ mode is defined as being a type A, B or C mode as defined in the `CHANMODES` parameter, or in the channel modes specified in the `PREFIX` parameter.

A client SHOULD NOT issue more ‘variable’ modes than this in a single `MODE` command. A server MAY however issue more ‘variable’ modes than this in a single `MODE` message. The value is OPTIONAL and when not specified indicates that there is no limit to the number of ‘variable’ modes that may be set in a single client `MODE` command. If the parameter is not published by the server at all, clients SHOULD assume `MODES=3`, corresponding to the RFC1459 behavior.

If the value is specified, it MUST be a positive integer.

### 使用例

```
  MODES=4

  MODES=12

  MODES=20
```

### 関連項目

- MODE コマンド（コマンド）
- CHANMODES パラメータ（ISUPPORT パラメータ）
- RPL_ISUPPORT (005)（numeric 応答）
- PREFIX パラメータ（ISUPPORT パラメータ）

---

## NETWORK パラメータ
<!-- slug: isupport-network -->
**分類:** ISUPPORT パラメータ
**トークン:** NETWORK
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#network-parameter

### 書式

```
  Format: NETWORK=<string>
```

### 引数

- `Format: NETWORK=<string>`

### 説明

The `NETWORK` parameter indicates the name of the IRC network that the client is connected to. This parameter is advertised for INFORMATIONAL PURPOSES ONLY. Clients SHOULD NOT use this value to make assumptions about supported features on the server as networks may change server software and configuration at any time.

### 使用例

```
  NETWORK=EFNet

  NETWORK=Rizon

  NETWORK=Example\x20Network
```

### 関連項目

- RPL_ISUPPORT (005)（numeric 応答）

---

## NICKLEN パラメータ
<!-- slug: isupport-nicklen -->
**分類:** ISUPPORT パラメータ
**トークン:** NICKLEN
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#nicklen-parameter

### 書式

```
   Format: NICKLEN=<number>
```

### 引数

- `Format: NICKLEN=<number>`

### 説明

The `NICKLEN` parameter indicates the maximum length of a nickname that a client may set. Clients on the network MAY have longer nicks than this.

The value MUST be specified and MUST be a positive integer. `30` or `31` are typical values for this parameter advertised by servers today.

### 使用例

```
  NICKLEN=9

  NICKLEN=30

  NICKLEN=31
```

### 関連項目

- RPL_ISUPPORT (005)（numeric 応答）

---

## PREFIX パラメータ
<!-- slug: isupport-prefix -->
**分類:** ISUPPORT パラメータ
**トークン:** PREFIX
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#prefix-parameter

### 書式

```
   Format: PREFIX=[(modes)prefixes]
  Default: PREFIX=(ov)@+
```

### 引数

- `Format: PREFIX=[(modes)prefixes]`
- `Default: PREFIX=(ov)@+`

### 説明

Within channels, clients can have different statuses, denoted by single-character prefixes. The `PREFIX` parameter specifies these prefixes and the channel mode characters that they are mapped to. There is a one-to-one mapping between prefixes and channel modes. The prefixes in this parameter are in descending order, from the prefix that gives the most privileges to the prefix that gives the least.

The typical prefixes advertised in this parameter are listed in the Channel Membership Prefixes section.

The value is OPTIONAL and when it is not specified indicates that no prefixes are supported. If the parameter is not published by the server at all, clients SHOULD assume `PREFIX=(ov)@+`, corresponding to the RFC1459 behavior.

### 使用例

```
  PREFIX=(ov)@+

  PREFIX=(ohv)@%+

  PREFIX=(qaohv)~&@%+
```

### 関連項目

- RPL_ISUPPORT (005)（numeric 応答）

---

## SAFELIST パラメータ
<!-- slug: isupport-safelist -->
**分類:** ISUPPORT パラメータ
**トークン:** SAFELIST
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#safelist-parameter

### 書式

```
  Format: SAFELIST
```

### 引数

- `Format: SAFELIST`

### 説明

If `SAFELIST` parameter is advertised, the server ensures that a client may perform the `LIST` command without being disconnected due to the large volume of data the `LIST` command generates.

The `SAFELIST` parameter MUST NOT be specified with a value.

### 使用例

```
  SAFELIST
```

### 関連項目

- LIST コマンド（コマンド）
- RPL_ISUPPORT (005)（numeric 応答）

---

## SILENCE パラメータ
<!-- slug: isupport-silence -->
**分類:** ISUPPORT パラメータ
**トークン:** SILENCE
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#silence-parameter

### 書式

```
  Format: SILENCE[=<limit>]
```

### 引数

- `Format: SILENCE[=<limit>]`

### 説明

The `SILENCE` parameter indicates the maximum number of entries a client can have in their silence list.

The value is OPTIONAL and if specified is a positive integer. If the value is not specified, the server does not support the `SILENCE` command.

Most IRC clients also include client-side filter/ignore lists as an alternative to this command.

### 使用例

```
  SILENCE

  SILENCE=15

  SILENCE=32
```

### 関連項目

- RPL_ISUPPORT (005)（numeric 応答）

---

## STATUSMSG パラメータ
<!-- slug: isupport-statusmsg -->
**分類:** ISUPPORT パラメータ
**トークン:** STATUSMSG
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#statusmsg-parameter

### 書式

```
  Format: STATUSMSG=<string>
```

### 引数

- `Format: STATUSMSG=<string>`

### 説明

The `STATUSMSG` parameter indicates that the server supports a method for clients to send a message via the `PRIVMSG` / `NOTICE` commands to those people on a channel with (one of) the specified channel membership prefixes.

The value MUST be specified and MUST be a list of prefixes as specified in the `PREFIX` parameter. Most servers today advertise every prefix in their `PREFIX` parameter in `STATUSMSG`.

### 使用例

```
  STATUSMSG=@+

  STATUSMSG=@%+

  STATUSMSG=~&@%+
```

### 関連項目

- PRIVMSG コマンド（コマンド）
- NOTICE コマンド（コマンド）
- PREFIX パラメータ（ISUPPORT パラメータ）
- RPL_ISUPPORT (005)（numeric 応答）

---

## TARGMAX パラメータ
<!-- slug: isupport-targmax -->
**分類:** ISUPPORT パラメータ
**トークン:** TARGMAX
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#targmax-parameter

### 書式

```
  Format: TARGMAX=[<command>:[limit]{,<command>:[limit]}]
```

### 引数

- `Format: TARGMAX=[<command>:[limit]{,<command>:[limit]}]`

### 説明

Certain client commands MAY contain multiple targets, delimited by a comma `(',', 0x2C)`. The `TARGMAX` parameter defines the maximum number of targets allowed for commands which accept multiple targets. If this parameter is not advertised or a value is not sent then a client SHOULD assume that no commands except the `JOIN` and `PART` commands accept multiple parameters.

The value is OPTIONAL and is a set of `<command>:<limit>` pairs, delimited by a comma `(',', 0x2C)`. `<command>` is the name of a client command. `<limit>` is the maximum number of targets which that command accepts. If `<limit>` is specified, it is a positive integer. If `<limit>` is not specified, then there is no maximum number of targets for that command. Clients MUST treat `<command>` as case-insensitive.

### 使用例

```
  TARGMAX=PRIVMSG:3,WHOIS:1,JOIN:

  TARGMAX=NAMES:1,LIST:1,KICK:1,WHOIS:1,PRIVMSG:4,NOTICE:4,ACCEPT:,MONITOR:

  TARGMAX=ACCEPT:,KICK:1,LIST:1,NAMES:1,NOTICE:4,PRIVMSG:4,WHOIS:1
```

### 関連項目

- RPL_ISUPPORT (005)（numeric 応答）

---

## TOPICLEN パラメータ
<!-- slug: isupport-topiclen -->
**分類:** ISUPPORT パラメータ
**トークン:** TOPICLEN
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#topiclen-parameter

### 書式

```
  Format: TOPICLEN=<number>
```

### 引数

- `Format: TOPICLEN=<number>`

### 説明

The `TOPICLEN` parameter indicates the maximum length of a topic that a client may set on a channel. Channels on the network MAY have topics with longer lengths than this.

The value MUST be specified and MUST be a positive integer. `307` is the typical value for this parameter advertised by servers today.

### 使用例

```
  TOPICLEN=307

  TOPICLEN=390
```

### 関連項目

- RPL_ISUPPORT (005)（numeric 応答）

---

## USERLEN パラメータ
<!-- slug: isupport-userlen -->
**分類:** ISUPPORT パラメータ
**トークン:** USERLEN
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#userlen-parameter

### 書式

```
  Format: USERLEN=<number>
  Status: Proposed
```

### 引数

- `Format: USERLEN=<number>`
- `Status: Proposed`

### 説明

The `USERLEN` parameter indicates the maximum length that a username may be on the server. Networks SHOULD be consistent with this value across different servers. As noted in the `USER` message, the tilde prefix (`"~"`), if it exists, contributes to the length of the username and would be included in this parameter.

The value MUST be specified and MUST be a positive integer.

### 使用例

```
  USERLEN=12
  USERLEN=18
```

### 関連項目

- USER コマンド（コマンド）
- RPL_ISUPPORT (005)（numeric 応答）

---

## ACCOUNTEXTBAN パラメータ
<!-- slug: isupport-accountextban -->
**分類:** ISUPPORT パラメータ
**トークン:** ACCOUNTEXTBAN
**定義仕様:** Account Extended Ban
**出典:** IRCv3: Account Extended Ban https://ircv3.net/specs/extensions/account-extban

### 書式

```
ACCOUNTEXTBAN=R
```

### 引数

- `ACCOUNTEXTBAN=R`

### 説明

Servers publishing the `ACCOUNTEXTBAN` ISUPPORT token allow clients to construct ban masks matching account names.
Servers publishing the `ACCOUNTEXTBAN` token MUST also publish the `EXTBAN` token.
The value of the `ACCOUNTEXTBAN` token is a comma-separated list of names for the extended ban type which matches account names.
Servers MUST support matching exact account names.
Servers MAY support matching account masks and other server-specific extensions.

### 使用例

原典に記述例はありません。

### 関連項目

- Account Extended Ban（IRCv3 拡張仕様）
- RPL_ISUPPORT (005)（numeric 応答）
- Feature Advertisement（機能広告）（基盤・書式・接続登録）

---

## BOT パラメータ
<!-- slug: isupport-bot -->
**分類:** ISUPPORT パラメータ
**トークン:** BOT
**定義仕様:** Bot Mode
**出典:** IRCv3: Bot Mode https://ircv3.net/specs/extensions/bot-mode

### 書式

```
BOT=B
```

### 引数

- `BOT=B`

### 説明

Servers publishing the `BOT` ISUPPORT token let clients mark themselves as bots by setting a user mode. The value of the `BOT` token is the mode character which is used to enable bot mode and is also the flag used in `WHO` responses of bots (e.g. `BOT=B` or `BOT=b`).

When a client is marked as a bot, they are given a special numeric as part of their `WHOIS` response, it is indicated in their `WHO` flags, and servers may include the `bot` tag on that client’s outgoing messages.

### 使用例

原典に記述例はありません。

### 関連項目

- Bot Mode（IRCv3 拡張仕様）
- RPL_ISUPPORT (005)（numeric 応答）
- Feature Advertisement（機能広告）（基盤・書式・接続登録）

---

## CHATHISTORY パラメータ
<!-- slug: isupport-chathistory -->
**分類:** ISUPPORT パラメータ
**トークン:** CHATHISTORY
**定義仕様:** chathistory Extension
**出典:** IRCv3: chathistory Extension https://ircv3.net/specs/extensions/chathistory

### 書式

```
CHATHISTORY=50
```

### 引数

- `CHATHISTORY=50`

### 説明

This specification defines two ISUPPORT tokens.

`CHATHISTORY` MUST be sent to the client to state the maximum number of messages a client can request in a single command, e.g., `CHATHISTORY=50`. If `0`, the client SHOULD assume that there is no maximum number of messages.

`MSGREFTYPES` SHOULD be sent, with a comma-separated list of types of message references they support as parameter to `CHATHISTORY` commands, in order of decreasing preference. Clients MUST ignore any type they do not support. The currently defined list of types is:

 
- `timestamp`, to reference messages by their timestamp
 
- `msgid`, to reference them by their `msgid`

If `MSGREFTYPES` is missing, clients SHOULD assume the server supports both and has no preference.

### 使用例

原典に記述例はありません。

### 関連項目

- chathistory Extension（IRCv3 拡張仕様）
- RPL_ISUPPORT (005)（numeric 応答）

---

## MSGREFTYPES パラメータ
<!-- slug: isupport-msgreftypes -->
**分類:** ISUPPORT パラメータ
**トークン:** MSGREFTYPES
**定義仕様:** chathistory Extension
**出典:** IRCv3: chathistory Extension https://ircv3.net/specs/extensions/chathistory

### 書式

```
MSGREFTYPES=<value>
```

### 引数

- `MSGREFTYPES=<value>`

### 説明

This specification defines two ISUPPORT tokens.

`CHATHISTORY` MUST be sent to the client to state the maximum number of messages a client can request in a single command, e.g., `CHATHISTORY=50`. If `0`, the client SHOULD assume that there is no maximum number of messages.

`MSGREFTYPES` SHOULD be sent, with a comma-separated list of types of message references they support as parameter to `CHATHISTORY` commands, in order of decreasing preference. Clients MUST ignore any type they do not support. The currently defined list of types is:

 
- `timestamp`, to reference messages by their timestamp
 
- `msgid`, to reference them by their `msgid`

If `MSGREFTYPES` is missing, clients SHOULD assume the server supports both and has no preference.

### 使用例

原典に記述例はありません。

### 関連項目

- chathistory Extension（IRCv3 拡張仕様）
- RPL_ISUPPORT (005)（numeric 応答）

---

## CLIENTTAGDENY パラメータ
<!-- slug: isupport-clienttagdeny -->
**分類:** ISUPPORT パラメータ
**トークン:** CLIENTTAGDENY
**定義仕様:** Message Tags
**出典:** IRCv3: Message Tags https://ircv3.net/specs/extensions/message-tags

### 書式

```
CLIENTTAGDENY=*
```

### 引数

- `CLIENTTAGDENY=*`

### 説明

This specification defines the optional `CLIENTTAGDENY` token for use in `RPL_ISUPPORT` (005) responses.

Servers SHOULD use this token to communicate to clients that certain client-only tags are blocked and will be silently ignored. Blocking client-only tags is not a recommended default behaviour, but server administrators might wish to do so for moderation reasons.

This token allows clients to selectively remove features from their user interface that rely on any client-only tag that the server has blocked.

Note that blocking tags will not necessarily block the message that the tag is attached to.

Clients MAY still send blocked tags to the server.

The `CLIENTTAGDENY` token value is a comma `,` (0x2C) separated list of blocked client-only tags. The client-only prefix (`+`) is omitted when a tag appears in this list.

An asterisk `*` (0x2A) indicates that **all** client-only tags are blocked. When used, this MUST be the first item in the list.

A hyphen `-` (0x2D) indicates that a block is negated, i.e. when certain client-only tags are exempt from a catch-all block.

An empty or missing `CLIENTTAGDENY` matches the default case and indicates that all client-only tags are allowed.
     
#### 
          `CLIENTTAGDENY` examples 
     

An example where all client-only tags are allowed (omitting the token entirely is recommended instead)

An example where all client-only tags are blocked

An example where the `+foo` and `+example/bar` client-only tags are allowed but all others are blocked

An example where only the `+foo` and `+example/bar` client-only tags are blocked

### 使用例

```
CLIENTTAGDENY=
```

```
CLIENTTAGDENY=*
```

### 関連項目

- Message Tags（IRCv3 拡張仕様）
- RPL_ISUPPORT (005)（numeric 応答）

---

## MONITOR パラメータ
<!-- slug: isupport-monitor -->
**分類:** ISUPPORT パラメータ
**トークン:** MONITOR
**定義仕様:** Monitor
**出典:** IRCv3: Monitor https://ircv3.net/specs/extensions/monitor

### 書式

```
MONITOR=100
```

### 引数

- `MONITOR=100`

### 説明

Currently, `ISON` requests by clients use a large amount of bandwidth.  It is
expected that it is more efficient for this to be done by the server at the 
expense of cpu cycles.  This specification deprecates both the `ISON` and
legacy `WATCH` extensions.

### 使用例

原典に記述例はありません。

### 関連項目

- Monitor（IRCv3 拡張仕様）
- RPL_ISUPPORT (005)（numeric 応答）

---

## UHNAMES パラメータ
<!-- slug: isupport-uhnames -->
**分類:** ISUPPORT パラメータ
**トークン:** UHNAMES
**定義仕様:** userhost-in-names Extension
**出典:** IRCv3: userhost-in-names Extension https://ircv3.net/specs/extensions/userhost-in-names

### 書式

```
UHNAMES=<value>
```

### 引数

- `UHNAMES=<value>`

### 説明

The `userhost-in-names` capability extends the NAMES reply messages
(`RPL_NAMREPLY`) to contain the full hostmask (nick!user@host) of every user
listed.

Historical note: Some older (pre-IRCv3) software implements the same extension
as `PROTOCTL UHNAMES` and advertises it using the `UHNAMES` token in
`RPL_ISUPPORT`; some implementations support enabling the same capability using
either CAP or PROTOCTL. New servers or clients SHOULD NOT implement the
PROTOCTL method, although they may still do so for compatibility with older
software.

Software supporting userhost-in-names: briskd, Ergo, IRCCloud Teams, ircd-hybrid, InspIRCd, ircu2, juno, Nefarious IRCu, Solanum, UnrealIRCd, AdiIRC, bIRC, catgirl, glirc, Halloy, IRCafe, Konversation, KVIrc, Mango, mIRC, Quassel, Textual, WeeChat, ZoiteChat, IRCCloud, Kiwi IRC, The Lounge, PIRC.pl web client, Obby, jWebIRC, CoreIRC, Palaver, Quasseldroid, IRCCloud (as Server), KiwiBNC (as Server), KiwiBNC (as Client), pounce (as Server), pounce (as Client), ZNC (as Server), ZNC (as Client), BitBot, Eggdrop, Limnoria, Sopel (ex Willie), ChatSharp, Communi, girc, irc-framework, ircrobots, Kitteh IRC Client Library, pydle, Rust irc, Warren, BitlBee, Matrix2051, PyLink (clientbot mode)

### 使用例

```
--> NAMES #atheme
:irc.bnc.im 353 guest = #atheme :Rylee!rylai@localhost somasonic!andrew@somasonic.org
:irc.bnc.im 366 guest #atheme :End of /NAMES list
```

### 関連項目

- userhost-in-names Extension（IRCv3 拡張仕様）
- RPL_ISUPPORT (005)（numeric 応答）

---

## UTF8ONLY パラメータ
<!-- slug: isupport-utf8only -->
**分類:** ISUPPORT パラメータ
**トークン:** UTF8ONLY
**定義仕様:** UTF8ONLY ISUPPORT token
**出典:** IRCv3: UTF8ONLY ISUPPORT token https://ircv3.net/specs/extensions/utf8-only

### 書式

```
UTF8ONLY=<value>
```

### 引数

- `UTF8ONLY=<value>`

### 説明

This specification introduces a new token `UTF8ONLY` that servers can include in their ISUPPORT (`005`) output. Servers publishing this token MUST NOT relay content (such as `PRIVMSG` or `NOTICE` message data, channel topics, or realnames) containing non-UTF-8 data to clients. Clients implementing this specification MUST NOT send non-UTF-8 data to the server once they have seen this token. Server handling of such messages is implementation-defined; for example, they MAY send the `INVALID_UTF8` code described below, or respond in some other way.

If a client implementing this specification sees this token, they MUST set their outgoing encoding to UTF-8 without requiring any user intervention. This allows clients to work transparently on networks that only allow UTF-8 traffic.

### 使用例

原典に記述例はありません。

### 関連項目

- UTF8ONLY ISUPPORT token（IRCv3 拡張仕様）
- RPL_ISUPPORT (005)（numeric 応答）
- Feature Advertisement（機能広告）（基盤・書式・接続登録）

---

## WHOX パラメータ
<!-- slug: isupport-whox -->
**分類:** ISUPPORT パラメータ
**トークン:** WHOX
**定義仕様:** WHOX
**出典:** IRCv3: WHOX https://ircv3.net/specs/extensions/whox

### 書式

```
WHOX=<value>
```

### 引数

- `WHOX=<value>`

### 説明

Servers supporting this specification MUST include the `WHOX` token in
`RPL_ISUPPORT` without any value. Clients MUST accept `WHOX` tokens with a
value for forwards compatibility.

### 使用例

原典に記述例はありません。

### 関連項目

- WHOX（IRCv3 拡張仕様）
- RPL_ISUPPORT (005)（numeric 応答）

---

## draft/ACCOUNTREQUIRED パラメータ
<!-- slug: isupport-draft-accountrequired -->
**分類:** ISUPPORT パラメータ
**トークン:** draft/ACCOUNTREQUIRED
**定義仕様:** account-registration Extension
**出典:** IRCv3: account-registration Extension https://ircv3.net/specs/extensions/account-registration

### 書式

```
draft/ACCOUNTREQUIRED=<value>
```

### 引数

- `draft/ACCOUNTREQUIRED=<value>`

### 説明

This specification also defines the `draft/ACCOUNTREQUIRED` ISUPPORT token. If
present, it indicates that the connection to the server cannot be completed
unless the clients authenticates, typically via SASL. Note, the absence of this
token does not indicate that connection registration can be completed without
authentication; it may be disallowed due to specific properties of the
connection (e.g. an untrustworthy IP address), which will be indicated instead
by `FAIL * ACCOUNT_REQUIRED`. If the capability value
`draft/account-registration=before-connect` is advertised, clients should
respond to both of these conditions by suggesting that the user register an
account.

### 使用例

原典に記述例はありません。

### 関連項目

- account-registration Extension（IRCv3 拡張仕様）
- RPL_ISUPPORT (005)（numeric 応答）

---

## draft/ICON パラメータ
<!-- slug: isupport-draft-icon -->
**分類:** ISUPPORT パラメータ
**トークン:** draft/ICON
**定義仕様:** Network Icon
**出典:** IRCv3: Network Icon https://ircv3.net/specs/extensions/network-icon

### 書式

```
draft/ICON=https://example.org/icon.svg
```

### 引数

- `draft/ICON=https://example.org/icon.svg`

### 説明

If a server publishes a `draft/ICON` ISUPPORT token, the value MUST be a URL to an image. This image SHOULD be square. The URL SHOULD use the “https” scheme.

The URL MAY contain the `{size}` template variable that clients MAY replace with an integer to request a specific image size in pixels.  Clients MUST treat this template variable as a hint and MUST NOT assume that they will get the exact same size image back as requested. Servers advertising a URL with the `{size}` variable SHOULD serve a default size when the literal string {size} is requested, in order to support clients that do not perform URL template interpolation.

Servers MAY implement extended-isupport to allow clients to fetch the network icon before connection registration.

### 使用例

原典に記述例はありません。

### 関連項目

- Network Icon（IRCv3 拡張仕様）
- RPL_ISUPPORT (005)（numeric 応答）

---
