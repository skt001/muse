# numeric 応答

出典: 出典: <a href="https://www.rfc-editor.org/rfc/rfc1459.txt">RFC 1459</a>、<a href="https://www.rfc-editor.org/rfc/rfc2812.txt">RFC 2812</a>、<a href="https://modern.ircdocs.horse/">Modern IRC Client Protocol（modern.ircdocs.horse）</a>、<a href="https://ircv3.net/">IRCv3 仕様群（ircv3.net）</a>。このリファレンスは上記原典だけから組み立てたもので、仕様の意味は原典によります。原典に無い細部は補っていません。の各項目の出典欄を参照してください。
原典範囲: IRC リファレンス分類「numeric 応答」（200 項目）。項目は原典の節の順序です。

## RPL_WELCOME (001)
<!-- slug: num-001-rpl_welcome -->
**分類:** numeric 応答
**numeric:** 001
**名前:** RPL_WELCOME
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#rplwelcome-001

### 書式

```
  "<client> :Welcome to the <networkname> Network, <nick>[!<user>@<host>]"
```

### 引数

- `"<client> :Welcome to the <networkname> Network, <nick>[!<user>@<host>]"`

### 説明

The first message sent after client registration, this message introduces the client to the network. The text used in the last param of this message varies wildly.

Servers that implement spoofed hostmasks in any capacity SHOULD NOT include the extended (complete) hostmask in the last parameter of this reply, either for all clients or for those whose hostnames have been spoofed. This is because some clients try to extract the hostname from this final parameter of this message and resolve this hostname, in order to discover their ‘local IP address’.

Clients MUST NOT try to extract the hostname from the final parameter of this message and then attempt to resolve this hostname. This method of operation WILL BREAK and will cause issues when the server returns a spoofed hostname.

### 使用例

原典に記述例はありません。

### 関連項目

- なし

---

## RPL_YOURHOST (002)
<!-- slug: num-002-rpl_yourhost -->
**分類:** numeric 応答
**numeric:** 002
**名前:** RPL_YOURHOST
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#rplyourhost-002

### 書式

```
  "<client> :Your host is <servername>, running version <version>"
```

### 引数

- `"<client> :Your host is <servername>, running version <version>"`

### 説明

Part of the post-registration greeting, this numeric returns the name and software/version of the server the client is currently connected to. The text used in the last param of this message varies wildly.

### 使用例

原典に記述例はありません。

### 関連項目

- なし

---

## RPL_CREATED (003)
<!-- slug: num-003-rpl_created -->
**分類:** numeric 応答
**numeric:** 003
**名前:** RPL_CREATED
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#rplcreated-003

### 書式

```
  "<client> :This server was created <datetime>"
```

### 引数

- `"<client> :This server was created <datetime>"`

### 説明

Part of the post-registration greeting, this numeric returns a human-readable date/time that the server was started or created. The text used in the last param of this message varies wildly.

### 使用例

原典に記述例はありません。

### 関連項目

- なし

---

## RPL_MYINFO (004)
<!-- slug: num-004-rpl_myinfo -->
**分類:** numeric 応答
**numeric:** 004
**名前:** RPL_MYINFO
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#rplmyinfo-004

### 書式

```
  "<client> <servername> <version> <available user modes>
  <available channel modes> [<channel modes with a parameter>]"
```

### 引数

- `"<client> <servername> <version> <available user modes> <available channel modes> [<channel modes with a parameter>]"`

### 説明

Part of the post-registration greeting. Clients SHOULD discover available features using `RPL_ISUPPORT` tokens rather than the mode letters listed in this reply.

### 使用例

原典に記述例はありません。

### 関連項目

- なし

---

## RPL_ISUPPORT (005)
<!-- slug: num-005-rpl_isupport -->
**分類:** numeric 応答
**numeric:** 005
**名前:** RPL_ISUPPORT
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#rplisupport-005

### 書式

```
  "<client> <1-13 tokens> :are supported by this server"
```

### 引数

- `"<client> <1-13 tokens> :are supported by this server"`

### 説明

The ABNF representation for an `RPL_ISUPPORT` token is:

As the maximum number of message parameters to any reply is 15, the maximum number of `RPL_ISUPPORT` tokens that can be advertised is 13. To counter this, a server MAY issue multiple `RPL_ISUPPORT` numerics. A server MUST issue at least one `RPL_ISUPPORT` numeric after client registration has completed. It MUST be issued before further commands from the client are processed.

When clients send a `VERSION` command to an external server (i.e. not the one they’re currently connected to), they receive the appropriate information from that server. That external server’s `ISUPPORT` tokens are sent to the client using the `105` (`RPL_REMOTEISUPPORT`) numeric instead of `005`, to ensure that clients don’t process and start using these tokens sent by an external server. The format of the `105` message is exactly the same as `RPL_ISUPPORT` – the numeric itself is the only difference.

A token is of the form `PARAMETER`, `PARAMETER=VALUE` or `-PARAMETER`. Servers MUST send the parameter as upper-case text.

Tokens of the form `PARAMETER` or `PARAMETER=VALUE` are used to advertise features or information to clients. A parameter MAY have a default value and value MAY be empty when sent by servers. Unless otherwise stated, when a parameter contains a value, the value MUST be treated as being case sensitive. The value MAY contain multiple fields, if this is the case the fields SHOULD be delimited with a comma character `(",", 0x2C)`. The value MAY contain escape sequences: `\x20` for the space character `(" ", 0x20)`, `\x5C` for the backslash character `("\", 0x5C)` and `\x3D` for the equal character `("=", 0x3D)`.

If the value of a parameter changes, the server SHOULD re-advertise the parameter with the new value in an `RPL_ISUPPORT` reply. An example of this is a client becoming an IRC operator and their `CHANLIMIT` changing.

Tokens of the form `-PARAMETER` are used to negate a previously specified parameter. If the client receives a token like this, the client MUST consider that parameter to be removed and revert to the behaviour that would occur if the parameter was not specified. The client MUST act as though the paramater is no longer advertised to it. These tokens are intended to allow servers to change their features without disconnecting clients. Tokens of this form MUST NOT contain a value field.

The server MAY negate parameters which have not been previously advertised; in this case, the client MUST ignore the token.

A single `RPL_ISUPPORT` reply MUST NOT contain the same parameter multiple times nor advertise and negate the same parameter. However, the server is free to advertise or negate the same parameter in separate replies.

See the Feature Advertisement section for more details on this numeric. A list of parameters is available in the `RPL_ISUPPORT` Parameters section.

### 原典間の違い

RFC 1459 と RFC 2812 の numeric 一覧にはこの名前はありません（modern または IRCv3 で定義された numeric です）。

### 使用例

```
  token      =  *1"-" parameter / parameter *1( "=" value )
  parameter  =  1*20 (letter / "." / "/")
  value      =  * letpun
  letter     =  ALPHA / DIGIT
  punct      =  %d33-47 / %d58-64 / %d91-96 / %d123-126
  letpun     =  letter / punct
```

### 関連項目

- VERSION コマンド（コマンド）
- OPER コマンド（コマンド）
- Feature Advertisement（機能広告）（基盤・書式・接続登録）
- CHANLIMIT パラメータ（ISUPPORT パラメータ）

---

## RPL_BOUNCE (010)
<!-- slug: num-010-rpl_bounce -->
**分類:** numeric 応答
**numeric:** 010
**名前:** RPL_BOUNCE
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#rplbounce-010

### 書式

```
  "<client> <hostname> <port> :<info>"
```

### 引数

- `"<client> <hostname> <port> :<info>"`

### 説明

Sent to the client to redirect it to another server. The `<info>` text varies between server software and reasons for the redirection.

Because this numeric does not specify whether to enable SSL and is not interpreted correctly by all clients, it is recommended that this not be used.

This numeric is also known as `RPL_REDIR` by some software.

### 原典間の違い

番号が原典間で食い違います: modern は 010、RFC 2812 では 005。詳細は「原典間の違い」分類の項目を参照してください。

### 使用例

原典に記述例はありません。

### 関連項目

- numeric 番号の食い違い（原典間の違い）
- 005 の意味の違い（RPL_BOUNCE と RPL_ISUPPORT）（原典間の違い）

---

## RPL_STATSCOMMANDS (212)
<!-- slug: num-212-rpl_statscommands -->
**分類:** numeric 応答
**numeric:** 212
**名前:** RPL_STATSCOMMANDS
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#rplstatscommands-212

### 書式

```
  "<client> <command> <count> [<byte count> <remote count>]"
```

### 引数

- `"<client> <command> <count> [<byte count> <remote count>]"`

### 説明

Sent as a reply to the `STATS` command, when a client requests statistics on command usage.

`<byte count>` and `<remote count>` are optional and MAY be included in responses.

### 使用例

原典に記述例はありません。

### 関連項目

- STATS コマンド（コマンド）

---

## RPL_ENDOFSTATS (219)
<!-- slug: num-219-rpl_endofstats -->
**分類:** numeric 応答
**numeric:** 219
**名前:** RPL_ENDOFSTATS
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#rplendofstats-219

### 書式

```
  "<client> <stats letter> :End of /STATS report"
```

### 引数

- `"<client> <stats letter> :End of /STATS report"`

### 説明

Indicates the end of a STATS response.

### 使用例

原典に記述例はありません。

### 関連項目

- なし

---

## RPL_UMODEIS (221)
<!-- slug: num-221-rpl_umodeis -->
**分類:** numeric 応答
**numeric:** 221
**名前:** RPL_UMODEIS
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#rplumodeis-221

### 書式

```
  "<client> <user modes>"
```

### 引数

- `"<client> <user modes>"`

### 説明

Sent to a client to inform that client of their currently-set user modes.

### 使用例

原典に記述例はありません。

### 関連項目

- なし

---

## RPL_STATSUPTIME (242)
<!-- slug: num-242-rpl_statsuptime -->
**分類:** numeric 応答
**numeric:** 242
**名前:** RPL_STATSUPTIME
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#rplstatsuptime-242

### 書式

```
  "<client> :Server Up <days> days <hours>:<minutes>:<seconds>"
```

### 引数

- `"<client> :Server Up <days> days <hours>:<minutes>:<seconds>"`

### 説明

Sent as a reply to the `STATS` command, when a client requests the server uptime. The text used in the last param of this message may vary.

### 使用例

原典に記述例はありません。

### 関連項目

- STATS コマンド（コマンド）

---

## RPL_LUSERCLIENT (251)
<!-- slug: num-251-rpl_luserclient -->
**分類:** numeric 応答
**numeric:** 251
**名前:** RPL_LUSERCLIENT
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#rplluserclient-251

### 書式

```
  "<client> :There are <u> users and <i> invisible on <s> servers"
```

### 引数

- `"<client> :There are <u> users and <i> invisible on <s> servers"`

### 説明

Sent as a reply to the `LUSERS` command. `<u>`, `<i>`, and `<s>` are non-negative integers, and represent the number of total users, invisible users, and other servers connected to this server.

### 使用例

原典に記述例はありません。

### 関連項目

- LUSERS コマンド（コマンド）

---

## RPL_LUSEROP (252)
<!-- slug: num-252-rpl_luserop -->
**分類:** numeric 応答
**numeric:** 252
**名前:** RPL_LUSEROP
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#rplluserop-252

### 書式

```
  "<client> <ops> :operator(s) online"
```

### 引数

- `"<client> <ops> :operator(s) online"`

### 説明

Sent as a reply to the `LUSERS` command. `<ops>` is a positive integer and represents the number of IRC operators connected to this server. The text used in the last param of this message may vary.

### 使用例

原典に記述例はありません。

### 関連項目

- LUSERS コマンド（コマンド）

---

## RPL_LUSERUNKNOWN (253)
<!-- slug: num-253-rpl_luserunknown -->
**分類:** numeric 応答
**numeric:** 253
**名前:** RPL_LUSERUNKNOWN
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#rplluserunknown-253

### 書式

```
  "<client> <connections> :unknown connection(s)"
```

### 引数

- `"<client> <connections> :unknown connection(s)"`

### 説明

Sent as a reply to the `LUSERS` command. `<connections>` is a positive integer and represents the number of connections to this server that are currently in an unknown state. The text used in the last param of this message may vary.

### 使用例

原典に記述例はありません。

### 関連項目

- LUSERS コマンド（コマンド）

---

## RPL_LUSERCHANNELS (254)
<!-- slug: num-254-rpl_luserchannels -->
**分類:** numeric 応答
**numeric:** 254
**名前:** RPL_LUSERCHANNELS
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#rplluserchannels-254

### 書式

```
  "<client> <channels> :channels formed"
```

### 引数

- `"<client> <channels> :channels formed"`

### 説明

Sent as a reply to the `LUSERS` command. `<channels>` is a positive integer and represents the number of channels that currently exist on this server. The text used in the last param of this message may vary.

### 使用例

原典に記述例はありません。

### 関連項目

- LUSERS コマンド（コマンド）

---

## RPL_LUSERME (255)
<!-- slug: num-255-rpl_luserme -->
**分類:** numeric 応答
**numeric:** 255
**名前:** RPL_LUSERME
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#rplluserme-255

### 書式

```
  "<client> :I have <c> clients and <s> servers"
```

### 引数

- `"<client> :I have <c> clients and <s> servers"`

### 説明

Sent as a reply to the `LUSERS` command. `<c>` and `<s>` are non-negative integers and represent the number of clients and other servers connected to this server, respectively.

### 使用例

原典に記述例はありません。

### 関連項目

- LUSERS コマンド（コマンド）

---

## RPL_ADMINME (256)
<!-- slug: num-256-rpl_adminme -->
**分類:** numeric 応答
**numeric:** 256
**名前:** RPL_ADMINME
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#rpladminme-256

### 書式

```
  "<client> [<server>] :Administrative info"
```

### 引数

- `"<client> [<server>] :Administrative info"`

### 説明

Sent as a reply to an `ADMIN` command, this numeric establishes the name of the server whose administrative info is being provided. The text used in the last param of this message may vary.

`<server>` is optional and MAY be included in responses, the server can also be gained from the `<source>` of this message.

### 使用例

原典に記述例はありません。

### 関連項目

- ADMIN コマンド（コマンド）

---

## RPL_ADMINLOC1 (257)
<!-- slug: num-257-rpl_adminloc1 -->
**分類:** numeric 応答
**numeric:** 257
**名前:** RPL_ADMINLOC1
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#rpladminloc1-257

### 書式

```
  "<client> :<info>"
```

### 引数

- `"<client> :<info>"`

### 説明

Sent as a reply to an `ADMIN` command, `<info>` is a string intended to provide information about the location of the server (i.e. city, state and country). The text used in the last param of this message varies wildly.

### 使用例

原典に記述例はありません。

### 関連項目

- ADMIN コマンド（コマンド）

---

## RPL_ADMINLOC2 (258)
<!-- slug: num-258-rpl_adminloc2 -->
**分類:** numeric 応答
**numeric:** 258
**名前:** RPL_ADMINLOC2
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#rpladminloc2-258

### 書式

```
  "<client> :<info>"
```

### 引数

- `"<client> :<info>"`

### 説明

Sent as a reply to an `ADMIN` command, `<info>` is a string intended to provide information about whoever runs the server (i.e. details of the institution hosting it). The text used in the last param of this message varies wildly.

### 使用例

原典に記述例はありません。

### 関連項目

- ADMIN コマンド（コマンド）

---

## RPL_ADMINEMAIL (259)
<!-- slug: num-259-rpl_adminemail -->
**分類:** numeric 応答
**numeric:** 259
**名前:** RPL_ADMINEMAIL
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#rpladminemail-259

### 書式

```
  "<client> :<info>"
```

### 引数

- `"<client> :<info>"`

### 説明

Sent as a reply to an `ADMIN` command, `<info>` MUST contain the email address to contact the administrator(s) of the server. The text used in the last param of this message varies wildly.

### 使用例

原典に記述例はありません。

### 関連項目

- ADMIN コマンド（コマンド）

---

## RPL_TRYAGAIN (263)
<!-- slug: num-263-rpl_tryagain -->
**分類:** numeric 応答
**numeric:** 263
**名前:** RPL_TRYAGAIN
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#rpltryagain-263

### 書式

```
  "<client> <command> :Please wait a while and try again."
```

### 引数

- `"<client> <command> :Please wait a while and try again."`

### 説明

When a server drops a command without processing it, this numeric MUST be sent to inform the client. The text used in the last param of this message varies wildly, and commonly provides the client with more information about why the command could not be processed (i.e., due to rate-limiting).

### 使用例

原典に記述例はありません。

### 関連項目

- なし

---

## RPL_LOCALUSERS (265)
<!-- slug: num-265-rpl_localusers -->
**分類:** numeric 応答
**numeric:** 265
**名前:** RPL_LOCALUSERS
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#rpllocalusers-265

### 書式

```
  "<client> [<u> <m>] :Current local users <u>, max <m>"
```

### 引数

- `"<client> [<u> <m>] :Current local users <u>, max <m>"`

### 説明

Sent as a reply to the `LUSERS` command. `<u>` and `<m>` are non-negative integers and represent the number of clients currently and the maximum number of clients that have been connected directly to this server at one time, respectively.

The two optional parameters SHOULD be supplied to allow clients to better extract these numbers.

### 原典間の違い

RFC 1459 と RFC 2812 の numeric 一覧にはこの名前はありません（modern または IRCv3 で定義された numeric です）。

### 使用例

原典に記述例はありません。

### 関連項目

- LUSERS コマンド（コマンド）

---

## RPL_GLOBALUSERS (266)
<!-- slug: num-266-rpl_globalusers -->
**分類:** numeric 応答
**numeric:** 266
**名前:** RPL_GLOBALUSERS
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#rplglobalusers-266

### 書式

```
  "<client> [<u> <m>] :Current global users <u>, max <m>"
```

### 引数

- `"<client> [<u> <m>] :Current global users <u>, max <m>"`

### 説明

Sent as a reply to the `LUSERS` command. `<u>` and `<m>` are non-negative integers. `<u>` represents the number of clients currently connected to this server, globally (directly and through other server links). `<m>` represents the maximum number of clients that have been connected to this server at one time, globally.

The two optional parameters SHOULD be supplied to allow clients to better extract these numbers.

### 原典間の違い

RFC 1459 と RFC 2812 の numeric 一覧にはこの名前はありません（modern または IRCv3 で定義された numeric です）。

### 使用例

原典に記述例はありません。

### 関連項目

- LUSERS コマンド（コマンド）

---

## RPL_WHOISCERTFP (276)
<!-- slug: num-276-rpl_whoiscertfp -->
**分類:** numeric 応答
**numeric:** 276
**名前:** RPL_WHOISCERTFP
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#rplwhoiscertfp-276

### 書式

```
  "<client> <nick> :has client certificate fingerprint <fingerprint>"
```

### 引数

- `"<client> <nick> :has client certificate fingerprint <fingerprint>"`

### 説明

Sent as a reply to the `WHOIS` command, this numeric shows the SSL/TLS certificate fingerprint used by the client with the nickname `<nick>`. Clients MUST only be sent this numeric if they are either using the `WHOIS` command on themselves or they are an operator.

### 原典間の違い

RFC 1459 と RFC 2812 の numeric 一覧にはこの名前はありません（modern または IRCv3 で定義された numeric です）。

### 使用例

原典に記述例はありません。

### 関連項目

- WHOIS コマンド（コマンド）

---

## RPL_NONE (300)
<!-- slug: num-300-rpl_none -->
**分類:** numeric 応答
**numeric:** 300
**名前:** RPL_NONE
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#rplnone-300

### 書式

```
  Undefined format
```

### 引数

- `Undefined format`

### 説明

`RPL_NONE` is a dummy numeric. It does not have a defined use nor format.

### 使用例

原典に記述例はありません。

### 関連項目

- なし

---

## RPL_AWAY (301)
<!-- slug: num-301-rpl_away -->
**分類:** numeric 応答
**numeric:** 301
**名前:** RPL_AWAY
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#rplaway-301

### 書式

```
  "<client> <nick> :<message>"
```

### 引数

- `"<client> <nick> :<message>"`

### 説明

Indicates that the user with the nickname `<nick>` is currently away and sends the away message that they set.

### 使用例

原典に記述例はありません。

### 関連項目

- なし

---

## RPL_USERHOST (302)
<!-- slug: num-302-rpl_userhost -->
**分類:** numeric 応答
**numeric:** 302
**名前:** RPL_USERHOST
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#rpluserhost-302

### 書式

```
  "<client> :[<reply>{ <reply>}]"
```

### 引数

- `"<client> :[<reply>{ <reply>}]"`

### 説明

Sent as a reply to the `USERHOST` command, this numeric lists nicknames and the information associated with them. The last parameter of this numeric (if there are any results) is a list of `<reply>` values, delimited by a SPACE character `(' ', 0x20)`.

The ABNF representation for `<reply>` is:

`<isop>` is included if the user with the nickname of `<nickname>` has registered as an operator. `<isaway>` represents whether that user has set an [away] message. `"+"` represents that the user is not away, and `"-"` represents that the user is away.

### 使用例

```
  reply   =  nickname [ isop ] "=" isaway hostname
  isop    =  "*"
  isaway  =  ( "+" / "-" )
```

### 関連項目

- USERHOST コマンド（コマンド）

---

## RPL_UNAWAY (305)
<!-- slug: num-305-rpl_unaway -->
**分類:** numeric 応答
**numeric:** 305
**名前:** RPL_UNAWAY
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#rplunaway-305

### 書式

```
  "<client> :You are no longer marked as being away"
```

### 引数

- `"<client> :You are no longer marked as being away"`

### 説明

Sent as a reply to the `AWAY` command, this lets the client know that they are no longer set as being away. The text used in the last param of this message may vary.

### 使用例

原典に記述例はありません。

### 関連項目

- AWAY コマンド（コマンド）

---

## RPL_NOWAWAY (306)
<!-- slug: num-306-rpl_nowaway -->
**分類:** numeric 応答
**numeric:** 306
**名前:** RPL_NOWAWAY
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#rplnowaway-306

### 書式

```
  "<client> :You have been marked as being away"
```

### 引数

- `"<client> :You have been marked as being away"`

### 説明

