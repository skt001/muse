# コマンド

出典: 出典: <a href="https://www.rfc-editor.org/rfc/rfc1459.txt">RFC 1459</a>、<a href="https://www.rfc-editor.org/rfc/rfc2812.txt">RFC 2812</a>、<a href="https://modern.ircdocs.horse/">Modern IRC Client Protocol（modern.ircdocs.horse）</a>、<a href="https://ircv3.net/">IRCv3 仕様群（ircv3.net）</a>。このリファレンスは上記原典だけから組み立てたもので、仕様の意味は原典によります。原典に無い細部は補っていません。の各項目の出典欄を参照してください。
原典範囲: IRC リファレンス分類「コマンド」（68 項目）。項目は原典の節の順序です。

## CAP コマンド
<!-- slug: cmd-cap -->
**分類:** コマンド
**コマンド名:** CAP
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#cap-message

### 書式

```
     Command: CAP
  Parameters: <subcommand> [:<capabilities>]
```

### 引数

- `<subcommand> [:<capabilities>]`

### 説明

The `CAP` command is used for capability negotiation between a server and a client.

The `CAP` message may be sent from the server to the client.

For the exact semantics of the `CAP` command and subcommands, please see the Capability Negotiation specification.

### 原典間の違い

引数書式または収録状況が原典間で異なります。modern: `<subcommand> [:<capabilities>]`。RFC 1459 にはコマンド節がありません。RFC 2812 にはコマンド節がありません。詳細は「原典間の違い」分類の項目を参照してください。

### 使用例

原典に記述例はありません。

### 関連項目

- コマンド引数書式の違い（原典間の違い）
- コマンド集合の違い（追加・廃止）（原典間の違い）

---

## AUTHENTICATE コマンド
<!-- slug: cmd-authenticate -->
**分類:** コマンド
**コマンド名:** AUTHENTICATE
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#authenticate-message

### 書式

```
     Command: AUTHENTICATE
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

The `AUTHENTICATE` command is used for SASL authentication between a server and a client. The client must support and successfully negotiate the `"sasl"` client capability (as listed below in the SASL specifications) before using this command.

The `AUTHENTICATE` message may be sent from the server to the client.

For the exact semantics of the `AUTHENTICATE` command and negotiating support for the `"sasl"` client capability, please see the IRCv3.1 and IRCv3.2 SASL Authentication specifications.

### 原典間の違い

引数書式または収録状況が原典間で異なります。modern: ``。RFC 1459 にはコマンド節がありません。RFC 2812 にはコマンド節がありません。詳細は「原典間の違い」分類の項目を参照してください。

### 使用例

原典に記述例はありません。

### 関連項目

- コマンド引数書式の違い（原典間の違い）
- コマンド集合の違い（追加・廃止）（原典間の違い）

---

## PASS コマンド
<!-- slug: cmd-pass -->
**分類:** コマンド
**コマンド名:** PASS
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#pass-message

### 書式

```
     Command: PASS
  Parameters: <password>
```

### 引数

- `<password>`

### 説明

The `PASS` command is used to set a ‘connection password’. If set, the password must be set before any attempt to register the connection is made. This requires that clients send a `PASS` command before sending the `NICK` / `USER` combination.

The password supplied must match the one defined in the server configuration. It is possible to send multiple `PASS` commands before registering but only the last one sent is used for verification and it may not be changed once the client has been registered.

If the password supplied does not match the password expected by the server, then the server SHOULD send `ERR_PASSWDMISMATCH` `(464)` and MAY then close the connection with `ERROR`. Servers MUST send at least one of these two messages.

Servers may also consider requiring SASL authentication upon connection as an alternative to this, when more information or an alternate form of identity verification is desired.

Numeric replies:

  
- 
`ERR_NEEDMOREPARAMS` `(461)`

  
- 
`ERR_ALREADYREGISTERED` `(462)`

  
- 
`ERR_PASSWDMISMATCH` `(464)`

### 使用例

```
  PASS secretpasswordhere
```

### 関連項目

- AUTHENTICATE コマンド（コマンド）
- コマンド引数書式の違い（原典間の違い）
- コマンド集合の違い（追加・廃止）（原典間の違い）
- ERROR コマンド（コマンド）

---

## NICK コマンド
<!-- slug: cmd-nick -->
**分類:** コマンド
**コマンド名:** NICK
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#nick-message

### 書式

```
     Command: NICK
  Parameters: <nickname>
```

### 引数

- `<nickname>`

### 説明

The `NICK` command is used to give the client a nickname or change the previous one.

If the server receives a `NICK` command from a client where the desired nickname is already in use on the network, it should issue an `ERR_NICKNAMEINUSE` numeric and ignore the `NICK` command.

If the server does not accept the new nickname supplied by the client as valid (for instance, due to containing invalid characters), it should issue an `ERR_ERRONEUSNICKNAME` numeric and ignore the `NICK` command.
Servers MUST allow at least all alphanumerical characters, square and curly brackets (`[]{}`), backslashes (`\`), and pipe (`|`) characters in nicknames, and MAY disallow digits as the first character.
Servers MAY allow extra characters, as long as they do not introduce ambiguity in other commands, including:

  
- no leading `#` character or other character advertized in `CHANTYPES`

  
- no leading colon (`:`)
  
- no ASCII space

If the server does not receive the `<nickname>` parameter with the `NICK` command, it should issue an `ERR_NONICKNAMEGIVEN` numeric and ignore the `NICK` command.

The `NICK` message may be sent from the server to clients to acknowledge their `NICK` command was successful, and to inform other clients about the change of nickname. In these cases, the `<source>` of the message will be the old `nickname [ [ "!" user ] "@" host ]` of the user who is changing their nickname.

Message Examples:

### 原典間の違い

引数書式または収録状況が原典間で異なります。modern: `<nickname>`。RFC 1459: `<nickname> [ <hopcount> ]`。詳細は「原典間の違い」分類の項目を参照してください。

### 使用例

```
  NICK Wiz                  ; Requesting the new nick "Wiz".
```

```
  :WiZ NICK Kilroy          ; WiZ changed his nickname to Kilroy.

  :dan-!d@localhost NICK Mamoped
                            ; dan- changed his nickname to Mamoped.
```

### 関連項目

- ERR_NONICKNAMEGIVEN (431)（numeric 応答）
- ERR_ERRONEUSNICKNAME (432)（numeric 応答）
- ERR_NICKNAMEINUSE (433)（numeric 応答）
- ERR_NICKCOLLISION (436)（numeric 応答）
- コマンド引数書式の違い（原典間の違い）
- コマンド集合の違い（追加・廃止）（原典間の違い）
- CHANTYPES パラメータ（ISUPPORT パラメータ）

---

## USER コマンド
<!-- slug: cmd-user -->
**分類:** コマンド
**コマンド名:** USER
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#user-message

### 書式

```
     Command: USER
  Parameters: <username> 0 * <realname>
```

### 引数

- `<username> 0 * <realname>`

### 説明

The `USER` command is used at the beginning of a connection to specify the username and realname of a new user.

It must be noted that `<realname>` must be the last parameter because it may contain SPACE `(' ',` `0x20)` characters, and should be prefixed with a colon (`:`) if required.

Servers MAY use the Ident Protocol to look up the ‘real username’ of clients. If username lookups are enabled and a client does not have an Identity Server enabled, the username provided by the client SHOULD be prefixed by a tilde `('~', 0x7E)` to show that this value is user-set.

The maximum length of `<username>` may be specified by the `USERLEN` `RPL_ISUPPORT` parameter. If this length is advertised, the username MUST be silently truncated to the given length before being used.
The minimum length of `<username>` is 1, ie. it MUST NOT be empty. If it is empty, the server SHOULD reject the command with `ERR_NEEDMOREPARAMS` (even if an empty parameter is provided); otherwise it MUST use a default value instead.

The second and third parameters of this command SHOULD be sent as one zero `('0', 0x30)` and one asterisk character `('*', 0x2A)` by the client, as the meaning of these two parameters varies between different versions of the IRC protocol.

Clients SHOULD use the nickname as a fallback value for `<username>` and `<realname>` when they don’t have a meaningful value to use.

If a client tries to send the `USER` command after they have already completed registration with the server, the `ERR_ALREADYREGISTERED` reply should be sent and the attempt should fail.

If the client sends a `USER` command after the server has successfully received a username using the Ident Protocol, the `<username>` parameter from this command should be ignored in favour of the one received from the identity server.

### 原典間の違い

引数書式または収録状況が原典間で異なります。modern: `<username> 0 * <realname>`。RFC 1459: `<username> <hostname> <servername> <realname>`。RFC 2812: `<user> <mode> <unused> <realname>`。詳細は「原典間の違い」分類の項目を参照してください。

### 使用例

```
  USER guest 0 * :Ronnie Reagan
                              ; No ident server
                              ; User gets registered with username
                              "~guest" and real name "Ronnie Reagan"

  USER guest 0 * :Ronnie Reagan
                              ; Ident server gets contacted and
                              returns the name "danp"
                              ; User gets registered with username
                              "danp" and real name "Ronnie Reagan"
```

### 関連項目

- ERR_NEEDMOREPARAMS (461)（numeric 応答）
- ERR_ALREADYREGISTERED (462)（numeric 応答）
- コマンド引数書式の違い（原典間の違い）
- コマンド集合の違い（追加・廃止）（原典間の違い）
- USERLEN パラメータ（ISUPPORT パラメータ）

---

## PING コマンド
<!-- slug: cmd-ping -->
**分類:** コマンド
**コマンド名:** PING
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#ping-message

### 書式

```
     Command: PING
  Parameters: <token>
```

### 引数

- `<token>`

### 説明

The `PING` command is sent by either clients or servers to check the other side of the connection is still connected and/or to check for connection latency, at the application layer.

The `<token>` may be any non-empty string.

When receiving a `PING` message, clients or servers must reply to it with a `PONG` message with the same `<token>` value. This allows either to match `PONG` with the `PING` they reply to, for example to compute latency.

Clients should not send `PING` during connection registration, though servers may accept it.
Servers may send `PING` during connection registration and clients must reply to them.

Older versions of the protocol gave specific semantics to the `<token>` and allowed an extra parameter; but these features are not consistently implemented and should not be relied on. Instead, the `<token>` should be treated as an opaque value by the receiver.

Deprecated Numeric Reply:

  
- 
`ERR_NOSUCHSERVER` `(402)`

### 原典間の違い

引数書式または収録状況が原典間で異なります。modern: `<token>`。RFC 1459: `<server1> [<server2>]`。RFC 2812: `<server1> [ <server2> ]`。詳細は「原典間の違い」分類の項目を参照してください。

### 使用例

原典に記述例はありません。

### 関連項目

- ERR_NEEDMOREPARAMS (461)（numeric 応答）
- ERR_NOORIGIN (409)（numeric 応答）
- コマンド引数書式の違い（原典間の違い）
- コマンド集合の違い（追加・廃止）（原典間の違い）
- PONG コマンド（コマンド）

---

## PONG コマンド
<!-- slug: cmd-pong -->
**分類:** コマンド
**コマンド名:** PONG
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#pong-message

### 書式

```
     Command: PONG
  Parameters: [<server>] <token>
```

### 引数

- `[<server>] <token>`

### 説明

The `PONG` command is used as a reply to `PING` commands, by both clients and servers.
The `<token>` should be the same as the one in the `PING` message that triggered this `PONG`.

Servers MUST send a `<server>` parameter, and clients SHOULD ignore it. It exists for historical reasons, and indicates the name of the server sending the PONG.
Clients MUST NOT send a `<server>` parameter.

### 原典間の違い

引数書式または収録状況が原典間で異なります。modern: `[<server>] <token>`。RFC 1459: `<daemon> [<daemon2>]`。RFC 2812: `<server> [ <server2> ]`。詳細は「原典間の違い」分類の項目を参照してください。

### 使用例

原典に記述例はありません。

### 関連項目

- PING コマンド（コマンド）
- コマンド引数書式の違い（原典間の違い）
- コマンド集合の違い（追加・廃止）（原典間の違い）

---

## OPER コマンド
<!-- slug: cmd-oper -->
**分類:** コマンド
**コマンド名:** OPER
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#oper-message

### 書式

```
     Command: OPER
  Parameters: <name> <password>
```

### 引数

- `<name> <password>`

### 説明

The `OPER` command is used by a normal user to obtain IRC operator privileges. Both parameters are required for the command to be successful.

If the client does not send the correct password for the given name, the server replies with an `ERR_PASSWDMISMATCH` message and the request is not successful.

If the client is not connecting from a valid host for the given name, the server replies with an `ERR_NOOPERHOST` message and the request is not successful.

If the supplied name and password are both correct, and the user is connecting from a valid host, the `RPL_YOUREOPER` message is sent to the user. The user will also receive a `MODE` message indicating their new user modes, and other messages may be sent.

The `<name>` specified by this command is separate to the accounts specified by SASL authentication, and is generally stored in the IRCd configuration.

### 原典間の違い

引数書式または収録状況が原典間で異なります。modern: `<name> <password>`。RFC 1459: `<user> <password>`。詳細は「原典間の違い」分類の項目を参照してください。

### 使用例

```
  OPER foo bar                ; Attempt to register as an operator
                              using a name of "foo" and the password "bar".
```

### 関連項目

- ERR_NEEDMOREPARAMS (461)（numeric 応答）
- ERR_PASSWDMISMATCH (464)（numeric 応答）
- ERR_NOOPERHOST (491)（numeric 応答）
- RPL_YOUREOPER (381)（numeric 応答）
- コマンド引数書式の違い（原典間の違い）
- コマンド集合の違い（追加・廃止）（原典間の違い）
- MODE コマンド（コマンド）

---

## QUIT コマンド
<!-- slug: cmd-quit -->
**分類:** コマンド
**コマンド名:** QUIT
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#quit-message

### 書式

```
    Command: QUIT
 Parameters: [<reason>]
```

### 引数

- `[<reason>]`

### 説明

The `QUIT` command is used to terminate a client’s connection to the server. The server acknowledges this by replying with an `ERROR` message and closing the connection to the client.

This message may also be sent from the server to a client to show that a client has exited from the network. This is typically only dispatched to clients that share a channel with the exiting user. When the `QUIT` message is sent to clients, `<source>` represents the client that has exited the network.

When connections are terminated by a client-sent `QUIT` command, servers SHOULD prepend `<reason>` with the ASCII string `"Quit: "` when sending `QUIT` messages to other clients, to represent that this user terminated the connection themselves. This applies even if `<reason>` is empty, in which case the reason sent to other clients SHOULD be just this `"Quit: "` string. However, clients SHOULD NOT change behaviour based on the prefix of `QUIT` message reasons, as this is not required behaviour from servers.

When a netsplit (the disconnecting of two servers) occurs, a `QUIT` message is generated for each client that has exited the network, distributed in the same way as ordinary `QUIT` messages. The `<reason>` on these `QUIT` messages SHOULD be composed of the names of the two servers involved, separated by a SPACE `(' ', 0x20)`. The first name is that of the server which is still connected and the second name is that of the server which has become disconnected. If servers wish to hide or obscure the names of the servers involved, the `<reason>` on these messages MAY also be the literal ASCII string `"*.net *.split"` (i.e. the two server names are replaced with `"*.net"` and `"*.split"`). Software that implements the IRCv3 `batch` Extension should also look at the `netsplit` and `netjoin` batch types.

If a client connection is closed without the client issuing a `QUIT` command to the server, the server MUST distribute a `QUIT` message to other clients informing them of this, distributed in the same was an ordinary `QUIT` message. Servers MUST fill `<reason>` with a message reflecting the nature of the event which caused it to happen. For instance, `"Ping timeout: 120 seconds"`, `"Excess Flood"`, and `"Too many connections from this IP"` are examples of relevant reasons for closing or for a connection with a client to have been closed.

Message Example:

### 原典間の違い

引数書式または収録状況が原典間で異なります。modern: `[<reason>]`。RFC 1459: `[<Quit message>]`。RFC 2812: `[ <Quit Message> ]`。詳細は「原典間の違い」分類の項目を参照してください。

### 使用例

```
  QUIT :Gone to have lunch         ; Client exiting from the network
```

```
  :dan-!d@localhost QUIT :Quit: Bye for now!
                                   ; dan- is exiting the network with
                                   the message: "Quit: Bye for now!"
```

### 関連項目

- コマンド引数書式の違い（原典間の違い）
- コマンド集合の違い（追加・廃止）（原典間の違い）
- ERROR コマンド（コマンド）

---

## ERROR コマンド
<!-- slug: cmd-error -->
**分類:** コマンド
**コマンド名:** ERROR
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#error-message

### 書式

```
    Command: ERROR
 Parameters: <reason>
```

### 引数

- `<reason>`

### 説明

This message is sent from a server to a client to report a fatal error, before terminating the client’s connection.

This MUST only be used to report fatal errors. Regular errors should use the appropriate numerics or the IRCv3 standard replies framework.

