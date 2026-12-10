# 基盤・書式・接続登録

出典: 出典: <a href="https://www.rfc-editor.org/rfc/rfc1459.txt">RFC 1459</a>、<a href="https://www.rfc-editor.org/rfc/rfc2812.txt">RFC 2812</a>、<a href="https://modern.ircdocs.horse/">Modern IRC Client Protocol（modern.ircdocs.horse）</a>、<a href="https://ircv3.net/">IRCv3 仕様群（ircv3.net）</a>。このリファレンスは上記原典だけから組み立てたもので、仕様の意味は原典によります。原典に無い細部は補っていません。の各項目の出典欄を参照してください。
原典範囲: IRC リファレンス分類「基盤・書式・接続登録」（27 項目）。項目は原典の節の順序です。

## Message Format（メッセージ書式）
<!-- slug: message-format -->
**分類:** 基盤・書式・接続登録
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#message-format

### 書式

```
  message         ::= ['@' <tags> SPACE] [':' <source> SPACE] <command> <parameters> <crlf>
  SPACE           ::=  %x20 *( %x20 )   ; space character(s)
  crlf            ::=  %x0D %x0A        ; "carriage return" "linefeed"
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

An IRC message is a single line, delimited by a pair of `CR` `('\r', 0x0D)` and `LF` `('\n', 0x0A)` characters.

  
- When reading messages from a stream, read the incoming data into a buffer. Only parse and process a message once you encounter the `\r\n` at the end of it. If you encounter an empty message, silently ignore it.
  
- When sending messages, ensure that a pair of `\r\n` characters follows every single message your software sends out.

Messages have this format, as rough ABNF:

The specific parts of an IRC message are:

  
- 
**tags**: Optional metadata on a message, starting with `('@', 0x40)`.
  
- 
**source**: Optional note of where the message came from, starting with `(':', 0x3A)`.
  
- 
**command**: The specific command this message represents.
  
- 
**parameters**: If it exists, data relevant to this specific command.

These message parts, and parameters themselves, are separated by one or more ASCII SPACE characters `(' ', 0x20)`.

Most IRC servers limit messages to 512 bytes in length, including the trailing `CR-LF` characters. Implementations which include message tags need to allow additional bytes for the **tags** section of a message; clients must allow 8191 additional bytes and servers must allow 4096 additional bytes.

The following sections describe how to process each part, but here are a few complete example messages:

### 使用例

```
  :irc.example.com CAP LS * :multi-prefix extended-join sasl

  @id=234AB :dan!d@localhost PRIVMSG #chan :Hey what's up!

  CAP REQ :sasl
```

### 関連項目

- メッセージ書式の違い（原典間の違い）

---

## Tags（メッセージタグの書式）
<!-- slug: core-tags-syntax -->
**分類:** 基盤・書式・接続登録
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#tags

### 書式

```
  <tags>          ::= <tag> [';' <tag>]*
  <tag>           ::= <key> ['=' <escaped value>]
  <key>           ::= [ <client_prefix> ] [ <vendor> '/' ] <sequence of letters, digits, hyphens (`-`)>
  <client_prefix> ::= '+'
  <escaped value> ::= <sequence of any characters except NUL, CR, LF, semicolon (`;`) and SPACE>
  <vendor>        ::= <host>
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

This is the format of the **tags** part:

Basically, a series of `<key>[=<value>]` segments, separated by `(';', 0x3B)`.

The **tags** part is optional, and MUST NOT be sent unless explicitly enabled by a capability. This message part starts with a leading `('@', 0x40)` character, which MUST be the first character of the message itself. The leading `('@', 0x40)` is stripped from the value before it gets processed further.

Here are some examples of tags sections and how they could be represented as JSON objects:

For more information on processing tags – including the naming and registration of them, and how to escape values – see the IRCv3 Message Tags specification.

### 使用例

```
  @id=123AB;rose         ->  {"id": "123AB", "rose": ""}

  @url=;netsplit=tur,ty  ->  {"url": "", "netsplit": "tur,ty"}
```

### 関連項目

- メッセージ書式の違い（原典間の違い）
- Capability Negotiation（能力交渉の概念）（基盤・書式・接続登録）

---

## Source（送信元）
<!-- slug: core-source -->
**分類:** 基盤・書式・接続登録
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#source

### 書式

