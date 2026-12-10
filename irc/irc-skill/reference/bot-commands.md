# BOT 運用: コマンド

出典の原典規定は各項目の「根拠・理由」を参照してください。対応する要素の説明は IRC リファレンス側の同名項目にあります。
対象: BOT 運用分類「コマンド」（68 項目）。

## CAP コマンド
<!-- slug: cmd-cap -->
**分類:** BOT 運用 / コマンド
**区別:** 仕様から決まる

### 書式

```
     Command: CAP
  Parameters: <subcommand> [:<capabilities>]
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継しない（終端する）
- サーバー発（上流 → BOT → 下流）: 中継しない（生成する）

### 根拠・理由

modern の Connection Registration は、CAP 交渉がクライアントとサーバーの接続ごとに完結し、交渉中は登録を中断させるものと定めています。したがって交渉自体は接続ごとのものであり、中継対象ではありません。

### 変換の内容

下流クライアントとは BOT がサーバーとして CAP 交渉を行い、上流サーバーとは BOT がクライアントとして別々に CAP 交渉を行う。CAP LS の一覧・REQ・ACK・NAK・END のいずれもそのまま中継しない。

### 原典間の違い（関連）

引数書式または収録状況が原典間で異なります。modern: `<subcommand> [:<capabilities>]`。RFC 1459 にはコマンド節がありません。RFC 2812 にはコマンド節がありません。詳細は「原典間の違い」分類の項目を参照してください。

### 関連項目

- IRC リファレンス: CAP コマンド（コマンド）

---

## AUTHENTICATE コマンド
<!-- slug: cmd-authenticate -->
**分類:** BOT 運用 / コマンド
**区別:** 混合（方向は仕様・具体は運用）

### 書式

```
     Command: AUTHENTICATE
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継しない（終端する）
- サーバー発（上流 → BOT → 下流）: なし（サーバーは AUTHENTICATE を送らない）

### 根拠・理由

AUTHENTICATE は sasl 能力の有効化後に登録完了前に行う接続単位の認証交換であり、サーバーは numeric 900〜908 で結果を返す接続単位の仕組みです。ただし、上流で同じアカウントとしてログインするかどうか自体は BOT の運用設定です。

### 変換の内容

下流側では BOT がサーバーとして SASL 交換を行い、上流側では BOT が自分の設定した資格情報で SASL を行う。クライアントの AUTHENTICATE ペイロードをそのまま上流へ流さない。

### 原典間の違い（関連）

引数書式または収録状況が原典間で異なります。modern: ``。RFC 1459 にはコマンド節がありません。RFC 2812 にはコマンド節がありません。詳細は「原典間の違い」分類の項目を参照してください。

### 関連項目

- IRC リファレンス: AUTHENTICATE コマンド（コマンド）

---

## PASS コマンド
<!-- slug: cmd-pass -->
**分類:** BOT 運用 / コマンド
**区別:** 混合（方向は仕様・具体は運用）

### 書式

```
     Command: PASS
  Parameters: <password>
```

### 判断

- クライアント発（下流 → BOT → 上流）: 変換する
- サーバー発（上流 → BOT → 下流）: なし

### 根拠・理由

PASS は登録時に NICK・USER に先行する接続単位のコマンドです。ただし BOT が下流のパスワード検証を行うかどうか、上流にどのパスワードを提示するかは運用設定です。

### 変換の内容

下流の PASS は BOT 自身のサーバー接続パスワードとして受理し、上流へは BOT の設定した PASS を送る。クライアントの PASS を上流接続のパスワードとしてそのまま使わない。

### 関連項目

- IRC リファレンス: PASS コマンド（コマンド）
- AUTHENTICATE コマンド（コマンド）
- ERROR コマンド（コマンド）

---

## NICK コマンド
<!-- slug: cmd-nick -->
**分類:** BOT 運用 / コマンド
**区別:** 混合（方向は仕様・具体は運用）

### 書式

```
     Command: NICK
  Parameters: <nickname>
```

### 判断

- クライアント発（下流 → BOT → 上流）: 変換する
- サーバー発（上流 → BOT → 下流）: 中継する

### 根拠・理由

NICK は登録とニック変更の両方に使われ、サーバー発の NICK は旧 prefix を source として他クライアントへ通知されます。同一 nick を引き継ぐか別名で登録するかは運用です。

### 変換の内容

下流の希望 nick は原則として上流登録にも引き継ぐ。衝突等で上流の nick が下流と異なる場合は、サーバー発の NICK 通知は下流の nick に置き換えて伝える。登録時の 431〜436 の扱いは numeric 項目に従います。

### 原典間の違い（関連）

引数書式または収録状況が原典間で異なります。modern: `<nickname>`。RFC 1459: `<nickname> [ <hopcount> ]`。詳細は「原典間の違い」分類の項目を参照してください。

### 関連項目

- IRC リファレンス: NICK コマンド（コマンド）
- ERR_NONICKNAMEGIVEN (431)（numeric 応答）
- ERR_ERRONEUSNICKNAME (432)（numeric 応答）
- ERR_NICKNAMEINUSE (433)（numeric 応答）
- ERR_NICKCOLLISION (436)（numeric 応答）
- CHANTYPES パラメータ（ISUPPORT パラメータ）

---

## USER コマンド
<!-- slug: cmd-user -->
**分類:** BOT 運用 / コマンド
**区別:** 混合（方向は仕様・具体は運用）

### 書式

```
     Command: USER
  Parameters: <username> 0 * <realname>
```

### 判断

- クライアント発（下流 → BOT → 上流）: 変換する
- サーバー発（上流 → BOT → 下流）: なし

### 根拠・理由

USER は接続登録専用の接続単位コマンドです。どの username・realname で上流に現れるかは運用設定です。

### 変換の内容

下流の USER は BOT が下流接続の登録情報として受理し、上流へは BOT の設定した USER（username・realname）を送る。

### 原典間の違い（関連）

引数書式または収録状況が原典間で異なります。modern: `<username> 0 * <realname>`。RFC 1459: `<username> <hostname> <servername> <realname>`。RFC 2812: `<user> <mode> <unused> <realname>`。詳細は「原典間の違い」分類の項目を参照してください。

### 関連項目

- IRC リファレンス: USER コマンド（コマンド）
- ERR_NEEDMOREPARAMS (461)（numeric 応答）
- ERR_ALREADYREGISTERED (462)（numeric 応答）
- USERLEN パラメータ（ISUPPORT パラメータ）

---

## PING コマンド
<!-- slug: cmd-ping -->
**分類:** BOT 運用 / コマンド
**区別:** 仕様から決まる

### 書式

```
     Command: PING
  Parameters: <token>
```

### 判断

- クライアント発（下流 → BOT → 上流）: 変換する
- サーバー発（上流 → BOT → 下流）: 中継しない（終端する）

### 根拠・理由

PING は相手について token を返す仕組みであり、サーバー発 PING への PONG はそのサーバーへ届かなければなりません。サーバー発 PING を下流へ中継すると、応答は BOT 宛になり上流へ届きません。

### 変換の内容

クライアント発 PING は BOT が受けて上流へ送り直し、応答の PONG を下流へ返す。サーバー発 PING は中継せず BOT が PONG を返す。BOT 自身の死活監視 PING とは分離する。

### 原典間の違い（関連）

引数書式または収録状況が原典間で異なります。modern: `<token>`。RFC 1459: `<server1> [<server2>]`。RFC 2812: `<server1> [ <server2> ]`。詳細は「原典間の違い」分類の項目を参照してください。

### 関連項目

- IRC リファレンス: PING コマンド（コマンド）
- ERR_NEEDMOREPARAMS (461)（numeric 応答）
- ERR_NOORIGIN (409)（numeric 応答）
- PONG コマンド（コマンド）

---

## PONG コマンド
<!-- slug: cmd-pong -->
**分類:** BOT 運用 / コマンド
**区別:** 仕様から決まる

### 書式

```
     Command: PONG
  Parameters: [<server>] <token>
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継しない（終端する）
- サーバー発（上流 → BOT → 下流）: 中継する

### 根拠・理由

PONG の返し先は PING の送信元であり、接続ごとに意味を持ちます。

### 変換の内容

クライアント発 PONG は BOT が消費する（BOT 宛の PING への応答）。サーバー発 PONG は、クライアント発 PING への応答として中継する。

### 原典間の違い（関連）

引数書式または収録状況が原典間で異なります。modern: `[<server>] <token>`。RFC 1459: `<daemon> [<daemon2>]`。RFC 2812: `<server> [ <server2> ]`。詳細は「原典間の違い」分類の項目を参照してください。

### 関連項目

- IRC リファレンス: PONG コマンド（コマンド）
- PING コマンド（コマンド）

---

## OPER コマンド
<!-- slug: cmd-oper -->
**分類:** BOT 運用 / コマンド
**区別:** 運用判断が要る

### 書式

```
     Command: OPER
  Parameters: <name> <password>
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継しない
- サーバー発（上流 → BOT → 下流）: なし

### 根拠・理由

OPER はサーバーのオペレータ資格をその接続に与えるコマンドであり、資格情報の提示先は接続するサーバーです。BOT を経由させるかは運用判断です。

### 変換の内容

クライアントの OPER を上流へ流さない。上流で BOT がオペレータになる場合は BOT の運用設定で別に行い、下流クライアントの権限とは分離する。

### 原典間の違い（関連）

