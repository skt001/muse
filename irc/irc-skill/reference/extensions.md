# IRCv3 拡張仕様

出典: 出典: <a href="https://www.rfc-editor.org/rfc/rfc1459.txt">RFC 1459</a>、<a href="https://www.rfc-editor.org/rfc/rfc2812.txt">RFC 2812</a>、<a href="https://modern.ircdocs.horse/">Modern IRC Client Protocol（modern.ircdocs.horse）</a>、<a href="https://ircv3.net/">IRCv3 仕様群（ircv3.net）</a>。このリファレンスは上記原典だけから組み立てたもので、仕様の意味は原典によります。原典に無い細部は補っていません。の各項目の出典欄を参照してください。
原典範囲: IRC リファレンス分類「IRCv3 拡張仕様」（48 項目）。項目は原典の節の順序です。

## chathistory Batch Type
<!-- slug: ext-batches-chathistory -->
**分類:** IRCv3 拡張仕様
**仕様URL:** https://ircv3.net/specs/batches/chathistory
**出典:** IRCv3: chathistory Batch Type https://ircv3.net/specs/batches/chathistory

### 書式

```
:irc.host BATCH +sxtUfAeXBgNoD chathistory #channel
@batch=sxtUfAeXBgNoD;time=2015-06-26T19:40:31.230Z :foo!foo@example.com PRIVMSG #channel :I like turtles.
@batch=sxtUfAeXBgNoD;time=2015-06-26T19:43:53.410Z :bar!bar@example.com NOTICE #channel :Tortoises are better.
@batch=sxtUfAeXBgNoD;time=2015-06-26T19:48:18.140Z :irc.host PRIVMSG #channel :Squishy animals are inferior to computers.
:irc.host BATCH -sxtUfAeXBgNoD
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

Copyright © 2015 Sadie Powell <sadie@sadiepowell.dev>

Unlimited redistribution and modification of this document is allowed provided that the above copyright notice and this permission notice remains intact.
   

     
          Description 
     
This document describes the format of the `chathistory` batch type.

The `chathistory` batch type takes one parameter. This parameter contains the
target of messages within the batch. The target MUST either be the nick of the
remote client for private messages or the name of a channel which the
local client is in for public messages.

When a client which has enabled the `batch` capability performs an
action which requires chat history to be relayed to it (e.g. joining a channel
with InspIRCd’s `chanhistory` mode enabled) the server SHOULD put all PRIVMSGs
and NOTICEs into a single `chathistory` batch. If the client has also enabled
the `server-time` capability then messages inside the batch MUST
be tagged with the time at which they were originally sent.
     
          Examples 
     
     
### 
          Channel Message 
     

     
### 
          Private Message

### 使用例

```
:irc.host BATCH +sxtUfAeXBgNoD chathistory remote
@batch=sxtUfAeXBgNoD;time=2015-06-26T19:40:31.230Z :remote!foo@example.com PRIVMSG local :I like turtles.
@batch=sxtUfAeXBgNoD;time=2015-06-26T19:43:53.410Z :local!bar@example.com PRIVMSG remote :Tortoises are better.
:irc.host BATCH -sxtUfAeXBgNoD
```

### 関連項目

- なし

---

## netsplit and netjoin Batch Types
<!-- slug: ext-batches-netsplit -->
**分類:** IRCv3 拡張仕様
**仕様URL:** https://ircv3.net/specs/batches/netsplit
**出典:** IRCv3: netsplit and netjoin Batch Types https://ircv3.net/specs/batches/netsplit

### 書式

```
:irc.host BATCH +yXNAbvnRHTRBv netsplit irc.hub other.host
@batch=yXNAbvnRHTRBv :aji!a@a QUIT :irc.hub other.host
@batch=yXNAbvnRHTRBv :nenolod!a@a QUIT :irc.hub other.host
@batch=yXNAbvnRHTRBv :jilles!a@a QUIT :irc.hub other.host
:irc.host BATCH -yXNAbvnRHTRBv
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

Copyright © 2014 Alex Iadicicco <http://github.com/aji>

Unlimited redistribution and modification of this document is allowed provided that the above copyright notice and this permission notice remains intact.
   

     
          Description 
     
This document describes the format of the `netsplit` and `netjoin` batch
types.

When a netsplit occurs, the server MUST put all resulting QUITs into
a single `netsplit` batch. Similarly, all netjoin-related JOINs MUST be
put into a *single* `netjoin` batch. Both types have 2 arguments, which are
the names of the servers that are splitting or joining, or *.net *.split
and *.net *.join if the server has chosen to hide links.

Clients that do not understand the `netsplit` and `netjoin` batch types
can safely interpret the batched QUITs and JOINs as standard QUITs
and JOINs.
     
          Example 
     
An example netsplit is as follows:

An example netjoin is as follows:

     
          Errata 
     
For consistency with capabilities and tags these types were renamed to lower case
(from `NETSPLIT` to `netsplit`).

### 使用例

```
:irc.host BATCH +4lMeQwsaOMs6s netjoin irc.hub other.host
@batch=4lMeQwsaOMs6s :aji!a@a JOIN #atheme
@batch=4lMeQwsaOMs6s :nenolod!a@a JOIN #atheme
@batch=4lMeQwsaOMs6s :jilles!a@a JOIN #atheme
@batch=4lMeQwsaOMs6s :nenolod!a@a JOIN #ircv3
@batch=4lMeQwsaOMs6s :jilles!a@a JOIN #ircv3
@batch=4lMeQwsaOMs6s :Elizacat!a@a JOIN #ircv3
:irc.host BATCH -4lMeQwsaOMs6s
```

### 関連項目

- なし

---

## channel-context client tag
<!-- slug: ext-client-tags-channel-context -->
**分類:** IRCv3 拡張仕様
**仕様URL:** https://ircv3.net/specs/client-tags/channel-context
**出典:** IRCv3: channel-context client tag https://ircv3.net/specs/client-tags/channel-context

### 書式

```
+channel-context=<channel>
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

Copyright © 2022 delthas <delthas@dille.cc>

Unlimited redistribution and modification of this document is allowed provided that the above copyright notice and this permission notice remains intact.
   

     
          Introduction 
     
This specification defines a client-only message tag to indicate the channel a private PRIVMSG or NOTICE should be displayed in.
     
          Motivation 
     
Responding to PRIVMSG messages in channels with NOTICE messages in private is a widely-used IRC practice for bots, in order to prevent flooding a channel with messages only useful for a single user. Clients have developed heuristics for matching incoming private NOTICE to their channel context, but these heuristics are error-prone and difficult to implement for past messages with CHATHISTORY.

This tag enables clients to systematically know in which channel a private PRIVMSG or NOTICE should be displayed, because the sender can now communicate that information in the message.
     
          Architecture 
     
     
### 
          Dependencies 
     

Clients wishing to use this tag MUST negotiate the `message-tags` capability with the server.
     
### 
          Format 
     

The channel-context tag is sent by a client with the client-only prefix `+`. The value MUST be a valid channel name.

This tag MUST be attached to PRIVMSG and NOTICE messages to users only. Clients MUST ignore this tag if it is not attached to a private PRIVMSG or NOTICE message or if its value is not a valid channel name.
     
          Client implementation considerations 
     
This section is non-normative.

When clients receive a private PRIVMSG or NOTICE message from a user with this tag, they can display that message in the buffer specified in the tag, as if it was a channel message.

To prevent abuse, client implementations might allow users to hide these messages when the sender does not belong to the specified channel.
     
          Examples 
     
In this example, user `me` requests documentation from bots in channel `#chan`, then gets the response in private, but in the context of that channel, using `channel-context`.

Software supporting +channel-context: bIRC, Halloy, IRCafe, Mango, Obby, Limnoria

### 使用例

```
C: PRIVMSG #chan :!help
S: @+channel-context=#chan :bot!bot@bot NOTICE me :I'm helping.
```

### 関連項目

- @+channel-context タグ（メッセージタグ）

---

## react client tag
<!-- slug: ext-client-tags-react -->
**分類:** IRCv3 拡張仕様
**仕様URL:** https://ircv3.net/specs/client-tags/react
**出典:** IRCv3: react client tag https://ircv3.net/specs/client-tags/react

### 書式

```
+draft/react=<reaction>
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

Copyright © 2016 James Wheare <james@irccloud.com>

Unlimited redistribution and modification of this document is allowed provided that the above copyright notice and this permission notice remains intact.

This specification is a work-in-progress and may have major incompatible changes without warning.

This specification may change at any time and we do not recommend implementing it in a production environment.
   

     
          Notes for implementing work-in-progress version 
     
This is a work-in-progress specification.

Software implementing this work-in-progress specification MUST NOT use the
unprefixed `+react` or `+unreact` tag names. Instead, implementations SHOULD use the
`+draft/react` and `+draft/unreact` tag names to be interoperable with other software
implementing a compatible work-in-progress version.

The final version of the specification will use unprefixed tag names.
     
          Introduction 
     
This specification defines client-only message tags to indicate reactions and unreactions to other messages
     
          Motivation 
     
This tag provides a means of communicating with context-sensitive, potentially non-textual reactions. It allows chat participants to respond to each other with text, symbols, emoticons, or emoji that don’t necessarily appear as full messages, but instead as lightweight annotations, displayed adjacent to a parent message.

While most IRC users do not expect messages to be removable, reactions are meant to be sent quickly, changed based on opinion and removed if sent accidentally. For this reason, it is common for implementations of emoji reactions in other protocols to allow an unreaction feature.
     
          Architecture 
     
     
### 
          Dependencies 
     

Clients wishing to use this tag MUST negotiate the `message-tags` capability with the server. Additionally, this tag MUST be used in conjunction with the `+reply` client tag.
     
### 
          Format 
     

The react tag is sent by a client with the client-only prefix `+`. The value has no restrictions.

The unreact tag is sent by a client with the client-only prefix `+`. The value has no restrictions.

These tags MAY be attached to an empty message.

The `+draft/react` and `+draft/unreact` tags MUST NOT both be attached to a single message.
     
          Client implementation considerations 
     
This section is non-normative

When reactions are sent as empty messages, they may not be visible to clients that don’t support them. This may be the desired outcome, since they’re intended as lightweight responses whose meaning might be lost when detached from their parent context. They may also be numerous and take up more room in the message history than intended by the sender.

However, reactions might also create their own context, sparking further conversation, so it might make sense to display them as a full message body.

Clients might wish to enable a preference to allow their users to choose whether they want to send reactions as tag-only or duplicated in the message body.

Other reasons for users not to see a reaction might include:

 
- Server-side filtering or moderation
 
- Archived message history being viewed in a client without all subsequent replies

     
### 
          Value restrictions 
     

This specification doesn’t define any restrictions on what can be sent as the reaction value. Clients might wish to apply their own restrictions for which values are allowed to be sent or received. For instance, a byte limit may be appropriate, or white/blacklists.
     
          Examples 
     
In this example, a `TAGMSG` is sent to a channel with an ID provided by the server. A client sends a reaction reply to this message and the server sends an echo-message back to the client.

An example of an emoticon reaction

An example of an emoji reaction

An example of a reaction sent as a `PRIVMSG` with an additional message body

An example of a reaction and unreaction sent as a `TAGMSG`s

Software supporting +draft/react: bIRC, Halloy, IRCafe, Mango, IRCCloud, Obby, Goguma, Palaver, Limnoria, j2i, Matrix2051

### 使用例

```
+draft/unreact=<reaction>
```

```
S: @msgid=123 :nick!user@host PRIVMSG #channel :Hello!
C: @+reply=123;+draft/react=lol TAGMSG #channel
S: @msgid=456;+reply=123;+draft/react=lol :nick2!user2@host2 TAGMSG #channel
```

```
C: @+reply=123;+draft/react=:) TAGMSG #channel
```

### 関連項目

- @+draft/react タグ（メッセージタグ）
- @+draft/unreact タグ（メッセージタグ）

---

## reply client tag
<!-- slug: ext-client-tags-reply -->
**分類:** IRCv3 拡張仕様
**仕様URL:** https://ircv3.net/specs/client-tags/reply
**出典:** IRCv3: reply client tag https://ircv3.net/specs/client-tags/reply

### 書式

```
+reply=<msgid>
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

Copyright © 2016 James Wheare <james@irccloud.com>

Unlimited redistribution and modification of this document is allowed provided that the above copyright notice and this permission notice remains intact.
   

     
          Introduction 
     
This specification defines a client-only message tag to indicate replies to other messages
     
          Architecture 
     
     
### 
          Dependencies 
     

Clients wishing to use this tag MUST negotiate the `message-tags` capability with the server. Additionally, this tag relies on messages being sent with the `msgid` tag. Clients SHOULD negotiate the `echo-message` capability in order to receive message IDs for their own messages, and therefore understand any replies.
     
### 
          Format 
     

The reply tag is sent by a client with the client-only prefix `+` and its value references the server provided ID of another message:

     
          Client implementation considerations 
     
This section is non-normative

When displaying replies, take care with the chronology of messages. Clients might choose to display a reply message adjacent to its parent, to make a “thread” apparent. This might work well when the messages are close together in the message history, but could cause problems if there have been several intervening messages in the mean time. People following the conversation may not see a reply if it’s hoisted too far into the backlog.

In this situation, it might make more sense to leave the reply in place chronologically, but provide a way to jump to the original message instead.
     
          Examples 
     
In this example, a `PRIVMSG` is sent to a channel with an ID provided by the server. A client sends a reply to this message and the server sends an echo-message back to the client.

Software supporting +reply: bIRC, catgirl, Halloy, IRCafe, Mango, ZoiteChat, IRCCloud, Obby, Goguma, Limnoria, j2i

### 使用例

```
S: @msgid=123 :nick!user@host PRIVMSG #channel :Hello!
C: @+reply=123 PRIVMSG #channel :Hello to you!
S: @msgid=456;+reply=123 :nick2!user2@host2 PRIVMSG #channel :Hello to you!
```

### 関連項目

- @+reply タグ（メッセージタグ）

---

## typing client tag
<!-- slug: ext-client-tags-typing -->
**分類:** IRCv3 拡張仕様
**仕様URL:** https://ircv3.net/specs/client-tags/typing
**出典:** IRCv3: typing client tag https://ircv3.net/specs/client-tags/typing

### 書式

```
Client: @+typing=active :nick!ident@host TAGMSG target
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

Copyright © 2017 MuffinMedic

Copyright © 2020 James Wheare <james@irccloud.com>

Unlimited redistribution and modification of this document is allowed provided that the above copyright notice and this permission notice remains intact.
   

     
          Introduction 
     
This specification defines a client-only message tag to indicate the current typing status of users in channels and private messages.
     
          Motivation 
     
This tag provides a means of communicating further context to a conversation. Knowing that someone is typing can allow users to hold off on sending messages that simply ask for feedback or check that someone has seen their message. Conversations can have an increased sense of immediacy when participants are aware that others are in the process of replying.
     
          Architecture 
     
For the purpose of this specification, a message is defined as a `PRIVMSG`, `NOTICE`, `TAGMSG`, or `batch` end.
     
### 
          Dependencies 
     

Clients wishing to use this tag MUST negotiate the `message-tags` capability with the server.
     
### 
          Format 
     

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

     
          Privacy Considerations 
     
This section is non-normative.

Typing status indicators introduce additional privacy concerns for users who may not wish to inform others of when they are creating or replying to a message. Clients are recommended to provide appropriate privacy controls when enabling this feature. Standard implementation guidelines on message tag moderation considerations also apply to servers.
     
          Client implementation considerations 
     
This section is non-normative.

To prevent unnecessary distraction, clients might choose to not display typing notifications for their own nickname, while still sending them to others.
     
          Examples 
     
This section is non-normative.

Client begins typing

Client begins typing and then stops entering new text without clearing the text-input field

Client begins typing then clears the text-input field without sending the message

Software supporting +typing: bIRC, Halloy, IRCafe, Mango, mIRC, senpai, WeeChat, ZoiteChat, IRCCloud, Kiwi IRC, PIRC.pl web client, Obby, jWebIRC, Goguma, BitBot, Eggdrop, Biboumi, j2i

### 使用例

```
Client: @+typing=paused :nick!ident@host TAGMSG target
```

```
Client: @+typing=done :nick!ident@host TAGMSG target
```

### 関連項目

- @+typing タグ（メッセージタグ）

---

## tls Extension
<!-- slug: ext-deprecated-tls -->
**分類:** IRCv3 拡張仕様
**仕様URL:** https://ircv3.net/specs/deprecated/tls
**出典:** IRCv3: tls Extension https://ircv3.net/specs/deprecated/tls

### 書式

```
:server 670 <nick> :STARTTLS successful, proceed with TLS handshake
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

Copyright © 2012 William Pitcock <nenolod@dereferenced.org>

Copyright © 2014 Attila Molnar <attilamolnar@hush.com>

Unlimited redistribution and modification of this document is allowed provided that the above copyright notice and this permission notice remains intact.

This specification has been deprecated. We do not recommend implementing this specification or the features described here.
   

     
          Description 
     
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
     
          Recommendations 
     
If the user has not configured the connection to be explicitly plaintext
and the client sees the server advertising the `tls` capability, the
client should ask the user whether they want to use TLS for all future
connections (or until disabled manually). If the user agrees, all future
connections to the server must use TLS via STARTTLS. If TLS cannot be
negotiated, it is a hard error and the client must abort the connection.
This is to make sure that the connection cannot be downgraded to plaintext
by a man-in-the-middle once it has been established that TLS support is
available.

It should be assumed that once a server has advertised TLS support it is not
going to stop supporting it. This is similar to how SSL-only ports are not
expected to go away.
     
          Numerics used by this extension 
     
`670` aka `RPL_STARTTLS` to indicate that the client may begin the TLS handshake.

`691` aka `ERR_STARTTLS` to indicate that a server-side error has occurred.

*(The final “text” parameter is not to be machine-parsed, as it tends to vary
between implementations and translations.)*
     
          Errata 
     

 
- This extension has been deprecated in favour of encouraging IRC networks to use implicit TLS and deploy Strict Transport Security instead. This is in alignment with the recommendations given in RFC 8314.

### 使用例

```
:server 691 <nick> :STARTTLS failed (Wrong moon phase)
```

### 関連項目

- STARTTLS コマンド（コマンド）
- CAP: tls（CAP 能力）

---

## Account Extended Ban
<!-- slug: ext-extensions-account-extban -->
**分類:** IRCv3 拡張仕様
**仕様URL:** https://ircv3.net/specs/extensions/account-extban
**出典:** IRCv3: Account Extended Ban https://ircv3.net/specs/extensions/account-extban

### 書式

```
S: :irc.ircv3.net 005 alice EXTBAN=$,ARar ACCOUNTEXTBAN=R :are supported by this server
...
S: @account=bob :bob_!~bob1@example.org PRIVMSG #chat :I am bad
C: MODE #chat +b $R:bob
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

Copyright © 2021-2022 June McEnroe <june@causal.agency>

Unlimited redistribution and modification of this document is allowed provided that the above copyright notice and this permission notice remains intact.
   

     
          Introduction 
     
The account-notify, account-tag and extended-join specifications allow clients to much more easily know the account names of logged in users.
The EXTBAN ISUPPORT token indicates the types of extended ban masks that the server supports, but not their meanings.
This specification allows clients to construct ban masks for accounts by indicating which extended ban type matches account names.
     
          The `ACCOUNTEXTBAN` ISUPPORT token 
     
Servers publishing the `ACCOUNTEXTBAN` ISUPPORT token allow clients to construct ban masks matching account names.
Servers publishing the `ACCOUNTEXTBAN` token MUST also publish the `EXTBAN` token.
The value of the `ACCOUNTEXTBAN` token is a comma-separated list of names for the extended ban type which matches account names.
Servers MUST support matching exact account names.
Servers MAY support matching account masks and other server-specific extensions.
     
          Examples 
     
Example with the account-tag capability enabled:

Example with long extban names:

Software supporting account-extban: briskd, InspIRCd, Solanum, UnrealIRCd, bIRC, soju (as Server), soju (as Client), Eggdrop, Limnoria

### 使用例

```
S: :irc.ircv3.net 005 alice EXTBAN=~,a ACCOUNTEXTBAN=a,account :are supported by this server
...
C: MODE #chat +b ~account:bob
```

### 関連項目

- EXTBAN パラメータ（ISUPPORT パラメータ）
- Feature Advertisement（機能広告）（基盤・書式・接続登録）
- ACCOUNTEXTBAN パラメータ（ISUPPORT パラメータ）

---

## account-notify Extension
<!-- slug: ext-extensions-account-notify -->
**分類:** IRCv3 拡張仕様
**仕様URL:** https://ircv3.net/specs/extensions/account-notify
**出典:** IRCv3: account-notify Extension https://ircv3.net/specs/extensions/account-notify

### 書式

```
:nick!user@host ACCOUNT accountname
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

Copyright © 2010 William Pitcock <nenolod@dereferenced.org>

Unlimited redistribution and modification of this document is allowed provided that the above copyright notice and this permission notice remains intact.
   

     
          Description 
     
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
 

     
          Errata 
     
A previous version of this specification advised making a WHO request following a netsplit.
This advice was deemed unnecessary and was removed. See
issue #146 for more information, including
rationale for this clarification.

A previous version of this specification didn’t make it clear that account-notify messages are sent for
a client’s own account name changes.

Software supporting account-notify: briskd, Ergo, ircd-hybrid, InspIRCd, ircu2, juno, Nefarious IRCu, Solanum, UnrealIRCd, AdiIRC, bIRC, glirc, Halloy, IRCafe, Irssi, Konversation, KVIrc, Mango, mIRC, Quassel, Swirc, WeeChat, ZoiteChat, gamja, IRCCloud, Kiwi IRC, The Lounge, PIRC.pl web client, Obby, jWebIRC, CoreIRC, Quasseldroid, KiwiBNC (as Server), KiwiBNC (as Client), pounce (as Server), pounce (as Client), soju (as Server), soju (as Client), ZNC (as Server), ZNC (as Client), BitBot, Eggdrop, Limnoria, Sopel (ex Willie), ChatSharp, Communi, girc, irc-framework, ircrobots, Kitteh IRC Client Library, pydle, Rust irc, Warren, PyLink (clientbot mode)

### 使用例

```
:nick!user@host ACCOUNT *
```

### 関連項目

- ACCOUNT コマンド（コマンド）
- CAP: account-notify（CAP 能力）

---

## account-registration Extension
<!-- slug: ext-extensions-account-registration -->
**分類:** IRCv3 拡張仕様
**仕様URL:** https://ircv3.net/specs/extensions/account-registration
**出典:** IRCv3: account-registration Extension https://ircv3.net/specs/extensions/account-registration

### 書式

```
REGISTER {<account> | "*"} {<email> | "*"} <password>
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

Copyright © 2020 Ed Kellett <e@kellett.im>

Copyright © 2021 Val Lorentz <progval+ircv3@progval.net>

Copyright © 2026 Sadie Powell <sadie@sadiepowell.dev>

Unlimited redistribution and modification of this document is allowed provided that the above copyright notice and this permission notice remains intact.

This specification is a work-in-progress and may have major incompatible changes without warning.

This specification may change at any time and we do not recommend implementing it in a production environment.
   

     
          Notes for implementing work-in-progress version 
     
This is a work-in-progress specification.

Software implementing this work-in-progress specification MUST NOT use
the unprefixed `account-registration` capability name.
Instead, implementations SHOULD use the `draft/account-registration`
capability name to be interoperable with other software implementing
a compatible work-in-progress version.

The final version of the specification will use an unprefixed capability name.
     
          Motivation 
     
A standard method of registering a user account has historically been missing
from IRC. Instead various methods such as sending messages to services bots
(e.g. NickServ) have been employed.

This specification aims to provide a standard baseline for account
registration that allows client developers to build more reliable and
integrated user experiences around account registration.

It does not aim to cover all registration-related use cases that may currently
be in use by server implementations to varying degrees. However, future
extensions to the specification might be proposed given a broad enough
consensus.
     
          Architecture 
     
     
### 
          Dependencies 
     

This specification uses standard replies framework.
     
### 
          Capability 
     

This specification adds the `draft/account-registration` capability, whose
presence signifies that the server supports account registration.

The client MUST enable the `draft/account-registration` capability before using
the `REGISTER` and `VERIFY` commands defined by this specification.

The capability MAY be advertised by servers with an OPTIONAL value:
a comma (`,`) (0x2C) separated list of tokens. Each token consists of a key
with an optional value attached. If there is a value attached, the value
is separated from the key by an equals sign (`=`) (0x3D).
That is, `<key>[=<value>][,<key2>[=<value2>][,<keyN>[=<valueN>]]]`.
Keys specified in this document MUST only occur at most once.

Clients MUST ignore every token with a key that they don’t understand,
and MUST ignore any value in these tokens.

The only defined capability keys so far are:

 
- 
   `before-connect` - if present, indicates the server supports early
registration, so it MUST NOT use
`FAIL REGISTER COMPLETE_CONNECTION_REQUIRED`
 
 
- 
   `custom-account-name` - if present, the account name can be different
from the user’s current nickname
 
 
- 
   `email-required` - if present, registrations require a valid email address
to process
 
 
- 
   `max-password-length=<num>` - if present, passwords are restricted to a
  maximum length of `<num>` bytes. `<num>` MUST be a non-zero positive integer.
 
 
- 
   `min-password-length=<num>` - if present, passwords are restricted to a
  minimum length of `<num>` bytes. `<num>` MUST be a non-zero positive integer.
 

     
### 
          ISUPPORT token 
     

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
     
### 
          Commands 
     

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
     
### 
          Responses 
     

Sent by the server when the `REGISTER` or `VERIFY` fully succeeded, and no
further action is needed.
Afterward, the client is assumed to be authenticated to the `<account>`
as if it used SASL.

Sent by the server as a response to `REGISTER` when further action is required
to complete registration of the `<account>`, as explain in the human-readable
`<message>`.

Sent by the server as a response to `REGISTER` when the client tried to register
while using a nick that is not available as a new account’s name
because someone already registered it.

The server MUST NOT send this response before the client sent a `NICK` command.

The client MAY try registering again later.
Clients should not automatically retry immediately without changing
their nickname or waiting.

Sent by the server to indicate that the desired account name is invalid or
otherwise restricted/disallowed. The message should tell the user how or why
the desired name has been rejected.

Sent by the server to indicate that the desired account name does not match
the user’s current nick, when it must match.

Sent by the server if the client sends `REGISTER` before sending a NICK command.
This is only possible in setups that advertise the `before-connect` key.

Sent by the server if the client is already authenticated.

Sent by the server if the password is considered too weak.

The client MAY try registering again.

Sent by the server if the password is invalid for any reason other than
weakness.

The client MAY try registering again.

Sent by the server if it cannot send emails to the provided address.

Sent by the server if the email address is valid, but not available for
account registration.

Sent by the server if the client sent a `REGISTER` command before connection
registration.
The server MUST NOT sent these replies if it advertizes the `before-connect`
key of the `draft/account-registration` capability.

Sent by the server if the `<code>` in the `VERIFY` command is invalid
or expired.

Sent by the server if the `REGISTER`/`VERIFY` commands are temporarily
unavailable.

Sent by the server in response to the end of connection registration (e.g.
to `USER`, `NICK`, or `CAP END`) if connection registration cannot proceed
unless the user logs into an account with SASL.
     
          Examples 
     
     
### 
          While connected 
     

A client with nick `tester` requests registration of an account named `test`:

The client then inputs the code sent by the server:

     
### 
          `before-connect` 
     

A client connects and asks to register an account named after its current nick:

The client then inputs the code sent by the server, and the server
immediately authenticates it:

The client can then proceed with the connection:

     
### 
          With no email or verification 
     

     
### 
          With `email-required`, but not verified 
     

     
          Client considerations 
     
This section is non-normative.

Passwords are opaque byte strings. It is recommended for them to be valid UTF-8;
or authentication may be impossible later (eg. with SASL PLAIN).
Servers may also choose to reject any non-UTF-8 password with `UNACCEPTABLE_PASSWORD`.

As passwords may need to be sent in non-`authenticate` messages,
like a `PRIVMSG` to NickServ), which are limited in length, clients may want to
prevent or discourage users from setting passwords so long they may not fit
in these messages. 300 bytes should be a safe reasonable limit.
     
          Server considerations 
     
This section is non-normative.

Server implementations should be careful not to accidentally send `INVALID_EMAIL`
as a response to a valid address.

As passwords may need to be sent in non-`authenticate` messages,
like a `PRIVMSG` to NickServ), which are limited in length, servers may want to
prevent or discourage users from setting passwords so long they may not fit
in these messages. 300 bytes should be a safe reasonable limit.

Servers should ensure that if they allow REGISTER before connection registration,
this functionality cannot be used to bypass any authentication restrictions
defined in the server configuration, e.g. requirements that clients send
a server password with PASS.

Software supporting draft/account-registration: briskd, Ergo, bIRC, gamja, Tubes, Obby, Limnoria, Matrix2051

### 使用例

```
VERIFY {<account> | "*"} <code>
```

```
REGISTER SUCCESS <account> <message>
VERIFY SUCCESS <account> <message>
```

```
REGISTER VERIFICATION_REQUIRED <account> <message>
```

### 関連項目

- REGISTER コマンド（コマンド）
- VERIFY コマンド（コマンド）
- draft/ACCOUNTREQUIRED パラメータ（ISUPPORT パラメータ）
- CAP: draft/account-registration（CAP 能力）

---

## account-tag Extension
<!-- slug: ext-extensions-account-tag -->
**分類:** IRCv3 拡張仕様
**仕様URL:** https://ircv3.net/specs/extensions/account-tag
**出典:** IRCv3: account-tag Extension https://ircv3.net/specs/extensions/account-tag

### 書式

```
<-- :user PRIVMSG #atheme :Hello everyone.
<-- :user ACCOUNT hax0r
<-- @account=hax0r :user PRIVMSG #atheme :Now I'm logged in.
<-- @account=hax0r :user ACCOUNT bob
<-- @account=bob :user PRIVMSG #atheme :I switched accounts.
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

Copyright © 2013-2015 Mantas Mikulėnas <grawity@gmail.com>

Unlimited redistribution and modification of this document is allowed provided that the above copyright notice and this permission notice remains intact.
   

     
          Description 
     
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

     
          Relationship to other extensions 
     
Rationale: This extension was proposed because `identify-msg` does not always
provide enough information (e.g. the user may be logged into a different
account); `extended-join` and `account-notify` do not work with private
messages (unless both participants share at least one channel) or with messages
sent from outside users to a `-n` channel; and `metadata` makes the client
actively request someone’s account name (i.e. another client may send a private
message and quickly switch accounts before the local client even has a chance
to send a metadata query).