### 原典間の違い

引数書式または収録状況が原典間で異なります。modern: `<reason>`。RFC 1459: `<error message>`。RFC 2812: `<error message>`。詳細は「原典間の違い」分類の項目を参照してください。

### 使用例

```
  ERROR :Connection timeout        ; Server closing a client connection because it
                                   is unresponsive.
```

### 関連項目

- コマンド引数書式の違い（原典間の違い）
- コマンド集合の違い（追加・廃止）（原典間の違い）

---

## JOIN コマンド
<!-- slug: cmd-join -->
**分類:** コマンド
**コマンド名:** JOIN
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#join-message

### 書式

```
     Command: JOIN
  Parameters: <channel>{,<channel>} [<key>{,<key>}]
  Alt Params: 0
```

### 引数

- `<channel>{,<channel>} [<key>{,<key>}] Alt Params: 0`

### 説明

The `JOIN` command indicates that the client wants to join the given channel(s), each channel using the given key for it. The server receiving the command checks whether or not the client can join the given channel, and processes the request. Servers MUST process the parameters of this command as lists on incoming commands from clients, with the first `<key>` being used for the first `<channel>`, the second `<key>` being used for the second `<channel>`, etc.

While a client is joined to a channel, they receive all relevant information about that channel including the `JOIN`, `PART`, `KICK`, and `MODE` messages affecting the channel. They receive all `PRIVMSG` and `NOTICE` messages sent to the channel, and they also receive `QUIT` messages from other clients joined to the same channel (to let them know those users have left the channel and the network). This allows them to keep track of other channel members and channel modes.

If a client’s `JOIN` command to the server is successful, the server MUST send, in this order:

  
- A `JOIN` message with the client as the message `<source>` and the channel they have joined as the first parameter of the message.
  
- The channel’s topic (with `RPL_TOPIC` `(332)` and optionally `RPL_TOPICWHOTIME` `(333)`), and no message if the channel does not have a topic.
  
- A list of users currently joined to the channel (with one or more `RPL_NAMREPLY` `(353)` numerics followed by a single `RPL_ENDOFNAMES` `(366)` numeric). These `RPL_NAMREPLY` messages sent by the server MUST include the requesting client that has just joined the channel.

The key, client limit , ban - exception, invite-only - exception, and other (depending on server software) channel modes affect whether or not a given client may join a channel. More information on each of these modes and how they affect the `JOIN` command is available in their respective sections.

Servers MAY restrict the number of channels a client may be joined to at one time. This limit SHOULD be defined in the `CHANLIMIT` `RPL_ISUPPORT` parameter. If the client cannot join this channel because they would be over their limit, they will receive an `ERR_TOOMANYCHANNELS` `(405)` reply and the command will fail.

Note that this command also accepts the special argument of `("0", 0x30)` instead of any of the usual parameters, which requests that the sending client leave all channels they are currently connected to. The server will process this command as though the client had sent a `PART` command for each channel they are a member of.

This message may be sent from a server to a client to notify the client that someone has joined a channel. In this case, the message `<source>` will be the client who is joining, and `<channel>` will be the channel which that client has joined. Servers SHOULD NOT send multiple channels in this message to clients, and SHOULD distribute these multiple-channel `JOIN` messages as a series of messages with a single channel name on each.

Message Examples:

See also:

  
- IRCv3 `extended-join` Extension

### 原典間の違い

引数書式または収録状況が原典間で異なります。modern: `<channel>{,<channel>} [<key>{,<key>}]
  Alt Params: 0`。RFC 1459: `<channel>{,<channel>} [<key>{,<key>}]`。RFC 2812: `( <channel> *( "," <channel> ) [ <key> *( "," <key> ) ] ) / "0"`。詳細は「原典間の違い」分類の項目を参照してください。

### 使用例

```
  JOIN #foobar                    ; join channel #foobar.

  JOIN &foo fubar                 ; join channel &foo using key "fubar".

  JOIN #foo,&bar fubar            ; join channel #foo using key "fubar"
                                  and &bar using no key.

  JOIN #foo,#bar fubar,foobar     ; join channel #foo using key "fubar".
                                  and channel #bar using key "foobar".

  JOIN #foo,#bar                  ; join channels #foo and #bar.
```

```
  :WiZ JOIN #Twilight_zone        ; WiZ is joining the channel
                                  #Twilight_zone

  :dan-!d@localhost JOIN #test    ; dan- is joining the channel #test
```

### 関連項目

- ERR_NEEDMOREPARAMS (461)（numeric 応答）
- ERR_NOSUCHCHANNEL (403)（numeric 応答）
- ERR_TOOMANYCHANNELS (405)（numeric 応答）
- ERR_BADCHANNELKEY (475)（numeric 応答）
- ERR_BANNEDFROMCHAN (474)（numeric 応答）
- ERR_CHANNELISFULL (471)（numeric 応答）
- ERR_INVITEONLYCHAN (473)（numeric 応答）
- ERR_BADCHANMASK (476)（numeric 応答）
- RPL_TOPIC (332)（numeric 応答）
- RPL_TOPICWHOTIME (333)（numeric 応答）
- RPL_NAMREPLY (353)（numeric 応答）
- RPL_ENDOFNAMES (366)（numeric 応答）
- コマンド引数書式の違い（原典間の違い）
- コマンド集合の違い（追加・廃止）（原典間の違い）
- Key Channel Mode（モード・プレフィックス）
- Client Limit Channel Mode（モード・プレフィックス）
- Ban Channel Mode（モード・プレフィックス）
- Invite-Only Channel Mode（モード・プレフィックス）
- Invite-Exception Channel Mode（モード・プレフィックス）
- CHANLIMIT パラメータ（ISUPPORT パラメータ）
- PART コマンド（コマンド）

---

## PART コマンド
<!-- slug: cmd-part -->
**分類:** コマンド
**コマンド名:** PART
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#part-message

### 書式

```
     Command: PART
  Parameters: <channel>{,<channel>} [<reason>]
```

### 引数

- `<channel>{,<channel>} [<reason>]`

### 説明

The `PART` command removes the client from the given channel(s). On sending a successful `PART` command, the user will receive a `PART` message from the server for each channel they have been removed from. `<reason>` is the reason that the client has left the channel(s).

For each channel in the parameter of this command, if the channel exists and the client is not joined to it, they will receive an `ERR_NOTONCHANNEL` `(442)` reply and that channel will be ignored. If the channel does not exist, the client will receive an `ERR_NOSUCHCHANNEL` `(403)` reply and that channel will be ignored.

This message may be sent from a server to a client to notify the client that someone has been removed from a channel. In this case, the message `<source>` will be the client who is being removed, and `<channel>` will be the channel which that client has been removed from. Servers SHOULD NOT send multiple channels in this message to clients, and SHOULD distribute these multiple-channel `PART` messages as a series of messages with a single channel name on each. If a `PART` message is distributed in this way, `<reason>` (if it exists) should be on each of these messages.

Message Examples:

### 原典間の違い

引数書式または収録状況が原典間で異なります。modern: `<channel>{,<channel>} [<reason>]`。RFC 1459: `<channel>{,<channel>}`。RFC 2812: `<channel> *( "," <channel> ) [ <Part Message> ]`。詳細は「原典間の違い」分類の項目を参照してください。

### 使用例

```
  PART #twilight_zone             ; leave channel "#twilight_zone"

  PART #oz-ops,&group5            ; leave both channels "&group5" and
                                  "#oz-ops".
```

```
  :dan-!d@localhost PART #test    ; dan- is leaving the channel #test
```

### 関連項目

- ERR_NEEDMOREPARAMS (461)（numeric 応答）
- ERR_NOSUCHCHANNEL (403)（numeric 応答）
- ERR_NOTONCHANNEL (442)（numeric 応答）
- コマンド引数書式の違い（原典間の違い）
- コマンド集合の違い（追加・廃止）（原典間の違い）

---

## TOPIC コマンド
<!-- slug: cmd-topic -->
**分類:** コマンド
**コマンド名:** TOPIC
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#topic-message

### 書式

```
     Command: TOPIC
  Parameters: <channel> [<topic>]
```

### 引数

- `<channel> [<topic>]`

### 説明

The `TOPIC` command is used to change or view the topic of the given channel. If `<topic>` is not given, either `RPL_TOPIC` or `RPL_NOTOPIC` is returned specifying the current channel topic or lack of one. If `<topic>` is an empty string, the topic for the channel will be cleared.

If the client sending this command is not joined to the given channel, and tries to view its’ topic, the server MAY return the `ERR_NOTONCHANNEL` `(442)` numeric and have the command fail.

If `RPL_TOPIC` is returned to the client sending this command, `RPL_TOPICWHOTIME` SHOULD also be sent to that client.

If the protected topic mode is set on a channel, then clients MUST have appropriate channel permissions to modify the topic of that channel. If a client does not have appropriate channel permissions and tries to change the topic, the `ERR_CHANOPRIVSNEEDED` `(482)` numeric is returned and the command will fail.

If the topic of a channel is changed or cleared, every client in that channel (including the author of the topic change) will receive a `TOPIC` command with the new topic as argument (or an empty argument if the topic was cleared) alerting them to how the topic has changed. If the `<topic>` param is provided but the same as the previous topic (ie. it is unchanged), servers MAY notify the author and/or other users anyway.

Clients joining the channel in the future will receive a `RPL_TOPIC` numeric (or lack thereof) accordingly.

### 使用例

```
  TOPIC #test :New topic          ; Setting the topic on "#test" to
                                  "New topic".

  TOPIC #test :                   ; Clearing the topic on "#test"

  TOPIC #test                     ; Checking the topic for "#test"
```

### 関連項目

- ERR_NEEDMOREPARAMS (461)（numeric 応答）
- ERR_NOSUCHCHANNEL (403)（numeric 応答）
- ERR_NOTONCHANNEL (442)（numeric 応答）
- ERR_CHANOPRIVSNEEDED (482)（numeric 応答）
- RPL_NOTOPIC (331)（numeric 応答）
- RPL_TOPIC (332)（numeric 応答）
- RPL_TOPICWHOTIME (333)（numeric 応答）
- コマンド引数書式の違い（原典間の違い）
- コマンド集合の違い（追加・廃止）（原典間の違い）
- Protected Topic Mode（モード・プレフィックス）

---

## NAMES コマンド
<!-- slug: cmd-names -->
**分類:** コマンド
**コマンド名:** NAMES
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#names-message

### 書式

```
     Command: NAMES
  Parameters: <channel>{,<channel>}
```

### 引数

- `<channel>{,<channel>}`

### 説明

The `NAMES` command is used to view the nicknames joined to a channel and their channel membership prefixes. The param of this command is a list of channel names, delimited by a comma `(",", 0x2C)` character.

The channel names are evaluated one-by-one. For each channel that exists and they are able to see the users in, the server returns one of more `RPL_NAMREPLY` numerics containing the users joined to the channel and a single `RPL_ENDOFNAMES` numeric. If the channel name is invalid or the channel does not exist, one `RPL_ENDOFNAMES` numeric containing the given channel name should be returned. If the given channel has the secret channel mode set and the user is not joined to that channel, one `RPL_ENDOFNAMES` numeric is returned. Users with the invisible user mode set are not shown in channel responses unless the requesting client is also joined to that channel.

Servers MAY allow more than one target channel. They can advertise the maximum the number of target users per `NAMES` command via the `TARGMAX` `RPL_ISUPPORT` parameter.

See also:

  
- IRCv3 `multi-prefix` Extension

  
- IRCv3 `userhost-in-names` Extension

### 原典間の違い

引数書式または収録状況が原典間で異なります。modern: `<channel>{,<channel>}`。RFC 1459: `[<channel>{,<channel>}]`。RFC 2812: `[ <channel> *( "," <channel> ) [ <target> ] ]`。詳細は「原典間の違い」分類の項目を参照してください。

### 使用例

```
  NAMES #twilight_zone,#42        ; List all visible users on
                                  "#twilight_zone" and "#42".

  NAMES                           ; Attempt to list all visible users on
                                  the network, which SHOULD be responded to
                                  as specified above.
```

### 関連項目

- RPL_NAMREPLY (353)（numeric 応答）
- RPL_ENDOFNAMES (366)（numeric 応答）
- コマンド引数書式の違い（原典間の違い）
- コマンド集合の違い（追加・廃止）（原典間の違い）
- Secret Channel Mode（モード・プレフィックス）
- Invisible User Mode（モード・プレフィックス）
- TARGMAX パラメータ（ISUPPORT パラメータ）

---

## LIST コマンド
<!-- slug: cmd-list -->
**分類:** コマンド
**コマンド名:** LIST
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#list-message

### 書式

```
     Command: LIST
  Parameters: [<channel>{,<channel>}] [<elistcond>{,<elistcond>}]
```

### 引数

- `[<channel>{,<channel>}] [<elistcond>{,<elistcond>}]`

### 説明

The `LIST` command is used to get a list of channels along with some information about each channel. Both parameters to this command are optional as they have different syntaxes.

The first possible parameter to this command is a list of channel names, delimited by a comma `(",", 0x2C)` character. If this parameter is given, the information for only the given channels is returned. If this parameter is not given, the information about all visible channels (those not hidden by the secret channel mode rules) is returned.

The second possible parameter to this command is a list of conditions as defined in the `ELIST` `RPL_ISUPPORT` parameter, delimited by a comma `(",", 0x2C)` character. Clients MUST NOT submit an `ELIST` condition unless the server has explicitly defined support for that condition with the `ELIST` token. If this parameter is supplied, the server filters the returned list of channels with the given conditions as specified in the `ELIST` documentation.

In response to a successful `LIST` command, the server MAY send one `RPL_LISTSTART` numeric, MUST send back zero or more `RPL_LIST` numerics, and MUST send back one `RPL_LISTEND` numeric.

### 原典間の違い

引数書式または収録状況が原典間で異なります。modern: `[<channel>{,<channel>}] [<elistcond>{,<elistcond>}]`。RFC 1459: `[<channel>{,<channel>} [<server>]]`。RFC 2812: `[ <channel> *( "," <channel> ) [ <target> ] ]`。詳細は「原典間の違い」分類の項目を参照してください。

### 使用例

```
  LIST                            ; Command to list all channels

  LIST #twilight_zone,#42         ; Command to list the channels
                                  "#twilight_zone" and "#42".

  LIST >3                         ; Command to list all channels with
                                  more than three users.

  LIST C>60                       ; Command to list all channels with
                                  created at least 60 minutes ago

  LIST T<60                       ; Command to list all channels with
                                  a topic changed within the last 60 minutes
```

### 関連項目

- RPL_LISTSTART (321)（numeric 応答）
- RPL_LIST (322)（numeric 応答）
- RPL_LISTEND (323)（numeric 応答）
- コマンド引数書式の違い（原典間の違い）
- コマンド集合の違い（追加・廃止）（原典間の違い）
- Secret Channel Mode（モード・プレフィックス）
- ELIST パラメータ（ISUPPORT パラメータ）

---

## INVITE コマンド
<!-- slug: cmd-invite -->
**分類:** コマンド
**コマンド名:** INVITE
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#invite-message

### 書式

```
     Command: INVITE
  Parameters: <nickname> <channel>
```

### 引数

- `<nickname> <channel>`

### 説明

The `INVITE` command is used to invite a user to a channel.  The parameter `<nickname>` is the nickname of the person to be invited to the target channel `<channel>`.

The target channel SHOULD exist (at least one user is on it).  Otherwise, the server SHOULD reject the command with the `ERR_NOSUCHCHANNEL` numeric.

Only members of the channel are allowed to invite other users.  Otherwise, the server MUST reject the command with the `ERR_NOTONCHANNEL` numeric.

Servers MAY reject the command with the `ERR_CHANOPRIVSNEEDED` numeric. In particular, they SHOULD reject it when the channel has invite-only mode set, and the user is not a channel operator.

If the user is already on the target channel, the server MUST reject the command with the `ERR_USERONCHANNEL` numeric.

When the invite is successful, the server MUST send a `RPL_INVITING` numeric to the command issuer, and an `INVITE` message, with the issuer as `<source>`, to the target user.  Other channel members SHOULD NOT be notified.

Message Examples:

See also:

  
- IRCv3 `invite-notify` Extension

#### 
Invite list

Servers MAY allow the `INVITE` with no parameter, and reply with a list of channels the sender is invited to as `RPL_INVITELIST` `(336)` numerics, ending with a `RPL_ENDOFINVITELIST` `(337)` numeric.

Some rare implementations use numerics 346/347 instead of 336/337 as `RPL_INVITELIST`/`RPL_ENDOFINVITELIST`. You should check the server you are using implements them as expected.

346/347 now generally stands for `RPL_INVEXLIST`/`RPL_ENDOFINVEXLIST`, used for invite-exception list.

### 使用例

```
  INVITE Wiz #foo_bar    ; Invite Wiz to #foo_bar
```

```
  :dan-!d@localhost INVITE Wiz #test    ; dan- has invited Wiz
                                        to the channel #test
```