Sent as a reply to the `AWAY` command, this lets the client know that they are set as being away. The text used in the last param of this message may vary.

### 使用例

原典に記述例はありません。

### 関連項目

- AWAY コマンド（コマンド）

---

## RPL_WHOISREGNICK (307)
<!-- slug: num-307-rpl_whoisregnick -->
**分類:** numeric 応答
**numeric:** 307
**名前:** RPL_WHOISREGNICK
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#rplwhoisregnick-307

### 書式

```
  "<client> <nick> :has identified for this nick"
```

### 引数

- `"<client> <nick> :has identified for this nick"`

### 説明

Sent as a reply to the `WHOIS` command, this numeric indicates that the client with the nickname `<nick>` was authenticated as the owner of this nick on the network.

See also `RPL_WHOISACCOUNT`, for information on the account name of the user.

### 原典間の違い

RFC 1459 と RFC 2812 の numeric 一覧にはこの名前はありません（modern または IRCv3 で定義された numeric です）。

### 使用例

原典に記述例はありません。

### 関連項目

- WHOIS コマンド（コマンド）

---

## RPL_WHOISUSER (311)
<!-- slug: num-311-rpl_whoisuser -->
**分類:** numeric 応答
**numeric:** 311
**名前:** RPL_WHOISUSER
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#rplwhoisuser-311

### 書式

```
  "<client> <nick> <username> <host> * :<realname>"
```

### 引数

- `"<client> <nick> <username> <host> * :<realname>"`

### 説明

Sent as a reply to the `WHOIS` command, this numeric shows details about the client with the nickname `<nick>`. `<username>` and `<realname>` represent the names set by the `USER` command (though `<username>` may be set by the server in other ways). `<host>` represents the host used for the client in nickmasks (which may or may not be a real hostname or IP address). `<host>` CANNOT start with a colon `(':', 0x3A)` as this would get parsed as a trailing parameter – IPv6 addresses such as `"::1"` are prefixed with a zero `('0', 0x30)` to ensure this. The second-last parameter is a literal asterisk character `('*', 0x2A)` and does not mean anything.

### 使用例

原典に記述例はありません。

### 関連項目

- WHOIS コマンド（コマンド）
- USER コマンド（コマンド）

---

## RPL_WHOISSERVER (312)
<!-- slug: num-312-rpl_whoisserver -->
**分類:** numeric 応答
**numeric:** 312
**名前:** RPL_WHOISSERVER
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#rplwhoisserver-312

### 書式

```
  "<client> <nick> <server> :<server info>"
```

### 引数

- `"<client> <nick> <server> :<server info>"`

### 説明

Sent as a reply to the `WHOIS` (or `WHOWAS`) command, this numeric shows which server the client with the nickname `<nick>` is (or was) connected to. `<server>` is the name of the server (as used in message prefixes). `<server info>` is a string containing a description of that server.

### 使用例

原典に記述例はありません。

### 関連項目

- WHOIS コマンド（コマンド）
- WHOWAS コマンド（コマンド）

---

## RPL_WHOISOPERATOR (313)
<!-- slug: num-313-rpl_whoisoperator -->
**分類:** numeric 応答
**numeric:** 313
**名前:** RPL_WHOISOPERATOR
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#rplwhoisoperator-313

### 書式

```
  "<client> <nick> :is an IRC operator"
```

### 引数

- `"<client> <nick> :is an IRC operator"`

### 説明

Sent as a reply to the `WHOIS` command, this numeric indicates that the client with the nickname `<nick>` is an operator. This command MAY also indicate what type or level of operator the client is by changing the text in the last parameter of this numeric. The text used in the last param of this message varies wildly, and SHOULD be displayed as-is by IRC clients to their users.

### 使用例

原典に記述例はありません。

### 関連項目

- WHOIS コマンド（コマンド）

---

## RPL_WHOWASUSER (314)
<!-- slug: num-314-rpl_whowasuser -->
**分類:** numeric 応答
**numeric:** 314
**名前:** RPL_WHOWASUSER
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#rplwhowasuser-314

### 書式

```
  "<client> <nick> <username> <host> * :<realname>"
```

### 引数

- `"<client> <nick> <username> <host> * :<realname>"`

### 説明

Sent as a reply to the `WHOWAS` command, this numeric shows details about one of the last clients that used the nickname `<nick>`. The purpose of each argument is the same as with the `RPL_WHOISUSER` `(311)` numeric.

### 使用例

原典に記述例はありません。

### 関連項目

- WHOWAS コマンド（コマンド）
- RPL_WHOISUSER (311)（numeric 応答）

---

## RPL_ENDOFWHO (315)
<!-- slug: num-315-rpl_endofwho -->
**分類:** numeric 応答
**numeric:** 315
**名前:** RPL_ENDOFWHO
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#rplendofwho-315

### 書式

```
  "<client> <mask> :End of WHO list"
```

### 引数

- `"<client> <mask> :End of WHO list"`

### 説明

Sent as a reply to the `WHO` command, this numeric indicates the end of a `WHO` response for the mask `<mask>`.

`<mask>` MUST be the same `<mask>` parameter sent by the client in its `WHO` message, but MAY be casefolded.

This numeric is sent after all other `WHO` response numerics have been sent to the client.

### 使用例

原典に記述例はありません。

### 関連項目

- WHO コマンド（コマンド）

---

## RPL_WHOISIDLE (317)
<!-- slug: num-317-rpl_whoisidle -->
**分類:** numeric 応答
**numeric:** 317
**名前:** RPL_WHOISIDLE
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#rplwhoisidle-317

### 書式

```
  "<client> <nick> <secs> <signon> :seconds idle, signon time"
```

### 引数

- `"<client> <nick> <secs> <signon> :seconds idle, signon time"`

### 説明

Sent as a reply to the `WHOIS` command, this numeric indicates how long the client with the nickname `<nick>` has been idle. `<secs>` is the number of seconds since the client has been active. Servers generally denote specific commands (for instance, perhaps `JOIN`, `PRIVMSG`, `NOTICE`, etc) as updating the ‘idle time’, and calculate this off when the idle time was last updated. `<signon>` is a unix timestamp representing when the user joined the network. The text used in the last param of this message may vary.

### 使用例

原典に記述例はありません。

### 関連項目

- WHOIS コマンド（コマンド）
- JOIN コマンド（コマンド）
- PRIVMSG コマンド（コマンド）
- NOTICE コマンド（コマンド）

---

## RPL_ENDOFWHOIS (318)
<!-- slug: num-318-rpl_endofwhois -->
**分類:** numeric 応答
**numeric:** 318
**名前:** RPL_ENDOFWHOIS
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#rplendofwhois-318

### 書式

```
  "<client> <nick> :End of /WHOIS list"
```

### 引数

- `"<client> <nick> :End of /WHOIS list"`

### 説明

Sent as a reply to the `WHOIS` command, this numeric indicates the end of a `WHOIS` response for the client with the nickname `<nick>`.

`<nick>` MUST be exactly the `<nick>` parameter sent by the client in its `WHOIS` message.
This means the case MUST be preserved, and if the client sent multiple nicks, this MUST be the comma-separated list of nicks, even if some of them were dropped.

This numeric is sent after all other `WHOIS` response numerics have been sent to the client.

### 使用例

原典に記述例はありません。

### 関連項目

- WHOIS コマンド（コマンド）

---

## RPL_WHOISCHANNELS (319)
<!-- slug: num-319-rpl_whoischannels -->
**分類:** numeric 応答
**numeric:** 319
**名前:** RPL_WHOISCHANNELS
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#rplwhoischannels-319

### 書式

```
  "<client> <nick> :[prefix]<channel>{ [prefix]<channel>}
```

### 引数

- `"<client> <nick> :[prefix]<channel>{ [prefix]<channel>}`

### 説明

Sent as a reply to the `WHOIS` command, this numeric lists the channels that the client with the nickname `<nick>` is joined to and their status in these channels. `<prefix>` is the highest channel membership prefix that the client has in that channel, if the client has one. `<channel>` is the name of a channel that the client is joined to. The last parameter of this numeric is a list of `[prefix]<channel>` pairs, delimited by a SPACE character `(' ', 0x20)`.
Clients MUST ignore the trailing SPACE character, if any.

`RPL_WHOISCHANNELS` can be sent multiple times in the same whois reply, if the target is on too many channels to fit in a single message.

The channels in this response are affected by the secret channel mode and the invisible user mode, and may be affected by other modes depending on server software and configuration.

### 使用例

原典に記述例はありません。

### 関連項目

- WHOIS コマンド（コマンド）
- Secret Channel Mode（モード・プレフィックス）
- Invisible User Mode（モード・プレフィックス）

---

## RPL_WHOISSPECIAL (320)
<!-- slug: num-320-rpl_whoisspecial -->
**分類:** numeric 応答
**numeric:** 320
**名前:** RPL_WHOISSPECIAL
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#rplwhoisspecial-320

### 書式

```
  "<client> <nick> :blah blah blah"
```

### 引数

- `"<client> <nick> :blah blah blah"`

### 説明

Sent as a reply to the `WHOIS` command, this numeric is used for extra human-readable information on the client with nickname `<nick>`. This should only be used for non-essential information that does not need to be machine-readable or understood by client software.

### 原典間の違い

RFC 1459 と RFC 2812 の numeric 一覧にはこの名前はありません（modern または IRCv3 で定義された numeric です）。

### 使用例

原典に記述例はありません。

### 関連項目

- WHOIS コマンド（コマンド）

---

## RPL_LISTSTART (321)
<!-- slug: num-321-rpl_liststart -->
**分類:** numeric 応答
**numeric:** 321
**名前:** RPL_LISTSTART
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#rplliststart-321

### 書式

```
  "<client> Channel :Users  Name"
```

### 引数

- `"<client> Channel :Users Name"`

### 説明

Sent as a reply to the `LIST` command, this numeric marks the start of a channel list. As noted in the command description, this numeric MAY be skipped by the server so clients MUST NOT depend on receiving it.

### 使用例

原典に記述例はありません。

### 関連項目

- LIST コマンド（コマンド）

---

## RPL_LIST (322)
<!-- slug: num-322-rpl_list -->
**分類:** numeric 応答
**numeric:** 322
**名前:** RPL_LIST
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#rpllist-322

### 書式

```
  "<client> <channel> <client count> :<topic>"
```

### 引数

- `"<client> <channel> <client count> :<topic>"`

### 説明

Sent as a reply to the `LIST` command, this numeric sends information about a channel to the client. `<channel>` is the name of the channel. `<client count>` is an integer indicating how many clients are joined to that channel. `<topic>` is the channel’s topic (as set by the `TOPIC` command).

### 使用例

原典に記述例はありません。

### 関連項目

- LIST コマンド（コマンド）
- TOPIC コマンド（コマンド）

---

## RPL_LISTEND (323)
<!-- slug: num-323-rpl_listend -->
**分類:** numeric 応答
**numeric:** 323
**名前:** RPL_LISTEND
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#rpllistend-323

### 書式

```
  "<client> :End of /LIST"
```

### 引数

- `"<client> :End of /LIST"`

### 説明

Sent as a reply to the `LIST` command, this numeric indicates the end of a `LIST` response.

### 使用例

原典に記述例はありません。

### 関連項目

- LIST コマンド（コマンド）

---

## RPL_CHANNELMODEIS (324)
<!-- slug: num-324-rpl_channelmodeis -->
**分類:** numeric 応答
**numeric:** 324
**名前:** RPL_CHANNELMODEIS
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#rplchannelmodeis-324

### 書式

```
  "<client> <channel> <modestring> <mode arguments>..."
```

### 引数

- `"<client> <channel> <modestring> <mode arguments>..."`

### 説明

Sent to a client to inform them of the currently-set modes of a channel. `<channel>` is the name of the channel. `<modestring>` and `<mode arguments>` are a mode string and the mode arguments (delimited as separate parameters) as defined in the `MODE` message description.

### 使用例

原典に記述例はありません。

### 関連項目

- MODE コマンド（コマンド）

---

## RPL_CREATIONTIME (329)
<!-- slug: num-329-rpl_creationtime -->
**分類:** numeric 応答
**numeric:** 329
**名前:** RPL_CREATIONTIME
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#rplcreationtime-329

### 書式

```
  "<client> <channel> <creationtime>"
```

### 引数

- `"<client> <channel> <creationtime>"`

### 説明

Sent to a client to inform them of the creation time of a channel. `<channel>` is the name of the channel. `<creationtime>` is a unix timestamp representing when the channel was created on the network.

### 原典間の違い

RFC 1459 と RFC 2812 の numeric 一覧にはこの名前はありません（modern または IRCv3 で定義された numeric です）。

### 使用例

原典に記述例はありません。

### 関連項目

- なし

---

## RPL_WHOISACCOUNT (330)
<!-- slug: num-330-rpl_whoisaccount -->
**分類:** numeric 応答
**numeric:** 330
**名前:** RPL_WHOISACCOUNT
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#rplwhoisaccount-330

### 書式

```
  "<client> <nick> <account> :is logged in as"
```

### 引数

- `"<client> <nick> <account> :is logged in as"`

### 説明

Sent as a reply to the `WHOIS` command, this numeric indicates that the client with the nickname `<nick>` was authenticated as the owner of `<account>`.

This does not necessarily mean the user owns their current nickname, which is covered by`RPL_WHOISREGNICK`.

### 原典間の違い

RFC 1459 と RFC 2812 の numeric 一覧にはこの名前はありません（modern または IRCv3 で定義された numeric です）。

### 使用例

原典に記述例はありません。

### 関連項目

- WHOIS コマンド（コマンド）
- RPL_WHOISREGNICK (307)（numeric 応答）

---

## RPL_NOTOPIC (331)
<!-- slug: num-331-rpl_notopic -->
**分類:** numeric 応答
**numeric:** 331
**名前:** RPL_NOTOPIC
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#rplnotopic-331

### 書式

```
  "<client> <channel> :No topic is set"
```

### 引数

- `"<client> <channel> :No topic is set"`

### 説明

Sent as a reply to the `TOPIC` command to inform the client that the channel with the name `<channel>` does not have any topic set.

### 使用例

原典に記述例はありません。

### 関連項目

- TOPIC コマンド（コマンド）

---

## RPL_TOPIC (332)
<!-- slug: num-332-rpl_topic -->
**分類:** numeric 応答
**numeric:** 332
**名前:** RPL_TOPIC
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#rpltopic-332

### 書式

```
  "<client> <channel> :<topic>"
```

### 引数

- `"<client> <channel> :<topic>"`

### 説明

Sent to a client when joining the `<channel>` to inform them of the current topic of the channel.

### 使用例

原典に記述例はありません。

### 関連項目

- TOPIC コマンド（コマンド）

---

## RPL_TOPICWHOTIME (333)
<!-- slug: num-333-rpl_topicwhotime -->
**分類:** numeric 応答
**numeric:** 333
**名前:** RPL_TOPICWHOTIME
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#rpltopicwhotime-333

### 書式

```
  "<client> <channel> <nick> <setat>"
```

### 引数

- `"<client> <channel> <nick> <setat>"`

### 説明

Sent to a client to let them know who set the topic (`<nick>`) and when they set it (`<setat>` is a unix timestamp). Sent after `RPL_TOPIC` `(332)`.

### 原典間の違い

RFC 1459 と RFC 2812 の numeric 一覧にはこの名前はありません（modern または IRCv3 で定義された numeric です）。

### 使用例

原典に記述例はありません。

### 関連項目

- RPL_TOPIC (332)（numeric 応答）

---

## RPL_INVITELIST (336)
<!-- slug: num-336-rpl_invitelist -->
**分類:** numeric 応答
**numeric:** 336
**名前:** RPL_INVITELIST
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#rplinvitelist-336

### 書式

```
  "<client> <channel>"
```

### 引数

- `"<client> <channel>"`

### 説明

Sent to a client as a reply to the `INVITE` command when used with no parameter, to indicate a channel the client was invited to.

This numeric should not be confused with `RPL_INVEXLIST` `(346)`, which is used as a reply to `MODE`.

Some rare implementations use 346 instead of 336 for this reply.

### 原典間の違い

番号が原典間で食い違います: modern は 336、RFC 2812 では 346。詳細は「原典間の違い」分類の項目を参照してください。

### 使用例

原典に記述例はありません。

### 関連項目

- INVITE コマンド（コマンド）
- MODE コマンド（コマンド）
- numeric 番号の食い違い（原典間の違い）

---

## RPL_ENDOFINVITELIST (337)
<!-- slug: num-337-rpl_endofinvitelist -->
**分類:** numeric 応答
**numeric:** 337
**名前:** RPL_ENDOFINVITELIST
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#rplendofinvitelist-337

### 書式

```
  "<client> :End of /INVITE list"
```

### 引数

- `"<client> :End of /INVITE list"`

### 説明

Sent as a reply to the `INVITE` command when used with no parameter, this numeric indicates the end of invitations a client received.

This numeric should not be confused with `RPL_ENDOFINVEXLIST` `(347)`, which is used as a reply to `MODE`.

Some rare implementations use 347 instead of 337 for this reply.

### 原典間の違い

番号が原典間で食い違います: modern は 337、RFC 2812 では 347。詳細は「原典間の違い」分類の項目を参照してください。

### 使用例

原典に記述例はありません。

### 関連項目

- INVITE コマンド（コマンド）
- MODE コマンド（コマンド）
- numeric 番号の食い違い（原典間の違い）

---

## RPL_WHOISACTUALLY (338)
<!-- slug: num-338-rpl_whoisactually -->
**分類:** numeric 応答
**numeric:** 338
**名前:** RPL_WHOISACTUALLY
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#rplwhoisactually-338

### 書式

```
  "<client> <nick> :is actually ..."
  "<client> <nick> <host|ip> :Is actually using host"
  "<client> <nick> <username>@<hostname> <ip> :Is actually using host"
```

### 引数

- `"<client> <nick> :is actually ..." "<client> <nick> <host|ip> :Is actually using host" "<client> <nick> <username>@<hostname> <ip> :Is actually using host"`

### 説明

Sent as a reply to the `WHOIS` and `WHOWAS` commands, this numeric shows details about the client with the nickname `<nick>`.

`<username>` represents the name set by the `USER` command (though `<username>` may be set by the server in other ways).

`<host>` and `<ip>` represent the real host and IP address the client is connecting from. `<host>` CANNOT start with a colon `(':', 0x3A)` as this would get parsed as a trailing parameter – IPv6 addresses such as `"::1"` are prefixed with a zero `('0', 0x30)` to ensure this. The resulting IPv6 is equivalent, as this is a partial expansion of the `::` shorthand.

See also: `RPL_WHOISHOST` `(378)`, for similar semantics on other servers.

### 原典間の違い

RFC 1459 と RFC 2812 の numeric 一覧にはこの名前はありません（modern または IRCv3 で定義された numeric です）。

### 使用例

原典に記述例はありません。

### 関連項目

- WHOIS コマンド（コマンド）
- WHOWAS コマンド（コマンド）
- USER コマンド（コマンド）

---

## RPL_INVITING (341)
<!-- slug: num-341-rpl_inviting -->
**分類:** numeric 応答
**numeric:** 341
**名前:** RPL_INVITING
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#rplinviting-341

### 書式

```
  "<client> <nick> <channel>"
```

### 引数

- `"<client> <nick> <channel>"`

### 説明

Sent as a reply to the `INVITE` command to indicate that the attempt was successful and the client with the nickname `<nick>` has been invited to `<channel>`.

### 使用例

原典に記述例はありません。

### 関連項目

- INVITE コマンド（コマンド）

---

## RPL_INVEXLIST (346)
<!-- slug: num-346-rpl_invexlist -->
**分類:** numeric 応答
**numeric:** 346
**名前:** RPL_INVEXLIST
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#rplinvexlist-346

### 書式

```
  "<client> <channel> <mask> [<who> <set-ts>]"
```

### 引数

- `"<client> <channel> <mask> [<who> <set-ts>]"`

### 説明

Sent as a reply to the `MODE` command, when clients are viewing the current entries on a channel’s invite-exception list. `<mask>` is the given mask on the invite-exception list.

`<who>` and `<set-ts>` are optional and MAY be included in responses. `<who>` is either the nickname or nickmask of the client that set the invite-exception, or a server name, and `<set-ts>` is the UNIX timestamp of when the invite-exception was set.

This numeric should not be confused with `RPL_INVITELIST` `(336)`, which is used as a reply to `INVITE`.

This numeric is sometimes erroneously called `RPL_INVITELIST`, as this was the name used in RFC2812.

### 原典間の違い

RFC 1459 と RFC 2812 の numeric 一覧にはこの名前はありません（modern または IRCv3 で定義された numeric です）。

### 使用例

原典に記述例はありません。

### 関連項目

- MODE コマンド（コマンド）
- Invite-Exception Channel Mode（モード・プレフィックス）
- RPL_INVITELIST (336)（numeric 応答）
- INVITE コマンド（コマンド）

---

## RPL_ENDOFINVEXLIST (347)
<!-- slug: num-347-rpl_endofinvexlist -->
**分類:** numeric 応答
**numeric:** 347
**名前:** RPL_ENDOFINVEXLIST
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#rplendofinvexlist-347

### 書式

```
  "<client> <channel> :End of Channel Invite Exception List"
```

### 引数

- `"<client> <channel> :End of Channel Invite Exception List"`

### 説明

Sent as a reply to the `MODE` command, this numeric indicates the end of a channel’s invite-exception list.

This numeric should not be confused with `RPL_ENDOFINVITELIST` `(337)`, which is used as a reply to `INVITE`.

This numeric is sometimes erroneously called `RPL_ENDOFINVITELIST`, as this was the name used in RFC2812.

### 原典間の違い

RFC 1459 と RFC 2812 の numeric 一覧にはこの名前はありません（modern または IRCv3 で定義された numeric です）。

### 使用例

原典に記述例はありません。

### 関連項目

- MODE コマンド（コマンド）
- Invite-Exception Channel Mode（モード・プレフィックス）
- RPL_ENDOFINVITELIST (337)（numeric 応答）
- INVITE コマンド（コマンド）

---

## RPL_EXCEPTLIST (348)
<!-- slug: num-348-rpl_exceptlist -->
**分類:** numeric 応答
**numeric:** 348
**名前:** RPL_EXCEPTLIST
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#rplexceptlist-348