This extension supersedes `identify-msg`. This extension does not deprecate
`extended-join`, as the latter also extends JOIN to send more information than
just the account name. Similarly, this extension does not deprecate
`account-notify`, as the latter provides real-time notifications while this
extension does not.
     
          Errata 
     

 
- Earlier version of this specification said that account tags MUST be added to numerics that were directly caused by a specific user. This was relaxed to SHOULD after it was found to be widely not implemented and a problem for existing implementations to implement.

   Software supporting account-tag: briskd, Codename IRCat, Ergo, IRCCloud Teams, InspIRCd, juno, Solanum, UnrealIRCd, AdiIRC, bIRC, glirc, IRCafe, Mango, mIRC, Quassel, Swirc, WeeChat, ZoiteChat, IRCCloud, Kiwi IRC, The Lounge, PIRC.pl web client, Obby, CoreIRC, Palaver, Quasseldroid, IRCCloud (as Server), KiwiBNC (as Server), KiwiBNC (as Client), pounce (as Server), pounce (as Client), soju (as Server), soju (as Client), ZNC (as Server), ZNC (as Client), BitBot, Eggdrop, Limnoria, Sopel (ex Willie), Communi, girc, irc-framework, ircrobots, Kitteh IRC Client Library, pydle, Rust irc, Warren, Matrix2051, PyLink (clientbot mode)

### 使用例

原典に記述例はありません。

### 関連項目

- CAP: account-tag（CAP 能力）
- @account タグ（メッセージタグ）

---

## away-notify Extension
<!-- slug: ext-extensions-away-notify -->
**分類:** IRCv3 拡張仕様
**仕様URL:** https://ircv3.net/specs/extensions/away-notify
**出典:** IRCv3: away-notify Extension https://ircv3.net/specs/extensions/away-notify

### 書式

```
:nick!user@host AWAY [:message]
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

Copyright © 2012 Keith Buck <mr_flea@esper.net>

Unlimited redistribution and modification of this document is allowed provided that the above copyright notice and this permission notice remains intact.
   

     
          Description 
     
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

When this capability is enabled, clients will be sent an AWAY message
when a user sharing a channel with them sets, changes or removes their away
state, as well as when a user joins and has an away message set.
(Note that AWAY will not be sent for joining users with no away
message set.)

Clients SHOULD NOT be sent AWAY messages to notify them of their own away
status (as they can rely on `RPL_NOWAWAY` and `RPL_UNAWAY`).

The format of the AWAY message is as follows:

If the message is present, the user (specified by the nick!user@host
mask) is going away.  If the message is not present, the user is
removing their away message/state.

To fully track the away state of users, clients should:

1) Enable the away-notify capability at negotiation time.

2) Execute WHO when joining a channel to capture the current away
   state of all users in that channel.

3) Update state appropriately upon receiving an AWAY message.
     
          Erratum 
     
The previous version of this specification did not explicitly say
users should not get notifications of their own away status with AWAY.
This was clarified in 2023

Software supporting away-notify: briskd, Ergo, IRCCloud Teams, ircd-hybrid, InspIRCd, ircu2, juno, Nefarious IRCu, Planio Team Chat, Solanum, UnrealIRCd, AdiIRC, bIRC, glirc, Halloy, IRCafe, Irssi, Konversation, KVIrc, Mango, mIRC, Quassel, senpai, Swirc, Textual, WeeChat, xC, ZoiteChat, gamja, IRCCloud, Kiwi IRC, The Lounge, PIRC.pl web client, Obby, jWebIRC, CoreIRC, Goguma, Quasseldroid, IRCCloud (as Server), KiwiBNC (as Server), KiwiBNC (as Client), pounce (as Server), pounce (as Client), soju (as Server), soju (as Client), ZNC (as Server), ZNC (as Client), BitBot, Eggdrop, Limnoria, Sopel (ex Willie), Communi, girc, irc-framework, ircrobots, Kitteh IRC Client Library, pydle, Rust irc, Warren, BitlBee, j2i, PyLink (clientbot mode)

### 使用例

原典に記述例はありません。

### 関連項目

- CAP: away-notify（CAP 能力）

---

## batch Extension
<!-- slug: ext-extensions-batch -->
**分類:** IRCv3 拡張仕様
**仕様URL:** https://ircv3.net/specs/extensions/batch
**出典:** IRCv3: batch Extension https://ircv3.net/specs/extensions/batch

### 書式

```
BATCH +reference-tag type [<parameter 1> [<parameter 2> ... [<parameter n>]]]
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

Copyright © 2012 William Pitcock <nenolod@dereferenced.org>

Copyright © 2014 Kythyria Tieran <kythyria@berigora.net>

Copyright © 2014 Alexey Sokolov <alexey-irc@asokolov.org>

Unlimited redistribution and modification of this document is allowed provided that the above copyright notice and this permission notice remains intact.
   

     
          Introduction 
     
This extension describes a capability which causes a new verb to be sent to
clients when the IRC server wishes to designate that a series of events are
related to each other.

Use-cases include visual suppression of netsplits and netjoins.

This client capability MUST be named `batch`.
     
          The `BATCH` verb 
     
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
     
          Specifications for batch types 
     
Batch types are specified by IRCv3 extensions, vendor-specific types MUST be
prefixed the same way as how vendor-specific capabilities are prefixed.
See capability negotiation for the
exact details.

The full batch type name MUST be treated as an opaque identifier.

While batch types are similar to capabilities in this aspect, unlike
capabilities, batch types are not advertised by servers nor explicitly
requested by clients.

Client MAY use the type to change how the messages are presented to the user,
e.g. by collapsing them into one message.
Client MAY ignore the type and process messages one by one.
For example, that happens if the type is unknown to the client.

To submit a new batch type please follow the extension submission procedure
found here.

 
- `netsplit` and `netjoin`
 
- `chathistory`

     
          Examples 
     
     
### 
          A simple batch 
     

     
### 
          Interleaving batches 
     

Client may show the messages on the channel in order 1,2,3,4,5, or in order 1,4,2,3,5, among others.
     
### 
          Nested batch 
     

Notice that PRIVMSG line will be processed when batch `outer` ends,
because end of batch `inner` is tagged by batch `outer`.
The order in which these two batches start doesn’t matter.
     
          Errata 
     
Previous versions of this spec did not specify that the full batch type name MUST be parsed as
an opaque identifier. This was added to improve client resiliency.

Software supporting batch: briskd, Ergo, IRCCloud Teams, InspIRCd, juno, Solanum, UnrealIRCd, AdiIRC, bIRC, glirc, Halloy, IRCafe, Mango, mIRC, senpai, Swirc, Textual, WeeChat, gamja, IRCCloud, Kiwi IRC, The Lounge, Tubes, PIRC.pl web client, Obby, jWebIRC, CoreIRC, Goguma, Palaver, IRCCloud (as Server), KiwiBNC (as Server), KiwiBNC (as Client), pounce (as Server), pounce (as Client), soju (as Server), soju (as Client), ZNC (as Server), BitBot, Limnoria, Communi, girc, irc-framework, Kitteh IRC Client Library, Rust irc, Biboumi, j2i, Matrix2051

### 使用例

```
BATCH -reference-tag
```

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

- BATCH コマンド（コマンド）
- CAP: batch（CAP 能力）
- @batch タグ（メッセージタグ）

---

## Bot Mode
<!-- slug: ext-extensions-bot-mode -->
**分類:** IRCv3 拡張仕様
**仕様URL:** https://ircv3.net/specs/extensions/bot-mode
**出典:** IRCv3: Bot Mode https://ircv3.net/specs/extensions/bot-mode

### 書式

```
:<server> 335 <nick> <target> :<message>
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

Copyright © 2021 Daniel Oaks <daniel@danieloaks.net>

Unlimited redistribution and modification of this document is allowed provided that the above copyright notice and this permission notice remains intact.
   

     
          Introduction 
     
This specification defines a standardised mechanism to allow clients to mark themselves as bots.
     
          Motivation 
     
This functionality was previously implemented by several IRC servers in independent ways using fixed mode letters and conflicting WHOIS numerics. This specification seeks to standardise the functionality, adding a message tag for increased visibility of bot status and an ISUPPORT token to allow for more flexible implementations.
     
          The `BOT` ISUPPORT token 
     
Servers publishing the `BOT` ISUPPORT token let clients mark themselves as bots by setting a user mode. The value of the `BOT` token is the mode character which is used to enable bot mode and is also the flag used in `WHO` responses of bots (e.g. `BOT=B` or `BOT=b`).

When a client is marked as a bot, they are given a special numeric as part of their `WHOIS` response, it is indicated in their `WHO` flags, and servers may include the `bot` tag on that client’s outgoing messages.
     
          The `RPL_WHOISBOT` `(335)` numeric 
     

This numeric is returned as part of a bot’s `WHOIS` reply.

Like other WHOIS reply numerics, `<nick>` is the nick of the sender, `<target>` the nick of the client being whoised (the bot), and `<message>` is arbitrary human-readable text.
     
          The `WHO` bot flag 
     
When a `RPL_WHOREPLY` `(352)` numeric is returned for a bot, the character used as the value of the ISUPPORT `BOT` token is returned in the flags (alongside `H|G`).
     
          The `bot` tag 
     
The `bot` tag indicates that the given user is a bot. This tag SHOULD be added by the server to all commands sent by a bot (e.g. `PRIVMSG`, `JOIN`, `MODE`, `NOTICE`, and all others). The tag SHOULD also be added by the ircd to all numerics directly caused by the bot. This tag MUST only be sent to users who have requested the `message-tags` capability. Servers MUST NOT send this tag with a value, and clients MUST ignore any value if it exists.
     
          Examples 
     
The conventional `BOT` ISUPPORT value is `"B"`, but this example uses `"b"` to demonstrate where the value’s used:

Example of some future value being sent, which the receiving client will ignore and process as a bare `@bot` tag:

Software supporting Bot Mode: briskd, Ergo, InspIRCd, Solanum, UnrealIRCd, AdiIRC, bIRC, Halloy, Mango, mIRC, WeeChat, IRCCloud, Tubes, Obby, Goguma, soju (as Client), Eggdrop, Limnoria, Sopel (ex Willie), Kitteh IRC Client Library, j2i

### 使用例

```
Bot:    NICK robodan
Bot:    USER u * * :Hi, I'm a bot!
Server: :irc.ircv3.net 001 robodan :Welcome to the IRCv3 IRC Network robodan
Server: [ ... ]
Server: :irc.ircv3.net 005 robodan BOT=b CASEMAPPING=ascii CHANNELLEN=64 CHANTYPES=# ELIST=U EXCEPTS EXTBAN=,m :are supported by this server
Server: [ ... ]
Bot:    MODE robodan +b
Server: :robodan!~u@203.0.113.22 MODE robodan +b
Bot:    WHOIS robodan
Server: :irc.ircv3.net 311 robodan robodan ~u 203.0.113.22 * :Hi, I'm a bot!
Server: :irc.ircv3.net 338 robodan robodan ~u@203.0.113.22 203.0.113.22 :Actual user@host, Actual IP
Server: :irc.ircv3.net 379 robodan robodan :is using modes +bi
Server: :irc.ircv3.net 335 robodan robodan :is a Bot on IRCv3
Server: :irc.ircv3.net 317 robodan robodan 24 1614290357 :seconds idle, signon time
Server: :irc.ircv3.net 318 robodan robodan :End of /WHOIS list
Bot:    WHO robodan
Server: :irc.ircv3.net 352 robodan * ~u 203.0.113.22 irc.ircv3.net robodan Hb :0 Hi, I'm a bot!
Server: :irc.ircv3.net 315 robodan robodan!*@* :End of WHO list


Alice:  whois robodan
Server: :irc.ircv3.net 311 alice robodan ~u 203.0.113.22 * :Hi, I'm a bot!
Server: :irc.ircv3.net 319 alice robodan :#chat
Server: :irc.ircv3.net 335 alice robodan :is a Bot on IRCv3
Server: :irc.ircv3.net 317 alice robodan 258 1614290467 :seconds idle, signon time
Server: :irc.ircv3.net 318 alice robodan :End of /WHOIS list
Alice:  who #chat
Server: :irc.ircv3.net 352 alice #chat ~u 198.51.100.103 irc.ircv3.net alice H :0 I'm a human!
Server: :irc.ircv3.net 352 alice #chat ~u 203.0.113.22 irc.ircv3.net robodan Hb :0 Hi, I'm a bot!
Server: :irc.ircv3.net 315 alice #chat :End of WHO list
[ ... ]
Server: @bot :robodan!~u@203.0.113.22 PRIVMSG #chat :Hello! Try typing .help to see my commands!
```

```
Server: @bot=someFutureValueHere=2343 :robodan!~u@203.0.113.22 PRIVMSG #chat :Hello! Try typing .help to see my commands!
```

### 関連項目

- Feature Advertisement（機能広告）（基盤・書式・接続登録）
- RPL_WHOISBOT (335)（numeric 応答）
- BOT パラメータ（ISUPPORT パラメータ）
- @bot タグ（メッセージタグ）

---

## Client Capability Negotiation
<!-- slug: ext-extensions-capability-negotiation -->
**分類:** IRCv3 拡張仕様
**仕様URL:** https://ircv3.net/specs/extensions/capability-negotiation
**出典:** IRCv3: Client Capability Negotiation https://ircv3.net/specs/extensions/capability-negotiation

### 書式

```
Client: CAP LS 302
Client: NICK dan
Client: USER d * 0 :This is a really good name
Server: CAP * LS :multi-prefix sasl
Client: CAP REQ :multi-prefix
Server: CAP * ACK multi-prefix
Client: CAP END
Server: 001 dan :Welcome to the Internet Relay Network dan
...
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

Copyright © 2004-2012 Kevin L. Mitchell <klmitch@mit.edu>

Copyright © 2004-2012 Perry Lorier <isomer@undernet.org>

Copyright © 2004-2012 Lee Hardy <lee@leeh.co.uk>

Copyright © 2009-2012 William Pitcock <nenolod@dereferenced.org>

Copyright © 2014 Attila Molnar <attilamolnar@hush.com>

Copyright © 2017-2019 Daniel Oakley <daniel@danieloaks.net>

Copyright © 2017-2019 James Wheare <james@irccloud.com>

Unlimited redistribution and modification of this document is allowed provided that the above copyright notice and this permission notice remains intact.
   

     
          What Client Capability Negotiation attempts to solve 
     
Client Capability Negotiation allows IRC clients and servers to negotiate new features
in a backwards-compatible way – even features that change how the protocol works in deep
and extensive ways. Capability negotiation avoids the issues of breaking compatibility
with clients/servers not supporting new features by allowing clients and servers to
enable the features they both understand.

Capability Negotiation means that client and server authors can develop new extensions to
the protocol, and software can use (or not use them) as they wish. It allows older
clients to connect to servers supporting new features and vice-versa.
     
          Connection Registration 
     
Upon connecting to the IRC server, clients need a way to negotiate capabilities (protocol
extensions) with the server. Negotiation is done with the `CAP` command, using the
subcommands below to list and request capabilities.

Upon connecting to the server, the client attempts to start the capability negotiation
process, as well as sending the standard `NICK`/`USER` commands (to complete registration
if the server doesn’t support capability negotiation).

Upon connecting to the IRC server, clients SHOULD send one of the following messages:

 
- `CAP LS [version]` to discover the available capabilities on the server.
 
- `CAP REQ` to blindly request a particular set of capabilities.

Following this, the client MUST send the standard `NICK` and `USER` IRC commands.

Upon receiving either a `CAP LS` or `CAP REQ` command during connection registration, the
server MUST not complete registration until the client sends a `CAP END` command to
indicate that capability negotiation has ended. This allows clients to request their
desired capabilities before completing registration.

Once capability negotiation has completed with a client-sent `CAP END` command, registration
continues as normal.

With the above registration process, clients will either receive a `CAP` message indicating
that registration is paused while capability negotiation happens, or registration will
complete immediately, indicating that the server doesn’t support capability negotiation.

Example with capability negotiation:

Example with capability negotiation, but where the client recognises no advertised caps:

Example of capability negotiation without a prior `LS`:

Example where the server doesn’t support capability negotiation:

Example where the client doesn’t support capability negotiation:

     
          The CAP command 
     
The client capability negotiation extension is implemented by the addition of one command
with several subcommands.  The command added is named `CAP`.  `CAP` takes a single
required subcommand, optionally followed by a single parameter. Each subcommand defines any
further parameters.

The format of a client-sent `CAP` message is:

The format of a server-sent `CAP` message is:

The subcommands for `CAP` are: `LS`, `LIST`, `REQ`, `ACK`, `NAK`, `NEW`, `DEL`, and `END`.

Here is a handy table of the available `CAP` subcommands and which side sends them:

   
     Subcommand | 
     Client sent | 
     Server sent (triggered by) | 
   

 
 
   
     `LS` | 
     * | 
     * (`LS`) | 
   

   
     `LIST` | 
     * | 
     * (`LIST`) | 
   

   
     `REQ` | 
     * | 
       | 
   

   
     `ACK` | 
       | 
     * (`REQ`) | 
   

   
     `NAK` | 
       | 
     * (`REQ`) | 
   

   
     `END` | 
     * | 
       | 
   

   
     `NEW` (302) | 
       | 
     * | 
   

   
     `DEL` (302) | 
       | 
     * | 
   

 

Some subcommands may include a space-separated list of capabilities as their final parameter.
The list of capabilities MUST be parsed and processed from left to right and capabilities
SHOULD only be sent once per command. If a capability with values is sent multiple times, the
last one received takes priority. Clients MUST ignore any trailing whitespace.

If a client sends a subcommand which is not in the list above or otherwise issues an
invalid command, then numeric `410` (`ERR_INVALIDCAPCMD`) should be sent.  The first parameter
after the client identifier (usually nickname) should be the commandname; the second parameter
should be a human-readable description of the error.

Replies from the server must contain the client identifier name or asterisk if one is not yet
available.

Example with nick `jw`:

Example before nick is set (e.g. during registration):

The server MUST accept the `CAP` command at any time, including after registration.
     
### 
          The CAP LS subcommand 
     

The LS subcommand is used to list the capabilities supported by the server.  The client
should send an LS subcommand with no other arguments to solicit a list of all capabilities.

The format of a client-sent `CAP LS` message is:

The format of a server-sent `CAP LS` message is:

The format of a server-sent `CAP LS` message, with `CAP LS 302` is:

If a server receives an `LS` subcommand while client registration is in progress, it MUST
suspend registration until an `END` subcommand is received from the client.

When sent by the server, the last parameter is a space-separated list of capabilities
(possibly with values, depending on the CAP LS Version described below). If no
capabilities are available, an empty parameter MUST be sent.

Example with no available capabilities:

     
#### 
          CAP LS Version 
     

The LS subcommand has an additional argument which is the version number of the latest
capability negotiation protocol supported by the client. Newer versions of capability
negotiation allow newer features, as described below:

Clients that send `302` as the CAP LS version are presumed to support `CAP LS 302` features
for the future life of the connection. Clients that do not send any version number with
`CAP LS` are presumed to not support these extra features.

If a client has not indicated support for `CAP LS 302` features, the server MUST NOT send
these new features to the client.

When CAP version `302` is enabled, the client also implicitly indicates support for the
`cap-notify` capability listed below, and support for the relevant `NEW` and `DEL`
subcommands.

The CAP version number argument MUST be treated as a number by the server. If the client’s
CAP version is not supported by the server, the server MUST enable the features it does
support below the given version. For example, if a server supports `302` and `303`
features, and a client sends version `304`, the server would enable those `302` and `303`
features (just as it would do if a client sent the `303` version number). However, if the
server also supported a `306` feature, it would NOT enable this feature for the client.

If a client sends a higher CAP version at any time, the server MUST store the higher
version. If a client sends a lower CAP version (or omits the version number entirely),
servers SHOULD return a `CAP LS` reply consistent with the request’s version, but keep
storing the original (higher) version.

Example with a server supporting only `302` versioned features:

     
          CAP LS Version Features 
     
As an overview, these are the new features introduced with each `CAP LS` version:

   
     CAP | 
     Name | 
     Description | 
   

 
 
   
     `302` | 
     Capability values | 
     Additional data with each capability name when advertised in `CAP LS` and `CAP NEW`. | 
   

   
     `302` | 
     Multiline replies | 
     `CAP LS` and `CAP LIST` can be split across multiple lines, with a minor syntax change that allows clients to wait for the last message and process them together. | 
   

   
     `302` | 
     `cap-notify` | 
     This capability is enabled implicitly with `302`, and adds the `CAP NEW` and `CAP DEL` messages which let the client know about added and removed capabilities. | 
   

 

     
#### 
          Capability Values 
     

If the client supports CAP version `302`, the server MAY specify additional data for each
capability using the `<name>=<value>` format in `CAP LS` and `CAP NEW` replies, but MUST NOT specify additional data for any other CAP subcommands.

Each capability, if it supports a value, defines what this value means in its specification.
     
#### 
          Multiline replies to `CAP LS` and `CAP LIST` 
     

If the client supports CAP version `302`, the server MAY send multiple lines in response to `CAP LS` and `CAP LIST`. Clients that support CAP version `302` MUST handle the continuation format described as follows:

If the reply contains multiple lines (due to IRC line length limitations), and the client
supports CAP version `302`, all but the last reply MUST have a parameter containing only
an asterisk (`*`) preceding the capability list. This lets clients know that more CAP
lines are incoming, so that it can delay capability negotiation until it has seen all
available server capabilities.

Example of a multiline `LS` reply to a client that supports CAP version `302`:

Example of a multiline `LIST` reply to a client that supports CAP version `302`:

     
### 
          The CAP LIST subcommand 
     

The LIST subcommand is used to list the capabilities enabled on the client’s connection.
The client should send a LIST subcommand with no other arguments to solicit a list of
enabled capabilities.

The format of a client-sent `CAP LIST` message is:

The format of a server-sent `CAP LIST` message is:

The format of a server-sent `CAP LIST` message, with `CAP LIST 302` is:

When sent by the server, the last parameter is a space-separated list of capabilities.
If no capabilities are enabled, an empty parameter must be sent.

Example with no enabled capabilities:

     
### 
          The CAP REQ subcommand 
     

The REQ subcommand is used to request a change in capabilities associated with the active
connection. The last parameter is a space-separated list of capabilities. Each capability
identifier may be prefixed with a dash (`-`) to designate that the capability should be
disabled.

The format of a `CAP REQ` message is:

If a client requests a capability which is already enabled, or tries to disable a capability
which is not enabled, the server MUST continue processing the REQ subcommand as though
handling this capability was successful.

The capability identifier set must be accepted as a whole, or rejected entirely.

Clients SHOULD ensure that their list of requested capabilities is not too long to be
replied to with a single ACK or NAK message. If a REQ’s final parameter gets sufficiently
large (approaching the 510 byte limit), clients SHOULD instead send multiple REQ subcommands.

If a server receives a REQ subcommand while client registration is in progress, it MUST
suspend registration until an END subcommand is received.

Example adding a capability:

Example removing a capability:

     
### 
          The CAP ACK subcommand 
     

The ACK subcommand is sent by the server to acknowledge a client-sent REQ, and let the client
know that their requested capabilities have been enabled.

The format of a `CAP ACK` message is:

The last parameter is a space-separated list of capabilities. Each capability name may be
prefixed with a dash (`-`), indicating that this capability has been disabled as requested.

If an ACK reply originating from the server is spread across multiple lines, a client MUST NOT
change capabilities until the last ACK of the set is received. Equally, a server MUST NOT
change the capabilities of the client until the last ACK of the set has been sent.
     
### 
          The CAP NAK subcommand 
     

The NAK subcommand designates that the requested capability change was rejected.  The server
MUST NOT make any change to any capabilities if it replies with a NAK subcommand.

The format of a `CAP NAK` message is:

The last parameter is a space-separated list of capabilities.
     
### 
          The CAP END subcommand 
     

The END subcommand signals to the server that capability negotiation is complete and requests
that the server continue with client registration. If the client is already registered, this
command MUST be ignored by the server.

The format of a `CAP END` message is:

     
### 
          The CAP NEW subcommand 
     

The NEW subcommand MUST ONLY be sent to clients that have negotiated CAP version `302` or
enabled the `cap-notify` capability.

The NEW subcommand signals that the server supports one or more new capabilities, and may be
sent at any time. Clients that support `CAP NEW` messages SHOULD respond with a `CAP REQ`
message if they wish to enable one or more of the newly-offered capabilities.

The NEW subcommand can also update the value of an existing capability.

The format of a `CAP NEW` message is:

As with `LS`, the last parameter is a space-separated list of new capabilities that are now
offered by the server. If the client supports CAP version `302`, the capabilities SHOULD be
listed with values, as in the `CAP LS` response.

Example with following `REQ`:

Example updating an existing capability:

     
### 
          The CAP DEL subcommand 
     

The DEL subcommand MUST ONLY be sent to clients that have negotiated CAP version `302` or
enabled the `cap-notify` capability.

The DEL subcommand signals that the server no longer supports one or more capabilities that
have been advertised. Upon receiving a `CAP DEL` message, the client MUST treat the listed
capabilities as cancelled and no longer available. Clients SHOULD NOT send `CAP REQ`
messages to cancel the capabilities in `CAP DEL`, as they have already been cancelled by
the server.

Servers MUST cancel any capability-specific behavior for a client after sending the
`CAP DEL` message to the client.

Clients MUST gracefully handle situations when the server removes support for any
capability.

The format of a `CAP DEL` message is:

The last parameter is a space-separated list of capabilities that are no longer available.
     
          `cap-notify` 
     
The `cap-notify` capability indicates support for the `NEW` and `DEL` messages listed above.
This capability MUST be implicitly enabled if the client requests `CAP LS` with a version
of 302 or newer (`CAP LS 302`), as described in the `CAP LS` section above.

Further, servers MUST NOT disable the `cap-notify` capability if the client requests
`CAP LS` with a version of 302 or newer.

When implicitly enabled via this mechanism, servers MAY list the `cap-notify` capability
in `CAP LS` and `CAP LIST` responses. Clients MAY also request the capability with
`CAP REQ`, and capable servers MUST accept and `CAP ACK` the request without side effects.
This lets clients blindly enable this capability, regardless of it being implicitly
enabled by the server.

Clients that do not support CAP version 302 MAY request the `cap-notify` capability
explicitly. Such clients MAY explicitly disable the capability, and servers MUST allow
these clients to do so. This to ease the adaptation of new features.

When enabled, the server MUST notify the client about all new capabilities and about
existing capabilities that are no longer available using the `NEW` and `DEL` subcommands
listed above.
     
          Rules for naming capabilities 
     
The full capability name MUST be treated as an opaque identifier.

Capability names are case-sensitive, and MUST NOT start with a hyphen (`-`). Typical
capability names SHOULD be lowercase, and use hyphens to separate words. For example:
`echo-message`, `extended-join`, `invite-notify`, `draft/labeled-response`,
`message-tags`.

There are different types of capability names, which are described below.
     
### 
          Vendor-Specific capabilities 
     

Names which contain a slash character (`/`) designate a vendor-specific capability namespace.

These names are prefixed by a valid DNS domain name.

For example: `znc.in/server-time`.

In cases where the prefix contains non-ASCII characters, punycode MUST be used,
e.g. `xn--e1afmkfd.org/foo`.

Vendor-Specific capabilities should be submitted to the IRCv3 working group for consideration.
     
### 
          Draft capabilities 
     

The `draft/` vendor namespace may be used when the working group is considering specifications.
However, vendor names should be preferred.

While capabilities are in draft status, they may need to be given a new identifier, to prevent
clients from negotiating incompatible versions. When updating a draft capability name, the
typical method is to add `-0.x` to the name, where `x` is a version number. For example:
`draft/foo` would become `draft/foo-0.2`, and so on.
     
### 
          Standardised capabilities 
     

Standardised capabilities have no vendor namespace, and are listed on the
IRCv3 Capability Registry. These capabilities
also have one or more documents in the set of IRCv3 specifications describing how they work.

The IRCv3 Working Group reserves the right to reuse names which have not been submitted to the
registry. If you do not wish to submit your capability then you MUST use a vendor-specific name
(see above).
     
          Errata 
     
Previous versions of this specification referred to a CAP CLEAR command, which has been removed
because it is not useful.  We do not recommend implementing or supporting CAP CLEAR.  See
issue #134 for more information, including
rationale for this clarification.

Previous versions of this spec did not include specific references to re-enabling or re-disabling a
capability in the CAP REQ subcommand section. This was clarified in later versions of the
specification.

Previous versions of this spec did not specify how to handle CAP LS when a server did not support
any capabilities.  This was clarified to match CAP LIST, requiring a reply with an empty parameter.

Previous versions of this spec did not specify that the full capability name MUST be treated as
an opaque identifier. This was added to better suit real-world usage and to improve client
resiliency.

Previous versions of this spec defined ‘capability modifiers’. These are not in use by software and
have been removed from this specification.

Previous versions of this spec did not specify when the `<name>=<value>` format could be used. This
was clarified to limit capability values to the `LS` and `NEW` subcommands.

Previous versions of this spec did not link to the `cap-notify` specification (nor note the fact
that it is automatically enabled for clients that enable CAP version 302). The specification now
includes the `cap-notify` spec and lets authors know about the implicit enabling of this capability.

Previous versions of this spec mistakenly missed `<nick>` between `CAP` and `NEW`/`DEL` subcommands,
but had it in the examples anyway.

Previous versions of this spec did not mention whether `NEW` and `DEL` can have values or not.

Previous versions of this spec were missing clarification of client and server behaviour when the
capability is implicitly enabled with CAP version `302` or newer.

Previous versions of this spec listed that `CAP ACK` could be sent from the client to server, for
capabilities that required extra client acknowledgement. This was removed since cap modifiers have
been deprecated and removed (except for `-`, which has been specified in other ways).

Previous versions of this spec listed connection registration in the middle. This section has been
rewritten and placed near the front, now including examples of negotiating capabilities during
initial registration.

Previous versions of this spec included capability modifiers. These have been deprecated and removed
from this specification (and have been as of ~2015 with capability negotiation 3.2).

Previous versions of this spec recommended sending `CAP END` upon connection if the client didn’t
want to perform CAP negotiation. This advice has been removed as sending only `CAP END` doesn’t
make much sense in this case.

Previous versions of this spec required that when sending `CAP NAK`, servers MUST have the final
parameter (the capability list) consist of *“at least the first 100 characters of the capability list
in the REQ subcommand which triggered the NAK”*. This was removed as it’s a bit arbitrary, already
covered in the existing language, and honestly more likely to just confuse vendors.

Previous versions of this spec did not mention how servers treat higher CAP LS versions. This was
clarified so that if a client sends a higher version number than the server supports, they get the
appropriate features.

