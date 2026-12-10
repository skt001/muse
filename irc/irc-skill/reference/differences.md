# 原典間の違い

出典: 出典: <a href="https://www.rfc-editor.org/rfc/rfc1459.txt">RFC 1459</a>、<a href="https://www.rfc-editor.org/rfc/rfc2812.txt">RFC 2812</a>、<a href="https://modern.ircdocs.horse/">Modern IRC Client Protocol（modern.ircdocs.horse）</a>、<a href="https://ircv3.net/">IRCv3 仕様群（ircv3.net）</a>。このリファレンスは上記原典だけから組み立てたもので、仕様の意味は原典によります。原典に無い細部は補っていません。の各項目の出典欄を参照してください。
原典範囲: IRC リファレンス分類「原典間の違い」（9 項目）。項目は原典の節の順序です。

## numeric 番号の食い違い
<!-- slug: diff-numeric-numbering -->
**分類:** 原典間の違い
**食い違い件数:** 3
**出典:** RFC 1459 https://www.rfc-editor.org/rfc/rfc1459.txt、RFC 2812 https://www.rfc-editor.org/rfc/rfc2812.txt、Modern IRC Client Protocol https://modern.ircdocs.horse/#numerics

### 書式

```
名前 → 番号（RFC 1459 / RFC 2812 / modern）
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

同じ numeric 名でも原典によって番号が異なるものを、本リファレンスの機械照合で洗い出しました（3 件）。番号が原典間で食い違う場合は、項目ページの「原典間の違い」にも明記しています。名前 | RFC 1459 | RFC 2812 | modern | 
`RPL_BOUNCE` | `—` | `005` | `010` | 
`RPL_ENDOFINVITELIST` | `—` | `347` | `337` | 
`RPL_INVITELIST` | `—` | `346` | `336` |

### 使用例

原典に記述例はありません。

### 関連項目

- なし

---

## 005 の意味の違い（RPL_BOUNCE と RPL_ISUPPORT）
<!-- slug: diff-005 -->
**分類:** 原典間の違い
**出典:** RFC 1459 https://www.rfc-editor.org/rfc/rfc1459.txt、RFC 2812 https://www.rfc-editor.org/rfc/rfc2812.txt、Modern IRC Client Protocol https://modern.ircdocs.horse/#obsolete-numerics

### 書式

```
005
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

RFC 2812 では `005` は `RPL_BOUNCE` で、書式は次のとおりです。"Try server <server name>, port <port number>"RFC 1459 における RPL_BOUNCE は ありません（numeric 一覧に RPL_BOUNCE が無いことを確認しました）。modern では `005` は `RPL_ISUPPORT` となり、`RPL_BOUNCE` は `010` に移りました。modern 本体の付録「Obsolete Numerics」にもこの移動が明記されています。

### 使用例

原典に記述例はありません。

### 関連項目

- RPL_ISUPPORT (005)（numeric 応答）
- RPL_BOUNCE (010)（numeric 応答）
- numeric 番号の食い違い（原典間の違い）

---

## メッセージ書式の違い
<!-- slug: diff-message-format -->
**分類:** 原典間の違い
**出典:** RFC 1459 https://www.rfc-editor.org/rfc/rfc1459.txt、RFC 2812 https://www.rfc-editor.org/rfc/rfc2812.txt、Modern IRC Client Protocol https://modern.ircdocs.horse/#message-format

### 書式