### 書式

```
  "<client> <channel> <mask>"
```

### 引数

- `"<client> <channel> <mask>"`

### 説明

Sent as a reply to the `MODE` command, when clients are viewing the current entries on a channel’s exception list. `<mask>` is the given mask on the exception list.

### 使用例

原典に記述例はありません。

### 関連項目

- MODE コマンド（コマンド）
- Exception Channel Mode（モード・プレフィックス）

---

## RPL_ENDOFEXCEPTLIST (349)
<!-- slug: num-349-rpl_endofexceptlist -->
**分類:** numeric 応答
**numeric:** 349
**名前:** RPL_ENDOFEXCEPTLIST
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#rplendofexceptlist-349

### 書式

```
  "<client> <channel> :End of channel exception list"
```

### 引数

- `"<client> <channel> :End of channel exception list"`

### 説明

Sent as a reply to the `MODE` command, this numeric indicates the end of a channel’s exception list.

### 使用例

原典に記述例はありません。

### 関連項目

- MODE コマンド（コマンド）
- Exception Channel Mode（モード・プレフィックス）

---

## RPL_VERSION (351)
<!-- slug: num-351-rpl_version -->
**分類:** numeric 応答
**numeric:** 351
**名前:** RPL_VERSION
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#rplversion-351

### 書式

```
  "<client> <version> <server> :<comments>"
```

### 引数

- `"<client> <version> <server> :<comments>"`

### 説明

Sent as a reply to the `VERSION` command, this numeric indicates information about the desired server. `<version>` is the name and version of the software being used (including any revision information). `<server>` is the name of the server. `<comments>` may contain any further comments or details about the specific version of the server.

### 使用例

原典に記述例はありません。

### 関連項目

- VERSION コマンド（コマンド）

---

## RPL_WHOREPLY (352)
<!-- slug: num-352-rpl_whoreply -->
**分類:** numeric 応答
**numeric:** 352
**名前:** RPL_WHOREPLY
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#rplwhoreply-352

### 書式

```
  "<client> <channel> <username> <host> <server> <nick> <flags> :<hopcount> <realname>"
```

### 引数

- `"<client> <channel> <username> <host> <server> <nick> <flags> :<hopcount> <realname>"`

### 説明

Sent as a reply to the `WHO` command, this numeric gives information about the client with the nickname `<nick>`. Refer to `RPL_WHOISUSER` `(311)` for the meaning of the fields `<username>`, `<host>` and `<realname>`. `<server>` is the name of the server the client is connected to. If the `WHO` command was given a channel as the `<mask>` parameter, then the same channel MUST be returned in `<channel>`. Otherwise `<channel>` is an arbitrary channel the client is joined to or a literal asterisk character `('*', 0x2A)` if no channel is returned. `<hopcount>` is the number of intermediate servers between the client issuing the `WHO` command and the client `<nick>`, it might be unreliable so clients SHOULD ignore it.

`<flags>` contains the following characters, in this order:

  
- Away status: the letter H `('H', 0x48)` to indicate that the user is here, or the letter G `('G', 0x47)` to indicate that the user is gone.
  
- Optionally, a literal asterisk character `('*', 0x2A)` to indicate that the user is a server operator.
  
- Optionally, the highest channel membership prefix that the client has in `<channel>`, if the client has one.
  
- Optionally, one or more user mode characters and other arbitrary server-specific flags.

### 使用例

原典に記述例はありません。

### 関連項目

- WHO コマンド（コマンド）
- RPL_WHOISUSER (311)（numeric 応答）

---

## RPL_NAMREPLY (353)
<!-- slug: num-353-rpl_namreply -->
**分類:** numeric 応答
**numeric:** 353
**名前:** RPL_NAMREPLY
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#rplnamreply-353

### 書式

```
  "<client> <symbol> <channel> :[prefix]<nick>{ [prefix]<nick>}"
```

### 引数

- `"<client> <symbol> <channel> :[prefix]<nick>{ [prefix]<nick>}"`

### 説明

Sent as a reply to the `NAMES` command, this numeric lists the clients that are joined to `<channel>` and their status in that channel.

`<symbol>` notes the status of the channel. It can be one of the following:

  
- 
`("=", 0x3D)` - Public channel.
  
- 
`("@", 0x40)` - Secret channel (secret channel mode `"+s"`).
  
- 
`("*", 0x2A)` - Private channel (was `"+p"`, no longer widely used today).

`<nick>` is the nickname of a client joined to that channel, and `<prefix>` is the highest channel membership prefix that client has in the channel, if they have one. The last parameter of this numeric is a list of `[prefix]<nick>` pairs, delimited by a SPACE character `(' ', 0x20)`.

### 使用例

原典に記述例はありません。

### 関連項目

- NAMES コマンド（コマンド）
- Secret Channel Mode（モード・プレフィックス）

---

## RPL_LINKS (364)
<!-- slug: num-364-rpl_links -->
**分類:** numeric 応答
**numeric:** 364
**名前:** RPL_LINKS
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#rpllinks-364

### 書式

```
  "<client> <server1> <server2> :<hopcount> <server info>"
```

### 引数

- `"<client> <server1> <server2> :<hopcount> <server info>"`

### 説明

Sent as a reply to the `LINKS` command, this numeric specifies servers `<server1>` and `<server2>` are linked together.
For servers which follow a spanning tree topology, `<server2>` is the closest to the client.

`<server info>` is a string containing a description of that server.

### 使用例

原典に記述例はありません。

### 関連項目

- LINKS コマンド（コマンド）

---

## RPL_ENDOFLINKS (365)
<!-- slug: num-365-rpl_endoflinks -->
**分類:** numeric 応答
**numeric:** 365
**名前:** RPL_ENDOFLINKS
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#rplendoflinks-365

### 書式

```
  "<client> * :End of /LINKS list"
```

### 引数

- `"<client> * :End of /LINKS list"`

### 説明

Sent as a reply to the `LINKS` command, this numeric specifies the end of a list of channel member names.

### 使用例

原典に記述例はありません。

### 関連項目

- LINKS コマンド（コマンド）

---

## RPL_ENDOFNAMES (366)
<!-- slug: num-366-rpl_endofnames -->
**分類:** numeric 応答
**numeric:** 366
**名前:** RPL_ENDOFNAMES
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#rplendofnames-366

### 書式

```
  "<client> <channel> :End of /NAMES list"
```

### 引数

- `"<client> <channel> :End of /NAMES list"`

### 説明

Sent as a reply to the `NAMES` command, this numeric specifies the end of a list of channel member names.

### 使用例

原典に記述例はありません。

### 関連項目

- NAMES コマンド（コマンド）

---

## RPL_BANLIST (367)
<!-- slug: num-367-rpl_banlist -->
**分類:** numeric 応答
**numeric:** 367
**名前:** RPL_BANLIST
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#rplbanlist-367

### 書式

```
  "<client> <channel> <mask> [<who> <set-ts>]"
```

### 引数

- `"<client> <channel> <mask> [<who> <set-ts>]"`

### 説明

Sent as a reply to the `MODE` command, when clients are viewing the current entries on a channel’s ban list. `<mask>` is the given mask on the ban list.

`<who>` and `<set-ts>` are optional and MAY be included in responses. `<who>` is either the nickname or nickmask of the client that set the ban, or a server name, and `<set-ts>` is the UNIX timestamp of when the ban was set.

### 使用例

原典に記述例はありません。

### 関連項目

- MODE コマンド（コマンド）
- Ban Channel Mode（モード・プレフィックス）

---

## RPL_ENDOFBANLIST (368)
<!-- slug: num-368-rpl_endofbanlist -->
**分類:** numeric 応答
**numeric:** 368
**名前:** RPL_ENDOFBANLIST
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#rplendofbanlist-368

### 書式

```
  "<client> <channel> :End of channel ban list"
```

### 引数

- `"<client> <channel> :End of channel ban list"`

### 説明

Sent as a reply to the `MODE` command, this numeric indicates the end of a channel’s ban list.

### 使用例

原典に記述例はありません。

### 関連項目

- MODE コマンド（コマンド）
- Ban Channel Mode（モード・プレフィックス）

---

## RPL_ENDOFWHOWAS (369)
<!-- slug: num-369-rpl_endofwhowas -->
**分類:** numeric 応答
**numeric:** 369
**名前:** RPL_ENDOFWHOWAS
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#rplendofwhowas-369

### 書式

```
  "<client> <nick> :End of WHOWAS"
```

### 引数

- `"<client> <nick> :End of WHOWAS"`

### 説明

Sent as a reply to the `WHOWAS` command, this numeric indicates the end of a `WHOWAS` reponse for the nickname `<nick>`. This numeric is sent after all other `WHOWAS` response numerics have been sent to the client.

### 使用例

原典に記述例はありません。

### 関連項目

- WHOWAS コマンド（コマンド）

---

## RPL_INFO (371)
<!-- slug: num-371-rpl_info -->
**分類:** numeric 応答
**numeric:** 371
**名前:** RPL_INFO
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#rplinfo-371

### 書式

```
  "<client> :<string>"
```

### 引数

- `"<client> :<string>"`

### 説明

Sent as a reply to the `INFO` command, this numeric returns human-readable information describing the server: e.g. its version, list of authors and contributors, and any other miscellaneous information which may be considered to be relevant.

### 使用例

原典に記述例はありません。

### 関連項目

- INFO コマンド（コマンド）

---

## RPL_MOTD (372)
<!-- slug: num-372-rpl_motd -->
**分類:** numeric 応答
**numeric:** 372
**名前:** RPL_MOTD
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#rplmotd-372

### 書式

```
  "<client> :<line of the motd>"
```

### 引数

- `"<client> :<line of the motd>"`

### 説明

When sending the `Message of the Day` to the client, servers reply with each line of the `MOTD` as this numeric. `MOTD` lines MAY be wrapped to 80 characters by the server.

### 使用例

原典に記述例はありません。

### 関連項目

- なし

---

## RPL_ENDOFINFO (374)
<!-- slug: num-374-rpl_endofinfo -->
**分類:** numeric 応答
**numeric:** 374
**名前:** RPL_ENDOFINFO
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#rplendofinfo-374

### 書式

```
  "<client> :End of INFO list"
```

### 引数

- `"<client> :End of INFO list"`

### 説明

Indicates the end of an INFO response.

### 使用例

原典に記述例はありません。

### 関連項目

- なし

---

## RPL_MOTDSTART (375)
<!-- slug: num-375-rpl_motdstart -->
**分類:** numeric 応答
**numeric:** 375
**名前:** RPL_MOTDSTART
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#rplmotdstart-375

### 書式

```
  "<client> :- <server> Message of the day - "
```

### 引数

- `"<client> :- <server> Message of the day - "`

### 説明

Indicates the start of the Message of the Day to the client. The text used in the last param of this message may vary, and SHOULD be displayed as-is by IRC clients to their users.

### 使用例

原典に記述例はありません。

### 関連項目

- MOTD コマンド（コマンド）

---

## RPL_ENDOFMOTD (376)
<!-- slug: num-376-rpl_endofmotd -->
**分類:** numeric 応答
**numeric:** 376
**名前:** RPL_ENDOFMOTD
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#rplendofmotd-376

### 書式

```
  "<client> :End of /MOTD command."
```

### 引数

- `"<client> :End of /MOTD command."`

### 説明

Indicates the end of the Message of the Day to the client. The text used in the last param of this message may vary.

### 使用例

原典に記述例はありません。

### 関連項目

- MOTD コマンド（コマンド）

---

## RPL_WHOISHOST (378)
<!-- slug: num-378-rpl_whoishost -->
**分類:** numeric 応答
**numeric:** 378
**名前:** RPL_WHOISHOST
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#rplwhoishost-378

### 書式

```
  "<client> <nick> :is connecting from *@localhost 127.0.0.1"
```

### 引数

- `"<client> <nick> :is connecting from *@localhost 127.0.0.1"`

### 説明

Sent as a reply to the `WHOIS` command, this numeric shows details about where the client with nickname `<nick>` is connecting from.

See also: `RPL_WHOISACTUALLY` `(338)`, for similar semantics on other servers.

### 原典間の違い

RFC 1459 と RFC 2812 の numeric 一覧にはこの名前はありません（modern または IRCv3 で定義された numeric です）。

### 使用例

原典に記述例はありません。

### 関連項目

- WHOIS コマンド（コマンド）
- RPL_WHOISACTUALLY (338)（numeric 応答）

---

## RPL_WHOISMODES (379)
<!-- slug: num-379-rpl_whoismodes -->
**分類:** numeric 応答
**numeric:** 379
**名前:** RPL_WHOISMODES
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#rplwhoismodes-379

### 書式

```
  "<client> <nick> :is using modes +ailosw"
```

### 引数

- `"<client> <nick> :is using modes +ailosw"`

### 説明

Sent as a reply to the `WHOIS` command, this numeric shows the client what user modes the target users has.

### 原典間の違い

RFC 1459 と RFC 2812 の numeric 一覧にはこの名前はありません（modern または IRCv3 で定義された numeric です）。

### 使用例

原典に記述例はありません。

### 関連項目

- WHOIS コマンド（コマンド）

---

## RPL_YOUREOPER (381)
<!-- slug: num-381-rpl_youreoper -->
**分類:** numeric 応答
**numeric:** 381
**名前:** RPL_YOUREOPER
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#rplyoureoper-381

### 書式

```
  "<client> :You are now an IRC operator"
```

### 引数

- `"<client> :You are now an IRC operator"`

### 説明

Sent to a client which has just successfully issued an `OPER` command and gained operator status. The text used in the last param of this message varies wildly.

### 使用例

原典に記述例はありません。

### 関連項目

- OPER コマンド（コマンド）

---

## RPL_REHASHING (382)
<!-- slug: num-382-rpl_rehashing -->
**分類:** numeric 応答
**numeric:** 382
**名前:** RPL_REHASHING
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#rplrehashing-382

### 書式

```
  "<client> <config file> :Rehashing"
```

### 引数

- `"<client> <config file> :Rehashing"`

### 説明

Sent to an operator which has just successfully issued a `REHASH` command. The text used in the last param of this message may vary.

### 使用例

原典に記述例はありません。

### 関連項目

- REHASH コマンド（コマンド）

---

## RPL_TIME (391)
<!-- slug: num-391-rpl_time -->
**分類:** numeric 応答
**numeric:** 391
**名前:** RPL_TIME
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#rpltime-391

### 書式

```
  "<client> <server> [<timestamp> [<TS offset>]] :<human-readable time>"
```

### 引数

- `"<client> <server> [<timestamp> [<TS offset>]] :<human-readable time>"`

### 説明

Reply to the `TIME` command. Typically only contains the human-readable time, but it may include a UNIX timestamp.

Clients SHOULD NOT parse the human-readable time.

`<TS offset>` is used by some servers using a TS-based server-to-server protocol (eg. TS6), and represents the offset between the server’s system time, and the TS of the network. A positive value means the server is lagging behind the TS of the network.
Clients SHOULD ignore its value.

### 使用例

原典に記述例はありません。

### 関連項目

- TIME コマンド（コマンド）

---

## ERR_UNKNOWNERROR (400)
<!-- slug: num-400-err_unknownerror -->
**分類:** numeric 応答
**numeric:** 400
**名前:** ERR_UNKNOWNERROR
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#errunknownerror-400

### 書式

```
  "<client> <command>{ <subcommand>} :<info>"
```

### 引数

- `"<client> <command>{ <subcommand>} :<info>"`

### 説明

Indicates that the given command/subcommand could not be processed. `<subcommand>` may repeat for more specific subcommands.

For example, for an issue with a hypothetical command `PACK`, this may be returned:

For an issue with a hypothetical command `PACK` with the subcommand `BOX`, this may be returned:

This numeric indicates a very generalised error (which `<info>` should further explain). If there is another more specific numeric which represents the error occuring, that should be used instead.

### 原典間の違い

RFC 1459 と RFC 2812 の numeric 一覧にはこの名前はありません（modern または IRCv3 で定義された numeric です）。

### 使用例

```
  :example.com 400 dan!~d@n PACK :Could not process multiple invalid parameters
```

```
  :example.com 400 dan!~d@n PACK BOX :Could not find box to pack
```

### 関連項目

- なし

---

## ERR_NOSUCHNICK (401)
<!-- slug: num-401-err_nosuchnick -->
**分類:** numeric 応答
**numeric:** 401
**名前:** ERR_NOSUCHNICK
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#errnosuchnick-401

### 書式

```
  "<client> <nickname> :No such nick/channel"
```

### 引数

- `"<client> <nickname> :No such nick/channel"`

### 説明

Indicates that no client can be found for the supplied nickname. The text used in the last param of this message may vary.

### 使用例

原典に記述例はありません。

### 関連項目

- なし

---

## ERR_NOSUCHSERVER (402)
<!-- slug: num-402-err_nosuchserver -->
**分類:** numeric 応答
**numeric:** 402
**名前:** ERR_NOSUCHSERVER
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#errnosuchserver-402

### 書式

```
  "<client> <server name> :No such server"
```

### 引数

- `"<client> <server name> :No such server"`

### 説明

Indicates that the given server name does not exist. The text used in the last param of this message may vary.

### 使用例

原典に記述例はありません。

### 関連項目

- なし

---

## ERR_NOSUCHCHANNEL (403)
<!-- slug: num-403-err_nosuchchannel -->
**分類:** numeric 応答
**numeric:** 403
**名前:** ERR_NOSUCHCHANNEL
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#errnosuchchannel-403

### 書式

```
  "<client> <channel> :No such channel"
```

### 引数

- `"<client> <channel> :No such channel"`

### 説明

Indicates that no channel can be found for the supplied channel name. The text used in the last param of this message may vary.

### 使用例

原典に記述例はありません。

### 関連項目

- なし

---

## ERR_CANNOTSENDTOCHAN (404)
<!-- slug: num-404-err_cannotsendtochan -->
**分類:** numeric 応答
**numeric:** 404
**名前:** ERR_CANNOTSENDTOCHAN
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#errcannotsendtochan-404

### 書式

```
  "<client> <channel> :Cannot send to channel"
```

### 引数

- `"<client> <channel> :Cannot send to channel"`

### 説明

Indicates that the `PRIVMSG` / `NOTICE` could not be delivered to `<channel>`. The text used in the last param of this message may vary.

This is generally sent in response to channel modes, such as a channel being moderated and the client not having permission to speak on the channel, or not being joined to a channel with the no external messages mode set.

### 使用例

原典に記述例はありません。

### 関連項目

- Moderated Channel Mode（モード・プレフィックス）
- No External Messages Mode（モード・プレフィックス）

---

## ERR_TOOMANYCHANNELS (405)
<!-- slug: num-405-err_toomanychannels -->
**分類:** numeric 応答
**numeric:** 405
**名前:** ERR_TOOMANYCHANNELS
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#errtoomanychannels-405

### 書式

```
  "<client> <channel> :You have joined too many channels"
```

### 引数

- `"<client> <channel> :You have joined too many channels"`

### 説明

Indicates that the `JOIN` command failed because the client has joined their maximum number of channels. The text used in the last param of this message may vary.

### 使用例

原典に記述例はありません。

### 関連項目

- なし

---

## ERR_WASNOSUCHNICK (406)
<!-- slug: num-406-err_wasnosuchnick -->
**分類:** numeric 応答
**numeric:** 406
**名前:** ERR_WASNOSUCHNICK
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#errwasnosuchnick-406

### 書式

```
  "<client> <nickname> :There was no such nickname"
```

### 引数

- `"<client> <nickname> :There was no such nickname"`

### 説明

Returned as a reply to `WHOWAS` to indicate there is no history information for that nickname.

### 使用例

原典に記述例はありません。

### 関連項目

- WHOWAS コマンド（コマンド）

---

## ERR_NOORIGIN (409)
<!-- slug: num-409-err_noorigin -->
**分類:** numeric 応答
**numeric:** 409
**名前:** ERR_NOORIGIN
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#errnoorigin-409

### 書式

```
  "<client> :No origin specified"
```

### 引数

- `"<client> :No origin specified"`

### 説明

Indicates a PING or PONG message missing the originator parameter which is required by old IRC servers.
Nowadays, this may be used by some servers when the PING `<token>` is empty.

### 使用例

原典に記述例はありません。

### 関連項目

- なし

---

## ERR_NORECIPIENT (411)
<!-- slug: num-411-err_norecipient -->
**分類:** numeric 応答
**numeric:** 411
**名前:** ERR_NORECIPIENT
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#errnorecipient-411

### 書式

```
  "<client> :No recipient given (<command>)"
```

### 引数

- `"<client> :No recipient given (<command>)"`

### 説明

Returned by the `PRIVMSG` command to indicate the message wasn’t delivered because there was no recipient given.

### 使用例

原典に記述例はありません。

### 関連項目

- PRIVMSG コマンド（コマンド）

---

## ERR_NOTEXTTOSEND (412)
<!-- slug: num-412-err_notexttosend -->
**分類:** numeric 応答
**numeric:** 412
**名前:** ERR_NOTEXTTOSEND
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#errnotexttosend-412

### 書式

```
  "<client> :No text to send"
```

### 引数

- `"<client> :No text to send"`

### 説明

Returned by the `PRIVMSG` command to indicate the message wasn’t delivered because there was no text to send.

### 使用例

原典に記述例はありません。

### 関連項目

- PRIVMSG コマンド（コマンド）

---

## ERR_INPUTTOOLONG (417)
<!-- slug: num-417-err_inputtoolong -->
**分類:** numeric 応答
**numeric:** 417
**名前:** ERR_INPUTTOOLONG
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#errinputtoolong-417

### 書式

```
  "<client> :Input line was too long"
```

### 引数

- `"<client> :Input line was too long"`

### 説明

Indicates a given line does not follow the specified size limits (512 bytes for the main section, 4094 or 8191 bytes for the tag section).

### 原典間の違い

RFC 1459 と RFC 2812 の numeric 一覧にはこの名前はありません（modern または IRCv3 で定義された numeric です）。

### 使用例

原典に記述例はありません。

### 関連項目

- なし

---

