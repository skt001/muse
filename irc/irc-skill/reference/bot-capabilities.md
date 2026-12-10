# BOT 運用: CAP 能力

出典の原典規定は各項目の「根拠・理由」を参照してください。対応する要素の説明は IRC リファレンス側の同名項目にあります。
対象: BOT 運用分類「CAP 能力」（32 項目）。

## CAP: account-notify
<!-- slug: cap-account-notify -->
**分類:** BOT 運用 / CAP 能力
**区別:** 仕様から決まる

### 書式

```
account-notify
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継しない（終端する）
- サーバー発（上流 → BOT → 下流）: 生成する

### 根拠・理由

CAP 交渉は接続ごとに登録を中断させて完結する仕組みであり、能力の一覧と有効状態は接続単位です。

### 変換の内容

交渉自体は中継しない。両接続で別々に CAP LS・REQ・ACK・NAK・END を行う。下流で有効化できる能力は、上流で有効化し BOT が鏡映しできるものに限るのが運用上の目安です。

### 関連項目

- IRC リファレンス: CAP: account-notify（CAP 能力）
- account-notify Extension（IRCv3 拡張仕様）
- CAP コマンド（コマンド）
- Capability Negotiation（能力交渉の概念）（基盤・書式・接続登録）

---

## CAP: account-tag
<!-- slug: cap-account-tag -->
**分類:** BOT 運用 / CAP 能力
**区別:** 仕様から決まる

### 書式

```
account-tag
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継しない（終端する）
- サーバー発（上流 → BOT → 下流）: 生成する

### 根拠・理由

CAP 交渉は接続ごとに登録を中断させて完結する仕組みであり、能力の一覧と有効状態は接続単位です。

### 変換の内容

交渉自体は中継しない。両接続で別々に CAP LS・REQ・ACK・NAK・END を行う。下流で有効化できる能力は、上流で有効化し BOT が鏡映しできるものに限るのが運用上の目安です。

### 関連項目

- IRC リファレンス: CAP: account-tag（CAP 能力）
- account-tag Extension（IRCv3 拡張仕様）
- CAP コマンド（コマンド）
- Capability Negotiation（能力交渉の概念）（基盤・書式・接続登録）

---

## CAP: away-notify
<!-- slug: cap-away-notify -->
**分類:** BOT 運用 / CAP 能力
**区別:** 仕様から決まる

### 書式

```
away-notify
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継しない（終端する）
- サーバー発（上流 → BOT → 下流）: 生成する

### 根拠・理由

CAP 交渉は接続ごとに登録を中断させて完結する仕組みであり、能力の一覧と有効状態は接続単位です。

### 変換の内容

交渉自体は中継しない。両接続で別々に CAP LS・REQ・ACK・NAK・END を行う。下流で有効化できる能力は、上流で有効化し BOT が鏡映しできるものに限るのが運用上の目安です。

### 関連項目

- IRC リファレンス: CAP: away-notify（CAP 能力）
- away-notify Extension（IRCv3 拡張仕様）
- CAP コマンド（コマンド）
- Capability Negotiation（能力交渉の概念）（基盤・書式・接続登録）

---

## CAP: batch
<!-- slug: cap-batch -->
**分類:** BOT 運用 / CAP 能力
**区別:** 仕様から決まる

### 書式

```
batch
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継しない（終端する）
- サーバー発（上流 → BOT → 下流）: 生成する

### 根拠・理由

CAP 交渉は接続ごとに登録を中断させて完結する仕組みであり、能力の一覧と有効状態は接続単位です。

### 変換の内容

交渉自体は中継しない。両接続で別々に CAP LS・REQ・ACK・NAK・END を行う。下流で有効化できる能力は、上流で有効化し BOT が鏡映しできるものに限るのが運用上の目安です。

### 関連項目

- IRC リファレンス: CAP: batch（CAP 能力）
- batch Extension（IRCv3 拡張仕様）
- CAP コマンド（コマンド）
- Capability Negotiation（能力交渉の概念）（基盤・書式・接続登録）

---

## CAP: chghost
<!-- slug: cap-chghost -->
**分類:** BOT 運用 / CAP 能力
**区別:** 仕様から決まる

### 書式