### 関連項目

- RPL_INVITING (341)（numeric 応答）
- ERR_NEEDMOREPARAMS (461)（numeric 応答）
- ERR_NOSUCHCHANNEL (403)（numeric 応答）
- ERR_NOTONCHANNEL (442)（numeric 応答）
- ERR_CHANOPRIVSNEEDED (482)（numeric 応答）
- ERR_USERONCHANNEL (443)（numeric 応答）
- コマンド引数書式の違い（原典間の違い）
- コマンド集合の違い（追加・廃止）（原典間の違い）
- Invite-Only Channel Mode（モード・プレフィックス）
- Invite-Exception Channel Mode（モード・プレフィックス）

---

## KICK コマンド
<!-- slug: cmd-kick -->
**分類:** コマンド
**コマンド名:** KICK
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#kick-message

### 書式

```
      Command: KICK
   Parameters: <channel> <user> *( "," <user> ) [<comment>]
```

### 引数

- `<channel> <user> *( "," <user> ) [<comment>]`

### 説明

The KICK command can be used to request the forced removal of a user from a channel.
It causes the `<user>` to be removed from the `<channel>` by force.

This message may be sent from a server to a client to notify the client that someone has been removed from a channel. In this case, the message `<source>` will be the client who sent the kick, and `<channel>` will be the channel which the target client has been removed from.

If no comment is given, the server SHOULD use a default message instead.

Servers MUST NOT send multiple users in this message to clients, and MUST distribute these multiple-user `KICK` messages as a series of messages with a single user name on each.
This is necessary to maintain backward compatibility with existing client software.
If a `KICK` message is distributed in this way, `<comment>` (if it exists) should be on each of these messages.

Servers MAY limit the number of target users per `KICK` command via the `TARGMAX` parameter of `RPL_ISUPPORT`, and silently drop targets if the number of targets exceeds the limit.

Deprecated Numeric Reply:

  
- 
`ERR_BADCHANMASK` `(476)`

### 原典間の違い

引数書式または収録状況が原典間で異なります。modern: `<channel> <user> *( "," <user> ) [<comment>]`。RFC 1459: `<channel> <user> [<comment>]`。RFC 2812: `<channel> *( "," <channel> ) <user> *( "," <user> ) [<comment>]`。詳細は「原典間の違い」分類の項目を参照してください。

### 使用例

```
   KICK #Finnish Matthew           ; Command to kick Matthew from
                                   #Finnish

   KICK &Melbourne Matthew         ; Command to kick Matthew from
                                   &Melbourne

   KICK #Finnish John :Speaking English
                                   ; Command to kick John from #Finnish
                                   using "Speaking English" as the
                                   reason (comment).

   :WiZ!jto@tolsun.oulu.fi KICK #Finnish John
                                   ; KICK message on channel #Finnish
                                   from WiZ to remove John from channel
```

### 関連項目

- ERR_NEEDMOREPARAMS (461)（numeric 応答）
- ERR_NOSUCHCHANNEL (403)（numeric 応答）
- ERR_CHANOPRIVSNEEDED (482)（numeric 応答）
- ERR_USERNOTINCHANNEL (441)（numeric 応答）
- ERR_NOTONCHANNEL (442)（numeric 応答）
- コマンド引数書式の違い（原典間の違い）
- コマンド集合の違い（追加・廃止）（原典間の違い）
- TARGMAX パラメータ（ISUPPORT パラメータ）

---

## MOTD コマンド
<!-- slug: cmd-motd -->
**分類:** コマンド
**コマンド名:** MOTD
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#motd-message

### 書式

```
     Command: MOTD
  Parameters: [<target>]
```

### 引数

- `[<target>]`

### 説明

The `MOTD` command is used to get the “Message of the Day” of the given server. If `<target>` is not given, the MOTD of the server the client is connected to should be returned.

If `<target>` is a server, the MOTD for that server is requested. If `<target>` is given and a matching server cannot be found, the server will respond with the `ERR_NOSUCHSERVER` numeric and the command will fail.

If the MOTD can be found, one `RPL_MOTDSTART` numeric is returned, followed by one or more `RPL_MOTD` numeric, then one `RPL_ENDOFMOTD` numeric.

If the MOTD does not exist or could not be found, the `ERR_NOMOTD` numeric is returned.

### 原典間の違い

引数書式または収録状況が原典間で異なります。modern: `[<target>]`。RFC 1459 にはコマンド節がありません。詳細は「原典間の違い」分類の項目を参照してください。

### 使用例

原典に記述例はありません。

### 関連項目

- ERR_NOSUCHSERVER (402)（numeric 応答）
- ERR_NOMOTD (422)（numeric 応答）
- RPL_MOTDSTART (375)（numeric 応答）
- RPL_MOTD (372)（numeric 応答）
- RPL_ENDOFMOTD (376)（numeric 応答）
- コマンド引数書式の違い（原典間の違い）
- コマンド集合の違い（追加・廃止）（原典間の違い）

---

## VERSION コマンド
<!-- slug: cmd-version -->
**分類:** コマンド
**コマンド名:** VERSION
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#version-message

### 書式

```
     Command: VERSION
  Parameters: [<target>]
```

### 引数

- `[<target>]`

### 説明

The `VERSION` command is used to query the version of the software and the `RPL_ISUPPORT` parameters of the given server. If `<target>` is not given, the information for the server the client is connected to should be returned.

If `<target>` is a server, the information for that server is requested. If `<target>` is a client, the information for the server that client is connected to is requested. If `<target>` is given and a matching server cannot be found, the server will respond with the `ERR_NOSUCHSERVER` numeric and the command will fail.

Wildcards are allowed in the `<target>` parameter.

Upon receiving a `VERSION` command, the given server SHOULD respond with one `RPL_VERSION` reply and one or more `RPL_ISUPPORT` replies.

### 原典間の違い

引数書式または収録状況が原典間で異なります。modern: `[<target>]`。RFC 1459: `[<server>]`。詳細は「原典間の違い」分類の項目を参照してください。

### 使用例

```
  :Wiz VERSION *.se               ; message from Wiz to check the
                                  version of a server matching "*.se"

  VERSION tolsun.oulu.fi          ; check the version of server
                                  "tolsun.oulu.fi".
```

### 関連項目

- ERR_NOSUCHSERVER (402)（numeric 応答）
- RPL_ISUPPORT (005)（numeric 応答）
- RPL_VERSION (351)（numeric 応答）
- コマンド引数書式の違い（原典間の違い）
- コマンド集合の違い（追加・廃止）（原典間の違い）

---

## ADMIN コマンド
<!-- slug: cmd-admin -->
**分類:** コマンド
**コマンド名:** ADMIN
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#admin-message

### 書式

```
     Command: ADMIN
  Parameters: [<target>]
```

### 引数

- `[<target>]`

### 説明

The `ADMIN` command is used to find the name of the administrator of the given server. If `<target>` is not given, the information for the server the client is connected to should be returned.

If `<target>` is a server, the information for that server is requested. If `<target>` is a client, the information for the server that client is connected to is requested. If `<target>` is given and a matching server cannot be found, the server will respond with the `ERR_NOSUCHSERVER` numeric and the command will fail.

Wildcards are allowed in the `<target>` parameter.

Upon receiving an `ADMIN` command, the given server SHOULD respond with the `RPL_ADMINME`, `RPL_ADMINLOC1`, `RPL_ADMINLOC2`, and `RPL_ADMINEMAIL` replies.

### 原典間の違い

引数書式または収録状況が原典間で異なります。modern: `[<target>]`。RFC 1459: `[<server>]`。詳細は「原典間の違い」分類の項目を参照してください。

### 使用例

```
  ADMIN tolsun.oulu.fi            ; request an ADMIN reply from
                                  tolsun.oulu.fi

  ADMIN syrk                      ; ADMIN request for the server to
                                  which the user syrk is connected
```

### 関連項目

- ERR_NOSUCHSERVER (402)（numeric 応答）
- RPL_ADMINME (256)（numeric 応答）
- RPL_ADMINLOC1 (257)（numeric 応答）
- RPL_ADMINLOC2 (258)（numeric 応答）
- RPL_ADMINEMAIL (259)（numeric 応答）
- コマンド引数書式の違い（原典間の違い）
- コマンド集合の違い（追加・廃止）（原典間の違い）

---

## CONNECT コマンド
<!-- slug: cmd-connect -->
**分類:** コマンド
**コマンド名:** CONNECT
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#connect-message

### 書式

```
     Command: CONNECT
  Parameters: <target server> [<port> [<remote server>]]
```

### 引数

- `<target server> [<port> [<remote server>]]`

### 説明

The `CONNECT` command forces a server to try to establish a new connection to another server. `CONNECT` is a privileged command and is available only to IRC Operators. If a remote server is given, the connection is attempted by that remote server to `<target server>` using `<port>`.

### 原典間の違い

引数書式または収録状況が原典間で異なります。modern: `<target server> [<port> [<remote server>]]`。RFC 2812: `<target server> <port> [ <remote server> ]`。詳細は「原典間の違い」分類の項目を参照してください。

### 使用例

```
  CONNECT tolsun.oulu.fi
  ; Attempt to connect the current server to tololsun.oulu.fi

  CONNECT eff.org 12765 csd.bu.edu
  ; Attempt to connect csu.bu.edu to eff.org on port 12765
```

### 関連項目

- ERR_NOSUCHSERVER (402)（numeric 応答）
- ERR_NEEDMOREPARAMS (461)（numeric 応答）
- ERR_NOPRIVILEGES (481)（numeric 応答）
- ERR_NOPRIVS (723)（numeric 応答）
- コマンド引数書式の違い（原典間の違い）
- コマンド集合の違い（追加・廃止）（原典間の違い）

---

## LUSERS コマンド
<!-- slug: cmd-lusers -->
**分類:** コマンド
**コマンド名:** LUSERS
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#lusers-message

### 書式

```
     Command: LUSERS
  Parameters: None
```

### 引数

- `None`

### 説明

Returns statistics about local and global users, as numeric replies.

Servers MUST reply with `RPL_LUSERCLIENT` and `RPL_LUSERME`, and SHOULD also include
all those defined below.

Clients SHOULD NOT try to parse the free-form text in the trailing parameter,
and rely on specific parameters instead.

  
- 
`RPL_LUSERCLIENT` `(251)`

  
- 
`RPL_LUSEROP` `(252)`

  
- 
`RPL_LUSERUNKNOWN` `(253)`

  
- 
`RPL_LUSERCHANNELS` `(254)`

  
- 
`RPL_LUSERME` `(255)`

  
- 
`RPL_LOCALUSERS` `(265)`

  
- 
`RPL_GLOBALUSERS` `(266)`

### 原典間の違い

引数書式または収録状況が原典間で異なります。modern: `None`。RFC 1459 にはコマンド節がありません。RFC 2812: `[ <mask> [ <target> ] ]`。詳細は「原典間の違い」分類の項目を参照してください。

### 使用例

原典に記述例はありません。

### 関連項目

- コマンド引数書式の違い（原典間の違い）
- コマンド集合の違い（追加・廃止）（原典間の違い）

---

## TIME コマンド
<!-- slug: cmd-time -->
**分類:** コマンド
**コマンド名:** TIME
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#time-message

### 書式

```
     Command: TIME
  Parameters: [<server>]
```

### 引数

- `[<server>]`

### 説明

The `TIME` command is used to query local time from the specified server. If the server parameter is not given, the server handling the command must reply to the query.

See also:

  
- IRCv3 `server-time` Extension

### 原典間の違い

引数書式または収録状況が原典間で異なります。modern: `[<server>]`。RFC 2812: `[ <target> ]`。詳細は「原典間の違い」分類の項目を参照してください。

### 使用例

```
  TIME tolsun.oulu.fi             ; check the time on the server
                                  "tolson.oulu.fi"

  :Angel TIME *.au                ; user angel checking the time on a
                                  server matching "*.au"
```

### 関連項目

- ERR_NOSUCHSERVER (402)（numeric 応答）
- RPL_TIME (391)（numeric 応答）
- コマンド引数書式の違い（原典間の違い）
- コマンド集合の違い（追加・廃止）（原典間の違い）

---

## STATS コマンド
<!-- slug: cmd-stats -->
**分類:** コマンド
**コマンド名:** STATS
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#stats-message

### 書式

```
     Command: STATS
  Parameters: <query> [<server>]
```

### 引数

- `<query> [<server>]`

### 説明

The `STATS` command is used to query statistics of a certain server. The specific queries supported by this command depend on the server that replies, although the server must be able to supply information as described by the queries below (or similar).

A query may be given by any single letter which is only checked by the destination server and is otherwise passed on by intermediate servers, ignored and unaltered.

The following queries are those found in current IRC implementations and provide a large portion of the setup and runtime information for that server. All servers should be able to supply a valid reply to a `STATS` query which is consistent with the reply formats currently used and the purpose of the query.

The currently supported queries are:

  
- 
`c` - returns a list of servers which the server may connect to or allow connections from;
  
- 
`h` - returns a list of servers which are either forced to be treated as leaves or allowed to act as hubs;
  
- 
`i` - returns a list of hosts which the server allows a client to connect from;
  
- 
`k` - returns a list of banned username/hostname combinations for that server;
  
- 
`l` - returns a list of the server’s connections, showing how long each connection has been established and the traffic over that connection in bytes and messages for each direction;
  
- 
`m` - returns a list of commands supported by the server and the usage count for each if the usage count is non zero;
  
- 
`o` - returns a list of hosts from which normal clients may become operators;
  
- 
`u` - returns a string showing how long the server has been up.
  
- 
`y` - show Y (Class) lines from server’s configuration file;

    Need to give this a good look-over. It's probably quite incorrect.

### 原典間の違い

引数書式または収録状況が原典間で異なります。modern: `<query> [<server>]`。RFC 1459: `[<query> [<server>]]`。RFC 2812: `[ <query> [ <target> ] ]`。詳細は「原典間の違い」分類の項目を参照してください。

### 使用例

```
  STATS m                         ; check the command usage for the
                                  server you are connected to

  :Wiz STATS c eff.org            ; request by WiZ for C/N line
                                  information from server eff.org
```

### 関連項目

- ERR_NOSUCHSERVER (402)（numeric 応答）
- ERR_NEEDMOREPARAMS (461)（numeric 応答）
- ERR_NOPRIVILEGES (481)（numeric 応答）
- ERR_NOPRIVS (723)（numeric 応答）
- RPL_STATSUPTIME (242)（numeric 応答）
- RPL_STATSCOMMANDS (212)（numeric 応答）
- RPL_ENDOFSTATS (219)（numeric 応答）
- コマンド引数書式の違い（原典間の違い）
- コマンド集合の違い（追加・廃止）（原典間の違い）

---

## HELP コマンド
<!-- slug: cmd-help -->
**分類:** コマンド
**コマンド名:** HELP
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#help-message

### 書式

```
     Command: HELP
  Parameters: [<subject>]
```

### 引数

- `[<subject>]`

### 説明

The `HELP` command is used to return documentation about the IRC server and the IRC commands it implements.

When receiving a `HELP` command, servers MUST either: reply with a single `ERR_HELPNOTFOUND` `(524)` message; or reply with a single `RPL_HELPSTART` `(704)` message, then arbitrarily many `RPL_HELPTXT` `(705)` messages, then a single `RPL_ENDOFHELP` `(706)`. Servers MAY return the `RPL_HELPTXT` `(705)` form for unknown subjects, especially if their reply would not fit in a single line.

The `RPL_HELPSTART` `(704)` message SHOULD be some sort of title and the first `RPL_HELPTXT` `(705)` message SHOULD be empty. This is what most servers do today.

Servers MAY define any `<subject>` they want.
Servers typically have documentation for most of the IRC commands they support.

Clients SHOULD gracefully handle older servers that reply to `HELP` with a set of `NOTICE` messages.
On these servers, the client may try sending the `HELPOP` command (with the same syntax specified here), which may return the numeric-based reply.

Clients SHOULD also gracefully handle servers that reply to `HELP` with a set of `290`/`291`/`292`/`293`/`294`/`295` numerics.

Numerics:

  
- 
`ERR_HELPNOTFOUND` `(524)`

  
- 
`RPL_HELPSTART` `(704)`

  
- 
`RPL_HELPTXT` `(705)`

  
- 
`RPL_ENDOFHELP` `(706)`

### 原典間の違い

引数書式または収録状況が原典間で異なります。modern: `[<subject>]`。RFC 1459 にはコマンド節がありません。RFC 2812 にはコマンド節がありません。詳細は「原典間の違い」分類の項目を参照してください。

### 使用例