## ERR_UNKNOWNCOMMAND (421)
<!-- slug: num-421-err_unknowncommand -->
**分類:** numeric 応答
**numeric:** 421
**名前:** ERR_UNKNOWNCOMMAND
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#errunknowncommand-421

### 書式

```
  "<client> <command> :Unknown command"
```

### 引数

- `"<client> <command> :Unknown command"`

### 説明

Sent to a registered client to indicate that the command they sent isn’t known by the server. The text used in the last param of this message may vary.

### 使用例

原典に記述例はありません。

### 関連項目

- なし

---

## ERR_NOMOTD (422)
<!-- slug: num-422-err_nomotd -->
**分類:** numeric 応答
**numeric:** 422
**名前:** ERR_NOMOTD
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#errnomotd-422

### 書式

```
  "<client> :MOTD File is missing"
```

### 引数

- `"<client> :MOTD File is missing"`

### 説明

Indicates that the Message of the Day file does not exist or could not be found. The text used in the last param of this message may vary.

### 使用例

原典に記述例はありません。

### 関連項目

- MOTD コマンド（コマンド）

---

## ERR_NONICKNAMEGIVEN (431)
<!-- slug: num-431-err_nonicknamegiven -->
**分類:** numeric 応答
**numeric:** 431
**名前:** ERR_NONICKNAMEGIVEN
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#errnonicknamegiven-431

### 書式

```
  "<client> :No nickname given"
```

### 引数

- `"<client> :No nickname given"`

### 説明

Returned when a nickname parameter is expected for a command but isn’t given.

### 使用例

原典に記述例はありません。

### 関連項目

- なし

---

## ERR_ERRONEUSNICKNAME (432)
<!-- slug: num-432-err_erroneusnickname -->
**分類:** numeric 応答
**numeric:** 432
**名前:** ERR_ERRONEUSNICKNAME
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#errerroneusnickname-432

### 書式

```
  "<client> <nick> :Erroneus nickname"
```

### 引数

- `"<client> <nick> :Erroneus nickname"`

### 説明

Returned when a `NICK` command cannot be successfully completed as the desired nickname contains characters that are disallowed by the server. See the `NICK` command for more information on characters which are allowed in various IRC servers. The text used in the last param of this message may vary.

### 使用例

原典に記述例はありません。

### 関連項目

- NICK コマンド（コマンド）

---

## ERR_NICKNAMEINUSE (433)
<!-- slug: num-433-err_nicknameinuse -->
**分類:** numeric 応答
**numeric:** 433
**名前:** ERR_NICKNAMEINUSE
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#errnicknameinuse-433

### 書式

```
  "<client> <nick> :Nickname is already in use"
```

### 引数

- `"<client> <nick> :Nickname is already in use"`

### 説明

Returned when a `NICK` command cannot be successfully completed as the desired nickname is already in use on the network. The text used in the last param of this message may vary.

### 使用例

原典に記述例はありません。

### 関連項目

- NICK コマンド（コマンド）

---

## ERR_NICKCOLLISION (436)
<!-- slug: num-436-err_nickcollision -->
**分類:** numeric 応答
**numeric:** 436
**名前:** ERR_NICKCOLLISION
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#errnickcollision-436

### 書式

```
  "<client> <nick> :Nickname collision KILL from <user>@<host>"
```

### 引数

- `"<client> <nick> :Nickname collision KILL from <user>@<host>"`

### 説明

Returned by a server to a client when it detects a nickname collision (registered of a NICK that already exists by another server). The text used in the last param of this message may vary.

### 使用例

原典に記述例はありません。

### 関連項目

- なし

---

## ERR_USERNOTINCHANNEL (441)
<!-- slug: num-441-err_usernotinchannel -->
**分類:** numeric 応答
**numeric:** 441
**名前:** ERR_USERNOTINCHANNEL
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#errusernotinchannel-441

### 書式

```
  "<client> <nick> <channel> :They aren't on that channel"
```

### 引数

- `"<client> <nick> <channel> :They aren't on that channel"`

### 説明

Returned when a client tries to perform a channel+nick affecting command, when the nick isn’t joined to the channel (for example, `MODE #channel +o nick`).

### 使用例

原典に記述例はありません。

### 関連項目

- なし

---

## ERR_NOTONCHANNEL (442)
<!-- slug: num-442-err_notonchannel -->
**分類:** numeric 応答
**numeric:** 442
**名前:** ERR_NOTONCHANNEL
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#errnotonchannel-442

### 書式

```
  "<client> <channel> :You're not on that channel"
```

### 引数

- `"<client> <channel> :You're not on that channel"`

### 説明

Returned when a client tries to perform a channel-affecting command on a channel which the client isn’t a part of.

### 使用例

原典に記述例はありません。

### 関連項目

- なし

---

## ERR_USERONCHANNEL (443)
<!-- slug: num-443-err_useronchannel -->
**分類:** numeric 応答
**numeric:** 443
**名前:** ERR_USERONCHANNEL
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#erruseronchannel-443

### 書式

```
  "<client> <nick> <channel> :is already on channel"
```

### 引数

- `"<client> <nick> <channel> :is already on channel"`

### 説明

Returned when a client tries to invite `<nick>` to a channel they’re already joined to.

### 使用例

原典に記述例はありません。

### 関連項目

- なし

---

## ERR_NOTREGISTERED (451)
<!-- slug: num-451-err_notregistered -->
**分類:** numeric 応答
**numeric:** 451
**名前:** ERR_NOTREGISTERED
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#errnotregistered-451

### 書式

```
  "<client> :You have not registered"
```

### 引数

- `"<client> :You have not registered"`

### 説明

Returned when a client command cannot be parsed as they are not yet registered. Servers offer only a limited subset of commands until clients are properly registered to the server. The text used in the last param of this message may vary.

### 使用例

原典に記述例はありません。

### 関連項目

- なし

---

## ERR_NEEDMOREPARAMS (461)
<!-- slug: num-461-err_needmoreparams -->
**分類:** numeric 応答
**numeric:** 461
**名前:** ERR_NEEDMOREPARAMS
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#errneedmoreparams-461

### 書式

```
  "<client> <command> :Not enough parameters"
```

### 引数

- `"<client> <command> :Not enough parameters"`

### 説明

Returned when a client command cannot be parsed because not enough parameters were supplied. The text used in the last param of this message may vary.

### 使用例

原典に記述例はありません。

### 関連項目

- なし

---

## ERR_ALREADYREGISTERED (462)
<!-- slug: num-462-err_alreadyregistered -->
**分類:** numeric 応答
**numeric:** 462
**名前:** ERR_ALREADYREGISTERED
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#erralreadyregistered-462

### 書式

```
  "<client> :You may not reregister"
```

### 引数

- `"<client> :You may not reregister"`

### 説明

Returned when a client tries to change a detail that can only be set during registration (such as resending the `PASS` or `USER` after registration). The text used in the last param of this message varies.

### 原典間の違い

RFC 1459 と RFC 2812 の numeric 一覧にはこの名前はありません（modern または IRCv3 で定義された numeric です）。

### 使用例

原典に記述例はありません。

### 関連項目

- PASS コマンド（コマンド）
- USER コマンド（コマンド）

---

## ERR_PASSWDMISMATCH (464)
<!-- slug: num-464-err_passwdmismatch -->
**分類:** numeric 応答
**numeric:** 464
**名前:** ERR_PASSWDMISMATCH
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#errpasswdmismatch-464

### 書式

```
  "<client> :Password incorrect"
```

### 引数

- `"<client> :Password incorrect"`

### 説明

Returned to indicate that the connection could not be registered as the password was either incorrect or not supplied. The text used in the last param of this message may vary.

### 使用例

原典に記述例はありません。

### 関連項目

- PASS コマンド（コマンド）

---

## ERR_YOUREBANNEDCREEP (465)
<!-- slug: num-465-err_yourebannedcreep -->
**分類:** numeric 応答
**numeric:** 465
**名前:** ERR_YOUREBANNEDCREEP
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#erryourebannedcreep-465

### 書式

```
  "<client> :You are banned from this server."
```

### 引数

- `"<client> :You are banned from this server."`

### 説明

Returned to indicate that the server has been configured to explicitly deny connections from this client. The text used in the last param of this message varies wildly and typically also contains the reason for the ban and/or ban details, and SHOULD be displayed as-is by IRC clients to their users.

### 使用例

原典に記述例はありません。

### 関連項目

- なし

---

## ERR_CHANNELISFULL (471)
<!-- slug: num-471-err_channelisfull -->
**分類:** numeric 応答
**numeric:** 471
**名前:** ERR_CHANNELISFULL
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#errchannelisfull-471

### 書式

```
  "<client> <channel> :Cannot join channel (+l)"
```

### 引数

- `"<client> <channel> :Cannot join channel (+l)"`

### 説明

Returned to indicate that a `JOIN` command failed because the client limit mode has been set and the maximum number of users are already joined to the channel. The text used in the last param of this message may vary.

### 使用例

原典に記述例はありません。

### 関連項目

- JOIN コマンド（コマンド）
- Client Limit Channel Mode（モード・プレフィックス）

---

## ERR_UNKNOWNMODE (472)
<!-- slug: num-472-err_unknownmode -->
**分類:** numeric 応答
**numeric:** 472
**名前:** ERR_UNKNOWNMODE
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#errunknownmode-472

### 書式

```
  "<client> <modechar> :is unknown mode char to me"
```

### 引数

- `"<client> <modechar> :is unknown mode char to me"`

### 説明

Indicates that a mode character used by a client is not recognized by the server. The text used in the last param of this message may vary.

### 使用例

原典に記述例はありません。

### 関連項目

- なし

---

## ERR_INVITEONLYCHAN (473)
<!-- slug: num-473-err_inviteonlychan -->
**分類:** numeric 応答
**numeric:** 473
**名前:** ERR_INVITEONLYCHAN
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#errinviteonlychan-473

### 書式

```
  "<client> <channel> :Cannot join channel (+i)"
```

### 引数

- `"<client> <channel> :Cannot join channel (+i)"`

### 説明

Returned to indicate that a `JOIN` command failed because the channel is set to [invite-only] mode and the client has not been invited to the channel or had an invite exception set for them. The text used in the last param of this message may vary.

### 使用例

原典に記述例はありません。

### 関連項目

- JOIN コマンド（コマンド）
- INVITE コマンド（コマンド）
- Invite-Exception Channel Mode（モード・プレフィックス）

---

## ERR_BANNEDFROMCHAN (474)
<!-- slug: num-474-err_bannedfromchan -->
**分類:** numeric 応答
**numeric:** 474
**名前:** ERR_BANNEDFROMCHAN
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#errbannedfromchan-474

### 書式

```
  "<client> <channel> :Cannot join channel (+b)"
```

### 引数

- `"<client> <channel> :Cannot join channel (+b)"`

### 説明

Returned to indicate that a `JOIN` command failed because the client has been banned from the channel and has not had a ban exception set for them. The text used in the last param of this message may vary.

### 使用例

原典に記述例はありません。

### 関連項目

- JOIN コマンド（コマンド）
- Ban Channel Mode（モード・プレフィックス）

---

## ERR_BADCHANNELKEY (475)
<!-- slug: num-475-err_badchannelkey -->
**分類:** numeric 応答
**numeric:** 475
**名前:** ERR_BADCHANNELKEY
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#errbadchannelkey-475

### 書式

```
  "<client> <channel> :Cannot join channel (+k)"
```

### 引数

- `"<client> <channel> :Cannot join channel (+k)"`

### 説明

Returned to indicate that a `JOIN` command failed because the channel requires a key and the key was either incorrect or not supplied. The text used in the last param of this message may vary.

Not to be confused with `ERR_INVALIDKEY`, which may be returned when setting a key.

### 使用例

原典に記述例はありません。

### 関連項目

- JOIN コマンド（コマンド）
- Key Channel Mode（モード・プレフィックス）

---

## ERR_BADCHANMASK (476)
<!-- slug: num-476-err_badchanmask -->
**分類:** numeric 応答
**numeric:** 476
**名前:** ERR_BADCHANMASK
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#errbadchanmask-476

### 書式

```
  "<client> <channel> :Bad Channel Mask"
```

### 引数

- `"<client> <channel> :Bad Channel Mask"`

### 説明

Indicates the supplied channel name is not valid.

This is similar to, but stronger than, `ERR_NOSUCHCHANNEL` `(403)`, which indicates that the channel does not exist, but that it may be a valid name.

The text used in the last param of this message may vary.

### 使用例

原典に記述例はありません。

### 関連項目

- ERR_NOSUCHCHANNEL (403)（numeric 応答）

---

## ERR_NOPRIVILEGES (481)
<!-- slug: num-481-err_noprivileges -->
**分類:** numeric 応答
**numeric:** 481
**名前:** ERR_NOPRIVILEGES
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#errnoprivileges-481

### 書式

```
  "<client> :Permission Denied- You're not an IRC operator"
```

### 引数

- `"<client> :Permission Denied- You're not an IRC operator"`

### 説明

Indicates that the command failed because the user is not an IRC operator. The text used in the last param of this message may vary.

### 使用例

原典に記述例はありません。

### 関連項目

- なし

---

## ERR_CHANOPRIVSNEEDED (482)
<!-- slug: num-482-err_chanoprivsneeded -->
**分類:** numeric 応答
**numeric:** 482
**名前:** ERR_CHANOPRIVSNEEDED
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#errchanoprivsneeded-482

### 書式

```
  "<client> <channel> :You're not channel operator"
```

### 引数

- `"<client> <channel> :You're not channel operator"`

### 説明

Indicates that a command failed because the client does not have the appropriate channel privileges. This numeric can apply for different prefixes such as halfop, operator, etc. The text used in the last param of this message may vary.

### 使用例

原典に記述例はありません。

### 関連項目

- Halfop Prefix（モード・プレフィックス）
- Operator Prefix（モード・プレフィックス）

---

## ERR_CANTKILLSERVER (483)
<!-- slug: num-483-err_cantkillserver -->
**分類:** numeric 応答
**numeric:** 483
**名前:** ERR_CANTKILLSERVER
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#errcantkillserver-483

### 書式

```
  "<client> :You cant kill a server!"
```

### 引数

- `"<client> :You cant kill a server!"`

### 説明

Indicates that a `KILL` command failed because the user tried to kill a server. The text used in the last param of this message may vary.

### 使用例

原典に記述例はありません。

### 関連項目

- KILL コマンド（コマンド）

---

## ERR_NOOPERHOST (491)
<!-- slug: num-491-err_nooperhost -->
**分類:** numeric 応答
**numeric:** 491
**名前:** ERR_NOOPERHOST
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#errnooperhost-491

### 書式

```
  "<client> :No O-lines for your host"
```

### 引数

- `"<client> :No O-lines for your host"`

### 説明

Indicates that an `OPER` command failed because the server has not been configured to allow connections from this client’s host to become an operator. The text used in the last param of this message may vary.

### 使用例

原典に記述例はありません。

### 関連項目

- OPER コマンド（コマンド）

---

## ERR_UMODEUNKNOWNFLAG (501)
<!-- slug: num-501-err_umodeunknownflag -->
**分類:** numeric 応答
**numeric:** 501
**名前:** ERR_UMODEUNKNOWNFLAG
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#errumodeunknownflag-501

### 書式

```
  "<client> :Unknown MODE flag"
```

### 引数

- `"<client> :Unknown MODE flag"`

### 説明

Indicates that a `MODE` command affecting a user contained a `MODE` letter that was not recognized. The text used in the last param of this message may vary.

### 使用例

原典に記述例はありません。

### 関連項目

- MODE コマンド（コマンド）

---

## ERR_USERSDONTMATCH (502)
<!-- slug: num-502-err_usersdontmatch -->
**分類:** numeric 応答
**numeric:** 502
**名前:** ERR_USERSDONTMATCH
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#errusersdontmatch-502

### 書式

```
  "<client> :Cant change mode for other users"
```

### 引数

- `"<client> :Cant change mode for other users"`

### 説明

Indicates that a `MODE` command affecting a user failed because they were trying to set or view modes for other users. The text used in the last param of this message varies, for instance when trying to view modes for another user, a server may send: `"Can't view modes for other users"`.

### 使用例

原典に記述例はありません。

### 関連項目

- MODE コマンド（コマンド）

---

## ERR_HELPNOTFOUND (524)
<!-- slug: num-524-err_helpnotfound -->
**分類:** numeric 応答
**numeric:** 524
**名前:** ERR_HELPNOTFOUND
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#errhelpnotfound-524

### 書式

```
  "<client> <subject> :No help available on this topic"
```

### 引数

- `"<client> <subject> :No help available on this topic"`

### 説明

Indicates that a `HELP` command requested help on a subject the server does not know about.

The `<subject>` MUST be the one requested by the client, but may be casefolded; unless it would be an invalid parameter, in which case it MUST be `*`.

### 原典間の違い

RFC 1459 と RFC 2812 の numeric 一覧にはこの名前はありません（modern または IRCv3 で定義された numeric です）。

### 使用例

原典に記述例はありません。

### 関連項目

- HELP コマンド（コマンド）

---

## ERR_INVALIDKEY (525)
<!-- slug: num-525-err_invalidkey -->
**分類:** numeric 応答
**numeric:** 525
**名前:** ERR_INVALIDKEY
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#errinvalidkey-525

### 書式

```
"<client> <target chan> :Key is not well-formed"
```

### 引数

- `"<client> <target chan> :Key is not well-formed"`

### 説明

Indicates the value of a key channel mode change (`+k`) was rejected.

Not to be confused with `ERR_BADCHANNELKEY`, which is returned when someone tries to join a channel.

### 原典間の違い

RFC 1459 と RFC 2812 の numeric 一覧にはこの名前はありません（modern または IRCv3 で定義された numeric です）。

### 使用例

原典に記述例はありません。

### 関連項目

- ERR_BADCHANNELKEY (475)（numeric 応答）

---

## RPL_STARTTLS (670)
<!-- slug: num-670-rpl_starttls -->
**分類:** numeric 応答
**numeric:** 670
**名前:** RPL_STARTTLS
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#rplstarttls-670

### 書式

```
  "<client> :STARTTLS successful, proceed with TLS handshake"
```

### 引数

- `"<client> :STARTTLS successful, proceed with TLS handshake"`

### 説明

This numeric is used by the IRCv3 `tls` extension and indicates that the client may begin a TLS handshake. For more information on this numeric, see the linked IRCv3 specification.

The text used in the last param of this message varies wildly.

### 原典間の違い

RFC 1459 と RFC 2812 の numeric 一覧にはこの名前はありません（modern または IRCv3 で定義された numeric です）。

### 使用例

原典に記述例はありません。

### 関連項目

- なし

---

## RPL_WHOISSECURE (671)
<!-- slug: num-671-rpl_whoissecure -->
**分類:** numeric 応答
**numeric:** 671
**名前:** RPL_WHOISSECURE
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#rplwhoissecure-671

### 書式

```
  "<client> <nick> :is using a secure connection"
```

### 引数

- `"<client> <nick> :is using a secure connection"`

### 説明

Sent as a reply to the `WHOIS` command, this numeric shows the client is connecting to the server in a way the server considers reasonably safe from eavesdropping (e.g. connecting from localhost, using TLS, using Tor).

### 原典間の違い

RFC 1459 と RFC 2812 の numeric 一覧にはこの名前はありません（modern または IRCv3 で定義された numeric です）。

### 使用例

原典に記述例はありません。

### 関連項目

- WHOIS コマンド（コマンド）

---

## ERR_STARTTLS (691)
<!-- slug: num-691-err_starttls -->
**分類:** numeric 応答
**numeric:** 691
**名前:** ERR_STARTTLS
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#errstarttls-691

### 書式

```
  "<client> :STARTTLS failed (Wrong moon phase)"
```

### 引数

- `"<client> :STARTTLS failed (Wrong moon phase)"`

### 説明

This numeric is used by the IRCv3 `tls` extension and indicates that a server-side error occured and the `STARTTLS` command failed. For more information on this numeric, see the linked IRCv3 specification.

The text used in the last param of this message varies wildly.

### 原典間の違い

RFC 1459 と RFC 2812 の numeric 一覧にはこの名前はありません（modern または IRCv3 で定義された numeric です）。

### 使用例

原典に記述例はありません。

### 関連項目

- なし

---

## ERR_INVALIDMODEPARAM (696)
<!-- slug: num-696-err_invalidmodeparam -->
**分類:** numeric 応答
**numeric:** 696
**名前:** ERR_INVALIDMODEPARAM
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#errinvalidmodeparam-696

### 書式

```
"<client> <target chan/user> <mode char> <parameter> :<description>"
```

### 引数

- `"<client> <target chan/user> <mode char> <parameter> :<description>"`

### 説明

Indicates that there was a problem with a mode parameter. Replaces various implementation-specific mode-specific numerics.

### 原典間の違い

RFC 1459 と RFC 2812 の numeric 一覧にはこの名前はありません（modern または IRCv3 で定義された numeric です）。

### 使用例

原典に記述例はありません。

### 関連項目

- なし

---

## RPL_HELPSTART (704)
<!-- slug: num-704-rpl_helpstart -->
**分類:** numeric 応答
**numeric:** 704
**名前:** RPL_HELPSTART
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#rplhelpstart-704

### 書式

```
"<client> <subject> :<first line of help section>"
```

### 引数

- `"<client> <subject> :<first line of help section>"`

### 説明

Indicates the start of a reply to a `HELP` command.
The text used in the last parameter of this message may vary, and SHOULD be displayed as-is by IRC clients to their users; possibly emphasized as the title of the help section.

The `<subject>` MUST be the one requested by the client, but may be casefolded; unless it would be an invalid parameter, in which case it MUST be `*`.

### 原典間の違い

RFC 1459 と RFC 2812 の numeric 一覧にはこの名前はありません（modern または IRCv3 で定義された numeric です）。

### 使用例

原典に記述例はありません。

### 関連項目

- HELP コマンド（コマンド）

---

## RPL_HELPTXT (705)
<!-- slug: num-705-rpl_helptxt -->
**分類:** numeric 応答
**numeric:** 705
**名前:** RPL_HELPTXT
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#rplhelptxt-705

### 書式

```
"<client> <subject> :<line of help text>"
```