引数書式または収録状況が原典間で異なります。modern: `<name> <password>`。RFC 1459: `<user> <password>`。詳細は「原典間の違い」分類の項目を参照してください。

### 関連項目

- IRC リファレンス: OPER コマンド（コマンド）
- ERR_NEEDMOREPARAMS (461)（numeric 応答）
- ERR_PASSWDMISMATCH (464)（numeric 応答）
- ERR_NOOPERHOST (491)（numeric 応答）
- RPL_YOUREOPER (381)（numeric 応答）
- MODE コマンド（コマンド）

---

## QUIT コマンド
<!-- slug: cmd-quit -->
**分類:** BOT 運用 / コマンド
**区別:** 混合（方向は仕様・具体は運用）

### 書式

```
    Command: QUIT
 Parameters: [<reason>]
```

### 判断

- クライアント発（下流 → BOT → 上流）: 変換する
- サーバー発（上流 → BOT → 下流）: 中継する

### 根拠・理由

QUIT はクライアント側でセッションを終えるコマンドであり、サーバー発の QUIT は他クライアントへの通知です。

### 変換の内容

下流クライアントの切断は消費し、上流接続を切る場合は理由文を持った QUIT に変換する（上流接続を維持したまま下流だけ切り替える場合は運用設定）。他ユーザーの QUIT 通知は中継する。

### 原典間の違い（関連）

引数書式または収録状況が原典間で異なります。modern: `[<reason>]`。RFC 1459: `[<Quit message>]`。RFC 2812: `[ <Quit Message> ]`。詳細は「原典間の違い」分類の項目を参照してください。

### 関連項目

- IRC リファレンス: QUIT コマンド（コマンド）
- ERROR コマンド（コマンド）

---

## ERROR コマンド
<!-- slug: cmd-error -->
**分類:** BOT 運用 / コマンド
**区別:** 混合（方向は仕様・具体は運用）

### 書式

```
    Command: ERROR
 Parameters: <reason>
```

### 判断

- クライアント発（下流 → BOT → 上流）: なし
- サーバー発（上流 → BOT → 下流）: 中継しない（終端する）

### 根拠・理由

ERROR はサーバーがクライアントへ送る致命的な接続終了メッセージです。BOT が両接続を持つ以上、下流への出し方は運用です。

### 変換の内容

サーバー発 ERROR は接続終了の通知です。そのまま下流へ流すと下流クライアントも切断されるため、流す場合は BOT 自身の接続終了として同等の通知を出す形に変換する。自動再接続するかは運用です。

### 原典間の違い（関連）

引数書式または収録状況が原典間で異なります。modern: `<reason>`。RFC 1459: `<error message>`。RFC 2812: `<error message>`。詳細は「原典間の違い」分類の項目を参照してください。

### 関連項目

- IRC リファレンス: ERROR コマンド（コマンド）

---

## JOIN コマンド
<!-- slug: cmd-join -->
**分類:** BOT 運用 / コマンド
**区別:** 混合（方向は仕様・具体は運用）

### 書式

```
     Command: JOIN
  Parameters: <channel>{,<channel>} [<key>{,<key>}]
  Alt Params: 0
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継する
- サーバー発（上流 → BOT → 下流）: 中継する

### 根拠・理由

状態変更と照会の意味は上流サーバーが権威を持ち、BOT はクライアントとして上流へ送り、応答・通知を下流へ伝える構造です（modern の Client Messages の前提）。BOT が状態をキャッシュして代替応答する設計も可能であり、その場合は変換になります。

### 変換の内容

原則としてそのまま中継する。extended-join 有効時はサーバー発 JOIN にアカウント名と実名が含まれる。BOT は下流の能力に合わせて付加・除去を変換する（タグ・能力項目を参照）。 自分の接続を指すパラメータ（現在の nick 等）は下流の名前と異なる場合に置き換える。

### 原典間の違い（関連）

引数書式または収録状況が原典間で異なります。modern: `<channel>{,<channel>} [<key>{,<key>}]
  Alt Params: 0`。RFC 1459: `<channel>{,<channel>} [<key>{,<key>}]`。RFC 2812: `( <channel> *( "," <channel> ) [ <key> *( "," <key> ) ] ) / "0"`。詳細は「原典間の違い」分類の項目を参照してください。

### 関連項目

- IRC リファレンス: JOIN コマンド（コマンド）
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
**分類:** BOT 運用 / コマンド
**区別:** 混合（方向は仕様・具体は運用）

### 書式

```
     Command: PART
  Parameters: <channel>{,<channel>} [<reason>]
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継する
- サーバー発（上流 → BOT → 下流）: 中継する

### 根拠・理由

状態変更と照会の意味は上流サーバーが権威を持ち、BOT はクライアントとして上流へ送り、応答・通知を下流へ伝える構造です（modern の Client Messages の前提）。BOT が状態をキャッシュして代替応答する設計も可能であり、その場合は変換になります。

### 変換の内容

原則としてそのまま中継する。自分の接続を指すパラメータ（現在の nick 等）は下流の名前と異なる場合に置き換える。

### 原典間の違い（関連）

引数書式または収録状況が原典間で異なります。modern: `<channel>{,<channel>} [<reason>]`。RFC 1459: `<channel>{,<channel>}`。RFC 2812: `<channel> *( "," <channel> ) [ <Part Message> ]`。詳細は「原典間の違い」分類の項目を参照してください。

### 関連項目

- IRC リファレンス: PART コマンド（コマンド）
- ERR_NEEDMOREPARAMS (461)（numeric 応答）
- ERR_NOSUCHCHANNEL (403)（numeric 応答）
- ERR_NOTONCHANNEL (442)（numeric 応答）

---

## TOPIC コマンド
<!-- slug: cmd-topic -->
**分類:** BOT 運用 / コマンド
**区別:** 混合（方向は仕様・具体は運用）

### 書式

```
     Command: TOPIC
  Parameters: <channel> [<topic>]
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継する
- サーバー発（上流 → BOT → 下流）: 中継する

### 根拠・理由

状態変更と照会の意味は上流サーバーが権威を持ち、BOT はクライアントとして上流へ送り、応答・通知を下流へ伝える構造です（modern の Client Messages の前提）。BOT が状態をキャッシュして代替応答する設計も可能であり、その場合は変換になります。

### 変換の内容

原則としてそのまま中継する。自分の接続を指すパラメータ（現在の nick 等）は下流の名前と異なる場合に置き換える。

### 関連項目

- IRC リファレンス: TOPIC コマンド（コマンド）
- ERR_NEEDMOREPARAMS (461)（numeric 応答）
- ERR_NOSUCHCHANNEL (403)（numeric 応答）
- ERR_NOTONCHANNEL (442)（numeric 応答）
- ERR_CHANOPRIVSNEEDED (482)（numeric 応答）
- RPL_NOTOPIC (331)（numeric 応答）
- RPL_TOPIC (332)（numeric 応答）
- RPL_TOPICWHOTIME (333)（numeric 応答）
- Protected Topic Mode（モード・プレフィックス）

---

## NAMES コマンド
<!-- slug: cmd-names -->
**分類:** BOT 運用 / コマンド
**区別:** 混合（方向は仕様・具体は運用）

### 書式

```
     Command: NAMES
  Parameters: <channel>{,<channel>}
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継する
- サーバー発（上流 → BOT → 下流）: 中継する

### 根拠・理由

状態変更と照会の意味は上流サーバーが権威を持ち、BOT はクライアントとして上流へ送り、応答・通知を下流へ伝える構造です（modern の Client Messages の前提）。BOT が状態をキャッシュして代替応答する設計も可能であり、その場合は変換になります。

### 変換の内容

原則としてそのまま中継する。multi-prefix・userhost-in-names の能力有無で応答形式が変わるため、下流の能力に合わせて変換する条件があります。 自分の接続を指すパラメータ（現在の nick 等）は下流の名前と異なる場合に置き換える。

### 原典間の違い（関連）

引数書式または収録状況が原典間で異なります。modern: `<channel>{,<channel>}`。RFC 1459: `[<channel>{,<channel>}]`。RFC 2812: `[ <channel> *( "," <channel> ) [ <target> ] ]`。詳細は「原典間の違い」分類の項目を参照してください。

### 関連項目

- IRC リファレンス: NAMES コマンド（コマンド）
- RPL_NAMREPLY (353)（numeric 応答）
- RPL_ENDOFNAMES (366)（numeric 応答）
- Secret Channel Mode（モード・プレフィックス）
- Invisible User Mode（モード・プレフィックス）
- TARGMAX パラメータ（ISUPPORT パラメータ）

---

## LIST コマンド
<!-- slug: cmd-list -->
**分類:** BOT 運用 / コマンド
**区別:** 混合（方向は仕様・具体は運用）

### 書式