Previous versions of this spec did not mention how servers handle clients attempting to downgrade
their CAP LS version. It has been clarified that clients MAY NOT downgrade this.

Clarified that multiline LS and LIST replies must only be used for CAP 302.

Previous versions of this spec did not state that capability names MUST NOT start with a hyphen.

Previous versions of this spec did not state that space-separated capability lists may end with
a trailing space.

Previous versions of this spec did not give formats for commands other than `CAP NEW` and `CAP DEL`.

Previous versions of this spec didn’t explicitly state that `CAP NEW` can update existing
capabilities. This has been clarified and an example has been added.

Software supporting CAP: briskd, Codename IRCat, Ergo, IRCCloud Teams, ircd-hybrid, InspIRCd, ircu2, juno, Nefarious IRCu, Planio Team Chat, Solanum, UnrealIRCd, AdiIRC, bIRC, BitchX, catgirl, Circe, glirc, Halloy, IRCafe, Irssi, Konversation, KVIrc, Mango, mIRC, Mozilla Thunderbird, Pidgin, Quassel, senpai, Srain, Swirc, Textual, WeeChat, xC, ZoiteChat, gamja, IRCCloud, Kiwi IRC, The Lounge, Tubes, PIRC.pl web client, Obby, jWebIRC, IRC for Android, CoreIRC, Goguma, Palaver, Quasseldroid, IRCCloud (as Server), KiwiBNC (as Server), KiwiBNC (as Client), pounce (as Server), pounce (as Client), soju (as Server), soju (as Client), ZNC (as Server), ZNC (as Client), BitBot, Eggdrop, Limnoria, Sopel (ex Willie), ChatSharp, Communi, girc, irc-framework, ircrobots, Kitteh IRC Client Library, Net::Async::IRC, pydle, Rust irc, Warren, zIRC, Biboumi, BitlBee, Heisenbridge (bouncer mode), j2i, matrix-appservice-irc, Matrix2051, Matterbridge, PyLink (clientbot mode)

Software supporting CAP 302: briskd, Codename IRCat, Ergo, IRCCloud Teams, ircd-hybrid, InspIRCd, ircu2, juno, Solanum, UnrealIRCd, AdiIRC, bIRC, glirc, Halloy, IRCafe, Irssi, Konversation, Mango, mIRC, Mozilla Thunderbird, Quassel, senpai, Srain, Swirc, Textual, WeeChat, xC, ZoiteChat, gamja, IRCCloud, Kiwi IRC, The Lounge, Tubes, PIRC.pl web client, Obby, jWebIRC, CoreIRC, Goguma, Palaver, Quasseldroid, IRCCloud (as Server), KiwiBNC (as Server), KiwiBNC (as Client), pounce (as Server), pounce (as Client), soju (as Server), soju (as Client), ZNC (as Server), ZNC (as Client), BitBot, Eggdrop, Limnoria, Sopel (ex Willie), ChatSharp, Communi, girc, irc-framework, ircrobots, Kitteh IRC Client Library, pydle, Rust irc, Warren, zIRC, Biboumi, BitlBee, j2i, matrix-appservice-irc, Matrix2051, Matterbridge, PyLink (clientbot mode)

Software supporting cap-notify: briskd, Ergo, IRCCloud Teams, ircd-hybrid, InspIRCd, ircu2, juno, Solanum, UnrealIRCd, AdiIRC, bIRC, glirc, Halloy, IRCafe, Irssi, Konversation, KVIrc, Mango, mIRC, Mozilla Thunderbird, Quassel, senpai, Srain, Swirc, WeeChat, xC, ZoiteChat, gamja, IRCCloud, Kiwi IRC, The Lounge, PIRC.pl web client, Obby, jWebIRC, CoreIRC, Goguma, Palaver, Quasseldroid, IRCCloud (as Server), KiwiBNC (as Server), KiwiBNC (as Client), pounce (as Server), pounce (as Client), soju (as Server), soju (as Client), ZNC (as Server), ZNC (as Client), BitBot, Eggdrop, Limnoria, Sopel (ex Willie), ChatSharp, Communi, girc, irc-framework, ircrobots, Kitteh IRC Client Library, Rust irc, Warren, zIRC, PyLink (clientbot mode)

### 使用例

```
Client: CAP LS 302
Client: NICK dan
Client: USER d * 0 :This is a really good name
Server: CAP * LS :draft/example-1 draft/example-2
Client: CAP END
Server: 001 dan :Welcome to the Internet Relay Network dan
...
```

```
Client: CAP REQ multi-prefix
Client: NICK dan
Client: USER d * 0 :This is a really good name
Server: CAP * ACK multi-prefix
Client: CAP END
Server: 001 dan :Welcome to the Internet Relay Network dan
```

```
Client: CAP LS 302
Client: NICK dan
Client: USER d * 0 :This is a really good name
Server: 001 dan :Welcome to the Internet Relay Network dan
...
```

### 関連項目

- ERR_INVALIDCAPCMD (410)（numeric 応答）
- CAP: cap-notify（CAP 能力）

---

## Channel Renaming
<!-- slug: ext-extensions-channel-rename -->
**分類:** IRCv3 拡張仕様
**仕様URL:** https://ircv3.net/specs/extensions/channel-rename
**出典:** IRCv3: Channel Renaming https://ircv3.net/specs/extensions/channel-rename

### 書式

```
C: RENAME #boaring #boring :Typo fix
S: :nick!user@host RENAME #boaring #boring :Typo fix
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

Copyright © 2017-2018 Sadie Powell <sadie@sadiepowell.dev>

Copyright © 2020 James Wheare <james@irccloud.com>

Unlimited redistribution and modification of this document is allowed provided that the above copyright notice and this permission notice remains intact.

This specification is a work-in-progress and may have major incompatible changes without warning.

This specification may change at any time and we do not recommend implementing it in a production environment.
   

     
          Notes for implementing work-in-progress version 
     
This is a work-in-progress specification.

Software implementing this work-in-progress specification MUST NOT use the unprefixed `channel-rename` capability name. Instead, implementations SHOULD use the `draft/channel-rename` capability name to be interoperable with other software implementing a compatible work-in-progress version.

The final version of the specification will use an unprefixed capability name.
     
          Introduction 
     
This specification introduces a method of natively renaming a channel without closing it down and redirecting to a new one. This allows properties such as access and ban lists to be maintained, and avoids issues with client-side logging where history is split across multiple channel names.
     
          Architecture 
     
     
### 
          Capabilities 
     

This specification adds the `draft/channel-rename` capability.

Clients that negotiate this capability indicate that they are capable of handling the `RENAME` command.
     
### 
          Messages 
     

This specification adds the `RENAME` command. This command allows a client to instruct the server to change the name of a channel, and in turn allows a server to inform a client that a channel name has been changed.

A channel rename preserves all channel state, such as membership, mode and topic.

The `RENAME` client to server command has two required parameters: the existing channel name, and the new channel name. An optional third parameter can provide a reason for renaming the channel. The server to client command MUST always include the third parameter, an empty string MAY be used if no reason is provided.

Server implementations MAY prevent channel renames that change the prefix type, to avoid changing channel properties other than the name.

Implementations MUST allow channels to be renamed while only changing the casing of a channel name.
     
### 
          Errors 
     

This specification defines `FAIL` messages using the standard replies framework for notifying clients of errors with channel renaming. The following codes are defined, with sample plain text descriptions.

 
- `FAIL RENAME CHANNEL_NAME_IN_USE <old-channel> <new-channel> :The channel name is already taken`
 
- `FAIL RENAME CANNOT_RENAME <old-channel> <new-channel> :The channel cannot be renamed`
 
- `FAIL JOIN CHANNEL_RENAMED <old-channel> <new-channel> :The channel has been renamed`

If existing error numerics (such as `ERR_CHANOPRIVSNEEDED`, `ERR_NOTONCHANNEL`, `ERR_NEEDMOREPARAMS`) are more appropriate, they SHOULD be used instead.
     
          Channel redirection 
     
To help clients that weren’t present in the channel during the name change, server implementations MAY keep track of renames and send a `FAIL JOIN CHANNEL_RENAMED` message to clients attempting to join the old channel name, for as long as is deemed necessary by the implementation.
     
          Fallback 
     
Server implementations MUST implement a fallback mechanism to inform clients that have not negotiated the `draft/channel-rename` capability of a channel name change. The mechanism is as follows:

 
- Send the client a `PART` message for the old channel name, with part message matching the rename reason if given
 
- Send the client a `JOIN` message followed by the usual messages that would be sent if the client had joined the new channel normally (`RPL_TOPIC`, `RPL_TOPICWHOTIME`, `RPL_NAMREPLY`, `RPL_ENDOFNAMES` etc).

This fallback SHOULD NOT be used if the rename only changes the case of the channel name, as defined by the casemapping in use on the server.

If a server is using channel redirection, the `470` numeric (`ERR_LINKCHANNEL`) MAY be used with descriptive free-form text to redirect clients from the old channel to the new channel. This is a more ambiguous response and SHOULD NOT be used when the capability has been negotiated.

If a client sends a valid `RENAME` command without having negotiated the capability, the server SHOULD rename the channel, but use the fallback mechanism to report the name change to that client. The server MAY send `FAIL` messages to such clients when the `RENAME` command fails.
     
          Security Considerations 
     
This section is non-normative

In server implementations that link with other servers, take measures to prevent channel name collisions. One aspect of such a measure might involve using channel identifiers, just as user identifiers are used to prevent nickname collisions in server linking protocols.

Server implementations might choose to implement a per-channel cooldown system using appropriate error responses, to prevent abuse. For example flooding large channels with the fallback burst.

Server implementations might choose to limit the renaming of channels to privileged individuals in order to prevent abuse, using appropriate error responses.

Server implementations that allow channel registration might choose to prevent registering an old channel name while a channel redirection is in place.
     
### 
          Examples 
     

This section is non-normative

Renaming a channel with a reason:

Renaming a channel without a reason:

Renaming a channel when the `draft/channel-rename` capability has not been negotiated:

Joining an old channel name that has been renamed with server redirection:

Joining an old channel name that has been renamed with server redirection when the `draft/channel-rename` capability has not been negotiated:

Failing to rename a channel because the user does not have the appropriate privileges:

Failing to rename a channel because the new channel name already exists:

Failing to rename a channel because you the server disallows changing prefix types:

Failing to rename a channel because it has been renamed recently:

Software supporting draft/channel-rename: briskd, Ergo, bIRC, Mango, IRCCloud, Obby, Matrix2051

### 使用例

```
C: RENAME #coding #programming
S: :nick!user@host RENAME #coding #programming :
```

```
C: RENAME #foo #bar :Changing the channel name
S: :nick!user@host PART #foo :Changing the channel name
S: :nick!user@host JOIN #bar
S: :irc.example.com 332 nick #bar :Topic of the renamed channel
S: :irc.example.com 333 nick #bar topic-setter 1487418032
S: :irc.example.com 353 nick #bar :@nick other-nick and-another
S: :irc.example.com 366 nick #bar :End of /NAMES list
```

```
C: JOIN #foo
S: FAIL JOIN CHANNEL_RENAMED #foo #bar :The channel has been renamed
C: JOIN #bar
S: :nick!user@host JOIN #bar
S: :irc.example.com 332 nick #bar :Topic of the renamed channel
S: :irc.example.com 333 nick #bar topic-setter 1487418032
S: :irc.example.com 353 nick #bar :@nick other-nick and-another
S: :irc.example.com 366 nick #bar :End of /NAMES list
```

### 関連項目

- RENAME コマンド（コマンド）
- CAP: draft/channel-rename（CAP 能力）

---

## chathistory Extension
<!-- slug: ext-extensions-chathistory -->
**分類:** IRCv3 拡張仕様
**仕様URL:** https://ircv3.net/specs/extensions/chathistory
**出典:** IRCv3: chathistory Extension https://ircv3.net/specs/extensions/chathistory

### 書式

```
CHATHISTORY <subcommand> <target> <timestamp | msgid> [<timestamp | msgid>] <limit>
CHATHISTORY TARGETS <timestamp> <timestamp> <limit>
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

Copyright © 2017-2018 MuffinMedic

Copyright © 2018-2020 Darren Whitlen <darren@kiwiirc.com>

Copyright © 2020 Shivaram Lingamneni <slingamn@cs.stanford.edu>

Copyright © 2022 Val Lorentz <progval+ircv3@progval.net>

Unlimited redistribution and modification of this document is allowed provided that the above copyright notice and this permission notice remains intact.

This specification is a work-in-progress and may have major incompatible changes without warning.

This specification may change at any time and we do not recommend implementing it in a production environment.
   

     
          Notes for implementing work-in-progress version 
     
This is a work-in-progress specification.

Software implementing this work-in-progress specification MUST NOT use the unprefixed `chathistory` or `event-playback` CAP names. Instead, implementations SHOULD use the `draft/chathistory` and `draft/event-playback` CAP names to be interoperable with other software implementing a compatible work-in-progress version. The final version of the specification will use unprefixed CAP names.

The `chathistory` batch type is already ratified and SHOULD be used unprefixed.
     
          Introduction 
     
This document describes the format of the `chathistory` extension. This enables clients to request messages that were previously sent if they are still available on the server.

The server as mentioned in this document may refer to either an IRC server or an IRC bouncer.
     
          Implementation 
     
The `chathistory` extension uses the chathistory batch type and introduces a new client command, `CHATHISTORY`.

Full support for this extension requires support for the `batch`, `server-time` and `message-tags` capabilities. However, limited functionality is available to clients without support for these CAPs. Servers SHOULD NOT enforce that clients support all related capabilities before using the `chathistory` extension. Meanwhile, bouncers implementing the server side of this specification may not be able to provide message IDs (when they are mediating for a server that does not support the `message-tags` capability). Therefore, clients with full support for `message-tags` MAY wish to implement fallback logic that relies only on `server-time`.

The `draft/chathistory` capability MUST be negotiated. This allows the server and client to behave differently when history is available and can be queried. In particular, if a client requests this capability, the server (or bouncer) SHOULD NOT play back any history that would otherwise be sent automatically.

The `draft/event-playback` capability MAY be negotiated. This allows the client to signal that it is capable of receiving and correctly processing lines that would normally produce a local state change (such as `JOIN` or `MODE`) in its history batches.
     
### 
          ISUPPORT tokens 
     

This specification defines two ISUPPORT tokens.

`CHATHISTORY` MUST be sent to the client to state the maximum number of messages a client can request in a single command, e.g., `CHATHISTORY=50`. If `0`, the client SHOULD assume that there is no maximum number of messages.

`MSGREFTYPES` SHOULD be sent, with a comma-separated list of types of message references they support as parameter to `CHATHISTORY` commands, in order of decreasing preference. Clients MUST ignore any type they do not support. The currently defined list of types is:

 
- `timestamp`, to reference messages by their timestamp
 
- `msgid`, to reference them by their `msgid`

If `MSGREFTYPES` is missing, clients SHOULD assume the server supports both and has no preference.
     
### 
          `CHATHISTORY` Command 
     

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

     
### 
          Examples 
     

Requesting the latest conversation upon joining a channel

Requesting further message history than our client currently has

     
          Use Cases 
     
Upon joining a channel, a client may request the latest messages for the channel, to retrieve the immediate context of the active conversation.

Clients can use `CHATHISTORY` to implement “infinite scroll”. When the user scrolls to the top of the active window or engages a manual trigger, the client can request `CHATHISTORY` from the server and then insert the results at the top of the window. The user can repeat this action to retrieve more history, possibly until some limit is met.
     
### 
          Client pseudocode 
     

A client with full support for BATCH, message IDs, and deduplication can fill in gaps in its history using the following pseudocode. `FUZZ_INTERVAL` is a constant that compensates for clock skew across the IRC network (perhaps 1 to 10 seconds):

A client without support for BATCH, message IDs, or deduplication can still make use of CHATHISTORY, albeit with the possibility of skipping some messages or seeing some duplicated messages. For example, on initial JOIN, the client can do the following:

To avoid the possibility of seeing duplicated messages here (messages that were relayed after the channel join, but also appear in the CHATHISTORY LATEST output), a client could ignore messages relayed to the channel until the CHATHISTORY reply batch is complete.

Infinite scroll can be implemented as:

To fill in gaps in a client without deduplication support, iterate this infinite scrolling operation until the BETWEEN query returns no results (or until a sane limit of retrieved messages is reached).

To use `TARGETS` to retrieve missed direct messages on reconnection:

     
          Implementation Considerations 
     
In the typical IRC network, there is no well-defined global linear ordering of messages, since different linked servers may see messages in different orders. Furthermore, due to clock skew between servers and between server and client, messages may be relayed, stored, and replayed in an order that differs from the timestamp order. Within the recommended constraints on message ordering described above, implementations may want to make different tradeoffs between simplicity, consistency, and correctness (i.e., neither missing nor duplicating messages).

Client implementations should account for the possibility that history reply batches may contain nicknames (as sources or parameters) that have subsequently changed. With direct message history, servers may wish to rewrite the sources or targets of messages to correspond to the current nicknames of the two users.
     
          Security Considerations 
     
Servers MUST ensure that users cannot obtain history they are not authorised to view. Servers SHOULD use secure identification mechanisms such as account names, internal account identifiers, or certificate fingerprints to match content to users.

Given conventional expectations around channel membership, servers MAY wish to disallow clients from querying the history of channels they are not joined to. If they do not, they SHOULD disallow clients from querying channels that they are banned from, or which are private.

While an ISUPPORT token value of `0` may be used to indicate no message limit exists, servers SHOULD set and enforce a reasonable maximum and properly throttle `CHATHISTORY` commands to prevent abuse.

Software supporting draft/chathistory: briskd, Ergo, UnrealIRCd, bIRC, Halloy, IRCafe, Mango, senpai, gamja, Kiwi IRC, Tubes, Obby, Goguma, soju (as Server), Matrix2051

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

- CHATHISTORY コマンド（コマンド）
- CHATHISTORY パラメータ（ISUPPORT パラメータ）
- MSGREFTYPES パラメータ（ISUPPORT パラメータ）
- CAP: draft/chathistory（CAP 能力）

---

## chghost Extension
<!-- slug: ext-extensions-chghost -->
**分類:** IRCv3 拡張仕様
**仕様URL:** https://ircv3.net/specs/extensions/chghost
**出典:** IRCv3: chghost Extension https://ircv3.net/specs/extensions/chghost

### 書式

```
:nick!old_user@old_host.local CHGHOST new_user new_host.local
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

Copyright © 2013 Christine Dodrill <me@christine.website>

Copyright © 2016 Ryan <ryan@hashbang.sh>

Copyright © 2020 James Wheare <james@irccloud.com>

Unlimited redistribution and modification of this document is allowed provided that the above copyright notice and this permission notice remains intact.
   

     
          Introduction 
     
The `chghost` capability allows servers to send a notification when clients change their username or host. This mechanism avoids simulating a reconnect of the client. This is useful for servers that implement virtual hosts or cloaks, and helps to reduce clutter in client UI.
     
          The `chghost` capability 
     
When a client username or host is changed, servers MUST send the `CHGHOST` message to other clients who share channels with the target client and who have enabled the `chghost` capability. Servers SHOULD also send the `CHGHOST` message to the client whose own username or host changed, if that client also supports the `chghost` capability.
     
          The `CHGHOST` message 
     
The `CHGHOST` message is as follows:

The `new_user` parameter represents the user’s username.

The `new_host.local` parameter represents the user’s hostname.

One or both of the username and hostname can change during the CHGHOST process.

Servers that implement ident checking might choose to prefix a username with a tilde `~` character to indicate missing confirmation from an ident server. This MUST be considered part of the username and included in any CHGHOST messages where relevant.

     
          Fallback when the `chghost` capability has not been negotiated 
     
When the capability is not enabled for other clients who share channels with the changed client, servers SHOULD send fallback messages to simulate the client reconnecting. This allows clients to keep their user state up to date. For shared channels, the simulated events SHOULD include appropriate `QUIT`, `JOIN` and `MODE` commands, to restore membership and user channel modes.

     
          Examples 
     
In this example, `tim!~toolshed@backyard` gets their username changed to `~b` and their hostname changed to `ckyard`. Their new user mask is `tim!~b@ckyard`:

In this example, `tim!b@ckyard` gets their username changed to `toolshed` and their hostname changed to `backyard`. Their new user mask is `tim!toolshed@backyard`:

     
          Errata 
     

 
- Previous versions of this specification did not include any examples, which made it unclear as to whether the de-facto `~` prefix should be included on CHGHOST messages. The new examples make clear that it should be included.
 
- Previous versions of this specification did not specify whether or not the client whose own user or host changed should receive the message.

   Software supporting chghost: briskd, Ergo, ircd-hybrid, InspIRCd, ircu2, juno, Solanum, UnrealIRCd, AdiIRC, bIRC, catgirl, Circe, glirc, Halloy, IRCafe, Irssi, Konversation, KVIrc, Mango, mIRC, Quassel, Swirc, Textual, WeeChat, xC, ZoiteChat, gamja, IRCCloud, Kiwi IRC, The Lounge, PIRC.pl web client, Obby, jWebIRC, CoreIRC, Palaver, Quasseldroid, pounce (as Server), pounce (as Client), soju (as Server), soju (as Client), ZNC (as Server), ZNC (as Client), BitBot, Eggdrop, Limnoria, Sopel (ex Willie), ChatSharp, Communi, girc, irc-framework, ircrobots, Kitteh IRC Client Library, pydle, Rust irc, Warren, Heisenbridge (bouncer mode), PyLink (clientbot mode)

### 使用例

```
:nick!~old_user@old_host.local CHGHOST ~new_user new_host.local
```

```
:nick!old_user@old_host.local QUIT :Changing hostname
:nick!new_user@new_host.local JOIN #ircv3
:ircd.local MODE #ircv3 +v :nick
```

```
:tim!~toolshed@backyard CHGHOST ~b ckyard
```

### 関連項目

- CHGHOST コマンド（コマンド）
- CAP: chghost（CAP 能力）

---

## Client initiated batch Extension
<!-- slug: ext-extensions-client-batch -->
**分類:** IRCv3 拡張仕様
**仕様URL:** https://ircv3.net/specs/extensions/client-batch
**出典:** IRCv3: Client initiated batch Extension https://ircv3.net/specs/extensions/client-batch

### 書式

```
Client initiated batch Extension
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

Copyright © 2021 Val Lorentz <progval+ircv3@progval.net>

Unlimited redistribution and modification of this document is allowed provided that the above copyright notice and this permission notice remains intact.

This specification is a work-in-progress and may have major incompatible changes without warning.

This specification may change at any time and we do not recommend implementing it in a production environment.
   

     
          Notes for implementing work-in-progress version 
     
This is a work-in-progress specification.

All specifications depending on this specification MUST be draft specification
and use only capability names prefixed by `draft/`
     
          Introduction 
     
This specification extends the `batch` specification to allow
client-initiated BATCH commands.

This specification itself does not introduce any client-to-server
batch type, but is designed as a framework for other specifications.
     
          Motivation 
     
Certain specifications call for clients to be able to send batched messages to
servers, for instance `draft/multiline`
     
          Architecture 
     
     
### 
          Dependencies 
     

This specification does not depend on the `batch` capability,
which is used for server-initiated batches only.

This specification uses the standard replies framework.
     
### 
          Capabilities 
     

This specification does not introduce any capability.

Clients SHOULD NOT send `BATCH` commands to servers, unless they negotiated
a capability that allows them to do so.
     
### 
          The client-to-server `BATCH` verb 
     

This specification introduces client initiated batches.
These use the same syntax as server initiated batches.

Once a client has opened a batch, it MUST NOT send any messages
that are not part of the batch, until it is closed
(with `BATCH -reference-tag`).

Clients MUST NOT send nested batches, i.e. clients may not send `BATCH`
commands with a `batch` tag.
     
### 
          Errors 
     

Servers MUST use `FAIL` messages from the standard replies framework
to notify clients of errors with client-initiated batches.
The command is `BATCH` and the following codes are defined:

 
- `INVALID_REFTAG <reference-tag>`: the provided reference tag contains
disallowed characters, all past and future messages in this batch
will be ignored.
 
- `TIMEOUT <reference-tag>`: the batch was left open for too long,
all past and future messages in this batch will be ignored.
 
- `UNKNOWN_TYPE <reference-tag> <type>`: the batch type is not recognized
by the server, all past and future messages in this batch will be
ignored.

     
          Implementation considerations 
     
This section is non-normative.

While this version of the client-initated batch framework does not allow
nested batches, future extensions may allow them.
Client and server implementations may want to take this into account
while designing their internal APIs.

Software supporting client-batch: bIRC

### 使用例

原典に記述例はありません。

### 関連項目

- なし

---

## echo-message Extension
<!-- slug: ext-extensions-echo-message -->
**分類:** IRCv3 拡張仕様
**仕様URL:** https://ircv3.net/specs/extensions/echo-message
**出典:** IRCv3: echo-message Extension https://ircv3.net/specs/extensions/echo-message

### 書式

```
--> PRIVMSG Attila :hi
:example!ex@example.com PRIVMSG Attila :hi
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

Copyright © 2014 Attila Molnar <attilamolnar@hush.com>

Copyright © 2014 J-P Nurmi <jpnurmi@gmail.com>

Unlimited redistribution and modification of this document is allowed provided that the above copyright notice and this permission notice remains intact.
   

     
          Description 
     
This client capability MUST be named `echo-message`.

If enabled, servers MUST send `PRIVMSG` and `NOTICE` messages back to
the client that sent them. If servers apply any modifications to these
messages, they MUST send the final version of the message back to the
originating client.

For clients, receiving a message with themselves as the sender acts as
an acknowledgement that the message has been delivered to the server.
Clients that receive self-sent `PRIVMSG` and `NOTICE` messages, MUST
treat them the same way as if the client itself would have sent the
message to the target. Clients may choose to disable local echoing
of sent `PRIVMSG` and `NOTICE` messages altogether, or present them
in pending state.

When the `message-tags` capability
has been enabled, the same rules apply to `TAGMSG` messages.
     
          Use cases 
     
The capability is useful for clients to get an acknowledgement that a
message was delivered. It can be also used for measuring lag between
client and server, that is, the time it takes from sending a message
to receiving it back.

Furthermore, the capability is useful for users that have multiple
clients attached to a bouncer. In this scenario, when users send
messages from one client, the messages get automatically relayed to
other attached clients. This allows all attached clients to display
full conversation.

Servers MAY send a faked message back to the client instead, in cases
where the final version is silently blocked, for example when filtering
spam.
     
          Limitations 
     
To prevent perceived input lag, clients may choose not to wait for an acknowledgment from the server before displaying sent messages to users. Clients may instead choose to display a temporary local message that is replaced once the `echo-message` acknowledgment is received. However, correlating these is not straightforward, as the server may modify them before acknowledgment. There are also additional complications for self-targeted private messages.

The `labeled-response` specification addresses this limitation.
     
          Examples 
     
In the following examples, `example!ex@example.com` presents a client
that has enabled the `echo-message` capability.

The client interprets the received message as if it had sent a `PRIVMSG`
with contents “hi” to `Attila`.

Another example where a server modifies a message by filtering out text
formatting and sends the final version back:

     
          Errata 
     
Previous versions of this specification didn’t include the Limitations section.

Previous versions of this specification didn’t allow for faked messages when filtering spam.

Software supporting echo-message: briskd, Ergo, IRCCloud Teams, InspIRCd, ircu2, juno, Solanum, UnrealIRCd, AdiIRC, bIRC, Halloy, IRCafe, Mango, mIRC, Mozilla Thunderbird, senpai, Textual, WeeChat, xC, ZoiteChat, gamja, IRCCloud, Kiwi IRC, The Lounge, Tubes, PIRC.pl web client, Obby, jWebIRC, CoreIRC, Goguma, Palaver, IRCCloud (as Server), KiwiBNC (as Server), KiwiBNC (as Client), pounce (as Server), pounce (as Client), soju (as Server), soju (as Client), ZNC (as Server), BitBot, Eggdrop, Limnoria, Sopel (ex Willie), Communi, girc, irc-framework, Kitteh IRC Client Library, pydle, Rust irc, j2i, Matrix2051

### 使用例

```
--> PRIVMSG #ircv3 :back from \02lunch\0F
:example!ex@example.com PRIVMSG #ircv3 :back from lunch
```

### 関連項目

- CAP: echo-message（CAP 能力）

---

## extended-isupport Extension
<!-- slug: ext-extensions-extended-isupport -->
**分類:** IRCv3 拡張仕様
**仕様URL:** https://ircv3.net/specs/extensions/extended-isupport
**出典:** IRCv3: extended-isupport Extension https://ircv3.net/specs/extensions/extended-isupport

### 書式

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

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

Copyright © 2024 Simon Ser <contact@emersion.fr>

Unlimited redistribution and modification of this document is allowed provided that the above copyright notice and this permission notice remains intact.

This specification is a work-in-progress and may have major incompatible changes without warning.

This specification may change at any time and we do not recommend implementing it in a production environment.
   

     
          Notes for implementing work-in-progress version 
     
This is a work-in-progress specification.

Software implementing this work-in-progress specification MUST NOT use the
unprefixed `extended-isupport` capability name. Instead, implementations SHOULD
use the `draft/extended-isupport` capability name to be interoperable with
other software implementing a compatible work-in-progress version. The final
version of the specification will use unprefixed capability names.
     
          Introduction 
     
`RPL_ISUPPORT` is used to advertise metadata about the server as key-value
entries. However, `RPL_ISUPPORT` is only sent by servers after connection
registration. This undermines the usefulness of `RPL_ISUPPORT`: some of the
metadata would be useful to clients prior to connection registration. This
extension adds a mechanism to send `RPL_ISUPPORT` messages before connection
registration, as well as a dedicated command to request the `ISUPPORT` list and
a batch for `RPL_ISUPPORT` messages.
     
          Implementation 
     
     
### 
          `ISUPPORT` command 
     

A new `ISUPPORT` command is introduced to request the full `RPL_ISUPPORT` list.
When receiving this command, the server MUST reply with one or more
`RPL_ISUPPORT` messages (grouped inside a `draft/isupport` batch if the `batch`
and `draft/extended-isupport` capabilities are enabled, see below).
     
### 
          `draft/extended-isupport` capability 
     

When the `draft/extended-isupport` capability is enabled by the client, the
server MUST accept `ISUPPORT` commands before connection registration
completes (ie, before the client sends `CAP END`, and before the server sends
`RPL_WELCOME`).

Before connection registration completes, while `draft/extended-isupport` is
enabled, the server MAY send updates to the key-value entries via subsequent
`RPL_ISUPPORT` messages (the same way it would after connection registration
completes without this extension).

The server MAY skip the `RPL_ISUPPORT` replies usually sent when connection
registration completes, if it already sent all information.

Before connection registration, the server MAY send only a subset of the full
`RPL_ISUPPORT` list. In that case, the server MUST send a `RPL_ISUPPORT` list
when connection registration completes with entries previously omitted.
     
### 
          `draft/isupport` batch 
     

The server MUST group all `RPL_ISUPPORT` messages inside a `draft/isupport`
batch when the `batch` and `draft/extended-isupport` capabilities are
enabled. The server MUST NOT send any unbatched `RPL_ISUPPORT` message while
both of these capabilities are enabled. The order in which the capabilities are
enabled is not significant.

The batch MUST only contain one or more `RPL_ISUPPORT` messages, it MUST NOT
contain any other message.

As usual, servers can update or delete existing values by sending additional
`RPL_ISUPPORT` messages in a `draft/isupport` batch after the initial batch.
     
          Examples 
     
Enabling the capability:

Sending a change:

Software supporting draft/extended-isupport: briskd, UnrealIRCd, bIRC, Tubes, Goguma

### 使用例

```
S: :irc.example.org BATCH +asdf draft/isupport
S: @batch=asdf :irc.example.org 005 * CHANNELLEN=64 NICKLEN=42 -FOO
S: :irc.example.org BATCH -asdf
```

### 関連項目

- ISUPPORT コマンド（コマンド）
- CAP: draft/extended-isupport（CAP 能力）

---

## extended-join Extension
<!-- slug: ext-extensions-extended-join -->
**分類:** IRCv3 拡張仕様
**仕様URL:** https://ircv3.net/specs/extensions/extended-join
**出典:** IRCv3: extended-join Extension https://ircv3.net/specs/extensions/extended-join

### 書式

```
:nick!user@host JOIN #channelname accountname :Real Name
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