### 引数

- `"<client> <subject> :<line of help text>"`

### 説明

Returns a line of `HELP` text to the client. Lines MAY be wrapped to a certain line length by the server. Note that the final line MUST be a `RPL_ENDOFHELP` `(706)` numeric.

The `<subject>` MUST be the one requested by the client, but may be casefolded; unless it would be an invalid parameter, in which case it MUST be `*`.

### 原典間の違い

RFC 1459 と RFC 2812 の numeric 一覧にはこの名前はありません（modern または IRCv3 で定義された numeric です）。

### 使用例

原典に記述例はありません。

### 関連項目

- HELP コマンド（コマンド）

---

## RPL_ENDOFHELP (706)
<!-- slug: num-706-rpl_endofhelp -->
**分類:** numeric 応答
**numeric:** 706
**名前:** RPL_ENDOFHELP
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#rplendofhelp-706

### 書式

```
"<client> <subject> :<last line of help text>"
```

### 引数

- `"<client> <subject> :<last line of help text>"`

### 説明

Returns the final `HELP` line to the client.

The `<subject>` MUST be the one requested by the client, but may be casefolded; unless it would be an invalid parameter, in which case it MUST be `*`.

### 原典間の違い

RFC 1459 と RFC 2812 の numeric 一覧にはこの名前はありません（modern または IRCv3 で定義された numeric です）。

### 使用例

原典に記述例はありません。

### 関連項目

- HELP コマンド（コマンド）

---

## ERR_NOPRIVS (723)
<!-- slug: num-723-err_noprivs -->
**分類:** numeric 応答
**numeric:** 723
**名前:** ERR_NOPRIVS
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#errnoprivs-723

### 書式

```
  "<client> <priv> :Insufficient oper privileges."
```

### 引数

- `"<client> <priv> :Insufficient oper privileges."`

### 説明

Sent by a server to alert an IRC operator that they they do not have the specific operator privilege required by this server/network to perform the command or action they requested. The text used in the last param of this message may vary.

`<priv>` is a string that has meaning in the server software, and allows an operator the privileges to perform certain commands or actions. These strings are server-defined and may refer to one or multiple commands or actions that may be performed by IRC operators.

Examples of the sorts of privilege strings used by server software today include: `kline`, `dline`, `unkline`, `kill`, `kill:remote`, `die`, `remoteban`, `connect`, `connect:remote`, `rehash`.

### 原典間の違い

RFC 1459 と RFC 2812 の numeric 一覧にはこの名前はありません（modern または IRCv3 で定義された numeric です）。

### 使用例

原典に記述例はありません。

### 関連項目

- なし

---

## RPL_LOGGEDIN (900)
<!-- slug: num-900-rpl_loggedin -->
**分類:** numeric 応答
**numeric:** 900
**名前:** RPL_LOGGEDIN
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#rplloggedin-900

### 書式

```
  "<client> <nick>!<user>@<host> <account> :You are now logged in as <username>"
```

### 引数

- `"<client> <nick>!<user>@<host> <account> :You are now logged in as <username>"`

### 説明

This numeric indicates that the client was logged into the specified account (whether by SASL authentication or otherwise). For more information on this numeric, see the IRCv3 `sasl-3.1` extension.

The text used in the last param of this message varies wildly.

### 原典間の違い

RFC 1459 と RFC 2812 の numeric 一覧にはこの名前はありません（modern または IRCv3 で定義された numeric です）。

### 使用例

原典に記述例はありません。

### 関連項目

- AUTHENTICATE コマンド（コマンド）

---

## RPL_LOGGEDOUT (901)
<!-- slug: num-901-rpl_loggedout -->
**分類:** numeric 応答
**numeric:** 901
**名前:** RPL_LOGGEDOUT
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#rplloggedout-901

### 書式

```
  "<client> <nick>!<user>@<host> :You are now logged out"
```

### 引数

- `"<client> <nick>!<user>@<host> :You are now logged out"`

### 説明

This numeric indicates that the client was logged out of their account. For more information on this numeric, see the IRCv3 `sasl-3.1` extension.

The text used in the last param of this message varies wildly.

### 原典間の違い

RFC 1459 と RFC 2812 の numeric 一覧にはこの名前はありません（modern または IRCv3 で定義された numeric です）。

### 使用例

原典に記述例はありません。

### 関連項目

- なし

---

## ERR_NICKLOCKED (902)
<!-- slug: num-902-err_nicklocked -->
**分類:** numeric 応答
**numeric:** 902
**名前:** ERR_NICKLOCKED
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#errnicklocked-902

### 書式

```
  "<client> :You must use a nick assigned to you"
```

### 引数

- `"<client> :You must use a nick assigned to you"`

### 説明

This numeric indicates that SASL authentication failed because the account is currently locked out, held, or otherwise administratively made unavailable. For more information on this numeric, see the IRCv3 `sasl-3.1` extension.

The text used in the last param of this message varies wildly.

### 原典間の違い

RFC 1459 と RFC 2812 の numeric 一覧にはこの名前はありません（modern または IRCv3 で定義された numeric です）。

### 使用例

原典に記述例はありません。

### 関連項目

- AUTHENTICATE コマンド（コマンド）

---

## RPL_SASLSUCCESS (903)
<!-- slug: num-903-rpl_saslsuccess -->
**分類:** numeric 応答
**numeric:** 903
**名前:** RPL_SASLSUCCESS
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#rplsaslsuccess-903

### 書式

```
  "<client> :SASL authentication successful"
```

### 引数

- `"<client> :SASL authentication successful"`

### 説明

This numeric indicates that SASL authentication was completed successfully, and is normally sent along with `RPL_LOGGEDIN` `(900)`. For more information on this numeric, see the IRCv3 `sasl-3.1` extension.

The text used in the last param of this message varies wildly.

### 原典間の違い

RFC 1459 と RFC 2812 の numeric 一覧にはこの名前はありません（modern または IRCv3 で定義された numeric です）。

### 使用例

原典に記述例はありません。

### 関連項目

- AUTHENTICATE コマンド（コマンド）
- RPL_LOGGEDIN (900)（numeric 応答）

---

## ERR_SASLFAIL (904)
<!-- slug: num-904-err_saslfail -->
**分類:** numeric 応答
**numeric:** 904
**名前:** ERR_SASLFAIL
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#errsaslfail-904

### 書式

```
  "<client> :SASL authentication failed"
```

### 引数

- `"<client> :SASL authentication failed"`

### 説明

This numeric indicates that SASL authentication failed because of invalid credentials or other errors not explicitly mentioned by other numerics. For more information on this numeric, see the IRCv3 `sasl-3.1` extension.

The text used in the last param of this message varies wildly.

### 原典間の違い

RFC 1459 と RFC 2812 の numeric 一覧にはこの名前はありません（modern または IRCv3 で定義された numeric です）。

### 使用例

原典に記述例はありません。

### 関連項目

- AUTHENTICATE コマンド（コマンド）

---

## ERR_SASLTOOLONG (905)
<!-- slug: num-905-err_sasltoolong -->
**分類:** numeric 応答
**numeric:** 905
**名前:** ERR_SASLTOOLONG
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#errsasltoolong-905

### 書式

```
  "<client> :SASL message too long"
```

### 引数

- `"<client> :SASL message too long"`

### 説明

This numeric indicates that SASL authentication failed because the `AUTHENTICATE` command sent by the client was too long (i.e. the parameter was longer than 400 bytes). For more information on this numeric, see the IRCv3 `sasl-3.1` extension.

The text used in the last param of this message varies wildly.

### 原典間の違い

RFC 1459 と RFC 2812 の numeric 一覧にはこの名前はありません（modern または IRCv3 で定義された numeric です）。

### 使用例

原典に記述例はありません。

### 関連項目

- AUTHENTICATE コマンド（コマンド）

---

## ERR_SASLABORTED (906)
<!-- slug: num-906-err_saslaborted -->
**分類:** numeric 応答
**numeric:** 906
**名前:** ERR_SASLABORTED
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#errsaslaborted-906

### 書式

```
  "<client> :SASL authentication aborted"
```

### 引数

- `"<client> :SASL authentication aborted"`

### 説明

This numeric indicates that SASL authentication failed because the client sent an `AUTHENTICATE` command with the parameter `('*', 0x2A)`. For more information on this numeric, see the IRCv3 `sasl-3.1` extension.

The text used in the last param of this message varies wildly.

### 原典間の違い

RFC 1459 と RFC 2812 の numeric 一覧にはこの名前はありません（modern または IRCv3 で定義された numeric です）。

### 使用例

原典に記述例はありません。

### 関連項目

- AUTHENTICATE コマンド（コマンド）

---

## ERR_SASLALREADY (907)
<!-- slug: num-907-err_saslalready -->
**分類:** numeric 応答
**numeric:** 907
**名前:** ERR_SASLALREADY
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#errsaslalready-907

### 書式

```
  "<client> :You have already authenticated using SASL"
```

### 引数

- `"<client> :You have already authenticated using SASL"`

### 説明

This numeric indicates that SASL authentication failed because the client has already authenticated using SASL and reauthentication is not available or has been administratively disabled. For more information on this numeric, see the IRCv3 `sasl-3.1` and `sasl-3.2` extensions.

The text used in the last param of this message varies wildly.

### 原典間の違い

RFC 1459 と RFC 2812 の numeric 一覧にはこの名前はありません（modern または IRCv3 で定義された numeric です）。

### 使用例

原典に記述例はありません。

### 関連項目

- AUTHENTICATE コマンド（コマンド）

---

## RPL_SASLMECHS (908)
<!-- slug: num-908-rpl_saslmechs -->
**分類:** numeric 応答
**numeric:** 908
**名前:** RPL_SASLMECHS
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#rplsaslmechs-908

### 書式

```
  "<client> <mechanisms> :are available SASL mechanisms"
```

### 引数

- `"<client> <mechanisms> :are available SASL mechanisms"`

### 説明

This numeric specifies the mechanisms supported for SASL authentication. `<mechanisms>` is a list of SASL mechanisms, delimited by a comma `(',', 0x2C)`. For more information on this numeric, see the IRCv3 `sasl-3.1` extension.

IRCv3.2 also specifies this information in the `sasl` client capability value. For more information on this, see the IRCv3 `sasl-3.2` extension.

The text used in the last param of this message varies wildly.

### 原典間の違い

RFC 1459 と RFC 2812 の numeric 一覧にはこの名前はありません（modern または IRCv3 で定義された numeric です）。

### 使用例

原典に記述例はありません。

### 関連項目

- AUTHENTICATE コマンド（コマンド）

---

## ERR_ALREADYREGISTRED (462)
<!-- slug: num-462-err_alreadyregistred -->
**分類:** numeric 応答
**numeric:** 462
**名前:** ERR_ALREADYREGISTRED
**出典:** RFC 1459 / RFC 2812 のみ（modern 本体に無い）
**出典:** RFC 1459 https://www.rfc-editor.org/rfc/rfc1459.txt、RFC 2812 https://www.rfc-editor.org/rfc/rfc2812.txt

### 書式

```
":You may not reregister"
```

### 引数

- `":You may not reregister"`

### 説明

#### RFC 1459 の記述（462 ERR_ALREADYREGISTRED）

- Returned by the server to any link which tries to change part of the registered details (such as password or user details from second USER message).

#### RFC 2812 の記述（462 ERR_ALREADYREGISTRED）

- Returned by the server to any link which tries to change part of the registered details (such as password or user details from second USER message).

### 使用例

原典に記述例はありません。

### 関連項目

- Obsolete Numerics（付録）（基盤・書式・接続登録）

---

## ERR_BADMASK (415)
<!-- slug: num-415-err_badmask -->
**分類:** numeric 応答
**numeric:** 415
**名前:** ERR_BADMASK
**出典:** RFC 1459 / RFC 2812 のみ（modern 本体に無い）
**出典:** RFC 2812 https://www.rfc-editor.org/rfc/rfc2812.txt

### 書式

```
"<mask> :Bad Server/host mask"
```

### 引数

- `"<mask> :Bad Server/host mask"`

### 説明

#### RFC 2812 の記述（415 ERR_BADMASK）

- 412 - 415 are returned by PRIVMSG to indicate that the message wasn't delivered for some reason. ERR_NOTOPLEVEL and ERR_WILDTOPLEVEL are errors that are returned when an invalid use of "PRIVMSG $<server>" or "PRIVMSG #<host>" is attempted.

### 使用例

原典に記述例はありません。

### 関連項目

- Obsolete Numerics（付録）（基盤・書式・接続登録）

---

## ERR_BANLISTFULL (478)
<!-- slug: num-478-err_banlistfull -->
**分類:** numeric 応答
**numeric:** 478
**名前:** ERR_BANLISTFULL
**出典:** RFC 1459 / RFC 2812 のみ（modern 本体に無い）
**出典:** RFC 2812 https://www.rfc-editor.org/rfc/rfc2812.txt

### 書式

```
"<channel> <char> :Channel list is full"
```

### 引数

- `"<channel> <char> :Channel list is full"`

### 説明

#### RFC 2812 の記述（478 ERR_BANLISTFULL）
この項目の原典節には「書式」欄に示した文字列のほかに独立した説明文はありません（書式文字列が原典の定義です）。

### 使用例

原典に記述例はありません。

### 関連項目

- Obsolete Numerics（付録）（基盤・書式・接続登録）

---

## ERR_FILEERROR (424)
<!-- slug: num-424-err_fileerror -->
**分類:** numeric 応答
**numeric:** 424
**名前:** ERR_FILEERROR
**出典:** RFC 1459 / RFC 2812 のみ（modern 本体に無い）
**出典:** RFC 1459 https://www.rfc-editor.org/rfc/rfc1459.txt、RFC 2812 https://www.rfc-editor.org/rfc/rfc2812.txt

### 書式

```
":File error doing <file op> on <file>"
```

### 引数

- `":File error doing <file op> on <file>"`

### 説明

#### RFC 1459 の記述（424 ERR_FILEERROR）
Oikarinen & Reed [Page 44]

RFC 1459 Internet Relay Chat Protocol May 1993

- Generic error message used to report a failed file operation during the processing of a message.

#### RFC 2812 の記述（424 ERR_FILEERROR）

- Generic error message used to report a failed file operation during the processing of a message.

### 使用例

原典に記述例はありません。

### 関連項目

- Obsolete Numerics（付録）（基盤・書式・接続登録）

---

## ERR_KEYSET (467)
<!-- slug: num-467-err_keyset -->
**分類:** numeric 応答
**numeric:** 467
**名前:** ERR_KEYSET
**出典:** RFC 1459 / RFC 2812 のみ（modern 本体に無い）
**出典:** RFC 1459 https://www.rfc-editor.org/rfc/rfc1459.txt、RFC 2812 https://www.rfc-editor.org/rfc/rfc2812.txt

### 書式

```
"<channel> :Channel key already set"
```

### 引数

- `"<channel> :Channel key already set"`

### 説明

#### RFC 1459 の記述（467 ERR_KEYSET）

#### RFC 2812 の記述（467 ERR_KEYSET）
この項目の原典節には「書式」欄に示した文字列のほかに独立した説明文はありません（書式文字列が原典の定義です）。

### 使用例

原典に記述例はありません。

### 関連項目

- Obsolete Numerics（付録）（基盤・書式・接続登録）

---

## ERR_NOADMININFO (423)
<!-- slug: num-423-err_noadmininfo -->
**分類:** numeric 応答
**numeric:** 423
**名前:** ERR_NOADMININFO
**出典:** RFC 1459 / RFC 2812 のみ（modern 本体に無い）
**出典:** RFC 1459 https://www.rfc-editor.org/rfc/rfc1459.txt、RFC 2812 https://www.rfc-editor.org/rfc/rfc2812.txt

### 書式

```
"<server> :No administrative info available"
```

### 引数

- `"<server> :No administrative info available"`

### 説明

#### RFC 1459 の記述（423 ERR_NOADMININFO）

- Returned by a server in response to an ADMIN message when there is an error in finding the appropriate information.

#### RFC 2812 の記述（423 ERR_NOADMININFO）

- Returned by a server in response to an ADMIN message when there is an error in finding the appropriate information.

### 使用例

原典に記述例はありません。

### 関連項目

- Obsolete Numerics（付録）（基盤・書式・接続登録）

---

## ERR_NOCHANMODES (477)
<!-- slug: num-477-err_nochanmodes -->
**分類:** numeric 応答
**numeric:** 477
**名前:** ERR_NOCHANMODES
**出典:** RFC 1459 / RFC 2812 のみ（modern 本体に無い）
**出典:** RFC 2812 https://www.rfc-editor.org/rfc/rfc2812.txt

### 書式

```
"<channel> :Channel doesn't support modes"
```

### 引数

- `"<channel> :Channel doesn't support modes"`

### 説明

#### RFC 2812 の記述（477 ERR_NOCHANMODES）
この項目の原典節には「書式」欄に示した文字列のほかに独立した説明文はありません（書式文字列が原典の定義です）。

### 使用例

原典に記述例はありません。

### 関連項目

- Obsolete Numerics（付録）（基盤・書式・接続登録）

---

## ERR_NOLOGIN (444)
<!-- slug: num-444-err_nologin -->
**分類:** numeric 応答
**numeric:** 444
**名前:** ERR_NOLOGIN
**出典:** RFC 1459 / RFC 2812 のみ（modern 本体に無い）
**出典:** RFC 1459 https://www.rfc-editor.org/rfc/rfc1459.txt、RFC 2812 https://www.rfc-editor.org/rfc/rfc2812.txt

### 書式

```
"<user> :User not logged in"
```

### 引数

- `"<user> :User not logged in"`

### 説明

#### RFC 1459 の記述（444 ERR_NOLOGIN）

- Returned by the summon after a SUMMON command for a user was unable to be performed since they were not logged in.

#### RFC 2812 の記述（444 ERR_NOLOGIN）

- Returned by the summon after a SUMMON command for a user was unable to be performed since they were not logged in.

### 使用例

原典に記述例はありません。

### 関連項目

- Obsolete Numerics（付録）（基盤・書式・接続登録）

---

## ERR_NOPERMFORHOST (463)
<!-- slug: num-463-err_nopermforhost -->
**分類:** numeric 応答
**numeric:** 463
**名前:** ERR_NOPERMFORHOST
**出典:** RFC 1459 / RFC 2812 のみ（modern 本体に無い）
**出典:** RFC 1459 https://www.rfc-editor.org/rfc/rfc1459.txt、RFC 2812 https://www.rfc-editor.org/rfc/rfc2812.txt

### 書式

```
":Your host isn't among the privileged"
```

### 引数

- `":Your host isn't among the privileged"`

### 説明

#### RFC 1459 の記述（463 ERR_NOPERMFORHOST）

- Returned to a client which attempts to register with a server which does not been setup to allow connections from the host the attempted connection is tried.

#### RFC 2812 の記述（463 ERR_NOPERMFORHOST）

- Returned to a client which attempts to register with a server which does not been setup to allow connections from the host the attempted connection is tried.

### 使用例

原典に記述例はありません。

### 関連項目

- Obsolete Numerics（付録）（基盤・書式・接続登録）

---

## ERR_NOSERVICEHOST (492)
<!-- slug: num-492-err_noservicehost -->
**分類:** numeric 応答
**numeric:** 492
**名前:** ERR_NOSERVICEHOST
**出典:** RFC 1459 / RFC 2812 のみ（modern 本体に無い）
**出典:** RFC 1459 https://www.rfc-editor.org/rfc/rfc1459.txt、RFC 2812 https://www.rfc-editor.org/rfc/rfc2812.txt

### 書式