```
     Command: LIST
  Parameters: [<channel>{,<channel>}] [<elistcond>{,<elistcond>}]
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継する
- サーバー発（上流 → BOT → 下流）: 中継する

### 根拠・理由

状態変更と照会の意味は上流サーバーが権威を持ち、BOT はクライアントとして上流へ送り、応答・通知を下流へ伝える構造です（modern の Client Messages の前提）。BOT が状態をキャッシュして代替応答する設計も可能であり、その場合は変換になります。

### 変換の内容

原則としてそのまま中継する。自分の接続を指すパラメータ（現在の nick 等）は下流の名前と異なる場合に置き換える。

### 原典間の違い（関連）

引数書式または収録状況が原典間で異なります。modern: `[<channel>{,<channel>}] [<elistcond>{,<elistcond>}]`。RFC 1459: `[<channel>{,<channel>} [<server>]]`。RFC 2812: `[ <channel> *( "," <channel> ) [ <target> ] ]`。詳細は「原典間の違い」分類の項目を参照してください。

### 関連項目

- IRC リファレンス: LIST コマンド（コマンド）
- RPL_LISTSTART (321)（numeric 応答）
- RPL_LIST (322)（numeric 応答）
- RPL_LISTEND (323)（numeric 応答）
- Secret Channel Mode（モード・プレフィックス）
- ELIST パラメータ（ISUPPORT パラメータ）

---

## INVITE コマンド
<!-- slug: cmd-invite -->
**分類:** BOT 運用 / コマンド
**区別:** 混合（方向は仕様・具体は運用）

### 書式

```
     Command: INVITE
  Parameters: <nickname> <channel>
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継する
- サーバー発（上流 → BOT → 下流）: 中継する

### 根拠・理由

状態変更と照会の意味は上流サーバーが権威を持ち、BOT はクライアントとして上流へ送り、応答・通知を下流へ伝える構造です（modern の Client Messages の前提）。BOT が状態をキャッシュして代替応答する設計も可能であり、その場合は変換になります。

### 変換の内容

原則としてそのまま中継する。自分の接続を指すパラメータ（現在の nick 等）は下流の名前と異なる場合に置き換える。

### 関連項目

- IRC リファレンス: INVITE コマンド（コマンド）
- RPL_INVITING (341)（numeric 応答）
- ERR_NEEDMOREPARAMS (461)（numeric 応答）
- ERR_NOSUCHCHANNEL (403)（numeric 応答）
- ERR_NOTONCHANNEL (442)（numeric 応答）
- ERR_CHANOPRIVSNEEDED (482)（numeric 応答）
- ERR_USERONCHANNEL (443)（numeric 応答）
- Invite-Only Channel Mode（モード・プレフィックス）
- Invite-Exception Channel Mode（モード・プレフィックス）

---

## KICK コマンド
<!-- slug: cmd-kick -->
**分類:** BOT 運用 / コマンド
**区別:** 混合（方向は仕様・具体は運用）

### 書式

```
      Command: KICK
   Parameters: <channel> <user> *( "," <user> ) [<comment>]
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継する
- サーバー発（上流 → BOT → 下流）: 中継する

### 根拠・理由

状態変更と照会の意味は上流サーバーが権威を持ち、BOT はクライアントとして上流へ送り、応答・通知を下流へ伝える構造です（modern の Client Messages の前提）。BOT が状態をキャッシュして代替応答する設計も可能であり、その場合は変換になります。

### 変換の内容

原則としてそのまま中継する。自分の接続を指すパラメータ（現在の nick 等）は下流の名前と異なる場合に置き換える。

### 原典間の違い（関連）

引数書式または収録状況が原典間で異なります。modern: `<channel> <user> *( "," <user> ) [<comment>]`。RFC 1459: `<channel> <user> [<comment>]`。RFC 2812: `<channel> *( "," <channel> ) <user> *( "," <user> ) [<comment>]`。詳細は「原典間の違い」分類の項目を参照してください。

### 関連項目

- IRC リファレンス: KICK コマンド（コマンド）
- ERR_NEEDMOREPARAMS (461)（numeric 応答）
- ERR_NOSUCHCHANNEL (403)（numeric 応答）
- ERR_CHANOPRIVSNEEDED (482)（numeric 応答）
- ERR_USERNOTINCHANNEL (441)（numeric 応答）
- ERR_NOTONCHANNEL (442)（numeric 応答）
- TARGMAX パラメータ（ISUPPORT パラメータ）

---

## MOTD コマンド
<!-- slug: cmd-motd -->
**分類:** BOT 運用 / コマンド
**区別:** 混合（方向は仕様・具体は運用）

### 書式

```
     Command: MOTD
  Parameters: [<target>]
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継する
- サーバー発（上流 → BOT → 下流）: 中継する

### 根拠・理由

状態変更と照会の意味は上流サーバーが権威を持ち、BOT はクライアントとして上流へ送り、応答・通知を下流へ伝える構造です（modern の Client Messages の前提）。BOT が状態をキャッシュして代替応答する設計も可能であり、その場合は変換になります。

### 変換の内容

原則としてそのまま中継する。自分の接続を指すパラメータ（現在の nick 等）は下流の名前と異なる場合に置き換える。

### 原典間の違い（関連）

引数書式または収録状況が原典間で異なります。modern: `[<target>]`。RFC 1459 にはコマンド節がありません。詳細は「原典間の違い」分類の項目を参照してください。

### 関連項目

- IRC リファレンス: MOTD コマンド（コマンド）
- ERR_NOSUCHSERVER (402)（numeric 応答）
- ERR_NOMOTD (422)（numeric 応答）
- RPL_MOTDSTART (375)（numeric 応答）
- RPL_MOTD (372)（numeric 応答）
- RPL_ENDOFMOTD (376)（numeric 応答）

---

## VERSION コマンド
<!-- slug: cmd-version -->
**分類:** BOT 運用 / コマンド
**区別:** 混合（方向は仕様・具体は運用）

### 書式

```
     Command: VERSION
  Parameters: [<target>]
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継する
- サーバー発（上流 → BOT → 下流）: 中継する

### 根拠・理由

状態変更と照会の意味は上流サーバーが権威を持ち、BOT はクライアントとして上流へ送り、応答・通知を下流へ伝える構造です（modern の Client Messages の前提）。BOT が状態をキャッシュして代替応答する設計も可能であり、その場合は変換になります。

### 変換の内容

原則としてそのまま中継する。自分の接続を指すパラメータ（現在の nick 等）は下流の名前と異なる場合に置き換える。

### 原典間の違い（関連）

引数書式または収録状況が原典間で異なります。modern: `[<target>]`。RFC 1459: `[<server>]`。詳細は「原典間の違い」分類の項目を参照してください。

### 関連項目

- IRC リファレンス: VERSION コマンド（コマンド）
- ERR_NOSUCHSERVER (402)（numeric 応答）
- RPL_ISUPPORT (005)（numeric 応答）
- RPL_VERSION (351)（numeric 応答）

---

## ADMIN コマンド
<!-- slug: cmd-admin -->
**分類:** BOT 運用 / コマンド
**区別:** 混合（方向は仕様・具体は運用）

### 書式

```
     Command: ADMIN
  Parameters: [<target>]
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継する
- サーバー発（上流 → BOT → 下流）: 中継する

### 根拠・理由

状態変更と照会の意味は上流サーバーが権威を持ち、BOT はクライアントとして上流へ送り、応答・通知を下流へ伝える構造です（modern の Client Messages の前提）。BOT が状態をキャッシュして代替応答する設計も可能であり、その場合は変換になります。

### 変換の内容

原則としてそのまま中継する。自分の接続を指すパラメータ（現在の nick 等）は下流の名前と異なる場合に置き換える。

### 原典間の違い（関連）

引数書式または収録状況が原典間で異なります。modern: `[<target>]`。RFC 1459: `[<server>]`。詳細は「原典間の違い」分類の項目を参照してください。

### 関連項目

- IRC リファレンス: ADMIN コマンド（コマンド）
- ERR_NOSUCHSERVER (402)（numeric 応答）
- RPL_ADMINME (256)（numeric 応答）
- RPL_ADMINLOC1 (257)（numeric 応答）
- RPL_ADMINLOC2 (258)（numeric 応答）
- RPL_ADMINEMAIL (259)（numeric 応答）

---

## CONNECT コマンド
<!-- slug: cmd-connect -->
**分類:** BOT 運用 / コマンド
**区別:** 運用判断が要る

### 書式

```
     Command: CONNECT
  Parameters: <target server> [<port> [<remote server>]]
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継しない
- サーバー発（上流 → BOT → 下流）: 中継しない

### 根拠・理由

このコマンドはオペレータ権限またはサーバー間接続に属するものであり、BOT は上流に対して通常のクライアントです。BOT が上流で権限を持つかどうかで扱いは変わるため、原則として流さない判断を運用設定とすることを推奨します。

### 変換の内容

クライアント発のコマンドは上流へ流さない。

### 原典間の違い（関連）

引数書式または収録状況が原典間で異なります。modern: `<target server> [<port> [<remote server>]]`。RFC 2812: `<target server> <port> [ <remote server> ]`。詳細は「原典間の違い」分類の項目を参照してください。

### 関連項目

- IRC リファレンス: CONNECT コマンド（コマンド）
- ERR_NOSUCHSERVER (402)（numeric 応答）
- ERR_NEEDMOREPARAMS (461)（numeric 応答）
- ERR_NOPRIVILEGES (481)（numeric 応答）
- ERR_NOPRIVS (723)（numeric 応答）

---

## LUSERS コマンド
<!-- slug: cmd-lusers -->
**分類:** BOT 運用 / コマンド
**区別:** 混合（方向は仕様・具体は運用）

### 書式

```
     Command: LUSERS
  Parameters: None
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継する
- サーバー発（上流 → BOT → 下流）: 中継する

### 根拠・理由

状態変更と照会の意味は上流サーバーが権威を持ち、BOT はクライアントとして上流へ送り、応答・通知を下流へ伝える構造です（modern の Client Messages の前提）。BOT が状態をキャッシュして代替応答する設計も可能であり、その場合は変換になります。