```
  source          ::=  <servername> / ( <nickname> [ "!" <user> ] [ "@" <host> ] )
  nick            ::=  <any characters except NUL, CR, LF, chantype character, and SPACE> <possibly empty sequence of any characters except NUL, CR, LF, and SPACE>
  user            ::=  <sequence of any characters except NUL, CR, LF, and SPACE>
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

The **source** (formerly known as **prefix**) is optional and starts with a `(':', 0x3A)` character (which is stripped from the value), and if there are no tags it MUST be the first character of the message itself.

The source indicates the true origin of a message. If the source is missing from a message, it’s is assumed to have originated from the client/server on the other end of the connection the message was received on.

Clients MUST NOT include a source when sending a message.

Servers MAY include a source on any message, and MAY leave a source off of any message. Clients MUST be able to process any given message the same way whether it contains a source or does not contain one.

### 使用例

原典に記述例はありません。

### 関連項目

- なし

---

## Command（コマンド要素）
<!-- slug: core-command-part -->
**分類:** 基盤・書式・接続登録
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#command

### 書式

```
  command         ::=  letter* / 3digit
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

The **command** must either be a valid IRC command or a numeric (a three-digit number represented as text).

Information on specific commands / numerics can be found in the Client Messages and Numerics sections, respectively.

### 使用例

原典に記述例はありません。

### 関連項目

- なし

---

## Parameters（引数要素）
<!-- slug: core-parameters-part -->
**分類:** 基盤・書式・接続登録
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#parameters

### 書式

```
  parameters      ::=  *( SPACE middle ) [ SPACE ":" trailing ]
  nospcrlfcl      ::=  <sequence of any characters except NUL, CR, LF, colon (`:`) and SPACE>
  middle          ::=  nospcrlfcl *( ":" / nospcrlfcl )
  trailing        ::=  *( ":" / " " / nospcrlfcl )
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

This is the format of the **parameters** part:

**Parameters** (or ‘params’) are extra pieces of information added to the end of a message. These parameters generally make up the ‘data’ portion of the message. What specific parameters mean changes for every single message.

Parameters are a series of values separated by one or more ASCII SPACE characters `(' ', 0x20)`. However, this syntax is insufficient in two cases: a parameter that contains one or more spaces, and an empty parameter. To permit such parameters, the final parameter can be prepended with a `(':', 0x3A)` character, in which case that character is stripped and the rest of the message is treated as the final parameter, including any spaces it contains. Parameters that contain spaces, are empty, or begin with a `':'` character MUST be sent with a preceding `':'`; in other cases the use of a preceding `':'` on the final parameter is OPTIONAL.

Software SHOULD AVOID sending more than 15 parameters, as older client protocol documents specified this was the maximum and some clients may have trouble reading more than this. However, clients MUST parse incoming messages with any number of them.

Here are some examples of messages and how the parameters would be represented as JSON lists:

As these examples show, a trailing parameter (a final parameter with a preceding `':'`) has the same semantics as any other parameter, and MUST NOT be treated specially or stored separately once the `':'` is stripped.

### 使用例

```
  :irc.example.com CAP * LIST :         ->  ["*", "LIST", ""]

  CAP * LS :multi-prefix sasl           ->  ["*", "LS", "multi-prefix sasl"]

  CAP REQ :sasl message-tags foo        ->  ["REQ", "sasl message-tags foo"]

  :dan!d@localhost PRIVMSG #chan :Hey!  ->  ["#chan", "Hey!"]

  :dan!d@localhost PRIVMSG #chan Hey!   ->  ["#chan", "Hey!"]

  :dan!d@localhost PRIVMSG #chan ::-)   ->  ["#chan", ":-)"]
```

### 関連項目

- なし

---

## Trailing（末尾引数）
<!-- slug: core-trailing -->
**分類:** 基盤・書式・接続登録
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#trailing

### 書式

```
  Message
      .Tags
      .Source
      .Verb
      .Params (containing all but the trailing param)
      .Trailing (containing just the trailing param)
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

Trailing is *a completely normal parameter*, except for the fact that it can contain spaces. When parsing messages, the ‘normal params’ and trailing should be appended and returned as a single list containing all the message params.

This is an example of an incorrect parser, that specifically separates normal params and trailing. When returning messages after parsing, **don’t return a struct/object containing these variables:**

Trailing *is a normal parameter*. Separating the parameter types in this way *will cause many breakages and weird issues*, as logic code will depend on the final param being in either `.Params` or `.Trailing`, when the simple fact is that it can be in either. Make sure that your message parser instead outputs parsed messages more like this:

This will make sure that you don’t run into silly trailing parameter errors.

### 使用例

```
  Message
      .Tags
      .Source
      .Verb
      .Params (including all normal params, and the trailing param if it exists)
```

### 関連項目

- なし

---

## Numeric Replies（numeric 応答の一般形）
<!-- slug: core-numeric-replies -->
**分類:** 基盤・書式・接続登録
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#numeric-replies

### 書式