```
message ::= [tags] [source] command parameters crlf
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

メッセージ書式の主な違いは次のとおりです。表記は各原典の該当節の記述によります。
- **メッセージタグ**: RFC 1459 と RFC 2812 のメッセージ書式にタグ（`@` で始まる要素）はありません。modern の書式はタグ要素を含む形です。
- **長さ**: RFC 1459・RFC 2812 ともに「512 characters including CR-LF（510 最大）」と規定します。modern は「ほとんどのサーバーが 512 バイトに制限する」ことと併せて、タグ実装では追加バイト数（クライアント 8191・サーバー 4096）を認めると定めます。
- **引数の数**: RFC 1459 は「up to 15」、RFC 2812 は「maximum of fifteen (15)」です。modern の ABNF は `*14( SPACE middle ) [ SPACE ":" trailing ]` 相当の形でなく、要素の列として説明されます（詳細は項目ページの説明を参照）。
- **コロンの16進表記**: RFC 1459 と RFC 2812 はプレフィックスの冒頭コロンを `0x3b` と記していますが、modern は `0x3A` と記しています（`:` の ASCII コードは 0x3A で、両 RFC の 0x3b は誤記とみられます）。本リファレンスでは原典表記のまま引用し、この注記を付けています。
- **空白の数**: RFC 1459 は「one (or more)」、RFC 2812 は「one ASCII space character each」とし、modern は「one or more ASCII SPACE」とします。

### 使用例

原典に記述例はありません。

### 関連項目

- Message Format（メッセージ書式）（基盤・書式・接続登録）
- Tags（メッセージタグの書式）（基盤・書式・接続登録）
- Source（送信元）（基盤・書式・接続登録）

---

## casemapping 対象文字の違い
<!-- slug: diff-casemapping -->
**分類:** 原典間の違い
**出典:** RFC 1459 https://www.rfc-editor.org/rfc/rfc1459.txt、RFC 2812 https://www.rfc-editor.org/rfc/rfc2812.txt、Modern IRC Client Protocol https://modern.ircdocs.horse/#casemapping-parameter

### 書式

```
CASEMAPPING
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

大文字小文字の同一視（casemapping）の対象文字は原典で食い違います。
- **RFC 1459:** `{} |` が `[]\` の小文字相当とされます（3組）。
- **RFC 2812:** `{} | ^` が `[]\ ~` の小文字相当とされます（4組）。
- **modern:** `CASEMAPPING` パラメータで方式を広告します。`rfc1459` は4組（{}|^）、`rfc1459-strict` は3組（{}|）、`ascii` は英字のみです。このため、nick や channel 名の同一判定は接続先サーバーの `CASEMAPPING` 値に依存します。BOT リファレンスでは下流側の広告値を BOT 自身の状態キーに合わせる必要があります（関連項目を参照）。

### 使用例

原典に記述例はありません。

### 関連項目

- CASEMAPPING パラメータ（ISUPPORT パラメータ）
- Casemapping（付録）（基盤・書式・接続登録）

---

## コマンド集合の違い（追加・廃止）
<!-- slug: diff-commands -->
**分類:** 原典間の違い
**出典:** RFC 1459 https://www.rfc-editor.org/rfc/rfc1459.txt、RFC 2812 https://www.rfc-editor.org/rfc/rfc2812.txt、Modern IRC Client Protocol https://modern.ircdocs.horse/#obsolete-commands

### 書式

```
Command: &lt;command&gt;
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

コマンド節（`Command:` のある項目）の集合を機械照合した結果です。modern 本体の付録は SUMMON・TRACE・ISON・WATCH を廃止コマンドとして挙げています。区分 | コマンド | 
RFC 1459 のみにあり、RFC 2812 と modern 本体に無い | SERVER | 
RFC 2812 のみにあり、RFC 1459 と modern 本体に無い | DIE、SERVICE、SERVLIST、SQUERY | 
RFC 両方にあり、modern 本体に無い | ISON、SUMMON、TRACE、USERS | 
RFC 1459 になく RFC 2812 からあるもの | DIE、LUSERS、MOTD、SERVICE、SERVLIST、SQUERY | 
modern 本体のみ（RFC 両方にコマンド節が無い） | AUTHENTICATE、CAP、HELP | 
注: RFC 1459 には MOTD・LUSERS の応答 numeric は定義されていますが、コマンド節は独立していません。RFC 2812 でコマンド節として定義され、modern 本体にも載る MOTD・LUSERS は「modern 本体のみ・RFC 2812 あり」に当たります。

### 使用例

原典に記述例はありません。

### 関連項目

- Obsolete Commands（付録）（基盤・書式・接続登録）
- コマンド引数書式の違い（原典間の違い）

---

## コマンド引数書式の違い
<!-- slug: diff-command-params -->
**分類:** 原典間の違い
**出典:** RFC 1459 https://www.rfc-editor.org/rfc/rfc1459.txt、RFC 2812 https://www.rfc-editor.org/rfc/rfc2812.txt、Modern IRC Client Protocol https://modern.ircdocs.horse/

### 書式