Copyright © 2011 Kiyoshi Aman <kiyoshi.aman@gmail.com>

Unlimited redistribution and modification of this document is allowed provided that the above copyright notice and this permission notice remains intact.
   

     
          Description 
     
The extended-join capability extends the JOIN message to include the
account name, or a placeholder if the user hasn’t identified with
services. This capability MUST be referred to as ‘extended-join’ at
capability negotiation time.

When enabled, the JOIN message will designate the account name of the
user when they join a channel.

The JOIN message is one of the following:

This message represents that the user identified by nick!user@host has
logged in to an account prior to channel ingress. The penultimate
parameter is the display name of that account. The last parameter is
the user’s GECOS.

This message represents that the user has not logged in to an account
prior to channel ingress. As the penultimate parameter is an asterisk,
this means that an asterisk is not a valid account name (which it is
not in P10 or TS6 or ESVID).

Please see `account-notify` for information
on how to take advantage of this capability.

Software supporting extended-join: briskd, Ergo, IRCCloud Teams, ircd-hybrid, InspIRCd, ircu2, juno, Nefarious IRCu, Solanum, UnrealIRCd, AdiIRC, bIRC, catgirl, Circe, glirc, Halloy, IRCafe, Irssi, Konversation, KVIrc, Mango, mIRC, Quassel, Swirc, WeeChat, ZoiteChat, gamja, IRCCloud, Kiwi IRC, The Lounge, PIRC.pl web client, Obby, jWebIRC, CoreIRC, Goguma, Quasseldroid, IRCCloud (as Server), KiwiBNC (as Server), KiwiBNC (as Client), pounce (as Server), pounce (as Client), soju (as Server), soju (as Client), ZNC (as Server), ZNC (as Client), BitBot, Eggdrop, Limnoria, Sopel (ex Willie), Communi, girc, irc-framework, Kitteh IRC Client Library, pydle, Rust irc, Warren, BitlBee, Matrix2051, PyLink (clientbot mode)

### 使用例

```
:nick!user@host JOIN #channelname * :Real Name
```

### 関連項目

- CAP: extended-join（CAP 能力）

---

## extended-monitor Extension
<!-- slug: ext-extensions-extended-monitor -->
**分類:** IRCv3 拡張仕様
**仕様URL:** https://ircv3.net/specs/extensions/extended-monitor
**出典:** IRCv3: extended-monitor Extension https://ircv3.net/specs/extensions/extended-monitor

### 書式

```
extended-monitor Extension
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

Copyright © 2021 Simon Ser <contact@emersion.fr>

Unlimited redistribution and modification of this document is allowed provided that the above copyright notice and this permission notice remains intact.

        **Extends:**
            Monitor,
            away-notify,
            account-notify,
            chghost,
            setname
   

     
          Description 
     
With the help of extensions such as `away-notify`,
`account-notify`, `chghost` and
`setname`, clients are able to keep other users’ metadata
up-to-date with their local state when they share a channel. However, clients
are not able to do so when they don’t share a channel.

The `monitor` extension allows clients to track when another
user goes offline or comes online. This specification extends MONITOR to also
include AWAY, ACCOUNT, CHGHOST and SETNAME notifications.

The `extended-monitor` capability advertises that the server supports sending
such extended notifications for monitored nicks. When enabled by the client:

 
- If `away-notify` is also enabled, the client will get AWAY notifications for
monitored nicks.
 
- If `account-notify` is also enabled, the client will get ACCOUNT
notifications for monitored nicks.
 
- If `chghost` is also enabled, the client will get CHGHOST notifications for
monitored nicks.
 
- If `setname` is also enabled, the client will get SETNAME notifications for
monitored nicks.

     
          Privacy considerations 
     
This extension allows users to monitor personal information of other users.
Since the IRC protocol doesn’t provide any way to atomically change this
personal information (nick, host, realname all at the same time), it may be
possible for an outside observer to track nick changes:

 
- Observer monitors nick A and nick B.
 
- User with nick A changes their nick to nick B, then changes their host and
realname.
 
- Observer receives `RPL_MONOFFLINE` for nick A, `RPL_MONONLINE` for nick B,
and then receives notifications for host and realname changes.

In this scenario, it’s possible for the observer to figure out that nick A and
nick B are owned by the same user by comparing the host and realname.

For this reason, privacy conscious clients are advised to disconnect and
re-connect to the IRC server as a way to atomically update personal
information.

Software supporting extended-monitor: briskd, Ergo, InspIRCd, UnrealIRCd, AdiIRC, bIRC, glirc, Halloy, IRCafe, Mango, mIRC, senpai, ZoiteChat, gamja, IRCCloud, Obby, Goguma, soju (as Server), soju (as Client), Eggdrop, Kitteh IRC Client Library

### 使用例

原典に記述例はありません。

### 関連項目

- CAP: extended-monitor（CAP 能力）

---

## invite-notify Extension
<!-- slug: ext-extensions-invite-notify -->
**分類:** IRCv3 拡張仕様
**仕様URL:** https://ircv3.net/specs/extensions/invite-notify
**出典:** IRCv3: invite-notify Extension https://ircv3.net/specs/extensions/invite-notify

### 書式

```
:<inviter> INVITE <target> <channel>
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

Copyright © 2013 Adam <adam@anope.org>

Copyright © 2014 Attila Molnar <attilamolnar@hush.com>

Unlimited redistribution and modification of this document is allowed provided that the above copyright notice and this permission notice remains intact.
   

     
          Description 
     
The `invite-notify` client capability allows a client to specify that it
would like to be notified when users are invited to channels.

This client capability MUST be named `invite-notify`.

This capability is designed to replace the traditional “X has invited
Y to #chan” server notices, and to provide a standard way that allows
clients to learn when another client does an /INVITE.
     
          Format 
     
The format of the INVITE message is as follows:

The message source, `inviter` is the user doing the INVITE, target
is the user being invited, `channel` is the channel where `target` is
being invited.
     
          Example 
     

This message translates to ChanServ has invited Attila to #channel.
     
          Notes 
     
The server is not required to send the INVITE message described in
this document to all clients supporting this capability on a channel.
For example, a server may choose to only send the message to clients
having channel op, or only to clients that have the privilege to do
an /INVITE on the channel themselves.

Software supporting invite-notify: briskd, Ergo, ircd-hybrid, InspIRCd, ircu2, Solanum, UnrealIRCd, AdiIRC, bIRC, catgirl, glirc, Halloy, IRCafe, Irssi, mIRC, Quassel, senpai, Srain, Swirc, WeeChat, xC, ZoiteChat, gamja, IRCCloud, Kiwi IRC, The Lounge, Obby, jWebIRC, CoreIRC, Palaver, Quasseldroid, KiwiBNC (as Server), KiwiBNC (as Client), pounce (as Server), pounce (as Client), soju (as Server), soju (as Client), ZNC (as Server), ZNC (as Client), BitBot, Eggdrop, Limnoria, Communi, girc, irc-framework, ircrobots, Kitteh IRC Client Library, pydle, Rust irc, Warren, Biboumi, Matrix2051

### 使用例

```
:ChanServ!ChanServ@example.com INVITE Attila #channel
```

### 関連項目

- CAP: invite-notify（CAP 能力）

---

## Labeled Responses
<!-- slug: ext-extensions-labeled-response -->
**分類:** IRCv3 拡張仕様
**仕様URL:** https://ircv3.net/specs/extensions/labeled-response
**出典:** IRCv3: Labeled Responses https://ircv3.net/specs/extensions/labeled-response

### 書式

```
:irc.example.com ACK
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

Copyright © 2015 Alexey Sokolov <alexey-irc@asokolov.org>

Copyright © 2016-2020 James Wheare <james@irccloud.com>

Unlimited redistribution and modification of this document is allowed provided that the above copyright notice and this permission notice remains intact.
   

     
          Introduction 
     
This specification adds a new message tag sent by clients and repeated by servers to correlate responses with a specific request.
     
          Motivation 
     
Certain client actions can result in responses from the server that vary in interpretation depending on how they were triggered, or otherwise lack a robust way to correlate with local state. Clients have historically needed to keep track of additional local state and/or apply comparison heuristics to server responses to correlate these appropriately.

Labeled responses enable a much simpler form of correlation by using a single id attached to a client request and repeated by the server in its response.

Additionally, labeled responses allow bouncers with multiple connected clients to direct responses (such as WHOIS queries or error messages, see examples) to the correct recipient.
     
          Architecture 
     
     
### 
          Dependencies 
     

This specification depends on the `batch` capability which MUST be negotiated to use labeled responses. The order of capability negotiation is not significant and MUST not be enforced.

This specification also uses the message tags framework.
     
### 
          Capabilities 
     

This specification adds the `labeled-response` capability.

Clients requesting this capability indicate that they are capable of handling the message tag, batch type, and `ACK` response described below from servers.

Servers advertising this capability indicate that they are capable of handling the message tag described below from clients, and will use the same tag and value in their response. They will also send the batch type and `ACK` response described below where required.
     
### 
          Batch types 
     

This specification adds the `labeled-response` batch type, described below.
     
### 
          Tags 
     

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
     
### 
          The `ACK` response 
     

Servers MUST respond with a labeled `ACK` message when a client sends a labeled command that normally produces no response. It takes no additional parameters and is defined as follows

     
          Client implementation considerations 
     
This section is non-normative.

There are some cases where a server might not produce a labeled response, or even an `ACK`. Consider the example of an asynchronous command such as a remote `WHOIS nick nick` query that’s forwarded to one or more other servers. If the command fails, for instance due to a netsplit, there are several potential outcomes:

 
- the local server notices that the remote server is unavailable and sends a labeled `ACK` instead of a `WHOIS` response.
 
- the local server is unable to tell whether the remote server will respond or not and sends neither an `ACK` nor a `WHOIS` response.
 
- the local server has already begun responding when the netsplit occurs, so the batched response ends early.
 
- the local server receives a response from the remote server after the netsplit resolves, and sends a `WHOIS` response to the client, potentially without any label.

Clients should handle these cases as they would normally for a server without support for labeled responses.

In the case of `echo-message` (see example below), a client can use labeled responses to correlate a server’s acknowledgment of their own messages with a temporary message displayed locally. The temporary message can be displayed to the user immediately in a pending state to reduce perceived lag, and then removed once a labeled response from the server is received.

When a client sends a private message to its own nick, `echo-message` will result in duplicate messages being sent by the server, as both sent and received messages. Labeled responses allow clients to deduplicate these messages in one of two ways:

 
- Ignore the labeled message, and use any unlabeled message as acknowledgment for all sent messages to clear temporary local messages.
 
- Ignore the unlabeled message.

Both methods assume that the server will acknowledge all successful messages, or return a labeled error response, but differ in their attitude towards the semantics of sending and receiving.
     
          Bouncer implementation considerations 
     
This section is non-normative.

Bouncers might choose to restrict routing labeled responses to some or all of their clients. For example, the response to a labeled WHOIS request might only be routed back to the originating client. However, an `echo-message` response might be routed to all clients. The bouncer might also choose to make labeled requests to the server on its own behalf, without routing any response to clients.

To avoid label value clashes from multiple connected clients, a bouncer could choose to modify the client supplied label, for instance, by adding a client id prefix. In this case, the modified label would be converted back to its original form before routing the response back to the client.
     
          Examples 
     
This section is non-normative.

`echo-message` showing a message that has been modified by the server to remove formatting

Failed `PRIVMSG` with `ERR_NOSUCHNICK`

`WHOIS` response using a batch

A server replying with `ACK` where no response is required

     
          Alternatives 
     
For the use case of bouncers directing query responses to the appropriate client, there exists prior art in the form of the znc module route_replies. The complexities and limitations of that module were a primary motivation for the standardised approach described in this specification.

Software supporting labeled-response: briskd, Ergo, IRCCloud Teams, InspIRCd, Solanum, UnrealIRCd, AdiIRC, bIRC, Halloy, IRCafe, Mango, mIRC, senpai, gamja, IRCCloud, Tubes, PIRC.pl web client, Obby, CoreIRC, Goguma, IRCCloud (as Server), pounce (as Server), pounce (as Client), soju (as Client), BitBot, Limnoria, ircrobots, Kitteh IRC Client Library, Matrix2051

### 使用例

```
Client: @label=pQraCjj82e PRIVMSG #channel :\x02Hello!\x02
Server: @label=pQraCjj82e :nick!user@host PRIVMSG #channel :Hello!
```

```
Client: @label=dc11f13f11 PRIVMSG nick :Hello
Server: @label=dc11f13f11 :irc.example.com 401 * nick :No such nick/channel
```

```
Client: @label=mGhe5V7RTV WHOIS nick
Server: @label=mGhe5V7RTV :irc.example.com BATCH +NMzYSq45x labeled-response
Server: @batch=NMzYSq45x :irc.example.com 311 client nick ~ident host * :Name
...
Server: @batch=NMzYSq45x :irc.example.com 318 client nick :End of /WHOIS list.
Server: :irc.example.com BATCH -NMzYSq45x
```

### 関連項目

- CAP: labeled-response（CAP 能力）
- @label タグ（メッセージタグ）

---

## Message IDs
<!-- slug: ext-extensions-message-ids -->
**分類:** IRCv3 拡張仕様
**仕様URL:** https://ircv3.net/specs/extensions/message-ids
**出典:** IRCv3: Message IDs https://ircv3.net/specs/extensions/message-ids

### 書式

```
S: @msgid=63E1033A051D4B41B1AB1FA3CF4B243E :nick!user@host PRIVMSG #channel :Hello!
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

Copyright © 2016 James Wheare <james@irccloud.com>

Unlimited redistribution and modification of this document is allowed provided that the above copyright notice and this permission notice remains intact.
   

     
          Introduction 
     
This specification describes a message tag indicating a server supplied unique ID for events.
     
          Motivation 
     
Communication on IRC has historically been limited to a flat structure of sequential messages without unique identifiers shared across clients. As a result, the protocol lacks the ability to establish relationships between messages and other entities. This places limits on client-side enhancements such as reply tracking, message editing, rating or sending other forms of message annotation.

The message ID tag is a way for servers to enable these enhancements.
     
          Architecture 
     
     
### 
          Dependencies 
     

This specification doesn’t define any capabilities of its own, but the `message-tags` capability MUST be negotiated for servers wishing to use this tag.
     
### 
          Tags 
     

This specification adds the `msgid` tag, which has a required value.

Servers MAY attach this tag on any event. If this tag is being used, it SHOULD be attached to all `PRIVMSG` and `NOTICE` events.
     
#### 
          Tag value 
     

The tag value MUST be a unique ID chosen by the originating server. Uniqueness in this context means that any other message transmitted on the entire network at any time MUST NOT share the same value.

To allow their use outside the tag space, e.g. as command parameters, message IDs MUST NOT start with a colon (`:`) and MUST NOT contain any of `SPACE`, `CR`, `LF`.

However, if a message is re-transmitted as-is, for example with the `chathistory` batch type, the ID SHOULD be reused. As a result, clients MUST accept shared IDs.

Clients MUST treat the ID as a case sensitive opaque identifier. Clients MUST NOT use case folding or normalization when comparing IDs.
     
### 
          Relationships with other specifications 
     

In order to treat messages that refer to IDs consistently, clients need to know the IDs for their own messages as well. Servers that provide message IDs SHOULD also provide the `echo-message` capability.
     
          Server implementation considerations 
     
This section is non-normative.
     
### 
          Choosing an ID format 
     

In order to guarantee sufficient uniqueness, message IDs can’t be implemented as simple numeric counters that risk clashing with other servers on the network, or being reset if the server restarts.

Some examples of appropriate IDs are:

 
- An RFC 4122 UUID.
 
- An ID generated by a shared external provider, used by all servers on the network.
 
- A numeric counter, prefixed with a server ID, with the latest value saved externally to the IRCd on every issue, to allow for power failures.
 
- A numeric counter, prefixed with a server ID as well as the server startup timestamp at a suitable precision.

When using timestamps, make sure they’re correctly synchronised using NTP or similar.

Networks might also consider the risk of collisions when there’s a chance of merging with another network in future, and choose an appropriately resistant ID format.

Although clients are required to treat IDs as case sensitive opaque values, servers might still choose a case insensitive ID format internally.

Servers might wish to encode additional information within the ID, for internal use only. For instance, including account information for the author in an ID could enable authenticated message edits or deletes, without having to maintain and consult a separate message store. This requires careful attention to several concerns: security, privacy, and backwards and forwards compatibility of different ID generation schemes.
     
          Client implementation considerations 
     
This section is non-normative.

Message IDs have no guarantee of being universally unique across different IRC networks, nor will they necessarily share the same format. There is also no requirement that numeric IDs increase monotonically. Don’t attempt to correlate them beyond their scope and don’t use them for message ordering.

In the case of re-transmitted messages that share an ID, clients might choose to mark a message as repeated, or just use the most recent occurence as the target for followup actions. Using server IDs alone as internal primary keys isn’t recommended, otherwise re-transmitted messages may not be individually addressable in client-side message stores.

Handling duplicates gracefully is also useful in the case of servers accidentally reusing an ID.
     
          Examples 
     
This section is non-normative, message IDs are not required to be UUIDs or have any specific format. Additional tags used in these examples may or may not have a specified meaning elsewhere.

A channel `PRIVMSG` sent by the server:

A private `PRIVMSG` sent by the server:

A channel `NOTICE` sent by the server:

A private `NOTICE` sent by the server:

A channel `JOIN` sent by the server:

A channel `PRIVMSG` sent by the server, and a possible client response. The `+example/reply` tag is a non-standard example:

Two channel `PRIVMSG` messages sent by the server, with possible non-standard example annotations to indicate split message concatenation:

A client negotiating the `message-tags` capability to enable and disable messages tagged with IDs.

     
          Errata 
     
Previous versions of this specification did not describe forbidden message ID bytes.

Software supporting msgid: briskd, Ergo, IRCCloud Teams, InspIRCd, Solanum, UnrealIRCd, AdiIRC, bIRC, catgirl, Halloy, IRCafe, Mango, mIRC, ZoiteChat, gamja, IRCCloud, Kiwi IRC, The Lounge, Tubes, PIRC.pl web client, Obby, CoreIRC, Goguma, IRCCloud (as Server), KiwiBNC (as Server), KiwiBNC (as Client), pounce (as Server), pounce (as Client), soju (as Server), BitBot, Eggdrop, Limnoria, Sopel (ex Willie), girc, Kitteh IRC Client Library, j2i, Matrix2051

### 使用例

```
S: @msgid=server1-1480339715754191-21 :nick!user@host PRIVMSG me :Hello!
```

```
S: @msgid=G6PuDDBWQYmu3HmXXOAPzA :nick!user@host NOTICE #channel :Hello!
```

```
S: @msgid=ticketid-5 :nick!user@host NOTICE me :Hello!
```

### 関連項目

- @msgid タグ（メッセージタグ）

---

## Message redaction
<!-- slug: ext-extensions-message-redaction -->
**分類:** IRCv3 拡張仕様
**仕様URL:** https://ircv3.net/specs/extensions/message-redaction
**出典:** IRCv3: Message redaction https://ircv3.net/specs/extensions/message-redaction

### 書式

```
REDACT <target> <msgid> [<reason>]
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

Copyright © 2020 James Wheare <james@irccloud.com>

Copyright © 2023 Val Lorentz <progval+ircv3@progval.net>

Unlimited redistribution and modification of this document is allowed provided that the above copyright notice and this permission notice remains intact.

This specification is a work-in-progress and may have major incompatible changes without warning.

This specification may change at any time and we do not recommend implementing it in a production environment.
   

     
          Notes for implementing work-in-progress version 
     
This is a work-in-progress specification.

Software implementing this work-in-progress specification MUST NOT use the
unprefixed `message-redaction` capability name.
Instead, implementations SHOULD use the `draft/message-redaction` capability
name to be interoperable with other software implementing a compatible
work-in-progress version.

The final version of the specification will use an unprefixed capability name.
     
          Introduction 
     
This specification enables messages to be deleted.
Use cases include retracting accidentally sent messages and moderation,
amongst others. These are cosmetic use cases and do not provide any operational
security guarantees.
     
          Architecture 
     
     
### 
          Dependencies 
     

Clients wishing to use this capability MUST negotiate the `message-tags`
capability with the server.
Clients SHOULD negotiate the `echo-message` capability in order to receive
message IDs for their own messages, so they can be redacted.
     
### 
          Capability 
     

This specification adds the `draft/message-redaction` capability.
Clients MUST ignore this capability’s value, if any.

Implementations that negotiate this capability indicate that they are
capable of handling the command described below.
     
### 
          Command 
     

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

     
### 
          Chat history 
     

After a message is redacted, `chathistory` responses SHOULD either:

 
- exclude it entirely
 
- include a `REDACT` message after the redacted message, which doesn’t count towards message limits.
The redacted message’s content and/or tags MAY be replaced with a placeholder.

The `draft/event-playback` capability is not required in order to include `REDACT` messages
in `chathistory` responses.
     
### 
          Errors 
     

This specification defines `FAIL` messages using the standard replies
framework for notifying clients of errors with message editing and deletion.
The following codes are defined, with sample plain text descriptions.

 
- `FAIL REDACT INVALID_TARGET <target> :You cannot delete messages from <target>`
 
- `FAIL REDACT REDACT_FORBIDDEN <target> <target-msgid> :You are not authorised to delete this message`
 
- `FAIL REDACT REDACT_WINDOW_EXPIRED <target> <target-msgid> <window> :You can no longer edit this message`
 
- `FAIL REDACT UNKNOWN_MSGID <target> <target-msgid> :This message does not exist or is too old`

     
          Client implementation considerations 
     
It is strongly RECOMMENDED that clients provide visible redaction history to users.
This helps ensure accountability, and mitigates abuse through malicious or
surreptitious redaction. This could be done via a tool tip, or a separate log.
Redacted messages MAY be hidden entirely from the primary message log,
but a deletion log SHOULD be made available.

Clients MAY choose to display the content of redacted messages to their user,
for example through configuration or following the user’s explicit request to see
a specific message.

For the purposes of user interface, clients MAY assume that their own messages
are redactable.
However, this will not always be the case, and there could be other messages
that they have permission to act on.
Pending a mechanism for discovering redaction permissions, clients SHOULD
allow users to attempt to delete any message via some mechanism.

Clients SHOULD NOT provide a default reason if users do not provide one.

When a `REDACT` command’s `msgid` parameter references a known message not in
the `target`’s history, clients MUST ignore it.
This allows servers to safely relay `REDACT` commands targeting messages which they
did not keep in their history.
     
          Server implementation considerations 
     
This section is non-normative.

A key motivation for specifying this capability as a server tag, rather than
a client-only message tag, is to enable more granular redaction permissions.
Clients might be able to determine which messages are their own, but other
use cases would not be feasible without server validation.

Such use cases might include:

 
- Allowing channel moderators or server admins to delete unwelcome messages from others
 
- Specifying a cut-off time after which message edits are no longer allowed

Servers may send `REDACT` commands in `chathistory` batches sent to clients on joining a channel.

If servers use predictable or guessable `msgid`s, they should consider whether errors
returned on `REDACT` may leak a message’s existence to users who did not receive it
(in a channel they are/were not in or in private messages).
     
### 
          Message validation 
     

To implement validation, servers require a mechanism for determining the permissions of
a particular edit or delete action.
The user requesting the action would need to be compared against properties of
the message, given only the message ID and target.

Servers with message history storage could look up the message properties from the ID,
but this might not be possible or desirable in all cases.
Another mechanism could involve encoding any required properties within the message ID
itself, e.g. the account ID, timestamp, etc. Servers might choose to encrypt this
information if it isn’t usually public facing. Any information encoded in a message ID
is still opaque and not intended to be parsed by clients.
     
### 
          Fallback 
     

Server implementations might choose to inform clients that haven’t negotiated
the capability that a deletion has taken place.
The fallback method used (if any) is left up to server implementations, but
could take the form of a standard NOTICE or PRIVMSG with information about the
action.
It might be preferable to use relative time descriptions if referring to
messages in the past, for example:

Implementations might also choose not to send a fallback, if this behaviour
is considered too noisy for users.
     
          Security considerations 
     
The ability to delete messages does not offer any information or operational
security guarantees.
Once a message has been sent, assume that it will remain visible to any
recipients or servers, whether or not it is subsequently redacted.
Above all else, clients that do not support this specification will not see
any changes to the original message.
     
          Examples 
     
Deleting a PRIVMSG:

Deleting a TAGMSG:

Deleting someone else’s PRIVMSG:

Software supporting draft/message-redaction: briskd, Ergo, bIRC, Halloy, IRCafe, Mango, IRCCloud, Obby, Goguma, soju (as Server), soju (as Client), Limnoria, Matrix2051

### 使用例

```
:irc.example.com NOTICE #channel :nickname redacted a message from othernick from 5 seconds ago: spam
```

```
C: PRIVMSG #channel :an example
S: @msgid=123 :nick!u@h PRIVMSG #channel :an example
C: REDACT #channel 123 :bad example
S: :nick!u@h REDACT #channel 123 :bad example
```

```
C: @draft/react=🤞TAGMSG #channel
S: @msgid=123;draft/react=🤞TAGMSG #channel
C: REDACT #channel 123
S: :nick!u@h REDACT #channel 123
```

### 関連項目

- REDACT コマンド（コマンド）
- CAP: draft/message-redaction（CAP 能力）

---

## Message Tags
<!-- slug: ext-extensions-message-tags -->
**分類:** IRCv3 拡張仕様
**仕様URL:** https://ircv3.net/specs/extensions/message-tags
**出典:** IRCv3: Message Tags https://ircv3.net/specs/extensions/message-tags

### 書式

```
<message>       ::= ['@' <tags> <SPACE>] [':' <prefix> <SPACE> ] <command> [params] <crlf>
<tags>          ::= <tag> [';' <tag>]*
<tag>           ::= <key> ['=' <escaped_value>]
<key>           ::= [ <client_prefix> ] [ <vendor> '/' ] <key_name>
<client_prefix> ::= '+'
<key_name>      ::= <non-empty sequence of ascii letters, digits, hyphens ('-')>
<escaped_value> ::= <sequence of zero or more utf8 characters except NUL, CR, LF, semicolon (`;`) and SPACE>
<vendor>        ::= <host>
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

Copyright © 2012-2014 Alexey Sokolov <alexey-irc@asokolov.org>

Copyright © 2012 Stéphan Kochen <stephan@kochen.nl>

Copyright © 2012 Kyle Fuller <inbox@kylefuller.co.uk>

Copyright © 2016 Kiyoshi Aman <kiyoshi.aman@gmail.com>

Copyright © 2016-2019 James Wheare <james@irccloud.com>

Unlimited redistribution and modification of this document is allowed provided that the above copyright notice and this permission notice remains intact.
   

     
          Introduction 
     
Message tags are a mechanism for adding additional metadata on a per-message basis. This is achieved via an extension to the protocol message format, enabled via capability negotiation.

Tags are simple keys that MAY have optional string data as values.

Tagged messages can be sent by both servers and clients. The usage of individual tags are specified in their own documents.
     
          Format 
     
The message pseudo-BNF, as defined in RFC 1459, section 2.3.1 is extended as follows:

The ordering of tags is not meaningful.

Individual tag keys MUST only be used a maximum of once per message. Implementations receiving messages with more than one occurrence of a tag key name SHOULD disregard all but the final occurrence.

Implementations MUST treat tag key names as case-sensitive opaque identifiers and MUST NOT perform any validation that would reject the message if an invalid tag key name is used. This allows future modifications to the tag key name format.

Tag values MUST be encoded as UTF8. This ensures a shared interoperable baseline for data exchange. If tag values are encountered that cannot be decoded as UTF8, implementations MAY drop the value entirely but SHOULD NOT substitute replacement bytes in place of invalid data, which can result in collisions.

Implementations MUST interpret empty tag values (e.g. `foo=`) as equivalent to missing tag values (e.g. `foo`). Specifications MUST NOT differentiate meaning between tags with empty and missing values. Implementations MAY normalise tag values by converting the empty form to the missing form, but MUST NOT convert values from missing to empty, to prevent size limit issues.
     
### 
          Escaping values 
     