```
chghost
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継しない（終端する）
- サーバー発（上流 → BOT → 下流）: 生成する

### 根拠・理由

CAP 交渉は接続ごとに登録を中断させて完結する仕組みであり、能力の一覧と有効状態は接続単位です。

### 変換の内容

交渉自体は中継しない。両接続で別々に CAP LS・REQ・ACK・NAK・END を行う。下流で有効化できる能力は、上流で有効化し BOT が鏡映しできるものに限るのが運用上の目安です。

### 関連項目

- IRC リファレンス: CAP: chghost（CAP 能力）
- chghost Extension（IRCv3 拡張仕様）
- CAP コマンド（コマンド）
- Capability Negotiation（能力交渉の概念）（基盤・書式・接続登録）

---

## CAP: echo-message
<!-- slug: cap-echo-message -->
**分類:** BOT 運用 / CAP 能力
**区別:** 仕様から決まる

### 書式

```
echo-message
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継しない（終端する）
- サーバー発（上流 → BOT → 下流）: 生成する

### 根拠・理由

CAP 交渉は接続ごとに登録を中断させて完結する仕組みであり、能力の一覧と有効状態は接続単位です。

### 変換の内容

交渉自体は中継しない。両接続で別々に CAP LS・REQ・ACK・NAK・END を行う。下流で有効化できる能力は、上流で有効化し BOT が鏡映しできるものに限るのが運用上の目安です。

### 関連項目

- IRC リファレンス: CAP: echo-message（CAP 能力）
- echo-message Extension（IRCv3 拡張仕様）
- CAP コマンド（コマンド）
- Capability Negotiation（能力交渉の概念）（基盤・書式・接続登録）

---

## CAP: extended-join
<!-- slug: cap-extended-join -->
**分類:** BOT 運用 / CAP 能力
**区別:** 仕様から決まる

### 書式

```
extended-join
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継しない（終端する）
- サーバー発（上流 → BOT → 下流）: 生成する

### 根拠・理由

CAP 交渉は接続ごとに登録を中断させて完結する仕組みであり、能力の一覧と有効状態は接続単位です。

### 変換の内容

交渉自体は中継しない。両接続で別々に CAP LS・REQ・ACK・NAK・END を行う。下流で有効化できる能力は、上流で有効化し BOT が鏡映しできるものに限るのが運用上の目安です。

### 関連項目

- IRC リファレンス: CAP: extended-join（CAP 能力）
- extended-join Extension（IRCv3 拡張仕様）
- CAP コマンド（コマンド）
- Capability Negotiation（能力交渉の概念）（基盤・書式・接続登録）

---

## CAP: invite-notify
<!-- slug: cap-invite-notify -->
**分類:** BOT 運用 / CAP 能力
**区別:** 仕様から決まる

### 書式

```
invite-notify
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継しない（終端する）
- サーバー発（上流 → BOT → 下流）: 生成する

### 根拠・理由

CAP 交渉は接続ごとに登録を中断させて完結する仕組みであり、能力の一覧と有効状態は接続単位です。

### 変換の内容

交渉自体は中継しない。両接続で別々に CAP LS・REQ・ACK・NAK・END を行う。下流で有効化できる能力は、上流で有効化し BOT が鏡映しできるものに限るのが運用上の目安です。

### 関連項目

- IRC リファレンス: CAP: invite-notify（CAP 能力）
- invite-notify Extension（IRCv3 拡張仕様）
- CAP コマンド（コマンド）
- Capability Negotiation（能力交渉の概念）（基盤・書式・接続登録）

---

## CAP: labeled-response
<!-- slug: cap-labeled-response -->
**分類:** BOT 運用 / CAP 能力
**区別:** 仕様から決まる

### 書式

```
labeled-response
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継しない（終端する）
- サーバー発（上流 → BOT → 下流）: 生成する

### 根拠・理由

CAP 交渉は接続ごとに登録を中断させて完結する仕組みであり、能力の一覧と有効状態は接続単位です。

### 変換の内容

交渉自体は中継しない。両接続で別々に CAP LS・REQ・ACK・NAK・END を行う。下流で有効化できる能力は、上流で有効化し BOT が鏡映しできるものに限るのが運用上の目安です。

### 関連項目

- IRC リファレンス: CAP: labeled-response（CAP 能力）
- Labeled Responses（IRCv3 拡張仕様）
- CAP コマンド（コマンド）
- Capability Negotiation（能力交渉の概念）（基盤・書式・接続登録）

---

## CAP: message-tags
<!-- slug: cap-message-tags -->
**分類:** BOT 運用 / CAP 能力
**区別:** 仕様から決まる

### 書式

```
message-tags
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継しない（終端する）
- サーバー発（上流 → BOT → 下流）: 生成する

