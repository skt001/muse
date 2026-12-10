# BOT 運用: IRCv3 拡張仕様

出典の原典規定は各項目の「根拠・理由」を参照してください。対応する要素の説明は IRC リファレンス側の同名項目にあります。
対象: BOT 運用分類「IRCv3 拡張仕様」（48 項目）。

## chathistory Batch Type
<!-- slug: ext-batches-chathistory -->
**分類:** BOT 運用 / IRCv3 拡張仕様
**区別:** 混合（方向は仕様・具体は運用）

### 書式

```
:irc.host BATCH +sxtUfAeXBgNoD chathistory #channel
@batch=sxtUfAeXBgNoD;time=2015-06-26T19:40:31.230Z :foo!foo@example.com PRIVMSG #channel :I like turtles.
@batch=sxtUfAeXBgNoD;time=2015-06-26T19:43:53.410Z :bar!bar@example.com NOTICE #channel :Tortoises are better.
@batch=sxtUfAeXBgNoD;time=2015-06-26T19:48:18.140Z :irc.host PRIVMSG #channel :Squishy animals are inferior to computers.
:irc.host BATCH -sxtUfAeXBgNoD
```

### 判断

- クライアント発（下流 → BOT → 上流）: 変換する
- サーバー発（上流 → BOT → 下流）: 変換する

### 根拠・理由

拡張仕様は要素の集合として定義されるため、要素ごとの判断が正本です。

### 変換の内容

この拡張を構成する CAP・コマンド・タグ・numeric の各項目に従います。能力の有効化は両接続で分離します。

### 関連項目

- IRC リファレンス: chathistory Batch Type（IRCv3 拡張仕様）

---

## netsplit and netjoin Batch Types
<!-- slug: ext-batches-netsplit -->
**分類:** BOT 運用 / IRCv3 拡張仕様
**区別:** 混合（方向は仕様・具体は運用）

### 書式

```
:irc.host BATCH +yXNAbvnRHTRBv netsplit irc.hub other.host
@batch=yXNAbvnRHTRBv :aji!a@a QUIT :irc.hub other.host
@batch=yXNAbvnRHTRBv :nenolod!a@a QUIT :irc.hub other.host
@batch=yXNAbvnRHTRBv :jilles!a@a QUIT :irc.hub other.host
:irc.host BATCH -yXNAbvnRHTRBv
```

### 判断

- クライアント発（下流 → BOT → 上流）: 変換する
- サーバー発（上流 → BOT → 下流）: 変換する

### 根拠・理由

拡張仕様は要素の集合として定義されるため、要素ごとの判断が正本です。

### 変換の内容

この拡張を構成する CAP・コマンド・タグ・numeric の各項目に従います。能力の有効化は両接続で分離します。

### 関連項目

- IRC リファレンス: netsplit and netjoin Batch Types（IRCv3 拡張仕様）

---

## channel-context client tag
<!-- slug: ext-client-tags-channel-context -->
**分類:** BOT 運用 / IRCv3 拡張仕様
**区別:** 混合（方向は仕様・具体は運用）

### 書式

```
+channel-context=<channel>
```

### 判断

- クライアント発（下流 → BOT → 上流）: 変換する
- サーバー発（上流 → BOT → 下流）: 変換する

### 根拠・理由

拡張仕様は要素の集合として定義されるため、要素ごとの判断が正本です。

### 変換の内容

この拡張を構成する CAP・コマンド・タグ・numeric の各項目に従います。能力の有効化は両接続で分離します。

### 関連項目

- IRC リファレンス: channel-context client tag（IRCv3 拡張仕様）
- @+channel-context タグ（メッセージタグ）

---

## react client tag
<!-- slug: ext-client-tags-react -->
**分類:** BOT 運用 / IRCv3 拡張仕様
**区別:** 混合（方向は仕様・具体は運用）

### 書式

```
+draft/react=<reaction>
```

### 判断

- クライアント発（下流 → BOT → 上流）: 変換する
- サーバー発（上流 → BOT → 下流）: 変換する

### 根拠・理由

拡張仕様は要素の集合として定義されるため、要素ごとの判断が正本です。

### 変換の内容

この拡張を構成する CAP・コマンド・タグ・numeric の各項目に従います。能力の有効化は両接続で分離します。

### 関連項目

- IRC リファレンス: react client tag（IRCv3 拡張仕様）
- @+draft/react タグ（メッセージタグ）
- @+draft/unreact タグ（メッセージタグ）

---

## reply client tag
<!-- slug: ext-client-tags-reply -->
**分類:** BOT 運用 / IRCv3 拡張仕様
**区別:** 混合（方向は仕様・具体は運用）

### 書式

```
+reply=<msgid>
```

### 判断

- クライアント発（下流 → BOT → 上流）: 変換する
- サーバー発（上流 → BOT → 下流）: 変換する

### 根拠・理由

拡張仕様は要素の集合として定義されるため、要素ごとの判断が正本です。

### 変換の内容

この拡張を構成する CAP・コマンド・タグ・numeric の各項目に従います。能力の有効化は両接続で分離します。

### 関連項目

- IRC リファレンス: reply client tag（IRCv3 拡張仕様）
- @+reply タグ（メッセージタグ）

---