```
Numeric Replies（numeric 応答の一般形）
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

Most messages sent from a client to a server generates a reply of some sort. The most common form of reply is the numeric reply, used for both errors and normal replies. Distinct from a normal message, a numeric reply MUST contain a `<source>` and use a three-digit numeric as the command. A numeric reply SHOULD contain the target of the reply as the first parameter of the message. A numeric reply is not allowed to originate from a client.

In all other respects, a numeric reply is just like a normal message. A list of numeric replies is supplied in the Numerics section.

### 使用例

原典に記述例はありません。

### 関連項目

- なし

---

## Wildcard Expressions（ワイルドカード）
<!-- slug: core-wildcard -->
**分類:** 基盤・書式・接続登録
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#wildcard-expressions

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

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

When wildcards are allowed in a string, it is referred to as a “mask”.

For string matching purposes, the protocol allows the use of two special characters: `('?', 0x3F)` to match one and only one character, and `('*', 0x2A)` to match any number of any characters. These two characters can be escaped using the `('\', 0x5C)` character.

The ABNF syntax for this is:

### 使用例

```
  a?c         ; Matches any string of 3 characters in length starting
              with "a" and ending with "c"

  a*c         ; Matches any string of 2 or more characters in length
              starting with "a" and ending with "c"
```

### 関連項目

- なし

---

## Connection Setup（接続）
<!-- slug: connection-setup -->
**分類:** 基盤・書式・接続登録
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#connection-setup

### 書式

```
Connection Setup（接続）
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

IRC client-server connections work over TCP/IP. The standard ports for client-server connections are TCP/6667 for plaintext, and TCP/6697 for TLS connections.

### 使用例

原典に記述例はありません。

### 関連項目

- なし

---

## Server-to-Server Protocol Structure
<!-- slug: s2s-structure -->
**分類:** 基盤・書式・接続登録
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#server-to-server-protocol-structure

### 書式

```
Server-to-Server Protocol Structure
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

Both RFC1459 and RFC2813 define a Server-to-Server protocol. But in the decades since, implementations have extended this protocol and diverged (see TS6 and P10), and servers have created entirely new protocols (see InspIRCd). The days where there was one Server-to-Server Protocol that everyone uses hasn’t existed for a long time now.

However, different IRC implementations don’t *need* to interact with each other. Networks generally run one server software across their entire network, and use the S2S protocol implemented by that server. The client protocol is important, but how servers on the network talk to each other is considered an implementation detail.

### 使用例

原典に記述例はありません。

### 関連項目

- なし

---

## Connection Registration（接続登録）
<!-- slug: connection-registration -->
**分類:** 基盤・書式・接続登録
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#connection-registration

### 書式

```
Connection Registration（接続登録）
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

Immediately upon establishing a connection the client must attempt registration, without waiting for any banner message from the server.

Until registration is complete, only a limited subset of commands SHOULD be accepted by the server. This is because it makes sense to require a registered (fully connected) client connection before allowing commands such as `JOIN`, `PRIVMSG` and others.

The recommended order of commands during registration is as follows:

  
- `CAP LS 302`
  
- `PASS`
  
- 
`NICK` and `USER`

  
- Capability Negotiation
  
- 
`SASL` (if negotiated)
  
- `CAP END`

The commands specified in steps 1-3 should be sent on connection. If the server supports capability negotiation then registration will be suspended and the client can negotiate client capabilities (steps 4-6). If the server does not support capability negotiation then registration will continue immediately without steps 4-6.

  
- 
    If the server supports capability negotiation, the `CAP` command suspends the registration process and immediately starts the capability negotiation process. `CAP LS 302` means that the client supports version `302` of client capability negotiation. The registration process is resumed when the client sends `CAP END` to the server.
  
  
- 
    The `PASS` command is not required for the connection to be registered, but if included it MUST precede the latter of the `NICK` and `USER` commands.
  
  
- 
    The `NICK` and `USER` commands are used to set the user’s nickname, username and “real name”. Unless the registration is suspended by a `CAP` negotiation, these commands will end the registration process.
  
  
- 
    The client should request advertised capabilities it wishes to enable here.
  
  
- 
    If the client supports SASL authentication and wishes to authenticate with the server, it should attempt this after a successful `CAP ACK` of the `sasl` capability is received and while registration is suspended.
  
  
- 
    If the server support capability negotiation, `CAP END` will end the negotiation period and resume the registration.
  

If the server is waiting to complete a lookup of client information (such as hostname or ident for a username), there may be an arbitrary wait at some point during registration. Servers SHOULD set a reasonable timeout for these lookups.

Additionally, some servers also send a `PING` and require a matching `PONG` from the client before continuing. This exchange may happen immediately on connection and at any time during connection registration, so clients MUST respond correctly to it.

Upon successful completion of the registration process, the server MUST send, in this order:

  
- 
`RPL_WELCOME` `(001)`,
  
- 
`RPL_YOURHOST` `(002)`,
  
- 
`RPL_CREATED` `(003)`,
  
- 
`RPL_MYINFO` `(004)`,
  
- at least one `RPL_ISUPPORT` `(005)` numeric to the client.
  
- The server MAY then send other numerics and messages.
  
- The server SHOULD then respond as though the client sent the `LUSERS` command and return the appropriate numerics.
  
- The server MUST then respond as though the client sent it the `MOTD` command, i.e. it must send either the successful Message of the Day numerics or the `ERR_NOMOTD` `(422)` numeric.
  
- If the user has client modes set on them automatically upon joining the network, the server SHOULD send the client the `RPL_UMODEIS` `(221)` reply or a `MODE` message with the client as target, preferably the former.

The first parameter of the `RPL_WELCOME` `(001)` message is the nickname assigned by the network to the client. Since it may differ from the nickname the client requested with the `NICK` command (due to, e.g. length limits or policy restrictions on nicknames), the client SHOULD use this parameter to determine its actual nickname at the time of connection. Subsequent nickname changes, client-initiated or not, will be communicated by the server sending a `NICK` message.

### 使用例

原典に記述例はありません。

### 関連項目

- 接続登録手順の違い（原典間の違い）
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
**分類:** 基盤・書式・接続登録
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#feature-advertisement

### 書式

```
Feature Advertisement（機能広告）
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

IRC servers and networks implement many different IRC features, limits, and protocol options that clients should be aware of. The `RPL_ISUPPORT` `(005)` numeric is designed to advertise these features to clients on connection registration, providing a simple way for clients to change their behaviour based on what is implemented on the server.

Once client registration is complete, the server MUST send at least one `RPL_ISUPPORT` numeric to the client. The server MAY send more than one `RPL_ISUPPORT` numeric and consecutive `RPL_ISUPPORT` numerics SHOULD be sent adjacent to each other.

Clients SHOULD NOT assume a server supports a feature unless it has been advertised in `RPL_ISUPPORT`. For `RPL_ISUPPORT` parameters which specify a ‘default’ value, clients SHOULD assume the default value for these parameters until the server advertises these parameters itself. This is generally done for compatibility reasons with older versions of the IRC protocol that do not specify the `RPL_ISUPPORT` numeric and servers that do not advertise those specific tokens.

For more information and specific details on tokens, see the `RPL_ISUPPORT` `(005)` reply.

A list of `RPL_ISUPPORT` parameters is available in the `RPL_ISUPPORT` Parameters section.

### 使用例

原典に記述例はありません。

### 関連項目

- ISUPPORT の有無と既定値の違い（原典間の違い）

---

## Capability Negotiation（能力交渉の概念）
<!-- slug: cap-negotiation-concept -->
**分類:** 基盤・書式・接続登録
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#capability-negotiation

### 書式

```
Capability Negotiation（能力交渉の概念）
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

Over the years, various extensions to the IRC protocol have been made by server programmers. Often, these extensions are intended to conserve bandwidth, close loopholes left by the original protocol specification, or add new features for users or for server administrators. Most of these changes are backwards-compatible with the base protocol specifications: A command may be added, a reply may be extended to contain more parameters, etc. However, there are extensions which are designed to change protocol behaviour in a backwards-incompatible way.

Capability Negotiation is a mechanism for the negotiation of protocol extensions, known as **client capabilities**, that makes sure servers implementing backwards-incompatible protocol extensions still interoperate with existing clients, and vice-versa.

Clients implementing capability negotiation will still interoperate with servers that do not implement it; similarly, servers that implement capability negotiation will successfully communicate with clients that do not implement it.

IRC is an asynchronous protocol, which means that clients may issue additional IRC commands while previous commands are being processed. Additionally, there is no guarantee of a specific kind of banner being issued upon connection. Some servers also do not complain about unknown commands during registration, which means that a client cannot reliably do passive implementation discovery at registration time.

The solution to these problems is to allow for active capability negotiation, and to extend the registration process with this negotiation. If the server supports capability negotiation, the registration process will be suspended until negotiation is completed. If the server does not support this, then registration will complete immediately and the client will not use any capabilities.

Capability negotiation is started by the client issuing a `CAP LS 302` command (indicating to the server support for IRCv3.2 capability negotiation). Negotiation is then performed with the `CAP REQ`, `CAP ACK`, and `CAP NAK` commands, and is ended with the `CAP END` command.

If used during initial registration, and the server supports capability negotiation, the `CAP` command will suspend registration. Once capability negotiation has ended the registration process will continue.

Clients and servers should implement capability negotiation and the `CAP` command based on the Capability Negotiation specification. Updates, improvements, and new versions of capability negotiation are managed by the IRCv3 Working Group.

### 使用例

原典に記述例はありません。

### 関連項目

- 接続登録手順の違い（原典間の違い）

---

## Servers（サーバー）
<!-- slug: concept-servers -->
**分類:** 基盤・書式・接続登録
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#servers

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

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

Servers form the backbone of IRC, providing a point to which clients may connect and talk to each other, and a point for other servers to connect to, forming an IRC network.

The most common network configuration for IRC servers is that of a spanning tree [see the figure below], where each server acts as a central node for the rest of the network it sees. Other topologies are being experimented with, but right now there are none widely used in production.

Format of a typical IRC network.

There have been several terms created over time to describe the roles of different servers on an IRC network. Some of the most common terms are as follows:

  
- 
**Hub**: A ‘hub’ is a server that connects to multiple other servers. For instance, in the figure above, Server 2, Server 3, and Server 4 would be examples of hub servers.
  
- 
**Core Hub**: A ‘core hub’ is typically a hub server that connects fairly major parts of the IRC network together. What is considered a core hub will change depending on the size of a network and what the administrators of the network consider important. For instance, in the figure above, Server 1, Server 2, and Server 3 may be considered core hubs by the network administrators.
  
- 
**Leaf**: A ‘leaf’ is a server that is only connected to a single other server on the network. Typically, leafs are the primary servers that handle client connections. In the figure above, Servers 7, 8, 10, 13, 14, and others would be considered leaf servers.
  
- 
**Services**: A ‘services’ server is a special type of server that extends the capabilities of the server software on the network (ie, they provide *services* to the network). Services are not used on all networks, and the capabilities typically provided by them may be built-into server software itself rather than being provided by a separate software package. Features usually handled by services include client account registration (as are typically used for SASL authentication), channel registration (allowing client accounts to ‘own’ channels), and further modifications and extensions to the IRC protocol. ‘Services’ themselves are **not** specified in any way by the protocol, they are different from the services defined by the RFCs. What they provide depends entirely on the software packages being run.

A trend these days is to hide the real structure of a network from regular users. Networks that implement this may restrict or modify commands like `MAP` so that regular users see every other server on the network as linked directly to the current server. When this is done, servers that do not handle client connections may also be hidden from users (hubs hidden in this way can be called ‘hidden hubs’). Generally, IRC operators can always see the true structure of a network.

These terms are not generally used in IRC protocol documentation, but may be used by the administrators of a network in order to differentiate the servers they run and their roles.

Servers SHOULD pick a name which contains a dot character `(".", 0x2E)`. This can help clients disambiguate between server names and nicknames in a message source.

### 使用例

原典に記述例はありません。

### 関連項目

- AUTHENTICATE コマンド（コマンド）
- Services（サービス）（基盤・書式・接続登録）

---

## Clients（クライアント）
<!-- slug: concept-clients -->
**分類:** 基盤・書式・接続登録
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#clients

### 書式

```
Clients（クライアント）
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

A client is anything connecting to a server that is not another server. Each client is distinguished from other clients by a unique nickname. In addition to the nickname, all servers must have the following information about all clients: the real name/address of the host that the client is connecting from, the username of the client on that host, and the server to which the client is connected.

Nicknames are non-empty strings with the following restrictions:

  
- They MUST NOT contain any of the following characters: space `(' ', 0x20)`, comma `(',', 0x2C)`, asterisk `('*', 0x2A)`, question mark `('?', 0x3F)`, exclamation mark `('!', 0x21)`, at sign `('@', 0x40)`.
  
- They MUST NOT start with any of the following characters: dollar `('$', 0x24)`, colon `(':', 0x3A)`.
  
- They MUST NOT start with a character listed as a channel type, channel membership prefix, or prefix listed in the IRCv3 `multi-prefix` Extension.
  
- They SHOULD NOT contain any dot character `('.', 0x2E)`.

Servers MAY have additional implementation-specific nickname restrictions and SHOULD avoid the use of nicknames which are ambiguous with commands or command parameters where this could lead to confusion or error.

### 使用例

原典に記述例はありません。

### 関連項目

- なし

---

## Services（サービス）
<!-- slug: concept-services -->
**分類:** 基盤・書式・接続登録
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#services

### 書式

```
Services（サービス）
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

Services were a different kind of clients than users, defined in the RFC2812. They were to provide or collect information about the IRC network. They are no longer used now. As such the service-related messages (`SERVICE`, `SERVLIST` and `SQUERY`) are also deprecated.

#### 
Operators

To allow a reasonable amount of order to be kept within the IRC network, a special class of clients (operators) are allowed to perform general maintenance functions on the network. Although the powers granted to an operator can be considered as ‘dangerous’, they are nonetheless required.

The tasks operators can perform vary with different server software and the specific privileges granted to each operator. Some can perform network maintenance tasks, such as disconnecting and reconnecting servers as needed to prevent long-term use of bad network routing. Some operators can also remove a user from their server or the IRC network by ‘force’, i.e. the operator is able to close the connection between a client and server.

The justification for operators being able to remove users from the network is delicate since its abuse is both destructive and annoying. However, IRC network policies and administrators handle operators who abuse their privileges, and what is considered abuse by that network.

### 使用例

原典に記述例はありません。

### 関連項目

- なし

---

## Channels（チャンネル）
<!-- slug: concept-channels -->
**分類:** 基盤・書式・接続登録
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#channels

### 書式

```
Channels（チャンネル）
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

A channel is a named group of one or more clients. All clients in the channel will receive all messages addressed to that channel. The channel is created implicitly when the first client joins it, and the channel ceases to exist when the last client leaves it. While the channel exists, any client can reference the channel using the name of the channel. Networks that support the concept of ‘channel ownership’ may persist specific channels in some way while no clients are connected to them.

Channel names are strings (beginning with specified prefix characters). Apart from the requirement of the first character being a valid channel type prefix character; the only restriction on a channel name is that it may not contain any spaces `(' ', 0x20)`, a control G / `BELL` `('^G', 0x07)`, or a comma `(',', 0x2C)` (which is used as a list item separator by the protocol).

There are several types of channels used in the IRC protocol. The first standard type of channel is a regular channel, which is known to all servers that are connected to the network. The prefix character for this type of channel is `('#', 0x23)`. The second type are server-specific or local channels, where the clients connected can only see and talk to other clients on the same server. The prefix character for this type of channel is `('&', 0x26)`. Other types of channels are described in the Channel Types section.

Along with various channel types, there are also channel modes that can alter the characteristics and behaviour of individual channels. See the Channel Modes section for more information on these.

To create a new channel or become part of an existing channel, a user is required to join the channel using the `JOIN` command. If the channel doesn’t exist prior to joining, the channel is created and the creating user becomes a channel operator. If the channel already exists, whether or not the client successfully joins that channel depends on the modes currently set on the channel. For example, if the channel is set to `invite-only` mode (`+i`), the client only joins the channel if they have been invited by another user or they have been exempted from requiring an invite by the channel operators.

Channels also contain a topic. The topic is a line shown to all users when they join the channel, and all users in the channel are notified when the topic of a channel is changed. Channel topics commonly state channel rules, links, quotes from channel members, a general description of the channel, or whatever the channel operators want to share with the clients in their channel.

A user may be joined to several channels at once, but a limit may be imposed by the server as to how many channels a client can be in at one time. This limit is specified by the `CHANLIMIT` `RPL_ISUPPORT` parameter. See the Feature Advertisement section for more details on `RPL_ISUPPORT`.

If the IRC network becomes disjoint because of a split between servers, the channel on either side is composed of only those clients which are connected to servers on the respective sides of the split, possibly ceasing to exist on one side. When the split is healed, the connecting servers ensure the network state is consistent between them.

#### 
Channel Operators

Channel operators (or “chanops”) on a given channel are considered to ‘run’ or ‘own’ that channel. In recognition of this status, channel operators are endowed with certain powers which let them moderate and keep control of their channel.

Most IRC operators do not concern themselves with ‘channel politics’. In addition, a large number of networks leave the management of specific channels up to chanops where possible, and try not to interfere themselves. However, this is a matter of network policy, and it’s best to consult the Message of the Day when looking at channel management.

IRC servers may also define other levels of channel moderation. These can include ‘halfop’ (half operator), ‘protected’ (protected user/operator), ‘founder’ (channel founder), and any other positions the server wishes to define. These moderation levels have varying privileges and can execute, and not execute, various channel management commands based on what the server defines.

The commands which may only be used by channel moderators include:

  
- 
`KICK`: Eject a client from the channel
  
- 
`MODE`: Change the channel’s modes
  
- 
`INVITE`: Invite a client to an invite-only channel (mode +i)
  
- 
`TOPIC`: Change the channel topic in a mode +t channel

Channel moderators are identified by the channel member prefix (`'@'` for standard channel operators, `'%'` for halfops) next to their nickname whenever it is associated with a channel (e.g. replies to the `NAMES`, `WHO`, and `WHOIS` commands).

Specific prefixes and moderation levels are covered in the Channel Membership Prefixes section.

### 使用例

原典に記述例はありません。

### 関連項目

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
**分類:** 基盤・書式・接続登録
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#one-to-one-communication

### 書式

```
一対一通信
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

Communication on a one-to-one basis is usually only performed by clients, since most server-server traffic is not a result of servers talking only to each other.

Servers should be able to send a message from any one client to any other. Servers send a message in exactly one direction along the spanning tree to reach any client. Thus the path of a message being delivered is the shortest path between any two points on the spanning tree.

The following examples all refer to the figure above.

  
- 
    A message between clients 1 and 2 is only seen by server A, which sends it straight to client 2.
  
  
- 
    A message between clients 1 and 3 is seen by servers A, B, and client 3. No other clients or servers are allowed to see the message.
  
  
- 
    A message between clients 2 and 4 is seen by servers A, B, C, D, and client 4 only.

### 使用例

原典に記述例はありません。

### 関連項目

- なし

---

## 一対多通信
<!-- slug: comm-one-to-many -->
**分類:** 基盤・書式・接続登録
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#one-to-many-communication

### 書式

```
一対多通信
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

The main goal of IRC is to provide a forum which allows easy and efficient conferencing (one to many conversations). IRC offers several means to achieve this, each serving its own purpose.

#### 
To A Channel

In IRC, the channel has a role equivalent to that of the multicast group; their existence is dynamic and the actual conversation carried out on a channel is generally sent only to servers which are supporting users on a given channel, and only once to every local link as each server is responsible for fanning the original message to ensure it will reach all recipients.

The following examples all refer to the above figure:

  
- 
    Any channel with a single client in it. Messages to this channel go to the server and then nowhere else.
  
  
- 
    Two clients in a channel. All messages traverse a path as if they were private messages between the two clients outside a channel.
  
  
- 
    Clients 1, 2, and 3 are in a channel. All messages to this channel are sent to all clients and only those servers which must be traversed by the message if it were a private message to a single client. If client 1 sends a message, it goes back to client 2 and then via server B to client 3.
  

#### 
To A Host/Server Mask

To provide with some mechanism to send messages to a large body of related users, host and server mask messages are available. These messages are sent to users whose host or server information match that of the given mask. The messages are only sent to locations where the users are, in a fashion similar to that of channels.

#### 
To A List

The least efficient style of one-to-many conversation is through clients talking to a ‘list’ of targets (client, channel, ask). How this is done is almost self-explanatory: the client gives a list of destinations to which the message is to be delivered and the server breaks it up and dispatches a separate copy of the message to each given destination.

This is not as efficient as using a channel since the destination list may be broken up and the dispatch sent without checking to make sure duplicates aren’t sent down each path.

### 使用例

原典に記述例はありません。

### 関連項目

- なし

---

## 一斉通信
<!-- slug: comm-one-to-all -->
**分類:** 基盤・書式・接続登録
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#one-to-all

### 書式

```
一斉通信
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

The one-to-all type of message is better described as a broadcast message, sent to all clients or servers or both. On a large network of users and servers, a single message can result in a lot of traffic being sent over the network in an effort to reach all of the desired destinations.

For some class of messages, there is no option but to broadcast it to all servers to that the state information held by each server is consistent between them.

#### 
Client-to-Client

IRC Operators may be able to send a message to every client currently connected to the network. This depends on the specific features and commands implemented in the server software.

#### 
Client-to-Server

Most of the commands which result in a change of state information (such as channel membership, channel modes, user status, etc.) MUST be sent to all servers by default, and this distribution SHALL NOT be changed by the client.

#### 
Server-to-Server

While most messages between servers are distributed to all ‘other’ servers, this is only required for any message that affects a user, channel, or server. Since these are the basic items found in IRC, nearly all messages originating from a server are broadcast to all other connected servers.

### 使用例

原典に記述例はありません。

### 関連項目

- なし

---

## Regular Channels（#）
<!-- slug: channel-regular -->
**分類:** 基盤・書式・接続登録
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#regular-channels-

### 書式

```
Regular Channels（#）
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

The prefix character for this type of channel is `('#', 0x23)`.

This channel is what’s referred to as a normal channel. Clients can join this channel, and the first client who joins a normal channel is made a channel operator, along with the appropriate channel membership prefix. On most servers, newly-created channels have then protected topic `"+t"` and no external messages `"+n"` modes enabled, but exactly what modes new channels are given is up to the server.

Regular channels are persisted across the network. If two clients on different servers join the same regular channel, they’ll be able to see that each other are joined, and will see messages sent to the channel by the other client.

On servers that support the concept of ‘channel ownership’ (a client being able to own a channel and retain control of it with their account), clients may not receive channel operator priveledges on joining an otherwise empty channel.

### 使用例

原典に記述例はありません。

### 関連項目

- Protected Topic Mode（モード・プレフィックス）
- No External Messages Mode（モード・プレフィックス）

---

## Local Channels（&）
<!-- slug: channel-local -->
**分類:** 基盤・書式・接続登録
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#local-channels-

### 書式

```
Local Channels（&）
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

The prefix character for this type of channel is `('&', 0x26)`.

This channel is what’s referred to as a local channel. Clients can join this channel as normal, and the first client who joins a normal channel is made a channel operator, but the channel is not persisted across the network. In other words, each server has its own set of local channels that the other servers on the network don’t see.

If a client on server A and a client on server B join the channel `&info`, they will not be able to see each other or the messages each posts to their server’s local channel `&info`. However, if a client on server A and another client on server A join the channel `&info`, they will be able to see each other and the messages the other posts to that local channel.

Generally, the concept of channel ownership is not supported for local channels. Local channels also aren’t as widely available as regular channels. As well, some networks disable or disallow local channels as opers across the network can neither see nor administrate them.

### 使用例

原典に記述例はありません。

### 関連項目

- なし

---

## Character Encodings（付録）
<!-- slug: appendix-character-encodings -->
**分類:** 基盤・書式・接続登録
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#character-encodings

### 書式

```
Character Encodings（付録）
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

Character encodings in IRC are hard. UTF-8 is recommended, the mess of Latin-1/ISO-8859-1(5)/CP1252 also seems common, but all sorts of other encodings are also used in practice. Particularly on networks that support other languages, and were created before UTF-8 became as widespread as it has.

When sending, we always recommend UTF-8. When decoding, we generally recommend trying UTF-8 and falling back to Latin-1 (what has been called the Hybrid encoding).

For clients, this is fine. Even if they incorrectly decode a private message, the user should see that the message has been decoded incorrectly and be able to resolve the issue (hopefully by telling the sending user to use UTF-8).

However, servers are in a trickier position (especially for PRIVMSG/NOTICE or any other command that takes arbitrary user input such as USER, TOPIC, etc). Servers should simply treat this input from the user as a character array they accept and then spit out again, no trouble.

Servers implemented in languages with first-class Unicode strings may wish to treat IRC lines and messages as Unicode text internally. For servers to treat messages in this way, they need to decode lines as they’re received and later encode the lines before they’re sent out.

This presents an issue. What if the line from the user is decoded incorrectly, modified (eg. by casefolding), and then sent out? (see also: Mojibake). What these servers may instead do is either:

  
- follow the lead of the majority of existing servers and treat these parameters as byte arrays not to be parsed or decoded in any way.
  
- attempt to decode all incoming lines as UTF-8 (possibly using Hybrid encoding like clients do) and if the line cannot be decoded it is ignored or returns an error. The IRCv3 `UTF8ONLY` specification allows them to signal this to clients.

The former ensures all messages are sent correctly, and the latter simplifies server implementations and allows clients to disable decoding heuristics.

### 使用例

原典に記述例はありません。

### 関連項目

- なし

---

## Message Parsing and Assembly（付録）
<!-- slug: appendix-message-parsing -->
**分類:** 基盤・書式・接続登録
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#message-parsing-and-assembly

### 書式

```
Message Parsing and Assembly（付録）
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

Message parsing/assembly is one area where implementations can differ wildly, and is a common vector for both security issues and general runtime problems.

Message Parsing is turning raw IRC messages into the various message parts (tags, prefix, command, parameters). Message Assembly is the opposite – taking the various message parts and creating an IRC line to be sent over the wire.

Implementors should ensure that their message parsing and assembly responds in expected ways, by running their software through test cases. I recommend these public-domain irc-parser-tests, which are reasonably extensive.

### 使用例

原典に記述例はありません。

### 関連項目

- なし

---

## Casemapping（付録）
<!-- slug: appendix-casemapping -->
**分類:** 基盤・書式・接続登録
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#casemapping

### 書式

```
Casemapping（付録）
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

Casemapping, at least right now, is a topic where implementations differ greatly.

### 使用例

原典に記述例はありません。

### 関連項目

- casemapping 対象文字の違い（原典間の違い）

---

## Obsolete Commands（付録）
<!-- slug: appendix-obsolete-commands -->
**分類:** 基盤・書式・接続登録
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#obsolete-commands

### 書式

```
Obsolete Commands（付録）
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

- 
`SUMMON`:
was used to request people to connect to the network, by writing to their TTY.
This only made sense back when users had shells on the same server as the IRC daemon.
  
- 
`TRACE`:
showed a path in the server graph, between the user and a target.
Nowadays, many servers either don’t implement it, or return redacted data.
  
- 
`ISON`:
replaced by the IRCv3 Monitor specification
  
- 
`WATCH`:
was never formally specified, and is also replaced by IRCv3 Monitor.

### 使用例

原典に記述例はありません。

### 関連項目

- なし

---

## Obsolete Numerics（付録）
<!-- slug: appendix-obsolete-numerics -->
**分類:** 基盤・書式・接続登録
**出典:** Modern IRC Client Protocol https://modern.ircdocs.horse/#obsolete-numerics

### 書式

```
Obsolete Numerics（付録）
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

These are numerics contained in RFC1459 and RFC2812 that are not contained in this document or that should be considered obsolete.

  
- 
**`RPL_BOUNCE (005)`**: `005` is now used for `RPL_ISUPPORT` `(005)`. `RPL_BOUNCE` `(010)` was moved to `010`

  
- 
**`RPL_SUMMONING (342)`**: Was a reply to the deprecated `SUMMON` command.

### 使用例

原典に記述例はありません。

### 関連項目

- なし

---