### 根拠・理由

CAP 交渉は接続ごとに登録を中断させて完結する仕組みであり、能力の一覧と有効状態は接続単位です。

### 変換の内容

交渉自体は中継しない。両接続で別々に CAP LS・REQ・ACK・NAK・END を行う。下流で有効化できる能力は、上流で有効化し BOT が鏡映しできるものに限るのが運用上の目安です。

### 関連項目

- IRC リファレンス: CAP: message-tags（CAP 能力）
- Message Tags（IRCv3 拡張仕様）
- CAP コマンド（コマンド）
- Capability Negotiation（能力交渉の概念）（基盤・書式・接続登録）

---

## CAP: multi-prefix
<!-- slug: cap-multi-prefix -->
**分類:** BOT 運用 / CAP 能力
**区別:** 仕様から決まる

### 書式

```
multi-prefix
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継しない（終端する）
- サーバー発（上流 → BOT → 下流）: 生成する

### 根拠・理由

CAP 交渉は接続ごとに登録を中断させて完結する仕組みであり、能力の一覧と有効状態は接続単位です。

### 変換の内容

交渉自体は中継しない。両接続で別々に CAP LS・REQ・ACK・NAK・END を行う。下流で有効化できる能力は、上流で有効化し BOT が鏡映しできるものに限るのが運用上の目安です。

### 関連項目

- IRC リファレンス: CAP: multi-prefix（CAP 能力）
- multi-prefix Extension（IRCv3 拡張仕様）
- CAP コマンド（コマンド）
- Capability Negotiation（能力交渉の概念）（基盤・書式・接続登録）

---

## CAP: sasl
<!-- slug: cap-sasl -->
**分類:** BOT 運用 / CAP 能力
**区別:** 仕様から決まる

### 書式

```
sasl
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継しない（終端する）
- サーバー発（上流 → BOT → 下流）: 生成する

### 根拠・理由

CAP 交渉は接続ごとに登録を中断させて完結する仕組みであり、能力の一覧と有効状態は接続単位です。

### 変換の内容

交渉自体は中継しない。両接続で別々に CAP LS・REQ・ACK・NAK・END を行う。下流で有効化できる能力は、上流で有効化し BOT が鏡映しできるものに限るのが運用上の目安です。

### 関連項目

- IRC リファレンス: CAP: sasl（CAP 能力）
- IRCv3.1 SASL Authentication（IRCv3 拡張仕様）
- CAP コマンド（コマンド）
- Capability Negotiation（能力交渉の概念）（基盤・書式・接続登録）

---

## CAP: server-time
<!-- slug: cap-server-time -->
**分類:** BOT 運用 / CAP 能力
**区別:** 仕様から決まる

### 書式

```
server-time
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継しない（終端する）
- サーバー発（上流 → BOT → 下流）: 生成する

### 根拠・理由

CAP 交渉は接続ごとに登録を中断させて完結する仕組みであり、能力の一覧と有効状態は接続単位です。

### 変換の内容

交渉自体は中継しない。両接続で別々に CAP LS・REQ・ACK・NAK・END を行う。下流で有効化できる能力は、上流で有効化し BOT が鏡映しできるものに限るのが運用上の目安です。

### 関連項目

- IRC リファレンス: CAP: server-time（CAP 能力）
- server-time Extension（IRCv3 拡張仕様）
- CAP コマンド（コマンド）
- Capability Negotiation（能力交渉の概念）（基盤・書式・接続登録）

---

## CAP: setname
<!-- slug: cap-setname -->
**分類:** BOT 運用 / CAP 能力
**区別:** 仕様から決まる

### 書式

```
setname
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継しない（終端する）
- サーバー発（上流 → BOT → 下流）: 生成する

### 根拠・理由

CAP 交渉は接続ごとに登録を中断させて完結する仕組みであり、能力の一覧と有効状態は接続単位です。

### 変換の内容

交渉自体は中継しない。両接続で別々に CAP LS・REQ・ACK・NAK・END を行う。下流で有効化できる能力は、上流で有効化し BOT が鏡映しできるものに限るのが運用上の目安です。