## typing client tag
<!-- slug: ext-client-tags-typing -->
**分類:** BOT 運用 / IRCv3 拡張仕様
**区別:** 混合（方向は仕様・具体は運用）

### 書式

```
Client: @+typing=active :nick!ident@host TAGMSG target
```

### 判断

- クライアント発（下流 → BOT → 上流）: 変換する
- サーバー発（上流 → BOT → 下流）: 変換する

### 根拠・理由

拡張仕様は要素の集合として定義されるため、要素ごとの判断が正本です。

### 変換の内容

この拡張を構成する CAP・コマンド・タグ・numeric の各項目に従います。能力の有効化は両接続で分離します。

### 関連項目

- IRC リファレンス: typing client tag（IRCv3 拡張仕様）
- @+typing タグ（メッセージタグ）

---

## tls Extension
<!-- slug: ext-deprecated-tls -->
**分類:** BOT 運用 / IRCv3 拡張仕様
**区別:** 混合（方向は仕様・具体は運用）

### 書式

```
:server 670 <nick> :STARTTLS successful, proceed with TLS handshake
```

### 判断

- クライアント発（下流 → BOT → 上流）: 変換する
- サーバー発（上流 → BOT → 下流）: 変換する

### 根拠・理由

拡張仕様は要素の集合として定義されるため、要素ごとの判断が正本です。

### 変換の内容

この拡張を構成する CAP・コマンド・タグ・numeric の各項目に従います。能力の有効化は両接続で分離します。

### 関連項目

- IRC リファレンス: tls Extension（IRCv3 拡張仕様）
- STARTTLS コマンド（コマンド）
- CAP: tls（CAP 能力）

---

## Account Extended Ban
<!-- slug: ext-extensions-account-extban -->
**分類:** BOT 運用 / IRCv3 拡張仕様
**区別:** 混合（方向は仕様・具体は運用）

### 書式

```
S: :irc.ircv3.net 005 alice EXTBAN=$,ARar ACCOUNTEXTBAN=R :are supported by this server
...
S: @account=bob :bob_!~bob1@example.org PRIVMSG #chat :I am bad
C: MODE #chat +b $R:bob
```

### 判断

- クライアント発（下流 → BOT → 上流）: 変換する
- サーバー発（上流 → BOT → 下流）: 変換する

### 根拠・理由

拡張仕様は要素の集合として定義されるため、要素ごとの判断が正本です。

### 変換の内容

この拡張を構成する CAP・コマンド・タグ・numeric の各項目に従います。能力の有効化は両接続で分離します。

### 関連項目

- IRC リファレンス: Account Extended Ban（IRCv3 拡張仕様）
- EXTBAN パラメータ（ISUPPORT パラメータ）
- Feature Advertisement（機能広告）（基盤・書式・接続登録）
- ACCOUNTEXTBAN パラメータ（ISUPPORT パラメータ）

---

## account-notify Extension
<!-- slug: ext-extensions-account-notify -->
**分類:** BOT 運用 / IRCv3 拡張仕様
**区別:** 混合（方向は仕様・具体は運用）

### 書式

```
:nick!user@host ACCOUNT accountname
```

### 判断

- クライアント発（下流 → BOT → 上流）: 変換する
- サーバー発（上流 → BOT → 下流）: 変換する

### 根拠・理由

拡張仕様は要素の集合として定義されるため、要素ごとの判断が正本です。

### 変換の内容

この拡張を構成する CAP・コマンド・タグ・numeric の各項目に従います。能力の有効化は両接続で分離します。

### 関連項目

- IRC リファレンス: account-notify Extension（IRCv3 拡張仕様）
- ACCOUNT コマンド（コマンド）
- CAP: account-notify（CAP 能力）

---

## account-registration Extension
<!-- slug: ext-extensions-account-registration -->
**分類:** BOT 運用 / IRCv3 拡張仕様
**区別:** 混合（方向は仕様・具体は運用）

### 書式

```
REGISTER {<account> | "*"} {<email> | "*"} <password>
```

### 判断

- クライアント発（下流 → BOT → 上流）: 変換する
- サーバー発（上流 → BOT → 下流）: 変換する

### 根拠・理由

拡張仕様は要素の集合として定義されるため、要素ごとの判断が正本です。

### 変換の内容

この拡張を構成する CAP・コマンド・タグ・numeric の各項目に従います。能力の有効化は両接続で分離します。

### 関連項目

- IRC リファレンス: account-registration Extension（IRCv3 拡張仕様）
- REGISTER コマンド（コマンド）
- VERIFY コマンド（コマンド）
- draft/ACCOUNTREQUIRED パラメータ（ISUPPORT パラメータ）
- CAP: draft/account-registration（CAP 能力）

---

## account-tag Extension
<!-- slug: ext-extensions-account-tag -->
**分類:** BOT 運用 / IRCv3 拡張仕様
**区別:** 混合（方向は仕様・具体は運用）

### 書式

```
<-- :user PRIVMSG #atheme :Hello everyone.
<-- :user ACCOUNT hax0r
<-- @account=hax0r :user PRIVMSG #atheme :Now I'm logged in.
<-- @account=hax0r :user ACCOUNT bob
<-- @account=bob :user PRIVMSG #atheme :I switched accounts.
```

### 判断

- クライアント発（下流 → BOT → 上流）: 変換する
- サーバー発（上流 → BOT → 下流）: 変換する