The mapping between characters in tag values and their representation in `<escaped value>` is defined as follows:

   
     Character | 
     Sequence in `<escaped value>` | 
   

 
 
   
     `;` (semicolon) | 
     `\:` (backslash and colon) | 
   

   
     `SPACE` | 
     `\s` | 
   

   
     `\` | 
     `\\` | 
   

   
     `CR` | 
     `\r` | 
   

   
     `LF` | 
     `\n` | 
   

   
     all others | 
     the character itself | 
   

 

This escape format is space efficient, and ensures that message parts can easily be split on spaces and semi-colons before further parsing.

If a lone `\` exists at the end of an escaped value (with no escape character following it), then there
SHOULD be no output character. For example, the escaped value `test\` should unescape to `test`. If a
`\` exists with no valid escape character (for example, `\b`), then the invalid backslash SHOULD be
dropped. For example, `\b` should unescape to just `b`.
     
          Capabilities 
     
Tags are enabled via capability negotiation. Clients and servers that negotiate a capability that uses tags MUST support the full tag format above.

The following capabilities implicitly depend on the tag format:

 
- `account-tag`
 
- `server-time`
 
- `batch`

But there is also a generic capability for negotiating tag usage.

 
- `message-tags`

     
### 
          `message-tags` capability 
     

The `message-tags` capability allows clients to indicate support for
receiving any well-formed tag, whether or not it is recognised or used. It also frees servers from having to filter individual message tags for each client response.

The `message-tags` capability is the only guarantee that an implementation supports the full tag format. Following the robustness principle, implementations that use tags MUST support the full message tag format. However, implementations SHOULD NOT assume support for all tags when an individual tag capability is negotiated.

This capability enables the use of client-only tags and the `TAGMSG` command, described below.

Clients requesting this capability indicate that they are capable of parsing all well-formed tags, even if they don’t handle them specifically.

Servers advertising this capability indicate that they are capable of parsing
any tag received from a client, with or without the client-only prefix.
     
### 
          Client-only tags 
     

Client-only tags are tags normally sent by clients that servers MUST attach as-is
to any relevant message relayed to other clients. A client-only tag is prefixed
with a plus sign (`+`). Servers MAY send client-only tags that weren’t provided explicitly by the client.

The client-only tag prefix allows servers to safely relay untrusted client tags,
keeping them distinct from unprefixed tags that carry verified meaning.

Client-only tags MUST be relayed on `PRIVMSG`, `NOTICE` and `TAGMSG` messages, and MAY be relayed on other messages.

Any server-sent tags attached to messages MUST be included before client-only
tags to prevent them from being pushed outside of the byte limit.

The expected client behaviour of individual client-only tags are defined
in separate specifications.

This means client-only tags that aren’t specified in the IRCv3 extension registry MUST
use a vendor prefix and SHOULD be submitted to the IRCv3 working group for consideration
if they are appropriate for more widespread adoption. See Rules for naming message tags.

Client-only tags are intended to replace the use of future CTCP commands.

Servers MAY apply moderation to client-only tags using existing or newly specified modes or configuration. See the RPL_ISUPPORT Tokens section for further information.
     
### 
          The `TAGMSG` tag-only message 
     

A new message command `TAGMSG` is defined for sending messages with tags but no text content.
This message MUST be delivered to targets in the same way as `PRIVMSG` and `NOTICE`
messages. This means for example, honouring channel membership, modes,
`echo-message`,
`STATUSMSG`
prefixes, etc.

Servers MUST NOT deliver `TAGMSG` to clients that haven’t negotiated the message tags capability.

See `PRIVMSG` in RFC2812 for more details on replies and examples.

Clients that receive a `TAGMSG` command MUST NOT display them in the message history by default. Display guidelines are defined in the specifications of tags attached to the message.
     
          Rules for naming message tags 
     
Full tag names, including any vendor prefixes MUST be treated as an opaque identifier.

There are three tag namespaces:
     
### 
          Vendor-Specific 
     

Names which contain a slash character (`/`) designate a vendor-specific tag namespace.
These names are prefixed by a valid DNS domain name.

For example: `znc.in/server-time`.

In cases where the prefix contains non-ASCII characters, punycode MUST be used,
e.g. `xn--e1afmkfd.org/foo`.

Vendor-Specific tags should be submitted to the IRCv3 working group for consideration.
     
### 
          Drafts 
     

The `draft/` vendor namespace may be used when the working group is considering tag specifications.
However, vendor names should be preferred.

While tags are in draft status, they may need to be given a new identifier, to prevent
implementation compatibility issues. When updating a draft tag key name, the
typical method is to add `-0.x` to the name, where `x` is a version number. For example:
`draft/foo` would become `draft/foo-0.2`, and so on.
     
### 
          Standardized 
     

A non-prefixed global namespace of reserved names for which a corresponding document exists in the IRCv3 Extension Registry.

The IRCv3 Working Group reserves the right to reuse names which have not been submitted
to the registry. If you do not wish to submit your tag then you MUST use a vendor-specific
name (see above).
     
          Size limit 
     
The size limit for message tags is 8191 bytes, including the leading `'@'` (0x40) and trailing space `' '` (0x20) characters. The size limit for the rest of the message remains unchanged at 512 bytes.

This limit is separated between tags added by the server and tags sent by the client. This prevents servers from overflowing the overall limit by adding tags to a client message sent within the allowed limit.

In the following description, **tag data** describes the bytes between the leading and trailing tag separators mentioned above.

Clients MUST NOT send messages with tag data exceeding 4094 bytes, this includes tags with or without the client-only prefix.

Servers MUST NOT add tag data exceeding 4094 bytes to messages.

Servers MUST reply with the `ERR_INPUTTOOLONG` (`417`) error numeric if a client sends a message with more tag data than the allowed limit. Servers MUST NOT truncate tags and MUST always reject lines that exceed this limit.

If a server sends a message with more tag data than the allowed limit, clients MAY ignore the message.
     
### 
          RPL_ISUPPORT Tokens 
     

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

     
          Security considerations 
     
Client-only tags should be treated as untrusted data. They can contain any value and
clients cannot assume servers validate them in any way. The server MAY unescape tag values
after receiving data and escape those values before sending them out.

Tags without the client-only prefix MUST be removed by the server before being relayed
with any message to another client.

Some specifications may involve servers accepting client-sent tags without
the client-only prefix. These specifications MUST define a process to be performed by the server
on these tags prior to their removal.
     
          Client implementation considerations 
     
There is no guarantee that other clients will support or display the client-only
tags they receive, so these tags should only be used to enhance messages with non-critical
information. Messages should still make sense to clients with no support for tags.
     
          Moderation considerations 
     
This section is non-normative.

Moderation tools available to channel and network operators typically operate on message
text and sender information only. To avoid abusive content being sent in client-only tags,
servers, services and management bot implementations may wish to enable moderation features
that act on tag content as well.
     
          Examples 
     
This section is non-normative. The tags used in these examples may or may not have a specified meaning elsewhere.

A message with 0 tags:

A message sent by the server with 3 tags:

 
- 
   standardized tag `aaa` with value `bbb`
 
 
- 
   standardized tag `ccc` with no value
 
 
- 
   tag `ddd` specific to software of `example.com` with value `eee`
 

A message sent by a client with the `example-tag` tag:

A message sent by a client with the `+example-client-tag` client-only tag:

In this example

 
- The user `nick!user@example.com` shares a URL in a channel (without tags)
 
- The bot `url_bot!bot@example.com` responds with the URL title in the message body and the favicon URL included as the value of the `+icon` client-only tag:

The server sends these messages:

An example of a vendor-prefixed client-only tag:

A client-only tag `+example` with a value containing valid raw and escaped characters:

 
- Raw value: `raw+:=,escaped; \`
 
- Escaped value: `raw+:=,escaped\:\s\\`

In this example, plus signs, colons, equals signs and commas are transmitted raw in tag values; while semicolons, spaces and backslashes are escaped.

A `TAGMSG` sent by a client with the `+example-client-tag` client-only tag:

A `TAGMSG` sent by a client to channel ops with a client-only tag and `STATUSMSG` prefix:

A `TAGMSG` sent to a channel with `labeled-response` and client-only tags. The message is returned by the server with a `msgid` tag via labeled `echo-message` to the originating client and as normal to other clients in the channel.

A `TAGMSG` sent by a client with tags that exceed the size limit. The message is rejected by the server with an `ERR_INPUTTOOLONG` (`417`) error numeric. `[...]` is used to represent tags omitted for readability.

A `TAGMSG` sent by a client with an un-prefixed tag that has no specified behaviour. The server removes the tag before relaying the message

     
          Errata 
     
Previous versions of this spec did not explicitly state that tag names are case-sensitive, though it was implied by their “opacity”

Previous versions of this spec did not specify that the full tag name MUST be parsed as
an opaque identifier. This was added to improve client resiliency.

Previous versions of this spec did not specify how to handle trailing backslashes with
no escape character. This was added to help consistency across implementations.

Previous versions of this spec did not specify how to handle invalid escapes. This was
clarified to help consistency across implementations.

Previous versions of this spec did not specify the difference between empty and missing
tag values.

Previous versions of this spec did not specify the UTF8 encoding for tag values

Previous versions of this spec did not define the `CLIENTTAGDENY` `RPL_ISUPPORT` token and were unclear about moderation allowances for client-only tags.

Software supporting message-tags: briskd, Ergo, IRCCloud Teams, InspIRCd, ircu2, Solanum, UnrealIRCd, AdiIRC, bIRC, catgirl, Circe, glirc, Halloy, IRCafe, Irssi, Mango, mIRC, Quassel, senpai, WeeChat, xC, ZoiteChat, gamja, IRCCloud, Kiwi IRC, The Lounge, Tubes, PIRC.pl web client, Obby, jWebIRC, CoreIRC, Goguma, Quasseldroid, IRCCloud (as Server), KiwiBNC (as Server), KiwiBNC (as Client), pounce (as Server), pounce (as Client), soju (as Server), soju (as Client), ZNC (as Server), ZNC (as Client), BitBot, Eggdrop, Limnoria, Sopel (ex Willie), girc, irc-framework, ircrobots, Kitteh IRC Client Library, pydle, Biboumi, Heisenbridge (bouncer mode), j2i, Matrix2051

### 使用例

```
   Command: TAGMSG
Parameters: <msgtarget>
```

```
<server_max>   (4096)  :: '@' <tag_data 4094> ' '
<client_max>   (4096)  :: '@' <tag_data 4094> ' '
<combined_max> (8191)  :: '@' <tag_data 4094> ';' <tag_data 4094> ' '
```

```
417    ERR_INPUTTOOLONG
      ":Input line was too long"
```

### 関連項目

- TAGMSG コマンド（コマンド）
- CLIENTTAGDENY パラメータ（ISUPPORT パラメータ）
- CAP: message-tags（CAP 能力）

---

## Metadata
<!-- slug: ext-extensions-metadata -->
**分類:** IRCv3 拡張仕様
**仕様URL:** https://ircv3.net/specs/extensions/metadata
**出典:** IRCv3: Metadata https://ircv3.net/specs/extensions/metadata

### 書式

```
capability ::= 'metadata' ['=' tokens]
tokens     ::= token [',' token]*
token      ::= key ['=' value]
key        ::= <sequence of one or more a-z0-9_./->
value      ::= <utf8>
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

Copyright © 2012 Kiyoshi Aman <kiyoshi.aman@gmail.com>

Copyright © 2015-2016 Attila Molnar <attilamolnar@hush.com>

Copyright © 2018 James Wheare <james@irccloud.com>

Copyright © 2021 Daniel Oaks <daniel@danieloaks.net>

Copyright © 2022 Valerie Pond <v.a.pond@outlook.com>

Copyright © 2022-2023 Val Lorentz <progval+ircv3@progval.net>

Unlimited redistribution and modification of this document is allowed provided that the above copyright notice and this permission notice remains intact.

This specification is a work-in-progress and may have major incompatible changes without warning.

This specification may change at any time and we do not recommend implementing it in a production environment.
   

     
          Notes for implementing work-in-progress version 
     
This is a work-in-progress specification.

Software implementing this work-in-progress specification MUST NOT use the
unprefixed `metadata-2` capability name.
Instead, implementations SHOULD use the `draft/metadata-2` capability name to be interoperable with other
software implementing a compatible work-in-progress version.

The final version of the specification will use an unprefixed capability name.
     
          Introduction 
     
It is useful to associate metadata with one’s IRC presence, e.g. to make one’s homepage or non-IRC contact details more discoverable.
There are several mechanisms for doing this, but they normally rely on the presence of services and aren’t really suitable for transient metadata like a user’s current location.

This feature lays out a command that can be used to set metadata, and a message that can be used to receive metadata updates from the server.
     
          Concepts 
     
Clients and channels can both contain metadata. Metadata acts as a key:value store (for example, the `display-name` key on a user, or the `url` key on a channel).

Clients can set/delete metadata on themselves, and on channels they administer. Privileged users (e.g. network admins) may be able to set certain metadata on other users, and set special keys on themselves or channels.

Server administrators can setup lists of allowed or blocked keys, and may also restrict the setting/viewing of keys depending on whether the user is an admin, what kind of admin they are, etc (see the `Visibility` field).

On joining a server, clients have to configure their ‘metadata key subscriptions’. This is a list of which keys the client understands and wants to get updates about (for example, they may subscribe to a `status` key if they support user-set statuses). By default, this subscription list is empty.

When metadata is updated, users who have subscribed to the changed key will receive a `METADATA` message notifying them of the change.

For channel metadata, this applies only to subscribers who are members of the updated channel. For user metadata, this applies only to subscribers who either share a channel with the updated user or are monitoring them.

On joining a channel, users will get the channel’s current metadata sent to them with `METADATA` messages, and get the same information for all users who are in the channel. Specifically, they get that information for the keys they are subscribed to. The server may also tell them to request that information at a later time.
     
          Relation with other specifications 
     
This specification depends on the `batch` capability which MUST be negotiated to use `draft/metadata-2`. The order of capability negotiation is not significant and MUST NOT be enforced.

This specification also uses the standard replies framework.

Clients MUST NOT request both `metadata-notify` and `draft/metadata-2`. Servers MUST NOT accept these requests either.
     
          `draft/metadata-2` Capability 
     
The `draft/metadata-2` capability indicates that a server supports metadata, and provides any limits and information about the system that clients must be aware of. Clients MUST request this capability in order to receive `METADATA` notifications.

The ABNF format of the `metadata` capability is:

These are the defined tokens:

 
- `before-connect`: if present, indicates the server supports `METADATA` commands during connection registration
 
- `max-subs`: the maximum number of keys a client is allowed in its subscription list. See the `SUB` subcommand for more details.
 
- `max-keys`: the maximum number of keys a client is allowed to set on its own nickname.
 
- `max-value-bytes`: the maximum size of values a client is allowed to set. Servers MAY send longer values.

Clients MUST silently ignore any unknown tokens.
     
          Keys and Values 
     
Key names are restricted to the ranges `a-z`, `0-9`, and `_./-`. The empty string is an invalid value.

Values can take any form, but MUST be encoded using UTF-8. The empty string is a valid value.

The expected handling of individual metadata keys SHOULD be defined and listed in the IRCv3 extension registry.
     
          Batch types 
     
This specification adds the `metadata` and `metadata-subs` batch types.

The `metadata` batch type MUST be sent to clients under the following circumstances:

 
- To enclose 0 or more `761 RPL_KEYVALUE` responses to `METADATA GET` or `METADATA LIST`
 
- To enclose 0 or more `METADATA` commands in response to `METADATA SYNC`
 
- To enclose 0 or more `METADATA` commands in response to a metadata-capable client completing connection registration and receiving its own metadata

It takes one parameter and clients MUST ignore extra parameters. This parameter contains the target for which the metadata was requested, allowing the client to correctly process empty batches. Since a batch sent in response to `METADATA SYNC` on a channel may contain metadata on users as well as the channel itself, clients MUST NOT assume that all metadata in the batch applies to the entity referenced in the batch parameter.

The `metadata-subs` batch type MUST be sent to clients in response to the `SUBS` subcommand, to enclose 0 or more `772 RPL_METADATASUBS` replies. It takes no parameters and clients MUST ignore any parameters sent.
     
          Notifications 
     
Clients can either be subscribed to a key, or not subscribed to it. By default, clients are not subscribed to any keys. They can subscribe and unsubscribe from keys using the `SUB` and `UNSUB` subcommands. The server MUST allow clients to subscribe to any valid keys, including privileged keys the client cannot access at the time of subscription.

The client will receive `METADATA` messages about the keys they are subscribed to. They can also use the `GET` and `LIST` subcommands to receive information about keys they are not subscribed to.

Clients automatically receive metadata updates for:

 
- themselves (excluding changes they make themselves)
 
- channels they are joined to,
 
- other clients in the channels they are joined to, and
 
- users they are currently monitoring.

Servers MUST reply to erroneous requests using Standard Replies

If a channel/user the client is receiving updates for changes one of the keys the client is subscribed to, they will receive a `METADATA` message notifying them of the change. Clients MAY also receive metadata notifications for keys they have not subscribed to, or even when they have not subscribed to any keys.

Here are additional cases where clients will receive `METADATA` messages:

 
- If the `metadata` capability was negotiated during connection registration, clients receive their current metadata (any metadata stored by the server or by services, plus any metadata set by the client during connection registration via `before-connect`) in a `metadata` batch with their own nick as target as part of the registration burst, i.e. before `RPL_ENDOFMOTD` or `ERR_NOMOTD`. If none exists, the server MUST send an empty batch instead.
 
- When subscribing to a key, clients SHOULD receive the current value of that key for channels/users they are receiving updates for.
 
- Clients SHOULD receive the current values of keys they are subscribed to when they `MONITOR` a user, or when one of their monitored users comes online.

     
          Postponed synchronization 
     
If the client joins a large channel, or the client is already on some channels and enables the `metadata` capability, the server may not be able to send the client all current metadata for their targets.

In this case, the server MUST respond with a `RPL_METADATASYNCLATER` numeric instead of propagating the current metadata of the targets. This numeric indicates that the specified target has some metadata set that the client SHOULD request synchronization of at a later time.

The client can use the `SYNC` subcommand to request the sync of metadata for the given target. If the `[<RetryAfter>]` is given, the client SHOULD wait at least that many seconds before sending the sync request.
     
          METADATA server message 
     
Clients that request the `metadata` capability MUST be able to handle incoming `METADATA` messages. After negotiating this capability, servers MAY send this message to clients at any time.

The format of the `METADATA` server message is:

`Target` is a valid nickname or channel name.

`Key` is a valid key name

`Visibility` is an asterisk (`*`) for keys visible to everyone, or an implementation-defined value which describes the key’s visibility status; for instance, it MAY be a permission level or flag. (TODO should we define a prefix like STATUSMSG for this value?)

`Value` is a UTF-8 encoded value.
     
          METADATA client command 
     

`Target` is a valid nickname or channel name. Clients SHOULD use the asterisk symbol (`*`) when targeting their own nickname.

`Subcommand` is one of the subcommands listed below. The allowed params are described in each subcommand description.

Clients MAY use this command during connection registration if the server advertises the `before-connect` token. Clients that have not completed connection registration MUST use `*` to target themselves, since they have not been assigned a nickname, even if they sent a `NICK` command.
     
### 
          METADATA GET 
     

This subcommand lets clients lookup keys on the given target.

Multiple keys may be given.

The response will be a `metadata` batch containing:

 
- `RPL_KEYVALUE`
 
- `RPL_KEYNOTSET`
 
- `FAIL METADATA KEY_INVALID`

for every key in order.

Servers MAY replace metadata which is considered not visible for the requesting user, with `RPL_KEYNOTSET` or with `FAIL METADATA KEY_NO_PERMISSION`.

*Failures*: `KEY_INVALID`, `KEY_NO_PERMISSION`
     
### 
          METADATA LIST 
     

This subcommand lists all of the target’s currently-set metadata keys along with their values.

If the target is valid, the response is a `metadata` batch containing zero or more `RPL_KEYVALUE` events.
If the target is not valid, ONLY a `FAIL METADATA INVALID_TARGET` reply is sent.

Servers MAY omit metadata which is considered not visible for the requesting user, or replace it with `FAIL METADATA KEY_NO_PERMISSION` within the batch.

*Failures*: `FAIL METADATA KEY_NO_PERMISSION`.
     
### 
          METADATA SET 
     

This subcommand sets the key on the target to the given value. If no value is given, the key is removed.

If the key is invalid, the server responsds with `FAIL METADATA KEY_INVALID` and fails the request.

If the key is valid, but not set, and the client tries to remove the key, the server responds with `FAIL METADATA KEY_NOT_SET` and fails the request.

If the user cannot set keys on the given target, the server responds with `FAIL METADATA KEY_NO_PERMISSION` and fails the request.

Servers MAY respond to certain keys considered not settable by the requesting user, or otherwise disallowed by the server, with `FAIL METADATA KEY_NO_PERMISSION` and fail the request.

Servers MAY respond with `FAIL METADATA RATE_LIMITED` and fail the request. When a client receives `FAIL METADATA RATE_LIMITED`, it SHOULD retry the `METADATA SET` request at a later time. If the `FAIL METADATA RATE_LIMITED` event contains the `<RetryAfter>` parameter, the parameter value MUST be a positive integer indicating the minimum number of seconds the client should wait before retrying the request.

If the request is successful, the server carries out the requested change and responds with one `RPL_KEYVALUE` event, representing the new value if any, or `RPL_KEYNOTSET` if no value is set.
This new value MAY differ from the one sent by the client.

*Failures*: `FAIL METADATA LIMIT_REACHED`, `FAIL METADATA KEY_INVALID`, `FAIL METADATA KEY_NO_PERMISSION`, `FAIL METADATA RATE_LIMITED`, `FAIL METADATA KEY_NOT_SET`, `FAIL METADATA VALUE_INVALID`
     
### 
          METADATA CLEAR 
     

This subcommand removes all metadata from the target, equivalently to using `METADATA SET` on all currently-set keys with no value.

If the user cannot clear keys on the given target, the server responds with `FAIL METADATA KEY_NO_PERMISSION` with an asterisk (`*`) in the `<Key>` field and fails the request.

Servers MAY omit certain keys which are considered not settable by the requesting user, or respond with `FAIL METADATA KEY_NO_PERMISSION` for each of those keys.

If the request is successful, the server responds with a `metadata` batch containing one `RPL_KEYNOTSET` event per cleared key, and failure messages if any.

*Failures*: `FAIL METADATA KEY_NO_PERMISSION`
     
### 
          METADATA SUB 
     

This subcommand lets clients subscribe to updates for the given keys.

The server MUST process each key in order, as the client uses this order to determine which keys they were and were not able to subscribe to. Clients SHOULD send keys in order of preference.

The server processes each key in order, and:

 If the client has subscribed to too many keys, the server does not process any further keys in the subcommand. The `<key>` parameter of the `FAIL METADATA TOO_MANY_SUBS` reply MUST be this first key that the client could not subscribe to (so the client knows all keys sent after that one were not processed).

If the client successfully subscribes to a key, or is already subscribed to a requested key, that key MUST appear in a `RPL_METADATASUBOK` reply numeric.

If the key’s name is invalid, the server sends a `FAIL METADATA KEY_INVALID` reply to the client and continues processing keys.

If the client does not have permission to view a given key, the server sends a `FAIL METADATA KEY_NO_PERMISSION` reply to the client and continues processing keys. However, the subscription MUST still be successful, and that key MUST appear in a `RPL_METADATASUBOK` reply numeric. In this case, the `FAIL METADATA KEY_NO_PERMISSION` reply serves as a warning indicating that the client will not receive `METADATA` messages about this key unless it gains the necessary (implementation defined) privileges later.

Once the server is finished processing keys, it responds with:

 
- zero or more of this numeric in any order: `RPL_METADATASUBOK`,
 
- zero or more of these standard reply codes: `FAIL METADATA KEY_INVALID`, `FAIL METADATA KEY_NO_PERMISSION`
 
- and MAY respond with one `FAIL METADATA TOO_MANY_SUBS` reply.

     
### 
          METADATA UNSUB 
     

This subcommand lets clients unsubscribe from updates for the given keys.

Servers process the given keys, and:

 If the client successfully unsubscribes from a key, or is not subscribed to a requested key, that key MUST appear in a `RPL_METADATAUNSUBOK` reply numeric.

If the key’s name is invalid, the server sends a `FAIL METADATA KEY_INVALID` reply to the client and continues processing keys.

Once the server is finished processing keys, it responds with:

 
- zero or more of this numeric in any order: `RPL_METADATAUNSUBOK`
 
- zero of more of this standard reply: `FAIL METADATA KEY_INVALID`

     
### 
          METADATA SUBS 
     

This subcommand returns which keys the client is currently subscribed to.

The server responds with a `metadata-subs` batch containing zero or more `RPL_METADATASUBS` numerics. The server MAY return the keys in any order. The server MUST NOT list the same key multiple times in a response to this subcommand.
     
### 
          METADATA SYNC 
     

Clients use this subcommand to receive all subscribed metadata from the given target. If the target is a channel, it also syncs the metadata for all other users in that channel.

If the sync cannot be performed at this time (due to load or other implementation-defined details), the server responds with a `RPL_METADATASYNCLATER`. If the sync can be performed, the server responds with a `metadata` batch containing zero or more METADATA events.

For details, please see the postponed synchronization section.
     
          Standard Replies 
     
The following Standard Replies codes are defined with these parameters:

   
     Code | 
     Parameters | 
   

 
 
   
     `INVALID_TARGET` | 
     `<Target> :invalid metadata target` | 
   

   
     `KEY_INVALID` | 
     `<InvalidKey> :invalid key` | 
   

   
     `SUBCOMMAND_INVALID` | 
     `<SubCommand> :invalid subcommand` | 
   

   
     `KEY_NO_PERMISSION` | 
     `<Target> <Key> :permission denied` | 
   

   
     `KEY_NOT_SET` | 
     `<Target> <Key> :key not set` | 
   

   
     `LIMIT_REACHED` | 
     `<Target> :metadata limit reached` | 
   

   
     `RATE_LIMITED` | 
     `<Target> <Key> <RetryAfter> :too many changes` | 
   

   
     `TOO_MANY_SUBS` | 
     `<Key> :too many subscriptions` | 
   

   
     `VALUE_INVALID` | 
     `:value is too long or not UTF8` | 
   

 

Reference table of Standard Replies codes and the `METADATA` subcommands or any other commands that produce them:

   
     Code | 
     GET | 
     LIST | 
     SET | 
     CLEAR | 
     SUB | 
     UNSUB | 
     SUBS | 
     SYNC | 
     Other | 
   

 
 
   
     `INVALID_TARGET` | 
     * | 
     * | 
     * | 
     * | 
     * | 
     * | 
     * | 
     * | 
       | 
   

   
     `KEY_INVALID` | 
     * | 
       | 
     * | 
       | 
     * | 
     * | 
       | 
       | 
       | 
   

   
     `VALUE_INVALID` | 
       | 
       | 
     * | 
       | 
       | 
       | 
       | 
       | 
       | 
   

   
     `SUBCOMMAND_INVALID` | 
       | 
       | 
       | 
       | 
       | 
       | 
       | 
       | 
     * | 
   

   
     `KEY_NO_PERMISSION` | 
     * | 
     * | 
     * | 
       | 
     * | 
     * | 
       | 
       | 
       | 
   

   
     `KEY_NOT_SET` | 
       | 
       | 
     * | 
       | 
       | 
       | 
       | 
       | 
       | 
   

   
     `LIMIT_REACHED` | 
       | 
       | 
     * | 
       | 
       | 
       | 
       | 
       | 
       | 
   

   
     `RATE_LIMITED` | 
       | 
       | 
     * | 
       | 
       | 
       | 
       | 
       | 
       | 
   

   
     `TOO_MANY_SUBS` | 
       | 
       | 
       | 
       | 
     * | 
       | 
       | 
       | 
       | 
   

 

Each subcommand section describes the reply and error numerics it expects from the server, but here are brief descriptions of numerics that are used for multiple subcommands:
     
### 
          Examples 
     

 
- `FAIL METADATA TARGET_INVALID ExampleUser!lol :Invalid target.` when a client refers to an invalid target.
 
- `FAIL METADATA KEY_INVALID %key% :That is not a valid key.` when a client refers to an invalid key.
 
- `FAIL METADATA KEY_NO_PERMISSION %target% %key% :You do not have permission to set %key% on %target%` when a client attempts to access or set a key on a target when they lack sufficient permission.
 
- `FAIL METADATA SUBCOMMAND_INVALID destr0y :Invalid subcommand.` when a client calls a `METADATA` subcommand which is not defined.

     
          Numerics 
     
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

     
### 
          `RPL_WHOISKEYVALUE` numeric 
     

When a user with the capability enabled runs `WHOIS` on a user with metadata set, a subset of that metadata MAY be sent with `RPL_WHOISKEYVALUE` numerics.
     
          Examples 
     
All examples begin with the client not being subscribed to any keys.
     
### 
          Capability Examples 
     

     
#### 
          Capability value in `CAP LS` 1 
     

     
#### 
          Capability value in `CAP LS` 2 
     

     
### 
          METADATA command examples 
     

     
#### 
          Setting metadata on self 
     

     
#### 
          Setting metadata on self, but the limit has been reached 
     

     
#### 
          Setting metadata on another user, without permission 
     

     
#### 
          Setting metadata on channel 
     

     
#### 
          Setting metadata on an invalid target 
     

     
#### 
          Setting metadata with an invalid key 
     

     
#### 
          Server rate-limits setting metadata and provides a RetryAfter value 
     

     
#### 
          Server rate-limits setting metadata with no RetryAfter value 
     

Thought: A non-normative retry value helps against automated spam while still being descriptive for the end-user.
     
### 
          METADATA message examples 
     

     
#### 
          External server sets metadata on a user 
     

     
#### 
          User sets metadata on a channel 
     

     
### 
          External server updates metadata on a channel 
     

     
### 
          Listing and Viewing Metadata Examples 
     

     
#### 
          Listing metadata, with an implementation-defined visibility field 
     

     
#### 
          Getting several metadata keys from a user 
     

     
#### 
          Client joins a channel and syncs metadata immediately 
     

     
#### 
          Client joins a channel and but needs to sync metadata later 
     

To-do: Think of a better sync-later flow

Client joins channel:

Client waits 4 seconds:

Client waits 6 more seconds:

     
### 
          Subscription Examples 
     

     
#### 
          Basic subscriping and unsubscribing 
     

     
#### 
          Multiple `RPL_METADATASUBOK` numerics in reply to `METADATA SUB` 
     

     
#### 
          Invalid key name in reply to subscription 
     

     
#### 
          “Subscribed to too many keys” error in reply to subscription 1 
     

The client first successfully subscribes to some keys and later it tries to subscribe to some more keys, unsuccessfully.

     
#### 
          “Subscribed to too many keys” error in reply to subscription 2 
     

This is like the previous case, except when the second METADATA SUB happens the server accepts the first 2 keys (`email`, `city`) but not the rest (`country`, `bar`, `baz`).

     
#### 
          “Subscribed to too many keys” error in reply to subscription 3 
     

In this case, the client is trying to subscribe to a key that it is already subscribed to (`website`), but the key is not processed because the limit imposed by the server on the number of subscribed keys is reached before the `website` key is processed by the server.
The client, however, successfully subscribes to the `foo` key which was also in the second request, but it appeared before the `website` key.

     
#### 
          Querying the list of subscribed keys 1 
     

The server replies with a single `RPL_METADATASUBS` (`772`) numeric.

     
#### 
          Querying the list of subscribed keys 2 
     