```
"ERR_NOSERVICEHOST (492)"
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

#### RFC 1459 の記述（492 ERR_NOSERVICEHOST）
7. Client and server authentication

Clients and servers are both subject to the same level of authentication. For both, an IP number to hostname lookup (and reverse check on this) is performed for all connections made to the server. Both connections are then subject to a password check (if there is a password set for that connection). These checks are possible on all connections although the password check is only commonly used with servers.

An additional check that is becoming of more and more common is that of the username responsible for making the connection. Finding the username of the other end of the connection typically involves connecting to an authentication server such as IDENT as described in RFC 1413.

Given that without passwords it is not easy to reliably determine who is on the other end of a network connection, use of passwords is strongly recommended on inter-server connections in addition to any other measures such as using an ident server.

8. Current implementations

The only current implementation of this protocol is the IRC server, version 2.8. Earlier versions may implement some or all of the commands described by this document with NOTICE messages replacing

#### RFC 2812 の記述（492 ERR_NOSERVICEHOST）
6. Current implementations

The IRC software, version 2.10 is the only complete implementation of the IRC protocol (client and server). Because of the small amount of changes in the client protocol since the publication of RFC 1459 [IRC], implementations that follow it are likely to be compliant with this protocol or to require a small amount of changes to reach compliance.

7. Current problems

There are a number of recognized problems with the IRC Client Protocol, and more generally with the IRC Server Protocol. In order to preserve backward compatibility with old clients, this protocol has almost not evolved since the publication of RFC 1459 [IRC].

### 使用例

原典に記述例はありません。

### 関連項目

- Obsolete Numerics（付録）（基盤・書式・接続登録）

---

## ERR_NOSUCHSERVICE (408)
<!-- slug: num-408-err_nosuchservice -->
**分類:** numeric 応答
**numeric:** 408
**名前:** ERR_NOSUCHSERVICE
**出典:** RFC 1459 / RFC 2812 のみ（modern 本体に無い）
**出典:** RFC 2812 https://www.rfc-editor.org/rfc/rfc2812.txt

### 書式

```
"<service name> :No such service"
```

### 引数

- `"<service name> :No such service"`

### 説明

#### RFC 2812 の記述（408 ERR_NOSUCHSERVICE）

- Returned to a client which is attempting to send a SQUERY to a service which does not exist.

### 使用例

原典に記述例はありません。

### 関連項目

- Obsolete Numerics（付録）（基盤・書式・接続登録）

---

## ERR_NOTOPLEVEL (413)
<!-- slug: num-413-err_notoplevel -->
**分類:** numeric 応答
**numeric:** 413
**名前:** ERR_NOTOPLEVEL
**出典:** RFC 1459 / RFC 2812 のみ（modern 本体に無い）
**出典:** RFC 1459 https://www.rfc-editor.org/rfc/rfc1459.txt、RFC 2812 https://www.rfc-editor.org/rfc/rfc2812.txt

### 書式

```
"<mask> :No toplevel domain specified"
```

### 引数

- `"<mask> :No toplevel domain specified"`

### 説明

#### RFC 1459 の記述（413 ERR_NOTOPLEVEL）

#### RFC 2812 の記述（413 ERR_NOTOPLEVEL）
この項目の原典節には「書式」欄に示した文字列のほかに独立した説明文はありません（書式文字列が原典の定義です）。

### 使用例

原典に記述例はありません。

### 関連項目

- Obsolete Numerics（付録）（基盤・書式・接続登録）

---

## ERR_RESTRICTED (484)
<!-- slug: num-484-err_restricted -->
**分類:** numeric 応答
**numeric:** 484
**名前:** ERR_RESTRICTED
**出典:** RFC 1459 / RFC 2812 のみ（modern 本体に無い）
**出典:** RFC 2812 https://www.rfc-editor.org/rfc/rfc2812.txt

### 書式

```
":Your connection is restricted!"
```

### 引数

- `":Your connection is restricted!"`

### 説明

#### RFC 2812 の記述（484 ERR_RESTRICTED）

- Sent by the server to a user upon connection to indicate the restricted nature of the connection (user mode "+r").

### 使用例

原典に記述例はありません。

### 関連項目

- Obsolete Numerics（付録）（基盤・書式・接続登録）

---

## ERR_SUMMONDISABLED (445)
<!-- slug: num-445-err_summondisabled -->
**分類:** numeric 応答
**numeric:** 445
**名前:** ERR_SUMMONDISABLED
**出典:** RFC 1459 / RFC 2812 のみ（modern 本体に無い）
**出典:** RFC 1459 https://www.rfc-editor.org/rfc/rfc1459.txt、RFC 2812 https://www.rfc-editor.org/rfc/rfc2812.txt

### 書式

```
":SUMMON has been disabled"
```

### 引数

- `":SUMMON has been disabled"`

### 説明

#### RFC 1459 の記述（445 ERR_SUMMONDISABLED）

- Returned as a response to the SUMMON command.  Must be returned by any server which does not implement it.

#### RFC 2812 の記述（445 ERR_SUMMONDISABLED）

- Returned as a response to the SUMMON command.  MUST be returned by any server which doesn't implement it.

### 使用例

原典に記述例はありません。

### 関連項目

- Obsolete Numerics（付録）（基盤・書式・接続登録）

---

## ERR_TOOMANYTARGETS (407)
<!-- slug: num-407-err_toomanytargets -->
**分類:** numeric 応答
**numeric:** 407
**名前:** ERR_TOOMANYTARGETS
**出典:** RFC 1459 / RFC 2812 のみ（modern 本体に無い）
**出典:** RFC 1459 https://www.rfc-editor.org/rfc/rfc1459.txt、RFC 2812 https://www.rfc-editor.org/rfc/rfc2812.txt

### 書式

```
"<target> :Duplicate recipients. No message \
```

### 引数

- `"<target> :Duplicate recipients. No message \`

### 説明

#### RFC 1459 の記述（407 ERR_TOOMANYTARGETS）
Oikarinen & Reed [Page 43]

RFC 1459 Internet Relay Chat Protocol May 1993

delivered"

- Returned to a client which is attempting to send a PRIVMSG/NOTICE using the user@host destination format and for a user@host which has several occurrences.

#### RFC 2812 の記述（407 ERR_TOOMANYTARGETS）

- Returned to a client which is attempting to send a PRIVMSG/NOTICE using the user@host destination format and for a user@host which has several occurrences.

- Returned to a client which trying to send a PRIVMSG/NOTICE to too many recipients.

- Returned to a client which is attempting to JOIN a safe channel using the shortname when there are more than one such channel.

### 使用例

原典に記述例はありません。

### 関連項目

- Obsolete Numerics（付録）（基盤・書式・接続登録）

---

## ERR_UNAVAILRESOURCE (437)
<!-- slug: num-437-err_unavailresource -->
**分類:** numeric 応答
**numeric:** 437
**名前:** ERR_UNAVAILRESOURCE
**出典:** RFC 1459 / RFC 2812 のみ（modern 本体に無い）
**出典:** RFC 2812 https://www.rfc-editor.org/rfc/rfc2812.txt

### 書式

```
"<nick/channel> :Nick/channel is temporarily unavailable"
```

### 引数

- `"<nick/channel> :Nick/channel is temporarily unavailable"`

### 説明

#### RFC 2812 の記述（437 ERR_UNAVAILRESOURCE）

- Returned by a server to a user trying to join a channel currently blocked by the channel delay mechanism.

- Returned by a server to a user trying to change nickname when the desired nickname is blocked by the nick delay mechanism.

### 使用例

原典に記述例はありません。

### 関連項目

- Obsolete Numerics（付録）（基盤・書式・接続登録）

---

## ERR_UNIQOPPRIVSNEEDED (485)
<!-- slug: num-485-err_uniqopprivsneeded -->
**分類:** numeric 応答
**numeric:** 485
**名前:** ERR_UNIQOPPRIVSNEEDED
**出典:** RFC 1459 / RFC 2812 のみ（modern 本体に無い）
**出典:** RFC 2812 https://www.rfc-editor.org/rfc/rfc2812.txt

### 書式

```
":You're not the original channel operator"
```

### 引数

- `":You're not the original channel operator"`

### 説明

#### RFC 2812 の記述（485 ERR_UNIQOPPRIVSNEEDED）

- Any MODE requiring "channel creator" privileges MUST return this error if the client making the attempt is not a chanop on the specified channel.

### 使用例

原典に記述例はありません。

### 関連項目

- Obsolete Numerics（付録）（基盤・書式・接続登録）

---

## ERR_USERSDISABLED (446)
<!-- slug: num-446-err_usersdisabled -->
**分類:** numeric 応答
**numeric:** 446
**名前:** ERR_USERSDISABLED
**出典:** RFC 1459 / RFC 2812 のみ（modern 本体に無い）
**出典:** RFC 1459 https://www.rfc-editor.org/rfc/rfc1459.txt、RFC 2812 https://www.rfc-editor.org/rfc/rfc2812.txt

### 書式

```
":USERS has been disabled"
```

### 引数

- `":USERS has been disabled"`

### 説明

#### RFC 1459 の記述（446 ERR_USERSDISABLED）

- Returned as a response to the USERS command.  Must be returned by any server which does not implement it.

#### RFC 2812 の記述（446 ERR_USERSDISABLED）

- Returned as a response to the USERS command.  MUST be returned by any server which does not implement it.

### 使用例

原典に記述例はありません。

### 関連項目

- Obsolete Numerics（付録）（基盤・書式・接続登録）

---

## ERR_WILDTOPLEVEL (414)
<!-- slug: num-414-err_wildtoplevel -->
**分類:** numeric 応答
**numeric:** 414
**名前:** ERR_WILDTOPLEVEL
**出典:** RFC 1459 / RFC 2812 のみ（modern 本体に無い）
**出典:** RFC 1459 https://www.rfc-editor.org/rfc/rfc1459.txt、RFC 2812 https://www.rfc-editor.org/rfc/rfc2812.txt

### 書式

```
"<mask> :Wildcard in toplevel domain"
```

### 引数

- `"<mask> :Wildcard in toplevel domain"`

### 説明

#### RFC 1459 の記述（414 ERR_WILDTOPLEVEL）

- 412 - 414 are returned by PRIVMSG to indicate that the message wasn't delivered for some reason. ERR_NOTOPLEVEL and ERR_WILDTOPLEVEL are errors that are returned when an invalid use of "PRIVMSG $<server>" or "PRIVMSG #<host>" is attempted.

#### RFC 2812 の記述（414 ERR_WILDTOPLEVEL）

### 使用例

原典に記述例はありません。

### 関連項目

- Obsolete Numerics（付録）（基盤・書式・接続登録）

---

## ERR_YOUWILLBEBANNED (466)
<!-- slug: num-466-err_youwillbebanned -->
**分類:** numeric 応答
**numeric:** 466
**名前:** ERR_YOUWILLBEBANNED
**出典:** RFC 1459 / RFC 2812 のみ（modern 本体に無い）
**出典:** RFC 2812 https://www.rfc-editor.org/rfc/rfc2812.txt

### 書式

```
"ERR_YOUWILLBEBANNED (466)"
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

#### RFC 2812 の記述（466 ERR_YOUWILLBEBANNED）

- Sent by a server to a user to inform that access to the server will soon be denied.

### 使用例

原典に記述例はありません。

### 関連項目

- Obsolete Numerics（付録）（基盤・書式・接続登録）

---

## RPL_ENDOFUSERS (394)
<!-- slug: num-394-rpl_endofusers -->
**分類:** numeric 応答
**numeric:** 394
**名前:** RPL_ENDOFUSERS
**出典:** RFC 1459 / RFC 2812 のみ（modern 本体に無い）
**出典:** RFC 1459 https://www.rfc-editor.org/rfc/rfc1459.txt、RFC 2812 https://www.rfc-editor.org/rfc/rfc2812.txt

### 書式

```
":End of users"
```

### 引数

- `":End of users"`

### 説明

#### RFC 1459 の記述（394 RPL_ENDOFUSERS）

#### RFC 2812 の記述（394 RPL_ENDOFUSERS）
この項目の原典節には「書式」欄に示した文字列のほかに独立した説明文はありません（書式文字列が原典の定義です）。

### 使用例

原典に記述例はありません。

### 関連項目

- Obsolete Numerics（付録）（基盤・書式・接続登録）

---

## RPL_ISON (303)
<!-- slug: num-303-rpl_ison -->
**分類:** numeric 応答
**numeric:** 303
**名前:** RPL_ISON
**出典:** RFC 1459 / RFC 2812 のみ（modern 本体に無い）
**出典:** RFC 1459 https://www.rfc-editor.org/rfc/rfc1459.txt、RFC 2812 https://www.rfc-editor.org/rfc/rfc2812.txt

### 書式

```
":[<nick> {<space><nick>}]"
```

### 引数

- `":[<nick> {<space><nick>}]"`

### 説明

#### RFC 1459 の記述（303 RPL_ISON）

- Reply format used by ISON to list replies to the query list.

#### RFC 2812 の記述（303 RPL_ISON）

- Reply format used by ISON to list replies to the query list.

### 使用例

原典に記述例はありません。

### 関連項目

- Obsolete Numerics（付録）（基盤・書式・接続登録）

---

## RPL_MYPORTIS (384)
<!-- slug: num-384-rpl_myportis -->
**分類:** numeric 応答
**numeric:** 384
**名前:** RPL_MYPORTIS
**出典:** RFC 1459 / RFC 2812 のみ（modern 本体に無い）
**出典:** RFC 2812 https://www.rfc-editor.org/rfc/rfc2812.txt

### 書式

```
"RPL_MYPORTIS (384)"
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

#### RFC 2812 の記述（384 RPL_MYPORTIS）
213 RPL_STATSCLINE 214 RPL_STATSNLINE 215 RPL_STATSILINE 216 RPL_STATSKLINE 217 RPL_STATSQLINE 218 RPL_STATSYLINE 240 RPL_STATSVLINE 241 RPL_STATSLLINE 244 RPL_STATSHLINE 244 RPL_STATSSLINE 246 RPL_STATSPING 247 RPL_STATSBLINE

### 使用例

原典に記述例はありません。

### 関連項目

- Obsolete Numerics（付録）（基盤・書式・接続登録）

---

## RPL_NOUSERS (395)
<!-- slug: num-395-rpl_nousers -->
**分類:** numeric 応答
**numeric:** 395
**名前:** RPL_NOUSERS
**出典:** RFC 1459 / RFC 2812 のみ（modern 本体に無い）
**出典:** RFC 1459 https://www.rfc-editor.org/rfc/rfc1459.txt、RFC 2812 https://www.rfc-editor.org/rfc/rfc2812.txt

### 書式

```
":Nobody logged in"
```

### 引数

- `":Nobody logged in"`

### 説明

#### RFC 1459 の記述（395 RPL_NOUSERS）

- If the USERS message is handled by a server, the replies RPL_USERSTART, RPL_USERS, RPL_ENDOFUSERS and RPL_NOUSERS are used.  RPL_USERSSTART must be sent first, following by either a sequence of RPL_USERS or a single RPL_NOUSER.  Following this is RPL_ENDOFUSERS.

#### RFC 2812 の記述（395 RPL_NOUSERS）

- If the USERS message is handled by a server, the replies RPL_USERSTART, RPL_USERS, RPL_ENDOFUSERS and RPL_NOUSERS are used.  RPL_USERSSTART MUST be sent first, following by either a sequence of RPL_USERS or a single RPL_NOUSER.  Following this is RPL_ENDOFUSERS.

### 使用例

原典に記述例はありません。

### 関連項目

- Obsolete Numerics（付録）（基盤・書式・接続登録）

---

## RPL_SERVICE (233)
<!-- slug: num-233-rpl_service -->
**分類:** numeric 応答
**numeric:** 233
**名前:** RPL_SERVICE
**出典:** RFC 1459 / RFC 2812 のみ（modern 本体に無い）
**出典:** RFC 2812 https://www.rfc-editor.org/rfc/rfc2812.txt

### 書式

```
"RPL_SERVICE (233)"
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

#### RFC 2812 の記述（233 RPL_SERVICE）
300 RPL_NONE 316 RPL_WHOISCHANOP 361 RPL_KILLDONE 362 RPL_CLOSING 363 RPL_CLOSEEND 373 RPL_INFOSTART

### 使用例

原典に記述例はありません。

### 関連項目

- Obsolete Numerics（付録）（基盤・書式・接続登録）

---

## RPL_SERVLIST (234)
<!-- slug: num-234-rpl_servlist -->
**分類:** numeric 応答
**numeric:** 234
**名前:** RPL_SERVLIST
**出典:** RFC 1459 / RFC 2812 のみ（modern 本体に無い）
**出典:** RFC 2812 https://www.rfc-editor.org/rfc/rfc2812.txt

### 書式

```
"<name> <server> <mask> <type> <hopcount> <info>"
```

### 引数

- `"<name> <server> <mask> <type> <hopcount> <info>"`

### 説明

#### RFC 2812 の記述（234 RPL_SERVLIST）
Kalt Informational [Page 51]

RFC 2812 Internet Relay Chat: Client Protocol April 2000

### 使用例

原典に記述例はありません。

### 関連項目

- Obsolete Numerics（付録）（基盤・書式・接続登録）

---

## RPL_SERVLISTEND (235)
<!-- slug: num-235-rpl_servlistend -->
**分類:** numeric 応答
**numeric:** 235
**名前:** RPL_SERVLISTEND
**出典:** RFC 1459 / RFC 2812 のみ（modern 本体に無い）
**出典:** RFC 1459 https://www.rfc-editor.org/rfc/rfc1459.txt、RFC 2812 https://www.rfc-editor.org/rfc/rfc2812.txt

### 書式

```
"<mask> <type> :End of service listing"
```

### 引数

- `"<mask> <type> :End of service listing"`

### 説明

#### RFC 1459 の記述（235 RPL_SERVLISTEND）
316 RPL_WHOISCHANOP 361 RPL_KILLDONE 362 RPL_CLOSING 363 RPL_CLOSEEND 373 RPL_INFOSTART 384 RPL_MYPORTIS 466 ERR_YOUWILLBEBANNED 476 ERR_BADCHANMASK

#### RFC 2812 の記述（235 RPL_SERVLISTEND）

- When listing services in reply to a SERVLIST message, a server is required to send the list back using the RPL_SERVLIST and RPL_SERVLISTEND messages.  A separate RPL_SERVLIST is sent for each service.  After the services have been listed (or if none present) a RPL_SERVLISTEND MUST be sent.

### 使用例

原典に記述例はありません。

### 関連項目

- Obsolete Numerics（付録）（基盤・書式・接続登録）

---

## RPL_STATSCLINE (213)
<!-- slug: num-213-rpl_statscline -->
**分類:** numeric 応答
**numeric:** 213
**名前:** RPL_STATSCLINE
**出典:** RFC 1459 / RFC 2812 のみ（modern 本体に無い）
**出典:** RFC 1459 https://www.rfc-editor.org/rfc/rfc1459.txt

### 書式

```
"C <host> * <name> <port> <class>"
```

### 引数

- `"C <host> * <name> <port> <class>"`

### 説明

#### RFC 1459 の記述（213 RPL_STATSCLINE）
この項目の原典節には「書式」欄に示した文字列のほかに独立した説明文はありません（書式文字列が原典の定義です）。

### 使用例

原典に記述例はありません。

### 関連項目

- Obsolete Numerics（付録）（基盤・書式・接続登録）

---

## RPL_STATSDLINE (250)
<!-- slug: num-250-rpl_statsdline -->
**分類:** numeric 応答
**numeric:** 250
**名前:** RPL_STATSDLINE
**出典:** RFC 1459 / RFC 2812 のみ（modern 本体に無い）
**出典:** RFC 2812 https://www.rfc-editor.org/rfc/rfc2812.txt

### 書式