### 根拠・理由

拡張仕様は要素の集合として定義されるため、要素ごとの判断が正本です。

### 変換の内容

この拡張を構成する CAP・コマンド・タグ・numeric の各項目に従います。能力の有効化は両接続で分離します。

### 関連項目

- IRC リファレンス: account-tag Extension（IRCv3 拡張仕様）
- CAP: account-tag（CAP 能力）
- @account タグ（メッセージタグ）

---

## away-notify Extension
<!-- slug: ext-extensions-away-notify -->
**分類:** BOT 運用 / IRCv3 拡張仕様
**区別:** 混合（方向は仕様・具体は運用）

### 書式

```
:nick!user@host AWAY [:message]
```

### 判断

- クライアント発（下流 → BOT → 上流）: 変換する
- サーバー発（上流 → BOT → 下流）: 変換する

### 根拠・理由

拡張仕様は要素の集合として定義されるため、要素ごとの判断が正本です。

### 変換の内容

この拡張を構成する CAP・コマンド・タグ・numeric の各項目に従います。能力の有効化は両接続で分離します。

### 関連項目

- IRC リファレンス: away-notify Extension（IRCv3 拡張仕様）
- CAP: away-notify（CAP 能力）

---

## batch Extension
<!-- slug: ext-extensions-batch -->
**分類:** BOT 運用 / IRCv3 拡張仕様
**区別:** 混合（方向は仕様・具体は運用）

### 書式

```
BATCH +reference-tag type [<parameter 1> [<parameter 2> ... [<parameter n>]]]
```

### 判断

- クライアント発（下流 → BOT → 上流）: 変換する
- サーバー発（上流 → BOT → 下流）: 変換する

### 根拠・理由

拡張仕様は要素の集合として定義されるため、要素ごとの判断が正本です。

### 変換の内容

この拡張を構成する CAP・コマンド・タグ・numeric の各項目に従います。能力の有効化は両接続で分離します。

### 関連項目

- IRC リファレンス: batch Extension（IRCv3 拡張仕様）
- BATCH コマンド（コマンド）
- CAP: batch（CAP 能力）
- @batch タグ（メッセージタグ）

---

## Bot Mode
<!-- slug: ext-extensions-bot-mode -->
**分類:** BOT 運用 / IRCv3 拡張仕様
**区別:** 混合（方向は仕様・具体は運用）

### 書式

```
:<server> 335 <nick> <target> :<message>
```

### 判断

- クライアント発（下流 → BOT → 上流）: 変換する
- サーバー発（上流 → BOT → 下流）: 変換する

### 根拠・理由

拡張仕様は要素の集合として定義されるため、要素ごとの判断が正本です。

### 変換の内容

この拡張を構成する CAP・コマンド・タグ・numeric の各項目に従います。能力の有効化は両接続で分離します。

### 関連項目

- IRC リファレンス: Bot Mode（IRCv3 拡張仕様）
- Feature Advertisement（機能広告）（基盤・書式・接続登録）
- RPL_WHOISBOT (335)（numeric 応答）
- BOT パラメータ（ISUPPORT パラメータ）
- @bot タグ（メッセージタグ）

---

## Client Capability Negotiation
<!-- slug: ext-extensions-capability-negotiation -->
**分類:** BOT 運用 / IRCv3 拡張仕様
**区別:** 混合（方向は仕様・具体は運用）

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

### 判断

- クライアント発（下流 → BOT → 上流）: 変換する
- サーバー発（上流 → BOT → 下流）: 変換する

### 根拠・理由

拡張仕様は要素の集合として定義されるため、要素ごとの判断が正本です。

### 変換の内容

この拡張を構成する CAP・コマンド・タグ・numeric の各項目に従います。能力の有効化は両接続で分離します。

### 関連項目

- IRC リファレンス: Client Capability Negotiation（IRCv3 拡張仕様）
- ERR_INVALIDCAPCMD (410)（numeric 応答）
- CAP: cap-notify（CAP 能力）

---

## Channel Renaming
<!-- slug: ext-extensions-channel-rename -->
**分類:** BOT 運用 / IRCv3 拡張仕様
**区別:** 混合（方向は仕様・具体は運用）

### 書式

```
C: RENAME #boaring #boring :Typo fix
S: :nick!user@host RENAME #boaring #boring :Typo fix
```

### 判断

- クライアント発（下流 → BOT → 上流）: 変換する
- サーバー発（上流 → BOT → 下流）: 変換する

### 根拠・理由

拡張仕様は要素の集合として定義されるため、要素ごとの判断が正本です。

### 変換の内容

この拡張を構成する CAP・コマンド・タグ・numeric の各項目に従います。能力の有効化は両接続で分離します。

### 関連項目

- IRC リファレンス: Channel Renaming（IRCv3 拡張仕様）
- RENAME コマンド（コマンド）
- CAP: draft/channel-rename（CAP 能力）

---

## chathistory Extension
<!-- slug: ext-extensions-chathistory -->
**分類:** BOT 運用 / IRCv3 拡張仕様
**区別:** 混合（方向は仕様・具体は運用）

### 書式

```
CHATHISTORY <subcommand> <target> <timestamp | msgid> [<timestamp | msgid>] <limit>
CHATHISTORY TARGETS <timestamp> <timestamp> <limit>
```

### 判断