### 関連項目

- IRC リファレンス: CAP: setname（CAP 能力）
- setname Extension（IRCv3 拡張仕様）
- CAP コマンド（コマンド）
- Capability Negotiation（能力交渉の概念）（基盤・書式・接続登録）

---

## CAP: standard-replies
<!-- slug: cap-standard-replies -->
**分類:** BOT 運用 / CAP 能力
**区別:** 仕様から決まる

### 書式

```
standard-replies
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継しない（終端する）
- サーバー発（上流 → BOT → 下流）: 生成する

### 根拠・理由

CAP 交渉は接続ごとに登録を中断させて完結する仕組みであり、能力の一覧と有効状態は接続単位です。

### 変換の内容

交渉自体は中継しない。両接続で別々に CAP LS・REQ・ACK・NAK・END を行う。下流で有効化できる能力は、上流で有効化し BOT が鏡映しできるものに限るのが運用上の目安です。

### 関連項目

- IRC リファレンス: CAP: standard-replies（CAP 能力）
- Standard Replies（IRCv3 拡張仕様）
- CAP コマンド（コマンド）
- Capability Negotiation（能力交渉の概念）（基盤・書式・接続登録）

---

## CAP: sts
<!-- slug: cap-sts -->
**分類:** BOT 運用 / CAP 能力
**区別:** 仕様から決まる

### 書式

```
sts
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継しない（終端する）
- サーバー発（上流 → BOT → 下流）: 生成する

### 根拠・理由

CAP 交渉は接続ごとに登録を中断させて完結する仕組みであり、能力の一覧と有効状態は接続単位です。

### 変換の内容

交渉自体は中継しない。両接続で別々に CAP LS・REQ・ACK・NAK・END を行う。下流で有効化できる能力は、上流で有効化し BOT が鏡映しできるものに限るのが運用上の目安です。

### 関連項目

- IRC リファレンス: CAP: sts（CAP 能力）
- Strict Transport Security（IRCv3 拡張仕様）
- CAP コマンド（コマンド）
- Capability Negotiation（能力交渉の概念）（基盤・書式・接続登録）

---

## CAP: userhost-in-names
<!-- slug: cap-userhost-in-names -->
**分類:** BOT 運用 / CAP 能力
**区別:** 仕様から決まる

### 書式

```
userhost-in-names
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継しない（終端する）
- サーバー発（上流 → BOT → 下流）: 生成する

### 根拠・理由

CAP 交渉は接続ごとに登録を中断させて完結する仕組みであり、能力の一覧と有効状態は接続単位です。

### 変換の内容

交渉自体は中継しない。両接続で別々に CAP LS・REQ・ACK・NAK・END を行う。下流で有効化できる能力は、上流で有効化し BOT が鏡映しできるものに限るのが運用上の目安です。

### 関連項目

- IRC リファレンス: CAP: userhost-in-names（CAP 能力）
- userhost-in-names Extension（IRCv3 拡張仕様）
- CAP コマンド（コマンド）
- Capability Negotiation（能力交渉の概念）（基盤・書式・接続登録）

---

## CAP: whox
<!-- slug: cap-whox -->
**分類:** BOT 運用 / CAP 能力
**区別:** 仕様から決まる

### 書式

```
whox
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継しない（終端する）
- サーバー発（上流 → BOT → 下流）: 生成する

### 根拠・理由

CAP 交渉は接続ごとに登録を中断させて完結する仕組みであり、能力の一覧と有効状態は接続単位です。

### 変換の内容

交渉自体は中継しない。両接続で別々に CAP LS・REQ・ACK・NAK・END を行う。下流で有効化できる能力は、上流で有効化し BOT が鏡映しできるものに限るのが運用上の目安です。

### 関連項目

- IRC リファレンス: CAP: whox（CAP 能力）
- WHOX（IRCv3 拡張仕様）
- CAP コマンド（コマンド）
- Capability Negotiation（能力交渉の概念）（基盤・書式・接続登録）

---

## CAP: no-implicit-names
<!-- slug: cap-no-implicit-names -->
**分類:** BOT 運用 / CAP 能力
**区別:** 仕様から決まる

### 書式