```
"RPL_STATSDLINE (250)"
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

#### RFC 2812 の記述（250 RPL_STATSDLINE）
この項目の原典節には「書式」欄に示した文字列のほかに独立した説明文はありません（書式文字列が原典の定義です）。

### 使用例

原典に記述例はありません。

### 関連項目

- Obsolete Numerics（付録）（基盤・書式・接続登録）

---

## RPL_STATSHLINE (244)
<!-- slug: num-244-rpl_statshline -->
**分類:** numeric 応答
**numeric:** 244
**名前:** RPL_STATSHLINE
**出典:** RFC 1459 / RFC 2812 のみ（modern 本体に無い）
**出典:** RFC 1459 https://www.rfc-editor.org/rfc/rfc1459.txt

### 書式

```
"H <hostmask> * <servername>"
```

### 引数

- `"H <hostmask> * <servername>"`

### 説明

#### RFC 1459 の記述（244 RPL_STATSHLINE）
この項目の原典節には「書式」欄に示した文字列のほかに独立した説明文はありません（書式文字列が原典の定義です）。

### 使用例

原典に記述例はありません。

### 関連項目

- Obsolete Numerics（付録）（基盤・書式・接続登録）

---

## RPL_STATSILINE (215)
<!-- slug: num-215-rpl_statsiline -->
**分類:** numeric 応答
**numeric:** 215
**名前:** RPL_STATSILINE
**出典:** RFC 1459 / RFC 2812 のみ（modern 本体に無い）
**出典:** RFC 1459 https://www.rfc-editor.org/rfc/rfc1459.txt

### 書式

```
"I <host> * <host> <port> <class>"
```

### 引数

- `"I <host> * <host> <port> <class>"`

### 説明

#### RFC 1459 の記述（215 RPL_STATSILINE）
この項目の原典節には「書式」欄に示した文字列のほかに独立した説明文はありません（書式文字列が原典の定義です）。

### 使用例

原典に記述例はありません。

### 関連項目

- Obsolete Numerics（付録）（基盤・書式・接続登録）

---

## RPL_STATSKLINE (216)
<!-- slug: num-216-rpl_statskline -->
**分類:** numeric 応答
**numeric:** 216
**名前:** RPL_STATSKLINE
**出典:** RFC 1459 / RFC 2812 のみ（modern 本体に無い）
**出典:** RFC 1459 https://www.rfc-editor.org/rfc/rfc1459.txt

### 書式

```
"K <host> * <username> <port> <class>"
```

### 引数

- `"K <host> * <username> <port> <class>"`

### 説明

#### RFC 1459 の記述（216 RPL_STATSKLINE）
この項目の原典節には「書式」欄に示した文字列のほかに独立した説明文はありません（書式文字列が原典の定義です）。

### 使用例

原典に記述例はありません。

### 関連項目

- Obsolete Numerics（付録）（基盤・書式・接続登録）

---

## RPL_STATSLINKINFO (211)
<!-- slug: num-211-rpl_statslinkinfo -->
**分類:** numeric 応答
**numeric:** 211
**名前:** RPL_STATSLINKINFO
**出典:** RFC 1459 / RFC 2812 のみ（modern 本体に無い）
**出典:** RFC 1459 https://www.rfc-editor.org/rfc/rfc1459.txt、RFC 2812 https://www.rfc-editor.org/rfc/rfc2812.txt

### 書式

```
"<linkname> <sendq> <sent messages> \ <sent bytes> <received messages> \ <received bytes> <time open>"
```

### 引数

- `"<linkname> <sendq> <sent messages> \ <sent bytes> <received messages> \ <received bytes> <time open>"`

### 説明

#### RFC 1459 の記述（211 RPL_STATSLINKINFO）

#### RFC 2812 の記述（211 RPL_STATSLINKINFO）

- reports statistics on a connection.  <linkname> identifies the particular connection, <sendq> is the amount of data that is queued and waiting to be sent <sent messages> the number of messages sent, and <sent Kbytes> the amount of data sent, in Kbytes. <received messages> and <received Kbytes> are the equivalent of <sent messages> and <sent Kbytes> for received data, respectively.  <time open> indicates how long ago the connection was opened, in seconds.

### 使用例

原典に記述例はありません。

### 関連項目

- Obsolete Numerics（付録）（基盤・書式・接続登録）

---

## RPL_STATSLLINE (241)
<!-- slug: num-241-rpl_statslline -->
**分類:** numeric 応答
**numeric:** 241
**名前:** RPL_STATSLLINE
**出典:** RFC 1459 / RFC 2812 のみ（modern 本体に無い）
**出典:** RFC 1459 https://www.rfc-editor.org/rfc/rfc1459.txt

### 書式

```
"L <hostmask> * <servername> <maxdepth>"
```

### 引数

- `"L <hostmask> * <servername> <maxdepth>"`

### 説明

#### RFC 1459 の記述（241 RPL_STATSLLINE）
この項目の原典節には「書式」欄に示した文字列のほかに独立した説明文はありません（書式文字列が原典の定義です）。

### 使用例

原典に記述例はありません。

### 関連項目

- Obsolete Numerics（付録）（基盤・書式・接続登録）

---

## RPL_STATSNLINE (214)
<!-- slug: num-214-rpl_statsnline -->
**分類:** numeric 応答
**numeric:** 214
**名前:** RPL_STATSNLINE
**出典:** RFC 1459 / RFC 2812 のみ（modern 本体に無い）
**出典:** RFC 1459 https://www.rfc-editor.org/rfc/rfc1459.txt

### 書式

```
"N <host> * <name> <port> <class>"
```

### 引数

- `"N <host> * <name> <port> <class>"`

### 説明

#### RFC 1459 の記述（214 RPL_STATSNLINE）
この項目の原典節には「書式」欄に示した文字列のほかに独立した説明文はありません（書式文字列が原典の定義です）。

### 使用例

原典に記述例はありません。

### 関連項目

- Obsolete Numerics（付録）（基盤・書式・接続登録）

---

## RPL_STATSOLINE (243)
<!-- slug: num-243-rpl_statsoline -->
**分類:** numeric 応答
**numeric:** 243
**名前:** RPL_STATSOLINE
**出典:** RFC 1459 / RFC 2812 のみ（modern 本体に無い）
**出典:** RFC 1459 https://www.rfc-editor.org/rfc/rfc1459.txt、RFC 2812 https://www.rfc-editor.org/rfc/rfc2812.txt

### 書式

```
"O <hostmask> * <name>"
```

### 引数

- `"O <hostmask> * <name>"`

### 説明

#### RFC 1459 の記述（243 RPL_STATSOLINE）

#### RFC 2812 の記述（243 RPL_STATSOLINE）

- reports the allowed hosts from where user may become IRC operators.

### 使用例

原典に記述例はありません。

### 関連項目

- Obsolete Numerics（付録）（基盤・書式・接続登録）

---

## RPL_STATSYLINE (218)
<!-- slug: num-218-rpl_statsyline -->
**分類:** numeric 応答
**numeric:** 218
**名前:** RPL_STATSYLINE
**出典:** RFC 1459 / RFC 2812 のみ（modern 本体に無い）
**出典:** RFC 1459 https://www.rfc-editor.org/rfc/rfc1459.txt

### 書式

```
"Y <class> <ping frequency> <connect \ frequency> <max sendq>"
```

### 引数

- `"Y <class> <ping frequency> <connect \ frequency> <max sendq>"`

### 説明

#### RFC 1459 の記述（218 RPL_STATSYLINE）
この項目の原典節には「書式」欄に示した文字列のほかに独立した説明文はありません（書式文字列が原典の定義です）。

### 使用例

原典に記述例はありません。

### 関連項目

- Obsolete Numerics（付録）（基盤・書式・接続登録）

---

## RPL_SUMMONING (342)
<!-- slug: num-342-rpl_summoning -->
**分類:** numeric 応答
**numeric:** 342
**名前:** RPL_SUMMONING
**出典:** RFC 1459 / RFC 2812 のみ（modern 本体に無い）
**出典:** RFC 1459 https://www.rfc-editor.org/rfc/rfc1459.txt、RFC 2812 https://www.rfc-editor.org/rfc/rfc2812.txt

### 書式

```
"<user> :Summoning user to IRC"
```

### 引数

- `"<user> :Summoning user to IRC"`

### 説明

#### RFC 1459 の記述（342 RPL_SUMMONING）

- Returned by a server answering a SUMMON message to indicate that it is summoning that user.

#### RFC 2812 の記述（342 RPL_SUMMONING）

- Returned by a server answering a SUMMON message to indicate that it is summoning that user.

### 使用例

原典に記述例はありません。

### 関連項目

- Obsolete Numerics（付録）（基盤・書式・接続登録）

---

## RPL_TRACECLASS (209)
<!-- slug: num-209-rpl_traceclass -->
**分類:** numeric 応答
**numeric:** 209
**名前:** RPL_TRACECLASS
**出典:** RFC 1459 / RFC 2812 のみ（modern 本体に無い）
**出典:** RFC 2812 https://www.rfc-editor.org/rfc/rfc2812.txt

### 書式

```
"Class <class> <count>"
```

### 引数

- `"Class <class> <count>"`

### 説明

#### RFC 2812 の記述（209 RPL_TRACECLASS）
この項目の原典節には「書式」欄に示した文字列のほかに独立した説明文はありません（書式文字列が原典の定義です）。

### 使用例

原典に記述例はありません。

### 関連項目

- Obsolete Numerics（付録）（基盤・書式・接続登録）

---

## RPL_TRACECONNECTING (201)
<!-- slug: num-201-rpl_traceconnecting -->
**分類:** numeric 応答
**numeric:** 201
**名前:** RPL_TRACECONNECTING
**出典:** RFC 1459 / RFC 2812 のみ（modern 本体に無い）
**出典:** RFC 1459 https://www.rfc-editor.org/rfc/rfc1459.txt、RFC 2812 https://www.rfc-editor.org/rfc/rfc2812.txt

### 書式

```
"Try. <class> <server>"
```

### 引数

- `"Try. <class> <server>"`

### 説明

#### RFC 1459 の記述（201 RPL_TRACECONNECTING）

#### RFC 2812 の記述（201 RPL_TRACECONNECTING）
この項目の原典節には「書式」欄に示した文字列のほかに独立した説明文はありません（書式文字列が原典の定義です）。

### 使用例

原典に記述例はありません。

### 関連項目

- Obsolete Numerics（付録）（基盤・書式・接続登録）

---

## RPL_TRACEEND (262)
<!-- slug: num-262-rpl_traceend -->
**分類:** numeric 応答
**numeric:** 262
**名前:** RPL_TRACEEND
**出典:** RFC 1459 / RFC 2812 のみ（modern 本体に無い）
**出典:** RFC 2812 https://www.rfc-editor.org/rfc/rfc2812.txt

### 書式

```
"<server name> <version & debug level> :End of TRACE"
```

### 引数

- `"<server name> <version & debug level> :End of TRACE"`

### 説明

#### RFC 2812 の記述（262 RPL_TRACEEND）

- The RPL_TRACE* are all returned by the server in response to the TRACE message.  How many are returned is dependent on the TRACE message and whether it was sent by an operator or not.  There is no predefined order for which occurs first. Replies RPL_TRACEUNKNOWN, RPL_TRACECONNECTING and RPL_TRACEHANDSHAKE are all used for connections which have not been fully established and are either unknown, still attempting to connect or in the process of completing the 'server handshake'. RPL_TRACELINK is sent by any server which handles a TRACE message and has to pass it on to another server.  The list of RPL_TRACELINKs sent in response to a TRACE command traversing the IRC network should reflect the actual connectivity of the servers themselves along that path.

### 使用例

原典に記述例はありません。

### 関連項目

- Obsolete Numerics（付録）（基盤・書式・接続登録）

---

## RPL_TRACEHANDSHAKE (202)
<!-- slug: num-202-rpl_tracehandshake -->
**分類:** numeric 応答
**numeric:** 202
**名前:** RPL_TRACEHANDSHAKE
**出典:** RFC 1459 / RFC 2812 のみ（modern 本体に無い）
**出典:** RFC 1459 https://www.rfc-editor.org/rfc/rfc1459.txt、RFC 2812 https://www.rfc-editor.org/rfc/rfc2812.txt

### 書式

```
"H.S. <class> <server>"
```

### 引数

- `"H.S. <class> <server>"`

### 説明

#### RFC 1459 の記述（202 RPL_TRACEHANDSHAKE）

#### RFC 2812 の記述（202 RPL_TRACEHANDSHAKE）
この項目の原典節には「書式」欄に示した文字列のほかに独立した説明文はありません（書式文字列が原典の定義です）。

### 使用例

原典に記述例はありません。

### 関連項目

- Obsolete Numerics（付録）（基盤・書式・接続登録）

---

## RPL_TRACELINK (200)
<!-- slug: num-200-rpl_tracelink -->
**分類:** numeric 応答
**numeric:** 200
**名前:** RPL_TRACELINK
**出典:** RFC 1459 / RFC 2812 のみ（modern 本体に無い）
**出典:** RFC 1459 https://www.rfc-editor.org/rfc/rfc1459.txt、RFC 2812 https://www.rfc-editor.org/rfc/rfc2812.txt

### 書式

```
"Link <version & debug level> <destination> \ <next server>"
```

### 引数

- `"Link <version & debug level> <destination> \ <next server>"`

### 説明

#### RFC 1459 の記述（200 RPL_TRACELINK）

#### RFC 2812 の記述（200 RPL_TRACELINK）
この項目の原典節には「書式」欄に示した文字列のほかに独立した説明文はありません（書式文字列が原典の定義です）。

### 使用例

原典に記述例はありません。

### 関連項目

- Obsolete Numerics（付録）（基盤・書式・接続登録）

---

## RPL_TRACELOG (261)
<!-- slug: num-261-rpl_tracelog -->
**分類:** numeric 応答
**numeric:** 261
**名前:** RPL_TRACELOG
**出典:** RFC 1459 / RFC 2812 のみ（modern 本体に無い）
**出典:** RFC 1459 https://www.rfc-editor.org/rfc/rfc1459.txt、RFC 2812 https://www.rfc-editor.org/rfc/rfc2812.txt

### 書式

```
"File <logfile> <debug level>"
```

### 引数

- `"File <logfile> <debug level>"`

### 説明

#### RFC 1459 の記述（261 RPL_TRACELOG）

- The RPL_TRACE* are all returned by the server in response to the TRACE message.  How many are returned is dependent on the the TRACE message and

#### RFC 2812 の記述（261 RPL_TRACELOG）

### 使用例

原典に記述例はありません。

### 関連項目

- Obsolete Numerics（付録）（基盤・書式・接続登録）

---

## RPL_TRACENEWTYPE (208)
<!-- slug: num-208-rpl_tracenewtype -->
**分類:** numeric 応答
**numeric:** 208
**名前:** RPL_TRACENEWTYPE
**出典:** RFC 1459 / RFC 2812 のみ（modern 本体に無い）
**出典:** RFC 1459 https://www.rfc-editor.org/rfc/rfc1459.txt、RFC 2812 https://www.rfc-editor.org/rfc/rfc2812.txt

### 書式

```
"<newtype> 0 <client name>"
```

### 引数

- `"<newtype> 0 <client name>"`

### 説明

#### RFC 1459 の記述（208 RPL_TRACENEWTYPE）

#### RFC 2812 の記述（208 RPL_TRACENEWTYPE）
この項目の原典節には「書式」欄に示した文字列のほかに独立した説明文はありません（書式文字列が原典の定義です）。

### 使用例

原典に記述例はありません。

### 関連項目

- Obsolete Numerics（付録）（基盤・書式・接続登録）

---

## RPL_TRACEOPERATOR (204)
<!-- slug: num-204-rpl_traceoperator -->
**分類:** numeric 応答
**numeric:** 204
**名前:** RPL_TRACEOPERATOR
**出典:** RFC 1459 / RFC 2812 のみ（modern 本体に無い）
**出典:** RFC 1459 https://www.rfc-editor.org/rfc/rfc1459.txt、RFC 2812 https://www.rfc-editor.org/rfc/rfc2812.txt

### 書式

```
"Oper <class> <nick>"
```

### 引数

- `"Oper <class> <nick>"`

### 説明

#### RFC 1459 の記述（204 RPL_TRACEOPERATOR）

#### RFC 2812 の記述（204 RPL_TRACEOPERATOR）
この項目の原典節には「書式」欄に示した文字列のほかに独立した説明文はありません（書式文字列が原典の定義です）。

### 使用例

原典に記述例はありません。

### 関連項目

- Obsolete Numerics（付録）（基盤・書式・接続登録）

---

## RPL_TRACERECONNECT (210)
<!-- slug: num-210-rpl_tracereconnect -->
**分類:** numeric 応答
**numeric:** 210
**名前:** RPL_TRACERECONNECT
**出典:** RFC 1459 / RFC 2812 のみ（modern 本体に無い）
**出典:** RFC 2812 https://www.rfc-editor.org/rfc/rfc2812.txt

### 書式

```
"RPL_TRACERECONNECT (210)"
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

#### RFC 2812 の記述（210 RPL_TRACERECONNECT）
Unused.

この項目の原典節には「書式」欄に示した文字列のほかに独立した説明文はありません（書式文字列が原典の定義です）。

### 使用例

原典に記述例はありません。

### 関連項目

- Obsolete Numerics（付録）（基盤・書式・接続登録）

---

## RPL_TRACESERVER (206)
<!-- slug: num-206-rpl_traceserver -->
**分類:** numeric 応答
**numeric:** 206
**名前:** RPL_TRACESERVER
**出典:** RFC 1459 / RFC 2812 のみ（modern 本体に無い）
**出典:** RFC 1459 https://www.rfc-editor.org/rfc/rfc1459.txt、RFC 2812 https://www.rfc-editor.org/rfc/rfc2812.txt

### 書式

```
"Serv <class> <int>S <int>C <server> \ <nick!user|*!*>@<host|server>"
```

### 引数

- `"Serv <class> <int>S <int>C <server> \ <nick!user|*!*>@<host|server>"`

### 説明

#### RFC 1459 の記述（206 RPL_TRACESERVER）

#### RFC 2812 の記述（206 RPL_TRACESERVER）
この項目の原典節には「書式」欄に示した文字列のほかに独立した説明文はありません（書式文字列が原典の定義です）。

### 使用例

原典に記述例はありません。

### 関連項目

- Obsolete Numerics（付録）（基盤・書式・接続登録）

---

## RPL_TRACESERVICE (207)
<!-- slug: num-207-rpl_traceservice -->
**分類:** numeric 応答
**numeric:** 207
**名前:** RPL_TRACESERVICE
**出典:** RFC 1459 / RFC 2812 のみ（modern 本体に無い）
**出典:** RFC 2812 https://www.rfc-editor.org/rfc/rfc2812.txt

### 書式

```
"Service <class> <name> <type> <active type>"
```

### 引数

- `"Service <class> <name> <type> <active type>"`

### 説明

#### RFC 2812 の記述（207 RPL_TRACESERVICE）
この項目の原典節には「書式」欄に示した文字列のほかに独立した説明文はありません（書式文字列が原典の定義です）。

### 使用例

原典に記述例はありません。

### 関連項目

- Obsolete Numerics（付録）（基盤・書式・接続登録）

---

## RPL_TRACEUNKNOWN (203)
<!-- slug: num-203-rpl_traceunknown -->
**分類:** numeric 応答
**numeric:** 203
**名前:** RPL_TRACEUNKNOWN
**出典:** RFC 1459 / RFC 2812 のみ（modern 本体に無い）
**出典:** RFC 1459 https://www.rfc-editor.org/rfc/rfc1459.txt、RFC 2812 https://www.rfc-editor.org/rfc/rfc2812.txt

### 書式

```
"???? <class> [<client IP address in dot form>]"
```

### 引数

- `"???? <class> [<client IP address in dot form>]"`

### 説明

#### RFC 1459 の記述（203 RPL_TRACEUNKNOWN）

#### RFC 2812 の記述（203 RPL_TRACEUNKNOWN）
この項目の原典節には「書式」欄に示した文字列のほかに独立した説明文はありません（書式文字列が原典の定義です）。

### 使用例

原典に記述例はありません。

### 関連項目

- Obsolete Numerics（付録）（基盤・書式・接続登録）

---

## RPL_TRACEUSER (205)
<!-- slug: num-205-rpl_traceuser -->
**分類:** numeric 応答
**numeric:** 205
**名前:** RPL_TRACEUSER
**出典:** RFC 1459 / RFC 2812 のみ（modern 本体に無い）
**出典:** RFC 1459 https://www.rfc-editor.org/rfc/rfc1459.txt、RFC 2812 https://www.rfc-editor.org/rfc/rfc2812.txt

### 書式

```
"User <class> <nick>"
```

### 引数

- `"User <class> <nick>"`

### 説明

#### RFC 1459 の記述（205 RPL_TRACEUSER）

#### RFC 2812 の記述（205 RPL_TRACEUSER）
この項目の原典節には「書式」欄に示した文字列のほかに独立した説明文はありません（書式文字列が原典の定義です）。

### 使用例

原典に記述例はありません。

### 関連項目

- Obsolete Numerics（付録）（基盤・書式・接続登録）

---

## RPL_UNIQOPIS (325)
<!-- slug: num-325-rpl_uniqopis -->
**分類:** numeric 応答
**numeric:** 325
**名前:** RPL_UNIQOPIS
**出典:** RFC 1459 / RFC 2812 のみ（modern 本体に無い）
**出典:** RFC 2812 https://www.rfc-editor.org/rfc/rfc2812.txt

### 書式

```
"<channel> <nickname>"
```

### 引数

- `"<channel> <nickname>"`

### 説明

#### RFC 2812 の記述（325 RPL_UNIQOPIS）
この項目の原典節には「書式」欄に示した文字列のほかに独立した説明文はありません（書式文字列が原典の定義です）。

### 使用例

原典に記述例はありません。

### 関連項目

- Obsolete Numerics（付録）（基盤・書式・接続登録）

---

## RPL_USERS (393)
<!-- slug: num-393-rpl_users -->
**分類:** numeric 応答
**numeric:** 393
**名前:** RPL_USERS
**出典:** RFC 1459 / RFC 2812 のみ（modern 本体に無い）
**出典:** RFC 1459 https://www.rfc-editor.org/rfc/rfc1459.txt、RFC 2812 https://www.rfc-editor.org/rfc/rfc2812.txt

### 書式

```
":%-8s %-9s %-8s"
```

### 引数

- `":%-8s %-9s %-8s"`

### 説明

#### RFC 1459 の記述（393 RPL_USERS）

#### RFC 2812 の記述（393 RPL_USERS）
この項目の原典節には「書式」欄に示した文字列のほかに独立した説明文はありません（書式文字列が原典の定義です）。

### 使用例

原典に記述例はありません。

### 関連項目

- Obsolete Numerics（付録）（基盤・書式・接続登録）

---

## RPL_USERSSTART (392)
<!-- slug: num-392-rpl_usersstart -->
**分類:** numeric 応答
**numeric:** 392
**名前:** RPL_USERSSTART
**出典:** RFC 1459 / RFC 2812 のみ（modern 本体に無い）
**出典:** RFC 1459 https://www.rfc-editor.org/rfc/rfc1459.txt、RFC 2812 https://www.rfc-editor.org/rfc/rfc2812.txt

### 書式

```
":UserID   Terminal  Host"
```

### 引数

- `":UserID Terminal Host"`

### 説明

#### RFC 1459 の記述（392 RPL_USERSSTART）

#### RFC 2812 の記述（392 RPL_USERSSTART）
この項目の原典節には「書式」欄に示した文字列のほかに独立した説明文はありません（書式文字列が原典の定義です）。

### 使用例

原典に記述例はありません。

### 関連項目

- Obsolete Numerics（付録）（基盤・書式・接続登録）

---

## RPL_YOURESERVICE (383)
<!-- slug: num-383-rpl_youreservice -->
**分類:** numeric 応答
**numeric:** 383
**名前:** RPL_YOURESERVICE
**出典:** RFC 1459 / RFC 2812 のみ（modern 本体に無い）
**出典:** RFC 2812 https://www.rfc-editor.org/rfc/rfc2812.txt

### 書式

```
"You are service <servicename>"
```

### 引数

- `"You are service <servicename>"`

### 説明

#### RFC 2812 の記述（383 RPL_YOURESERVICE）

- Sent by the server to a service upon successful registration.

### 使用例

原典に記述例はありません。

### 関連項目

- Obsolete Numerics（付録）（基盤・書式・接続登録）

---

## RPL_WHOISBOT (335)
<!-- slug: num-335-rpl_whoisbot -->
**分類:** numeric 応答
**numeric:** 335
**名前:** RPL_WHOISBOT
**定義仕様:** Bot Mode
**出典:** IRCv3: Bot Mode https://ircv3.net/specs/extensions/bot-mode

### 書式

```
335 RPL_WHOISBOT
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

This numeric is returned as part of a bot’s `WHOIS` reply.

Like other WHOIS reply numerics, `<nick>` is the nick of the sender, `<target>` the nick of the client being whoised (the bot), and `<message>` is arbitrary human-readable text.

### 使用例

```
:<server> 335 <nick> <target> :<message>
```

### 関連項目

- Bot Mode（IRCv3 拡張仕様）

---

## RPL_WHOSPCRPL (354)
<!-- slug: num-354-rpl_whospcrpl -->
**分類:** numeric 応答
**numeric:** 354
**名前:** RPL_WHOSPCRPL
**定義仕様:** WHOX
**出典:** IRCv3: WHOX https://ircv3.net/specs/extensions/whox

### 書式

```
354 RPL_WHOSPCRPL
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

Servers MUST send the fields in the order specified above. Servers MUST include
in their reply all of the standard fields requested by the client, and MUST NOT
add any additional field not requested by the client. Servers MUST ignore any
non-standard field they don’t support.

Exactly the fields requested by the client MUST be returned by the server. When
the server omits a field the client has requested, the following placeholders
MUST be used:

 
- `*` is used for `[channel]` when no channel is returned.
 
- `255.255.255.255` is used for `[ip]` when the server refuses to disclose the
IP address.
 
- `0` is used for `[account]` when the user is logged out.
 
- Any syntactically correct placeholder can be used for `[oplevel]` when the
server doesn’t support op levels, for instance `n/a`.

Clients SHOULD ignore the values of the hop count (`d`) and the channel op
level (`o`) fields, because they are ill-defined and unreliable.

### 使用例

```
:<server> 354 <client> [token] [channel] [user] [ip] [host] [server] [nick] [flags] [hopcount] [idle] [account] [oplevel] [:realname]
```

### 関連項目

- WHOX（IRCv3 拡張仕様）

---

## ERR_INVALIDCAPCMD (410)
<!-- slug: num-410-err_invalidcapcmd -->
**分類:** numeric 応答
**numeric:** 410
**名前:** ERR_INVALIDCAPCMD
**定義仕様:** Client Capability Negotiation
**出典:** IRCv3: Client Capability Negotiation https://ircv3.net/specs/extensions/capability-negotiation

### 書式