### 変換の内容

原則としてそのまま中継する。自分の接続を指すパラメータ（現在の nick 等）は下流の名前と異なる場合に置き換える。

### 原典間の違い（関連）

引数書式または収録状況が原典間で異なります。modern: `None`。RFC 1459 にはコマンド節がありません。RFC 2812: `[ <mask> [ <target> ] ]`。詳細は「原典間の違い」分類の項目を参照してください。

### 関連項目

- IRC リファレンス: LUSERS コマンド（コマンド）

---

## TIME コマンド
<!-- slug: cmd-time -->
**分類:** BOT 運用 / コマンド
**区別:** 混合（方向は仕様・具体は運用）

### 書式

```
     Command: TIME
  Parameters: [<server>]
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継する
- サーバー発（上流 → BOT → 下流）: 中継する

### 根拠・理由

状態変更と照会の意味は上流サーバーが権威を持ち、BOT はクライアントとして上流へ送り、応答・通知を下流へ伝える構造です（modern の Client Messages の前提）。BOT が状態をキャッシュして代替応答する設計も可能であり、その場合は変換になります。

### 変換の内容

原則としてそのまま中継する。自分の接続を指すパラメータ（現在の nick 等）は下流の名前と異なる場合に置き換える。

### 原典間の違い（関連）

引数書式または収録状況が原典間で異なります。modern: `[<server>]`。RFC 2812: `[ <target> ]`。詳細は「原典間の違い」分類の項目を参照してください。

### 関連項目

- IRC リファレンス: TIME コマンド（コマンド）
- ERR_NOSUCHSERVER (402)（numeric 応答）
- RPL_TIME (391)（numeric 応答）

---

## STATS コマンド
<!-- slug: cmd-stats -->
**分類:** BOT 運用 / コマンド
**区別:** 混合（方向は仕様・具体は運用）

### 書式

```
     Command: STATS
  Parameters: <query> [<server>]
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継する
- サーバー発（上流 → BOT → 下流）: 中継する

### 根拠・理由

状態変更と照会の意味は上流サーバーが権威を持ち、BOT はクライアントとして上流へ送り、応答・通知を下流へ伝える構造です（modern の Client Messages の前提）。BOT が状態をキャッシュして代替応答する設計も可能であり、その場合は変換になります。

### 変換の内容

原則としてそのまま中継する。自分の接続を指すパラメータ（現在の nick 等）は下流の名前と異なる場合に置き換える。

### 原典間の違い（関連）

引数書式または収録状況が原典間で異なります。modern: `<query> [<server>]`。RFC 1459: `[<query> [<server>]]`。RFC 2812: `[ <query> [ <target> ] ]`。詳細は「原典間の違い」分類の項目を参照してください。

### 関連項目

- IRC リファレンス: STATS コマンド（コマンド）
- ERR_NOSUCHSERVER (402)（numeric 応答）
- ERR_NEEDMOREPARAMS (461)（numeric 応答）
- ERR_NOPRIVILEGES (481)（numeric 応答）
- ERR_NOPRIVS (723)（numeric 応答）
- RPL_STATSUPTIME (242)（numeric 応答）
- RPL_STATSCOMMANDS (212)（numeric 応答）
- RPL_ENDOFSTATS (219)（numeric 応答）

---

## HELP コマンド
<!-- slug: cmd-help -->
**分類:** BOT 運用 / コマンド
**区別:** 混合（方向は仕様・具体は運用）

### 書式

```
     Command: HELP
  Parameters: [<subject>]
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継する
- サーバー発（上流 → BOT → 下流）: 中継する

### 根拠・理由

状態変更と照会の意味は上流サーバーが権威を持ち、BOT はクライアントとして上流へ送り、応答・通知を下流へ伝える構造です（modern の Client Messages の前提）。BOT が状態をキャッシュして代替応答する設計も可能であり、その場合は変換になります。

### 変換の内容

原則としてそのまま中継する。自分の接続を指すパラメータ（現在の nick 等）は下流の名前と異なる場合に置き換える。

### 原典間の違い（関連）

引数書式または収録状況が原典間で異なります。modern: `[<subject>]`。RFC 1459 にはコマンド節がありません。RFC 2812 にはコマンド節がありません。詳細は「原典間の違い」分類の項目を参照してください。

### 関連項目

- IRC リファレンス: HELP コマンド（コマンド）
- NOTICE コマンド（コマンド）

---

## INFO コマンド
<!-- slug: cmd-info -->
**分類:** BOT 運用 / コマンド
**区別:** 混合（方向は仕様・具体は運用）

### 書式

```
     Command: INFO
  Parameters: None
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継する
- サーバー発（上流 → BOT → 下流）: 中継する

### 根拠・理由

状態変更と照会の意味は上流サーバーが権威を持ち、BOT はクライアントとして上流へ送り、応答・通知を下流へ伝える構造です（modern の Client Messages の前提）。BOT が状態をキャッシュして代替応答する設計も可能であり、その場合は変換になります。

### 変換の内容

原則としてそのまま中継する。自分の接続を指すパラメータ（現在の nick 等）は下流の名前と異なる場合に置き換える。

### 原典間の違い（関連）

引数書式または収録状況が原典間で異なります。modern: `None`。RFC 1459: `[<server>]`。RFC 2812: `[ <target> ]`。詳細は「原典間の違い」分類の項目を参照してください。

### 関連項目

- IRC リファレンス: INFO コマンド（コマンド）
- RPL_INFO (371)（numeric 応答）
- RPL_ENDOFINFO (374)（numeric 応答）

---

## MODE コマンド
<!-- slug: cmd-mode -->
**分類:** BOT 運用 / コマンド
**区別:** 混合（方向は仕様・具体は運用）

### 書式

```
     Command: MODE
  Parameters: <target> [<modestring> [<mode arguments>...]]
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継する
- サーバー発（上流 → BOT → 下流）: 中継する

### 根拠・理由

状態変更と照会の意味は上流サーバーが権威を持ち、BOT はクライアントとして上流へ送り、応答・通知を下流へ伝える構造です（modern の Client Messages の前提）。BOT が状態をキャッシュして代替応答する設計も可能であり、その場合は変換になります。

### 変換の内容

原則としてそのまま中継する。自分自身のユーザーモードは下流設定と上流設定を分けうるため条件付きで変換する。チャンネルモードと他者のモード通知は中継する。 自分の接続を指すパラメータ（現在の nick 等）は下流の名前と異なる場合に置き換える。

### 原典間の違い（関連）

引数書式または収録状況が原典間で異なります。modern: `<target> [<modestring> [<mode arguments>...]]`。RFC 1459: ``。RFC 2812: `<nickname> *( ( "+" / "-" ) *( "i" / "w" / "o" / "O" / "r" ) )`。詳細は「原典間の違い」分類の項目を参照してください。

### 関連項目

- IRC リファレンス: MODE コマンド（コマンド）
- EXTBAN パラメータ（ISUPPORT パラメータ）
- CHANMODES パラメータ（ISUPPORT パラメータ）
- Ban Channel Mode（モード・プレフィックス）
- Exception Channel Mode（モード・プレフィックス）
- Invite-Exception Channel Mode（モード・プレフィックス）

---

## PRIVMSG コマンド
<!-- slug: cmd-privmsg -->
**分類:** BOT 運用 / コマンド
**区別:** 混合（方向は仕様・具体は運用）

### 書式

```
     Command: PRIVMSG
  Parameters: <target>{,<target>} <text to be sent>
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継する
- サーバー発（上流 → BOT → 下流）: 中継する

### 根拠・理由

状態変更と照会の意味は上流サーバーが権威を持ち、BOT はクライアントとして上流へ送り、応答・通知を下流へ伝える構造です（modern の Client Messages の前提）。BOT が状態をキャッシュして代替応答する設計も可能であり、その場合は変換になります。

### 変換の内容

原則としてそのまま中継する。メッセージのタグはタグ項目の判断に従い、本文と宛先は中継する。echo-message の扱いは能力項目を参照。 自分の接続を指すパラメータ（現在の nick 等）は下流の名前と異なる場合に置き換える。

### 原典間の違い（関連）

引数書式または収録状況が原典間で異なります。modern: `<target>{,<target>} <text to be sent>`。RFC 1459: `<receiver>{,<receiver>} <text to be sent>`。RFC 2812: `<msgtarget> <text to be sent>`。詳細は「原典間の違い」分類の項目を参照してください。

### 関連項目

- IRC リファレンス: PRIVMSG コマンド（コマンド）
- ERR_NOSUCHNICK (401)（numeric 応答）
- ERR_NOSUCHSERVER (402)（numeric 応答）
- ERR_CANNOTSENDTOCHAN (404)（numeric 応答）
- ERR_NORECIPIENT (411)（numeric 応答）
- ERR_NOTEXTTOSEND (412)（numeric 応答）
- RPL_AWAY (301)（numeric 応答）
- Ban Channel Mode（モード・プレフィックス）
- Moderated Channel Mode（モード・プレフィックス）
- STATUSMSG パラメータ（ISUPPORT パラメータ）

---

## NOTICE コマンド
<!-- slug: cmd-notice -->
**分類:** BOT 運用 / コマンド
**区別:** 混合（方向は仕様・具体は運用）

### 書式