```
  HELP                                                     ; request generic help
  :server 704 val * :** Help System **                     ; first line
  :server 705 val * :
  :server 705 val * :Try /HELP <command> for specific help,
  :server 705 val * :/HELP USERCMDS to list available
  :server 706 val * :commands, or join the #help channel   ; last line

  HELP PRIVMSG                                             ; request help on PRIVMSG
  :server 704 val PRIVMSG :** The PRIVMSG command **
  :server 705 val PRIVMSG :
  :server 705 val PRIVMSG :The /PRIVMSG command is the main way
  :server 706 val PRIVMSG :to send messages to other users.

  HELP :unknown subject                                    ; request help on "unknown subject"
  :server 524 val * :I do not know anything about this

  HELP :unknown subject
  :server 704 val * :** Help System **
  :server 705 val * :
  :server 705 val * :I do not know anything about this.
  :server 705 val * :
  :server 705 val * :Try /HELP USERCMDS to list available
  :server 706 val * :commands, or join the #help channel
```

### 関連項目

- コマンド引数書式の違い（原典間の違い）
- コマンド集合の違い（追加・廃止）（原典間の違い）
- NOTICE コマンド（コマンド）

---

## INFO コマンド
<!-- slug: cmd-info -->
**分類:** コマンド
**コマンド名:** INFO
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#info-message

### 書式

```
     Command: INFO
  Parameters: None
```

### 引数

- `None`

### 説明

The `INFO` command is used to return information which describes the server. This information usually includes the software name/version and its authors. Some other info that may be returned includes the patch level and compile date of the server, the copyright on the server software, and whatever miscellaneous information the server authors consider relevant.

Upon receiving an `INFO` command, the server will respond with zero or more `RPL_INFO` replies, followed by one `RPL_ENDOFINFO` numeric.

### 原典間の違い

引数書式または収録状況が原典間で異なります。modern: `None`。RFC 1459: `[<server>]`。RFC 2812: `[ <target> ]`。詳細は「原典間の違い」分類の項目を参照してください。

### 使用例

```
 INFO                            ; request info from the server
```

### 関連項目

- RPL_INFO (371)（numeric 応答）
- RPL_ENDOFINFO (374)（numeric 応答）
- コマンド引数書式の違い（原典間の違い）
- コマンド集合の違い（追加・廃止）（原典間の違い）

---

## MODE コマンド
<!-- slug: cmd-mode -->
**分類:** コマンド
**コマンド名:** MODE
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#mode-message

### 書式

```
     Command: MODE
  Parameters: <target> [<modestring> [<mode arguments>...]]
```

### 引数

- `<target> [<modestring> [<mode arguments>...]]`

### 説明

The `MODE` command is used to set or remove options (or *modes*) from a given target.

#### 
User mode

If `<target>` is a nickname that does not exist on the network, the `ERR_NOSUCHNICK` `(401)` numeric is returned. If `<target>` is a different nick than the user who sent the command, the `ERR_USERSDONTMATCH` `(502)` numeric is returned.

If `<modestring>` is not given, the `RPL_UMODEIS` `(221)` numeric is sent back containing the current modes of the target user.

If `<modestring>` is given, the supplied modes will be applied, and a `MODE` message will be sent to the user containing the changed modes. If one or more modes sent are not implemented on the server, the server MUST apply the modes that are implemented, and then send the `ERR_UMODEUNKNOWNFLAG` `(501)` in reply along with the `MODE` message.

#### 
Channel mode

If `<target>` is a channel that does not exist on the network, the `ERR_NOSUCHCHANNEL` `(403)` numeric is returned.

If `<modestring>` is not given, the `RPL_CHANNELMODEIS` `(324)` numeric is returned. Servers MAY choose to hide sensitive information such as channel keys when sending the current modes. Servers SHOULD also return the `RPL_CREATIONTIME` `(329)` numeric following `RPL_CHANNELMODEIS`.

If `<modestring>` is given, the user sending the command MUST have appropriate channel privileges on the target channel to change the modes given. If a user does not have appropriate privileges to change modes on the target channel, the server MUST NOT process the message, and `ERR_CHANOPRIVSNEEDED` `(482)` numeric is returned.
If the user has permission to change modes on the target, the supplied modes will be applied based on the type of the mode (see below).
For type A, B, and C modes, arguments will be sequentially obtained from `<mode arguments>`. If a type B or C mode does not have a parameter when being set, the server MUST ignore that mode.
If a type A mode has been sent without an argument, the contents of the list MUST be sent to the user, unless it contains sensitive information the user is not allowed to access.
When the server is done processing the modes, a `MODE` command is sent to all members of the channel containing the mode changes. Servers MAY choose to hide sensitive information when sending the mode changes.

`<modestring>` starts with a plus `('+',` `0x2B)` or minus `('-',` `0x2D)` character, and is made up of the following characters:

  
- 
**`'+'`**: Adds the following mode(s).
  
- 
**`'-'`**: Removes the following mode(s).
  
- 
**`'a-zA-Z'`**: Mode letters, indicating which modes are to be added/removed.

The ABNF representation for `<modestring>` is:

There are four categories of channel modes, defined as follows:

  
- 
**Type A**: Modes that add or remove an address to or from a list. These modes MUST always have a parameter when sent from the server to a client. A client MAY issue this type of mode without an argument to obtain the current contents of the list. The numerics used to retrieve contents of Type A modes depends on the specific mode. Also see the `EXTBAN` parameter.
  
- 
**Type B**: Modes that change a setting on a channel. These modes MUST always have a parameter.
  
- 
**Type C**: Modes that change a setting on a channel. These modes MUST have a parameter when being set, and MUST NOT have a parameter when being unset.
  
- 
**Type D**: Modes that change a setting on a channel. These modes MUST NOT have a parameter.

Channel mode letters, along with their types, are defined in the `CHANMODES` parameter. User mode letters are always **Type D** modes.

The meaning of standard (and/or well-used) channel and user mode letters can be found in the Channel Modes and User Modes sections. The meaning of any mode letters not in this list are defined by the server software and configuration.

Type A modes are lists that can be viewed. The method of viewing these lists is not standardised across modes and different numerics are used for each. The specific numerics used for these are outlined here:

  
- 
**Ban List `"+b"`**: Ban lists are returned with zero or more `RPL_BANLIST` `(367)` numerics, followed by one `RPL_ENDOFBANLIST` `(368)` numeric.
  
- 
**Exception List `"+e"`**: Exception lists are returned with zero or more `RPL_EXCEPTLIST` `(348)` numerics, followed by one `RPL_ENDOFEXCEPTLIST` `(349)` numeric.
  
- 
**Invite-Exception List `"+I"`**: Invite-exception lists are returned with zero or more `RPL_INVITELIST` `(336)` numerics, followed by one `RPL_ENDOFINVITELIST` `(337)` numeric.

After the initial `MODE` command is sent to the server, the client receives the above numerics detailing the entries that appear on the given list. Servers MAY choose to restrict the above information to channel operators, or to only those clients who have permissions to change the given list.

Message Examples:

Requesting modes for a channel:

Getting modes for a channel (and channel creation time):

### 原典間の違い

引数書式または収録状況が原典間で異なります。modern: `<target> [<modestring> [<mode arguments>...]]`。RFC 1459: ``。RFC 2812: `<nickname> *( ( "+" / "-" ) *( "i" / "w" / "o" / "O" / "r" ) )`。詳細は「原典間の違い」分類の項目を参照してください。

### 使用例

```
  modestring  =  1*( modeset )
  modeset     =  plusminus *( modechar )
  plusminus   =  %x2B / %x2D
                   ; + or -
  modechar    =  ALPHA
```

```
  MODE dan +i                     ; Setting the "invisible" user mode on dan.

  MODE #foobar +mb *@127.0.0.1    ; Setting the "moderated" channel mode and
                                  adding the "*@127.0.0.1" mask to the ban
                                  list of the #foobar channel.
```

```
  :dan!~h@localhost MODE #foobar -bl+i *@192.168.0.1
                                  ; dan unbanned the "*@192.168.0.1" mask,
                                  removed the client limit from, and set the
                                  #foobar channel to invite-only.

  :irc.example.com MODE #foobar +o bunny
                                  ; The irc.example.com server gave channel
                                  operator privileges to bunny on #foobar.
```

```
  MODE #foobar
```

### 関連項目

- コマンド引数書式の違い（原典間の違い）
- コマンド集合の違い（追加・廃止）（原典間の違い）
- モード文字定義の違い（原典間の違い）
- EXTBAN パラメータ（ISUPPORT パラメータ）
- CHANMODES パラメータ（ISUPPORT パラメータ）
- Ban Channel Mode（モード・プレフィックス）
- Exception Channel Mode（モード・プレフィックス）
- Invite-Exception Channel Mode（モード・プレフィックス）

---

## PRIVMSG コマンド
<!-- slug: cmd-privmsg -->
**分類:** コマンド
**コマンド名:** PRIVMSG
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#privmsg-message

### 書式

```
     Command: PRIVMSG
  Parameters: <target>{,<target>} <text to be sent>
```

### 引数

- `<target>{,<target>} <text to be sent>`

### 説明

The `PRIVMSG` command is used to send private messages between users, as well as to send messages to channels. `<target>` is the nickname of a client or the name of a channel.

If `<target>` is a channel name and the client is banned and not covered by a ban exception, the message will not be delivered and the command will silently fail. Channels with the moderated mode active may block messages from certain users. Other channel modes may affect the delivery of the message or cause the message to be modified before delivery, and these modes are defined by the server software and configuration being used.

If a message cannot be delivered to a channel, the server SHOULD respond with an `ERR_CANNOTSENDTOCHAN` `(404)` numeric to let the user know that this message could not be delivered.

If `<target>` is a channel name, it may be prefixed with one or more channel membership prefix character (`@`, `+`, etc) and the message will be delivered only to the members of that channel with the given or higher status in the channel. Servers that support this feature will list the prefixes which this is supported for in the `STATUSMSG` `RPL_ISUPPORT` parameter, and this SHOULD NOT be attempted by clients unless the prefix has been advertised in this token.

If `<target>` is a user and that user has been set as away, the server may reply with an `RPL_AWAY` `(301)` numeric and the command will continue.

The `PRIVMSG` message is sent from the server to client to deliver a message to that client. The `<source>` of the message represents the user or server that sent the message, and the `<target>` represents the target of that `PRIVMSG` (which may be the client, a channel, etc).

When the `PRIVMSG` message is sent from a server to a client and `<target>` starts with a dollar character `('$', 0x24)`, the message is a broadcast sent to all clients on one or multiple servers.
    There are strange "X@Y" target rules and such which are noted in the examples of the original PRIVMSG RFC section. We need to check to make sure modern servers actually process them properly, and if so then specify them.
Message Examples:

### 原典間の違い

引数書式または収録状況が原典間で異なります。modern: `<target>{,<target>} <text to be sent>`。RFC 1459: `<receiver>{,<receiver>} <text to be sent>`。RFC 2812: `<msgtarget> <text to be sent>`。詳細は「原典間の違い」分類の項目を参照してください。

### 使用例

```
  PRIVMSG Angel :yes I'm receiving it !
                                  ; Command to send a message to Angel.

  PRIVMSG %#bunny :Hi! I have a problem!
                                  ; Command to send a message to halfops
                                  and chanops on #bunny.

  PRIVMSG @%#bunny :Hi! I have a problem!
                                  ; Command to send a message to halfops
                                  and chanops on #bunny. This command is
                                  functionally identical to the above
                                  command.
```

```
  :Angel PRIVMSG Wiz :Hello are you receiving this message ?
                                  ; Message from Angel to Wiz.

  :dan!~h@localhost PRIVMSG #coolpeople :Hi everyone!
                                  ; Message from dan to the channel
                                  #coolpeople
```

### 関連項目

- ERR_NOSUCHNICK (401)（numeric 応答）
- ERR_NOSUCHSERVER (402)（numeric 応答）
- ERR_CANNOTSENDTOCHAN (404)（numeric 応答）
- ERR_NORECIPIENT (411)（numeric 応答）
- ERR_NOTEXTTOSEND (412)（numeric 応答）
- RPL_AWAY (301)（numeric 応答）
- コマンド引数書式の違い（原典間の違い）
- コマンド集合の違い（追加・廃止）（原典間の違い）
- Ban Channel Mode（モード・プレフィックス）
- Moderated Channel Mode（モード・プレフィックス）
- STATUSMSG パラメータ（ISUPPORT パラメータ）

---

## NOTICE コマンド
<!-- slug: cmd-notice -->
**分類:** コマンド
**コマンド名:** NOTICE
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#notice-message

### 書式

```
     Command: NOTICE
  Parameters: <target>{,<target>} <text to be sent>
```

### 引数

- `<target>{,<target>} <text to be sent>`

### 説明

The `NOTICE` command is used to send notices between users, as well as to send notices to channels. `<target>` is interpreted the same way as it is for the `PRIVMSG` command.

The `NOTICE` message is used similarly to `PRIVMSG`. The difference between `NOTICE` and `PRIVMSG` is that automatic replies must never be sent in response to a `NOTICE` message. This rule also applies to servers – they must not send any error back to the client on receipt of a `NOTICE` command. The intention of this is to avoid loops between a client automatically sending something in response to something it received. This is typically used by ‘bots’ (a client with a program, and not a user, controlling their actions) and also for server messages to clients.

One thing for bot authors to note is that the `NOTICE` message may be interpreted differently by various clients. Some clients highlight or interpret any `NOTICE` sent to a channel in the same way that a `PRIVMSG` with their nickname gets interpreted. This means that users may be irritated by the use of `NOTICE` messages rather than `PRIVMSG` messages by clients or bots, and they are not commonly used by client bots for this reason.

### 原典間の違い

引数書式または収録状況が原典間で異なります。modern: `<target>{,<target>} <text to be sent>`。RFC 1459: `<nickname> <text>`。RFC 2812: `<msgtarget> <text>`。詳細は「原典間の違い」分類の項目を参照してください。

### 使用例

原典に記述例はありません。

### 関連項目

- PRIVMSG コマンド（コマンド）
- コマンド引数書式の違い（原典間の違い）
- コマンド集合の違い（追加・廃止）（原典間の違い）

---

## WHO コマンド
<!-- slug: cmd-who -->
**分類:** コマンド
**コマンド名:** WHO
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#who-message

### 書式

```
     Command: WHO
  Parameters: <mask>
```

### 引数

- `<mask>`

### 説明

This command is used to query a list of users who match the provided mask.
The server will answer this command with zero, one or more `RPL_WHOREPLY`, and end the list with `RPL_ENDOFWHO`.

The mask can be one of the following:

  
- A channel name, in which case the channel members are listed.
  
- An exact nickname, in which case a single user is returned.
  
- A mask pattern, in which case all visible users whose nickname matches are listed. Servers MAY match other user-specific values, such as the hostname, server, real name or username. Servers MAY not support mask patterns and return an empty list.

Visible users are users who either aren’t invisible (user mode `+i`) or have a common channel with the requesting client.
Servers MAY filter or limit visible users replies arbitrarily.

See also:

  
- IRCv3 `multi-prefix` Extension

  
- WHOX

#### 
Examples

Reply Examples:

### 原典間の違い

引数書式または収録状況が原典間で異なります。modern: `<mask>`。RFC 1459: `[<name> [<o>]]`。RFC 2812: `[ <mask> [ "o" ] ]`。詳細は「原典間の違い」分類の項目を参照してください。

### 使用例

```
  WHO emersion        ; request information on user "emersion"
  WHO #ircv3          ; list users in the "#ircv3" channel
```

```
  :calcium.libera.chat 352 dan #ircv3 ~emersion sourcehut/staff/emersion calcium.libera.chat emersion H :1 Simon Ser
  :calcium.libera.chat 315 dan emersion :End of WHO list
                                  ; Reply to WHO emersion

  :calcium.libera.chat 352 dan #ircv3 ~emersion sourcehut/staff/emersion calcium.libera.chat emersion H :1 Simon Ser
  :calcium.libera.chat 352 dan #ircv3 ~val limnoria/val calcium.libera.chat val H :1 Val
  :calcium.libera.chat 315 dan #ircv3 :End of WHO list
                                  ; Reply to WHO #ircv3
```

### 関連項目

- RPL_WHOREPLY (352)（numeric 応答）
- RPL_ENDOFWHO (315)（numeric 応答）
- コマンド引数書式の違い（原典間の違い）
- コマンド集合の違い（追加・廃止）（原典間の違い）
- Invisible User Mode（モード・プレフィックス）

---

## WHOIS コマンド
<!-- slug: cmd-whois -->
**分類:** コマンド
**コマンド名:** WHOIS
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#whois-message

### 書式

```
     Command: WHOIS
  Parameters: [<target>] <nick>
```

### 引数

- `[<target>] <nick>`

### 説明

This command is used to query information about a particular user.
The server SHOULD answer this command with numeric messages with information about the nick.

The server SHOULD end its response (to a syntactically well-formed client message) with `RPL_ENDOFWHOIS`, even if it did not send any other numeric message. This allows clients to stop waiting for new numerics. In exceptional error conditions, servers MAY not reply to a `WHOIS` command. Clients SHOULD implement a hard timeout to avoid waiting for a reply which won’t come.