```
no-implicit-names
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継しない（終端する）
- サーバー発（上流 → BOT → 下流）: 生成する

### 根拠・理由

CAP 交渉は接続ごとに登録を中断させて完結する仕組みであり、能力の一覧と有効状態は接続単位です。

### 変換の内容

交渉自体は中継しない。両接続で別々に CAP LS・REQ・ACK・NAK・END を行う。下流で有効化できる能力は、上流で有効化し BOT が鏡映しできるものに限るのが運用上の目安です。

### 関連項目

- IRC リファレンス: CAP: no-implicit-names（CAP 能力）
- no-implicit-names Extension（IRCv3 拡張仕様）
- CAP コマンド（コマンド）
- Capability Negotiation（能力交渉の概念）（基盤・書式・接続登録）

---

## CAP: extended-monitor
<!-- slug: cap-extended-monitor -->
**分類:** BOT 運用 / CAP 能力
**区別:** 仕様から決まる

### 書式

```
extended-monitor
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継しない（終端する）
- サーバー発（上流 → BOT → 下流）: 生成する

### 根拠・理由

CAP 交渉は接続ごとに登録を中断させて完結する仕組みであり、能力の一覧と有効状態は接続単位です。

### 変換の内容

交渉自体は中継しない。両接続で別々に CAP LS・REQ・ACK・NAK・END を行う。下流で有効化できる能力は、上流で有効化し BOT が鏡映しできるものに限るのが運用上の目安です。

### 関連項目

- IRC リファレンス: CAP: extended-monitor（CAP 能力）
- extended-monitor Extension（IRCv3 拡張仕様）
- CAP コマンド（コマンド）
- Capability Negotiation（能力交渉の概念）（基盤・書式・接続登録）

---

## CAP: cap-notify
<!-- slug: cap-cap-notify -->
**分類:** BOT 運用 / CAP 能力
**区別:** 仕様から決まる

### 書式

```
cap-notify
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継しない（終端する）
- サーバー発（上流 → BOT → 下流）: 生成する

### 根拠・理由

CAP 交渉は接続ごとに登録を中断させて完結する仕組みであり、能力の一覧と有効状態は接続単位です。

### 変換の内容

交渉自体は中継しない。両接続で別々に CAP LS・REQ・ACK・NAK・END を行う。下流で有効化できる能力は、上流で有効化し BOT が鏡映しできるものに限るのが運用上の目安です。

### 関連項目

- IRC リファレンス: CAP: cap-notify（CAP 能力）
- Client Capability Negotiation（IRCv3 拡張仕様）
- CAP コマンド（コマンド）
- Capability Negotiation（能力交渉の概念）（基盤・書式・接続登録）

---

## CAP: tls
<!-- slug: cap-tls -->
**分類:** BOT 運用 / CAP 能力
**区別:** 仕様から決まる

### 書式

```
tls
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継しない（終端する）
- サーバー発（上流 → BOT → 下流）: 生成する

### 根拠・理由

CAP 交渉は接続ごとに登録を中断させて完結する仕組みであり、能力の一覧と有効状態は接続単位です。

### 変換の内容

交渉自体は中継しない。両接続で別々に CAP LS・REQ・ACK・NAK・END を行う。下流で有効化できる能力は、上流で有効化し BOT が鏡映しできるものに限るのが運用上の目安です。

### 関連項目

- IRC リファレンス: CAP: tls（CAP 能力）
- tls Extension（IRCv3 拡張仕様）
- CAP コマンド（コマンド）
- Capability Negotiation（能力交渉の概念）（基盤・書式・接続登録）

---

## CAP: draft/pre-away
<!-- slug: cap-draft-pre-away -->
**分類:** BOT 運用 / CAP 能力
**区別:** 仕様から決まる

### 書式

```
draft/pre-away
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継しない（終端する）
- サーバー発（上流 → BOT → 下流）: 生成する

### 根拠・理由

CAP 交渉は接続ごとに登録を中断させて完結する仕組みであり、能力の一覧と有効状態は接続単位です。

### 変換の内容

交渉自体は中継しない。両接続で別々に CAP LS・REQ・ACK・NAK・END を行う。下流で有効化できる能力は、上流で有効化し BOT が鏡映しできるものに限るのが運用上の目安です。

### 関連項目

- IRC リファレンス: CAP: draft/pre-away（CAP 能力）
- pre-away Extension（IRCv3 拡張仕様）
- CAP コマンド（コマンド）
- Capability Negotiation（能力交渉の概念）（基盤・書式・接続登録）

---

## CAP: draft/account-registration
<!-- slug: cap-draft-account-registration -->
**分類:** BOT 運用 / CAP 能力
**区別:** 仕様から決まる

### 書式

```
draft/account-registration
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継しない（終端する）
- サーバー発（上流 → BOT → 下流）: 生成する