```
     Command: NOTICE
  Parameters: <target>{,<target>} <text to be sent>
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継する
- サーバー発（上流 → BOT → 下流）: 中継する

### 根拠・理由

状態変更と照会の意味は上流サーバーが権威を持ち、BOT はクライアントとして上流へ送り、応答・通知を下流へ伝える構造です（modern の Client Messages の前提）。BOT が状態をキャッシュして代替応答する設計も可能であり、その場合は変換になります。

### 変換の内容

原則としてそのまま中継する。PRIVMSG と同じく本文・宛先は中継し、タグはタグ項目に従います。 自分の接続を指すパラメータ（現在の nick 等）は下流の名前と異なる場合に置き換える。

### 原典間の違い（関連）

引数書式または収録状況が原典間で異なります。modern: `<target>{,<target>} <text to be sent>`。RFC 1459: `<nickname> <text>`。RFC 2812: `<msgtarget> <text>`。詳細は「原典間の違い」分類の項目を参照してください。

### 関連項目

- IRC リファレンス: NOTICE コマンド（コマンド）
- PRIVMSG コマンド（コマンド）

---

## WHO コマンド
<!-- slug: cmd-who -->
**分類:** BOT 運用 / コマンド
**区別:** 混合（方向は仕様・具体は運用）

### 書式

```
     Command: WHO
  Parameters: <mask>
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継する
- サーバー発（上流 → BOT → 下流）: 中継する

### 根拠・理由

状態変更と照会の意味は上流サーバーが権威を持ち、BOT はクライアントとして上流へ送り、応答・通知を下流へ伝える構造です（modern の Client Messages の前提）。BOT が状態をキャッシュして代替応答する設計も可能であり、その場合は変換になります。

### 変換の内容

原則としてそのまま中継する。whox 能力（WHO の拡張書式）と token の扱いは下流の広告に合わせる。応答 numeric は numeric 項目に従います。 自分の接続を指すパラメータ（現在の nick 等）は下流の名前と異なる場合に置き換える。

### 原典間の違い（関連）

引数書式または収録状況が原典間で異なります。modern: `<mask>`。RFC 1459: `[<name> [<o>]]`。RFC 2812: `[ <mask> [ "o" ] ]`。詳細は「原典間の違い」分類の項目を参照してください。

### 関連項目

- IRC リファレンス: WHO コマンド（コマンド）
- RPL_WHOREPLY (352)（numeric 応答）
- RPL_ENDOFWHO (315)（numeric 応答）
- Invisible User Mode（モード・プレフィックス）

---

## WHOIS コマンド
<!-- slug: cmd-whois -->
**分類:** BOT 運用 / コマンド
**区別:** 混合（方向は仕様・具体は運用）

### 書式

```
     Command: WHOIS
  Parameters: [<target>] <nick>
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継する
- サーバー発（上流 → BOT → 下流）: 中継する

### 根拠・理由

状態変更と照会の意味は上流サーバーが権威を持ち、BOT はクライアントとして上流へ送り、応答・通知を下流へ伝える構造です（modern の Client Messages の前提）。BOT が状態をキャッシュして代替応答する設計も可能であり、その場合は変換になります。

### 変換の内容

原則としてそのまま中継する。自分の接続を指すパラメータ（現在の nick 等）は下流の名前と異なる場合に置き換える。

### 原典間の違い（関連）

引数書式または収録状況が原典間で異なります。modern: `[<target>] <nick>`。RFC 1459: `[<server>] <nickmask>[,<nickmask>[,...]]`。RFC 2812: `[ <target> ] <mask> *( "," <mask> )`。詳細は「原典間の違い」分類の項目を参照してください。

### 関連項目

- IRC リファレンス: WHOIS コマンド（コマンド）
- TARGMAX パラメータ（ISUPPORT パラメータ）

---

## WHOWAS コマンド
<!-- slug: cmd-whowas -->
**分類:** BOT 運用 / コマンド
**区別:** 混合（方向は仕様・具体は運用）

### 書式

```
     Command: WHOWAS
  Parameters: <nick> [<count>]
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継する
- サーバー発（上流 → BOT → 下流）: 中継する

### 根拠・理由

状態変更と照会の意味は上流サーバーが権威を持ち、BOT はクライアントとして上流へ送り、応答・通知を下流へ伝える構造です（modern の Client Messages の前提）。BOT が状態をキャッシュして代替応答する設計も可能であり、その場合は変換になります。

### 変換の内容

原則としてそのまま中継する。自分の接続を指すパラメータ（現在の nick 等）は下流の名前と異なる場合に置き換える。

### 原典間の違い（関連）

引数書式または収録状況が原典間で異なります。modern: `<nick> [<count>]`。RFC 1459: `<nickname> [<count> [<server>]]`。RFC 2812: `<nickname> *( "," <nickname> ) [ <count> [ <target> ] ]`。詳細は「原典間の違い」分類の項目を参照してください。

### 関連項目

- IRC リファレンス: WHOWAS コマンド（コマンド）

---

## KILL コマンド
<!-- slug: cmd-kill -->
**分類:** BOT 運用 / コマンド
**区別:** 運用判断が要る

### 書式

```
     Command: KILL
  Parameters: <nickname> <comment>
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継しない
- サーバー発（上流 → BOT → 下流）: 中継しない

### 根拠・理由

このコマンドはオペレータ権限またはサーバー間接続に属するものであり、BOT は上流に対して通常のクライアントです。BOT が上流で権限を持つかどうかで扱いは変わるため、原則として流さない判断を運用設定とすることを推奨します。

### 変換の内容

クライアント発のコマンドは上流へ流さない。

### 関連項目

- IRC リファレンス: KILL コマンド（コマンド）
- QUIT コマンド（コマンド）
- ERROR コマンド（コマンド）
- ERR_NOSUCHSERVER (402)（numeric 応答）
- ERR_NEEDMOREPARAMS (461)（numeric 応答）
- ERR_NOPRIVILEGES (481)（numeric 応答）
- ERR_NOPRIVS (723)（numeric 応答）

---

## REHASH コマンド
<!-- slug: cmd-rehash -->
**分類:** BOT 運用 / コマンド
**区別:** 運用判断が要る

### 書式

```
     Command: REHASH
  Parameters: None
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継しない
- サーバー発（上流 → BOT → 下流）: 中継しない

### 根拠・理由

このコマンドはオペレータ権限またはサーバー間接続に属するものであり、BOT は上流に対して通常のクライアントです。BOT が上流で権限を持つかどうかで扱いは変わるため、原則として流さない判断を運用設定とすることを推奨します。

### 変換の内容

クライアント発のコマンドは上流へ流さない。

### 関連項目

- IRC リファレンス: REHASH コマンド（コマンド）

---

## RESTART コマンド
<!-- slug: cmd-restart -->
**分類:** BOT 運用 / コマンド
**区別:** 運用判断が要る

### 書式

```
     Command: RESTART
  Parameters: None
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継しない
- サーバー発（上流 → BOT → 下流）: 中継しない

### 根拠・理由

このコマンドはオペレータ権限またはサーバー間接続に属するものであり、BOT は上流に対して通常のクライアントです。BOT が上流で権限を持つかどうかで扱いは変わるため、原則として流さない判断を運用設定とすることを推奨します。

### 変換の内容

クライアント発のコマンドは上流へ流さない。

### 関連項目

- IRC リファレンス: RESTART コマンド（コマンド）

---

## SQUIT コマンド
<!-- slug: cmd-squit -->
**分類:** BOT 運用 / コマンド
**区別:** 運用判断が要る

### 書式

```
     Command: SQUIT
  Parameters: <server> <comment>
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継しない
- サーバー発（上流 → BOT → 下流）: 中継しない

### 根拠・理由

このコマンドはオペレータ権限またはサーバー間接続に属するものであり、BOT は上流に対して通常のクライアントです。BOT が上流で権限を持つかどうかで扱いは変わるため、原則として流さない判断を運用設定とすることを推奨します。

### 変換の内容

クライアント発のコマンドは上流へ流さない。

### 関連項目

- IRC リファレンス: SQUIT コマンド（コマンド）

---

## AWAY コマンド
<!-- slug: cmd-away -->
**分類:** BOT 運用 / コマンド
**区別:** 混合（方向は仕様・具体は運用）

### 書式

```
     Command: AWAY
  Parameters: [<text>]
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継する
- サーバー発（上流 → BOT → 下流）: 中継する

### 根拠・理由

状態変更と照会の意味は上流サーバーが権威を持ち、BOT はクライアントとして上流へ送り、応答・通知を下流へ伝える構造です（modern の Client Messages の前提）。BOT が状態をキャッシュして代替応答する設計も可能であり、その場合は変換になります。

### 変換の内容

原則としてそのまま中継する。上流の away 状態は BOT の上流接続で設定される。BOT 自身の away 文と下流クライアントの away 文が競合する場合は変換する。 自分の接続を指すパラメータ（現在の nick 等）は下流の名前と異なる場合に置き換える。

### 原典間の違い（関連）

引数書式または収録状況が原典間で異なります。modern: `[<text>]`。RFC 1459: `[message]`。詳細は「原典間の違い」分類の項目を参照してください。

### 関連項目

- IRC リファレンス: AWAY コマンド（コマンド）
- PRIVMSG コマンド（コマンド）
- WHOIS コマンド（コマンド）
- RPL_UNAWAY (305)（numeric 応答）
- RPL_NOWAWAY (306)（numeric 応答）

---

## LINKS コマンド
<!-- slug: cmd-links -->
**分類:** BOT 運用 / コマンド
**区別:** 混合（方向は仕様・具体は運用）

### 書式

```
     Command: LINKS
  Parameters: None
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継する
- サーバー発（上流 → BOT → 下流）: 中継する