Client MUST NOT not assume all numeric messages are sent at once, as server can interleave other messages before the end of the WHOIS response.

If the `<target>` parameter is specified, it SHOULD be a server name or the nick of a user. Servers SHOULD send the query to a specific server with that name, or to the server `<target>` is connected to, respectively.
Typically, it is used by clients who want to know how long the user in question has been idle (as typically only the server the user is directly connected to knows that information, while everything else this command returns is globally known).

The following numerics MAY be returned as part of the whois reply:

  
- 
`ERR_NOSUCHNICK` `(401)`

  
- 
`ERR_NOSUCHSERVER` `(402)`

  
- 
`ERR_NONICKNAMEGIVEN` `(431)`

  
- 
`RPL_WHOISCERTFP` `(276)`

  
- 
`RPL_WHOISREGNICK` `(307)`

  
- 
`RPL_WHOISUSER` `(311)`

  
- 
`RPL_WHOISSERVER` `(312)`

  
- 
`RPL_WHOISOPERATOR` `(313)`

  
- 
`RPL_WHOISIDLE` `(317)`

  
- 
`RPL_WHOISCHANNELS` `(319)`

  
- 
`RPL_WHOISSPECIAL` `(320)`

  
- 
`RPL_WHOISACCOUNT` `(330)`

  
- 
`RPL_WHOISACTUALLY` `(338)`

  
- 
`RPL_WHOISHOST` `(378)`

  
- 
`RPL_WHOISMODES` `(379)`

  
- 
`RPL_WHOISSECURE` `(671)`

  
- 
`RPL_AWAY` `(301)`

Servers typically send some of these numerics only to the client itself and to servers operators, as they contain privacy-sensitive information that should not be revealed to other users.

Server implementers wishing to send information not covered by these numerics may send other vendor-specific numerics, such that:

  
- the first and second parameters MUST be the client’s nick, and the target nick, and
  
- the last parameter SHOULD be designed to be human-readable, so that user interfaces can display unknown numerics

Additionally, server implementers should consider submitting these to IRCv3 for standardization, if relevant.

#### 
Optional extensions

This section describes extension to the common `WHOIS` command above.
They exist mainly on historical servers, and are rarely implemented, because of resource usage they incur.

  
- 
    Servers MAY allow more than one target nick.
They can advertise the maximum the number of target users per `WHOIS` command via the `TARGMAX` `RPL_ISUPPORT` parameter, and silently drop targets if the number of targets exceeds the limit.
  
  
- 
    Servers MAY allow wildcards in `<nick>`. Servers who do SHOULD reply with information about all matching nicks. They may restrict what information is available in this case, to limit resource usage.
  
  
- 
    IRCv3 `multi-prefix` Extension
  

#### 
Examples

Reply Example:

### 原典間の違い

引数書式または収録状況が原典間で異なります。modern: `[<target>] <nick>`。RFC 1459: `[<server>] <nickmask>[,<nickmask>[,...]]`。RFC 2812: `[ <target> ] <mask> *( "," <mask> )`。詳細は「原典間の違い」分類の項目を参照してください。

### 使用例

```
  WHOIS val                     ; request information on user "val"
  WHOIS val val                 ; request information on user "val",
                                from the server they are on
  WHOIS calcium.libera.chat val ; request information on user "val",
                                from server calcium.libera.chat
```

```
  :calcium.libera.chat 311 val val ~val limnoria/val * :Val
  :calcium.libera.chat 319 val val :#ircv3 #libera +#limnoria
  :calcium.libera.chat 319 val val :#weechat
  :calcium.libera.chat 312 val val calcium.libera.chat :Montreal, CA
  :calcium.libera.chat 671 val val :is using a secure connection [TLSv1.3, TLS_AES_256_GCM_SHA384]
  :calcium.libera.chat 317 val val 657 1628028154 :seconds idle, signon time
  :calcium.libera.chat 330 val val pinkieval :is logged in as
  :calcium.libera.chat 318 val val :End of /WHOIS list.
```

### 関連項目

- コマンド引数書式の違い（原典間の違い）
- コマンド集合の違い（追加・廃止）（原典間の違い）
- TARGMAX パラメータ（ISUPPORT パラメータ）

---

## WHOWAS コマンド
<!-- slug: cmd-whowas -->
**分類:** コマンド
**コマンド名:** WHOWAS
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#whowas-message

### 書式

```
     Command: WHOWAS
  Parameters: <nick> [<count>]
```

### 引数

- `<nick> [<count>]`

### 説明

Whowas asks for information about a nickname which no longer exists.
This may either be due to a nickname change or the user leaving IRC.
In response to this query, the server searches through its nickname history, looking for any nicks which are lexically the same (no wild card matching here).
The history is searched backward, returning the most recent entry first.
If there are multiple entries, up to `<count>` replies will be returned (or all of them if no `<count>` parameter is given).

If given, `<count>` SHOULD be a positive number. Otherwise, a full search is done.

Servers MUST reply with either `ERR_WASNOSUCHNICK` `(406)` or a non-empty list of WHOWAS entries,
both followed with `RPL_ENDOFWHOWAS` `(369)`

A WHOWAS entry is a series of numeric messages starting with `RPL_WHOWASUSER` `(314)`, optionally followed by other numerics relevant to that user, such as `RPL_WHOISACTUALLY` `(338)` and `RPL_WHOISSERVER` `(312)`.
Clients MUST NOT assume any particular numeric other than `RPL_WHOWASUSER` `(314)` is present in a WHOWAS entry.

If the `<nick>` argument is missing, they SHOULD send a single reply, using either `ERR_NONICKNAMEGIVEN` `(431)` or `ERR_NEEDMOREPARAMS` `(461)`.

#### 
Examples

Reply Examples:

### 原典間の違い

引数書式または収録状況が原典間で異なります。modern: `<nick> [<count>]`。RFC 1459: `<nickname> [<count> [<server>]]`。RFC 2812: `<nickname> *( "," <nickname> ) [ <count> [ <target> ] ]`。詳細は「原典間の違い」分類の項目を参照してください。

### 使用例

```
  WHOWAS someone
  WHOWAS someone 2
```

```
  :inspircd.server.example 314 val someone ident3 127.0.0.1 * :Realname
  :inspircd.server.example 312 val someone My.Little.Server :Sun Mar 20 2022 10:59:26
  :inspircd.server.example 314 val someone ident2 127.0.0.1 * :Realname
  :inspircd.server.example 312 val someone My.Little.Server :Sun Mar 20 2022 10:59:16
  :inspircd.server.example 369 val someone :End of WHOWAS

  :ergo.server.example 314 val someone ~ident3 127.0.0.1 * Realname
  :ergo.server.example 314 val someone ~ident2 127.0.0.1 * Realname
  :ergo.server.example 369 val someone :End of WHOWAS

  :solanum.server.example 314 val someone ~ident3 localhost * :Realname
  :solanum.server.example 338 val someone 127.0.0.1 :actually using host
  :solanum.server.example 312 val someone solanum.server.example :Sun Mar 20 10:07:44 2022
  :solanum.server.example 314 val someone ~ident2 localhost * :Realname
  :solanum.server.example 338 val someone 127.0.0.1 :actually using host
  :solanum.server.example 312 val someone solanum.server.example :Sun Mar 20 10:07:34 2022
  :solanum.server.example 369 val someone :End of WHOWAS

  :server.example 406 val someone :There was no such nickname
  :server.example 369 val someone :End of WHOWAS
```

### 関連項目

- コマンド引数書式の違い（原典間の違い）
- コマンド集合の違い（追加・廃止）（原典間の違い）

---

## KILL コマンド
<!-- slug: cmd-kill -->
**分類:** コマンド
**コマンド名:** KILL
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#kill-message

### 書式

```
     Command: KILL
  Parameters: <nickname> <comment>
```

### 引数

- `<nickname> <comment>`

### 説明

The `KILL` command is used to close the connection between a given client and the server they are connected to. `KILL` is a privileged command and is available only to IRC Operators. `<nickname>` represents the user to be ‘killed’, and `<comment>` is shown to all users and to the user themselves upon being killed.

When a `KILL` command is used, the client being killed receives the `KILL` message, and the `<source>` of the message SHOULD be the operator who performed the command. The user being killed and every user sharing a channel with them receives a `QUIT` message representing that they are leaving the network. The `<reason>` on this `QUIT` message typically has the form: `"Killed (<killer> (<reason>))"` where `<killer>` is the nickname of the user who performed the `KILL`. The user being killed then receives the `ERROR` message, typically containing a `<reason>` of `"Closing Link: <servername> (Killed (<killer> (<reason>)))"`. After this, their connection is closed.

If a `KILL` message is received by a client, it means that the user specified by `<nickname>` is being killed. With certain servers, users may elect to receive `KILL` messages created for other users to keep an eye on the network. This behavior may also be restricted to operators.

Clients can rejoin instantly after this command is performed on them. However, it can serve as a warning to a user to stop their activity. As it breaks the flow of data from the user, it can also be used to stop large amounts of ‘flooding’ from abusive users or due to accidents. Abusive users may not care and promptly reconnect and resume their abusive behaviour. In these cases, opers may look at the `KLINE` command to keep them from rejoining the network for a longer time.

As nicknames across an IRC network MUST be unique, if duplicates are found when servers join, one or both of the clients MAY be `KILL`ed and removed from the network. Servers may also handle this case in alternate ways that don’t involve removing users from the network.

Servers MAY restrict whether specific operators can remove users on other servers (remote users). If the operator tries to remove a remote user but is not privileged to, they should receive the `ERR_NOPRIVS` `(723)` numeric.

`<comment>` SHOULD reflect why the `KILL` was performed. For user-generated `KILL`s, it is up to the user to provide an adequate reason.

NOTE: The KILL message is weird, and I need to look at it more closely, add some examples, etc.

### 使用例

原典に記述例はありません。

### 関連項目

- QUIT コマンド（コマンド）
- ERROR コマンド（コマンド）
- ERR_NOSUCHSERVER (402)（numeric 応答）
- ERR_NEEDMOREPARAMS (461)（numeric 応答）
- ERR_NOPRIVILEGES (481)（numeric 応答）
- ERR_NOPRIVS (723)（numeric 応答）
- コマンド引数書式の違い（原典間の違い）
- コマンド集合の違い（追加・廃止）（原典間の違い）

---

## REHASH コマンド
<!-- slug: cmd-rehash -->
**分類:** コマンド
**コマンド名:** REHASH
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#rehash-message

### 書式

```
     Command: REHASH
  Parameters: None
```

### 引数

- `None`

### 説明

The `REHASH` command is an administrative command which can be used by an operator to force the local server to re-read and process its configuration file.
This may include other data, such as modules or TLS certificates.

Servers MAY accept, as an optional argument, the name of a remote server that should be rehashed instead of the current one.

Numeric replies:

  
- 
`RPL_REHASHING` `(382)`

  
- 
`ERR_NOPRIVILEGES` `(481)`

### 使用例

```
 REHASH                          ; message from user with operator
                                 status to server asking it to reread
                                 its configuration file.
```

### 関連項目

- コマンド引数書式の違い（原典間の違い）
- コマンド集合の違い（追加・廃止）（原典間の違い）

---

## RESTART コマンド
<!-- slug: cmd-restart -->
**分類:** コマンド
**コマンド名:** RESTART
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#restart-message

### 書式

```
     Command: RESTART
  Parameters: None
```

### 引数

- `None`

### 説明

An operator can use the restart command to force the server to restart itself.
This message is optional since it may be viewed as a risk to allow arbitrary people to connect to a server as an operator and execute this command, causing (at least) a disruption to service.

Numeric replies:

  
- 
`ERR_NOPRIVILEGES` `(481)`

### 使用例

```
 RESTART                         ; no parameters required.
```

### 関連項目

- コマンド引数書式の違い（原典間の違い）
- コマンド集合の違い（追加・廃止）（原典間の違い）

---

## SQUIT コマンド
<!-- slug: cmd-squit -->
**分類:** コマンド
**コマンド名:** SQUIT
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#squit-message

### 書式

```
     Command: SQUIT
  Parameters: <server> <comment>
```

### 引数

- `<server> <comment>`

### 説明

The `SQUIT` command disconnects a server from the network. `SQUIT` is a privileged command and is only available to IRC Operators. `<comment>` is the reason why the server link is being disconnected.

In a traditional spanning-tree topology, the command gets forwarded to the specified server. And the link between the specified server and the last server to propagate the command gets broken.

Numeric replies:

  
- 
`ERR_NOSUCHSERVER` `(402)`

  
- 
`ERR_NEEDMOREPARAMS` `(461)`

  
- 
`ERR_NOPRIVILEGES` `(481)`

  
- 
`ERR_NOPRIVS` `(723)`

### 使用例

```
 SQUIT tolsun.oulu.fi :Bad Link ?  ; Command to uplink of the server
                                 tolson.oulu.fi to terminate its
                                 connection with comment "Bad Link".
```

### 関連項目

- コマンド引数書式の違い（原典間の違い）
- コマンド集合の違い（追加・廃止）（原典間の違い）

---

## AWAY コマンド
<!-- slug: cmd-away -->
**分類:** コマンド
**コマンド名:** AWAY
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#away-message

### 書式

```
     Command: AWAY
  Parameters: [<text>]
```

### 引数

- `[<text>]`

### 説明

The `AWAY` command lets clients indicate that their user is away.
If this command is sent with a nonempty parameter (the ‘away message’) then the user is set to be away. If this command is sent with no parameters, or with the empty string as the parameter, the user is no longer away.

The server acknowledges the change in away status by returning the `RPL_NOWAWAY` `(306)` and `RPL_UNAWAY` `(305)` numerics.
If the IRCv3 `away-notify` capability has been requested by a client, the server MAY also send that client `AWAY` messages to tell them how the away status of other users has changed.

Servers SHOULD notify clients when a user they’re interacting with is away when relevant, including sending these numerics:

  
- 
`RPL_AWAY` `(301)`, with the away message, when a `PRIVMSG` command is directed at the away user (not to a channel they are on).
  
- 
`RPL_AWAY` `(301)`, with the away message, in replies to `WHOIS` messages.
  
- In the `RPL_USERHOST` `(302)` numeric, as the `+` or `-` character.
  
- In the `RPL_WHOREPLY` `(352)` numeric, as the `H` or `G` character.

### 原典間の違い

引数書式または収録状況が原典間で異なります。modern: `[<text>]`。RFC 1459: `[message]`。詳細は「原典間の違い」分類の項目を参照してください。

### 使用例

原典に記述例はありません。

### 関連項目

- PRIVMSG コマンド（コマンド）
- WHOIS コマンド（コマンド）
- RPL_UNAWAY (305)（numeric 応答）
- RPL_NOWAWAY (306)（numeric 応答）
- コマンド引数書式の違い（原典間の違い）
- コマンド集合の違い（追加・廃止）（原典間の違い）

---

## LINKS コマンド
<!-- slug: cmd-links -->
**分類:** コマンド
**コマンド名:** LINKS
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#links-message

### 書式

```
     Command: LINKS
  Parameters: None
```

### 引数

- `None`

### 説明

With LINKS, a user can list all servers which are known by the server answering the query, usually including the server itself.

In replying to the LINKS message, a server MUST send replies back using zero or more `RPL_LINKS` `(364)` messages and mark the end of the list using a `RPL_ENDOFLINKS` `(365)` message.

Servers MAY omit some or all servers on the network, including itself.

Reply Example:

### 原典間の違い

引数書式または収録状況が原典間で異なります。modern: `None`。RFC 1459: `[[<remote server>] <server mask>]`。RFC 2812: `[ [ <remote server> ] <server mask> ]`。詳細は「原典間の違い」分類の項目を参照してください。

### 使用例

```
 :My.Little.Server 364 nick services.example.org My.Little.Server :1 Anope IRC Services
 :My.Little.Server 364 nick My.Little.Server My.Little.Server :0 test server
 :My.Little.Server 365 nick * :End of /LINKS list.
```

### 関連項目

- RPL_LINKS (364)（numeric 応答）
- RPL_ENDOFLINKS (365)（numeric 応答）
- コマンド引数書式の違い（原典間の違い）
- コマンド集合の違い（追加・廃止）（原典間の違い）

---

## USERHOST コマンド
<!-- slug: cmd-userhost -->
**分類:** コマンド
**コマンド名:** USERHOST
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#userhost-message

### 書式

```
     Command: USERHOST
  Parameters: <nickname>{ <nickname>}
```

### 引数

- `<nickname>{ <nickname>}`

### 説明

The `USERHOST` command is used to return information about users with the given nicknames. The `USERHOST` command takes up to five nicknames, each a separate parameters. The nicknames are returned in `RPL_USERHOST` `(302)` numerics.

Reply Examples:

### 原典間の違い

引数書式または収録状況が原典間で異なります。modern: `<nickname>{ <nickname>}`。RFC 1459: `<nickname>{<space><nickname>}`。RFC 2812: `<nickname> *( SPACE <nickname> )`。詳細は「原典間の違い」分類の項目を参照してください。