```
Parameters:
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

modern 本体の `Parameters:` と RFC 両者の `Parameters:` を、空白と表記ゆれを除いて比較し、食い違うものを並べました（29 件）。本文の意味は各項目ページの「説明」（modern 本文と RFC 本文）に従います。コマンド | modern | RFC 1459 | RFC 2812 | 
`NICK` | <nickname> | <nickname> [ <hopcount> ] | <nickname> | 
`USER` | <username> 0 * <realname> | <username> <hostname> <servername> <realname> | <user> <mode> <unused> <realname> | 
`PING` | <token> | <server1> [<server2>] | <server1> [ <server2> ] | 
`PONG` | [<server>] <token> | <daemon> [<daemon2>] | <server> [ <server2> ] | 
`OPER` | <name> <password> | <user> <password> | <name> <password> | 
`QUIT` | [<reason>] | [<Quit message>] | [ <Quit Message> ] | 
`ERROR` | <reason> | <error message> | <error message> | 
`JOIN` | <channel>{,<channel>} [<key>{,<key>}]
  Alt Params: 0 | <channel>{,<channel>} [<key>{,<key>}] | ( <channel> *( "," <channel> ) [ <key> *( "," <key> ) ] ) / "0" | 
`PART` | <channel>{,<channel>} [<reason>] | <channel>{,<channel>} | <channel> *( "," <channel> ) [ <Part Message> ] | 
`NAMES` | <channel>{,<channel>} | [<channel>{,<channel>}] | [ <channel> *( "," <channel> ) [ <target> ] ] | 
`LIST` | [<channel>{,<channel>}] [<elistcond>{,<elistcond>}] | [<channel>{,<channel>} [<server>]] | [ <channel> *( "," <channel> ) [ <target> ] ] | 
`KICK` | <channel> <user> *( "," <user> ) [<comment>] | <channel> <user> [<comment>] | <channel> *( "," <channel> ) <user> *( "," <user> ) [<comment>] | 
`VERSION` | [<target>] | [<server>] | [ <target> ] | 
`ADMIN` | [<target>] | [<server>] | [ <target> ] | 
`CONNECT` | <target server> [<port> [<remote server>]] | <target server> [<port> [<remote server>]] | <target server> <port> [ <remote server> ] | 
`LUSERS` | None | — | [ <mask> [ <target> ] ] | 
`TIME` | [<server>] | [<server>] | [ <target> ] | 
`STATS` | <query> [<server>] | [<query> [<server>]] | [ <query> [ <target> ] ] | 
`INFO` | None | [<server>] | [ <target> ] | 
`MODE` | <target> [<modestring> [<mode arguments>...]] | — | <nickname> *( ( "+" / "-" ) *( "i" / "w" / "o" / "O" / "r" ) ) | 
`PRIVMSG` | <target>{,<target>} <text to be sent> | <receiver>{,<receiver>} <text to be sent> | <msgtarget> <text to be sent> | 
`NOTICE` | <target>{,<target>} <text to be sent> | <nickname> <text> | <msgtarget> <text> | 
`WHO` | <mask> | [<name> [<o>]] | [ <mask> [ "o" ] ] | 
`WHOIS` | [<target>] <nick> | [<server>] <nickmask>[,<nickmask>[,...]] | [ <target> ] <mask> *( "," <mask> ) | 
`WHOWAS` | <nick> [<count>] | <nickname> [<count> [<server>]] | <nickname> *( "," <nickname> ) [ <count> [ <target> ] ] | 
`AWAY` | [<text>] | [message] | [ <text> ] | 
`LINKS` | None | [[<remote server>] <server mask>] | [ [ <remote server> ] <server mask> ] | 
`USERHOST` | <nickname>{ <nickname>} | <nickname>{<space><nickname>} | <nickname> *( SPACE <nickname> ) | 
`WALLOPS` | <text> | Text to be sent to all operators currently online | <Text to be sent> |

### 使用例

原典に記述例はありません。

### 関連項目

- コマンド集合の違い（追加・廃止）（原典間の違い）
- NICK コマンド（コマンド）
- USER コマンド（コマンド）
- PING コマンド（コマンド）
- PONG コマンド（コマンド）
- OPER コマンド（コマンド）
- QUIT コマンド（コマンド）
- ERROR コマンド（コマンド）
- JOIN コマンド（コマンド）
- PART コマンド（コマンド）
- NAMES コマンド（コマンド）
- LIST コマンド（コマンド）
- KICK コマンド（コマンド）
- VERSION コマンド（コマンド）
- ADMIN コマンド（コマンド）
- CONNECT コマンド（コマンド）
- LUSERS コマンド（コマンド）
- TIME コマンド（コマンド）
- STATS コマンド（コマンド）
- INFO コマンド（コマンド）
- MODE コマンド（コマンド）
- PRIVMSG コマンド（コマンド）
- NOTICE コマンド（コマンド）
- WHO コマンド（コマンド）
- WHOIS コマンド（コマンド）
- WHOWAS コマンド（コマンド）
- AWAY コマンド（コマンド）
- LINKS コマンド（コマンド）
- USERHOST コマンド（コマンド）
- WALLOPS コマンド（コマンド）

---

## ISUPPORT の有無と既定値の違い
<!-- slug: diff-isupport -->
**分類:** 原典間の違い
**出典:** RFC 2812 https://www.rfc-editor.org/rfc/rfc2812.txt、Modern IRC Client Protocol https://modern.ircdocs.horse/#feature-advertisement

### 書式

```
RPL_ISUPPORT (005)
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