### 根拠・理由

状態変更と照会の意味は上流サーバーが権威を持ち、BOT はクライアントとして上流へ送り、応答・通知を下流へ伝える構造です（modern の Client Messages の前提）。BOT が状態をキャッシュして代替応答する設計も可能であり、その場合は変換になります。

### 変換の内容

原則としてそのまま中継する。自分の接続を指すパラメータ（現在の nick 等）は下流の名前と異なる場合に置き換える。

### 原典間の違い（関連）

引数書式または収録状況が原典間で異なります。modern: `None`。RFC 1459: `[[<remote server>] <server mask>]`。RFC 2812: `[ [ <remote server> ] <server mask> ]`。詳細は「原典間の違い」分類の項目を参照してください。

### 関連項目

- IRC リファレンス: LINKS コマンド（コマンド）
- RPL_LINKS (364)（numeric 応答）
- RPL_ENDOFLINKS (365)（numeric 応答）

---

## USERHOST コマンド
<!-- slug: cmd-userhost -->
**分類:** BOT 運用 / コマンド
**区別:** 混合（方向は仕様・具体は運用）

### 書式

```
     Command: USERHOST
  Parameters: <nickname>{ <nickname>}
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継する
- サーバー発（上流 → BOT → 下流）: 中継する

### 根拠・理由

状態変更と照会の意味は上流サーバーが権威を持ち、BOT はクライアントとして上流へ送り、応答・通知を下流へ伝える構造です（modern の Client Messages の前提）。BOT が状態をキャッシュして代替応答する設計も可能であり、その場合は変換になります。

### 変換の内容

原則としてそのまま中継する。自分の接続を指すパラメータ（現在の nick 等）は下流の名前と異なる場合に置き換える。

### 原典間の違い（関連）

引数書式または収録状況が原典間で異なります。modern: `<nickname>{ <nickname>}`。RFC 1459: `<nickname>{<space><nickname>}`。RFC 2812: `<nickname> *( SPACE <nickname> )`。詳細は「原典間の違い」分類の項目を参照してください。

### 関連項目

- IRC リファレンス: USERHOST コマンド（コマンド）
- ERR_NEEDMOREPARAMS (461)（numeric 応答）
- RPL_USERHOST (302)（numeric 応答）

---

## WALLOPS コマンド
<!-- slug: cmd-wallops -->
**分類:** BOT 運用 / コマンド
**区別:** 運用判断が要る

### 書式

```
     Command: WALLOPS
  Parameters: <text>
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継しない
- サーバー発（上流 → BOT → 下流）: 中継する

### 根拠・理由

このコマンドはオペレータ権限またはサーバー間接続に属するものであり、BOT は上流に対して通常のクライアントです。BOT が上流で権限を持つかどうかで扱いは変わるため、原則として流さない判断を運用設定とすることを推奨します。

### 変換の内容

クライアント発のコマンドは上流へ流さない。WALLOPS のサーバー発通知は中継します。

### 原典間の違い（関連）

引数書式または収録状況が原典間で異なります。modern: `<text>`。RFC 1459: `Text to be sent to all operators currently online`。RFC 2812: `<Text to be sent>`。詳細は「原典間の違い」分類の項目を参照してください。

### 関連項目

- IRC リファレンス: WALLOPS コマンド（コマンド）

---

## SERVER コマンド（RFC のみ）
<!-- slug: cmd-server -->
**分類:** BOT 運用 / コマンド
**区別:** 運用判断が要る

### 書式

```
Command: SERVER
Parameters: <servername> <hopcount> <info>
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継しない
- サーバー発（上流 → BOT → 下流）: 中継しない

### 根拠・理由

このコマンドはオペレータ権限またはサーバー間接続に属するものであり、BOT は上流に対して通常のクライアントです。BOT が上流で権限を持つかどうかで扱いは変わるため、原則として流さない判断を運用設定とすることを推奨します。

### 変換の内容

クライアント発のコマンドは上流へ流さない。

### 関連項目

- IRC リファレンス: SERVER コマンド（RFC のみ）（コマンド）
- Obsolete Commands（付録）（基盤・書式・接続登録）

---

## TRACE コマンド（RFC のみ）
<!-- slug: cmd-trace -->
**分類:** BOT 運用 / コマンド
**区別:** 運用判断が要る

### 書式

```
Command: TRACE
Parameters: [<server>]
Command: TRACE
Parameters: [ <target> ]
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継しない
- サーバー発（上流 → BOT → 下流）: 中継しない

### 根拠・理由

このコマンドはオペレータ権限またはサーバー間接続に属するものであり、BOT は上流に対して通常のクライアントです。BOT が上流で権限を持つかどうかで扱いは変わるため、原則として流さない判断を運用設定とすることを推奨します。

### 変換の内容

クライアント発のコマンドは上流へ流さない。modern 本体の付録は TRACE と SUMMON を廃止コマンドとして挙げています。

### 関連項目

- IRC リファレンス: TRACE コマンド（RFC のみ）（コマンド）
- Obsolete Commands（付録）（基盤・書式・接続登録）

---

## SUMMON コマンド（RFC のみ）
<!-- slug: cmd-summon -->
**分類:** BOT 運用 / コマンド
**区別:** 運用判断が要る

### 書式

```
Command: SUMMON
Parameters: <user> [<server>]
Command: SUMMON
Parameters: <user> [ <target> [ <channel> ] ]
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継しない
- サーバー発（上流 → BOT → 下流）: 中継しない

### 根拠・理由

このコマンドはオペレータ権限またはサーバー間接続に属するものであり、BOT は上流に対して通常のクライアントです。BOT が上流で権限を持つかどうかで扱いは変わるため、原則として流さない判断を運用設定とすることを推奨します。

### 変換の内容

クライアント発のコマンドは上流へ流さない。modern 本体の付録は TRACE と SUMMON を廃止コマンドとして挙げています。

### 関連項目

- IRC リファレンス: SUMMON コマンド（RFC のみ）（コマンド）
- Obsolete Commands（付録）（基盤・書式・接続登録）

---

## USERS コマンド（RFC のみ）
<!-- slug: cmd-users -->
**分類:** BOT 運用 / コマンド
**区別:** 運用判断が要る

### 書式

```
Command: USERS
Parameters: [<server>]
Command: USERS
Parameters: [ <target> ]
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継しない
- サーバー発（上流 → BOT → 下流）: 中継しない

### 根拠・理由

このコマンドはオペレータ権限またはサーバー間接続に属するものであり、BOT は上流に対して通常のクライアントです。BOT が上流で権限を持つかどうかで扱いは変わるため、原則として流さない判断を運用設定とすることを推奨します。

### 変換の内容

クライアント発のコマンドは上流へ流さない。

### 関連項目

- IRC リファレンス: USERS コマンド（RFC のみ）（コマンド）
- Obsolete Commands（付録）（基盤・書式・接続登録）

---

## ISON コマンド（RFC のみ）
<!-- slug: cmd-ison -->
**分類:** BOT 運用 / コマンド
**区別:** 混合（方向は仕様・具体は運用）

### 書式

```
Command: ISON
Parameters: <nickname>{<space><nickname>}
Command: ISON
Parameters: <nickname> *( SPACE <nickname> )
```

### 判断

- クライアント発（下流 → BOT → 上流）: 変換する
- サーバー発（上流 → BOT → 下流）: 中継する

### 根拠・理由

modern 本体の付録は「ISON: replaced by the IRCv3 Monitor specification」と明記しています。

### 変換の内容

ISON は MONITOR 能力に置き換わった照会です。上流に MONITOR が無く ISON しか無い場合は変換が要り、両方ある場合は MONITOR 側で処理します。単純な中継として扱わないでください。

### 関連項目

- IRC リファレンス: ISON コマンド（RFC のみ）（コマンド）
- Obsolete Commands（付録）（基盤・書式・接続登録）

---

## SERVICE コマンド（RFC のみ）
<!-- slug: cmd-service -->
**分類:** BOT 運用 / コマンド
**区別:** 運用判断が要る

### 書式

```
Command: SERVICE
Parameters: <nickname> <reserved> <distribution> <type> <reserved> <info>
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継しない
- サーバー発（上流 → BOT → 下流）: 中継しない

### 根拠・理由

このコマンドはオペレータ権限またはサーバー間接続に属するものであり、BOT は上流に対して通常のクライアントです。BOT が上流で権限を持つかどうかで扱いは変わるため、原則として流さない判断を運用設定とすることを推奨します。

### 変換の内容

クライアント発のコマンドは上流へ流さない。

### 関連項目

- IRC リファレンス: SERVICE コマンド（RFC のみ）（コマンド）
- Obsolete Commands（付録）（基盤・書式・接続登録）

---

## SERVLIST コマンド（RFC のみ）
<!-- slug: cmd-servlist -->
**分類:** BOT 運用 / コマンド
**区別:** 運用判断が要る

### 書式

```
Command: SERVLIST
Parameters: [ <mask> [ <type> ] ]
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継しない
- サーバー発（上流 → BOT → 下流）: 中継しない

### 根拠・理由