- クライアント発（下流 → BOT → 上流）: 変換する
- サーバー発（上流 → BOT → 下流）: 変換する

### 根拠・理由

拡張仕様は要素の集合として定義されるため、要素ごとの判断が正本です。

### 変換の内容

この拡張を構成する CAP・コマンド・タグ・numeric の各項目に従います。能力の有効化は両接続で分離します。

### 関連項目

- IRC リファレンス: chathistory Extension（IRCv3 拡張仕様）
- CHATHISTORY コマンド（コマンド）
- CHATHISTORY パラメータ（ISUPPORT パラメータ）
- MSGREFTYPES パラメータ（ISUPPORT パラメータ）
- CAP: draft/chathistory（CAP 能力）

---

## chghost Extension
<!-- slug: ext-extensions-chghost -->
**分類:** BOT 運用 / IRCv3 拡張仕様
**区別:** 混合（方向は仕様・具体は運用）

### 書式

```
:nick!old_user@old_host.local CHGHOST new_user new_host.local
```

### 判断

- クライアント発（下流 → BOT → 上流）: 変換する
- サーバー発（上流 → BOT → 下流）: 変換する

### 根拠・理由

拡張仕様は要素の集合として定義されるため、要素ごとの判断が正本です。

### 変換の内容

この拡張を構成する CAP・コマンド・タグ・numeric の各項目に従います。能力の有効化は両接続で分離します。

### 関連項目

- IRC リファレンス: chghost Extension（IRCv3 拡張仕様）
- CHGHOST コマンド（コマンド）
- CAP: chghost（CAP 能力）

---

## Client initiated batch Extension
<!-- slug: ext-extensions-client-batch -->
**分類:** BOT 運用 / IRCv3 拡張仕様
**区別:** 混合（方向は仕様・具体は運用）

### 書式

```
Client initiated batch Extension
```

### 判断

- クライアント発（下流 → BOT → 上流）: 変換する
- サーバー発（上流 → BOT → 下流）: 変換する

### 根拠・理由

拡張仕様は要素の集合として定義されるため、要素ごとの判断が正本です。

### 変換の内容

この拡張を構成する CAP・コマンド・タグ・numeric の各項目に従います。能力の有効化は両接続で分離します。

### 関連項目

- IRC リファレンス: Client initiated batch Extension（IRCv3 拡張仕様）

---

## echo-message Extension
<!-- slug: ext-extensions-echo-message -->
**分類:** BOT 運用 / IRCv3 拡張仕様
**区別:** 混合（方向は仕様・具体は運用）

### 書式

```
--> PRIVMSG Attila :hi
:example!ex@example.com PRIVMSG Attila :hi
```

### 判断

- クライアント発（下流 → BOT → 上流）: 変換する
- サーバー発（上流 → BOT → 下流）: 変換する

### 根拠・理由

拡張仕様は要素の集合として定義されるため、要素ごとの判断が正本です。

### 変換の内容

この拡張を構成する CAP・コマンド・タグ・numeric の各項目に従います。能力の有効化は両接続で分離します。

### 関連項目

- IRC リファレンス: echo-message Extension（IRCv3 拡張仕様）
- CAP: echo-message（CAP 能力）

---

## extended-isupport Extension
<!-- slug: ext-extensions-extended-isupport -->
**分類:** BOT 運用 / IRCv3 拡張仕様
**区別:** 混合（方向は仕様・具体は運用）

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

### 判断

- クライアント発（下流 → BOT → 上流）: 中継しない（終端する）
- サーバー発（上流 → BOT → 下流）: 変換する

### 根拠・理由

extended-isupport 仕様は登録前取得を定めます。

### 変換の内容

登録前を含む ISUPPORT 取得は下流向けに BOT が応答します。

### 関連項目

- IRC リファレンス: extended-isupport Extension（IRCv3 拡張仕様）
- ISUPPORT コマンド（コマンド）
- CAP: draft/extended-isupport（CAP 能力）

---

## extended-join Extension
<!-- slug: ext-extensions-extended-join -->
**分類:** BOT 運用 / IRCv3 拡張仕様
**区別:** 混合（方向は仕様・具体は運用）

### 書式

```
:nick!user@host JOIN #channelname accountname :Real Name
```

### 判断

- クライアント発（下流 → BOT → 上流）: 変換する
- サーバー発（上流 → BOT → 下流）: 変換する

### 根拠・理由

拡張仕様は要素の集合として定義されるため、要素ごとの判断が正本です。

### 変換の内容

この拡張を構成する CAP・コマンド・タグ・numeric の各項目に従います。能力の有効化は両接続で分離します。

### 関連項目

- IRC リファレンス: extended-join Extension（IRCv3 拡張仕様）
- CAP: extended-join（CAP 能力）

---

## extended-monitor Extension
<!-- slug: ext-extensions-extended-monitor -->
**分類:** BOT 運用 / IRCv3 拡張仕様
**区別:** 混合（方向は仕様・具体は運用）

### 書式

```
extended-monitor Extension
```

### 判断

- クライアント発（下流 → BOT → 上流）: 変換する
- サーバー発（上流 → BOT → 下流）: 変換する

### 根拠・理由

拡張仕様は要素の集合として定義されるため、要素ごとの判断が正本です。

### 変換の内容