### 根拠・理由

CAP 交渉は接続ごとに登録を中断させて完結する仕組みであり、能力の一覧と有効状態は接続単位です。

### 変換の内容

交渉自体は中継しない。両接続で別々に CAP LS・REQ・ACK・NAK・END を行う。下流で有効化できる能力は、上流で有効化し BOT が鏡映しできるものに限るのが運用上の目安です。

### 関連項目

- IRC リファレンス: CAP: draft/account-registration（CAP 能力）
- account-registration Extension（IRCv3 拡張仕様）
- CAP コマンド（コマンド）
- Capability Negotiation（能力交渉の概念）（基盤・書式・接続登録）

---

## CAP: draft/channel-rename
<!-- slug: cap-draft-channel-rename -->
**分類:** BOT 運用 / CAP 能力
**区別:** 仕様から決まる

### 書式

```
draft/channel-rename
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継しない（終端する）
- サーバー発（上流 → BOT → 下流）: 生成する

### 根拠・理由

CAP 交渉は接続ごとに登録を中断させて完結する仕組みであり、能力の一覧と有効状態は接続単位です。

### 変換の内容

交渉自体は中継しない。両接続で別々に CAP LS・REQ・ACK・NAK・END を行う。下流で有効化できる能力は、上流で有効化し BOT が鏡映しできるものに限るのが運用上の目安です。

### 関連項目

- IRC リファレンス: CAP: draft/channel-rename（CAP 能力）
- Channel Renaming（IRCv3 拡張仕様）
- CAP コマンド（コマンド）
- Capability Negotiation（能力交渉の概念）（基盤・書式・接続登録）

---

## CAP: draft/chathistory
<!-- slug: cap-draft-chathistory -->
**分類:** BOT 運用 / CAP 能力
**区別:** 仕様から決まる

### 書式

```
draft/chathistory
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継しない（終端する）
- サーバー発（上流 → BOT → 下流）: 生成する

### 根拠・理由

CAP 交渉は接続ごとに登録を中断させて完結する仕組みであり、能力の一覧と有効状態は接続単位です。

### 変換の内容

交渉自体は中継しない。両接続で別々に CAP LS・REQ・ACK・NAK・END を行う。下流で有効化できる能力は、上流で有効化し BOT が鏡映しできるものに限るのが運用上の目安です。

### 関連項目

- IRC リファレンス: CAP: draft/chathistory（CAP 能力）
- chathistory Extension（IRCv3 拡張仕様）
- CAP コマンド（コマンド）
- Capability Negotiation（能力交渉の概念）（基盤・書式・接続登録）

---

## CAP: draft/extended-isupport
<!-- slug: cap-draft-extended-isupport -->
**分類:** BOT 運用 / CAP 能力
**区別:** 仕様から決まる

### 書式

```
draft/extended-isupport
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継しない（終端する）
- サーバー発（上流 → BOT → 下流）: 生成する

### 根拠・理由

CAP 交渉は接続ごとに登録を中断させて完結する仕組みであり、能力の一覧と有効状態は接続単位です。

### 変換の内容

交渉自体は中継しない。両接続で別々に CAP LS・REQ・ACK・NAK・END を行う。下流で有効化できる能力は、上流で有効化し BOT が鏡映しできるものに限るのが運用上の目安です。

### 関連項目

- IRC リファレンス: CAP: draft/extended-isupport（CAP 能力）
- extended-isupport Extension（IRCv3 拡張仕様）
- CAP コマンド（コマンド）
- Capability Negotiation（能力交渉の概念）（基盤・書式・接続登録）

---

## CAP: draft/message-redaction
<!-- slug: cap-draft-message-redaction -->
**分類:** BOT 運用 / CAP 能力
**区別:** 仕様から決まる

### 書式

```
draft/message-redaction
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継しない（終端する）
- サーバー発（上流 → BOT → 下流）: 生成する

### 根拠・理由

CAP 交渉は接続ごとに登録を中断させて完結する仕組みであり、能力の一覧と有効状態は接続単位です。

### 変換の内容