### 使用例

```
  USERHOST Wiz Michael Marty p    ;USERHOST request for information on
                                  nicks "Wiz", "Michael", "Marty" and "p"
```

```
  :ircd.stealth.net 302 yournick :syrk=+syrk@millennium.stealth.net
                                  ; Reply for user syrk
```

### 関連項目

- ERR_NEEDMOREPARAMS (461)（numeric 応答）
- RPL_USERHOST (302)（numeric 応答）
- コマンド引数書式の違い（原典間の違い）
- コマンド集合の違い（追加・廃止）（原典間の違い）

---

## WALLOPS コマンド
<!-- slug: cmd-wallops -->
**分類:** コマンド
**コマンド名:** WALLOPS
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#wallops-message

### 書式

```
     Command: WALLOPS
  Parameters: <text>
```

### 引数

- `<text>`

### 説明

The WALLOPS command is used to send a message to all currently connected users who have set the ‘w’ user mode for themselves.
The `<text>` SHOULD be non-empty.

Servers MAY echo WALLOPS messages to their sender even if they don’t have the ‘w’ user mode.

Servers MAY send WALLOPS only to operators.

Servers may generate it themselves, and MAY allow operators to send them.

Numeric replies:

  
- 
`ERR_NEEDMOREPARAMS` `(461)`

  
- 
`ERR_NOPRIVILEGES` `(481)`

  
- 
`ERR_NOPRIVS` `(723)`

### 原典間の違い

引数書式または収録状況が原典間で異なります。modern: `<text>`。RFC 1459: `Text to be sent to all operators currently online`。RFC 2812: `<Text to be sent>`。詳細は「原典間の違い」分類の項目を参照してください。

### 使用例

```
 :csd.bu.edu WALLOPS :Connect '*.uiuc.edu 6667' from Joshua
                                 ;WALLOPS message from csd.bu.edu announcing
                                 a CONNECT message it received and acted
                                 upon from Joshua.
```

### 関連項目

- コマンド引数書式の違い（原典間の違い）
- コマンド集合の違い（追加・廃止）（原典間の違い）

---

## SERVER コマンド（RFC のみ）
<!-- slug: cmd-server -->
**分類:** コマンド
**RFC 1459 の節:** 4.1.4 Server message
**出典:** RFC 1459 https://www.rfc-editor.org/rfc/rfc1459.txt

### 書式

```
Command: SERVER
Parameters: <servername> <hopcount> <info>
```

### 引数

- `<servername> <hopcount> <info>`

### 説明

#### RFC 1459 の記述
The server message is used to tell a server that the other end of a new connection is a server. This message is also used to pass server data over whole net. When a new server is connected to net, information about it be broadcast to the whole network. <hopcount> is used to give all servers some internal information on how far away all servers are. With a full server list, it would be possible to construct a map of the entire server tree, but hostmasks prevent this from being done.

The SERVER message must only be accepted from either (a) a connection which is yet to be registered and is attempting to register as a server, or (b) an existing connection to another server, in which case the SERVER message is introducing a new server behind that server.

Most errors that occur with the receipt of a SERVER command result in the connection being terminated by the destination host (target SERVER). Error replies are usually sent using the "ERROR" command rather than the numeric since the ERROR command has several useful properties which make it useful here.

If a SERVER message is parsed and attempts to introduce a server which is already known to the receiving server, the connection from which that message must be closed (following the correct procedures), since a duplicate route to a server has formed and the acyclic nature of the IRC tree broken.

### 使用例

```
Oikarinen & Reed                                               [Page 16]
```

### 関連項目

- Obsolete Commands（付録）（基盤・書式・接続登録）

---

## TRACE コマンド（RFC のみ）
<!-- slug: cmd-trace -->
**分類:** コマンド
**RFC 1459 の節:** 4.3.6 Trace message
**RFC 2812 の節:** 3.4.8 Trace message
**出典:** RFC 1459 https://www.rfc-editor.org/rfc/rfc1459.txt、RFC 2812 https://www.rfc-editor.org/rfc/rfc2812.txt

### 書式

```
Command: TRACE
Parameters: [<server>]
Command: TRACE
Parameters: [ <target> ]
```

### 引数

- `[ <target> ]`
- `[<server>]`

### 説明

#### RFC 1459 の記述
TRACE command is used to find the route to specific server. Each server that processes this message must tell the sender about it by sending a reply indicating it is a pass-through link, forming a chain of replies similar to that gained from using "traceroute". After sending this reply back, it must then send the TRACE message to the next server until given server is reached. If the <server> parameter is omitted, it is recommended that TRACE command send a message to the sender telling which servers the current server has direct connection to.

If the destination given by "<server>" is an actual server, then the destination server is required to report all servers and users which are connected to it, although only operators are permitted to see users present. If the destination given by <server> is a nickname, they only a reply for that nickname is given.

#### RFC 2812 の記述
TRACE command is used to find the route to specific server and information about its peers. Each server that processes this command MUST report to the sender about it. The replies from pass-through links form a chain, which shows route to destination. After sending this reply back, the query MUST be sent to the next server until given <target> server is reached.

TRACE command is used to find the route to specific server. Each server that processes this message MUST tell the sender about it by sending a reply indicating it is a pass-through link, forming a chain of replies. After sending this reply back, it MUST then send the TRACE message to the next server until given server is reached. If the <target> parameter is omitted, it is RECOMMENDED that TRACE command sends a message to the sender telling which servers the local server has direct connection to.

If the destination given by <target> is an actual server, the destination server is REQUIRED to report all servers, services and operators which are connected to it; if the command was issued by an operator, the server MAY also report all users which are connected to it. If the destination given by <target> is a nickname, then only a reply for that nickname is given. If the <target> parameter is omitted, it is RECOMMENDED that the TRACE command is parsed as targeted to the processing server.

Wildcards are allowed in the <target> parameter.

### 使用例

```
TRACE *.oulu.fi                 ; TRACE to a server matching *.oulu.fi
```

```
TRACE *.oulu.fi                 ; TRACE to a server matching
                                   *.oulu.fi
```

### 関連項目

- Obsolete Commands（付録）（基盤・書式・接続登録）

---

## SUMMON コマンド（RFC のみ）
<!-- slug: cmd-summon -->
**分類:** コマンド
**RFC 1459 の節:** 5.4 Summon message
**RFC 2812 の節:** 4.5 Summon message
**出典:** RFC 1459 https://www.rfc-editor.org/rfc/rfc1459.txt、RFC 2812 https://www.rfc-editor.org/rfc/rfc2812.txt

### 書式

```
Command: SUMMON
Parameters: <user> [<server>]
Command: SUMMON
Parameters: <user> [ <target> [ <channel> ] ]
```

### 引数

- `<user> [ <target> [ <channel> ] ]`
- `<user> [<server>]`

### 説明

#### RFC 1459 の記述
The SUMMON command can be used to give users who are on a host running an IRC server a message asking them to please join IRC. This message is only sent if the target server (a) has SUMMON enabled, (b) the user is logged in and (c) the server process can write to the user's tty (or similar).

If no <server> parameter is given it tries to summon <user> from the server the client is connected to is assumed as the target.

If summon is not enabled in a server, it must return the ERR_SUMMONDISABLED numeric and pass the summon message onwards.

#### RFC 2812 の記述
The SUMMON command can be used to give users who are on a host running an IRC server a message asking them to please join IRC. This message is only sent if the target server (a) has SUMMON enabled, (b) the user is logged in and (c) the server process can write to the user's tty (or similar).

If no <server> parameter is given it tries to summon <user> from the server the client is connected to is assumed as the target.

If summon is not enabled in a server, it MUST return the ERR_SUMMONDISABLED numeric.

### 使用例

```
SUMMON jto                      ; summon user jto on the server's host

   SUMMON jto tolsun.oulu.fi       ; summon user jto on the host which a
                                   server named "tolsun.oulu.fi" is
                                   running.
```

```
SUMMON jto                      ; summon user jto on the server's
                                   host

   SUMMON jto tolsun.oulu.fi       ; summon user jto on the host which a
                                   server named "tolsun.oulu.fi" is
                                   running.
```

### 関連項目

- Obsolete Commands（付録）（基盤・書式・接続登録）

---

## USERS コマンド（RFC のみ）
<!-- slug: cmd-users -->
**分類:** コマンド
**RFC 1459 の節:** 5.5 Users
**RFC 2812 の節:** 4.6 Users
**出典:** RFC 1459 https://www.rfc-editor.org/rfc/rfc1459.txt、RFC 2812 https://www.rfc-editor.org/rfc/rfc2812.txt

### 書式

```
Command: USERS
Parameters: [<server>]
Command: USERS
Parameters: [ <target> ]
```

### 引数

- `[ <target> ]`
- `[<server>]`

### 説明

#### RFC 1459 の記述
Oikarinen & Reed [Page 40]

#### RFC 2812 の記述
The USERS command returns a list of users logged into the server in a format similar to the UNIX commands who(1), rusers(1) and finger(1). If disabled, the correct numeric MUST be returned to indicate this.

Because of the security implications of such a command, it SHOULD be disabled by default in server implementations. Enabling it SHOULD require recompiling the server or some equivalent change rather than simply toggling an option and restarting the server. The procedure to enable this command SHOULD also include suitable large comments.

### 使用例

```
USERS eff.org                   ; request a list of users logged in on
                                server eff.org

:John USERS tolsun.oulu.fi      ; request from John for a list of users
                                logged in on server tolsun.oulu.fi
```

```
USERS eff.org                   ; request a list of users logged in
                                   on server eff.org
```

### 関連項目

- Obsolete Commands（付録）（基盤・書式・接続登録）

---

## ISON コマンド（RFC のみ）
<!-- slug: cmd-ison -->
**分類:** コマンド
**RFC 1459 の節:** 5.8 Ison message
**RFC 2812 の節:** 4.9 Ison message
**出典:** RFC 1459 https://www.rfc-editor.org/rfc/rfc1459.txt、RFC 2812 https://www.rfc-editor.org/rfc/rfc2812.txt

### 書式

```
Command: ISON
Parameters: <nickname>{<space><nickname>}
Command: ISON
Parameters: <nickname> *( SPACE <nickname> )
```

### 引数

- `<nickname> *( SPACE <nickname> )`
- `<nickname>{<space><nickname>}`

### 説明

#### RFC 1459 の記述
The ISON command was implemented to provide a quick and efficient means to get a response about whether a given nickname was currently on IRC. ISON only takes one (1) parameter: a space-separated list of nicks. For each nickname in the list that is present, the server adds that to its reply string. Thus the reply string may return empty (none of the given nicks are present), an exact copy of the parameter string (all of them present) or as any other subset of the set of nicks given in the parameter. The only limit on the number of nicks that may be checked is that the combined length must not be too large as to cause the server to chop it off so it fits in 512 characters.

ISON is only be processed by the server local to the client sending the command and thus not passed onto other servers for further processing.

#### RFC 2812 の記述
The ISON command was implemented to provide a quick and efficient

### 使用例

```
ISON phone trillian WiZ jarlek Avalon Angel Monstah
```

```
ISON phone trillian WiZ jarlek Avalon Angel Monstah syrk
```

### 関連項目

- Obsolete Commands（付録）（基盤・書式・接続登録）

---

## SERVICE コマンド（RFC のみ）
<!-- slug: cmd-service -->
**分類:** コマンド
**RFC 2812 の節:** 3.1.6 Service message
**出典:** RFC 2812 https://www.rfc-editor.org/rfc/rfc2812.txt

### 書式

```
Command: SERVICE
Parameters: <nickname> <reserved> <distribution> <type> <reserved> <info>
```

### 引数

- `<nickname> <reserved> <distribution> <type> <reserved> <info>`

### 説明

#### RFC 2812 の記述
The SERVICE command to register a new service. Command parameters

### 使用例

```
SERVICE dict * *.fr 0 0 :French Dictionary ; Service registering
                                   itself with a name of "dict".  This
                                   service will only be available on
                                   servers which name matches "*.fr".
```

### 関連項目

- Obsolete Commands（付録）（基盤・書式・接続登録）

---

## SERVLIST コマンド（RFC のみ）
<!-- slug: cmd-servlist -->
**分類:** コマンド
**RFC 2812 の節:** 3.5.1 Servlist message
**出典:** RFC 2812 https://www.rfc-editor.org/rfc/rfc2812.txt

### 書式

```
Command: SERVLIST
Parameters: [ <mask> [ <type> ] ]
```

### 引数

- `[ <mask> [ <type> ] ]`

### 説明

#### RFC 2812 の記述
The SERVLIST command is used to list services currently connected to the network and visible to the user issuing the command. The optional parameters may be used to restrict the result of the query (to matching services names, and services type).

### 使用例

原典に記述例はありません。

### 関連項目

- Obsolete Commands（付録）（基盤・書式・接続登録）

---

## SQUERY コマンド（RFC のみ）
<!-- slug: cmd-squery -->
**分類:** コマンド
**RFC 2812 の節:** 3.5.2 Squery
**出典:** RFC 2812 https://www.rfc-editor.org/rfc/rfc2812.txt

### 書式

```
Command: SQUERY
Parameters: <servicename> <text>
```

### 引数

- `<servicename> <text>`

### 説明

#### RFC 2812 の記述
The SQUERY command is used similarly to PRIVMSG. The only difference is that the recipient MUST be a service. This is the only way for a text message to be delivered to a service.

See PRIVMSG for more details on replies and example.

### 使用例

```
SQUERY irchelp :HELP privmsg
                                   ; Message to the service with
                                   nickname irchelp.

   SQUERY dict@irc.fr :fr2en blaireau
                                   ; Message to the service with name
                                   dict@irc.fr.

3.6 User based queries

   User queries are a group of commands which are primarily concerned
   with finding details on a particular user or group users.  When using
   wildcards with any of these commands, if they match, they will only
   return information on users who are 'visible' to you.  The visibility
   of a user is determined as a combination of the user's mode and the
   common set of channels you are both on.

   Although services SHOULD NOT be using this class of message, they are
   allowed to.
```

### 関連項目

- Obsolete Commands（付録）（基盤・書式・接続登録）

---

## DIE コマンド（RFC のみ）
<!-- slug: cmd-die -->
**分類:** コマンド
**RFC 2812 の節:** 4.3 Die message
**出典:** RFC 2812 https://www.rfc-editor.org/rfc/rfc2812.txt

### 書式

```
Command: DIE
Parameters: None
```

### 引数

- `None`

### 説明

#### RFC 2812 の記述
An operator can use the DIE command to shutdown the server. This message is optional since it may be viewed as a risk to allow arbitrary people to connect to a server as an operator and execute this command.

The DIE command MUST always be fully processed by the server to which the sending client is connected and MUST NOT be passed onto other connected servers.

### 使用例

```
DIE                             ; no parameters required.
```

### 関連項目

- Obsolete Commands（付録）（基盤・書式・接続登録）

---

## ACCOUNT コマンド
<!-- slug: cmd-account -->
**分類:** コマンド
**コマンド名:** ACCOUNT
**定義仕様:** account-notify Extension
**出典:** IRCv3: account-notify Extension https://ircv3.net/specs/extensions/account-notify

### 書式

```
:nick!user@host ACCOUNT accountname
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

The account-notify client capability allows a client to be notified
when a client’s account name changes.  This capability MUST be
referred to as ‘account-notify’ at capability negotiation time.

When enabled, clients will get the ACCOUNT message to designate the
account name changes for clients on common channels with them, including
themselves.

The ACCOUNT message is one of the following:

This message represents that the user identified by nick!user@host has
logged into a new account.  The last parameter is the display name of
that account.

This message represents that the user identified by nick!user@host has
logged out of their account.  As the last parameter is an asterisk, this
means that an asterisk is not a valid account name (which it is not in P10
or TS6 or ESVID).

In order to take full advantage of the ACCOUNT message, WHOX must be
supported by the ircd.  In this case, the appropriate strategy to ensuring
you always have the account name to display is to do the following:

 
- 
   Enable the “account-notify” capability at capability negotiation time
during the login handshake.
 
 
- 
   When joining a channel, query the channel using WHO and ensure that you
include the `a` format token in your WHOX token request.  When you get a
reply, do appropriate caching.
 
 
- 
   If the extended-join capability is available, enable it at client
capability negotiation time during the login handshake, and then set the
account name based on what is sent in the extended JOIN command.

Otherwise, if extended-join is unavailable: When new users join a channel
that your client does not know the account name for yet, do a WHO query
against that client, again including the `a` format token in your WHOX
token request field.  When you get a reply, do appropriate caching.
 
 
- 
   When the client receives an ACCOUNT message, update the account name for the
client in question in your account name cache.

### 使用例

```
:nick!user@host ACCOUNT *
```

### 関連項目

- account-notify Extension（IRCv3 拡張仕様）

---

## BATCH コマンド
<!-- slug: cmd-batch -->
**分類:** コマンド
**コマンド名:** BATCH
**定義仕様:** batch Extension
**出典:** IRCv3: batch Extension https://ircv3.net/specs/extensions/batch

### 書式

```
BATCH +reference-tag type [<parameter 1> [<parameter 2> ... [<parameter n>]]]
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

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
BATCH -reference-tag
```

### 関連項目

- batch Extension（IRCv3 拡張仕様）

---

## CHGHOST コマンド
<!-- slug: cmd-chghost -->
**分類:** コマンド
**コマンド名:** CHGHOST
**定義仕様:** chghost Extension
**出典:** IRCv3: chghost Extension https://ircv3.net/specs/extensions/chghost

### 書式

```
:nick!old_user@old_host.local CHGHOST new_user new_host.local
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