この拡張を構成する CAP・コマンド・タグ・numeric の各項目に従います。能力の有効化は両接続で分離します。

### 関連項目

- IRC リファレンス: extended-monitor Extension（IRCv3 拡張仕様）
- CAP: extended-monitor（CAP 能力）

---

## invite-notify Extension
<!-- slug: ext-extensions-invite-notify -->
**分類:** BOT 運用 / IRCv3 拡張仕様
**区別:** 混合（方向は仕様・具体は運用）

### 書式

```
:<inviter> INVITE <target> <channel>
```

### 判断

- クライアント発（下流 → BOT → 上流）: 変換する
- サーバー発（上流 → BOT → 下流）: 変換する

### 根拠・理由

拡張仕様は要素の集合として定義されるため、要素ごとの判断が正本です。

### 変換の内容

この拡張を構成する CAP・コマンド・タグ・numeric の各項目に従います。能力の有効化は両接続で分離します。

### 関連項目

- IRC リファレンス: invite-notify Extension（IRCv3 拡張仕様）
- CAP: invite-notify（CAP 能力）

---

## Labeled Responses
<!-- slug: ext-extensions-labeled-response -->
**分類:** BOT 運用 / IRCv3 拡張仕様
**区別:** 混合（方向は仕様・具体は運用）

### 書式

```
:irc.example.com ACK
```

### 判断

- クライアント発（下流 → BOT → 上流）: 変換する
- サーバー発（上流 → BOT → 下流）: 変換する

### 根拠・理由

拡張仕様は要素の集合として定義されるため、要素ごとの判断が正本です。

### 変換の内容

この拡張を構成する CAP・コマンド・タグ・numeric の各項目に従います。能力の有効化は両接続で分離します。

### 関連項目

- IRC リファレンス: Labeled Responses（IRCv3 拡張仕様）
- CAP: labeled-response（CAP 能力）
- @label タグ（メッセージタグ）

---

## Message IDs
<!-- slug: ext-extensions-message-ids -->
**分類:** BOT 運用 / IRCv3 拡張仕様
**区別:** 混合（方向は仕様・具体は運用）

### 書式

```
S: @msgid=63E1033A051D4B41B1AB1FA3CF4B243E :nick!user@host PRIVMSG #channel :Hello!
```

### 判断

- クライアント発（下流 → BOT → 上流）: 変換する
- サーバー発（上流 → BOT → 下流）: 変換する

### 根拠・理由

拡張仕様は要素の集合として定義されるため、要素ごとの判断が正本です。

### 変換の内容

この拡張を構成する CAP・コマンド・タグ・numeric の各項目に従います。能力の有効化は両接続で分離します。

### 関連項目

- IRC リファレンス: Message IDs（IRCv3 拡張仕様）
- @msgid タグ（メッセージタグ）

---

## Message redaction
<!-- slug: ext-extensions-message-redaction -->
**分類:** BOT 運用 / IRCv3 拡張仕様
**区別:** 混合（方向は仕様・具体は運用）

### 書式

```
REDACT <target> <msgid> [<reason>]
```

### 判断

- クライアント発（下流 → BOT → 上流）: 変換する
- サーバー発（上流 → BOT → 下流）: 変換する

### 根拠・理由

拡張仕様は要素の集合として定義されるため、要素ごとの判断が正本です。

### 変換の内容

この拡張を構成する CAP・コマンド・タグ・numeric の各項目に従います。能力の有効化は両接続で分離します。

### 関連項目

- IRC リファレンス: Message redaction（IRCv3 拡張仕様）
- REDACT コマンド（コマンド）
- CAP: draft/message-redaction（CAP 能力）

---

## Message Tags
<!-- slug: ext-extensions-message-tags -->
**分類:** BOT 運用 / IRCv3 拡張仕様
**区別:** 混合（方向は仕様・具体は運用）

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

### 判断

- クライアント発（下流 → BOT → 上流）: 変換する
- サーバー発（上流 → BOT → 下流）: 変換する

### 根拠・理由

拡張仕様は要素の集合として定義されるため、要素ごとの判断が正本です。

### 変換の内容

この拡張を構成する CAP・コマンド・タグ・numeric の各項目に従います。能力の有効化は両接続で分離します。

### 関連項目

- IRC リファレンス: Message Tags（IRCv3 拡張仕様）
- TAGMSG コマンド（コマンド）
- CLIENTTAGDENY パラメータ（ISUPPORT パラメータ）
- CAP: message-tags（CAP 能力）

---

## Metadata
<!-- slug: ext-extensions-metadata -->
**分類:** BOT 運用 / IRCv3 拡張仕様
**区別:** 混合（方向は仕様・具体は運用）

### 書式

```
capability ::= 'metadata' ['=' tokens]
tokens     ::= token [',' token]*
token      ::= key ['=' value]
key        ::= <sequence of one or more a-z0-9_./->
value      ::= <utf8>
```

### 判断

- クライアント発（下流 → BOT → 上流）: 変換する
- サーバー発（上流 → BOT → 下流）: 変換する

### 根拠・理由

拡張仕様は要素の集合として定義されるため、要素ごとの判断が正本です。

### 変換の内容

この拡張を構成する CAP・コマンド・タグ・numeric の各項目に従います。能力の有効化は両接続で分離します。

### 関連項目