このコマンドはオペレータ権限またはサーバー間接続に属するものであり、BOT は上流に対して通常のクライアントです。BOT が上流で権限を持つかどうかで扱いは変わるため、原則として流さない判断を運用設定とすることを推奨します。

### 変換の内容

クライアント発のコマンドは上流へ流さない。

### 関連項目

- IRC リファレンス: SERVLIST コマンド（RFC のみ）（コマンド）
- Obsolete Commands（付録）（基盤・書式・接続登録）

---

## SQUERY コマンド（RFC のみ）
<!-- slug: cmd-squery -->
**分類:** BOT 運用 / コマンド
**区別:** 運用判断が要る

### 書式

```
Command: SQUERY
Parameters: <servicename> <text>
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継しない
- サーバー発（上流 → BOT → 下流）: 中継しない

### 根拠・理由

このコマンドはオペレータ権限またはサーバー間接続に属するものであり、BOT は上流に対して通常のクライアントです。BOT が上流で権限を持つかどうかで扱いは変わるため、原則として流さない判断を運用設定とすることを推奨します。

### 変換の内容

クライアント発のコマンドは上流へ流さない。

### 関連項目

- IRC リファレンス: SQUERY コマンド（RFC のみ）（コマンド）
- Obsolete Commands（付録）（基盤・書式・接続登録）

---

## DIE コマンド（RFC のみ）
<!-- slug: cmd-die -->
**分類:** BOT 運用 / コマンド
**区別:** 運用判断が要る

### 書式

```
Command: DIE
Parameters: None
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継しない
- サーバー発（上流 → BOT → 下流）: 中継しない

### 根拠・理由

このコマンドはオペレータ権限またはサーバー間接続に属するものであり、BOT は上流に対して通常のクライアントです。BOT が上流で権限を持つかどうかで扱いは変わるため、原則として流さない判断を運用設定とすることを推奨します。

### 変換の内容

クライアント発のコマンドは上流へ流さない。RFC 2812 は DIE を「MUST NOT be passed onto other connected servers」と定めています。

### 関連項目

- IRC リファレンス: DIE コマンド（RFC のみ）（コマンド）
- Obsolete Commands（付録）（基盤・書式・接続登録）

---

## ACCOUNT コマンド
<!-- slug: cmd-account -->
**分類:** BOT 運用 / コマンド
**区別:** 混合（方向は仕様・具体は運用）

### 書式

```
:nick!user@host ACCOUNT accountname
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継する
- サーバー発（上流 → BOT → 下流）: 中継する

### 根拠・理由

状態変更と照会の意味は上流サーバーが権威を持ち、BOT はクライアントとして上流へ送り、応答・通知を下流へ伝える構造です（modern の Client Messages の前提）。BOT が状態をキャッシュして代替応答する設計も可能であり、その場合は変換になります。

### 変換の内容

原則としてそのまま中継する。自分の接続を指すパラメータ（現在の nick 等）は下流の名前と異なる場合に置き換える。

### 関連項目

- IRC リファレンス: ACCOUNT コマンド（コマンド）
- account-notify Extension（IRCv3 拡張仕様）

---

## BATCH コマンド
<!-- slug: cmd-batch -->
**分類:** BOT 運用 / コマンド
**区別:** 混合（方向は仕様・具体は運用）

### 書式

```
BATCH +reference-tag type [<parameter 1> [<parameter 2> ... [<parameter n>]]]
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継する
- サーバー発（上流 → BOT → 下流）: 中継する

### 根拠・理由

状態変更と照会の意味は上流サーバーが権威を持ち、BOT はクライアントとして上流へ送り、応答・通知を下流へ伝える構造です（modern の Client Messages の前提）。BOT が状態をキャッシュして代替応答する設計も可能であり、その場合は変換になります。

### 変換の内容

原則としてそのまま中継する。自分の接続を指すパラメータ（現在の nick 等）は下流の名前と異なる場合に置き換える。

### 関連項目

- IRC リファレンス: BATCH コマンド（コマンド）
- batch Extension（IRCv3 拡張仕様）

---

## CHGHOST コマンド
<!-- slug: cmd-chghost -->
**分類:** BOT 運用 / コマンド
**区別:** 混合（方向は仕様・具体は運用）

### 書式

```
:nick!old_user@old_host.local CHGHOST new_user new_host.local
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継する
- サーバー発（上流 → BOT → 下流）: 中継する

### 根拠・理由

状態変更と照会の意味は上流サーバーが権威を持ち、BOT はクライアントとして上流へ送り、応答・通知を下流へ伝える構造です（modern の Client Messages の前提）。BOT が状態をキャッシュして代替応答する設計も可能であり、その場合は変換になります。

### 変換の内容

原則としてそのまま中継する。自分の接続を指すパラメータ（現在の nick 等）は下流の名前と異なる場合に置き換える。

### 関連項目

- IRC リファレンス: CHGHOST コマンド（コマンド）
- chghost Extension（IRCv3 拡張仕様）

---

## CHATHISTORY コマンド
<!-- slug: cmd-chathistory -->
**分類:** BOT 運用 / コマンド
**区別:** 混合（方向は仕様・具体は運用）

### 書式

```
CHATHISTORY <subcommand> <target> <timestamp | msgid> [<timestamp | msgid>] <limit>
CHATHISTORY TARGETS <timestamp> <timestamp> <limit>
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継する
- サーバー発（上流 → BOT → 下流）: 中継する

### 根拠・理由

状態変更と照会の意味は上流サーバーが権威を持ち、BOT はクライアントとして上流へ送り、応答・通知を下流へ伝える構造です（modern の Client Messages の前提）。BOT が状態をキャッシュして代替応答する設計も可能であり、その場合は変換になります。

### 変換の内容

原則としてそのまま中継する。自分の接続を指すパラメータ（現在の nick 等）は下流の名前と異なる場合に置き換える。

### 関連項目

- IRC リファレンス: CHATHISTORY コマンド（コマンド）
- chathistory Extension（IRCv3 拡張仕様）

---

## FAIL コマンド
<!-- slug: cmd-fail -->
**分類:** BOT 運用 / コマンド
**区別:** 混合（方向は仕様・具体は運用）

### 書式

```
<type> <command> <code> [<context>...] <description>
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継する
- サーバー発（上流 → BOT → 下流）: 中継する

### 根拠・理由

状態変更と照会の意味は上流サーバーが権威を持ち、BOT はクライアントとして上流へ送り、応答・通知を下流へ伝える構造です（modern の Client Messages の前提）。BOT が状態をキャッシュして代替応答する設計も可能であり、その場合は変換になります。

### 変換の内容

原則としてそのまま中継する。自分の接続を指すパラメータ（現在の nick 等）は下流の名前と異なる場合に置き換える。

### 関連項目

- IRC リファレンス: FAIL コマンド（コマンド）
- Standard Replies（IRCv3 拡張仕様）

---

## WARN コマンド
<!-- slug: cmd-warn -->
**分類:** BOT 運用 / コマンド
**区別:** 混合（方向は仕様・具体は運用）

### 書式

```
<type> <command> <code> [<context>...] <description>
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継する
- サーバー発（上流 → BOT → 下流）: 中継する

### 根拠・理由

状態変更と照会の意味は上流サーバーが権威を持ち、BOT はクライアントとして上流へ送り、応答・通知を下流へ伝える構造です（modern の Client Messages の前提）。BOT が状態をキャッシュして代替応答する設計も可能であり、その場合は変換になります。

### 変換の内容

原則としてそのまま中継する。自分の接続を指すパラメータ（現在の nick 等）は下流の名前と異なる場合に置き換える。

### 関連項目

- IRC リファレンス: WARN コマンド（コマンド）
- Standard Replies（IRCv3 拡張仕様）

---

## NOTE コマンド
<!-- slug: cmd-note -->
**分類:** BOT 運用 / コマンド
**区別:** 混合（方向は仕様・具体は運用）

### 書式

```
<type> <command> <code> [<context>...] <description>
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継する
- サーバー発（上流 → BOT → 下流）: 中継する

### 根拠・理由

状態変更と照会の意味は上流サーバーが権威を持ち、BOT はクライアントとして上流へ送り、応答・通知を下流へ伝える構造です（modern の Client Messages の前提）。BOT が状態をキャッシュして代替応答する設計も可能であり、その場合は変換になります。

### 変換の内容

原則としてそのまま中継する。自分の接続を指すパラメータ（現在の nick 等）は下流の名前と異なる場合に置き換える。

### 関連項目

- IRC リファレンス: NOTE コマンド（コマンド）
- Standard Replies（IRCv3 拡張仕様）

---

## MARKREAD コマンド
<!-- slug: cmd-markread -->
**分類:** BOT 運用 / コマンド
**区別:** 混合（方向は仕様・具体は運用）

### 書式

```
MARKREAD <target> [<timestamp>]
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継する
- サーバー発（上流 → BOT → 下流）: 中継する

### 根拠・理由

状態変更と照会の意味は上流サーバーが権威を持ち、BOT はクライアントとして上流へ送り、応答・通知を下流へ伝える構造です（modern の Client Messages の前提）。BOT が状態をキャッシュして代替応答する設計も可能であり、その場合は変換になります。

### 変換の内容

原則としてそのまま中継する。自分の接続を指すパラメータ（現在の nick 等）は下流の名前と異なる場合に置き換える。

### 関連項目