ISUPPORT（`RPL_ISUPPORT 005`）は RFC 1459 と RFC 2812 にはありません（RFC 2812 の 005 は RPL_BOUNCE です）。modern 本体は 24 件のパラメータを定義し、接続登録完了後に少なくとも1件の 005 を送ることを定めます。IRCv3 拡張が追加するトークンは ISUPPORT 分類の後段にまとめています。既定値の扱いにも注意が必要です。例えば modern の `CHANTYPES` 項目は、パラメータ自体が無い場合に「`CHANTYPES=#&` を仮定せよ（RFC1459 の挙動）」と定めます。

### 使用例

原典に記述例はありません。

### 関連項目

- Feature Advertisement（機能広告）（基盤・書式・接続登録）
- RPL_ISUPPORT (005)（numeric 応答）
- 005 の意味の違い（RPL_BOUNCE と RPL_ISUPPORT）（原典間の違い）

---

## モード文字定義の違い
<!-- slug: diff-modes -->
**分類:** 原典間の違い
**出典:** RFC 1459 https://www.rfc-editor.org/rfc/rfc1459.txt、RFC 2812 https://www.rfc-editor.org/rfc/rfc2812.txt、Modern IRC Client Protocol https://modern.ircdocs.horse/#modes

### 書式

```
MODE
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

モード文字の定義の置き場が原典で異なります。
- **RFC 1459:** チャンネルモード（o, p, s, i, t, n, m, l, b, v, k）とユーザーモード（i, s, w, o）を本文に列挙します。
- **RFC 2812:** ユーザーモード（a, i, w, r, o, O, s）を本文に列挙しますが、チャンネルモードは「Internet Relay Chat: Channel Management [IRC-CHAN]」を参照する形で、文字の一覧を本文に持ちません（本リファレンスの原典範囲外の文書です）。
- **modern:** ユーザーモード5件・チャンネルモード10件・プレフィックス5件を節ごとに定義し、利用可能な文字とパラメータ要否は `CHANMODES`・`PREFIX` の ISUPPORT パラメータで広告されます。このため、RFC 2812 の範囲だけではチャンネルモード文字の完全な一覧は得られません。本リファレンスのモード分類は modern 本体の定義によります。

### 使用例

原典に記述例はありません。

### 関連項目

- MODE コマンド（コマンド）
- CHANMODES パラメータ（ISUPPORT パラメータ）
- PREFIX パラメータ（ISUPPORT パラメータ）

---

## 接続登録手順の違い
<!-- slug: diff-registration -->
**分類:** 原典間の違い
**出典:** RFC 1459 https://www.rfc-editor.org/rfc/rfc1459.txt、RFC 2812 https://www.rfc-editor.org/rfc/rfc2812.txt、Modern IRC Client Protocol https://modern.ircdocs.horse/#connection-registration

### 書式

```
CAP LS 302 / PASS / NICK / USER
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

接続登録の手順は原典で異なります。
- **RFC 1459 / RFC 2812:** PASS（任意）・NICK・USER を送って登録します。能力交渉の仕組みはありません。
- **modern:** `CAP LS 302` を先に送ることを推奨順序とし、交渉中は登録を中断（suspend）します。交渉があれば SASL を行い、`CAP END` で再開します。登録完了時には 001〜004 と少なくとも1件の 005 をこの順で送らなければなりません。

### 使用例

原典に記述例はありません。

### 関連項目

- Connection Registration（接続登録）（基盤・書式・接続登録）
- CAP コマンド（コマンド）
- AUTHENTICATE コマンド（コマンド）

---