- IRC リファレンス: Metadata（IRCv3 拡張仕様）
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
**分類:** BOT 運用 / IRCv3 拡張仕様
**区別:** 混合（方向は仕様・具体は運用）

### 書式

```
:<server> 730 <nick> :target[!user@host][,target[!user@host]]*
```

### 判断

- クライアント発（下流 → BOT → 上流）: 変換する
- サーバー発（上流 → BOT → 下流）: 変換する

### 根拠・理由

拡張仕様は要素の集合として定義されるため、要素ごとの判断が正本です。

### 変換の内容

この拡張を構成する CAP・コマンド・タグ・numeric の各項目に従います。能力の有効化は両接続で分離します。

### 関連項目

- IRC リファレンス: Monitor（IRCv3 拡張仕様）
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
**分類:** BOT 運用 / IRCv3 拡張仕様
**区別:** 混合（方向は仕様・具体は運用）

### 書式

```
multi-prefix Extension
```

### 判断

- クライアント発（下流 → BOT → 上流）: 変換する
- サーバー発（上流 → BOT → 下流）: 変換する

### 根拠・理由

拡張仕様は要素の集合として定義されるため、要素ごとの判断が正本です。

### 変換の内容

この拡張を構成する CAP・コマンド・タグ・numeric の各項目に従います。能力の有効化は両接続で分離します。

### 関連項目

- IRC リファレンス: multi-prefix Extension（IRCv3 拡張仕様）
- CAP: multi-prefix（CAP 能力）

---

## Multiline Messages
<!-- slug: ext-extensions-multiline -->
**分類:** BOT 運用 / IRCv3 拡張仕様
**区別:** 混合（方向は仕様・具体は運用）

### 書式

```
:nick!~user@host PRIVMSG #channel :hello \r\n
```

### 判断

- クライアント発（下流 → BOT → 上流）: 変換する
- サーバー発（上流 → BOT → 下流）: 変換する

### 根拠・理由

拡張仕様は要素の集合として定義されるため、要素ごとの判断が正本です。

### 変換の内容

この拡張を構成する CAP・コマンド・タグ・numeric の各項目に従います。能力の有効化は両接続で分離します。

### 関連項目

- IRC リファレンス: Multiline Messages（IRCv3 拡張仕様）
- CAP: draft/multiline（CAP 能力）
- @draft/multiline-concat タグ（メッセージタグ）

---

## Network Icon
<!-- slug: ext-extensions-network-icon -->
**分類:** BOT 運用 / IRCv3 拡張仕様
**区別:** 運用判断が要る

### 書式

```
S: :irc.example.org 005 * NETWORK=Example draft/ICON=https://example.org/icon.svg :are supported by this server
```

### 判断

- クライアント発（下流 → BOT → 上流）: なし
- サーバー発（上流 → BOT → 下流）: 変換する

### 根拠・理由

ネットワークアイコンは表示用の広告です。

### 変換の内容

アイコン URL の広告は BOT の設定に従います。

### 関連項目

- IRC リファレンス: Network Icon（IRCv3 拡張仕様）
- draft/ICON パラメータ（ISUPPORT パラメータ）

---

## no-implicit-names Extension
<!-- slug: ext-extensions-no-implicit-names -->
**分類:** BOT 運用 / IRCv3 拡張仕様
**区別:** 混合（方向は仕様・具体は運用）

### 書式

```
no-implicit-names Extension
```

### 判断

- クライアント発（下流 → BOT → 上流）: 変換する
- サーバー発（上流 → BOT → 下流）: 変換する

### 根拠・理由

拡張仕様は要素の集合として定義されるため、要素ごとの判断が正本です。

### 変換の内容

この拡張を構成する CAP・コマンド・タグ・numeric の各項目に従います。能力の有効化は両接続で分離します。

### 関連項目

- IRC リファレンス: no-implicit-names Extension（IRCv3 拡張仕様）
- CAP: no-implicit-names（CAP 能力）

---

## oper-tag Extension
<!-- slug: ext-extensions-oper-tag -->
**分類:** BOT 運用 / IRCv3 拡張仕様
**区別:** 混合（方向は仕様・具体は運用）

### 書式

```
@draft/oper=launchd :lunchd PRIVMSG full_access_friend :it's me!
@draft/oper :lunchd PRIVMSG partial_access_friend :you can see I'm an oper
:lunchd PRIVMSG unprivileged_friend :don't mind me
```

### 判断

- クライアント発（下流 → BOT → 上流）: 変換する
- サーバー発（上流 → BOT → 下流）: 変換する

### 根拠・理由

拡張仕様は要素の集合として定義されるため、要素ごとの判断が正本です。

### 変換の内容

この拡張を構成する CAP・コマンド・タグ・numeric の各項目に従います。能力の有効化は両接続で分離します。

### 関連項目

- IRC リファレンス: oper-tag Extension（IRCv3 拡張仕様）
- CAP: draft/oper-tag（CAP 能力）
- @draft/oper タグ（メッセージタグ）

---

## pre-away Extension
<!-- slug: ext-extensions-pre-away -->
**分類:** BOT 運用 / IRCv3 拡張仕様
**区別:** 運用判断が要る

### 書式