- IRC リファレンス: MARKREAD コマンド（コマンド）
- Read marker（IRCv3 拡張仕様）

---

## METADATA コマンド
<!-- slug: cmd-metadata -->
**分類:** BOT 運用 / コマンド
**区別:** 混合（方向は仕様・具体は運用）

### 書式

```
METADATA <Target> <Subcommand> [<Param 1> ... [<Param n>]]
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継する
- サーバー発（上流 → BOT → 下流）: 中継する

### 根拠・理由

状態変更と照会の意味は上流サーバーが権威を持ち、BOT はクライアントとして上流へ送り、応答・通知を下流へ伝える構造です（modern の Client Messages の前提）。BOT が状態をキャッシュして代替応答する設計も可能であり、その場合は変換になります。

### 変換の内容

原則としてそのまま中継する。自分の接続を指すパラメータ（現在の nick 等）は下流の名前と異なる場合に置き換える。

### 関連項目

- IRC リファレンス: METADATA コマンド（コマンド）
- Metadata（IRCv3 拡張仕様）

---

## MONITOR コマンド
<!-- slug: cmd-monitor -->
**分類:** BOT 運用 / コマンド
**区別:** 混合（方向は仕様・具体は運用）

### 書式

```
MONITOR=100
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継する
- サーバー発（上流 → BOT → 下流）: 中継する

### 根拠・理由

状態変更と照会の意味は上流サーバーが権威を持ち、BOT はクライアントとして上流へ送り、応答・通知を下流へ伝える構造です（modern の Client Messages の前提）。BOT が状態をキャッシュして代替応答する設計も可能であり、その場合は変換になります。

### 変換の内容

原則としてそのまま中継する。自分の接続を指すパラメータ（現在の nick 等）は下流の名前と異なる場合に置き換える。

### 関連項目

- IRC リファレンス: MONITOR コマンド（コマンド）
- Monitor（IRCv3 拡張仕様）

---

## REDACT コマンド
<!-- slug: cmd-redact -->
**分類:** BOT 運用 / コマンド
**区別:** 混合（方向は仕様・具体は運用）

### 書式

```
REDACT <target> <msgid> [<reason>]
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継する
- サーバー発（上流 → BOT → 下流）: 中継する

### 根拠・理由

状態変更と照会の意味は上流サーバーが権威を持ち、BOT はクライアントとして上流へ送り、応答・通知を下流へ伝える構造です（modern の Client Messages の前提）。BOT が状態をキャッシュして代替応答する設計も可能であり、その場合は変換になります。

### 変換の内容

原則としてそのまま中継する。自分の接続を指すパラメータ（現在の nick 等）は下流の名前と異なる場合に置き換える。

### 関連項目

- IRC リファレンス: REDACT コマンド（コマンド）
- Message redaction（IRCv3 拡張仕様）

---

## RENAME コマンド
<!-- slug: cmd-rename -->
**分類:** BOT 運用 / コマンド
**区別:** 混合（方向は仕様・具体は運用）

### 書式

```
Command: RENAME
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継する
- サーバー発（上流 → BOT → 下流）: 中継する

### 根拠・理由

状態変更と照会の意味は上流サーバーが権威を持ち、BOT はクライアントとして上流へ送り、応答・通知を下流へ伝える構造です（modern の Client Messages の前提）。BOT が状態をキャッシュして代替応答する設計も可能であり、その場合は変換になります。

### 変換の内容

原則としてそのまま中継する。自分の接続を指すパラメータ（現在の nick 等）は下流の名前と異なる場合に置き換える。

### 関連項目

- IRC リファレンス: RENAME コマンド（コマンド）
- Channel Renaming（IRCv3 拡張仕様）

---

## SETNAME コマンド
<!-- slug: cmd-setname -->
**分類:** BOT 運用 / コマンド
**区別:** 混合（方向は仕様・具体は運用）

### 書式

```
SETNAME :realname goes here
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継する
- サーバー発（上流 → BOT → 下流）: 中継する

### 根拠・理由

状態変更と照会の意味は上流サーバーが権威を持ち、BOT はクライアントとして上流へ送り、応答・通知を下流へ伝える構造です（modern の Client Messages の前提）。BOT が状態をキャッシュして代替応答する設計も可能であり、その場合は変換になります。

### 変換の内容

原則としてそのまま中継する。自分の接続を指すパラメータ（現在の nick 等）は下流の名前と異なる場合に置き換える。

### 関連項目

- IRC リファレンス: SETNAME コマンド（コマンド）
- setname Extension（IRCv3 拡張仕様）

---

## TAGMSG コマンド
<!-- slug: cmd-tagmsg -->
**分類:** BOT 運用 / コマンド
**区別:** 混合（方向は仕様・具体は運用）

### 書式

```
   Command: TAGMSG
Parameters: <msgtarget>
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継する
- サーバー発（上流 → BOT → 下流）: 中継する

### 根拠・理由

状態変更と照会の意味は上流サーバーが権威を持ち、BOT はクライアントとして上流へ送り、応答・通知を下流へ伝える構造です（modern の Client Messages の前提）。BOT が状態をキャッシュして代替応答する設計も可能であり、その場合は変換になります。

### 変換の内容

原則としてそのまま中継する。自分の接続を指すパラメータ（現在の nick 等）は下流の名前と異なる場合に置き換える。

### 関連項目

- IRC リファレンス: TAGMSG コマンド（コマンド）
- Message Tags（IRCv3 拡張仕様）

---

## WEBIRC コマンド
<!-- slug: cmd-webirc -->
**分類:** BOT 運用 / コマンド
**区別:** 混合（方向は仕様・具体は運用）

### 書式

```
Command: WEBIRC
```

### 判断

- クライアント発（下流 → BOT → 上流）: 変換する
- サーバー発（上流 → BOT → 下流）: なし

### 根拠・理由

WEBIRC は登録前に接続元情報をサーバーへ申告するコマンドです。下流の申告を上流の申告として使うかは運用ですが、機械的な中継ではありません。

### 変換の内容

下流クライアントの WEBIRC は受理せず、上流へは BOT 自身の接続元情報で WEBIRC を送る。

### 関連項目

- IRC リファレンス: WEBIRC コマンド（コマンド）
- WebIRC Extension（IRCv3 拡張仕様）

---

## STARTTLS コマンド
<!-- slug: cmd-starttls -->
**分類:** BOT 運用 / コマンド
**区別:** 仕様から決まる

### 書式

```
Command: STARTTLS
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継しない（終端する）
- サーバー発（上流 → BOT → 下流）: なし

### 根拠・理由

STARTTLS と RPL_STARTTLS（670）はその接続の TLS ハンドシェイク開始を指示する接続単位の仕組みです。

### 変換の内容

TLS ネゴシエーションは両接続で別々に行う。下流で STARTTLS を受けた場合は BOT が下流接続の TLS を終端し、上流で必要な場合は BOT が上流接続で行う。

### 関連項目

- IRC リファレンス: STARTTLS コマンド（コマンド）
- tls Extension（IRCv3 拡張仕様）

---

## REGISTER コマンド
<!-- slug: cmd-register -->
**分類:** BOT 運用 / コマンド
**区別:** 運用判断が要る

### 書式

```
REGISTER {<account> | "*"} {<email> | "*"} <password>
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継しない（終端する）
- サーバー発（上流 → BOT → 下流）: 中継しない（終端する）

### 根拠・理由

REGISTER はアカウント登録の仕様（作業中仕様）で定義されるコマンドです。誰のアカウントを作るかは運用です。

### 変換の内容

アカウント登録要求は BOT または上流のアカウント管理側で処理する。クライアントの登録要求を、そのまま BOT の上流アカウントの登録として流すか否かは運用設定であり、機械的に中継しない。

### 関連項目

- IRC リファレンス: REGISTER コマンド（コマンド）
- account-registration Extension（IRCv3 拡張仕様）

---

## VERIFY コマンド
<!-- slug: cmd-verify -->
**分類:** BOT 運用 / コマンド
**区別:** 運用判断が要る

### 書式

```
REGISTER {<account> | "*"} {<email> | "*"} <password>
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継しない（終端する）
- サーバー発（上流 → BOT → 下流）: 中継しない（終端する）

### 根拠・理由

REGISTER と同じく作業中仕様のコマンドであり、アカウント管理の主体は運用です。

### 変換の内容

VERIFY も登録要求と一体で処理する。機械的な中継はしない。

### 関連項目

- IRC リファレンス: VERIFY コマンド（コマンド）
- account-registration Extension（IRCv3 拡張仕様）

---

## ISUPPORT コマンド
<!-- slug: cmd-isupport -->
**分類:** BOT 運用 / コマンド
**区別:** 混合（方向は仕様・具体は運用）

### 書式

```
Command: ISUPPORT
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継する
- サーバー発（上流 → BOT → 下流）: 中継する

### 根拠・理由

状態変更と照会の意味は上流サーバーが権威を持ち、BOT はクライアントとして上流へ送り、応答・通知を下流へ伝える構造です（modern の Client Messages の前提）。BOT が状態をキャッシュして代替応答する設計も可能であり、その場合は変換になります。

### 変換の内容

原則としてそのまま中継する。自分の接続を指すパラメータ（現在の nick 等）は下流の名前と異なる場合に置き換える。

### 関連項目

- IRC リファレンス: ISUPPORT コマンド（コマンド）
- extended-isupport Extension（IRCv3 拡張仕様）

---