The `CHGHOST` message is as follows:

The `new_user` parameter represents the user’s username.

The `new_host.local` parameter represents the user’s hostname.

One or both of the username and hostname can change during the CHGHOST process.

Servers that implement ident checking might choose to prefix a username with a tilde `~` character to indicate missing confirmation from an ident server. This MUST be considered part of the username and included in any CHGHOST messages where relevant.

### 使用例

```
:nick!~old_user@old_host.local CHGHOST ~new_user new_host.local
```

### 関連項目

- chghost Extension（IRCv3 拡張仕様）

---

## CHATHISTORY コマンド
<!-- slug: cmd-chathistory -->
**分類:** コマンド
**コマンド名:** CHATHISTORY
**定義仕様:** chathistory Extension
**出典:** IRCv3: chathistory Extension https://ircv3.net/specs/extensions/chathistory

### 書式

```
CHATHISTORY <subcommand> <target> <timestamp | msgid> [<timestamp | msgid>] <limit>
CHATHISTORY TARGETS <timestamp> <timestamp> <limit>
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

The client can request message history content by sending the `CHATHISTORY` command to the server. This command has the following general syntax:

The `target` parameter specifies a single buffer (channel or nickname) from which history is to be retrieved. If a nickname is given as the `target` then the server SHOULD include history sent between the current user and the target nickname, including outgoing messages (“self messages”). The server SHOULD attempt to include history involving other nicknames if either the current user or the target nickname has changed during the requested timeframe.

A `timestamp` parameter MUST have the format `timestamp=YYYY-MM-DDThh:mm:ss.sssZ`, as in the server-time extension. A `msgid` parameter MUST have the format `msgid=foobar`, as in the message-ids extension.

A `limit` parameter MUST be a positive integer. Servers should attempt to return exactly `limit` messages (or as many as available), but MAY return more or fewer due to implementation constraints. The `draft/chathistory-end` tag indicates whether more messages are available.

If the `batch` capability was negotiated, the server MUST reply to a successful `CHATHISTORY` command using a `batch`. For subcommands that return message history (i.e. all subcommands other than `TARGETS`), the batch MUST have type `chathistory` and take a single additional parameter, the canonical name of the target being queried. For `TARGETS`, the batch MUST have type `draft/chathistory-targets`. If no content exists to return, the server SHOULD return an empty batch in order to avoid the client waiting for a reply.

If the client has not negotiated the `draft/event-playback` capability, the server MUST NOT send any lines other than `PRIVMSG` and `NOTICE` in the reply batch, unless allowed by a capability negotiated by the client. If the client has negotiated `draft/event-playback`, the server SHOULD send additional lines relevant to the chat history, including but not limited to `TAGMSG`, `JOIN`, `PART`, `QUIT`, `MODE`, `TOPIC`, and `NICK`.
     
#### 
          Subcommands 
     

The following subcommands are used to return message history relative to `timestamp` or `msgid` selection parameter(s).
     
#### 
          `BEFORE` 
     

Request up to `limit` number of messages before and excluding the given `timestamp` or `msgid`. Only one timestamp or msgid MUST be given, not both.
     
#### 
          `AFTER` 
     

Request up to `limit` number of messages after and excluding the given `timestamp` or `msgid`. Only one timestamp or msgid MUST be given, not both.
     
#### 
          `LATEST` 
     

Request up to `limit` number of the most recent messages that have been sent. If a `timestamp` or `msgid` is given, the returned messages are restricted to those sent after and excluding that timestamp or msgid; if a `*` is given, no such restriction applies. If a `*` is not given, only one timestamp or msgid MUST be given, not both.

This is useful for retrieving the latest conversation when first joining a channel or opening a query buffer.
     
#### 
          `AROUND` 
     

Request a number of messages before and after the `timestamp` or `msgid` with the total number of returned messages not exceeding `limit`. The implementation may decide how many messages to include before and after the selected message. Only one timestamp or msgid MUST be given, not both.

This is useful for retrieving conversation context around a single message.
     
#### 
          `BETWEEN` 
     

Request up to `limit` number of messages between the given `timestamp` or `msgid` values. With respect to the limit, the returned messages MUST be counted starting from and excluding the first message selector, while finishing on and excluding the second. This may be forwards or backwards in time.
     
#### 
          `TARGETS` 
     

Unlike the other subcommands, `TARGETS` does not return message history. Instead, it lists channels the user has visible history in, together with users with which the user has exchanged direct messages, ordered by the time of the latest message in the channel history or direct message conversation (i.e. sent from or to the other user). This allows the client to discover missed direct message conversations with users it is not currently aware of.

The parameters have the same semantics as `BETWEEN`, except that they MUST be timestamps and not msgids, and they match against the latest message stored for the target (i.e. a target is not returned if its latest message is outside of the selection parameters, even if it has other messages inside them). Returned messages have the syntax:

where the timestamp is the time of the latest message in the channel history or direct message conversation.
     
#### 
          Returned message notes 
     

The order of returned messages within the batch is implementation-defined, but SHOULD be ascending time order or some approximation thereof, regardless of the subcommand used. The `server-time` tag on each message SHOULD be the time at which the message was received by the IRC server. The `msgid` tag that identifies each individual message in a response MUST be the `msgid` tag as originally sent by the IRC server.

Servers SHOULD provide clients with a consistent message order that is valid across the lifetime of a single connection, and which determinately orders any two messages (even if they share a timestamp); this will allow BEFORE, AFTER, and BETWEEN queries that use msgids for pagination to function as expected. This order SHOULD coincide with the order in which messages are returned within a response batch. It need not coincide with the delivery order of messages when they were relayed on any particular server.
     
#### 
          `draft/chathistory-context` tag 
     

The server may choose to return additional, related messages alongside regular chat history. Such messages MUST be tagged with the `draft/chathistory-context` tag and MUST immediately follow their parent message. Context messages MUST NOT be counted towards the message limit. Context messages are sent at the server’s discretion and MAY include reacts, redacts, edits, etc.
     
#### 
          `draft/chathistory-end` tag 
     

To signal that no more messages are available, servers SHOULD attach a `draft/chathistory-end` message tag without a value to the first `BATCH` message in the `chathistory` or `draft/chathistory-targets` batch. This indicates to the client that trying to request the next page of results will return an empty batch.
     
#### 
          Errors and Warnings 
     

Errors are returned using the standard replies syntax.

If the server receives a syntactically invalid `CHATHISTORY` command, e.g., an unknown subcommand, missing parameters, excess parameters, or parameters that cannot be parsed, the `INVALID_PARAMS` error code SHOULD be returned:

If an existing error numeric such as `ERR_NEEDMOREPARAMS` is appropriate, it MAY be used instead.

If the target does not exist or the client does not have permissions to query it, the `INVALID_TARGET` error code SHOULD be returned:

If no message history can be returned due to an error, the `MESSAGE_ERROR` error code SHOULD be returned:

If a client used a reference type (`timestamp=` or `msgid=`) the server does not support, the `INVALID_MSGREFTYPE` error code SHOULD be returned:

### 使用例

```
CHATHISTORY BEFORE <target> <timestamp=YYYY-MM-DDThh:mm:ss.sssZ | msgid=1234> <limit>
```

```
CHATHISTORY AFTER <target> <timestamp=YYYY-MM-DDThh:mm:ss.sssZ | msgid=1234> <limit>
```

```
CHATHISTORY LATEST <target> <* | timestamp=YYYY-MM-DDThh:mm:ss.sssZ | msgid=1234> <limit>
```

### 関連項目

- chathistory Extension（IRCv3 拡張仕様）

---

## FAIL コマンド
<!-- slug: cmd-fail -->
**分類:** コマンド
**コマンド名:** FAIL
**定義仕様:** Standard Replies
**出典:** IRCv3: Standard Replies https://ircv3.net/specs/extensions/standard-replies

### 書式

```
<type> <command> <code> [<context>...] <description>
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

The `FAIL`, `WARN`, and `NOTE` messages have the same format. Here, we describe the basic format (using `<type>` as a placeholder for the specific message type), before covering some of the differences of each message type.

Some non-normative examples:

Here’s what each parameter means:

 
- `<type>`: Either `FAIL`, `WARN`, or `NOTE`, this indicates the message type.
 
- `<command>`: Indicates the client command which this reply is related to. If the reply is initiated outside the context of a client command (for example, an on-connect message), or if the client command is not available or cannot be relayed (for example, if the client’s message could not be parsed), `*` is substituted.
 
- `<code>`: Machine-readable reply code representing the meaning of the message to client software.
 
- `<context>`: Optional parameters that give humans extra context as to where and why the reply was spawned (for example, a particular subcommand or sub-process).
 
- `<description>`: A required plain-text description of the reply which is shown to users.

`<type>` is the verb of the reply, and is one of `FAIL` (indicating that a command/function could not be processed, or some significant issue with the current session), `WARN` (indicating some non-fatal feedback about a command/function or the session), or `NOTE` (indicating an informational message).

`<command>` is a case-insensitive, required parameter which is either a command name (e.g. `MODE`, `AUTHENTICATE`, `NICK`, etc), or is `*` to indicate a message that was not spawned from a particular command. This message SHOULD also be given a label, if one was provided by the client with the original command that spawned this reply.

`<code>` is a case-insensitive, required parameter which lets the client software handle the message appropriately. The IRCv3 Reply Code Registry lists the reply codes currently in use, and implementers MUST use an existing code if one is already defined.

Reply codes (especially more widely-applicable ones such as `NO_SUCH_NICK`) may require different action or mean different things when referring to different commands. Because of this, clients acting on an incoming reply code should also take the `<command>` into account, or ensure that the given `<code>` is intended to be globally-unique.

`<context>` is a set of optional parameters that give extra context to humans debugging and working out why a certain reply was occurred. These parameters are not intended for end users, but for developers gathering more information.