```
AWAY :Gone to lunch.  Back in 5
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継しない（終端する）
- サーバー発（上流 → BOT → 下流）: 中継する

### 根拠・理由

pre-away 仕様は能力交渉済みの登録前 AWAY の受付を定めます。

### 変換の内容

登録前の AWAY を下流で受けるかどうかは BOT の運用です。

### 関連項目

- IRC リファレンス: pre-away Extension（IRCv3 拡張仕様）
- CAP: draft/pre-away（CAP 能力）

---

## Read marker
<!-- slug: ext-extensions-read-marker -->
**分類:** BOT 運用 / IRCv3 拡張仕様
**区別:** 混合（方向は仕様・具体は運用）

### 書式

```
MARKREAD <target> [<timestamp>]
```

### 判断

- クライアント発（下流 → BOT → 上流）: 変換する
- サーバー発（上流 → BOT → 下流）: 変換する

### 根拠・理由

拡張仕様は要素の集合として定義されるため、要素ごとの判断が正本です。

### 変換の内容

この拡張を構成する CAP・コマンド・タグ・numeric の各項目に従います。能力の有効化は両接続で分離します。

### 関連項目

- IRC リファレンス: Read marker（IRCv3 拡張仕様）
- MARKREAD コマンド（コマンド）
- CAP: draft/read-marker（CAP 能力）

---

## IRCv3.1 SASL Authentication
<!-- slug: ext-extensions-sasl-3.1 -->
**分類:** BOT 運用 / IRCv3 拡張仕様
**区別:** 混合（方向は仕様・具体は運用）

### 書式

```
AUTHENTICATE <mechanism>
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継しない（終端する）
- サーバー発（上流 → BOT → 下流）: 変換する

### 根拠・理由

SASL は接続単位の認証交換です。

### 変換の内容

AUTHENTICATE コマンド項目と SASL numeric 項目に従います。

### 関連項目

- IRC リファレンス: IRCv3.1 SASL Authentication（IRCv3 拡張仕様）
- CAP: sasl（CAP 能力）

---

## IRCv3.2 SASL Authentication
<!-- slug: ext-extensions-sasl-3.2 -->
**分類:** BOT 運用 / IRCv3 拡張仕様
**区別:** 混合（方向は仕様・具体は運用）

### 書式

```
Client: CAP LS 302
Server: CAP * LS :sasl=EXTERNAL
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継しない（終端する）
- サーバー発（上流 → BOT → 下流）: 変換する

### 根拠・理由

SASL の改訂仕様も接続単位の交換を前提とします。

### 変換の内容

sasl-3.1 と同項目に従い、再認証や一覧広告の扱いも両接続で分離します。

### 関連項目

- IRC リファレンス: IRCv3.2 SASL Authentication（IRCv3 拡張仕様）

---

## server-time Extension
<!-- slug: ext-extensions-server-time -->
**分類:** BOT 運用 / IRCv3 拡張仕様
**区別:** 混合（方向は仕様・具体は運用）

### 書式

```
CAP REQ :server-time
```

### 判断

- クライアント発（下流 → BOT → 上流）: 変換する
- サーバー発（上流 → BOT → 下流）: 変換する

### 根拠・理由

拡張仕様は要素の集合として定義されるため、要素ごとの判断が正本です。

### 変換の内容

この拡張を構成する CAP・コマンド・タグ・numeric の各項目に従います。能力の有効化は両接続で分離します。

### 関連項目

- IRC リファレンス: server-time Extension（IRCv3 拡張仕様）
- CAP: server-time（CAP 能力）
- @time タグ（メッセージタグ）

---

## setname Extension
<!-- slug: ext-extensions-setname -->
**分類:** BOT 運用 / IRCv3 拡張仕様
**区別:** 混合（方向は仕様・具体は運用）

### 書式

```
SETNAME :realname goes here
```

### 判断

- クライアント発（下流 → BOT → 上流）: 変換する
- サーバー発（上流 → BOT → 下流）: 変換する

### 根拠・理由

拡張仕様は要素の集合として定義されるため、要素ごとの判断が正本です。

### 変換の内容

この拡張を構成する CAP・コマンド・タグ・numeric の各項目に従います。能力の有効化は両接続で分離します。

### 関連項目

- IRC リファレンス: setname Extension（IRCv3 拡張仕様）
- SETNAME コマンド（コマンド）
- CAP: setname（CAP 能力）

---

## Standard Replies
<!-- slug: ext-extensions-standard-replies -->
**分類:** BOT 運用 / IRCv3 拡張仕様
**区別:** 混合（方向は仕様・具体は運用）

### 書式

```
<type> <command> <code> [<context>...] <description>
```

### 判断

- クライアント発（下流 → BOT → 上流）: 変換する
- サーバー発（上流 → BOT → 下流）: 変換する

### 根拠・理由

拡張仕様は要素の集合として定義されるため、要素ごとの判断が正本です。

### 変換の内容

この拡張を構成する CAP・コマンド・タグ・numeric の各項目に従います。能力の有効化は両接続で分離します。

### 関連項目

- IRC リファレンス: Standard Replies（IRCv3 拡張仕様）
- FAIL コマンド（コマンド）
- WARN コマンド（コマンド）
- NOTE コマンド（コマンド）
- CAP: standard-replies（CAP 能力）

---

## Strict Transport Security
<!-- slug: ext-extensions-sts -->
**分類:** BOT 運用 / IRCv3 拡張仕様
**区別:** 混合（方向は仕様・具体は運用）

### 書式

```
  Insecure Client: CAP LS 302
           Server: CAP * LS :sts=port=6697
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継しない（終端する）
- サーバー発（上流 → BOT → 下流）: 変換する