交渉自体は中継しない。両接続で別々に CAP LS・REQ・ACK・NAK・END を行う。下流で有効化できる能力は、上流で有効化し BOT が鏡映しできるものに限るのが運用上の目安です。

### 関連項目

- IRC リファレンス: CAP: draft/message-redaction（CAP 能力）
- Message redaction（IRCv3 拡張仕様）
- CAP コマンド（コマンド）
- Capability Negotiation（能力交渉の概念）（基盤・書式・接続登録）

---

## CAP: draft/metadata-2
<!-- slug: cap-draft-metadata-2 -->
**分類:** BOT 運用 / CAP 能力
**区別:** 仕様から決まる

### 書式

```
draft/metadata-2
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継しない（終端する）
- サーバー発（上流 → BOT → 下流）: 生成する

### 根拠・理由

CAP 交渉は接続ごとに登録を中断させて完結する仕組みであり、能力の一覧と有効状態は接続単位です。

### 変換の内容

交渉自体は中継しない。両接続で別々に CAP LS・REQ・ACK・NAK・END を行う。下流で有効化できる能力は、上流で有効化し BOT が鏡映しできるものに限るのが運用上の目安です。

### 関連項目

- IRC リファレンス: CAP: draft/metadata-2（CAP 能力）
- Metadata（IRCv3 拡張仕様）
- CAP コマンド（コマンド）
- Capability Negotiation（能力交渉の概念）（基盤・書式・接続登録）

---

## CAP: draft/multiline
<!-- slug: cap-draft-multiline -->
**分類:** BOT 運用 / CAP 能力
**区別:** 仕様から決まる

### 書式

```
draft/multiline
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継しない（終端する）
- サーバー発（上流 → BOT → 下流）: 生成する

### 根拠・理由

CAP 交渉は接続ごとに登録を中断させて完結する仕組みであり、能力の一覧と有効状態は接続単位です。

### 変換の内容

交渉自体は中継しない。両接続で別々に CAP LS・REQ・ACK・NAK・END を行う。下流で有効化できる能力は、上流で有効化し BOT が鏡映しできるものに限るのが運用上の目安です。

### 関連項目

- IRC リファレンス: CAP: draft/multiline（CAP 能力）
- Multiline Messages（IRCv3 拡張仕様）
- CAP コマンド（コマンド）
- Capability Negotiation（能力交渉の概念）（基盤・書式・接続登録）

---

## CAP: draft/oper-tag
<!-- slug: cap-draft-oper-tag -->
**分類:** BOT 運用 / CAP 能力
**区別:** 仕様から決まる

### 書式

```
draft/oper-tag
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継しない（終端する）
- サーバー発（上流 → BOT → 下流）: 生成する

### 根拠・理由

CAP 交渉は接続ごとに登録を中断させて完結する仕組みであり、能力の一覧と有効状態は接続単位です。

### 変換の内容

交渉自体は中継しない。両接続で別々に CAP LS・REQ・ACK・NAK・END を行う。下流で有効化できる能力は、上流で有効化し BOT が鏡映しできるものに限るのが運用上の目安です。

### 関連項目

- IRC リファレンス: CAP: draft/oper-tag（CAP 能力）
- oper-tag Extension（IRCv3 拡張仕様）
- CAP コマンド（コマンド）
- Capability Negotiation（能力交渉の概念）（基盤・書式・接続登録）

---

## CAP: draft/read-marker
<!-- slug: cap-draft-read-marker -->
**分類:** BOT 運用 / CAP 能力
**区別:** 仕様から決まる

### 書式

```
draft/read-marker
```

### 判断

- クライアント発（下流 → BOT → 上流）: 中継しない（終端する）
- サーバー発（上流 → BOT → 下流）: 生成する

### 根拠・理由

CAP 交渉は接続ごとに登録を中断させて完結する仕組みであり、能力の一覧と有効状態は接続単位です。

### 変換の内容

交渉自体は中継しない。両接続で別々に CAP LS・REQ・ACK・NAK・END を行う。下流で有効化できる能力は、上流で有効化し BOT が鏡映しできるものに限るのが運用上の目安です。

### 関連項目

- IRC リファレンス: CAP: draft/read-marker（CAP 能力）
- Read marker（IRCv3 拡張仕様）
- CAP コマンド（コマンド）
- Capability Negotiation（能力交渉の概念）（基盤・書式・接続登録）

---