```
410 ERR_INVALIDCAPCMD
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

If a client sends a subcommand which is not in the list above or otherwise issues an
invalid command, then numeric `410` (`ERR_INVALIDCAPCMD`) should be sent.  The first parameter
after the client identifier (usually nickname) should be the commandname; the second parameter
should be a human-readable description of the error.

### 使用例

原典に記述例はありません。

### 関連項目

- Client Capability Negotiation（IRCv3 拡張仕様）

---

## RPL_MONONLINE (730)
<!-- slug: num-730-rpl_mononline -->
**分類:** numeric 応答
**numeric:** 730
**名前:** RPL_MONONLINE
**定義仕様:** Monitor
**出典:** IRCv3: Monitor https://ircv3.net/specs/extensions/monitor

### 書式

```
730 RPL_MONONLINE
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

This numeric is used to indicate to a client that either a target has just
become online, or that a target they have added to their monitor list is
online.

The server MAY send a hostmask with the target.

The server may send “*” instead of the nick (`<nick>`). (This makes it
possible to send the exact same message to all clients monitoring a certain
target.)

### 使用例

```
:<server> 730 <nick> :target[!user@host][,target[!user@host]]*
```

### 関連項目

- Monitor（IRCv3 拡張仕様）

---

## RPL_MONOFFLINE (731)
<!-- slug: num-731-rpl_monoffline -->
**分類:** numeric 応答
**numeric:** 731
**名前:** RPL_MONOFFLINE
**定義仕様:** Monitor
**出典:** IRCv3: Monitor https://ircv3.net/specs/extensions/monitor

### 書式

```
731 RPL_MONOFFLINE
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

This numeric is used to indicate to a client that either a target has just
left the irc network, or that a target they have added to their monitor
list is offline.

The argument is a chained list of targets that are offline.

As with 730, the server may send “*” instead of the nick (`<nick>`).

### 使用例

```
:<server> 731 <nick> :target[,target2]*
```

### 関連項目

- Monitor（IRCv3 拡張仕様）

---

## RPL_MONLIST (732)
<!-- slug: num-732-rpl_monlist -->
**分類:** numeric 応答
**numeric:** 732
**名前:** RPL_MONLIST
**定義仕様:** Monitor
**出典:** IRCv3: Monitor https://ircv3.net/specs/extensions/monitor

### 書式

```
732 RPL_MONLIST
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

This numeric is used to indicate to a client the list of targets they have
in their monitor list.

### 使用例

```
:<server> 732 <nick> :target[,target2]*
```

### 関連項目

- Monitor（IRCv3 拡張仕様）

---

## RPL_ENDOFMONLIST (733)
<!-- slug: num-733-rpl_endofmonlist -->
**分類:** numeric 応答
**numeric:** 733
**名前:** RPL_ENDOFMONLIST
**定義仕様:** Monitor
**出典:** IRCv3: Monitor https://ircv3.net/specs/extensions/monitor

### 書式

```
733 RPL_ENDOFMONLIST
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

This numeric is used to indicate to a client the end of a monitor list.

### 使用例

```
:<server> 733 <nick> :End of MONITOR list
```

### 関連項目

- Monitor（IRCv3 拡張仕様）

---

## ERR_MONLISTFULL (734)
<!-- slug: num-734-err_monlistfull -->
**分類:** numeric 応答
**numeric:** 734
**名前:** ERR_MONLISTFULL
**定義仕様:** Monitor
**出典:** IRCv3: Monitor https://ircv3.net/specs/extensions/monitor

### 書式

```
734 ERR_MONLISTFULL
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

This numeric is used to indicate to a client that their monitor list is
full, so the command failed.  The `<limit>` parameter is the maximum number of
targets a client may have in their list, the `<targets>` parameter is the
list of targets, as the client sent them, that cannot be added.

### 使用例

```
:<server> 734 <nick> <limit> <targets> :Monitor list is full.
```

### 関連項目

- Monitor（IRCv3 拡張仕様）

---

## RPL_WHOISKEYVALUE (760)
<!-- slug: num-760-rpl_whoiskeyvalue -->
**分類:** numeric 応答
**numeric:** 760
**名前:** RPL_WHOISKEYVALUE
**定義仕様:** Metadata
**出典:** IRCv3: Metadata https://ircv3.net/specs/extensions/metadata

### 書式

```
760 RPL_WHOISKEYVALUE
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

When a user with the capability enabled runs `WHOIS` on a user with metadata set, a subset of that metadata MAY be sent with `RPL_WHOISKEYVALUE` numerics.

### 使用例

原典に記述例はありません。

### 関連項目

- Metadata（IRCv3 拡張仕様）

---

## RPL_KEYVALUE (761)
<!-- slug: num-761-rpl_keyvalue -->
**分類:** numeric 応答
**numeric:** 761
**名前:** RPL_KEYVALUE
**定義仕様:** Metadata
**出典:** IRCv3: Metadata https://ircv3.net/specs/extensions/metadata

### 書式

```
761 RPL_KEYVALUE
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

The following numerics 760 through 775 are reserved for metadata, with these labels and parameters:

   
     No. | 
     Label | 
     Parameters | 
   

 
 
   
     760 | 
     `RPL_WHOISKEYVALUE` | 
     `<Target> <Key> <Visibility> :<Value>` | 
   

   
     761 | 
     `RPL_KEYVALUE` | 
     `<Target> <Key> <Visibility> :<Value>` | 
   

   
     766 | 
     `RPL_KEYNOTSET` | 
     `<Target> <Key> :key not set` | 
   

   
     770 | 
     `RPL_METADATASUBOK` | 
     `<Key1> [<Key2> ...]` | 
   

   
     771 | 
     `RPL_METADATAUNSUBOK` | 
     `<Key1> [<Key2> ...]` | 
   

   
     772 | 
     `RPL_METADATASUBS` | 
     `<Key1> [<Key2> ...]` | 
   

   
     774 | 
     `RPL_METADATASYNCLATER` | 
     `<Target> [<RetryAfter>]` | 
   

 

Reference table of numerics and the `METADATA` subcommands or any other commands that produce them:

   
     Label | 
     GET | 
     LIST | 
     SET | 
     CLEAR | 
     SUB | 
     UNSUB | 
     SUBS | 
     SYNC | 
     Other | 
   

 
 
   
     `RPL_WHOISKEYVALUE` | 
       | 
       | 
       | 
       | 
       | 
       | 
       | 
       | 
     `WHOIS` | 
   

   
     `RPL_KEYVALUE` | 
     * | 
     * | 
     * | 
     * | 
       | 
       | 
       | 
       | 
       | 
   

   
     `RPL_KEYNOTSET` | 
     * | 
       | 
       | 
       | 
       | 
       | 
       | 
       | 
       | 
   

   
     `RPL_METADATASUBOK` | 
       | 
       | 
       | 
       | 
     * | 
       | 
       | 
       | 
       | 
   

   
     `RPL_METADATAUNSUBOK` | 
       | 
       | 
       | 
       | 
       | 
     * | 
       | 
       | 
       | 
   

   
     `RPL_METADATASUBS` | 
       | 
       | 
       | 
       | 
       | 
       | 
     * | 
       | 
       | 
   

   
     `RPL_METADATASYNCLATER` | 
       | 
       | 
       | 
       | 
     * | 
       | 
       | 
     * | 
     `JOIN` | 
   

 

Replies:

 
- `RPL_KEYVALUE` reports the values of metadata keys. The `Visibility` parameter is defined in the server message section.

### 使用例

原典に記述例はありません。

### 関連項目

- Metadata（IRCv3 拡張仕様）

---

## RPL_KEYNOTSET (766)
<!-- slug: num-766-rpl_keynotset -->
**分類:** numeric 応答
**numeric:** 766
**名前:** RPL_KEYNOTSET
**定義仕様:** Metadata
**出典:** IRCv3: Metadata https://ircv3.net/specs/extensions/metadata

### 書式

```
766 RPL_KEYNOTSET
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

The following numerics 760 through 775 are reserved for metadata, with these labels and parameters:

   
     No. | 
     Label | 
     Parameters | 
   

 
 
   
     760 | 
     `RPL_WHOISKEYVALUE` | 
     `<Target> <Key> <Visibility> :<Value>` | 
   

   
     761 | 
     `RPL_KEYVALUE` | 
     `<Target> <Key> <Visibility> :<Value>` | 
   

   
     766 | 
     `RPL_KEYNOTSET` | 
     `<Target> <Key> :key not set` | 
   

   
     770 | 
     `RPL_METADATASUBOK` | 
     `<Key1> [<Key2> ...]` | 
   

   
     771 | 
     `RPL_METADATAUNSUBOK` | 
     `<Key1> [<Key2> ...]` | 
   

   
     772 | 
     `RPL_METADATASUBS` | 
     `<Key1> [<Key2> ...]` | 
   

   
     774 | 
     `RPL_METADATASYNCLATER` | 
     `<Target> [<RetryAfter>]` | 
   

 

Reference table of numerics and the `METADATA` subcommands or any other commands that produce them:

   
     Label | 
     GET | 
     LIST | 
     SET | 
     CLEAR | 
     SUB | 
     UNSUB | 
     SUBS | 
     SYNC | 
     Other | 
   

 
 
   
     `RPL_WHOISKEYVALUE` | 
       | 
       | 
       | 
       | 
       | 
       | 
       | 
       | 
     `WHOIS` | 
   

   
     `RPL_KEYVALUE` | 
     * | 
     * | 
     * | 
     * | 
       | 
       | 
       | 
       | 
       | 
   

   
     `RPL_KEYNOTSET` | 
     * | 
       | 
       | 
       | 
       | 
       | 
       | 
       | 
       | 
   

   
     `RPL_METADATASUBOK` | 
       | 
       | 
       | 
       | 
     * | 
       | 
       | 
       | 
       | 
   

   
     `RPL_METADATAUNSUBOK` | 
       | 
       | 
       | 
       | 
       | 
     * | 
       | 
       | 
       | 
   

   
     `RPL_METADATASUBS` | 
       | 
       | 
       | 
       | 
       | 
       | 
     * | 
       | 
       | 
   

   
     `RPL_METADATASYNCLATER` | 
       | 
       | 
       | 
       | 
     * | 
       | 
       | 
     * | 
     `JOIN` | 
   

 

Replies:

 
- `RPL_KEYVALUE` reports the values of metadata keys. The `Visibility` parameter is defined in the server message section.

### 使用例

原典に記述例はありません。

### 関連項目

- Metadata（IRCv3 拡張仕様）

---

## RPL_METADATASUBOK (770)
<!-- slug: num-770-rpl_metadatasubok -->
**分類:** numeric 応答
**numeric:** 770
**名前:** RPL_METADATASUBOK
**定義仕様:** Metadata
**出典:** IRCv3: Metadata https://ircv3.net/specs/extensions/metadata

### 書式

```
770 RPL_METADATASUBOK
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

The following numerics 760 through 775 are reserved for metadata, with these labels and parameters:

   
     No. | 
     Label | 
     Parameters | 
   

 
 
   
     760 | 
     `RPL_WHOISKEYVALUE` | 
     `<Target> <Key> <Visibility> :<Value>` | 
   

   
     761 | 
     `RPL_KEYVALUE` | 
     `<Target> <Key> <Visibility> :<Value>` | 
   

   
     766 | 
     `RPL_KEYNOTSET` | 
     `<Target> <Key> :key not set` | 
   

   
     770 | 
     `RPL_METADATASUBOK` | 
     `<Key1> [<Key2> ...]` | 
   

   
     771 | 
     `RPL_METADATAUNSUBOK` | 
     `<Key1> [<Key2> ...]` | 
   

   
     772 | 
     `RPL_METADATASUBS` | 
     `<Key1> [<Key2> ...]` | 
   

   
     774 | 
     `RPL_METADATASYNCLATER` | 
     `<Target> [<RetryAfter>]` | 
   

 

Reference table of numerics and the `METADATA` subcommands or any other commands that produce them:

   
     Label | 
     GET | 
     LIST | 
     SET | 
     CLEAR | 
     SUB | 
     UNSUB | 
     SUBS | 
     SYNC | 
     Other | 
   

 
 
   
     `RPL_WHOISKEYVALUE` | 
       | 
       | 
       | 
       | 
       | 
       | 
       | 
       | 
     `WHOIS` | 
   

   
     `RPL_KEYVALUE` | 
     * | 
     * | 
     * | 
     * | 
       | 
       | 
       | 
       | 
       | 
   

   
     `RPL_KEYNOTSET` | 
     * | 
       | 
       | 
       | 
       | 
       | 
       | 
       | 
       | 
   

   
     `RPL_METADATASUBOK` | 
       | 
       | 
       | 
       | 
     * | 
       | 
       | 
       | 
       | 
   

   
     `RPL_METADATAUNSUBOK` | 
       | 
       | 
       | 
       | 
       | 
     * | 
       | 
       | 
       | 
   

   
     `RPL_METADATASUBS` | 
       | 
       | 
       | 
       | 
       | 
       | 
     * | 
       | 
       | 
   

   
     `RPL_METADATASYNCLATER` | 
       | 
       | 
       | 
       | 
     * | 
       | 
       | 
     * | 
     `JOIN` | 
   

 

Replies:

 
- `RPL_KEYVALUE` reports the values of metadata keys. The `Visibility` parameter is defined in the server message section.

### 使用例

原典に記述例はありません。

### 関連項目

- Metadata（IRCv3 拡張仕様）

---

## RPL_METADATAUNSUBOK (771)
<!-- slug: num-771-rpl_metadataunsubok -->
**分類:** numeric 応答
**numeric:** 771
**名前:** RPL_METADATAUNSUBOK
**定義仕様:** Metadata
**出典:** IRCv3: Metadata https://ircv3.net/specs/extensions/metadata

### 書式

```
771 RPL_METADATAUNSUBOK
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

The following numerics 760 through 775 are reserved for metadata, with these labels and parameters:

   
     No. | 
     Label | 
     Parameters | 
   

 
 
   
     760 | 
     `RPL_WHOISKEYVALUE` | 
     `<Target> <Key> <Visibility> :<Value>` | 
   

   
     761 | 
     `RPL_KEYVALUE` | 
     `<Target> <Key> <Visibility> :<Value>` | 
   

   
     766 | 
     `RPL_KEYNOTSET` | 
     `<Target> <Key> :key not set` | 
   

   
     770 | 
     `RPL_METADATASUBOK` | 
     `<Key1> [<Key2> ...]` | 
   

   
     771 | 
     `RPL_METADATAUNSUBOK` | 
     `<Key1> [<Key2> ...]` | 
   

   
     772 | 
     `RPL_METADATASUBS` | 
     `<Key1> [<Key2> ...]` | 
   

   
     774 | 
     `RPL_METADATASYNCLATER` | 
     `<Target> [<RetryAfter>]` | 
   

 

Reference table of numerics and the `METADATA` subcommands or any other commands that produce them:

   
     Label | 
     GET | 
     LIST | 
     SET | 
     CLEAR | 
     SUB | 
     UNSUB | 
     SUBS | 
     SYNC | 
     Other | 
   

 
 
   
     `RPL_WHOISKEYVALUE` | 
       | 
       | 
       | 
       | 
       | 
       | 
       | 
       | 
     `WHOIS` | 
   

   
     `RPL_KEYVALUE` | 
     * | 
     * | 
     * | 
     * | 
       | 
       | 
       | 
       | 
       | 
   

   
     `RPL_KEYNOTSET` | 
     * | 
       | 
       | 
       | 
       | 
       | 
       | 
       | 
       | 
   

   
     `RPL_METADATASUBOK` | 
       | 
       | 
       | 
       | 
     * | 
       | 
       | 
       | 
       | 
   

   
     `RPL_METADATAUNSUBOK` | 
       | 
       | 
       | 
       | 
       | 
     * | 
       | 
       | 
       | 
   

   
     `RPL_METADATASUBS` | 
       | 
       | 
       | 
       | 
       | 
       | 
     * | 
       | 
       | 
   

   
     `RPL_METADATASYNCLATER` | 
       | 
       | 
       | 
       | 
     * | 
       | 
       | 
     * | 
     `JOIN` | 
   

 

Replies:

 
- `RPL_KEYVALUE` reports the values of metadata keys. The `Visibility` parameter is defined in the server message section.

### 使用例

原典に記述例はありません。

### 関連項目

- Metadata（IRCv3 拡張仕様）

---

## RPL_METADATASUBS (772)
<!-- slug: num-772-rpl_metadatasubs -->
**分類:** numeric 応答
**numeric:** 772
**名前:** RPL_METADATASUBS
**定義仕様:** Metadata
**出典:** IRCv3: Metadata https://ircv3.net/specs/extensions/metadata

### 書式

```
772 RPL_METADATASUBS
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

The following numerics 760 through 775 are reserved for metadata, with these labels and parameters:

   
     No. | 
     Label | 
     Parameters | 
   

 
 
   
     760 | 
     `RPL_WHOISKEYVALUE` | 
     `<Target> <Key> <Visibility> :<Value>` | 
   

   
     761 | 
     `RPL_KEYVALUE` | 
     `<Target> <Key> <Visibility> :<Value>` | 
   

   
     766 | 
     `RPL_KEYNOTSET` | 
     `<Target> <Key> :key not set` | 
   

   
     770 | 
     `RPL_METADATASUBOK` | 
     `<Key1> [<Key2> ...]` | 
   

   
     771 | 
     `RPL_METADATAUNSUBOK` | 
     `<Key1> [<Key2> ...]` | 
   

   
     772 | 
     `RPL_METADATASUBS` | 
     `<Key1> [<Key2> ...]` | 
   

   
     774 | 
     `RPL_METADATASYNCLATER` | 
     `<Target> [<RetryAfter>]` | 
   

 

Reference table of numerics and the `METADATA` subcommands or any other commands that produce them:

   
     Label | 
     GET | 
     LIST | 
     SET | 
     CLEAR | 
     SUB | 
     UNSUB | 
     SUBS | 
     SYNC | 
     Other | 
   

 
 
   
     `RPL_WHOISKEYVALUE` | 
       | 
       | 
       | 
       | 
       | 
       | 
       | 
       | 
     `WHOIS` | 
   

   
     `RPL_KEYVALUE` | 
     * | 
     * | 
     * | 
     * | 
       | 
       | 
       | 
       | 
       | 
   

   
     `RPL_KEYNOTSET` | 
     * | 
       | 
       | 
       | 
       | 
       | 
       | 
       | 
       | 
   

   
     `RPL_METADATASUBOK` | 
       | 
       | 
       | 
       | 
     * | 
       | 
       | 
       | 
       | 
   

   
     `RPL_METADATAUNSUBOK` | 
       | 
       | 
       | 
       | 
       | 
     * | 
       | 
       | 
       | 
   

   
     `RPL_METADATASUBS` | 
       | 
       | 
       | 
       | 
       | 
       | 
     * | 
       | 
       | 
   

   
     `RPL_METADATASYNCLATER` | 
       | 
       | 
       | 
       | 
     * | 
       | 
       | 
     * | 
     `JOIN` | 
   

 

Replies:

 
- `RPL_KEYVALUE` reports the values of metadata keys. The `Visibility` parameter is defined in the server message section.

### 使用例

原典に記述例はありません。

### 関連項目

- Metadata（IRCv3 拡張仕様）

---

## RPL_METADATASYNCLATER (774)
<!-- slug: num-774-rpl_metadatasynclater -->
**分類:** numeric 応答
**numeric:** 774
**名前:** RPL_METADATASYNCLATER
**定義仕様:** Metadata
**出典:** IRCv3: Metadata https://ircv3.net/specs/extensions/metadata

### 書式

```
774 RPL_METADATASYNCLATER
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

The following numerics 760 through 775 are reserved for metadata, with these labels and parameters:

   
     No. | 
     Label | 
     Parameters | 
   

 
 
   
     760 | 
     `RPL_WHOISKEYVALUE` | 
     `<Target> <Key> <Visibility> :<Value>` | 
   

   
     761 | 
     `RPL_KEYVALUE` | 
     `<Target> <Key> <Visibility> :<Value>` | 
   

   
     766 | 
     `RPL_KEYNOTSET` | 
     `<Target> <Key> :key not set` | 
   

   
     770 | 
     `RPL_METADATASUBOK` | 
     `<Key1> [<Key2> ...]` | 
   

   
     771 | 
     `RPL_METADATAUNSUBOK` | 
     `<Key1> [<Key2> ...]` | 
   

   
     772 | 
     `RPL_METADATASUBS` | 
     `<Key1> [<Key2> ...]` | 
   

   
     774 | 
     `RPL_METADATASYNCLATER` | 
     `<Target> [<RetryAfter>]` | 
   

 

Reference table of numerics and the `METADATA` subcommands or any other commands that produce them:

   
     Label | 
     GET | 
     LIST | 
     SET | 
     CLEAR | 
     SUB | 
     UNSUB | 
     SUBS | 
     SYNC | 
     Other | 
   

 
 
   
     `RPL_WHOISKEYVALUE` | 
       | 
       | 
       | 
       | 
       | 
       | 
       | 
       | 
     `WHOIS` | 
   

   
     `RPL_KEYVALUE` | 
     * | 
     * | 
     * | 
     * | 
       | 
       | 
       | 
       | 
       | 
   

   
     `RPL_KEYNOTSET` | 
     * | 
       | 
       | 
       | 
       | 
       | 
       | 
       | 
       | 
   

   
     `RPL_METADATASUBOK` | 
       | 
       | 
       | 
       | 
     * | 
       | 
       | 
       | 
       | 
   

   
     `RPL_METADATAUNSUBOK` | 
       | 
       | 
       | 
       | 
       | 
     * | 
       | 
       | 
       | 
   

   
     `RPL_METADATASUBS` | 
       | 
       | 
       | 
       | 
       | 
       | 
     * | 
       | 
       | 
   

   
     `RPL_METADATASYNCLATER` | 
       | 
       | 
       | 
       | 
     * | 
       | 
       | 
     * | 
     `JOIN` | 
   

 

Replies:

 
- `RPL_KEYVALUE` reports the values of metadata keys. The `Visibility` parameter is defined in the server message section.

### 使用例

原典に記述例はありません。

### 関連項目

- Metadata（IRCv3 拡張仕様）

---