The server replies with multiple `RPL_METADATASUBS` (`772`) numerics.

     
#### 
          Empty list of subscribed keys 
     

In this case, there are no `RPL_METADATASUB` numerics sent.

     
#### 
          Unsubscribing 
     

     
#### 
          Subscribing to the same key multiple times 1 
     

     
#### 
          Subscribing to the same key multiple times 2 
     

The client (erroneously) subscribes to the same key twice in the same command.
The server is free to include the key being subscribed to in the `RPL_METADATASUBOK` (`770`) numeric once or twice.

In both cases, the key will only appear once in the reply to a following `METADATA SUBS` command.

Once:

Twice:

     
#### 
          Unsubscribing from a non-subscribed key 1 
     

     
#### 
          Unsubscribing from a non-subscribed key 2 
     

The client (erroneously) unsubscribes from the same key twice in the same command.
The server is free to include the key being unsubscribed from in the `RPL_METADATAUNSUBOK` numeric once or twice.

Once:

Twice:

     
#### 
          Subscribing to a key which requires privileges but without privileges 
     

     
#### 
          Subscribing to invalid keys and a key which requires privileges but without privileges 
     

     
### 
          Setting keys and subscribing with `before-connect` 
     

     
### 
          Non-normative examples 
     

The following examples describe how an implementation might use certain features.
Unlike previous examples, they are in no way intended to guide implementations’ behaviour.
     
#### 
          Notification for a user becoming an operator: 
     

     
### 
          Client implementation considerations 
     

*This section is not normative*

While this is true of any batch, clients should take particular care not to pause processing of other messages while a `metadata` batch is open.
As these batches can be potentially large, servers are likely to produce them asynchronously in order to avoid freezing delivery of more important messages.

As servers may rewrite values set by clients with `METADATA SET`, clients should check the response before storing it in any local cache.
     
### 
          Differences between this specification and `metadata-notify` 
     

*This section is not normative*

This specification replaces an earlier deprecated `metadata-notify` specification, by adding the following incompatible changes:

 
- The `metadata-notify` cap subscribed you to all keys. With the addition of explicit `SUB` and `UNSUB` subcommands, this is no longer the case.
 
- Rate limiting protocol mechanics.
 
- Support for delayed synchronization and `METADATA SYNC`.
 
- Moved `ERR_*` replies to Standard Replies format
 
- The `RPL_KEYNOTSET(766)` numeric replaces the `ERR_NOMATCHINGKEY` numeric in previous versions. It is no longer an error response and has a different meaning. For the error response see the `KEY_NOT_SET` standard reply.
 
- The numerics `RPL_METADATASUBOK(770)`, `RPL_METADATAUNSUBOK(771)`, `RPL_METADATASUBS(772)` changed from using a space separated final parameter `:<Key1> [<Key2> ...]` to a list of individual parameters `<Key1> [<Key2> ...]`.
 
- Use of batch instead of `RPL_METADATAEND` in situations where more than one `RPL_KEYVALUE` is sent.
 
- Non-standard keys should now use a vendor prefix

     
          Errata 
     

 
- A previous version of this specification sent `RPL_KEYVALUE` as the response to `METADATA CLEAR`. This was changed to `RPL_KEYNOTSET` to simplify client processsing.

   Software supporting Metadata: briskd, Ergo, bIRC, Halloy, Mango, IRCCloud, Tubes, Obby, Goguma, soju (as Server)

### 使用例

```
METADATA <Target> <Key> <Visibility> <Value>
```

```
METADATA <Target> <Subcommand> [<Param 1> ... [<Param n>]]
```

```
METADATA <Target> GET key1 key2 ...
```

### 関連項目

- METADATA コマンド（コマンド）
- RPL_WHOISKEYVALUE (760)（numeric 応答）
- RPL_KEYVALUE (761)（numeric 応答）
- RPL_KEYNOTSET (766)（numeric 応答）
- RPL_METADATASUBOK (770)（numeric 応答）
- RPL_METADATAUNSUBOK (771)（numeric 応答）
- RPL_METADATASUBS (772)（numeric 応答）
- RPL_METADATASYNCLATER (774)（numeric 応答）
- CAP: draft/metadata-2（CAP 能力）

---

## Monitor
<!-- slug: ext-extensions-monitor -->
**分類:** IRCv3 拡張仕様
**仕様URL:** https://ircv3.net/specs/extensions/monitor
**出典:** IRCv3: Monitor https://ircv3.net/specs/extensions/monitor

### 書式

```
:<server> 730 <nick> :target[!user@host][,target[!user@host]]*
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

Copyright © 2004-2015 Lee Hardy <lee@leeh.co.uk>

Copyright © 2013-2015 Kiyoshi Aman <kiyoshi.aman@gmail.com>

Copyright © 2015 William Pitcock <nenolod@dereferenced.org>

Unlimited redistribution and modification of this document is allowed provided that the above copyright notice and this permission notice remains intact.

A protocol for notification of when clients become online/offline
     
          Introduction 
     
Currently, `ISON` requests by clients use a large amount of bandwidth.  It is
expected that it is more efficient for this to be done by the server at the 
expense of cpu cycles.  This specification deprecates both the `ISON` and
legacy `WATCH` extensions.
     
### 
          `WATCH` vs. `MONITOR` 
     

The `WATCH` implementation suffers from quite a few problems. First, the
implementation of the `WATCH` command is non-standard, and differs between
different vendor implementations of the `WATCH` command.

The `MONITOR` extension enhances the legacy `WATCH` command by providing
documented, standardized, `ISON` style notifications instead of one numeric
per watch-list entry as with `WATCH`. Further, the `MONITOR` implementation
is allowed to multicast notifications to every client which has a subscription
to a target whom is subject to a state change. The `MONITOR` implementation
also enhances user privacy by disallowing subscription to hostmasks,
allowing users to avoid nick-change stalking.
     
          `MONITOR` Command 
     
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
     
### 
          `MONITOR + target[,target2]*` 
     

Adds the given list of targets to the list of targets being monitored.
Targets already in the list MUST NOT be added again.

If any of the targets being added are online, the server will generate
`RPL_MONONLINE` numerics listing those targets that are online.

If any of the targets being added are offline, the server will generate
`RPL_MONOFFLINE` numerics listing those targets that are offline.
     
### 
          `MONITOR - target[,target2]*` 
     

Removes the given list of targets from the list of targets being
monitored.  No output will be returned for use of this command.
     
### 
          `MONITOR C` 
     

Clears the list of targets being monitored.  No output will be returned
for use of this command.
     
### 
          `MONITOR L` 
     

Outputs the current list of targets being monitored.  All output will use
`RPL_MONLIST`, and the output will be terminated with `RPL_ENDOFMONLIST`.
     
### 
          `MONITOR S` 
     

Outputs for each target in the list being monitored, whether the client is
online or offline.  All targets that are online will be sent using 
`RPL_MONONLINE`, all targets that are offline will be sent using
`RPL_MONOFFLINE`.
     
          Numeric replies 
     
     
### 
          730 - `RPL_MONONLINE` 
     

This numeric is used to indicate to a client that either a target has just
become online, or that a target they have added to their monitor list is
online.

The server MAY send a hostmask with the target.

The server may send “*” instead of the nick (`<nick>`). (This makes it
possible to send the exact same message to all clients monitoring a certain
target.)
     
### 
          731 - `RPL_MONOFFLINE` 
     

This numeric is used to indicate to a client that either a target has just
left the irc network, or that a target they have added to their monitor
list is offline.

The argument is a chained list of targets that are offline.

As with 730, the server may send “*” instead of the nick (`<nick>`).
     
### 
          732 - `RPL_MONLIST` 
     

This numeric is used to indicate to a client the list of targets they have
in their monitor list.
     
### 
          733 - `RPL_ENDOFMONLIST` 
     

This numeric is used to indicate to a client the end of a monitor list.
     
### 
          734 - `ERR_MONLISTFULL` 
     

This numeric is used to indicate to a client that their monitor list is
full, so the command failed.  The `<limit>` parameter is the maximum number of
targets a client may have in their list, the `<targets>` parameter is the
list of targets, as the client sent them, that cannot be added.
     
          Errata 
     

 
- Earlier version of this spec had RPL_MONONLINE only sending nicknames,
This did not match existing implementations.

   Software supporting Monitor: briskd, Ergo, IRCCloud Teams, ircd-hybrid, InspIRCd, Solanum, UnrealIRCd, AdiIRC, bIRC, glirc, Halloy, IRCafe, Mango, mIRC, Mozilla Thunderbird, senpai, Textual, WeeChat, ZoiteChat, gamja, IRCCloud, Obby, CoreIRC, Goguma, Palaver, IRCCloud (as Server), pounce (as Server), pounce (as Client), soju (as Server), soju (as Client), BitBot, Eggdrop, Limnoria, Communi, girc, ircrobots, Kitteh IRC Client Library, pydle, Rust irc, Warren

### 使用例

```
MONITOR=100
```

```
:<server> 731 <nick> :target[,target2]*
```

```
:<server> 732 <nick> :target[,target2]*
```

### 関連項目

- MONITOR コマンド（コマンド）
- RPL_MONONLINE (730)（numeric 応答）
- RPL_MONOFFLINE (731)（numeric 応答）
- RPL_MONLIST (732)（numeric 応答）
- RPL_ENDOFMONLIST (733)（numeric 応答）
- ERR_MONLISTFULL (734)（numeric 応答）
- MONITOR パラメータ（ISUPPORT パラメータ）

---

## multi-prefix Extension
<!-- slug: ext-extensions-multi-prefix -->
**分類:** IRCv3 拡張仕様
**仕様URL:** https://ircv3.net/specs/extensions/multi-prefix
**出典:** IRCv3: multi-prefix Extension https://ircv3.net/specs/extensions/multi-prefix

### 書式

```
multi-prefix Extension
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

Copyright © 2012 William Pitcock <nenolod@dereferenced.org>

Unlimited redistribution and modification of this document is allowed provided that the above copyright notice and this permission notice remains intact.
   

     
          Description 
     
When requested, the multi-prefix client capability will cause the IRC server to send
all possible prefixes which apply to a user in NAMES, WHO and WHOIS output.

These prefixes MUST be in order of ‘rank’, from highest to lowest.
     
          Errata 
     
Previous versions of this spec did not specify that all possible prefixes which apply to users be also sent in WHOIS output. This was added for consistency with other replies that contain user prefixes.

Software supporting multi-prefix: briskd, Ergo, IRCCloud Teams, ircd-hybrid, InspIRCd, Nefarious IRCu, Solanum, UnrealIRCd, AdiIRC, bIRC, catgirl, glirc, Halloy, IRCafe, Irssi, Konversation, KVIrc, Mango, mIRC, Mozilla Thunderbird, Quassel, senpai, Swirc, Textual, WeeChat, xC, ZoiteChat, gamja, IRCCloud, Kiwi IRC, The Lounge, PIRC.pl web client, Obby, jWebIRC, IRC for Android, CoreIRC, Goguma, Palaver, Quasseldroid, IRCCloud (as Server), KiwiBNC (as Server), KiwiBNC (as Client), pounce (as Server), pounce (as Client), soju (as Server), soju (as Client), ZNC (as Server), ZNC (as Client), BitBot, Limnoria, Sopel (ex Willie), ChatSharp, Communi, girc, irc-framework, ircrobots, Kitteh IRC Client Library, pydle, Rust irc, Warren, Biboumi, BitlBee, PyLink (clientbot mode)

### 使用例

```
--> NAMES #tethys
:hades.arpa 353 guest = #tethys :~&@%+aji &@Attila @+alyx +KindOne Argure
:hades.arpa 366 guest #tethys :End of /NAMES list

--> WHO #test
:kenny.chatspike.net 352 guest #test grawity broken.symlink *.chatspike.net grawity H@%+ :0 Mantas M.
:kenny.chatspike.net 315 guest #test :End of /WHO list

--> WHOIS barmand
:irc.chat 311 guest barmand barmand cosani.jp * :Armand
:irc.chat 319 guest barmand :~&@%+#falco @+#raynor
:irc.chat 312 guest barmand irc.chat :Antibes
:irc.chat 318 guest barmand :End of /WHOIS list
```

### 関連項目

- CAP: multi-prefix（CAP 能力）

---

## Multiline Messages
<!-- slug: ext-extensions-multiline -->
**分類:** IRCv3 拡張仕様
**仕様URL:** https://ircv3.net/specs/extensions/multiline
**出典:** IRCv3: Multiline Messages https://ircv3.net/specs/extensions/multiline

### 書式

```
:nick!~user@host PRIVMSG #channel :hello \r\n
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

Copyright © 2019 James Wheare <james@irccloud.com>

Unlimited redistribution and modification of this document is allowed provided that the above copyright notice and this permission notice remains intact.

This specification is a work-in-progress and may have major incompatible changes without warning.

This specification may change at any time and we do not recommend implementing it in a production environment.
   

     
          Notes for implementing work-in-progress version 
     
This is a work-in-progress specification.

Software implementing this work-in-progress specification MUST NOT use the unprefixed `multiline-concat` tag or `multiline` CAP/batch names. Instead, implementations SHOULD use the `draft/multiline-concat` tag, `draft/multiline` CAP and `draft/multiline` batch names to be interoperable with other software implementing a compatible work-in-progress version.

The final version of the specification will use an unprefixed tag name.
     
          Introduction 
     
This specification adds a new batch type and tag sent by clients and servers to send messages that can exceed the usual byte length limit and that can contain line breaks.
     
          Motivation 
     
IRC messages have been traditionally limited by the line-based nature of the protocol and the line length limit of 512. To work around these limitations, client implementations split longer messages into multiple lines, and users need to rely on snippet hosting services to send multiple lines without flooding the chat or having their messages interrupted by other users.

Multiline messages allow for a more coherent experience that avoids the disconnected messages that result from these workarounds.
     
          Architecture 
     
     
### 
          Dependencies 
     

This specification depends on the `batch` capability which MUST be negotiated to use multiline messages. The order of capability negotiation is not significant and MUST not be enforced.

This specification also uses the client batch, message tags, and standard replies frameworks.
     
### 
          Capabilities 
     

This specification adds the `draft/multiline` capability.

Implementations requesting this capability indicate that they are capable of handling the batch type and message tag described below.

The capability MUST be advertised by servers with a REQUIRED value: a comma (`,`) (0x2C) separated list of tokens. Each token consists of a key with an optional value attached. If there is a value attached, the value is separated from the key by an equals sign (`=`) (0x3D). That is, `<key>[=<value>][,<key2>[=<value2>][,<keyN>[=<valueN>]]]`. Keys specified in this document MUST only occur at most once.

Clients MUST ignore every token with a key that they don’t understand.

The following capability keys are defined:

 
- `max-bytes` - This defines the maximum allowed total byte length of a multiline batch’s combined message value, as defined below *REQUIRED*
 
- `max-lines` - This defines the maximum allowed number of `PRIVMSG` or `NOTICE` commands in a multiline batch *RECOMMENDED*

Only the last parameter of PRIVMSG and NOTICE are counted toward `max-bytes`; not origin, command, or target.
     
### 
          Tags 
     

This specification adds the `draft/multiline-concat` message tag, which has no value and is used to send message lines that extend beyond the usual byte length limit. Its usage is described below.
     
### 
          Batch types 
     

This specification adds the `draft/multiline` batch type.

In addition to the base batch parameters (reference-tag and type) a multiline batch has one additional parameter, the target recipient.

Multiline batches MUST only contain one or more PRIVMSG lines, or one or more NOTICE lines. These lines MUST all have a target which matches the batch target.

When receiving a well-formed multiline message batch, implementations MUST collect the message content from each line in the batch and wait until the full batch has been received before processing the message. Processing in this context refers to:

 
- Servers: delivering the batch to the intended recipients
 
- Clients: displaying the batched message to the user

The combined message value of a multiline batch is defined as the concatenation of the messages from each individual line within the batch. Line messages are joined by a single line feed (`\n`) byte unless the `draft/multiline-concat` message tag is sent, in which case that line’s message is directly joined with the previous line’s message with no separation.

Each line feed used to join line messages contributes one byte towards the `max-bytes` limit. No line feed is appended to the final line message of a batch.

All lines contribute towards the `max-lines` limit, including lines that use the `draft/multiline-concat` tag.

Servers MUST NOT reject blank lines other than in the following cases:

 
- Clients MUST NOT send blank lines with the `draft/multiline-concat` tag.
 
- Clients MUST NOT send messages consisting entirely of blank lines.

     
### 
          Fallback 
     

When delivering multiline batches to clients that have not negotiated the multiline capability, servers MUST deliver the component messages without using a multiline BATCH.

Servers MUST NOT send blank lines to clients that have not negotiated the multiline capability.

Servers SHOULD maintain the line composition sent by the client instead of combining to a normalised form before re-splitting. This ensures that steps taken to split long lines appropriately are preserved.

Any tags that would have been added to the batch, e.g. message IDs, account tags etc MUST be included on the first message line to be sent. Tags MAY also be included on subsequent lines where it makes sense to do so.
     
### 
          Errors 
     

Servers MUST use `FAIL` messages from the standard replies framework to notify clients of errors with multiline batches. The command is `BATCH` and the following codes are defined:

 
- `MULTILINE_MAX_BYTES <limit>`: `max-bytes` limit exceeded
 
- `MULTILINE_MAX_LINES <limit>`: `max-lines` limit exceeded
 
- `MULTILINE_INVALID_TARGET <batch-target> <provided-target>`: mismatched PRIVMSG target within a batch
 
- `MULTILINE_INVALID`: any other error

     
          Interaction with other specifications 
     
     
### 
          Message tags (spec) 
     

Clients MUST NOT send tags other than `draft/multiline-concat` and `batch` on messages within the batch. In particular, all client-only tags associated with the message must be sent attached to the initial BATCH command.
     
### 
          Message ids (spec) 
     

Servers MUST only include a message ID on the first message of a batch when sending a fallback to non-supporting clients.
     
### 
          Labeled response (spec) with echo-message (spec) 
     

Servers MUST only include the label tag on the opening BATCH command when replying to a client using `echo-message`.
     
          Client implementation considerations 
     
This section is non-normative.
     
### 
          Splitting long lines 
     

When using `draft/multiline-concat` to split longer lines, care is required to ensure messages are displayed appropriately when combined or in the fallback case.

The recommended splitting method is to split long lines between words where possible and leave the space character at the end of the line. This ensures that pairs of words spanning a line concatenation are still space separated, without adding a space to the start of any fallback lines.

Take care not to split in the middle of multi-byte character sequences.

In order to calculate the maximum allowed space before splitting a line, consider the following line:

The parts of a message that must fit within the 512 byte limit are as follows

   
     part | 
     syntax | 
     length | 
   

 
 
   
     leading | 
     `:` | 
     1 | 
   

   
     nick | 
     `nick` | 
     variable | 
   

   
     nick/mask separator | 
     `!` | 
     1 | 
   

   
     user | 
     `~user` | 
     variable | 
   

   
     user/host separator | 
     `@` | 
     1 | 
   

   
     host | 
     `host` | 
     variable | 
   

   
     command | 
     `PRIVMSG` | 
     7 | 
   

   
     channel | 
     `#channel` | 
     variable | 
   

   
     message separator | 
     ` :` | 
     2 | 
   

   
     crlf | 
     `\r\n` | 
     2 | 
   

   
     message | 
     `hello` | 
     variable | 
   

 

Not all parts may appear in a message, but a safe limit should take them into account and include an extra safety buffer in case of any unexpected syntax added by a server, e.g. a statusmsg prefix.

With a safety buffer of 10, the total message size available before a split is needed can be calculated as follows

Clients might wish to perform a `WHO` query on themselves when connecting to a server, and keep track of numeric `396 RPL_VISIBLEHOST` to keep their `user@host` mask in sync.

Clients might alternatively prefer to use a hard coded limit. A possible worst case scenario for the variable parts might be:

 
- nick: 20
 
- user: 20
 
- host: 63
 
- channel: 32

Which would leave 353 bytes for each message.
     
          Server implementation considerations 
     
This section is non-normative.

For server implementations and operators, consider the impact of relaying a large multiline batch. In particular, the potential to exhaust client send queue budgets, which will either result in client disconnection (a denial-of-service attack) or degraded client performance.

Each additional protocol line carries extra metadata beyond the message content, such as the sender’s full source mask, the command, and the target. This means that the byte size of a multiline batch sent to clients will typically be a function of max-lines as well as max-bytes. Configuring max-bytes, max-lines, and the send queue length together is recommended to mitigate these issues.

Additionally, in the context of flood protection and throttling of incoming messages, keep in mind that clients might send an entire batched multiline message all at once.
     
          Examples 
     
This section is non-normative.

NOTE: In these examples, `<SPACE>` indicates a space character which would otherwise not be clearly visible.

Client sending a multiline batch

Server sending the same batch

Server sending messages to clients without multiline support

Final concatenated message

This example is also valid if every instance of PRIVMSG is replaced with NOTICE.

Invalid multiline batch target

`max-bytes` exceeded multiline batch

`max-lines` exceeded multiline batch

Invalid use of a concatenated blank line

Invalid entirely blank message

Mixing PRIVMSG and NOTICE

Other invalid multiline batch

Software supporting draft/multiline: briskd, Ergo, IRCCloud Teams, UnrealIRCd, bIRC, Halloy, IRCafe, Mango, WeeChat, IRCCloud, Tubes, Obby, IRCCloud (as Server), BitBot, Limnoria, Biboumi, j2i, Matrix2051

### 使用例

```
512 - 14 - 10 - <nick> - <user> - <host> - <channel>
```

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

- CAP: draft/multiline（CAP 能力）
- @draft/multiline-concat タグ（メッセージタグ）

---

## Network Icon
<!-- slug: ext-extensions-network-icon -->
**分類:** IRCv3 拡張仕様
**仕様URL:** https://ircv3.net/specs/extensions/network-icon
**出典:** IRCv3: Network Icon https://ircv3.net/specs/extensions/network-icon

### 書式

```
S: :irc.example.org 005 * NETWORK=Example draft/ICON=https://example.org/icon.svg :are supported by this server
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

Copyright © 2025 Simon Ser <contact@emersion.fr>

Copyright © 2026 Sadie Powell <sadie@sadiepowell.dev>

Unlimited redistribution and modification of this document is allowed provided that the above copyright notice and this permission notice remains intact.

This specification is a work-in-progress and may have major incompatible changes without warning.

This specification may change at any time and we do not recommend implementing it in a production environment.
   

     
          Notes for implementing work-in-progress version 
     
This is a work-in-progress specification.

Software implementing this work-in-progress specification MUST NOT use the unprefixed `ICON` ISUPPORT name. Instead, implementations SHOULD use the `draft/ICON` ISUPPORT name to be interoperable with other software implementing a compatible work-in-progress version.

The final version of the specification will use unprefixed ISUPPORT names.
     
          Description 
     
The `NETWORK` ISUPPORT token allows servers to advertise their network name. This specification adds a new ISUPPORT token to advertise a network icon.
     
          The `draft/ICON` ISUPPORT token 
     
If a server publishes a `draft/ICON` ISUPPORT token, the value MUST be a URL to an image. This image SHOULD be square. The URL SHOULD use the “https” scheme.

The URL MAY contain the `{size}` template variable that clients MAY replace with an integer to request a specific image size in pixels.  Clients MUST treat this template variable as a hint and MUST NOT assume that they will get the exact same size image back as requested. Servers advertising a URL with the `{size}` variable SHOULD serve a default size when the literal string {size} is requested, in order to support clients that do not perform URL template interpolation.

Servers MAY implement extended-isupport to allow clients to fetch the network icon before connection registration.
     
          Examples 
     
This section is non-normative.

Server using an SVG icon:

Server using a PNG icon that can be scaled using the `{size}` template variable:

Software supporting draft/network-icon: briskd, UnrealIRCd, bIRC, Halloy, Mango, IRCCloud, Tubes, Obby, Goguma

### 使用例

```
S: :irc.example.org 005 * NETWORK=Example draft/ICON=https://example.net/icon.png?size={size} :are supported by this server
```

### 関連項目

- draft/ICON パラメータ（ISUPPORT パラメータ）

---

## no-implicit-names Extension
<!-- slug: ext-extensions-no-implicit-names -->
**分類:** IRCv3 拡張仕様
**仕様URL:** https://ircv3.net/specs/extensions/no-implicit-names
**出典:** IRCv3: no-implicit-names Extension https://ircv3.net/specs/extensions/no-implicit-names

### 書式

```
no-implicit-names Extension
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

Copyright © 2023 Simon Ser <contact@emersion.fr>

Unlimited redistribution and modification of this document is allowed provided that the above copyright notice and this permission notice remains intact.
   

     
          Description 
     
This document describes the `no-implicit-names` extension. This allows clients to opt-out from the implicit `NAMES` reply servers send after `JOIN` messages.

Some clients don’t need to query the list of channel members for all joined channels. Omitting this information can reduce the time taken to connect to the server, especially on mobile devices and when a large number of channels are joined.
     
          Implementation 
     
The `no-implicit-names` extension introduces the `no-implicit-names` capability. When negotiated, servers MUST NOT send an implicit `NAMES` reply after sending a `JOIN` message. Servers MUST reply to explicit `NAMES` commands sent by the client as usual.

Software supporting no-implicit-names: briskd, InspIRCd, Solanum, bIRC, Halloy, Obby

### 使用例

原典に記述例はありません。

### 関連項目

- CAP: no-implicit-names（CAP 能力）

---

## oper-tag Extension
<!-- slug: ext-extensions-oper-tag -->
**分類:** IRCv3 拡張仕様
**仕様URL:** https://ircv3.net/specs/extensions/oper-tag
**出典:** IRCv3: oper-tag Extension https://ircv3.net/specs/extensions/oper-tag

### 書式

```
@draft/oper=launchd :lunchd PRIVMSG full_access_friend :it's me!
@draft/oper :lunchd PRIVMSG partial_access_friend :you can see I'm an oper
:lunchd PRIVMSG unprivileged_friend :don't mind me
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

Copyright © 2022 David Schultz <me@zpld.me>

Unlimited redistribution and modification of this document is allowed provided that the above copyright notice and this permission notice remains intact.

This specification is a work-in-progress and may have major incompatible changes without warning.

This specification may change at any time and we do not recommend implementing it in a production environment.
   

     
          Notes for implementing work-in-progress version 
     
This is a work-in-progress specification.

Software implementing this work-in-progress specification MUST NOT use the
unprefixed `oper` tag name. Instead, implementations SHOULD use the
`draft/oper` tag name to be interoperable with other software
implementing a compatible work-in-progress version.
     
          Description 
     
The `draft/oper-tag` capability causes the server to add a message tag to messages sent by a user who is currently an IRC operator.

The tag MUST be named `draft/oper`. The value of the tag, if specified, MUST identify the operator.

The tag MUST be added by the ircd to all commands sent by a user (e.g. PRIVMSG,
MODE, NOTICE, and all others) and SHOULD be added to any numeric replies sent on behalf of the user.

Servers supporting this capability MAY be configured to restrict visibility of this tag or its value.
     
          Example 
     
Consider that I am identified to the `launchd` operator account while chatting with the `lunchd` nickname. I will send messages to three users with different configured levels of visibility.

Software supporting draft/oper-tag: briskd, bIRC

### 使用例

原典に記述例はありません。

### 関連項目

- CAP: draft/oper-tag（CAP 能力）
- @draft/oper タグ（メッセージタグ）

---

## pre-away Extension
<!-- slug: ext-extensions-pre-away -->
**分類:** IRCv3 拡張仕様
**仕様URL:** https://ircv3.net/specs/extensions/pre-away
**出典:** IRCv3: pre-away Extension https://ircv3.net/specs/extensions/pre-away

### 書式

```
AWAY :Gone to lunch.  Back in 5
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

Copyright © 2023 Shivaram Lingamneni <slingamn@cs.stanford.edu>

Unlimited redistribution and modification of this document is allowed provided that the above copyright notice and this permission notice remains intact.

This specification is a work-in-progress and may have major incompatible changes without warning.

This specification may change at any time and we do not recommend implementing it in a production environment.
   

     
          Notes for implementing work-in-progress version 
     
This is a work-in-progress specification.

Software implementing this work-in-progress specification MUST NOT use the unprefixed `pre-away` CAP name. Instead, implementations SHOULD use the `draft/pre-away` CAP name to be interoperable with other software implementing a compatible work-in-progress version. The final version of the specification will use an unprefixed CAP name.
     
          Introduction 
     
Some IRC server implementations offer a mode of operation where a single nickname can be associated with multiple concurrent client connections, or no client connections. Typically, such implementations are bouncers (i.e., intermediaries between the client and another server), but some are full server implementations.

Such implementations may wish to update publicly visible state depending on the status of the user’s actual client connections. For example, if the user has no active connections, it may be desirable to mark them as AWAY, then mark them un-AWAY if they reconnect. However, a client implementation may wish to connect without active involvement from the user, e.g. to retrieve `chathistory`, in which case it would be undesirable to suggest that the user is present. This extension provides a mechanism for such clients to flag their connections as automatically initiated, so servers can disregard them for this or other purposes related to user presence.
     
          Implementation 
     
This specification introduces a new capability, `draft/pre-away`. Clients wishing to make use of this specification MUST negotiate the capability; this gives the server more information about the context and meaning of the client’s `AWAY` commands.

If the capability has been negotiated, servers MUST accept the `AWAY` command before connection registration has completed. The `AWAY` command has its normal semantics, except that servers SHOULD treat the form:

i.e. an `AWAY` message consisting of the single character `*`, as indicating that the user is not present for an unspecified reason. Clients MAY also send `AWAY *` post-registration to indicate that the user is no longer present for an unspecified reason.

In its conventional form:

the `AWAY` command MAY be used pre-registration to set a human-readable away message associated with the connection as usual. Similarly, `AWAY` with no parameters indicates that the user is present.

If the client’s nickname was not already present on the server, then `AWAY` pre-registration sets the away message but does not inhibit reporting of the change in nickname status, e.g. via `monitor`.

Clients that have negotiated this capability and subsequently receive `*` as an away message (for example, in `301 RPL_AWAY` or [away-notify][away-notify]) SHOULD treat it as indicating that the user is not present for an unspecified reason. Servers MAY substitute a human-readable message for the `*` if it would otherwise be relayed as an away message.
     
          Implementation considerations 
     
This section is non-normative.

In general, the server-side aggregation of away statuses across multiple connections is outside the scope of this specification. However, in most cases, an away message of `*` should be treated as though the connection did not exist at all (for example, it should not supersede a human-readable `AWAY` message set by another connection, even if it is more recent).

Software supporting draft/pre-away: briskd, Ergo, bIRC, Goguma, soju (as Server)

### 使用例