### 根拠・理由

sts 仕様はポリシーをホスト単位の仕組みとして定めます。

### 変換の内容

STS ポリシーは接続先ホストごとに定まります。下流向けに STS を広告するか、上流接続へ適用するかは運用です。TLS 終端自体は接続単位です。

### 関連項目

- IRC リファレンス: Strict Transport Security（IRCv3 拡張仕様）
- CAP: sts（CAP 能力）

---

## userhost-in-names Extension
<!-- slug: ext-extensions-userhost-in-names -->
**分類:** BOT 運用 / IRCv3 拡張仕様
**区別:** 混合（方向は仕様・具体は運用）

### 書式

```
--> NAMES #atheme
:irc.bnc.im 353 guest = #atheme :Rylee!rylai@localhost somasonic!andrew@somasonic.org
:irc.bnc.im 366 guest #atheme :End of /NAMES list
```

### 判断

- クライアント発（下流 → BOT → 上流）: 変換する
- サーバー発（上流 → BOT → 下流）: 変換する

### 根拠・理由

拡張仕様は要素の集合として定義されるため、要素ごとの判断が正本です。

### 変換の内容

この拡張を構成する CAP・コマンド・タグ・numeric の各項目に従います。能力の有効化は両接続で分離します。

### 関連項目

- IRC リファレンス: userhost-in-names Extension（IRCv3 拡張仕様）
- UHNAMES パラメータ（ISUPPORT パラメータ）
- CAP: userhost-in-names（CAP 能力）

---

## UTF8ONLY ISUPPORT token
<!-- slug: ext-extensions-utf8-only -->
**分類:** BOT 運用 / IRCv3 拡張仕様
**区別:** 混合（方向は仕様・具体は運用）

### 書式

```
Client: PRIVMSG #ircv3 :<non-utf-8 message>
Server: FAIL PRIVMSG INVALID_UTF8 :Message rejected, your IRC software MUST use UTF-8 encoding on this network
```

### 判断

- クライアント発（下流 → BOT → 上流）: 変換する
- サーバー発（上流 → BOT → 下流）: 変換する

### 根拠・理由

utf8-only 仕様はサーバーが無効 UTF-8 を拒否する規定です。

### 変換の内容

UTF8ONLY の広告と無効 UTF-8 への FAIL 応答は下流接続向けに BOT が行います。

### 関連項目

- IRC リファレンス: UTF8ONLY ISUPPORT token（IRCv3 拡張仕様）
- Feature Advertisement（機能広告）（基盤・書式・接続登録）
- UTF8ONLY パラメータ（ISUPPORT パラメータ）

---

## WebIRC Extension
<!-- slug: ext-extensions-webirc -->
**分類:** BOT 運用 / IRCv3 拡張仕様
**区別:** 混合（方向は仕様・具体は運用）

### 書式

```
WEBIRC password gateway hostname ip [:option1 option2...]
```

### 判断

- クライアント発（下流 → BOT → 上流）: 変換する
- サーバー発（上流 → BOT → 下流）: なし

### 根拠・理由

WEBIRC は登録前の接続元申告です。

### 変換の内容

WEBIRC コマンド項目に従います。

### 関連項目

- IRC リファレンス: WebIRC Extension（IRCv3 拡張仕様）
- WEBIRC コマンド（コマンド）

---

## WebSocket support
<!-- slug: ext-extensions-websocket -->
**分類:** BOT 運用 / IRCv3 拡張仕様
**区別:** 仕様から決まる

### 書式

```
let socket = new WebSocket('wss://ws.example.org', ['text.ircv3.net']);
socket.addEventListener('open', () => {
	socket.send('USER 0 0 0 0');
	socket.send('NICK bob');
});
socket.addEventListener('message', event => processLine(event.data));
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継しない（終端する）
- サーバー発（上流 → BOT → 下流）: 中継しない（終端する）

### 根拠・理由

websocket 仕様は WebSocket 経由の接続形態を定めるもので、フレーミングは接続のものです。

### 変換の内容

WebSocket はトランスポートであり、BOT が受ける側の接続形態として終端します。

### 関連項目

- IRC リファレンス: WebSocket support（IRCv3 拡張仕様）

---

## WHOX
<!-- slug: ext-extensions-whox -->
**分類:** BOT 運用 / IRCv3 拡張仕様
**区別:** 混合（方向は仕様・具体は運用）

### 書式

```
WHO <mask> [%<fields>[,<token>]]
```

### 判断

- クライアント発（下流 → BOT → 上流）: 変換する
- サーバー発（上流 → BOT → 下流）: 変換する

### 根拠・理由

拡張仕様は要素の集合として定義されるため、要素ごとの判断が正本です。

### 変換の内容

この拡張を構成する CAP・コマンド・タグ・numeric の各項目に従います。能力の有効化は両接続で分離します。

### 関連項目

- IRC リファレンス: WHOX（IRCv3 拡張仕様）
- RPL_WHOSPCRPL (354)（numeric 応答）
- WHOX パラメータ（ISUPPORT パラメータ）
- CAP: whox（CAP 能力）

---