`<description>` is a required final parameter, containing a plain-text description of the reply message. For example, for a `FAIL` message, the description should clearly state what error occurred, and how the user should act to resolve it. Implementers should write their descriptions to be easily understood by end users, for example *“Passwords must contain lowercase and uppercase letters, and be 8 or more characters”* is a more clear description than *“Password consistency and strength enumerability (sec/* internal) check failed”*.

### 使用例

```
FAIL * NEED_REGISTRATION :You need to be registered to continue
NOTE AUTHENTICATE ACCOUNT_PASSPHRASE_UPDATED :Your passphrase hash has been automatically updated to use our new, more secure method
```

### 関連項目

- Standard Replies（IRCv3 拡張仕様）

---

## WARN コマンド
<!-- slug: cmd-warn -->
**分類:** コマンド
**コマンド名:** WARN
**定義仕様:** Standard Replies
**出典:** IRCv3: Standard Replies https://ircv3.net/specs/extensions/standard-replies

### 書式

```
<type> <command> <code> [<context>...] <description>
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

The `FAIL`, `WARN`, and `NOTE` messages have the same format. Here, we describe the basic format (using `<type>` as a placeholder for the specific message type), before covering some of the differences of each message type.

Some non-normative examples:

Here’s what each parameter means:

 
- `<type>`: Either `FAIL`, `WARN`, or `NOTE`, this indicates the message type.
 
- `<command>`: Indicates the client command which this reply is related to. If the reply is initiated outside the context of a client command (for example, an on-connect message), or if the client command is not available or cannot be relayed (for example, if the client’s message could not be parsed), `*` is substituted.
 
- `<code>`: Machine-readable reply code representing the meaning of the message to client software.
 
- `<context>`: Optional parameters that give humans extra context as to where and why the reply was spawned (for example, a particular subcommand or sub-process).
 
- `<description>`: A required plain-text description of the reply which is shown to users.

`<type>` is the verb of the reply, and is one of `FAIL` (indicating that a command/function could not be processed, or some significant issue with the current session), `WARN` (indicating some non-fatal feedback about a command/function or the session), or `NOTE` (indicating an informational message).

`<command>` is a case-insensitive, required parameter which is either a command name (e.g. `MODE`, `AUTHENTICATE`, `NICK`, etc), or is `*` to indicate a message that was not spawned from a particular command. This message SHOULD also be given a label, if one was provided by the client with the original command that spawned this reply.

`<code>` is a case-insensitive, required parameter which lets the client software handle the message appropriately. The IRCv3 Reply Code Registry lists the reply codes currently in use, and implementers MUST use an existing code if one is already defined.

Reply codes (especially more widely-applicable ones such as `NO_SUCH_NICK`) may require different action or mean different things when referring to different commands. Because of this, clients acting on an incoming reply code should also take the `<command>` into account, or ensure that the given `<code>` is intended to be globally-unique.

`<context>` is a set of optional parameters that give extra context to humans debugging and working out why a certain reply was occurred. These parameters are not intended for end users, but for developers gathering more information.

`<description>` is a required final parameter, containing a plain-text description of the reply message. For example, for a `FAIL` message, the description should clearly state what error occurred, and how the user should act to resolve it. Implementers should write their descriptions to be easily understood by end users, for example *“Passwords must contain lowercase and uppercase letters, and be 8 or more characters”* is a more clear description than *“Password consistency and strength enumerability (sec/* internal) check failed”*.

### 使用例

```
FAIL * NEED_REGISTRATION :You need to be registered to continue
NOTE AUTHENTICATE ACCOUNT_PASSPHRASE_UPDATED :Your passphrase hash has been automatically updated to use our new, more secure method
```

### 関連項目

- Standard Replies（IRCv3 拡張仕様）

---

## NOTE コマンド
<!-- slug: cmd-note -->
**分類:** コマンド
**コマンド名:** NOTE
**定義仕様:** Standard Replies
**出典:** IRCv3: Standard Replies https://ircv3.net/specs/extensions/standard-replies

### 書式

```
<type> <command> <code> [<context>...] <description>
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

The `FAIL`, `WARN`, and `NOTE` messages have the same format. Here, we describe the basic format (using `<type>` as a placeholder for the specific message type), before covering some of the differences of each message type.

Some non-normative examples:

Here’s what each parameter means:

 
- `<type>`: Either `FAIL`, `WARN`, or `NOTE`, this indicates the message type.
 
- `<command>`: Indicates the client command which this reply is related to. If the reply is initiated outside the context of a client command (for example, an on-connect message), or if the client command is not available or cannot be relayed (for example, if the client’s message could not be parsed), `*` is substituted.
 
- `<code>`: Machine-readable reply code representing the meaning of the message to client software.
 
- `<context>`: Optional parameters that give humans extra context as to where and why the reply was spawned (for example, a particular subcommand or sub-process).
 
- `<description>`: A required plain-text description of the reply which is shown to users.

`<type>` is the verb of the reply, and is one of `FAIL` (indicating that a command/function could not be processed, or some significant issue with the current session), `WARN` (indicating some non-fatal feedback about a command/function or the session), or `NOTE` (indicating an informational message).

`<command>` is a case-insensitive, required parameter which is either a command name (e.g. `MODE`, `AUTHENTICATE`, `NICK`, etc), or is `*` to indicate a message that was not spawned from a particular command. This message SHOULD also be given a label, if one was provided by the client with the original command that spawned this reply.

`<code>` is a case-insensitive, required parameter which lets the client software handle the message appropriately. The IRCv3 Reply Code Registry lists the reply codes currently in use, and implementers MUST use an existing code if one is already defined.

Reply codes (especially more widely-applicable ones such as `NO_SUCH_NICK`) may require different action or mean different things when referring to different commands. Because of this, clients acting on an incoming reply code should also take the `<command>` into account, or ensure that the given `<code>` is intended to be globally-unique.

`<context>` is a set of optional parameters that give extra context to humans debugging and working out why a certain reply was occurred. These parameters are not intended for end users, but for developers gathering more information.

`<description>` is a required final parameter, containing a plain-text description of the reply message. For example, for a `FAIL` message, the description should clearly state what error occurred, and how the user should act to resolve it. Implementers should write their descriptions to be easily understood by end users, for example *“Passwords must contain lowercase and uppercase letters, and be 8 or more characters”* is a more clear description than *“Password consistency and strength enumerability (sec/* internal) check failed”*.

### 使用例

```
FAIL * NEED_REGISTRATION :You need to be registered to continue
NOTE AUTHENTICATE ACCOUNT_PASSPHRASE_UPDATED :Your passphrase hash has been automatically updated to use our new, more secure method
```

### 関連項目

- Standard Replies（IRCv3 拡張仕様）

---

## MARKREAD コマンド
<!-- slug: cmd-markread -->
**分類:** コマンド
**コマンド名:** MARKREAD
**定義仕様:** Read marker
**出典:** IRCv3: Read marker https://ircv3.net/specs/extensions/read-marker

### 書式

```
MARKREAD <target> [<timestamp>]
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

The `MARKREAD` command can be sent by both clients and servers.

This command has the following general syntax:

The `target` parameter specifies a single buffer (channel or nickname).

The `timestamp` parameter, if specified, MUST be a literal `*`, or have the format `timestamp=YYYY-MM-DDThh:mm:ss.sssZ`, as in the server-time extension.
     
#### 
          `MARKREAD` client set command 
     

When sent from a client, this command signals to the server that the last message read by the user, to the best knowledge of the client, has the specified timestamp. The timestamp MUST correspond to a previous message `time` tag. The timestamp MUST NOT be a literal `*`.

The server MUST reply to a successful `MARKREAD` client set command using a `MARKREAD` server command, or using an error message. If the provided timestamp is older than the server’s stored value, the server MUST reply to the client with a `MARKREAD` command carrying the server’s stored value.
     
#### 
          `MARKREAD` client get command 
     

When sent from a client, this `MARKREAD` command requests the server about the timestamp of the last message read by the user.

The server MUST reply to a successful `MARKREAD` get command using a `MARKREAD` server command, or using an error message.
     
#### 
          `MARKREAD` server command 
     

When sent from a server, the `MARKREAD` command signals to the client that the last message read by the user, to the best knowledge of the server, has the specified timestamp. In that case, the command has the following syntax:

If there is no known last message read timestamp, the `timestamp` parameter is a literal `*`. Otherwise, it is the formatted timestamp of the last read message.
     
#### 
          Command flows 
     

The server sends a `MARKREAD` command to a client in the following cases.

If the `draft/read-marker` capability is negotiated, after the server sends a server `JOIN` command to the client for a corresponding channel, the server MUST send a `MARKREAD` command for that channel. The command MUST be sent before the `RPL_ENDOFNAMES` reply for that channel following the `JOIN`.

If the `draft/read-marker` capability is negotiated, after the last read timestamp of a target changes, the server SHOULD send a `MARKREAD` command for that target to all the clients of the user.
     
#### 
          Read timestamp notes 
     

The last read timestamp of a target MUST only ever increase. If a client sends a `MARKREAD` command with a timestamp that is below or equal to the current known timestamp of the server, the server MUST reply with a `MARKREAD` command with the newer, previous value that was stored and ignore the client timestamp.
     
#### 
          Errors and Warnings 
     

Errors are returned using the standard replies syntax.

If the server receives a `MARKREAD` command with missing parameters, the `NEED_MORE_PARAMS` error code MUST be returned.

If the selectors were invalid, the `INVALID_PARAMS` error code SHOULD be returned.

If the read timestamp cannot be set or returned due to an error, the `INTERNAL_ERROR` error code SHOULD be returned.

### 使用例

```
MARKREAD <target> <timestamp>
```

```
MARKREAD <target>
```

```
MARKREAD <target> <timestamp>
```

### 関連項目

- Read marker（IRCv3 拡張仕様）

---

## METADATA コマンド
<!-- slug: cmd-metadata -->
**分類:** コマンド
**コマンド名:** METADATA
**定義仕様:** Metadata
**出典:** IRCv3: Metadata https://ircv3.net/specs/extensions/metadata

### 書式

```
METADATA <Target> <Subcommand> [<Param 1> ... [<Param n>]]
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

`Target` is a valid nickname or channel name. Clients SHOULD use the asterisk symbol (`*`) when targeting their own nickname.

`Subcommand` is one of the subcommands listed below. The allowed params are described in each subcommand description.

Clients MAY use this command during connection registration if the server advertises the `before-connect` token. Clients that have not completed connection registration MUST use `*` to target themselves, since they have not been assigned a nickname, even if they sent a `NICK` command.

### 使用例

```
METADATA <Target> <Key> <Visibility> <Value>
```

```
METADATA <Target> <Subcommand> [<Param 1> ... [<Param n>]]
```

### 関連項目

- Metadata（IRCv3 拡張仕様）

---

## MONITOR コマンド
<!-- slug: cmd-monitor -->
**分類:** コマンド
**コマンド名:** MONITOR
**定義仕様:** Monitor
**出典:** IRCv3: Monitor https://ircv3.net/specs/extensions/monitor

### 書式

```
MONITOR=100
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

The command used throughout this specification is `MONITOR`.

Each use of the `MONITOR` command takes a special modifier, indicating
the operation being performed.  The client MUST NOT attempt to specify
more than one modifier.  Only one special modifier may be used per `MONITOR`
command.

Thus it is impossible to combine additions to the list with removals from
the list – these MUST be done with two separate commands.

In commands and numerics where multiple targets may occur, the length of
the target list is limited only by the buffer size of 512 chars, as
defined in RFC1459.

Support of this specification is indicated by the MONITOR token in
`RPL_ISUPPORT` (005).  This token takes an optional parameter, of the maximum
amount of targets a client may have in their monitor list.  If no parameter
is specified, there is no limit.  A typical token would be:

For this specification, ‘target’ MUST be a valid nick as determined by
the IRC daemon.

### 使用例

```
MONITOR=100
```

```
:<server> 733 <nick> :End of MONITOR list
```

### 関連項目

- Monitor（IRCv3 拡張仕様）

---

## REDACT コマンド
<!-- slug: cmd-redact -->
**分類:** コマンド
**コマンド名:** REDACT
**定義仕様:** Message redaction
**出典:** IRCv3: Message redaction https://ircv3.net/specs/extensions/message-redaction

### 書式

```
REDACT <target> <msgid> [<reason>]
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

To redact a message, a client MUST negotiate the `draft/message-redaction`
capability and send a `REDACT` command to a target nickname or channel.
The command is defined as follows:

Where `<msgid>` is the id of the message to be redacted, which MUST be a
`PRIVMSG`, `NOTICE`, or `TAGMSG`.

An optional `<reason>` MAY be provided. As the last parameter, it MAY contain spaces.
If the client is authorised to delete the message, the server:

 
- SHOULD forward this `REDACT`, with an appropriate prefix, to the target
recipients that have negotiated the `draft/message-redaction` capability, in the
same way as PRIVMSG messages.
 
- MUST not forward this `REDACT` to target recipients that have not negotiated
this capability (see “Fallback” below)

### 使用例

```
REDACT <target> <msgid> [<reason>]
```

```
C: PRIVMSG #channel :an example
S: @msgid=123 :nick!u@h PRIVMSG #channel :an example
C: REDACT #channel 123 :bad example
S: :nick!u@h REDACT #channel 123 :bad example
```

### 関連項目

- Message redaction（IRCv3 拡張仕様）

---

## RENAME コマンド
<!-- slug: cmd-rename -->
**分類:** コマンド
**コマンド名:** RENAME
**定義仕様:** Channel Renaming
**出典:** IRCv3: Channel Renaming https://ircv3.net/specs/extensions/channel-rename

### 書式

```
Command: RENAME
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

This specification adds the `RENAME` command. This command allows a client to instruct the server to change the name of a channel, and in turn allows a server to inform a client that a channel name has been changed.

A channel rename preserves all channel state, such as membership, mode and topic.

The `RENAME` client to server command has two required parameters: the existing channel name, and the new channel name. An optional third parameter can provide a reason for renaming the channel. The server to client command MUST always include the third parameter, an empty string MAY be used if no reason is provided.

Server implementations MAY prevent channel renames that change the prefix type, to avoid changing channel properties other than the name.

Implementations MUST allow channels to be renamed while only changing the casing of a channel name.

### 使用例

```
C: RENAME #boaring #boring :Typo fix
S: :nick!user@host RENAME #boaring #boring :Typo fix
```

```
C: RENAME #coding #programming
S: :nick!user@host RENAME #coding #programming :
```

### 関連項目

- Channel Renaming（IRCv3 拡張仕様）

---

## SETNAME コマンド
<!-- slug: cmd-setname -->
**分類:** コマンド
**コマンド名:** SETNAME
**定義仕様:** setname Extension
**出典:** IRCv3: setname Extension https://ircv3.net/specs/extensions/setname

### 書式

```
SETNAME :realname goes here
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

The `setname` client capability allows clients to change their realname
(GECOS) on an active connection. It also allows servers to directly inform
clients about such a change.
This avoids a client reconnect when updating this value.

This capability MUST be referred to as `setname` at capability
negotiation time.

Servers advertising the `setname` capability MUST support usage of the
command even while the capability is not negotiated. Clients MUST NOT prevent
users from manually using the command while the capability is not negotiated.

If a client sends a `SETNAME` command without having negotiated the capability,
the server SHOULD handle it silently (with no response), as historic
implementations did.

When enabled, servers MUST provide a `NAMELEN` token in `RPL_ISUPPORT` with the
maximum allowed length for realnames.

The client-to-server `SETNAME` command looks as follows:

This command represents the intent to change the realname. The only, trailing
parameter is the new realname. If the capability is negotiated, the client
MUST assume that no change has happened until the server confirms this
change.

Servers MUST check the realname for validity (taking length limits into
consideration). If they accept the realname change, they MUST send the
server-to-client version of the `SETNAME` message to all clients in common
channels, as well as to the client from which it originated, to confirm the
change has occurred.

The `SETNAME` message MUST NOT be sent to clients which do not have the
`setname` capability negotiated.

The server-to-client `SETNAME` message looks as follows:

This message represents that the user identified by nick!user@host has changed
their realname to another value. The only, trailing parameter is the new
realname.

In order to take full advantage of the `SETNAME` message, clients must be
modified to support it. The proper way to do so is this:

1) Enable the `setname` capability at capability negotiation time during
   the login handshake.

2) On receipt of a server-to-client `SETNAME` message, update the realname
   portion of data structures and process channel users as appropriate.

### 使用例

```
:nick!user@host SETNAME :realname goes here
```

### 関連項目

- setname Extension（IRCv3 拡張仕様）

---

## TAGMSG コマンド
<!-- slug: cmd-tagmsg -->
**分類:** コマンド
**コマンド名:** TAGMSG
**定義仕様:** Message Tags
**出典:** IRCv3: Message Tags https://ircv3.net/specs/extensions/message-tags

### 書式

```
   Command: TAGMSG
Parameters: <msgtarget>
```

### 引数

- `<msgtarget>`

### 説明

A new message command `TAGMSG` is defined for sending messages with tags but no text content.
This message MUST be delivered to targets in the same way as `PRIVMSG` and `NOTICE`
messages. This means for example, honouring channel membership, modes,
`echo-message`,
`STATUSMSG`
prefixes, etc.

Servers MUST NOT deliver `TAGMSG` to clients that haven’t negotiated the message tags capability.

See `PRIVMSG` in RFC2812 for more details on replies and examples.

Clients that receive a `TAGMSG` command MUST NOT display them in the message history by default. Display guidelines are defined in the specifications of tags attached to the message.

### 使用例

```
   Command: TAGMSG
Parameters: <msgtarget>
```

```
C: @+example-client-tag=example-value TAGMSG #channel
```

### 関連項目

- Message Tags（IRCv3 拡張仕様）

---

## WEBIRC コマンド
<!-- slug: cmd-webirc -->
**分類:** コマンド
**コマンド名:** WEBIRC
**定義仕様:** WebIRC Extension
**出典:** IRCv3: WebIRC Extension https://ircv3.net/specs/extensions/webirc

### 書式

```
Command: WEBIRC
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

The `WEBIRC` command MUST be the first command sent from the WebIRC gateway to the IRC server and MUST be sent before capability negotiation.

The `WEBIRC` command takes four or five parameters: `password `, `gateway`, `hostname`, `ip`, and `options`.

 
- `password` Password authenticating the WebIRC gateway to the IRC server which must be agreed upon ahead of time
 
- `gateway` WebIRC gateway service name
 
- `hostname` User’s resolved hostname
 
- `ip` IPv4 or IPv6 address of the connecting user. If the IP address cannot be resolved to a DNS name, the IP address MUST be sent as both the `hostname` and `ip`. If the IP address is an IPv6 address beginning with a colon, it MUST be sent with a canonically-acceptable preceding zero.
 
- `options` is an optional set of space-separated arguments detailing other information about the connection.

If forward and reverse DNS do not match, the IP address SHOULD be sent as the `hostname` and the unverified `hostname` SHOULD NOT be sent (see Security Considerations). If the connection fails to the IRC server, the WebIRC gateway MUST return an `ERROR` with an appropriate message and terminate the connection.

Note: Previous implementations referred to the `gateway` field as `user`. This change is for documentation clarity only and maintains compatibility with all existing implementations.

### 使用例

```
WEBIRC password gateway hostname ip [:option1 option2...]
```

```
WEBIRC hunter2 ExampleGateway 3-100-51-198.location.example-isp.com 198.51.100.3
```

### 関連項目

- WebIRC Extension（IRCv3 拡張仕様）

---

## STARTTLS コマンド
<!-- slug: cmd-starttls -->
**分類:** コマンド
**コマンド名:** STARTTLS
**定義仕様:** tls Extension
**出典:** IRCv3: tls Extension https://ircv3.net/specs/deprecated/tls

### 書式

```
Command: STARTTLS
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

The tls client capability indicates that the server supports the STARTTLS command.

It is worth noting here that a client may request the tls capability with CAP REQ,
but this won’t affect that client’s ability to later send the STARTTLS command.
The STARTTLS command will always operate on servers which advertise the capability
regardless of if the client requests the capability or not.

To use STARTTLS a client simply sends the STARTTLS command to the server before the
client registers with the server using the NICK and USER commands, the server then
sends numeric 670 (RPL_STARTTLS), and the client initiates a SSL/TLS handshake.

If there is an error with setting up TLS on the server side, the server must send
numeric 691 (ERR_STARTTLS) containing a human-readable description of the error as
its parameter.

### 使用例

```
:server 670 <nick> :STARTTLS successful, proceed with TLS handshake
```

```
:server 691 <nick> :STARTTLS failed (Wrong moon phase)
```

### 関連項目

- tls Extension（IRCv3 拡張仕様）

---

## REGISTER コマンド
<!-- slug: cmd-register -->
**分類:** コマンド
**コマンド名:** REGISTER
**定義仕様:** account-registration Extension
**出典:** IRCv3: account-registration Extension https://ircv3.net/specs/extensions/account-registration

### 書式

```
REGISTER {<account> | "*"} {<email> | "*"} <password>
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

The `REGISTER` command informs the server of a request to register
an account named for the current nick of the requestor.

If `<account>` is `*`, then this value is the user’s current nickname.
If the server advertises the `custom-account-name` key, then this desired
account name can be different from the user’s current nickname.

The `REGISTER` command MAY be sent at any point during the connection
that the client has a valid nickname.
If the client sends `REGISTER` before completing connection registration,
and receives a `FAIL REGISTER COMPLETE_CONNECTION_REQUIRED`, it SHOULD make
a second attempt after it receives the welcome message.

The `VERIFY` command completes a registration that required verification
(eg. via email or CAPTCHA).

If `<account>` is `*`, then this value is the user’s current nickname.

### 使用例

```
VERIFY {<account> | "*"} <code>
```

### 関連項目

- account-registration Extension（IRCv3 拡張仕様）

---

## VERIFY コマンド
<!-- slug: cmd-verify -->
**分類:** コマンド
**コマンド名:** VERIFY
**定義仕様:** account-registration Extension
**出典:** IRCv3: account-registration Extension https://ircv3.net/specs/extensions/account-registration

### 書式

```
REGISTER {<account> | "*"} {<email> | "*"} <password>
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

The `REGISTER` command informs the server of a request to register
an account named for the current nick of the requestor.

If `<account>` is `*`, then this value is the user’s current nickname.
If the server advertises the `custom-account-name` key, then this desired
account name can be different from the user’s current nickname.

The `REGISTER` command MAY be sent at any point during the connection
that the client has a valid nickname.
If the client sends `REGISTER` before completing connection registration,
and receives a `FAIL REGISTER COMPLETE_CONNECTION_REQUIRED`, it SHOULD make
a second attempt after it receives the welcome message.

The `VERIFY` command completes a registration that required verification
(eg. via email or CAPTCHA).

If `<account>` is `*`, then this value is the user’s current nickname.

### 使用例

```
VERIFY {<account> | "*"} <code>
```

### 関連項目

- account-registration Extension（IRCv3 拡張仕様）

---

## ISUPPORT コマンド
<!-- slug: cmd-isupport -->
**分類:** コマンド
**コマンド名:** ISUPPORT
**定義仕様:** extended-isupport Extension
**出典:** IRCv3: extended-isupport Extension https://ircv3.net/specs/extensions/extended-isupport

### 書式

```
Command: ISUPPORT
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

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

---