```
AWAY *
```

### 関連項目

- CAP: draft/pre-away（CAP 能力）

---

## Read marker
<!-- slug: ext-extensions-read-marker -->
**分類:** IRCv3 拡張仕様
**仕様URL:** https://ircv3.net/specs/extensions/read-marker
**出典:** IRCv3: Read marker https://ircv3.net/specs/extensions/read-marker

### 書式

```
MARKREAD <target> [<timestamp>]
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

Copyright © 2022 delthas <delthas@dille.cc>

Copyright © 2022 Simon Ser <contact@emersion.fr>

Unlimited redistribution and modification of this document is allowed provided that the above copyright notice and this permission notice remains intact.

This specification is a work-in-progress and may have major incompatible changes without warning.

This specification may change at any time and we do not recommend implementing it in a production environment.
   

     
          Notes for implementing work-in-progress version 
     
This is a work-in-progress specification.

Software implementing this work-in-progress specification MUST NOT use the unprefixed `read-marker` CAP name. Instead, implementations SHOULD use the `draft/read-marker` CAP name to be interoperable with other software implementing a compatible work-in-progress version. The final version of the specification will use unprefixed CAP names.
     
          Description 
     
This document describes the format of the `read-marker` extension. This enables several clients of the same user connected to a server or bouncer to tell each other about which messages have been read in each buffer (channel or query).

This specification is intended for bouncers or servers providing chat history. It lets chat history providers know what messages a user has read, and provide that information to other clients that user has, so that they can adjust their behaviour accordingly (e.g. not send highlight notifications for messages that have already been read by the user). It’s a local read marker, not sent between different users.

These read markers mean that the actual user has read the message. This specification is *not* about message delivery at the client socket level.

The read markers sent by a user MUST NOT be disclosed to other users by the server without an explicit opt-in.
     
          Implementation 
     
The `read-marker` extension uses the `draft/read-marker` capability and introduces a new command, `MARKREAD`.

The `draft/read-marker` capability MAY be negotiated, and affects which messages are sent by the server as specified below.

Clients can know whether a user has already read newly received messages. For clients that display notifications about new messages or highlights, knowing when messages have been read can enable them to clear notifications for messages that were already read on another device.

Clients never have to actively get the read timestamp because it is provided to them on join and as updated by the server, except for user targets where they have to request the initial read timestamp by sending a `MARKREAD` client get command.
     
### 
          `MARKREAD` Command 
     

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

     
### 
          Examples 
     

Updating the read timestamp after the user receives and reads a message

Getting the read timestamp automatically after joining a channel when the capability is negotiated

Getting the read timestamp automatically for a channel without any set timestamp

Asking the server about the read timestamp for a particular user

     
          Implementation Considerations 
     
Server implementations can typically store a per-target timestamp variable that stores the timestamp of the last read message. When it receives a new timestamp, it can clamp it between the last read timestamp and the current time, and broadcast the new value to all clients if it was changed.

Client implementations can know when a user has read messages by using various techniques such as when the focus shifts to their window or activity, when the messages are scrolled, when the user is idle, etc. They should not assume that any message appended to the buffer is being read by the client right now, especially when the window does not have the focus or is not visible. It is indeed a best-effort value.

Clients should typically only need to use the `MARKREAD` get client command to get the initial read timestamp of user buffers they open. They will automatically receive initial channels read timestamps and updates, as well as user target timestamp updates.
     
          Security Considerations 
     
Servers MUST NOT leak read markers sent by a user to other users, unless the user has explicitly opted in with an unspecified mechanism (e.g. separate extension or NickServ setting).

Software supporting draft/read-marker: briskd, Ergo, bIRC, Halloy, IRCafe, Mango, gamja, Tubes, Obby, Goguma, soju (as Server)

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

- MARKREAD コマンド（コマンド）
- CAP: draft/read-marker（CAP 能力）

---

## IRCv3.1 SASL Authentication
<!-- slug: ext-extensions-sasl-3.1 -->
**分類:** IRCv3 拡張仕様
**仕様URL:** https://ircv3.net/specs/extensions/sasl-3.1
**出典:** IRCv3: IRCv3.1 SASL Authentication https://ircv3.net/specs/extensions/sasl-3.1

### 書式

```
AUTHENTICATE <mechanism>
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

Copyright © 2009-2012 Jilles Tjoelker <jilles@stack.nl>

Copyright © 2009-2012 William Pitcock <nenolod@dereferenced.org>

Unlimited redistribution and modification of this document is allowed provided that the above copyright notice and this permission notice remains intact.

        **Updated by:**
            SASL v3.2
   

     
          Introduction 
     
This document describes the client protocol for SASL authentication, as
implemented in Charybdis and Atheme.

The SASL protocol in general is documented in
RFC 4422, along with the ‘EXTERNAL’
mechanism. The most commonly used ‘PLAIN’ mechanism is documented in
RFC 4616.

SASL authentication relies on the
CAP client capability framework.

Support for SASL authentication is indicated with the “sasl” capability.
The client MUST enable the sasl capability before using the AUTHENTICATE
command defined by this specification.
     
          The AUTHENTICATE command 
     
The AUTHENTICATE command MUST be used before registration is complete and
with the sasl capability enabled. To enforce the former, it is RECOMMENDED
to only send CAP END when the SASL exchange is completed or needs to be
aborted. Clients SHOULD be prepared for timeouts at all times during the SASL
authentication.

There are two forms of the AUTHENTICATE command: initial client message and
later messages.

The initial client message specifies the SASL mechanism to be used. (When this
is received, the IRCD will attempt to establish an association with a SASL
agent.) If this fails, a 904 numeric will be sent and the session state remains
unchanged; the client MAY try another mechanism. Otherwise, the server sends
a set of regular AUTHENTICATE messages with the initial server response.
If the chosen mechanism is client-first, the server sends an empty response
(`AUTHENTICATE +`, as described below).

A set of regular AUTHENTICATE messages transmits a response from client to
server or vice versa. The server MAY intersperse other IRC protocol messages
between the AUTHENTICATE messages of a set.
The response is encoded in Base64
(RFC 4648), then split to 400-byte
chunks, and each chunk is sent as a separate `AUTHENTICATE` command. Empty
(zero-length) responses are sent as `AUTHENTICATE +`. If the last chunk was
exactly 400 bytes long, it must also be followed by `AUTHENTICATE +` to signal
end of response.
The server MAY place a limit on the total length of a response.

If the mechanism finishes with the server sending a non-empty challenge (such
as in SCRAM), clients MUST still send an empty response.

The client can abort an authentication by sending an asterisk as the data.
The server will send a 906 numeric.

If authentication fails, a 904 or 905 numeric will be sent and the
client MAY retry from the `AUTHENTICATE <mechanism>` command.
If authentication is successful, a 900 and 903 numeric will be sent.

If the client attempts to issue the AUTHENTICATE command after already
authenticating successfully, the server MUST reject it with a 907 numeric.

If the client completes registration (with CAP END, NICK, USER and any other
necessary messages) while the SASL authentication is still in progress, the
server SHOULD abort it and send a 906 numeric, then register the client
without authentication.

This document does not specify use of the AUTHENTICATE command in
registered (person) state.
     
          Example protocol exchange 
     
C: indicates lines sent by the client, S: indicates lines sent by the server.

The client is using the PLAIN SASL mechanism with authentication identity
`jilles`, authorization identity `jilles` and password `sesame`.

The client is using the SCRAM-SHA-1 mechanism.

Servers may also add a source to their AUTHENTICATE messages, just like any message.

Alternatively the client could request the list of capabilities and enable
an additional capability.

The client is using a long password and splits its response into two chunks.

     
          Numerics used by this extension 
     
`900` aka `RPL_LOGGEDIN` is sent when the user’s account name is set (whether by SASL or otherwise).

`901` aka `RPL_LOGGEDOUT` is sent when the user’s account name is unset (whether by SASL or otherwise).

`902` aka `ERR_NICKLOCKED` is sent when the SASL authentication fails because the account is currently locked out, held, or otherwise administratively made unavailable.

`903` aka `RPL_SASLSUCCESS` is sent when the SASL authentication finishes successfully. It usually goes along with `900`.

`904` aka `ERR_SASLFAIL` is sent when the SASL authentication fails because of invalid credentials or other errors not explicitly mentioned by other numerics.

`905` aka `ERR_SASLTOOLONG` is sent when credentials are valid, but the SASL authentication fails because the client-sent `AUTHENTICATE` command was too long (i.e. the parameter longer than 400 bytes).

`906` aka `ERR_SASLABORTED` is sent when the SASL authentication is aborted because the client sent an `AUTHENTICATE` command with `*` as the parameter.

`907` aka `ERR_SASLALREADY` is sent when the client attempts to initiate SASL authentication after it has already finished successfully for that connection.

`908` aka `RPL_SASLMECHS` MAY be sent in reply to an `AUTHENTICATE` command which requests an unsupported mechanism. The numeric contains a comma-separated list of mechanisms supported by the server (or network, services).

*(The final “text” parameter is not to be machine-parsed, as it tends to vary
between implementations and translations.)*
     
          Errata 
     

 
- Previous versions of this specification mentioned that 904 numeric would be
used when SASL was aborted. 906 ERR_SASLABORTED should be used when SASL is
aborted.
 
- Previous versions of this specification did not precisely describe when
is RPL_SASLMECHS being sent.
 
- Clarified the language how responses are transmitted.
 
- Added empty initial server response for client-first mechanisms. This had happened de-facto already.
 
- Added empty final client response for certain mechanisms. This had happened de-facto already.
 
- Previous versions of this specification precisely specified the serialization,
de-jure making it stricter than regular IRC command (disallowing colons).
It now uses a higher-level grammar similar to other IRCv3 specifications,
which assumes messages are parsed using RFC1459-like deserialisation,
as this is how it is was already implemented and understood in practice.

   Software supporting SASL v3.1: briskd, Ergo, InspIRCd, ircu2, Nefarious IRCu, Planio Team Chat, Solanum, UnrealIRCd, AdiIRC, bIRC, BitchX, catgirl, Circe, glirc, Halloy, IRCafe, Irssi, Konversation, KVIrc, Mango, mIRC, Mozilla Thunderbird, Pidgin, Quassel, senpai, Srain, Swirc, Textual, WeeChat, xC, ZoiteChat, gamja, IRCCloud, Kiwi IRC, The Lounge, Tubes, PIRC.pl web client, Obby, jWebIRC, IRC for Android, CoreIRC, Goguma, Palaver, Quasseldroid, KiwiBNC (as Server), KiwiBNC (as Client), pounce (as Server), pounce (as Client), soju (as Server), soju (as Client), ZNC (as Server), ZNC (as Client), BitBot, Eggdrop, Limnoria, Sopel (ex Willie), ChatSharp, Communi, girc, irc-framework, ircrobots, Kitteh IRC Client Library, pydle, Rust irc, Warren, zIRC, Biboumi, BitlBee, Heisenbridge (bouncer mode), j2i, matrix-appservice-irc, Matrix2051, Matterbridge, PyLink (clientbot mode)

### 使用例

```
*(AUTHENTICATE <400BASE64>)
AUTHENTICATE <399BASE64 | '+'>
```

```
AUTHENTICATE '*'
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
C: AUTHENTICATE PLAIN
S: AUTHENTICATE +
C: AUTHENTICATE amlsbGVzAGppbGxlcwBzZXNhbWU=
S: :jaguar.test 900 jilles jilles!jilles@localhost.stack.nl jilles :You are now logged in as jilles
S: :jaguar.test 903 jilles :SASL authentication successful
C: CAP END
S: :jaguar.test 001 jilles :Welcome to the jillestest Internet Relay Chat Network jilles
(usual welcome messages)
```

### 関連項目

- CAP: sasl（CAP 能力）

---

## IRCv3.2 SASL Authentication
<!-- slug: ext-extensions-sasl-3.2 -->
**分類:** IRCv3 拡張仕様
**仕様URL:** https://ircv3.net/specs/extensions/sasl-3.2
**出典:** IRCv3: IRCv3.2 SASL Authentication https://ircv3.net/specs/extensions/sasl-3.2

### 書式

```
Client: CAP LS 302
Server: CAP * LS :sasl=EXTERNAL
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

Copyright © 2014 Attila Molnar <attilamolnar@hush.com>

Copyright © 2015 William Pitcock <nenolod@dereferenced.org>

Unlimited redistribution and modification of this document is allowed provided that the above copyright notice and this permission notice remains intact.

        **Updates:**
            SASL v3.1
   

     
          Introduction 
     
This document describes how SASL authentication
makes use of the
capability negotiation protocol updates introduced by CAP Version `302`,
and adds support for reauthentication if authentication is lost via the cap-notify
capability.
     
          Advertisement of `sasl` capability when authentication is unavailable 
     
Servers MUST NOT advertise the `sasl` capability if the authentication layer is
unavailable.

Servers MUST `NAK` any `sasl` capability request if the authentication layer is
unavailable.

If a client requires pre-authentication and is unable to obtain the `sasl` capability,
then the client MUST disconnect and MAY retry the connection.
     
          Mechanism list in CAP LS 
     
Servers SHOULD advertise the available SASL authentication mechanisms in the
value of the `sasl` client capability in `CAP LS`.

The value, if present, MUST be a comma (`,`) separated list of SASL
authentication mechanisms.

Clients MUST handle the case when there is no value for the `sasl` capability
in `CAP LS` even though they are attempting to use a version of the capability
negotiation protocol that allows values (i.e. 3.2).

Clients MUST handle the case when the value contains one or more mechanisms
they do not understand.
     
          Integration with `cap-notify` 
     
The `sasl` capability is integrated with the new `cap-notify` framework, such that
if `cap-notify` is an active capability, the client will be notified about status
changes concerning the availability of `sasl` authentication.

Servers MUST advertise availability of the `sasl` capability to any clients which have
requested the `cap-notify` notification.
     
          SASL Reauthentication 
     
Servers SHOULD allow a client, authenticated or otherwise, to reauthenticate by
sending a new `AUTHENTICATE` message at any time. If reauthentication is not
available, an error appropriate to the circumstances MUST be sent (for instance,
`ERR_SASLALREADY` is appropriate if changing accounts is not supported).

Servers MAY disconnect ANY client at any time as a result of failed authentication,
including both unregistered and registered clients, but MUST provide the reason
for the authentication failure prior to disconnection.
     
          Usage 
     
Clients SHOULD pick a mechanism present in the `CAP LS` reply they get from
the server and attempt to use that mechanism for authentication after they
request the `sasl` capability.

Clients MUST handle the case when a mechanism they picked from the list turns
out to be not available.
     
          Examples 
     
Example where the server only supports the EXTERNAL mechanism:

Example where the server supports multiple authentication mechanisms and the client
picks its favorite and attempts to use it:

Example where the server later adds support for authentication, such as regaining
access to an authentication server after a netsplit:

Example where the server disconnects a client for excessive reauthentications:

     
          Errata 
     
A previous version of this specification had reauthentication listed as a MUST
requirement. This was weakened to SHOULD, to allow servers that cannot
implement reauthentication for technical or policy reasons to be compliant.

See issue #192
for more information.

Software supporting SASL v3.2: briskd, Ergo, InspIRCd, ircu2, Solanum, UnrealIRCd, AdiIRC, bIRC, IRCafe, Konversation, Mango, mIRC, Mozilla Thunderbird, Quassel, senpai, Srain, Textual, WeeChat, ZoiteChat, gamja, IRCCloud, Kiwi IRC, The Lounge, Tubes, PIRC.pl web client, Obby, jWebIRC, CoreIRC, Goguma, Palaver, Quasseldroid, KiwiBNC (as Server), KiwiBNC (as Client), pounce (as Server), pounce (as Client), soju (as Server), soju (as Client), ZNC (as Server), BitBot, Eggdrop, Limnoria, Sopel (ex Willie), Communi, girc, irc-framework, ircrobots, Kitteh IRC Client Library, Rust irc, Warren, zIRC, BitlBee, PyLink (clientbot mode)

### 使用例

```
Client: CAP LS 302
Client: NICK modernclient
Client: USER modernclient 0 0 :Modern Client
Server: CAP * LS :sasl=EXTERNAL,FOO,DH-AES,BAR,DH-BLOWFISH,FOOBAR,PLAIN batch cap-notify
Client: CAP REQ :sasl
Server: CAP modernclient ACK :sasl
Client: AUTHENTICATE PLAIN
Server: AUTHENTICATE +
Client: AUTHENTICATE ...
```

```
Server: CAP modernclient NEW :sasl=PLAIN
Client: CAP REQ :sasl
Server: CAP modernclient ACK :sasl
Client: AUTHENTICATE PLAIN
Server: AUTHENTICATE +
Client: AUTHENTICATE ...
```

```
Client: CAP REQ :sasl
Server: CAP modernclient ACK :sasl
Client: AUTHENTICATE PLAIN
Server: AUTHENTICATE +
Client: AUTHENTICATE ...
Server: :irc.server.tld 904 modernclient :SASL authentication failed
Client: AUTHENTICATE PLAIN
Server: AUTHENTICATE +
Client: AUTHENTICATE ...
Server: :irc.server.tld 904 modernclient :SASL authentication failed
Client: AUTHENTICATE PLAIN
Server: AUTHENTICATE +
Client: AUTHENTICATE ...
Server: :irc.server.tld 904 modernclient :SASL authentication failed
Server: ERROR :Too many SASL authentication failures
```

### 関連項目

- なし

---

## server-time Extension
<!-- slug: ext-extensions-server-time -->
**分類:** IRCv3 拡張仕様
**仕様URL:** https://ircv3.net/specs/extensions/server-time
**出典:** IRCv3: server-time Extension https://ircv3.net/specs/extensions/server-time

### 書式

```
CAP REQ :server-time
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

Copyright © 2012 Stéphan Kochen <stephan@kochen.nl>

Copyright © 2012 Alexey Sokolov <alexey-irc@asokolov.org>

Copyright © 2012 Kyle Fuller <inbox@kylefuller.co.uk>

Copyright © 2016 James Wheare <james@irccloud.com>

Unlimited redistribution and modification of this document is allowed provided that the above copyright notice and this permission notice remains intact.
   

     
          Description 
     
Clients indicate support for the extension by requesting a capability server-time as per the IRC Client Capabilities Extension.

When enabled, the server-time extension enables optional `time` message tag which can be used in messages from server to client.
The value of the tag MUST have the following syntax:

It represents a calendar date and time of day in UTC using extended format, as specified by ISO 8601:2004(E) 4.3.2.
Precision of the time is one millisecond.

If the `time` is presented in a message received from a server, a client SHOULD treat the message as having occurred at the given time instead of its current time.

Servers MAY include the timestamp in messages when they see fit but MUST NOT do so before acknowledging the client capability using `CAP ACK`.
Clients MAY choose to simplify parsing by accepting timestamps at any point in the connection (e.g. even before `CAP REQ`).

Servers offering this capability for all messages SHOULD also offer the `echo-message` capability to allow clients to keep a consistent chronology of events.
     
          Examples 
     
This section is non-normative

Angel messaged Wiz at Wed, 19 Oct 2011 16:40:51.620 UTC

John joined #chan during the leap second of June 2012 (notice the :60)

     
          Errata 
     
Previous versions of the specification didn’t recommend `echo-message`

Software supporting server-time: briskd, Codename IRCat, Ergo, InspIRCd, ircu2, Planio Team Chat, Solanum, UnrealIRCd, AdiIRC, bIRC, catgirl, Circe, glirc, Halloy, IRCafe, Irssi, Konversation, KVIrc, Mango, mIRC, Mozilla Thunderbird, Quassel, senpai, Srain, Swirc, Textual, WeeChat, xC, ZoiteChat, gamja, IRCCloud, Kiwi IRC, The Lounge, Tubes, PIRC.pl web client, Obby, jWebIRC, CoreIRC, Goguma, Palaver, Quasseldroid, IRCCloud (as Server), KiwiBNC (as Server), KiwiBNC (as Client), pounce (as Server), pounce (as Client), soju (as Server), soju (as Client), ZNC (as Server), ZNC (as Client), BitBot, Eggdrop, Limnoria, Sopel (ex Willie), ChatSharp, Communi, girc, irc-framework, Kitteh IRC Client Library, Rust irc, Warren, BitlBee, Matrix2051

### 使用例

```
<value> ::= YYYY-MM-DDThh:mm:ss.sssZ
```

```
@time=2011-10-19T16:40:51.620Z :Angel!angel@example.org PRIVMSG Wiz :Hello
```

```
@time=2012-06-30T23:59:60.419Z :John!~john@1.2.3.4 JOIN #chan
```

### 関連項目

- CAP: server-time（CAP 能力）
- @time タグ（メッセージタグ）

---

## setname Extension
<!-- slug: ext-extensions-setname -->
**分類:** IRCv3 拡張仕様
**仕様URL:** https://ircv3.net/specs/extensions/setname
**出典:** IRCv3: setname Extension https://ircv3.net/specs/extensions/setname

### 書式

```
SETNAME :realname goes here
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

Copyright © 2019 Janne Mareike Koschinski <janne@kuschku.de>

Unlimited redistribution and modification of this document is allowed provided that the above copyright notice and this permission notice remains intact.
   

     
          Motivation 
     
Historically, a user’s realname could only be set on the initial connection
handshake. However, multiple IRC servers have provided independent non-standard
commands to update the realname without reconnecting. This specification
describes a standardised behaviour based on these existing implementations.
     
          Description 
     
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
     
          Errors 
     
The server MUST use the standard replies extension to notify the client of
failed `SETNAME` commands.

If the server rejects the realname as a result of a validation failure, it MUST
send a `FAIL` message with the `INVALID_REALNAME` code.

If the server rejects the change for any other reason, it MUST send a `FAIL`
message with the `CANNOT_CHANGE_REALNAME` code and an appropriate description of
the reason:

     
          Examples 
     
Complex realname with spaces

Simple realname

Example with realname rejected by the server

Software supporting setname: briskd, Ergo, IRCCloud Teams, InspIRCd, UnrealIRCd, AdiIRC, bIRC, catgirl, Circe, Halloy, IRCafe, Irssi, Mango, mIRC, Quassel, senpai, WeeChat, ZoiteChat, gamja, IRCCloud, The Lounge, Tubes, PIRC.pl web client, Obby, CoreIRC, Goguma, Quasseldroid, pounce (as Server), pounce (as Client), soju (as Server), soju (as Client), BitBot, Eggdrop, Limnoria, irc-framework, ircrobots, Kitteh IRC Client Library

### 使用例

```
:nick!user@host SETNAME :realname goes here
```

```
FAIL SETNAME INVALID_REALNAME :Realname is not valid
```

```
FAIL SETNAME CANNOT_CHANGE_REALNAME :Slow down your realname changes
FAIL SETNAME CANNOT_CHANGE_REALNAME :Cannot change realname while banned from a channel
```

### 関連項目

- SETNAME コマンド（コマンド）
- CAP: setname（CAP 能力）

---

## Standard Replies
<!-- slug: ext-extensions-standard-replies -->
**分類:** IRCv3 拡張仕様
**仕様URL:** https://ircv3.net/specs/extensions/standard-replies
**出典:** IRCv3: Standard Replies https://ircv3.net/specs/extensions/standard-replies

### 書式

```
<type> <command> <code> [<context>...] <description>
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

Copyright © 2019 Daniel Oaks <daniel@danieloaks.net>

Unlimited redistribution and modification of this document is allowed provided that the above copyright notice and this permission notice remains intact.
   

     
          Introduction 
     
This document specifies the standard `FAIL`, `WARN`, and `NOTE` messages, intended to provide a clean, consistent interface for sending general errors, warnings, and informational messages to clients. Implementers should not need to reserve new numerics for error, warning, or general informational messages, especially as numerics themselves and the mapping of numerics to names can be unclear or conflicting.

The `FAIL` message indicates a complete failure to process a given command/function, or simply some error about the current session that clients should be aware of.

The `WARN` message indicates some non-fatal feedback about a given command/function, or some less vital feedback on the current session.

The `NOTE` message indicates some informational message about a given command/function, or about the current session.
     
          Message Format 
     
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
     
### 
          Capabilities 
     

This specification adds the `standard-replies` capability. This capability allows servers to send arbitrary standard replies other than ones enabled by a specific specification. It also allows clients to indicate support for receiving any well-formed standard reply, whether or not it is recognised and used.

It is RECOMMENDED that servers use standard replies instead of vendor-specific error numerics or server notices for non-standardised features when responding to a client which supports this capability. It is NOT RECOMMENDED that servers which support this capability add new custom error numerics. Servers which support this capability SHOULD NOT replace standardised error numerics with standard replies, unless the replacement is explicitly described by some other specification.
     
          Examples 
     
The below are non-normative examples showing how a server may wish to respond to various failing situations. For actual reply code usage, check the relevant specification(s).
     
### 
          Account registration attempt 
     

In this example, the command is `ACC`, with the argument `REGISTER`. The code is `REG_INVALID_CALLBACK`, and the description tells the user that the email address they’ve given is invalid.
     
### 
          Box Stacking 
     

In this example, the command is `BOX`, with the arguments `STACK` and `CLOCKWISE`. The code is `BOXES_INVALID`, and the description tells the user that the boxes they’ve given are not supported.
     
### 
          Rehash Failure 
     

In this example, the command is `REHASH`, with no arguments. The code is `CONFIG_BAD`, and the description tells the user that the config could not be reloaded from disk.
     
### 
          Rehash Warning 
     

In this example, the command is `REHASH`, with no arguments. The code is `CERTS_EXPIRED`, and the description tells the user that the certificates have expired, but the rehash still completed successfully.
     
### 
          Note on connecting to the network 
     

In this example, this reply isn’t initiated by any particular command. The code is `OPER_MESSAGE`, and the description indicates the message the oper is giving to newly-connected users.
     
### 
          Message History 
     

In this example, the failure isn’t initiated by any particular command. The code is `ACCOUNT_REQUIRED_TO_CONNECT`, and the description tells the user that they need an account to connect to the network.

Software supporting standard-replies: briskd, Ergo, InspIRCd, juno, UnrealIRCd, AdiIRC, bIRC, catgirl, Circe, Halloy, IRCafe, Mango, mIRC, senpai, ZoiteChat, IRCCloud, Tubes, Obby, Eggdrop, Limnoria, Kitteh IRC Client Library, Matrix2051

### 使用例

```
FAIL * NEED_REGISTRATION :You need to be registered to continue
NOTE AUTHENTICATE ACCOUNT_PASSPHRASE_UPDATED :Your passphrase hash has been automatically updated to use our new, more secure method
```

```
Client: ACC REGISTER * mailto:dan@examplecom passphrase :this is my passphrase
Server: FAIL ACC REG_INVALID_CALLBACK REGISTER :Email address is not valid
```

```
Client: BOX STACK CLOCKWISE UPRIGHT FROM_START b1,x2,z3
Server: FAIL BOX BOXES_INVALID STACK CLOCKWISE :Given boxes are not supported
```

### 関連項目

- FAIL コマンド（コマンド）
- WARN コマンド（コマンド）
- NOTE コマンド（コマンド）
- CAP: standard-replies（CAP 能力）

---

## Strict Transport Security
<!-- slug: ext-extensions-sts -->
**分類:** IRCv3 拡張仕様
**仕様URL:** https://ircv3.net/specs/extensions/sts
**出典:** IRCv3: Strict Transport Security https://ircv3.net/specs/extensions/sts

### 書式

```
  Insecure Client: CAP LS 302
           Server: CAP * LS :sts=port=6697
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

Copyright © 2015-2017 Attila Molnar <attilamolnar@hush.com>

Copyright © 2016-2017 James Wheare <james@irccloud.com>

Unlimited redistribution and modification of this document is allowed provided that the above copyright notice and this permission notice remains intact.
   

     
          Description 
     
Strict Transport Security (STS) is a mechanism which allows servers to advertise a policy that clients should only connect to them over a secure connection.

The policy is communicated to clients via the STS capability and should be processed by the client at capability negotiation time.

The name of the STS capability is `sts`.

The value of the capability specifies the duration during which the client MUST only connect to the server securely (using TLS, aka. SSL), and the port number to use for secure connections.

Clients MUST use sufficient certificate verification to ensure the connection is secure without any errors. This might involve validation against a system root certificate bundle or a user-specified trust root.

In server software, this capability MUST be made available as an optional configuration setting. Server administrators might have valid reasons not to enable it.
     
          Details 
     
When enabled, the capability has a REQUIRED value: a comma (`,`) (0x2C) separated list of tokens. Each token consists of a key which might have a value attached. If there is a value attached, the value is separated from the key by an equals sign (`=`) (0x3D). That is, `<key>[=<value>][,<key2>[=<value2>][,<keyN>[=<valueN>]]]`. Keys specified in this document MUST only occur at most once.

Clients MUST ignore every token with a key that they don’t understand.

An STS policy has several parts:

 
- An **upgrade policy**, expressed via the `port` key. *REQUIRED* on an insecure connection.
 
- A **persistence policy**, expressed via the `duration` key *REQUIRED* on a secure connection.
 
- A **preload policy**, expressed via the `preload` key *OPTIONAL* on a secure connection.

If any required part is missing from the STS policy, clients MUST continue as if no STS policy was advertised.

Servers MAY advertise all STS policy parts together on both secure and insecure connections. Clients MUST only respect each policy part on the appropriate connection type.

See the capability negotiation specification for more information about capabilities with values.
     
### 
          Mechanism 
     

When a client sees an STS upgrade policy over an insecure connection, it MUST first establish a secure connection (see the `port` key) and confirm that the STS persistence policy is present.

Once a client has connected securely, and it has verified that an STS persistence policy is in place, it then MUST only use a secure transport to connect to the server at the requested hostname in future, until the policy expires (see the `duration` key). Once an STS persistence policy has been verified, clients MUST refuse to connect if a secure connection cannot be established to the server for any reason during the lifetime of the policy.

If the secure connection succeeds but an STS persistence policy is not present, the client SHOULD continue using the secure connection for that session. This allows servers to upgrade client connections without committing to a more permanent STS policy.

Clients MUST NOT request this capability with `CAP REQ`. Servers MAY reply with a `CAP NAK` message if a client requests this capability.

Servers MAY communicate changes to their STS persistence policy using the `CAP NEW` command provided by `cap-notify` or CAP Version `302`. Clients MUST store or update an STS policy for the hostname of a securely connected server if they receive a new STS capability notification.

Servers MUST NOT send `CAP DEL` to disable this capability, and clients MUST ignore any attempts to do so. The mechanism for disabling an STS persistence policy is described in the `duration` key section.
     
### 
          The `port` key 
     

This key indicates the port number for making a secure connection. This key’s value MUST be a single port number.

If the client is not already connected securely to the server at the requested hostname, it MUST close the insecure connection and reconnect securely on the stated port.

To enforce an STS upgrade policy, servers MUST send this key to insecurely connected clients. Servers MAY send this key to securely connected clients, but it will be ignored.
     
### 
          The `duration` key 
     

This key is used on secure connections to indicate how long clients MUST continue to use secure connections when connecting to the server at the requested hostname. The value of this key MUST be given as a single integer which represents the number of seconds until the persistence policy expires.

To enforce an STS persistence policy, servers MUST send this key to securely connected clients. Servers MAY send this key to all clients, but insecurely connected clients MUST ignore it.

Clients MUST reset the STS policy expiry time for a requested hostname every time a valid persistence policy with a `duration` key is received on a secure connection.

A `duration=0` value indicates a disabled STS persistence policy with an immediate expiry. This value MAY be used by servers to remove a previously set policy.

When an STS persistence policy expires, clients MAY continue to connect securely to the server at the requested hostname, but they are no longer required to pre-emptively upgrade insecure connections. Clients MUST still respect any STS upgrade policies encountered when a persistence policy is expired or disabled.
     
### 
          The `preload` key 
     

This OPTIONAL key, if present on a secure connection, indicates that the server agrees to be included in STS preload lists. If it has a value, the value MUST be ignored.

Servers MAY send this key to all clients, but insecurely connected clients MUST ignore it.

Preload list providers MUST only consider hosts for inclusion after validating their connection security and ensuring a valid STS policy with a `preload` key is in place. This allows IRC network administrators to opt-in for inclusion in preload lists.

Servers SHOULD be prepared to offer secure connections for the long term when enabling a preload policy. Timely removal of hostnames from preload lists might not be possible.

Preload list providers SHOULD consider STS persistence policy durations and MAY set minimum duration requirements prior to inclusion. Clients using preload lists SHOULD consider how their release cycle compares to any duration requirements imposed by list providers.
     
### 
          Server Name Indication 
     

Before advertising an STS persistence policy over a secure connection, servers SHOULD verify whether the hostname provided by clients, for example, via TLS Server Name Indication (SNI), has been whitelisted by administrators in the server configuration.

If no hostname has been provided for the connection, an STS persistence policy SHOULD NOT be advertised.

This allows server administrators to retain control over which hostnames are STS-enabled in case the server is accessible on multiple hostnames. It is possible that a server uses a wildcard certificate or a certificate with Subject Alternative Names but its administrators only wish to advertise STS on a subset of its hostnames.

Take for example a server presenting a wildcard certificate for `*.example.net`. The hostnames `irc.example.net`, `example.net`, `www.example.net` and `test.example.net` all point to the same IP address. The server administrators may only wish to have STS enabled for `irc.example.net`, but no other hostname.

IRCd software SHOULD allow for each part of the STS policy to be configured per hostname. This allows server administrators to, for example, enable STS persistence on all hostnames, but only enable a preload policy for a subset of them.

SNI hostname verification is not available on insecure connections, so it might not be possible to configure a variable upgrade policy for multiple hostnames that share an IP address.
     
### 
          Rescheduling expiry on disconnect 
     

IRC connections can be long-lived. Connections that last for more than a month are not uncommon. When a client activates an STS persistence policy for a hostname on a long-lived connection, the expiry time might be reached by the time the connection closes. However, the server might still have an STS policy in place.

To avoid an early STS policy expiry, clients MUST reschedule the expiry time when closing connections. The new expiry time is calculated by adding the policy duration as last advertised by the server to the time the connection is closed.
     
          General Security considerations 
     
This section is non-normative.
     
### 
          STS policy stripping 
     

It’s possible for an attacker to remove the STS `port` value from an initial connection established via an insecure connection, before the policy has been cached by the client. This represents a bootstrap MITM (man-in-the-middle) vulnerability.

Clients might choose to mitigate this risk by implementing features such as user-declared and preloaded STS policies.
     
### 
          Denial of Service 
     

STS could result in a Denial of Service (DoS) on IRC servers in a number of ways. A non-exhaustive list of examples might include:

 
- 
   An attacker could inject an STS policy into an insecure connection that causes clients to reconnect on a secure port under the attacker’s control. If this secure connection succeeds, an unwanted policy could be set for the host and persist in clients even after an administrator has regained control of their server.
 
 
- 
   A 3rd party sets up a hostname with DNS pointing to a server they don’t control, and the hostname isn’t covered by the server’s certificate. This configuration already fails certificate validation, but users might be relying on it for insecure access. If the server administrators enable STS on the server, users would no longer be able to connect with that hostname.
 
 
- 
   An attacker could trick a user into declaring a manual STS policy in their client for an insecure hostname.
 
 
- 
   A server administrator might configure an STS policy for a server whose secure capabilities are later disabled. For example, their host certificate is allowed to expire without being renewed, or is deemed insecure by newly exposed weak cipher suites.
 

These issues are not vulnerabilities with STS itself, but rather are compounding issues for configuration errors, or issues involving vulnerable systems exploited by other means.

Clients and servers can mitigate many of these issues by adopting mechanisms such as preload lists described in the following implementation consideration sections
     
          Client implementation considerations 
     
This section is non-normative.

For increased user protection and more advanced management of cached STS policies, clients might consider implementing features such as the following:
     
### 
          Rescheduling while connected 
     

In addition to rescheduling expiry on disconnect, clients might choose to periodically reschedule policy expiry while connected as well. This could provide extra protection in the case of a sudden power failure, for example.

An appropriate period for rescheduling expiry while connected might depend on the policy’s duration. For instance, a longer policy duration might warrant less frequent rescheduling.
     
### 
          No immediate user recourse 
     

If a client fails to establish a secure connection to a hostname with an active STS policy, there should be no immediate user recourse to bypass the failure. Clients should treat a failure to establish a secure connection to an STS-enabled host as a critical error, and shouldn’t offer a prominent way to retry it insecurely. For example, the user should not be presented with a dialog that allows them to proceed with the connection with a click. Users should instead be required to retry the connection manually at a later time.

This advice is intended to avoid teaching users that strict security errors can be ignored, and to offer an extra layer of protection from man-in-the-middle attacks.
     
### 
          User-declared STS policy 
     

Clients might consider allowing users to explicitly define an STS policy for a given host, before any interaction with the host. This could help prevent a bootstrap MITM vulnerability as discussed in the STS policy stripping section.
     
### 
          STS policy deletion or rejection 
     

Clients might consider allowing users or administrators to reject or remove cached STS policies on a per-host basis, in case a server’s policy is accidentally or maliciously injected on a secure connection.

Such a feature should be made available very carefully from both user interface and security standpoints. Deleting or rejecting a cache entry for a known STS host should be a very deliberate and well-considered act – it shouldn’t be something that users get used to doing as a matter of course: e.g., just “clicking through” in order to get work done. In other words, these features should not violate the no immediate user recourse section.
     
          Server implementation considerations 
     
This section is non-normative.
     
### 
          Policy expiry time 
     

Network administrators should consider whether their policy duration represents a constant value into the future, or a fixed expiry time.

Constant values into the future can be achieved by a configured number of seconds being sent in the `duration` key on each connection attempt.

Fixed expiry times will involve a dynamic `duration` value being calculated on each connection attempt.

Server implementers should be aware that fixed expiry times might not be precisely guaranteed in the case where clients reschedule policy expiry on disconnect, or periodically while connected.

Which approach to take will depend on a number of considerations. For example, a server might wish their STS Policy to expire at the same time as their hostname certificate. Alternatively, a server might wish their STS policy to last for as long as possible.

Server administrators should be aware of the ability to set a `duration=0` value at any time to revoke an STS policy if secure connections are no longer enabled for their servers.

Server implementations should consider using a default value of `duration=0` in their example configurations. This will require server administrators to deliberately choose an expiry according to their specific needs rather than (perhaps unknowingly) rely on an arbitrary generic value.
     
### 
          Offering multiple IRC servers at alternate ports on the same hostname 
     

An STS policy is imposed for all connections to a hostname. This can create issues when attempting to run multiple IRC servers that share a hostname but use different ports.

For example, a single host might run a production IRC server which advertises an STS policy and another, insecure IRC server on a different port for testing purposes. STS capable clients will lose the ability to connect to the testing server once an STS policy is established for the production server.

To avoid these issues, servers can be offered on separate hostnames, perhaps using subdomains.
     
          Relationship with other specifications 
     
This section is non-normative.
     
### 
          Relationship with STARTTLS 
     

STARTTLS is a mechanism for upgrading a connection which has started out as an insecure connection to a secure connection without reconnecting to a different port. This means a server can offer both insecure and secure connections on the same port for compatible clients at the cost of more complex implementations in both clients and servers.

In practice, switching protocols in the middle of the stream has proven to be complicated enough that only a small number of clients bothered implementing STARTTLS.

STS expects that servers instead offer a port that directly services secure connections and it is incompatible with servers that offer secure connections only via STARTTLS on an insecure port.
     
### 
          Relationship with the `tls` capability 
     

The `tls` capability is a hint for clients that secure connection support is available via STARTTLS.

STS is an improved solution and should be considered a replacement for multiple reasons.

 
- 
   STS is not merely a hint but requires conforming clients to switch to a secure connection. This means that bookmarked servers are upgraded to use secure connections, even if the bookmark was originally set up to use insecure connections.
 
 
- 
   STS mandates that clients only attempt secure connections once a policy has been established, reducing the possibility of users being fooled into allowing a man-in-the-middle attack by downgrading their secure connections to insecure ones. The `tls` capability has no such provision.
 
 
- 
   STS is more flexible, as server administrators can configure the lifetime of a policy.
 

     
          Examples 
     
     
### 
          Redirecting to a secure port with an upgrade policy 
     

A server tells a client connecting insecurely to connect securely on port 6697.

After the exchange, the client disconnects and reconnects securely to the same hostname on port 6697.
     
### 
          Setting an STS persistence policy with a duration 
     

A server tells a secure client to only use secure connections for roughly 6 months.

Until the policy expires:

 
- The client will continue use the port it is currently connected on connect securely in future.
 
- It will not make any insecure connection attempts to the same hostname.

     
### 
          Ignoring an invalid request 
     

A server tells an insecure client to use secure connections for roughly 6 months. There is no port advertised.

The client ignores this because it has received an STS persistence policy over an insecure connection and the STS cap doesn’t contain an upgrade policy.
     
### 
          Handling tokens with unknown keys 
     

A server tells a secure client to use secure connections for roughly a year, but the value of the STS capability also contains tokens the client doesn’t recognise.

The client ignores the keys it does not understand and until the policy expires:

 
- The client will use the port it is currently connected to in the future to connect securely.
 
- It will not make any insecure connection attempts to the same host.

     
### 
          Handling 0 `duration` 
     

A server tells a client that is already connected securely to remove the STS policy immediately.

If the client has an STS policy stored for the host it clears the policy. Future attempts to connect insecurely will be allowed.
     
### 
          Rescheduling expiry on disconnect 
     

A client securely connects to a server, which advertises an STS policy.

The client saves the policy and notes that it will expire in 2592000 seconds (roughly one month). It completes registration, then proceeds as usual.

After 48 hours, the client disconnects.

The policy is still valid, so the client reschedules expiry for 2592000 seconds from the time of disconnection.
     
### 
          Updating an STS policy with CAP NEW 
     

A server updates an sts policy by sending a CAP NEW notification.

If the client has an STS policy stored for the host it updates the policy to expire after 31536000 seconds. Otherwise a new policy is saved for the server.
     
### 
          Removing an STS policy with CAP NEW 
     

A server removes an sts policy by sending a CAP NEW notification.

If the client has an STS policy stored for the host it clears the policy. Future attempts to connect insecurely will be allowed.
     
### 
          Receiving CAP DEL 
     

A server makes an invalid attempt to remove an sts policy by disabling the CAP.

The client will ignore this attempt and only rely on receiving a duration of 0 to disable STS policies.
     
### 
          Enabling an STS preload policy 
     

A client securely connects to a server, which advertises an STS policy and opts in to preload lists.

Software supporting sts: briskd, Ergo, IRCCloud Teams, InspIRCd, UnrealIRCd, AdiIRC, bIRC, glirc, Mango, mIRC, ZoiteChat, IRCCloud, The Lounge, Palaver, IRCCloud (as Server), pounce (as Server), BitBot, Limnoria, girc, ircrobots, Kitteh IRC Client Library

### 使用例

```
Secure Client: CAP LS 302
       Server: CAP * LS :sts=duration=15552000
```

```
  Insecure Client: CAP LS 302
           Server: CAP * LS :sts=duration=15552000
```

```
Secure Client: CAP LS 302
       Server: CAP * LS :sts=unknown,duration=31536000,foo=bar
```

### 関連項目

- CAP: sts（CAP 能力）

---

## userhost-in-names Extension
<!-- slug: ext-extensions-userhost-in-names -->
**分類:** IRCv3 拡張仕様
**仕様URL:** https://ircv3.net/specs/extensions/userhost-in-names
**出典:** IRCv3: userhost-in-names Extension https://ircv3.net/specs/extensions/userhost-in-names

### 書式

```
--> NAMES #atheme
:irc.bnc.im 353 guest = #atheme :Rylee!rylai@localhost somasonic!andrew@somasonic.org
:irc.bnc.im 366 guest #atheme :End of /NAMES list
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

Copyright © 2013 Mantas Mikulėnas <grawity@gmail.com>

Unlimited redistribution and modification of this document is allowed provided that the above copyright notice and this permission notice remains intact.
   

     
          Description 
     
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

原典に記述例はありません。

### 関連項目

- UHNAMES パラメータ（ISUPPORT パラメータ）
- CAP: userhost-in-names（CAP 能力）

---

## UTF8ONLY ISUPPORT token
<!-- slug: ext-extensions-utf8-only -->
**分類:** IRCv3 拡張仕様
**仕様URL:** https://ircv3.net/specs/extensions/utf8-only
**出典:** IRCv3: UTF8ONLY ISUPPORT token https://ircv3.net/specs/extensions/utf8-only

### 書式

```
Client: PRIVMSG #ircv3 :<non-utf-8 message>
Server: FAIL PRIVMSG INVALID_UTF8 :Message rejected, your IRC software MUST use UTF-8 encoding on this network
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

Copyright © 2021 Daniel Oaks <daniel@danieloaks.net>

Copyright © 2021 Shivaram Lingamneni <slingamn@cs.stanford.edu>

Unlimited redistribution and modification of this document is allowed provided that the above copyright notice and this permission notice remains intact.
   

     
          Introduction 
     
IRC predates the Unicode standard. Consequently, although UTF-8 has been widely adopted on IRC, clients cannot assume that all IRC data is UTF-8. This specification defines a way for servers to advertise that they only allow UTF-8 on their network, letting clients change their processing of outgoing and incoming messages accordingly.
     
          The `UTF8ONLY` ISUPPORT token 
     
This specification introduces a new token `UTF8ONLY` that servers can include in their ISUPPORT (`005`) output. Servers publishing this token MUST NOT relay content (such as `PRIVMSG` or `NOTICE` message data, channel topics, or realnames) containing non-UTF-8 data to clients. Clients implementing this specification MUST NOT send non-UTF-8 data to the server once they have seen this token. Server handling of such messages is implementation-defined; for example, they MAY send the `INVALID_UTF8` code described below, or respond in some other way.

If a client implementing this specification sees this token, they MUST set their outgoing encoding to UTF-8 without requiring any user intervention. This allows clients to work transparently on networks that only allow UTF-8 traffic.
     
          The `INVALID_UTF8` standard replies code 
     
This is a code that can be used with the standard replies specification. When sent with the `FAIL` command, it indicates that the client’s message was rejected because it contained invalid UTF-8 data. When sent with the `WARN` command, it indicates that the message was modified but still accepted.
     
          Examples 
     
     
          Implementation considerations 
     
This section is non-normative.

Implementations must ensure that if they truncate messages to meet a length limit, they do not do so in the middle of a UTF-8-encoded codepoint.

Software supporting UTF8ONLY: briskd, Ergo, InspIRCd, juno, UnrealIRCd, AdiIRC, bIRC, Halloy, KVIrc, Mango, mIRC, Srain, WeeChat, ZoiteChat, soju (as Server), soju (as Client), Limnoria, Matrix2051

### 使用例

```
Client: USER u s e :<non-utf8 realname>
Server: FAIL USER INVALID_UTF8 :Message rejected, your IRC software MUST use UTF-8 encoding on this network
```

```
Client: PRIVMSG #ircv3 :<non-utf-8 message>
Server: WARN PRIVMSG INVALID_UTF8 :Your message was not correctly encoded as UTF-8 and had to be modified
```

### 関連項目

- Feature Advertisement（機能広告）（基盤・書式・接続登録）
- UTF8ONLY パラメータ（ISUPPORT パラメータ）

---

## WebIRC Extension
<!-- slug: ext-extensions-webirc -->
**分類:** IRCv3 拡張仕様
**仕様URL:** https://ircv3.net/specs/extensions/webirc
**出典:** IRCv3: WebIRC Extension https://ircv3.net/specs/extensions/webirc

### 書式

```
WEBIRC password gateway hostname ip [:option1 option2...]
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

Copyright © 2017 MuffinMedic

Copyright © 2017 Darren Whitlen <prawnsalad@kiwiirc.com>

Unlimited redistribution and modification of this document is allowed provided that the above copyright notice and this permission notice remains intact.
   

     
          Motivation 
     
This specification is intended to document the existing `WEBIRC` command that is already in use by multiple IRC servers and WebIRC gateways to provide a standard specification for implementation. This specification does not add any new features or changes, although new features, such as use of public-key cryptography instead of password authentication, can be submitted as extensions.
     
          Introduction 
     
When a user connects through an indirect connection to the IRC server, the user’s actual IP address and hostname are not visible. The `WEBIRC` command allows the WebIRC gateway to pass on the user’s actual IP address and hostname to the IRC server. This information can be used by the network as if the user was connecting directly.
     
          Format 
     
The `WEBIRC` command MUST be the first command sent from the WebIRC gateway to the IRC server and MUST be sent before capability negotiation.

The `WEBIRC` command takes four or five parameters: `password `, `gateway`, `hostname`, `ip`, and `options`.

 
- `password` Password authenticating the WebIRC gateway to the IRC server which must be agreed upon ahead of time
 
- `gateway` WebIRC gateway service name
 
- `hostname` User’s resolved hostname
 
- `ip` IPv4 or IPv6 address of the connecting user. If the IP address cannot be resolved to a DNS name, the IP address MUST be sent as both the `hostname` and `ip`. If the IP address is an IPv6 address beginning with a colon, it MUST be sent with a canonically-acceptable preceding zero.
 
- `options` is an optional set of space-separated arguments detailing other information about the connection.

If forward and reverse DNS do not match, the IP address SHOULD be sent as the `hostname` and the unverified `hostname` SHOULD NOT be sent (see Security Considerations). If the connection fails to the IRC server, the WebIRC gateway MUST return an `ERROR` with an appropriate message and terminate the connection.

Note: Previous implementations referred to the `gateway` field as `user`. This change is for documentation clarity only and maintains compatibility with all existing implementations.
     
### 
          Options 
     

The `options` parameter is a space-separated set of additional arguments, each argument having the form `<name>[=<value>]`.

The option values are escaped using the same escaping method as message tags values. It is acknowledged that some of the escaping rules are not strictly required, but the same escaping method is used for consistency.

These options are defined and may be sent by clients while connecting:

 
- `secure`: This flag indicates that the client has a TLS-secured connection to the gateway. Servers MUST ONLY treat the connection as secure if this flag is sent and the connection from the gateway to the server is also secure with TLS.
 
- `remote-port=<port>`: This flag indicates the remote port the client has connected to the gateway from.
 
- `local-port=<port>`: This flag indicates the port the gateway accepted the client connection on (e.g. `6697`, `6667`).
 
- `certfp-<algo>=<fingerprint>`: This flag indicates the TLS client certificate fingerprint supplied to the WebIRC gateway by the user’s actual client application.
 
- `spkifp-<algo>=<fingerprint>`: This flag indicates the public key fingerprint for the TLS client certificate supplied to the WebIRC gateway by the user’s actual client application.

`<algo>` should be the hash algorithm used to produce the fingerprint supplied such as `sha-256`. Its value should be taken from IANA’s Hash Function Textual Names registry, or if using an algorithm not listed should use a name consisting of only lower case letters, numbers or hyphens.

`<fingerprint>` should be the hash of the certificate (certfp) or public key (spkifp) encoded in hexadecimal without colon (:) separators. Servers should accept either upper case or lower case hexadecimal characters.

Servers MUST be able to handle options that don’t currently have defined values gaining values in the future. For example, they MUST treat the options `secure` and `secure=examplevalue123` in exactly the same way.
     
### 
          Examples 
     

Generic format.

IP address resolves to hostname.

IP address does not resolve to hostname.

Secure connection.

Secure connection with ports passed through.

Secure connection including a client certificate fingerprint using the sha-256 hash algorithm.

Error from invalid password.

     
          Use Cases 
     
Webchat applications that proxy the connection to the IRC server are the primary intended use case. WebIRC allows network and channel operators to use available moderation and security tools to their full extent by exposing user IP addresses and hosts.

Other use cases include bouncer services that wish to pass user information to the IRC server.
     
          Limitations 
     
WebIRC requires that the both WebIRC gateway and IRC server be configured to accept the connection in advance. Specific recommendations are outlined below in the Security Considerations section.
     
          Security Considerations 
     
WebIRC allows anyone with a valid password to successfully connect to the IRC server and spoof any desired hostname. IRC servers SHOULD use secure passwords and SHOULD whitelist the IP addresses for the allowed WebIRC gateway servers. If the `WEBIRC` command does not originate from a whitelisted IP address or uses an incorrect password, the gateway SHOULD close any connections with an `ERROR` command.

Because the possibility for hostname spoofing exists, IRC servers MAY attempt to further validate or resolve hostnames and match them to an IP address. It is the responsibility of IRC servers to verify the authenticity of connecting users and perform additional security checks as they see fit. To assist network operators and prevent abuse, IRC servers SHOULD show when a WebIRC connection is in use and SHOULD provide the original host when possible. This behavior is non-normative and implementation defined.
     
          Errata 
     
A previous version of this specification did not include handling the occurrence of an IPv6 address beginning with a colon, which would break the message argument format.

Software supporting WebIRC: briskd, Codename IRCat, Ergo, ircd-hybrid, InspIRCd, ircu2, Nefarious IRCu, Solanum, UnrealIRCd, The Lounge, girc, Kitteh IRC Client Library, Biboumi

### 使用例

```
WEBIRC hunter2 ExampleGateway 3-100-51-198.location.example-isp.com 198.51.100.3
```

```
WEBIRC hunter2 ExampleGateway 198.51.100.3 198.51.100.3
```

```
WEBIRC hunter2 ExampleGateway 198.51.100.3 198.51.100.3 secure
```

### 関連項目

- WEBIRC コマンド（コマンド）

---

## WebSocket support
<!-- slug: ext-extensions-websocket -->
**分類:** IRCv3 拡張仕様
**仕様URL:** https://ircv3.net/specs/extensions/websocket
**出典:** IRCv3: WebSocket support https://ircv3.net/specs/extensions/websocket

### 書式

```
let socket = new WebSocket('wss://ws.example.org', ['text.ircv3.net']);
socket.addEventListener('open', () => {
	socket.send('USER 0 0 0 0');
	socket.send('NICK bob');
});
socket.addEventListener('message', event => processLine(event.data));
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

Copyright © 2021 Shivaram Lingamneni <slingamn@cs.stanford.edu>

Unlimited redistribution and modification of this document is allowed provided that the above copyright notice and this permission notice remains intact.
   

     
          Introduction 
     
This specification describes a mechanism for WebSocket-based clients (in particular, web-based IRC clients running in the browser) to connect to IRC networks.
     
          WebSocket features and encoding 
     
WebSocket is a message-based protocol, i.e., it handles message fragmentation and termination internally. It offers two message types, binary and text; each has advantages and disadvantages as a transport for IRC. Binary messages can transport arbitrary bytes and therefore any valid IRC line, while text messages must consist entirely of UTF-8 data. Consequently, binary frames are necessary to fully support IRC communities that use encodings other than UTF-8. On the other hand, given that web browsers are pushing increasingly towards UTF-8 as the default encoding for HTML5 documents and scripting languages, text messages make it simpler to achieve a correct implementation on the client side.

We define two WebSocket subprotocols: `binary.ircv3.net` and `text.ircv3.net`. Servers implementing this specification MUST support both subprotocols in standard configurations. Clients implementing this specification MUST initially request one or both of these subprotocols, in order of preference (most preferred first). The server MUST accept any subprotocol it supports, respecting the client’s order of preference. If no subprotocol can be agreed on, the server MAY continue connection establishment without sending the `Sec-WebSocket-Protocol` header.

If `binary.ircv3.net` is negotiated, then client and server will exchange binary messages; if `text.ircv3.net` is negotiated, then they will exchange text messages.  If no subprotocol is successfully negotiated, server and client MAY implement fallbacks designed for compatibility with legacy software; the exact behavior is left implementation-defined.

In all cases, the message format is the same: each message MUST consist of a single IRC line, except that servers and clients MUST NOT include trailing `\r` or `\n` characters in the message.

Maximum message size is reduced by two bytes accordingly (ie. to 510 bytes by default for the non-tags part of a message), to account for the server automatically inserting `\r\n`.

Servers MUST NOT relay non-UTF-8 content to clients using text messages, since this may result in those clients being disconnected by the browser. Servers MAY replace non-UTF-8 bytes with the UTF-8 encoding of the Unicode replacement character `�` (`U+FFFD`).
     
          Client example 
     

     
          Security considerations 
     
Clients and servers SHOULD impose limits on the maximum size of messages they will accept, in order to prevent denial-of-service attacks. The limits SHOULD reflect the increased total line lengths allowed by the `message-tags` specification.
     
          Other implementation considerations 
     
This section is non-normative.

Given the numerous implementations in the wild predating this specification, servers and clients should strive for maximum compatibility.

Servers may wish to support legacy clients that do not negotiate a subprotocol. For example, when no subprotocol is negotiated, servers could accept either incoming message type, while using a fixed (or operator-configurable) message type for outgoing messages. Alternatively, they could autodetect the outgoing message type based on the type of the first incoming message sent by the client.

Similarly, clients may wish to support legacy servers that are unaware of subprotocols. The standard JavaScript API for WebSockets will fail the WebSocket connection if none of the client’s desired subprotocols could be negotiated. In this case, the client could attempt another connection without subprotocol negotiation.

Some servers might support non-standard configurations where only one subprotocol is accepted. Clients can request both subprotocols to ensure compatibility with these server configurations.

Software supporting WebSockets: briskd, Ergo, InspIRCd, ircu2, UnrealIRCd, bIRC, Halloy, Mango

### 使用例

原典に記述例はありません。

### 関連項目

- なし

---

## WHOX
<!-- slug: ext-extensions-whox -->
**分類:** IRCv3 拡張仕様
**仕様URL:** https://ircv3.net/specs/extensions/whox
**出典:** IRCv3: WHOX https://ircv3.net/specs/extensions/whox

### 書式

```
WHO <mask> [%<fields>[,<token>]]
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

Copyright © 2021 Simon Ser <contact@emersion.fr>

Unlimited redistribution and modification of this document is allowed provided that the above copyright notice and this permission notice remains intact.
   

     
          Introduction 
     
The WHOX extension allows clients to request additional fields in the `WHO`
response (e.g. account name) or omit default fields (e.g. username and
hostname).
     
          `ISUPPORT` token 
     
Servers supporting this specification MUST include the `WHOX` token in
`RPL_ISUPPORT` without any value. Clients MUST accept `WHOX` tokens with a
value for forwards compatibility.
     
          Extended `WHO` command 
     
The `WHO` command is extended with an optional argument:

The second argument contains a percent character followed by a list of fields
requested by the client. Each field is represented by a letter. The standard
fields are:

 
- `t`: return the `<token>` specified by the client
 
- `c`: return an arbitrary channel the client is joined to
 
- `u`: return the username
 
- `i`: return the IP address
 
- `h`: return the hostname
 
- `s`: return the server name
 
- `n`: return the nickname
 
- `f`: return the `WHO` flags (away, server operator, etc)
 
- `d`: return the hop count (distance)
 
- `l`: return the number of seconds the user has been idle for
 
- `a`: return the account name
 
- `o`: return the channel op level
 
- `r`: return the realname

Servers MAY support additional non-standard fields. Servers MUST NOT rely on
the ordering of the fields.

Clients can also specify a token which will be returned by the server in the
replies. The token MUST contain only digit characters and MUST contain at most
3 characters. Clients MUST NOT include ‘t’ in `<fields>` without specifying a
token.

Servers MAY support additional non-standard flags before the percent character.

The server will reply with zero, one or more `RPL_WHOSPCRPL` replies, followed
by a final `RPL_ENDOFWHO` reply. Servers MUST NOT send `RPL_WHOREPLY` replies.
     
          `RPL_WHOSPCRPL` (354) numeric reply 
     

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
     
          Examples 
     
     
### 
          Without a token 
     

     
### 
          With a token 
     

   Software supporting WHOX: briskd, Ergo, IRCCloud Teams, ircd-hybrid, InspIRCd, ircu2, juno, Nefarious IRCu, Solanum, UnrealIRCd, AdiIRC, bIRC, glirc, Halloy, IRCafe, Irssi, Konversation, KVIrc, Mango, mIRC, Mozilla Thunderbird, Quassel, senpai, WeeChat, ZoiteChat, gamja, IRCCloud, Kiwi IRC, The Lounge, PIRC.pl web client, Obby, Goguma, Quasseldroid, IRCCloud (as Server), pounce (as Server), pounce (as Client), soju (as Server), soju (as Client), ZNC (as Server), ZNC (as Client), BitBot, Eggdrop, Limnoria, Sopel (ex Willie), PyLink (clientbot mode)

### 使用例

```
:<server> 354 <client> [token] [channel] [user] [ip] [host] [server] [nick] [flags] [hopcount] [idle] [account] [oplevel] [:realname]
```

```
WHO cooluser %cuhnar
:irc.example.org 354 mynick #ircv3 ~cooluser coolhost cooluser coolaccount :Cool User
:irc.example.org 315 mynick cooluser :End of WHO list
```

```
WHO #ircv3 %afnt,42
:irc.example.org 354 mynick #ircv3 42 cooluser H coolaccount
:irc.example.org 354 mynick #ircv3 42 cooloper H* cooloper
:irc.example.org 315 mynick #ircv3 :End of WHO list
```

### 関連項目

- RPL_WHOSPCRPL (354)（numeric 応答）
- WHOX パラメータ（ISUPPORT パラメータ）
- CAP: whox（CAP 能力）

---
