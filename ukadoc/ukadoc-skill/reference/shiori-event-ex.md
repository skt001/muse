# SHIORI Event（外部）

出典: UKADOC project「UKADOC」 https://ukatech.shillest.net/ukadoc-spec/ (各ページの Markdown 原稿)。ライセンスは CC BY 4.0 https://creativecommons.org/licenses/by/4.0/deed.ja です。原著作者は UKADOC project です。

原稿範囲: `list/shiori-event-ex/`（179 項目）。項目は原稿の目次順です。各項目の末尾に原稿パスを示すコメントがあります。

## 補足

<!-- source: list/shiori-event-ex/note-1.md -->
**分類:** SHIORI Event（外部）

### 書式

`補足`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

以下には、ベースウェア外部のアプリケーションがSSTPによって発信するものや、ゴーストやプラグインが他のゴーストに対して発行するものなど、*発行者が外部にあるイベント*および、それらのイベントの*受信者が返却するイベント*が含まれます。

そうしたイベントの発行者に対してこのページは非公式なドキュメントに過ぎず、記載後のそれぞれの更新などで、情報が不正確になっている場合があります。詳しくはそれぞれ公式の説明をあたるようにしてください。

未記載のイベントをご存知の方は是非[ご報告ください](http://ssp.shillest.net/bts/?project=misc&action=top)。記載させていただきます。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event-ex/index.md

---

## 補足

<!-- source: list/shiori-event-ex/note-2.md -->
**分類:** SHIORI Event（外部）

### 書式

`補足`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

*\[NOTIFY\]*の表示があるイベントは、必ずNOTIFYコマンドで通知されます。<br />
NOTIFYコマンドで通知されたイベントにスクリプトを返却しても一切無視されます。

特に表示がないイベントは、状況によってNOTIFY、GETのいずれでも通知される可能性があります。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event-ex/index.md

---

## 関連するさくらスクリプト

<!-- source: list/shiori-event-ex/related-sakura-script.md -->
**分類:** SHIORI Event（外部）

### 書式

`関連するさくらスクリプト`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

- [`\![raiseother]`](../sakura-script/event/bang-raiseother-r0-r1-r2.md)
- [`\![notifyother]`](../sakura-script/event/bang-notifyother-r0-r1-r2.md)
- [`\![timerraiseother]`](../sakura-script/event/bang-timerraiseother-r0-r1-r2.md)
- [`\![raiseplugin]`](../sakura-script/event/bang-raiseplugin-ID-r0-r1-r2.md)
- [`\![notifyplugin]`](../sakura-script/event/bang-notifyplugin-ID-r0-r1-r2.md)

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/sakura-script/event/bang-raiseother-r0-r1-r2.md](list/sakura-script/event/bang-raiseother-r0-r1-r2.md)
- [list/sakura-script/event/bang-notifyother-r0-r1-r2.md](list/sakura-script/event/bang-notifyother-r0-r1-r2.md)
- [list/sakura-script/event/bang-timerraiseother-r0-r1-r2.md](list/sakura-script/event/bang-timerraiseother-r0-r1-r2.md)
- [list/sakura-script/event/bang-raiseplugin-ID-r0-r1-r2.md](list/sakura-script/event/bang-raiseplugin-ID-r0-r1-r2.md)
- [list/sakura-script/event/bang-notifyplugin-ID-r0-r1-r2.md](list/sakura-script/event/bang-notifyplugin-ID-r0-r1-r2.md)

- 目次: list/shiori-event-ex/index.md

---

## OnRequestValues

<!-- source: list/shiori-event-ex/ghost-common/OnRequestValues.md -->
**カテゴリ:** ゴースト間汎用イベント

**分類:** SHIORI Event（外部）

**対応:** SSP

### 書式

`OnRequestValues`

### 引数・Reference

- **Reference0**: 送信したゴースト名。
- **Reference1**: 要求する変数名(key)。Reference2以降も同様に要求する変数がある限り続く。

### 説明

他ゴーストが任意に送信した際に発生。<br />
このイベントが送られた時、\\\[raiseother\]でOnGetValuesイベントを送信する必要がある。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event-ex/ghost-common/index.md

---

## OnGetValues

<!-- source: list/shiori-event-ex/ghost-common/OnGetValues.md -->
**カテゴリ:** ゴースト間汎用イベント

**分類:** SHIORI Event（外部）

**対応:** SSP

### 書式

`OnGetValues`

### 引数・Reference

- **Reference0**: 送信するゴースト名。
- **Reference1**: key=value(keyはOnRequestValuesで受け取った変数名、valueはその値)。Reference2以降も同様に要求された変数がある限り続く。存在しない変数は返さない。OnRequestValuesで送られた順序に依存しない。

### 説明

OnRequestValuesを受けた際に返すべきイベント。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event-ex/ghost-common/index.md

---

## 補足

<!-- source: list/shiori-event-ex/ghost-common/note-1.md -->
**分類:** SHIORI Event（外部）

### 書式

`補足`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

## 要求されるプロパティ名一覧

- キャラクター名
- 世代
- 年齢層
- 性別
- 種族
- 種族タイプ
- 行動タイプ
- プロフィール
- カード画像パス
- LIFE
- STR
- DEX
- AGL
- MIN
- INT
- SEN
- NOB

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event-ex/ghost-common/index.md

---

## OnTalkRequest

<!-- source: list/shiori-event-ex/ghost-nurupo-interface/OnTalkRequest.md -->
**カテゴリ:** ゴースト「ぬるぽ いんたーはい」

**分類:** SHIORI Event（外部）

### 書式

`OnTalkRequest`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

ぬるぽ　いんたーはいからトークを求められた際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event-ex/ghost-nurupo-interface/index.md

---

## OnHandActivate

<!-- source: list/shiori-event-ex/ghost-the-hand/OnHandActivate.md -->
**カテゴリ:** ゴースト「The Hand」

**分類:** SHIORI Event（外部）

### 書式

`OnHandActivate`

### 引数・Reference

- **Reference0**: 通常触り開始：NormalStart<br /> 通常触り終了：NormalEnd<br /> 必殺技開始：SuperStart<br /> 必殺技途中：SuperContinue<br /> 必殺技終了：SuperEnd<br /> 必殺技途中でホーミング発動：SuperHoming
- **Reference1**: 当たり判定名。<br /> 停止された場合はescaped。<br /> 必殺技の場合は1～4。
- **Reference2**: 相手に起きるイベント。<br /> 通常時：(OnMouseMove|OnMouseDoubleClick|OnMouseWheel)<br /> 必殺技中：触った回数<br /> 必殺技終了時：(MAX触り回数|escaped|nocollision|attacked|deleted)
- **Reference3**: 触りに行く際のスクリプト。<br /> 必殺技中は当たり判定名。
- **Reference4**: シェル番号。

### 説明

The Handが他ゴーストを触りに行くまたは触り終わった際に発生。<br />
触っている間、Sender:The Handでゴーストに(OnMouseMove|OnMouseDoubleClick|OnMouseWheel)イベントを送る。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event-ex/ghost-the-hand/index.md

---

## OnJitenBattle

<!-- source: list/shiori-event-ex/ghost-ghost-jiten/OnJitenBattle.md -->
**カテゴリ:** ゴースト「ごーすとじてん」

**分類:** SHIORI Event（外部）

### 書式

`OnJitenBattle`

### 引数・Reference

- **Reference0**: 送信したゴーストの`\0`名。
- **Reference1**: 攻撃側キャラクタ名。
- **Reference2**: 防御側キャラクタ名。
- **Reference3**: 戦闘結果。<br /> 開始時：模擬戦闘開始<br /> 行動時：(物理攻撃成功|物理攻撃失敗|物理攻撃回避|物理攻撃ミス|精神攻撃成功|精神攻撃失敗|精神攻撃回避|精神攻撃ミス)
- **Reference4**: ダメージ。
- **Reference5**: 攻撃側キャラクタLIFE。
- **Reference6**: 防御側キャラクタLIFE。
- **Reference7**: Normal

### 説明

ゴーストが行う模擬戦の毎ターン発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event-ex/ghost-ghost-jiten/index.md

---

## OnJitenTagBattle

<!-- source: list/shiori-event-ex/ghost-ghost-jiten/OnJitenTagBattle.md -->
**カテゴリ:** ゴースト「ごーすとじてん」

**分類:** SHIORI Event（外部）

### 書式

`OnJitenTagBattle`

### 引数・Reference

- **Reference0**: 送信したゴーストの`\0`名。
- **Reference1**: 攻撃側キャラクタ名。
- **Reference2**: 防御側キャラクタ名。
- **Reference3**: 戦闘結果。<br /> 開始時：模擬戦闘開始<br /> 行動時：(物理攻撃成功|物理攻撃失敗|物理攻撃回避|物理攻撃ミス|精神攻撃成功|精神攻撃失敗|精神攻撃回避|精神攻撃ミス)
- **Reference4**: ダメージ。
- **Reference5**: 攻撃側キャラクタLIFE。
- **Reference6**: 防御側キャラクタLIFE。
- **Reference7**: Tag

### 説明

ゴーストが行う模擬戦の毎ターン発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event-ex/ghost-ghost-jiten/index.md

---

## OnMglBattle

<!-- source: list/shiori-event-ex/ghost-magilutorie/OnMglBattle.md -->
**カテゴリ:** ゴースト「マギルトリエ」

**分類:** SHIORI Event（外部）

### 書式

`OnMglBattle`

### 引数・Reference

- **Reference0**: バージョン情報。
- **Reference2**: 送信元ゴースト。
- **Reference3**: Mglイベント名。
- **Reference\**: *: Mglイベントに対する内容。

### 説明

マギルトリエが行うバーチャルバトルの結果ごとに発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event-ex/ghost-magilutorie/index.md

---

## Send60stair_Call

<!-- source: list/shiori-event-ex/ghost-curry-family/Send60stair_Call.md -->
**カテゴリ:** ゴースト「カレー家族／沙紀と右近」

**分類:** SHIORI Event（外部）

### 書式

`Send60stair_Call`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

カレー家族／沙紀と右近が同時起動しているゴーストをゲームに誘う際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event-ex/ghost-curry-family/index.md

---

## Send60stair_Start

<!-- source: list/shiori-event-ex/ghost-curry-family/Send60stair_Start.md -->
**カテゴリ:** ゴースト「カレー家族／沙紀と右近」

**分類:** SHIORI Event（外部）

**対応:** SSP

### 書式

`Send60stair_Start`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

カレー家族／沙紀と右近がゲームを開始する際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event-ex/ghost-curry-family/index.md

---

## Send60stair_YourTurnStart

<!-- source: list/shiori-event-ex/ghost-curry-family/Send60stair_YourTurnStart.md -->
**カテゴリ:** ゴースト「カレー家族／沙紀と右近」

**分類:** SHIORI Event（外部）

### 書式

`Send60stair_YourTurnStart`

### 引数・Reference

- **Reference0**: 現在位置。
- **Reference1**: マーキング位置。

### 説明

カレー家族／沙紀と右近が行うゲーム中に自ゴーストの順番が来た際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event-ex/ghost-curry-family/index.md

---

## Send60stair_Marking

<!-- source: list/shiori-event-ex/ghost-curry-family/Send60stair_Marking.md -->
**カテゴリ:** ゴースト「カレー家族／沙紀と右近」

**分類:** SHIORI Event（外部）

### 書式

`Send60stair_Marking`

### 引数・Reference

- **Reference0**: マーキング位置。

### 説明

カレー家族／沙紀と右近が行うゲーム中にマーキングした際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event-ex/ghost-curry-family/index.md

---

## Send60stair_DiceRoll

<!-- source: list/shiori-event-ex/ghost-curry-family/Send60stair_DiceRoll.md -->
**カテゴリ:** ゴースト「カレー家族／沙紀と右近」

**分類:** SHIORI Event（外部）

### 書式

`Send60stair_DiceRoll`

### 引数・Reference

- **Reference0**: 第一サイコロの出目。
- **Reference1**: 第二サイコロの出目。

### 説明

カレー家族／沙紀と右近が行うゲーム中にゴーストがサイコロを振り、ドボンでない際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event-ex/ghost-curry-family/index.md

---

## Send60stair_Dobon

<!-- source: list/shiori-event-ex/ghost-curry-family/Send60stair_Dobon.md -->
**カテゴリ:** ゴースト「カレー家族／沙紀と右近」

**分類:** SHIORI Event（外部）

### 書式

`Send60stair_Dobon`

### 引数・Reference

- **Reference0**: ドボンしたゴースト名。
- **Reference1**: ドボンしたゴーストの現在位置。
- **Reference2**: ドボンしたゴーストのマーキング位置。
- **Reference3**: サイコロの出目。

### 説明

カレー家族／沙紀と右近が行うゲーム中に参加ゴーストのいずれかがドボンした際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event-ex/ghost-curry-family/index.md

---

## Send60stair_YourTurnEnd

<!-- source: list/shiori-event-ex/ghost-curry-family/Send60stair_YourTurnEnd.md -->
**カテゴリ:** ゴースト「カレー家族／沙紀と右近」

**分類:** SHIORI Event（外部）

### 書式

`Send60stair_YourTurnEnd`

### 引数・Reference

- **Reference0**: 現在位置。
- **Reference1**: マーキング位置。

### 説明

カレー家族／沙紀と右近が行うゲーム中に自ゴーストのターンが終了した際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event-ex/ghost-curry-family/index.md

---

## Send60stair_Goal

<!-- source: list/shiori-event-ex/ghost-curry-family/Send60stair_Goal.md -->
**カテゴリ:** ゴースト「カレー家族／沙紀と右近」

**分類:** SHIORI Event（外部）

### 書式

`Send60stair_Goal`

### 引数・Reference

- **Reference0**: 優勝したゴースト名。
- **Reference1**: 順位。

### 説明

カレー家族／沙紀と右近が行うゲーム中にいずれかのゴーストがゴールした際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event-ex/ghost-curry-family/index.md

---

## Send60stair_GameEnd

<!-- source: list/shiori-event-ex/ghost-curry-family/Send60stair_GameEnd.md -->
**カテゴリ:** ゴースト「カレー家族／沙紀と右近」

**分類:** SHIORI Event（外部）

### 書式

`Send60stair_GameEnd`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

カレー家族／沙紀と右近が行うゲーム終了時、順位を表示した後に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event-ex/ghost-curry-family/index.md

---

## Send60stair_GetStatus

<!-- source: list/shiori-event-ex/ghost-curry-family/Send60stair_GetStatus.md -->
**カテゴリ:** ゴースト「カレー家族／沙紀と右近」

**分類:** SHIORI Event（外部）

### 書式

`Send60stair_GetStatus`

### 引数・Reference

- **Reference0**: 送信するゴーストの`\0`名。
- **Reference1**: 大胆さ。(0～60)

### 説明

\\\[raiseother\]で沙紀に送信するべきイベント。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event-ex/ghost-curry-family/index.md

---

## OnKanadeTeaPartyInfomationRequest

<!-- source: list/shiori-event-ex/ghost-kanaderu-nichijo-no-neiro/OnKanadeTeaPartyInfomationRequest.md -->
**カテゴリ:** ゴースト「奏でる日常の音色」

**分類:** SHIORI Event（外部）

### 書式

`OnKanadeTeaPartyInfomationRequest`

### 引数・Reference

- **Reference0**: お茶会バージョン番号。
- **Reference1**: 返信イベントの送信先ゴースト本体側名（「かなで」に固定）。
- **Reference2**: 返信イベント名。

### 説明

お茶会開始前に、奏でる日常の音色から各ゴーストに通知されるイベント。<br />
お茶会に参加するゴーストはこのイベントで直ちに、<br />
`\![raiseother,かなで,返信イベント名,ゴーストの対応するお茶会バージョン番号,ゴーストの本体側名,※お茶会バージョンへの対応情報]`<br />
のさくらスクリプトを実行する必要がある。<br />
イベント内での、このスクリプトの実行以外のトークは非推奨。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event-ex/ghost-kanaderu-nichijo-no-neiro/index.md

---

## 可変名の返信イベント

<!-- source: list/shiori-event-ex/ghost-kanaderu-nichijo-no-neiro/entry.md -->
**カテゴリ:** ゴースト「奏でる日常の音色」

**分類:** SHIORI Event（外部）

### 書式

`可変名の返信イベント`

### 引数・Reference

- **Reference0**: ゴーストの対応するお茶会バージョン番号
- **Reference1**: ゴーストの本体側名
- **Reference2**: [※お茶会バージョンへの対応情報](note-1.md#補足)

### 説明

OnKanadeTeaPartyInfomationRequestを受信したゴーストが、*奏でる日常の音色に対して*raiseotherで*通知する*イベント。<br />
イベント名はOnKanadeTeaPartyInfomationRequestのreference2で通知されている。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event-ex/ghost-kanaderu-nichijo-no-neiro/note-1.md](list/shiori-event-ex/ghost-kanaderu-nichijo-no-neiro/note-1.md)

- 目次: list/shiori-event-ex/ghost-kanaderu-nichijo-no-neiro/index.md

---

## OnKanadeTeaParty

<!-- source: list/shiori-event-ex/ghost-kanaderu-nichijo-no-neiro/OnKanadeTeaParty.md -->
**カテゴリ:** ゴースト「奏でる日常の音色」

**分類:** SHIORI Event（外部）

### 書式

`OnKanadeTeaParty`

### 引数・Reference

- **Reference0**: Reference1以降の組み合わせが実装されたお茶会のバージョン。
- **Reference1**: お飲み物。
- **Reference2**: お菓子
- **Reference\**: *: Reference3以降は拡張情報。

### 説明

お茶会本体イベント。お茶会開始時に通知される。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event-ex/ghost-kanaderu-nichijo-no-neiro/index.md

---

## OnKanadeTeaPartyEnd

<!-- source: list/shiori-event-ex/ghost-kanaderu-nichijo-no-neiro/OnKanadeTeaPartyEnd.md -->
**カテゴリ:** ゴースト「奏でる日常の音色」

**分類:** SHIORI Event（外部）

### 書式

`OnKanadeTeaPartyEnd`

### 引数・Reference

- **Reference0**: 実行されたお茶会のバージョン。

### 説明

お茶会終了イベント。奏でる日常の音色が、お茶会終了トークをした後に通知される。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event-ex/ghost-kanaderu-nichijo-no-neiro/index.md

---

## 補足

<!-- source: list/shiori-event-ex/ghost-kanaderu-nichijo-no-neiro/note-1.md -->
**分類:** SHIORI Event（外部）

### 書式

`補足`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

※お茶会バージョンへの対応情報

- **対応**: 「奏でる日常の音色」のバージョンよりもゴーストのバージョンが高いまたは同じなため、この「奏でる日常の音色」が提供するお茶会イベントに完全に対応しています。
- **非対応**: 「奏でる日常の音色」のバージョンよりもゴーストのバージョンが低いため、ゴーストのバージョンよりも高いバージョンのお茶会イベントは処理することができません。
- **自動対応**: 「奏でる日常の音色」のバージョンよりもゴーストのバージョンが低いですが、ゴーストのバージョンよりも高いバージョンのお茶会イベントについて、単語を当てはめたりなどトークの内容を変化させて自動的に対応することができます。
- **固定対応**: 「奏でる日常の音色」が提供するお茶会の内容によって対応は変化しません。返答イベントのReference0はゴーストの制作者が確認しているお茶会バージョンです。この対応情報を返送したゴーストについては、お茶会の内容選択を考慮しません。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event-ex/ghost-kanaderu-nichijo-no-neiro/index.md

---

## OnPoker

<!-- source: list/shiori-event-ex/ghost-takujo-yuugi/OnPoker.md -->
**カテゴリ:** ゴースト「卓上誘技」

**分類:** SHIORI Event（外部）

### 書式

`OnPoker`

### 引数・Reference

- **Reference0**: プロトコルバージョン(POKER/1.0)
- **Reference1**: サーバーゴースト名
- **Reference2**: サーバーのイベント名
- **Reference3**: hello（参加申請をする。断られることもある。）
- **Reference3**: action（Reference4以降に使用可能なアクションが入っている。）
- **Reference\**: *: 使用可能なアクションはbet,raise,allin,check,call,foldの6つの内のいくつか。<br /> 返答しない場合は自動的にfoldになるので注意。<br /> bet/raiseする場合はレイズ額も送る必要がある。

### 説明

応答が必要なイベント。応答方法はraiseotherかnotifyotherを使う。


## POKER/1.0におけるReference3以降の追加情報

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event-ex/ghost-takujo-yuugi/index.md

---

## OnPokerNotify

<!-- source: list/shiori-event-ex/ghost-takujo-yuugi/OnPokerNotify.md -->
**カテゴリ:** ゴースト「卓上誘技」

**分類:** SHIORI Event（外部）

### 書式

`OnPokerNotify`

### 引数・Reference

- **Reference0**: プロトコルバージョン(POKER/1.0)
- **Reference1**: game_start
- **Reference\**: *: 参加できたゴースト名
- **Reference1**: round_start
- **Reference2**: ブラインドの金額
- **Reference\**: *: ゴースト名(バイト値1)スタック
- **Reference1**: hand
- **Reference2**: 配られたカードの情報
- **Reference3**: 配られたカードの情報<br /> スートは頭文字(S,H,C,D)の4つのいずれか、その後に数字が続く。<br /> 例:<br /> Reference2: S1<br /> Reference3: H12<br /> この形式はFLIPでも一緒。
- **Reference1**: flip
- **Reference2**: 現在のポット
- **Reference\**: *: コミュニティカードの情報<br /> プリフロップならReference3以降は存在しない
- **Reference1**: blind_bet
- **Reference2**: 強制ベットの金額<br /> SBやBBでの強制ベットをしたことが通知される。
- **Reference1**: bet（アクションを行ったプレイヤーとベット周りの情報。）
- **Reference2**: 現在のベット総額
- **Reference3**: 現在のベット額
- **Reference4**: アクションを行ったプレイヤーのゴースト名
- **Reference5**: 行ったアクション
- **Reference1**: show_down（ショーダウン時のカード情報が送られてくる。）
- **Reference\**: *: ゴースト名(バイト値1)1枚目のカード(バイト値1)2枚目のカード
- **Reference1**: round_result（そのラウンドの勝者、および参加者の残りスタックの情報。）
- **Reference2**: 現在のラウンドの勝者がバイト値1区切りで入っている。
- **Reference\**: *: ゴースト名(バイト値1)スタック<br /> 基本的に勝者は1人だが2人以上になるケースもある。<br /> また、スタックが0になったのはここでしか通知しないため注意。
- **Reference1**: game_result
- **Reference2**: ゲームの勝者のゴースト名

### 説明

応答する必要の無いイベント。


## POKER/1.0におけるReference1以降の追加情報

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event-ex/ghost-takujo-yuugi/index.md

---

## OnMopClear

<!-- source: list/shiori-event-ex/ghost-foreigner-march-of-phantasma/OnMopClear.md -->
**カテゴリ:** ゴースト「フォーリナー」サプリメント「march of phantasma」

**分類:** SHIORI Event（外部）

### 書式

`OnMopClear`

### 引数・Reference

- **Reference0**: クリア時のメンバーをバイト値1区切り（固有ユニットのみ）。
- **Reference1**: クリアしたマップ名。

### 説明

マップクリア時に通知。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event-ex/ghost-foreigner-march-of-phantasma/index.md

---

## OnNeedlePoke

<!-- source: list/shiori-event-ex/ghost-needle/OnNeedlePoke.md -->
**カテゴリ:** ゴースト「Needle」

**分類:** SHIORI Event（外部）

### 書式

`OnNeedlePoke`

### 引数・Reference

- **Reference0**: つつかれたスコープのID。メインキャラクターは0、サイドキャラクターは1、追加のキャラクターは2以降。
- **Reference1**: Needleが現在使っているシェルの名前。
- **Reference2**: 現在のドレスアップの一覧。2次元配列で、ドレスアップ同士は0xFDEFで、各ドレスアップのカテゴリ名とパーツ名は0x01で区切る。（例: "Color\[0x01\]Gray\[0xFDEF\]Bow\[0x01\]Pink"）

### 説明

Needleが他のゴーストを（重なることで）「つつく」ときに発生する。Needleが複数のスコープに同時に重なっている場合は、スコープごとに1回ずつイベントが送られる。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event-ex/ghost-needle/index.md

---

## OnNeedlePokeEx

<!-- source: list/shiori-event-ex/ghost-needle/OnNeedlePokeEx.md -->
**カテゴリ:** ゴースト「Needle」

**分類:** SHIORI Event（外部）

### 書式

`OnNeedlePokeEx`

### 引数・Reference

- **Reference0**: つつかれたすべてのスコープのIDをカンマで区切った配列。メインキャラクターは0、サイドキャラクターは1、追加のキャラクターは2以降。
- **Reference1**: Needleが現在使っているシェルの名前。
- **Reference2**: 現在のドレスアップの一覧。2次元配列で、ドレスアップ同士は0xFDEFで、各ドレスアップのカテゴリ名とパーツ名は0x01で区切る。（例: "Color\[0x01\]Gray\[0xFDEF\]Bow\[0x01\]Pink"）

### 説明

Needleが他のゴーストを（重なることで）「つつく」ときに発生する。[OnNeedlePoke](OnNeedlePoke.md)より前に発生する。OnNeedlePokeの複数スコープ版のイベントで、高度な処理に使える。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event-ex/ghost-needle/OnNeedlePoke.md](list/shiori-event-ex/ghost-needle/OnNeedlePoke.md)

- 目次: list/shiori-event-ex/ghost-needle/index.md

---

## OnHydrateStatsNotify

<!-- source: list/shiori-event-ex/ghost-hydrate/OnHydrateStatsNotify.md -->
**カテゴリ:** ゴースト「Hydrate」

**分類:** SHIORI Event（外部）

### 書式

`OnHydrateStatsNotify`

### 引数・Reference

- **Reference0**: Hydrateが現在使っているシェルの名前。
- **Reference1**: 現在のドレスアップの一覧。2次元配列で、ドレスアップ同士は0xFDEFで、各ドレスアップのカテゴリ名とパーツ名は0x01で区切る。（例: "Glass shape\[0x01\]Tall\[0xFDEF\]Drink\[0x01\]Tea"）
- **Reference2**: シェルの現在のX方向の拡大率（パーセント）。
- **Reference3**: シェルの現在のY方向の拡大率（パーセント）。
- **Reference4**: 今日飲んだ回数。
- **Reference5**: 飲んだ回数の合計。
- **Reference6**: 現在の連続記録（連続して飲んだ回数）。
- **Reference7**: これまでの最高の連続記録（連続して飲んだ回数）。
- **Reference8**: 今日取った追加の一口の回数。
- **Reference9**: 追加の一口の合計回数。
- **Reference10**: Hydrateが最小化されているかどうか。最小化されていれば1、そうでなければ0。

### 説明

Hydrateの現在の状態と、ユーザーの水分補給の統計を通知する。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event-ex/ghost-hydrate/index.md

---

## OnBeerShower

<!-- source: list/shiori-event-ex/plugin-beershower/OnBeerShower.md -->
**カテゴリ:** プラグイン「バーチャルビールかけ（BeerShower）」

**分類:** SHIORI Event（外部）

### 書式

`OnBeerShower`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

プラグインが実行された際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event-ex/plugin-beershower/index.md

---

## OnDive

<!-- source: list/shiori-event-ex/plugin-tombori/OnDive.md -->
**カテゴリ:** プラグイン「バーチャル道頓堀（TOMBORI）」

**分類:** SHIORI Event（外部）

### 書式

`OnDive`

### 引数・Reference

- **Reference0**: 飛び込む先（道頓堀）

### 説明

プラグインが実行された際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event-ex/plugin-tombori/index.md

---

## OnHitThunder

<!-- source: list/shiori-event-ex/plugin-hitthunder/OnHitThunder.md -->
**カテゴリ:** プラグイン「実体化（HitThunder）」

**分類:** SHIORI Event（外部）

### 書式

`OnHitThunder`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

プラグインが実行された際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event-ex/plugin-hitthunder/index.md

---

## OnStampInfo

<!-- source: list/shiori-event-ex/plugin-stamp-book/OnStampInfo.md -->
**カテゴリ:** プラグイン「スタンプ帳」

**分類:** SHIORI Event（外部）

### 書式

`OnStampInfo`

### 引数・Reference

- **Reference0**: スタンプ総数。
- **Reference1**: 当該ゴーストのスタンプが存在するか否か。あれば1、なければ0。<br /> 複数ゴースト起動していると信用性が薄くなるので、確実に知りたい場合はOnStampInfoCallによって当イベントを能動的に発生させる事が推奨される。
- **Reference2**: プラグインのパス。
- **Reference3**: 全スタンプ情報。ゴースト名・スタンプ画像ファイル名・スタンプのタイトル・スタンプのコメント・スタンプを押した時刻がバイト値１区切りで、それがスタンプの数だけ各セットバイト値２区切りで入っている。
- **Reference4**: このプラグインが動いていれば1、さもなくば0。

### 説明

スタンプに関する情報を通知するイベント。<br />
ゴースト起動時、プラグインのロード・アンロードおよびOnStampInfoCallを送信した任意のタイミングで発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event-ex/plugin-stamp-book/index.md

---

## OnStampAdd

<!-- source: list/shiori-event-ex/plugin-stamp-book/OnStampAdd.md -->
**カテゴリ:** プラグイン「スタンプ帳」

**分類:** SHIORI Event（外部）

### 書式

`OnStampAdd`

### 引数・Reference

- **Reference0**: スタンプの画像ファイルのパス。
- **Reference1**: スタンプのタイトル。<br /> さくらスクリプトを含まない文字列（除去される）を指定。<br /> 省略可。
- **Reference2**: スタンプのコメント。<br /> さくらスクリプトを含まない文字列（除去される）を指定。<br /> &lt;br\>（&lt;BR\>、＜br＞、＜BR＞）で改行可能。<br /> 省略可。

### 説明

スタンプを押すためにraisepluginでスタンプ帳へ送信するイベント。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event-ex/plugin-stamp-book/index.md

---

## OnStampInfoCall

<!-- source: list/shiori-event-ex/plugin-stamp-book/OnStampInfoCall.md -->
**カテゴリ:** プラグイン「スタンプ帳」

**分類:** SHIORI Event（外部）

### 書式

`OnStampInfoCall`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

OnStampInfoをゴースト側から任意のタイミングで発生させたい場合に、raisepluginでスタンプ帳へ送信するイベント。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event-ex/plugin-stamp-book/index.md

---

## OnPotatoReturn

<!-- source: list/shiori-event-ex/plugin-imo-scope/OnPotatoReturn.md -->
**カテゴリ:** プラグイン「芋スコープ」

**分類:** SHIORI Event（外部）

### 書式

`OnPotatoReturn`

### 引数・Reference

- **Reference0**: 要求した変数名をカンマ区切りで繋いだもの（&lt;変数1\>,&lt;変数2\>...）
- **Reference\**: *: 1以降、各変数の値

### 説明

フォルダ指定が正常で、セーブファイルが無事に見つかった場合に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event-ex/plugin-imo-scope/index.md

---

## OnPotatoFileNotFound

<!-- source: list/shiori-event-ex/plugin-imo-scope/OnPotatoFileNotFound.md -->
**カテゴリ:** プラグイン「芋スコープ」

**分類:** SHIORI Event（外部）

### 書式

`OnPotatoFileNotFound`

### 引数・Reference

- **Reference0**: 要求した変数名をカンマ区切りで繋いだもの（&lt;変数1\>,&lt;変数2\>...）

### 説明

フォルダ指定は正常だがセーブファイルが見つからなかった場合に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event-ex/plugin-imo-scope/index.md

---

## OnPotatoError

<!-- source: list/shiori-event-ex/plugin-imo-scope/OnPotatoError.md -->
**カテゴリ:** プラグイン「芋スコープ」

**分類:** SHIORI Event（外部）

### 書式

`OnPotatoError`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

フォルダ指定が間違っている、又は動作対象外のSHIORIだった場合に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event-ex/plugin-imo-scope/index.md

---

## OnCrystalDiskInfoEvent

<!-- source: list/shiori-event-ex/plugin-crystaldiskinfo-event/OnCrystalDiskInfoEvent.md -->
**カテゴリ:** プラグイン「CrystalDiskInfo Event PLUGIN」

**分類:** SHIORI Event（外部）

### 書式

`OnCrystalDiskInfoEvent`

### 引数・Reference

- **Reference0**: ディスク群全体のステータス（＝最も悪いものの情報）と、更新日付。<br /> カンマ区切りで、「(Good|Caution|Bad|Unknown),YYYY,NN,DD,HH,MM,SS」のように入る。
- **Reference\**: *: ディスク個別ステータス。<br /> カンマ区切りで、マシン名,存在するディスク,全体のステータス,容量,摂氏温度,温度警告

### 説明

ゴースト起動時に情報がある場合/情報が更新されたに発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event-ex/plugin-crystaldiskinfo-event/index.md

---

## OnCrystalDiskInfoClear

<!-- source: list/shiori-event-ex/plugin-crystaldiskinfo-event/OnCrystalDiskInfoClear.md -->
**カテゴリ:** プラグイン「CrystalDiskInfo Event PLUGIN」

**分類:** SHIORI Event（外部）

### 書式

`OnCrystalDiskInfoClear`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

今まで情報があったのに消えてしまった場合に発生。<br />
CrystalDiskInfoが終了した場合など。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event-ex/plugin-crystaldiskinfo-event/index.md

---

## OnWeatherStation.Weather

<!-- source: list/shiori-event-ex/plugin-weather-station/OnWeatherStation.Weather.md -->
**カテゴリ:** プラグイン「Weather Station」

**分類:** SHIORI Event（外部）

### 書式

`OnWeatherStation.Weather`

### 引数・Reference

- **Reference0**: 天気の状況。考えられる状況の一覧は[※下記](note-1.md#天気の状況と状況コードの一覧)を参照。
- **Reference1**: 天気の状況を表すアイコンのファイル名。weatherapiの[天気アイコンパック](https://cdn.weatherapi.com/weather.zip)と組み合わせて使う。
- **Reference2**: 天気の状況コード。考えられる状況コードの一覧は[※下記](note-1.md#天気の状況と状況コードの一覧)を参照。
- **Reference3**: 昼間かどうか。太陽が出ていれば1、沈んでいれば0。
- **Reference4**: 気温（華氏）。
- **Reference5**: 気温（摂氏）。
- **Reference6**: 「体感」温度（華氏）。
- **Reference7**: 「体感」温度（摂氏）。
- **Reference8**: 湿度（パーセント）。
- **Reference9**: 風速（マイル毎時）。
- **Reference10**: 風速（キロメートル毎時）。
- **Reference11**: 風向（16方位。例: NNEは北北東）。
- **Reference12**: 風向（度）。
- **Reference13**: 突風の風速（マイル毎時）。
- **Reference14**: 突風の風速（キロメートル毎時）。
- **Reference15**: 降水量（インチ）。
- **Reference16**: 降水量（ミリメートル）。
- **Reference17**: 雲量（パーセント）。
- **Reference18**: 「今日は雨が降るか」。降るなら1、降らないなら0。OnWeatherStation.Forecast.Dayの「今日は雨が降るか」と同じ情報。
- **Reference19**: 今日雨が降る確率（パーセント）。OnWeatherStation.Forecast.Dayの雨が降る確率と同じ情報。
- **Reference20**: 「今日は雪が降るか」。降るなら1、降らないなら0。OnWeatherStation.Forecast.Dayの「今日は雪が降るか」と同じ情報。
- **Reference21**: 今日雪が降る確率（パーセント）。OnWeatherStation.Forecast.Dayの雪が降る確率と同じ情報。
- **Reference22**: 視程（マイル）。
- **Reference23**: 視程（キロメートル）。
- **Reference24**: 気圧（インチ）。
- **Reference25**: 気圧（ミリバール）。
- **Reference26**: UV指数。
- **Reference27**: CO（一酸化炭素）。単位はμg/m3（1立方メートルあたりのマイクログラム）。
- **Reference28**: O3（オゾン）。単位はμg/m3（1立方メートルあたりのマイクログラム）。
- **Reference29**: NO2（二酸化窒素）。単位はμg/m3（1立方メートルあたりのマイクログラム）。
- **Reference30**: SO2（二酸化硫黄）。単位はμg/m3（1立方メートルあたりのマイクログラム）。
- **Reference31**: PM2.5（直径2.5ミクロン未満の粒子状物質）。単位はμg/m3（1立方メートルあたりのマイクログラム）。
- **Reference32**: PM10（直径10ミクロン未満の粒子状物質）。単位はμg/m3（1立方メートルあたりのマイクログラム）。
- **Reference33**: US EPA指数。1は良好、2は中程度、3は敏感な人に不健康、4は不健康、5は非常に不健康、6は危険。
- **Reference34**: UK Defra指数。詳細は[※下記](note-1.md#uk-defra指数の早見表)を参照。
- **Reference35**: ユーザーが選んだ単位系（ImperialまたはMetric）。
- **Reference36**: プラグインが最後に天気データを更新した時刻。EPOCH（1970/1/1 00:00:00）からの秒数。
- **Reference37**: プラグインの現在のバージョン番号。
- **Reference38**: &lt;Deprecated\>
- **Reference39**: &lt;Deprecated\>
- **Reference40**: &lt;Deprecated\>
- **Reference41**: &lt;Deprecated\>

### 説明

現在の気象状況に関する情報を、起動中のすべてのゴーストに送る。このイベントは1時間ごと、ほかのゴーストが起動するたび、いずれかのゴーストが`\![raiseplugin]`で要求したときに発生する。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event-ex/plugin-weather-station/note-1.md](list/shiori-event-ex/plugin-weather-station/note-1.md)

- 目次: list/shiori-event-ex/plugin-weather-station/index.md

---

## OnWeatherStation.Astro

<!-- source: list/shiori-event-ex/plugin-weather-station/OnWeatherStation.Astro.md -->
**カテゴリ:** プラグイン「Weather Station」

**分類:** SHIORI Event（外部）

### 書式

`OnWeatherStation.Astro`

### 引数・Reference

- **Reference0**: 以下の情報が対象とする日。0は今日、1は明日、2は明後日。
- **Reference1**: 日の出の時刻。12時間表記で、形式は##:## \*M
- **Reference2**: 日の入りの時刻。12時間表記で、形式は##:## \*M
- **Reference3**: 月の出の時刻。12時間表記で、形式は##:## \*M
- **Reference4**: 月の入りの時刻。12時間表記で、形式は##:## \*M
- **Reference5**: 日の出の時刻。24時間表記で、形式は##:##
- **Reference6**: 日の入りの時刻。24時間表記で、形式は##:##
- **Reference7**: 月の出の時刻。24時間表記で、形式は##:##
- **Reference8**: 月の入りの時刻。24時間表記で、形式は##:##
- **Reference9**: 月相を表す文字列。"New Moon"、"Waxing Crescent"、"First Quarter"、"Waxing Gibbous"、"Full Moon"、"Waning Gibbous"、"Last Quarter"、"Waning Crescent"のいずれか。
- **Reference10**: 月相の番号。数値は次の月相に対応する。 - 0 - New Moon - 1 - Waxing Crescent - 2 - First Quarter - 3 - Waxing Gibbous - 4 - Full Moon - 5 - Waning Gibbous - 6 - Last Quarter - 7 - Waning Crescent
- **Reference11**: 月の輝面比。パーセントで表す。

### 説明

太陽と月に関する情報を、起動中のすべてのゴーストに送る。`\![raiseplugin]`で呼び出す必要がある。追加の引数で、どの日のデータを送るかを指定できる。0は今日、1は明日、2は明後日。引数がなければ今日になる。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event-ex/plugin-weather-station/index.md

---

## OnWeatherStation.Alerts

<!-- source: list/shiori-event-ex/plugin-weather-station/OnWeatherStation.Alerts.md -->
**カテゴリ:** プラグイン「Weather Station」

**分類:** SHIORI Event（外部）

### 書式

`OnWeatherStation.Alerts`

### 引数・Reference

- **Reference\**: *: 天気警報1件の情報を含む配列。埋まっていない要素がある場合もある。要素は1バイトの値で区切られる。

### 説明

天気警報の情報を、起動中のすべてのゴーストに送る。`\![raiseplugin]`で呼び出す必要がある。警報がなければ何も返さない。


  - \[0\] - 見出し
  - \[1\] - 警報の種類
  - \[2\] - 重大度
  - \[3\] - 緊急度
  - \[4\] - 対象地域
  - \[5\] - カテゴリ
  - \[6\] - 確実性
  - \[7\] - イベント
  - \[8\] - 備考
  - \[9\] - 発効時刻
  - \[10\] - 失効時刻
  - \[11\] - 説明
  - \[12\] - 指示事項

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event-ex/plugin-weather-station/index.md

---

## OnWeatherStation.Forecast.Day

<!-- source: list/shiori-event-ex/plugin-weather-station/OnWeatherStation.Forecast.Day.md -->
**カテゴリ:** プラグイン「Weather Station」

**分類:** SHIORI Event（外部）

### 書式

`OnWeatherStation.Forecast.Day`

### 引数・Reference

- **Reference0**: 以下の情報が対象とする日。0は今日、1は明日、2は明後日。
- **Reference1**: その日の最高気温（華氏）。
- **Reference2**: その日の最高気温（摂氏）。
- **Reference3**: その日の最低気温（華氏）。
- **Reference4**: その日の最低気温（摂氏）。
- **Reference5**: その日の平均気温（華氏）。
- **Reference6**: その日の平均気温（摂氏）。
- **Reference7**: その日の平均湿度（パーセント）。
- **Reference8**: その日の最大風速（mph）。
- **Reference9**: その日の最大風速（kph）。
- **Reference10**: その日の総降水量（インチ）。
- **Reference11**: その日の総降水量（ミリメートル）。
- **Reference12**: 「この日は雨が降るか」。降るなら1、降らないなら0。
- **Reference13**: この日に雨が降る確率（パーセント）。
- **Reference14**: 「この日は雪が降るか」。降るなら1、降らないなら0。
- **Reference15**: この日に雪が降る確率（パーセント）。
- **Reference16**: その日の平均視程（マイル）。
- **Reference17**: その日の平均視程（キロメートル）。

### 説明

1日全体の予報に関する情報を、起動中のすべてのゴーストに送る。`\![raiseplugin]`で呼び出す必要がある。追加の引数で、どの日のデータを送るかを指定できる。0は今日、1は明日、2は明後日。引数がなければ今日になる。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event-ex/plugin-weather-station/index.md

---

## OnWeatherStation.Forecast.Hourly

<!-- source: list/shiori-event-ex/plugin-weather-station/OnWeatherStation.Forecast.Hourly.md -->
**カテゴリ:** プラグイン「Weather Station」

**分類:** SHIORI Event（外部）

### 書式

`OnWeatherStation.Forecast.Hourly`

### 引数・Reference

- **Reference0～23**: 予報情報を含む、カンマ区切りの配列。Referenceの番号は、データが対応する時刻（24時間表記）の数字に対応する（例: reference0は00:00/午前12時、reference14は14:00/午後2時）。 - \[0\] - 情報が対象とする日時。 - \[1\] - 「昼間かどうか」。太陽が出ていれば1、沈んでいれば0。 - \[2\] - 気温（華氏）。 - \[3\] - 気温（摂氏）。 - \[4\] - 「体感」温度（華氏）。 - \[5\] - 「体感」温度（摂氏）。 - \[6\] - 湿度（パーセント）。 - \[7\] - 風速（マイル毎時）。 - \[8\] - 風速（キロメートル毎時）。 - \[9\] - 風向（16方位。例: NNWは北北西）。 - \[10\] - 風向（度）。 - \[11\] - 突風の風速（マイル毎時）。 - \[12\] - 突風の風速（キロメートル毎時）。 - \[13\] - 降水量（インチ）。 - \[14\] - 降水量（ミリメートル）。 - \[15\] - 雲量（パーセント）。 - \[16\] - 「雨が降るか」。降るなら1、降らないなら0。 - \[17\] - 雨が降る確率（パーセント）。 - \[18\] - 「雪が降るか」。降るなら1、降らないなら0。 - \[19\] - 雪が降る確率（パーセント）。 - \[20\] - 視程（マイル）。 - \[21\] - 視程（キロメートル）。 - \[22\] - ウインドチル（華氏）。 - \[23\] - ウインドチル（摂氏）。 - \[24\] - 熱指数（華氏）。 - \[25\] - 熱指数（摂氏）。 - \[26\] - 露点（華氏）。 - \[27\] - 露点（摂氏）。 - \[28\] - 気圧（インチ）。 - \[29\] - 気圧（ミリバール）。 - \[30\] - UV指数。
- **Reference24**: 前記の情報が対象とする日。0は今日、1は明日、2は明後日。

### 説明

1日の1時間ごとの予報に関する情報を、起動中のすべてのゴーストに送る。`\![raiseplugin]`で呼び出す必要がある。追加の引数で、どの日のデータを送るかを指定できる。0は今日、1は明日、2は明後日。引数がなければ今日になる。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event-ex/plugin-weather-station/index.md

---

## OnWeatherStation.Error

<!-- source: list/shiori-event-ex/plugin-weather-station/OnWeatherStation.Error.md -->
**カテゴリ:** プラグイン「Weather Station」

**分類:** SHIORI Event（外部）

### 書式

`OnWeatherStation.Error`

### 引数・Reference

- **Reference0**: エラーメッセージ。考えられるエラーメッセージは[※下記](note-1.md#エラーの理由)を参照。
- **Reference1**: weatherapi.comが提供する、より詳細なエラーメッセージ。*このエラーメッセージはweatherapiのオンラインドキュメントと一致しないため、エラーの識別に使ってはならない。*
- **Reference2**: weatherapi.comのドキュメントに記載されたエラーコード。
- **Reference3**: プラグインが最後に天気データの更新を試みた時刻。EPOCH（1970/1/1 00:00:00）からの秒数。
- **Reference4**: プラグインの現在のバージョン番号。
- **Reference5**: プラグインの更新があれば1、なければ0。ユーザーがオフラインの場合は常に0。

### 説明

エラー情報を、起動中のすべてのゴーストに送る。何らかのエラーがある場合に、前述のイベントの代わりにこのイベントが送られる。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event-ex/plugin-weather-station/note-1.md](list/shiori-event-ex/plugin-weather-station/note-1.md)

- 目次: list/shiori-event-ex/plugin-weather-station/index.md

---

## 補足

<!-- source: list/shiori-event-ex/plugin-weather-station/note-1.md -->
**分類:** SHIORI Event（外部）

### 書式

`補足`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

## 天気の状況と状況コードの一覧

状況の一覧は[weatherapiのドキュメントページ](https://www.weatherapi.com/docs/)からダウンロードできる。この一覧は他の言語でも提供されているが、プラグインが送る情報は常に英語である。

- **1000**: Sunny（日没後は代わりに"Clear"になる）
- **1003**: Partly cloudy
- **1006**: Cloudy
- **1009**: Overcast
- **1030**: Mist
- **1063**: Patchy rain possible
- **1066**: Patchy snow possible
- **1069**: Patchy sleet possible
- **1072**: Patchy freezing drizzle possible
- **1087**: Thundery outbreaks possible
- **1114**: Blowing snow
- **1117**: Blizzard
- **1135**: Fog
- **1147**: Freezing fog
- **1150**: Patchy light drizzle
- **1153**: Light drizzle
- **1168**: Freezing drizzle
- **1171**: Heavy freezing drizzle
- **1180**: Patchy light rain
- **1183**: Light rain
- **1186**: Moderate rain at times
- **1189**: Moderate rain
- **1192**: Heavy rain at times
- **1195**: Heavy rain
- **1198**: Light freezing rain
- **1201**: Moderate or heavy freezing rain
- **1204**: Light sleet
- **1207**: Moderate or heavy sleet
- **1210**: Patchy light snow
- **1213**: Light snow
- **1216**: Patchy moderate snow
- **1219**: Moderate snow
- **1222**: Patchy heavy snow
- **1225**: Heavy snow
- **1237**: Ice pellets
- **1240**: Light rain shower
- **1243**: Moderate or heavy rain shower
- **1246**: Torrential rain shower
- **1249**: Light sleet showers
- **1252**: Moderate or heavy sleet showers
- **1255**: Light snow showers
- **1258**: Moderate or heavy snow showers
- **1261**: Light showers of ice pellets
- **1264**: Moderate or heavy showers of ice pellets
- **1273**: Patchy light rain with thunder
- **1276**: Moderate or heavy rain with thunder
- **1279**: Patchy light snow with thunder
- **1282**: Moderate or heavy snow with thunder

## UK Defra指数の早見表

| 指数 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 区分 | 低 | 低 | 低 | 中 | 中 | 中 | 高 | 高 | 高 | 非常に高い |
| µgm-3 | 0-11 | 12-23 | 24-35 | 36-41 | 42-47 | 48-53 | 54-58 | 59-64 | 65-70 | 71以上 |

## エラーの理由

- **no_location**: ユーザーが位置情報を追加していない、または削除した。
- **location_invalid**: ユーザーの位置情報が無効で、データを取得できない。
- **api_quota_exceeded**: 月100万回の無料API呼び出しの上限を超えた。
- **api_key_disabled**: プラグインの開発者がAPIキーを無効にした。新しいキーが提供されるプラグインの更新がないか確認すること。
- **api_internal_error**: APIが内部エラーを返した。
- **no_api_response**: APIが応答しなかった、プラグインが使うSAORIが動作に失敗した、またはユーザーがオフラインである。
- **other**: APIが返したその他のエラー。reference1にはAPIが返したエラーメッセージが入る。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event-ex/plugin-weather-station/index.md

---

## OnSpectrePlugin.Surface

<!-- source: list/shiori-event-ex/plugin-spectre/OnSpectrePlugin.Surface.md -->
**カテゴリ:** プラグイン「Spectre」

**分類:** SHIORI Event（外部）

### 書式

`OnSpectrePlugin.Surface`

### 引数・Reference

- **Reference0**: 求められる表情。次のいずれかの値になる。

### 説明

Spectreの会話中に、現在話しかけられているゴーストへサーフェスの切り替えを求めるときに発生する。<br />
このイベントはプラグイン自体から直接発生するのではなく、会話中の埋め込みタグを通じてゴースト側から呼び出される点に注意。<br />
含まれる表情は[推奨表情](../../../descript/shell-surfaces/surface-brace/caption_standarddef.md)に、英語圏のゴーストでよく使われる表情を少し加えたもの。<br />
*ゴーストのシェルで正確に表現できない表情は無視し、応答を返さないこと。* プラグインがこの情報を独自の目的に使うため。


  - normal …… 通常はsurface0
  - embarrassed …… 通常はsurface1
  - surprised …… 通常はsurface2
  - anxious …… 通常はsurface3
  - discouraged …… 通常はsurface4
  - smile …… 通常はsurface5
  - relieved …… 通常はsurface6。「contented」とも呼ばれる
  - angry …… 通常はsurface7
  - sweat …… 通常はsurface8。「sweat smile」「cold smile」とも呼ばれる
  - indignant …… 通常はsurface9。「embarrassed anger」とも呼ばれる
  - thinking …… 一部の英語圏のゴーストでよく使われる。「thoughtful」「confused」とも呼ばれる
  - unamused …… 一部の英語圏のゴーストでよく使われる。「bored」とも呼ばれる

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell-surfaces/surface-brace/caption_standarddef.md](descript/shell-surfaces/surface-brace/caption_standarddef.md)

- 目次: list/shiori-event-ex/plugin-spectre/index.md

---

## OnSpectrePlugin.ConfirmCalibration

<!-- source: list/shiori-event-ex/plugin-spectre/OnSpectrePlugin.ConfirmCalibration.md -->
**カテゴリ:** プラグイン「Spectre」

**分類:** SHIORI Event（外部）

### 書式

`OnSpectrePlugin.ConfirmCalibration`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

このゴーストがまだ「キャリブレーション」されていない場合に、プラグインのメニューを開いたときに発生する。ユーザーがこのゴーストの「再キャリブレーション」を選んだときにも発生する。<br />
特定の応答を返すと、ゴーストが「キャリブレーション」の手順を自動で完了できるハンドシェイクが成立する。<br />
必要な応答は次のタグ：`\![raiseplugin,Spectre,OnCustomCalibrationConfirm]`<br />
このタグには表情データを含むReferenceを付けて送る。Referenceの書き方はOnSpectrePlugin.Surfaceイベントで受け取るものと同じで、順序は問わない。<br />
*既定では、ゴーストが提供しない表情だけを送る。* 一覧にない表情は、プラグインがすべて存在するものとみなす。<br />
対応する表情が少ないゴーストでは、オプションでこの動作を反転させ、一覧にある表情だけをプラグインに使わせられる。<br />
対応する表情をまったく持たないゴースト向けには、専用のReferenceがある。<br />
*ゴーストのシェルで正確に表現できない表情は、このタグのReferenceとして列挙すること*（反転動作を使う場合は省くこと）。プラグインがこの情報を独自の目的に使うため。

- **--option=include**: 一覧にあるサーフェスだけを使う（反転動作）。
- **\_\_NO_EXPRESSIONS\_\_**: 表情を一切使わない。reference0として送る必要がある。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event-ex/plugin-spectre/index.md

---

## OnSpectrePlugin.Possession

<!-- source: list/shiori-event-ex/plugin-spectre/OnSpectrePlugin.Possession.md -->
**カテゴリ:** プラグイン「Spectre」

**分類:** SHIORI Event（外部）

### 書式

`OnSpectrePlugin.Possession`

### 引数・Reference

- **Reference0**: 現在の会話プールに基づく、キャラクターの現在の「ムード」。次のいずれかの値になる。 - dissociated …… ひどく悲しく、支離滅裂なムード - miserable …… 悲しい、または怒りのムード - cheerful …… 幸せな、またはリラックスしたムード
- **Reference1**: 再生されたスクリプトが「spooky text」スクリプトだったかどうか。「spooky text」スクリプトとは、不安感を呼び起こす特殊な文字効果を持つスクリプトなどのこと。該当すれば1、しなければ0。<br /> 「spooky text」スクリプトは、現在のところReference0が「dissociated」の場面でのみ再生される。

### 説明

Spectreがこのゴーストを通じて会話を表示してから15秒後に発生する。<br />
このイベントはプラグイン自体から直接発生するのではなく、会話の末尾に置いたtimerraiseタグを通じてゴースト側から呼び出される点に注意。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event-ex/plugin-spectre/index.md

---

## OnHttpcNotify

<!-- source: list/shiori-event-ex/saori-httpc-dll/OnHttpcNotify.md -->
**カテゴリ:** SAORI「httpc.dll」

**分類:** SHIORI Event（外部）

### 書式

`OnHttpcNotify`

### 引数・Reference

- **Reference0**: 呼び出し時に引数１で渡した識別子。
- **Reference1**: 空文字列
- **Reference\**: *: 実行した機能の戻り値。

### 説明

httpc.dllが提供する機能の非同期実行オプションでの実行後、同dllからDirectSSTPで送信される戻り値通知イベント。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event-ex/saori-httpc-dll/index.md

---

## OnKinokoObjectCreate

<!-- source: list/shiori-event-ex/app-kinoko/OnKinokoObjectCreate.md -->
**カテゴリ:** アプリ「きのこ」

**分類:** SHIORI Event（外部）

### 書式

`OnKinokoObjectCreate`

### 引数・Reference

- **Reference0**: そのきのこスキンの名前。
- **Reference1**: そのきのこスキンが主に対象とするゴースト名。複数ある場合カンマ区切り。
- **Reference2**: そのきのこスキンのカテゴリ。複数ある場合カンマ区切り。

### 説明

きのこスキンが頭に生えた際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event-ex/app-kinoko/index.md

---

## OnKinokoObjectDestroy

<!-- source: list/shiori-event-ex/app-kinoko/OnKinokoObjectDestroy.md -->
**カテゴリ:** アプリ「きのこ」

**分類:** SHIORI Event（外部）

### 書式

`OnKinokoObjectDestroy`

### 引数・Reference

- **Reference0**: そのきのこスキンの名前。
- **Reference1**: そのきのこスキンが主に対象とするゴースト名。複数ある場合カンマ区切り。
- **Reference2**: そのきのこスキンのカテゴリ。複数ある場合カンマ区切り。

### 説明

きのこスキンが頭から消えた際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event-ex/app-kinoko/index.md

---

## OnKinokoObjectChanging

<!-- source: list/shiori-event-ex/app-kinoko/OnKinokoObjectChanging.md -->
**カテゴリ:** アプリ「きのこ」

**分類:** SHIORI Event（外部）

### 書式

`OnKinokoObjectChanging`

### 引数・Reference

- **Reference0**: 切り替える直前のきのこスキンの名前。
- **Reference1**: 切り替える直前のきのこスキンが主に対象とするゴースト名。複数ある場合カンマ区切り。
- **Reference2**: 切り替える直前のきのこスキンのカテゴリ。複数ある場合カンマ区切り。

### 説明

きのこスキンを切り替えようとしている際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event-ex/app-kinoko/index.md

---

## OnKinokoObjectChanged

<!-- source: list/shiori-event-ex/app-kinoko/OnKinokoObjectChanged.md -->
**カテゴリ:** アプリ「きのこ」

**分類:** SHIORI Event（外部）

### 書式

`OnKinokoObjectChanged`

### 引数・Reference

- **Reference0**: 切り替えた後のきのこスキンの名前。
- **Reference1**: 切り替えた後のきのこスキンが主に対象とするゴースト名。複数ある場合カンマ区切り。
- **Reference2**: 切り替えた後のきのこスキンのカテゴリ。複数ある場合カンマ区切り。

### 説明

きのこスキンを切り替えた際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event-ex/app-kinoko/index.md

---

## OnKinokoObjectInstalled

<!-- source: list/shiori-event-ex/app-kinoko/OnKinokoObjectInstalled.md -->
**カテゴリ:** アプリ「きのこ」

**分類:** SHIORI Event（外部）

### 書式

`OnKinokoObjectInstalled`

### 引数・Reference

- **Reference0**: インストールされたきのこスキンの名前。
- **Reference1**: インストールされたきのこスキンが主に対象とするゴースト名。複数ある場合カンマ区切り。
- **Reference2**: インストールされたきのこスキンのカテゴリ。複数ある場合カンマ区切り。

### 説明

きのこスキンをドロップでインストールした際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event-ex/app-kinoko/index.md

---

## OnBatteryLow

<!-- source: list/shiori-event-ex/app-kinoko/OnBatteryLow-kinoko.md -->
**カテゴリ:** アプリ「きのこ」

**分類:** SHIORI Event（外部）

### 書式

`OnBatteryLow`

### 引数・Reference

- **Reference0**: パーセンテージの数値。

### 説明

バッテリ残量が40％を切った際に発生。<br />
SSPが通知するイベントに[同名の物](../../shiori-event/os-state/OnBatteryLow.md)があるので注意。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event/os-state/OnBatteryLow.md](list/shiori-event/os-state/OnBatteryLow.md)

- 目次: list/shiori-event-ex/app-kinoko/index.md

---

## OnBatteryCritical

<!-- source: list/shiori-event-ex/app-kinoko/OnBatteryCritical-kinoko.md -->
**カテゴリ:** アプリ「きのこ」

**分類:** SHIORI Event（外部）

### 書式

`OnBatteryCritical`

### 引数・Reference

- **Reference0**: パーセンテージの数値。

### 説明

バッテリ残量が20％を切った際に発生。<br />
SSPが通知するイベントに[同名の物](../../shiori-event/os-state/OnBatteryCritical.md)があるので注意。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event/os-state/OnBatteryCritical.md](list/shiori-event/os-state/OnBatteryCritical.md)

- 目次: list/shiori-event-ex/app-kinoko/index.md

---

## OnSysResourceLow

<!-- source: list/shiori-event-ex/app-kinoko/OnSysResourceLow.md -->
**カテゴリ:** アプリ「きのこ」

**分類:** SHIORI Event（外部）

### 書式

`OnSysResourceLow`

### 引数・Reference

- **Reference0**: パーセンテージの数値。

### 説明

システムリソースが50％を切った際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event-ex/app-kinoko/index.md

---

## OnSysResourceCritical

<!-- source: list/shiori-event-ex/app-kinoko/OnSysResourceCritical.md -->
**カテゴリ:** アプリ「きのこ」

**分類:** SHIORI Event（外部）

### 書式

`OnSysResourceCritical`

### 引数・Reference

- **Reference0**: パーセンテージの数値。

### 説明

システムリソースが30％を切った際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event-ex/app-kinoko/index.md

---

## OnNekodorifObjectEmerge

<!-- source: list/shiori-event-ex/app-nekodrif/OnNekodorifObjectEmerge.md -->
**カテゴリ:** アプリ「猫どりふ」

**分類:** SHIORI Event（外部）

### 書式

`OnNekodorifObjectEmerge`

### 引数・Reference

- **Reference0**: 落下物の名前。
- **Reference1**: 落下物の対象ゴースト名。
- **Reference2**: 落下物のカテゴリ名。
- **Reference3**: きのこフラグ。きのこにあった場合は1、そうでなければ0。
- **Reference4**: 落下物のターゲット名。

### 説明

落下物が可視領域内に出現した際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event-ex/app-nekodrif/index.md

---

## OnNekodorifObjectHit

<!-- source: list/shiori-event-ex/app-nekodrif/OnNekodorifObjectHit.md -->
**カテゴリ:** アプリ「猫どりふ」

**分類:** SHIORI Event（外部）

### 書式

`OnNekodorifObjectHit`

### 引数・Reference

- **Reference0**: 落下物の名前。
- **Reference1**: 落下物の対象ゴースト名。
- **Reference2**: 落下物のカテゴリ名。
- **Reference3**: きのこフラグ。きのこにあった場合は1、そうでなければ0。
- **Reference4**: 落下物のターゲット名。

### 説明

落下物がヒットした際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event-ex/app-nekodrif/index.md

---

## OnNekodorifObjectDrop

<!-- source: list/shiori-event-ex/app-nekodrif/OnNekodorifObjectDrop.md -->
**カテゴリ:** アプリ「猫どりふ」

**分類:** SHIORI Event（外部）

### 書式

`OnNekodorifObjectDrop`

### 引数・Reference

- **Reference0**: 落下物の名前。
- **Reference1**: 落下物の対象ゴースト名。
- **Reference2**: 落下物のカテゴリ名。
- **Reference3**: きのこフラグ。きのこにあった場合は1、そうでなければ0。
- **Reference4**: 落下物のターゲット名。

### 説明

落下物を再投下する際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event-ex/app-nekodrif/index.md

---

## OnNekodorifObjectVanish

<!-- source: list/shiori-event-ex/app-nekodrif/OnNekodorifObjectVanish.md -->
**カテゴリ:** アプリ「猫どりふ」

**分類:** SHIORI Event（外部）

### 書式

`OnNekodorifObjectVanish`

### 引数・Reference

- **Reference0**: 落下物の名前。
- **Reference1**: 落下物の対象ゴースト名。
- **Reference2**: 落下物のカテゴリ名。
- **Reference3**: きのこフラグ。きのこにあった場合は1、そうでなければ0。
- **Reference4**: 落下物のターゲット名。

### 説明

ヒットした落下物が可視領域内から消滅した際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event-ex/app-nekodrif/index.md

---

## OnNekodorifObjectDodge

<!-- source: list/shiori-event-ex/app-nekodrif/OnNekodorifObjectDodge.md -->
**カテゴリ:** アプリ「猫どりふ」

**分類:** SHIORI Event（外部）

### 書式

`OnNekodorifObjectDodge`

### 引数・Reference

- **Reference0**: 落下物の名前。
- **Reference1**: 落下物の対象ゴースト名。
- **Reference2**: 落下物のカテゴリ名。
- **Reference3**: きのこフラグ。きのこにあった場合は1、そうでなければ0。
- **Reference4**: 落下物のターゲット名。

### 説明

ヒットしなかった落下物が可視領域内から消滅した際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event-ex/app-nekodrif/index.md

---

## OnMusicPlay

<!-- source: list/shiori-event-ex/app-yunasoft-sexyfont-plugin/OnMusicPlay.md -->
**カテゴリ:** アプリ「YunaSoft SexyFont Plug-in」

**分類:** SHIORI Event（外部）

### 書式

`OnMusicPlay`

### 引数・Reference

- **Reference0**: 曲タイトル。

### 説明

音楽を再生した際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event-ex/app-yunasoft-sexyfont-plugin/index.md

---

## OnFleetClockComplete

<!-- source: list/shiori-event-ex/app-kantai-tokei/OnFleetClockComplete.md -->
**カテゴリ:** アプリ「艦隊時計」

**分類:** SHIORI Event（外部）

### 書式

`OnFleetClockComplete`

### 引数・Reference

- **Reference0**: カテゴリ名。
- **Reference1**: メモの内容。

### 説明

設定した予定のタイマーが0になった際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event-ex/app-kantai-tokei/index.md

---

## OnElonaOmakeMMAEventNewGame

<!-- source: list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventNewGame.md -->
**カテゴリ:** アプリ「Elona omake_MMA」

**分類:** SHIORI Event（外部）

### 書式

`OnElonaOmakeMMAEventNewGame`

### 引数・Reference

- **Reference0**: ゲームバージョン。
- **Reference1**: ゲーム内年
- **Reference2**: ゲーム内月
- **Reference3**: ゲーム内日
- **Reference4**: ゲーム内時
- **Reference5**: ゲーム内分
- **Reference6**: ゲーム内秒
- **Reference7**: ゲーム内天候
- **Reference8**: マップ名
- **Reference9**: エリア名
- **Reference10**: ワールド名
- **Reference11**: 階層
- **Reference12**: 所属ギルド
- **Reference\**: *: Reference13-19は未使用。予約。
- **Reference20**: 各イベントの対象キャラクター番号（0:PC、1～15:ペット、16～55:冒険者、56～:その他のNPC）
- **Reference21**: PC:名前
- **Reference22**: PC:通り名
- **Reference23**: PC:種族
- **Reference24**: PC:職業
- **Reference25**: PC:信仰
- **Reference26**: PC:キャラ種別名(PCの種別は無いので「バグ」が代入される)
- **Reference27**: PC:性別
- **Reference28**: PC:年齢
- **Reference29**: PC:身長
- **Reference30**: PC:体重
- **Reference31**: PC:レベル
- **Reference32**: PC:現在HP
- **Reference33**: PC:最大HP
- **Reference34**: PC:現在MP
- **Reference35**: PC:最大MP
- **Reference36**: PC:所持金
- **Reference37**: PC:名声
- **Reference38**: PC:カルマ
- **Reference39**: PC:DV
- **Reference40**: PC:PV
- **Reference41**: PC:筋力
- **Reference42**: PC:耐久
- **Reference43**: PC:器用
- **Reference44**: PC:感覚
- **Reference45**: PC:習得
- **Reference46**: PC:意思
- **Reference47**: PC:魔力
- **Reference48**: PC:魅力
- **Reference49**: PC:速度
- **Reference50**: PC:運勢
- **Reference\**: *: Reference51-80には、PC情報+30の番号に同じ並び順でイベントの対象キャラクターのデータが入る。

### 説明

新規ゲーム開始時に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event-ex/app-elona-omake-mma/index.md

---

## OnElonaOmakeMMAEventGameLoad

<!-- source: list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventGameLoad.md -->
**カテゴリ:** アプリ「Elona omake_MMA」

**分類:** SHIORI Event（外部）

### 書式

`OnElonaOmakeMMAEventGameLoad`

### 引数・Reference

- **Reference\**: *: Reference0～80まで、[※共通リファレンス](OnElonaOmakeMMAEventNewGame.md#onelonaomakemmaeventnewgame)。

### 説明

ゲーム開始時に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventNewGame.md](list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventNewGame.md)

- 目次: list/shiori-event-ex/app-elona-omake-mma/index.md

---

## OnElonaOmakeMMAEventGameQuit

<!-- source: list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventGameQuit.md -->
**カテゴリ:** アプリ「Elona omake_MMA」

**分類:** SHIORI Event（外部）

### 書式

`OnElonaOmakeMMAEventGameQuit`

### 引数・Reference

- **Reference\**: *: Reference0～80まで、[※共通リファレンス](OnElonaOmakeMMAEventNewGame.md#onelonaomakemmaeventnewgame)。

### 説明

ゲーム終了時に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventNewGame.md](list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventNewGame.md)

- 目次: list/shiori-event-ex/app-elona-omake-mma/index.md

---

## OnElonaOmakeMMAEventHourPlayed

<!-- source: list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventHourPlayed.md -->
**カテゴリ:** アプリ「Elona omake_MMA」

**分類:** SHIORI Event（外部）

### 書式

`OnElonaOmakeMMAEventHourPlayed`

### 引数・Reference

- **Reference\**: *: Reference0～80まで、[※共通リファレンス](OnElonaOmakeMMAEventNewGame.md#onelonaomakemmaeventnewgame)。
- **Reference82**: Reference経過時間

### 説明

ゲーム開始から現実の1時間毎に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventNewGame.md](list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventNewGame.md)

- 目次: list/shiori-event-ex/app-elona-omake-mma/index.md

---

## OnElonaOmakeMMAEventMapChanged

<!-- source: list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventMapChanged.md -->
**カテゴリ:** アプリ「Elona omake_MMA」

**分類:** SHIORI Event（外部）

### 書式

`OnElonaOmakeMMAEventMapChanged`

### 引数・Reference

- **Reference\**: *: Reference0～80まで、[※共通リファレンス](OnElonaOmakeMMAEventNewGame.md#onelonaomakemmaeventnewgame)。

### 説明

別マップに移動した時に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventNewGame.md](list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventNewGame.md)

- 目次: list/shiori-event-ex/app-elona-omake-mma/index.md

---

## OnElonaOmakeMMAEventLevelUp

<!-- source: list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventLevelUp.md -->
**カテゴリ:** アプリ「Elona omake_MMA」

**分類:** SHIORI Event（外部）

### 書式

`OnElonaOmakeMMAEventLevelUp`

### 引数・Reference

- **Reference\**: *: Reference0～80まで、[※共通リファレンス](OnElonaOmakeMMAEventNewGame.md#onelonaomakemmaeventnewgame)。

### 説明

PCまたはペットのレベルが上がった時に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventNewGame.md](list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventNewGame.md)

- 目次: list/shiori-event-ex/app-elona-omake-mma/index.md

---

## OnElonaOmakeMMAEventSkillUp

<!-- source: list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventSkillUp.md -->
**カテゴリ:** アプリ「Elona omake_MMA」

**分類:** SHIORI Event（外部）

### 書式

`OnElonaOmakeMMAEventSkillUp`

### 引数・Reference

- **Reference\**: *: Reference0～80まで、[※共通リファレンス](OnElonaOmakeMMAEventNewGame.md#onelonaomakemmaeventnewgame)。
- **Reference81**: スキル名。
- **Reference82**: スキルレベル。

### 説明

PCまたはペットのスキルレベルが上がった時に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventNewGame.md](list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventNewGame.md)

- 目次: list/shiori-event-ex/app-elona-omake-mma/index.md

---

## OnElonaOmakeMMAEventSkillDown

<!-- source: list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventSkillDown.md -->
**カテゴリ:** アプリ「Elona omake_MMA」

**分類:** SHIORI Event（外部）

### 書式

`OnElonaOmakeMMAEventSkillDown`

### 引数・Reference

- **Reference\**: *: Reference0～80まで、[※共通リファレンス](OnElonaOmakeMMAEventNewGame.md#onelonaomakemmaeventnewgame)。
- **Reference81**: スキル名。
- **Reference82**: スキルレベル。

### 説明

PCまたはペットのスキルレベルが下がった時に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventNewGame.md](list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventNewGame.md)

- 目次: list/shiori-event-ex/app-elona-omake-mma/index.md

---

## OnElonaOmakeMMAEventBelieveGod

<!-- source: list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventBelieveGod.md -->
**カテゴリ:** アプリ「Elona omake_MMA」

**分類:** SHIORI Event（外部）

### 書式

`OnElonaOmakeMMAEventBelieveGod`

### 引数・Reference

- **Reference\**: *: Reference0～80まで、[※共通リファレンス](OnElonaOmakeMMAEventNewGame.md#onelonaomakemmaeventnewgame)。

### 説明

PCが改宗した時に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventNewGame.md](list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventNewGame.md)

- 目次: list/shiori-event-ex/app-elona-omake-mma/index.md

---

## OnElonaOmakeMMAEventJoinParty

<!-- source: list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventJoinParty.md -->
**カテゴリ:** アプリ「Elona omake_MMA」

**分類:** SHIORI Event（外部）

### 書式

`OnElonaOmakeMMAEventJoinParty`

### 引数・Reference

- **Reference\**: *: Reference0～80まで、[※共通リファレンス](OnElonaOmakeMMAEventNewGame.md#onelonaomakemmaeventnewgame)。

### 説明

ペットが仲間に加わった時に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventNewGame.md](list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventNewGame.md)

- 目次: list/shiori-event-ex/app-elona-omake-mma/index.md

---

## OnElonaOmakeMMAEventSleep

<!-- source: list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventSleep.md -->
**カテゴリ:** アプリ「Elona omake_MMA」

**分類:** SHIORI Event（外部）

### 書式

`OnElonaOmakeMMAEventSleep`

### 引数・Reference

- **Reference\**: *: Reference0～80まで、[※共通リファレンス](OnElonaOmakeMMAEventNewGame.md#onelonaomakemmaeventnewgame)。
- **Reference81**: 寝具名。
- **Reference82**: 遺伝子を残す場合は1。

### 説明

睡眠に入った時に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventNewGame.md](list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventNewGame.md)

- 目次: list/shiori-event-ex/app-elona-omake-mma/index.md

---

## OnElonaOmakeMMAEventAwake

<!-- source: list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventAwake.md -->
**カテゴリ:** アプリ「Elona omake_MMA」

**分類:** SHIORI Event（外部）

### 書式

`OnElonaOmakeMMAEventAwake`

### 引数・Reference

- **Reference\**: *: Reference0～80まで、[※共通リファレンス](OnElonaOmakeMMAEventNewGame.md#onelonaomakemmaeventnewgame)。
- **Reference81**: 寝具名。
- **Reference82**: 遺伝子を残す場合は1。

### 説明

睡眠から目覚めた時に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventNewGame.md](list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventNewGame.md)

- 目次: list/shiori-event-ex/app-elona-omake-mma/index.md

---

## OnElonaOmakeMMAEventInvestNPC

<!-- source: list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventInvestNPC.md -->
**カテゴリ:** アプリ「Elona omake_MMA」

**分類:** SHIORI Event（外部）

### 書式

`OnElonaOmakeMMAEventInvestNPC`

### 引数・Reference

- **Reference\**: *: Reference0～80まで、[※共通リファレンス](OnElonaOmakeMMAEventNewGame.md#onelonaomakemmaeventnewgame)。

### 説明

NPCの調査をした時に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventNewGame.md](list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventNewGame.md)

- 目次: list/shiori-event-ex/app-elona-omake-mma/index.md

---

## OnElonaOmakeMMAEventRandomEvent

<!-- source: list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventRandomEvent.md -->
**カテゴリ:** アプリ「Elona omake_MMA」

**分類:** SHIORI Event（外部）

### 書式

`OnElonaOmakeMMAEventRandomEvent`

### 引数・Reference

- **Reference\**: *: Reference0～80まで、[※共通リファレンス](OnElonaOmakeMMAEventNewGame.md#onelonaomakemmaeventnewgame)。
- **Reference81**: イベント名。

### 説明

ランダムイベント発生時に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventNewGame.md](list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventNewGame.md)

- 目次: list/shiori-event-ex/app-elona-omake-mma/index.md

---

## OnElonaOmakeMMAEventAddNewsTopic

<!-- source: list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventAddNewsTopic.md -->
**カテゴリ:** アプリ「Elona omake_MMA」

**分類:** SHIORI Event（外部）

### 書式

`OnElonaOmakeMMAEventAddNewsTopic`

### 引数・Reference

- **Reference\**: *: Reference0～80まで、[※共通リファレンス](OnElonaOmakeMMAEventNewGame.md#onelonaomakemmaeventnewgame)。
- **Reference81**: ニュースタイトル。

### 説明

冒険者のニューストピックが追加された時に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventNewGame.md](list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventNewGame.md)

- 目次: list/shiori-event-ex/app-elona-omake-mma/index.md

---

## OnElonaOmakeMMAEventWish

<!-- source: list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventWish.md -->
**カテゴリ:** アプリ「Elona omake_MMA」

**分類:** SHIORI Event（外部）

### 書式

`OnElonaOmakeMMAEventWish`

### 引数・Reference

- **Reference\**: *: Reference0～80まで、[※共通リファレンス](OnElonaOmakeMMAEventNewGame.md#onelonaomakemmaeventnewgame)。

### 説明

願いの入力ダイアログが表示された時に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventNewGame.md](list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventNewGame.md)

- 目次: list/shiori-event-ex/app-elona-omake-mma/index.md

---

## OnElonaOmakeMMAEventWished

<!-- source: list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventWished.md -->
**カテゴリ:** アプリ「Elona omake_MMA」

**分類:** SHIORI Event（外部）

### 書式

`OnElonaOmakeMMAEventWished`

### 引数・Reference

- **Reference\**: *: Reference0～80まで、[※共通リファレンス](OnElonaOmakeMMAEventNewGame.md#onelonaomakemmaeventnewgame)。
- **Reference81**: 願った内容。

### 説明

願いが入力された時に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventNewGame.md](list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventNewGame.md)

- 目次: list/shiori-event-ex/app-elona-omake-mma/index.md

---

## OnElonaOmakeMMAEventDead

<!-- source: list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventDead.md -->
**カテゴリ:** アプリ「Elona omake_MMA」

**分類:** SHIORI Event（外部）

### 書式

`OnElonaOmakeMMAEventDead`

### 引数・Reference

- **Reference\**: *: Reference0～80まで、[※共通リファレンス](OnElonaOmakeMMAEventNewGame.md#onelonaomakemmaeventnewgame)。

### 説明

PC死亡時に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventNewGame.md](list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventNewGame.md)

- 目次: list/shiori-event-ex/app-elona-omake-mma/index.md

---

## OnElonaOmakeMMAEventPetDead

<!-- source: list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventPetDead.md -->
**カテゴリ:** アプリ「Elona omake_MMA」

**分類:** SHIORI Event（外部）

### 書式

`OnElonaOmakeMMAEventPetDead`

### 引数・Reference

- **Reference\**: *: Reference0～80まで、[※共通リファレンス](OnElonaOmakeMMAEventNewGame.md#onelonaomakemmaeventnewgame)。

### 説明

ペット死亡時に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventNewGame.md](list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventNewGame.md)

- 目次: list/shiori-event-ex/app-elona-omake-mma/index.md

---

## OnElonaOmakeMMAEventLastword

<!-- source: list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventLastword.md -->
**カテゴリ:** アプリ「Elona omake_MMA」

**分類:** SHIORI Event（外部）

### 書式

`OnElonaOmakeMMAEventLastword`

### 引数・Reference

- **Reference\**: *: Reference0～80まで、[※共通リファレンス](OnElonaOmakeMMAEventNewGame.md#onelonaomakemmaeventnewgame)。
- **Reference81**: 遺言。

### 説明

遺言入力後に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventNewGame.md](list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventNewGame.md)

- 目次: list/shiori-event-ex/app-elona-omake-mma/index.md

---

## OnElonaOmakeMMAEventTravelGuide

<!-- source: list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventTravelGuide.md -->
**カテゴリ:** アプリ「Elona omake_MMA」

**分類:** SHIORI Event（外部）

### 書式

`OnElonaOmakeMMAEventTravelGuide`

### 引数・Reference

- **Reference\**: *: Reference0～80まで、[※共通リファレンス](OnElonaOmakeMMAEventNewGame.md#onelonaomakemmaeventnewgame)。
- **Reference82**: data\\exhelp.txtに書かれたヘルプ番号(%nの数字)

### 説明

ノルンの冒険ガイド表示時に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventNewGame.md](list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventNewGame.md)

- 目次: list/shiori-event-ex/app-elona-omake-mma/index.md

---

## OnElonaOmakeMMAEventAbandonPet

<!-- source: list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventAbandonPet.md -->
**カテゴリ:** アプリ「Elona omake_MMA」

**分類:** SHIORI Event（外部）

### 書式

`OnElonaOmakeMMAEventAbandonPet`

### 引数・Reference

- **Reference\**: *: Reference0～80まで、[※共通リファレンス](OnElonaOmakeMMAEventNewGame.md#onelonaomakemmaeventnewgame)。

### 説明

ペットと縁を切った時に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventNewGame.md](list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventNewGame.md)

- 目次: list/shiori-event-ex/app-elona-omake-mma/index.md

---

## OnElonaOmakeMMAEventSaleSlave

<!-- source: list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventSaleSlave.md -->
**カテゴリ:** アプリ「Elona omake_MMA」

**分類:** SHIORI Event（外部）

### 書式

`OnElonaOmakeMMAEventSaleSlave`

### 引数・Reference

- **Reference\**: *: Reference0～80まで、[※共通リファレンス](OnElonaOmakeMMAEventNewGame.md#onelonaomakemmaeventnewgame)。
- **Reference82**: 売値。

### 説明

ペットを奴隷商人に売った時に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventNewGame.md](list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventNewGame.md)

- 目次: list/shiori-event-ex/app-elona-omake-mma/index.md

---

## OnElonaOmakeMMAEventSaleWife

<!-- source: list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventSaleWife.md -->
**カテゴリ:** アプリ「Elona omake_MMA」

**分類:** SHIORI Event（外部）

### 書式

`OnElonaOmakeMMAEventSaleWife`

### 引数・Reference

- **Reference\**: *: Reference0～80まで、[※共通リファレンス](OnElonaOmakeMMAEventNewGame.md#onelonaomakemmaeventnewgame)。
- **Reference82**: 嫁が人外の場合は1。

### 説明

ラファエロに嫁を売った時に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventNewGame.md](list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventNewGame.md)

- 目次: list/shiori-event-ex/app-elona-omake-mma/index.md

---

## OnElonaOmakeMMAEventMarriage

<!-- source: list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventMarriage.md -->
**カテゴリ:** アプリ「Elona omake_MMA」

**分類:** SHIORI Event（外部）

### 書式

`OnElonaOmakeMMAEventMarriage`

### 引数・Reference

- **Reference\**: *: Reference0～80まで、[※共通リファレンス](OnElonaOmakeMMAEventNewGame.md#onelonaomakemmaeventnewgame)。

### 説明

結婚時に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventNewGame.md](list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventNewGame.md)

- 目次: list/shiori-event-ex/app-elona-omake-mma/index.md

---

## OnElonaOmakeMMAEventRefuseMarriage

<!-- source: list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventRefuseMarriage.md -->
**カテゴリ:** アプリ「Elona omake_MMA」

**分類:** SHIORI Event（外部）

### 書式

`OnElonaOmakeMMAEventRefuseMarriage`

### 引数・Reference

- **Reference\**: *: Reference0～80まで、[※共通リファレンス](OnElonaOmakeMMAEventNewGame.md#onelonaomakemmaeventnewgame)。

### 説明

求婚を断られた時に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventNewGame.md](list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventNewGame.md)

- 目次: list/shiori-event-ex/app-elona-omake-mma/index.md

---

## OnElonaOmakeMMAEventJoinGuild

<!-- source: list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventJoinGuild.md -->
**カテゴリ:** アプリ「Elona omake_MMA」

**分類:** SHIORI Event（外部）

### 書式

`OnElonaOmakeMMAEventJoinGuild`

### 引数・Reference

- **Reference\**: *: Reference0～80まで、[※共通リファレンス](OnElonaOmakeMMAEventNewGame.md#onelonaomakemmaeventnewgame)。

### 説明

ギルド加入時に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventNewGame.md](list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventNewGame.md)

- 目次: list/shiori-event-ex/app-elona-omake-mma/index.md

---

## OnElonaOmakeMMAEventMutation

<!-- source: list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventMutation.md -->
**カテゴリ:** アプリ「Elona omake_MMA」

**分類:** SHIORI Event（外部）

### 書式

`OnElonaOmakeMMAEventMutation`

### 引数・Reference

- **Reference\**: *: Reference0～80まで、[※共通リファレンス](OnElonaOmakeMMAEventNewGame.md#onelonaomakemmaeventnewgame)。
- **Reference81**: 変異メッセージ。
- **Reference82**: 悪性変異は-1、良性変異は1。

### 説明

変異発生時に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventNewGame.md](list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventNewGame.md)

- 目次: list/shiori-event-ex/app-elona-omake-mma/index.md

---

## OnElonaOmakeMMAEventMutationCured

<!-- source: list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventMutationCured.md -->
**カテゴリ:** アプリ「Elona omake_MMA」

**分類:** SHIORI Event（外部）

### 書式

`OnElonaOmakeMMAEventMutationCured`

### 引数・Reference

- **Reference\**: *: Reference0～80まで、[※共通リファレンス](OnElonaOmakeMMAEventNewGame.md#onelonaomakemmaeventnewgame)。
- **Reference81**: 変異メッセージ。
- **Reference82**: 悪性変異は-1、良性変異は1。

### 説明

変異治療時に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventNewGame.md](list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventNewGame.md)

- 目次: list/shiori-event-ex/app-elona-omake-mma/index.md

---

## OnElonaOmakeMMAEventEtherDisease

<!-- source: list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventEtherDisease.md -->
**カテゴリ:** アプリ「Elona omake_MMA」

**分類:** SHIORI Event（外部）

### 書式

`OnElonaOmakeMMAEventEtherDisease`

### 引数・Reference

- **Reference\**: *: Reference0～80まで、[※共通リファレンス](OnElonaOmakeMMAEventNewGame.md#onelonaomakemmaeventnewgame)。
- **Reference81**: 変異メッセージ。

### 説明

エーテル病発生時に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventNewGame.md](list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventNewGame.md)

- 目次: list/shiori-event-ex/app-elona-omake-mma/index.md

---

## OnElonaOmakeMMAEventEtherDiseaseCured

<!-- source: list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventEtherDiseaseCured.md -->
**カテゴリ:** アプリ「Elona omake_MMA」

**分類:** SHIORI Event（外部）

### 書式

`OnElonaOmakeMMAEventEtherDiseaseCured`

### 引数・Reference

- **Reference\**: *: Reference0～80まで、[※共通リファレンス](OnElonaOmakeMMAEventNewGame.md#onelonaomakemmaeventnewgame)。
- **Reference81**: 変異メッセージ。

### 説明

エーテル病治療時に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventNewGame.md](list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventNewGame.md)

- 目次: list/shiori-event-ex/app-elona-omake-mma/index.md

---

## OnElonaOmakeMMAEventAdventGod

<!-- source: list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventAdventGod.md -->
**カテゴリ:** アプリ「Elona omake_MMA」

**分類:** SHIORI Event（外部）

### 書式

`OnElonaOmakeMMAEventAdventGod`

### 引数・Reference

- **Reference\**: *: Reference0～80まで、[※共通リファレンス](OnElonaOmakeMMAEventNewGame.md#onelonaomakemmaeventnewgame)。
- **Reference81**: 神の名前。

### 説明

神の降臨時に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventNewGame.md](list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventNewGame.md)

- 目次: list/shiori-event-ex/app-elona-omake-mma/index.md

---

## OnElonaOmakeMMAEventMewmewmew

<!-- source: list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventMewmewmew.md -->
**カテゴリ:** アプリ「Elona omake_MMA」

**分類:** SHIORI Event（外部）

### 書式

`OnElonaOmakeMMAEventMewmewmew`

### 引数・Reference

- **Reference\**: *: Reference0～80まで、[※共通リファレンス](OnElonaOmakeMMAEventNewGame.md#onelonaomakemmaeventnewgame)。

### 説明

うみみゃぁ発動時に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventNewGame.md](list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventNewGame.md)

- 目次: list/shiori-event-ex/app-elona-omake-mma/index.md

---

## OnElonaOmakeMMAEventBuyNuke

<!-- source: list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventBuyNuke.md -->
**カテゴリ:** アプリ「Elona omake_MMA」

**分類:** SHIORI Event（外部）

### 書式

`OnElonaOmakeMMAEventBuyNuke`

### 引数・Reference

- **Reference\**: *: Reference0～80まで、[※共通リファレンス](OnElonaOmakeMMAEventNewGame.md#onelonaomakemmaeventnewgame)。

### 説明

核爆弾購入時に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventNewGame.md](list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventNewGame.md)

- 目次: list/shiori-event-ex/app-elona-omake-mma/index.md

---

## OnElonaOmakeMMAEventSetNuke

<!-- source: list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventSetNuke.md -->
**カテゴリ:** アプリ「Elona omake_MMA」

**分類:** SHIORI Event（外部）

### 書式

`OnElonaOmakeMMAEventSetNuke`

### 引数・Reference

- **Reference\**: *: Reference0～80まで、[※共通リファレンス](OnElonaOmakeMMAEventNewGame.md#onelonaomakemmaeventnewgame)。

### 説明

核爆弾設置時に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventNewGame.md](list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventNewGame.md)

- 目次: list/shiori-event-ex/app-elona-omake-mma/index.md

---

## OnElonaOmakeMMAEventNukeExploded

<!-- source: list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventNukeExploded.md -->
**カテゴリ:** アプリ「Elona omake_MMA」

**分類:** SHIORI Event（外部）

### 書式

`OnElonaOmakeMMAEventNukeExploded`

### 引数・Reference

- **Reference\**: *: Reference0～80まで、[※共通リファレンス](OnElonaOmakeMMAEventNewGame.md#onelonaomakemmaeventnewgame)。

### 説明

核爆弾爆発時に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventNewGame.md](list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventNewGame.md)

- 目次: list/shiori-event-ex/app-elona-omake-mma/index.md

---

## OnElonaOmakeMMAEventLomiasInTheParty

<!-- source: list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventLomiasInTheParty.md -->
**カテゴリ:** アプリ「Elona omake_MMA」

**分類:** SHIORI Event（外部）

### 書式

`OnElonaOmakeMMAEventLomiasInTheParty`

### 引数・Reference

- **Reference\**: *: Reference0～80まで、[※共通リファレンス](OnElonaOmakeMMAEventNewGame.md#onelonaomakemmaeventnewgame)。

### 説明

パーティに異形の森の使者『ロミアス』が参加してる時に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventNewGame.md](list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventNewGame.md)

- 目次: list/shiori-event-ex/app-elona-omake-mma/index.md

---

## OnElonaOmakeMMAEventLomiasKilled

<!-- source: list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventLomiasKilled.md -->
**カテゴリ:** アプリ「Elona omake_MMA」

**分類:** SHIORI Event（外部）

### 書式

`OnElonaOmakeMMAEventLomiasKilled`

### 引数・Reference

- **Reference\**: *: Reference0～80まで、[※共通リファレンス](OnElonaOmakeMMAEventNewGame.md#onelonaomakemmaeventnewgame)。

### 説明

異形の森の使者『ロミアス』殺害時に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventNewGame.md](list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventNewGame.md)

- 目次: list/shiori-event-ex/app-elona-omake-mma/index.md

---

## OnElonaOmakeMMAEventZeomeKilled

<!-- source: list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventZeomeKilled.md -->
**カテゴリ:** アプリ「Elona omake_MMA」

**分類:** SHIORI Event（外部）

### 書式

`OnElonaOmakeMMAEventZeomeKilled`

### 引数・Reference

- **Reference\**: *: Reference0～80まで、[※共通リファレンス](OnElonaOmakeMMAEventNewGame.md#onelonaomakemmaeventnewgame)。

### 説明

偽りの預言者『ゼーム』撃破時に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventNewGame.md](list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventNewGame.md)

- 目次: list/shiori-event-ex/app-elona-omake-mma/index.md

---

## OnElonaOmakeMMAEventConqueredLesimas

<!-- source: list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventConqueredLesimas.md -->
**カテゴリ:** アプリ「Elona omake_MMA」

**分類:** SHIORI Event（外部）

### 書式

`OnElonaOmakeMMAEventConqueredLesimas`

### 引数・Reference

- **Reference81**: コメント。
- **Reference82**: スコア。

### 説明

レシマス征服時に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event-ex/app-elona-omake-mma/index.md

---

## OnElonaOmakeMMAEventAtonement

<!-- source: list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventAtonement.md -->
**カテゴリ:** アプリ「Elona omake_MMA」

**分類:** SHIORI Event（外部）

### 書式

`OnElonaOmakeMMAEventAtonement`

### 引数・Reference

- **Reference\**: *: Reference0～80まで、[※共通リファレンス](OnElonaOmakeMMAEventNewGame.md#onelonaomakemmaeventnewgame)。

### 説明

カルマが上昇して犯罪者でなくなった時に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventNewGame.md](list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventNewGame.md)

- 目次: list/shiori-event-ex/app-elona-omake-mma/index.md

---

## OnElonaOmakeMMAEventBecomeCriminal

<!-- source: list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventBecomeCriminal.md -->
**カテゴリ:** アプリ「Elona omake_MMA」

**分類:** SHIORI Event（外部）

### 書式

`OnElonaOmakeMMAEventBecomeCriminal`

### 引数・Reference

- **Reference\**: *: Reference0～80まで、[※共通リファレンス](OnElonaOmakeMMAEventNewGame.md#onelonaomakemmaeventnewgame)。

### 説明

カルマが減少して犯罪者になった時に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventNewGame.md](list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventNewGame.md)

- 目次: list/shiori-event-ex/app-elona-omake-mma/index.md

---

## OnElonaOmakeMMAEventPerformance

<!-- source: list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventPerformance.md -->
**カテゴリ:** アプリ「Elona omake_MMA」

**分類:** SHIORI Event（外部）

### 書式

`OnElonaOmakeMMAEventPerformance`

### 引数・Reference

- **Reference\**: *: Reference0～80まで、[※共通リファレンス](OnElonaOmakeMMAEventNewGame.md#onelonaomakemmaeventnewgame)。
- **Reference81**: 楽器アイテム名。
- **Reference82**: 演奏スキル。

### 説明

PCが演奏を開始した時に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventNewGame.md](list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventNewGame.md)

- 目次: list/shiori-event-ex/app-elona-omake-mma/index.md

---

## OnElonaOmakeMMAEventClothOut

<!-- source: list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventClothOut.md -->
**カテゴリ:** アプリ「Elona omake_MMA」

**分類:** SHIORI Event（外部）

### 書式

`OnElonaOmakeMMAEventClothOut`

### 引数・Reference

- **Reference\**: *: Reference0～80まで、[※共通リファレンス](OnElonaOmakeMMAEventNewGame.md#onelonaomakemmaeventnewgame)。

### 説明

PCが気持ちいいことのために服を脱ぎ始めた時に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventNewGame.md](list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventNewGame.md)

- 目次: list/shiori-event-ex/app-elona-omake-mma/index.md

---

## OnElonaOmakeMMAEventStealItem

<!-- source: list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventStealItem.md -->
**カテゴリ:** アプリ「Elona omake_MMA」

**分類:** SHIORI Event（外部）

### 書式

`OnElonaOmakeMMAEventStealItem`

### 引数・Reference

- **Reference\**: *: Reference0～80まで、[※共通リファレンス](OnElonaOmakeMMAEventNewGame.md#onelonaomakemmaeventnewgame)。
- **Reference81**: 盗んだアイテム名。
- **Reference82**: NPCの所持品は1、マップ上アイテムは0。

### 説明

アイテムを盗み終わった時に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventNewGame.md](list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventNewGame.md)

- 目次: list/shiori-event-ex/app-elona-omake-mma/index.md

---

## OnElonaOmakeMMAEventTreasureDigging

<!-- source: list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventTreasureDigging.md -->
**カテゴリ:** アプリ「Elona omake_MMA」

**分類:** SHIORI Event（外部）

### 書式

`OnElonaOmakeMMAEventTreasureDigging`

### 引数・Reference

- **Reference\**: *: Reference0～80まで、[※共通リファレンス](OnElonaOmakeMMAEventNewGame.md#onelonaomakemmaeventnewgame)。

### 説明

宝の地図の場所を掘り当てた時に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventNewGame.md](list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventNewGame.md)

- 目次: list/shiori-event-ex/app-elona-omake-mma/index.md

---

## OnElonaOmakeMMAEventReadTreasureMap

<!-- source: list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventReadTreasureMap.md -->
**カテゴリ:** アプリ「Elona omake_MMA」

**分類:** SHIORI Event（外部）

### 書式

`OnElonaOmakeMMAEventReadTreasureMap`

### 引数・Reference

- **Reference\**: *: Reference0～80まで、[※共通リファレンス](OnElonaOmakeMMAEventNewGame.md#onelonaomakemmaeventnewgame)。

### 説明

宝の地図を読んだ時に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventNewGame.md](list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventNewGame.md)

- 目次: list/shiori-event-ex/app-elona-omake-mma/index.md

---

## OnElonaOmakeMMAEventSkillLearned

<!-- source: list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventSkillLearned.md -->
**カテゴリ:** アプリ「Elona omake_MMA」

**分類:** SHIORI Event（外部）

### 書式

`OnElonaOmakeMMAEventSkillLearned`

### 引数・Reference

- **Reference\**: *: Reference0～80まで、[※共通リファレンス](OnElonaOmakeMMAEventNewGame.md#onelonaomakemmaeventnewgame)。
- **Reference81**: スキル名。

### 説明

トレーナーからスキルを習得した時に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventNewGame.md](list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventNewGame.md)

- 目次: list/shiori-event-ex/app-elona-omake-mma/index.md

---

## OnElonaOmakeMMAEventWeatherChanged

<!-- source: list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventWeatherChanged.md -->
**カテゴリ:** アプリ「Elona omake_MMA」

**分類:** SHIORI Event（外部）

### 書式

`OnElonaOmakeMMAEventWeatherChanged`

### 引数・Reference

- **Reference\**: *: Reference0～80まで、[※共通リファレンス](OnElonaOmakeMMAEventNewGame.md#onelonaomakemmaeventnewgame)。
- **Reference81**: 変わる前の天候。

### 説明

天候が変わった時に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventNewGame.md](list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventNewGame.md)

- 目次: list/shiori-event-ex/app-elona-omake-mma/index.md

---

## OnElonaOmakeMMAEventRagnarok

<!-- source: list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventRagnarok.md -->
**カテゴリ:** アプリ「Elona omake_MMA」

**分類:** SHIORI Event（外部）

### 書式

`OnElonaOmakeMMAEventRagnarok`

### 引数・Reference

- **Reference\**: *: Reference0～80まで、[※共通リファレンス](OnElonaOmakeMMAEventNewGame.md#onelonaomakemmaeventnewgame)。

### 説明

終末の日が訪れた時に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventNewGame.md](list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventNewGame.md)

- 目次: list/shiori-event-ex/app-elona-omake-mma/index.md

---

## OnElonaOmakeMMAEventSisterRagnarok

<!-- source: list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventSisterRagnarok.md -->
**カテゴリ:** アプリ「Elona omake_MMA」

**分類:** SHIORI Event（外部）

### 書式

`OnElonaOmakeMMAEventSisterRagnarok`

### 引数・Reference

- **Reference\**: *: Reference0～80まで、[※共通リファレンス](OnElonaOmakeMMAEventNewGame.md#onelonaomakemmaeventnewgame)。

### 説明

妹の日が訪れた時に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventNewGame.md](list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventNewGame.md)

- 目次: list/shiori-event-ex/app-elona-omake-mma/index.md

---

## OnElonaOmakeMMAEventPray

<!-- source: list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventPray.md -->
**カテゴリ:** アプリ「Elona omake_MMA」

**分類:** SHIORI Event（外部）

### 書式

`OnElonaOmakeMMAEventPray`

### 引数・Reference

- **Reference\**: *: Reference0～80まで、[※共通リファレンス](OnElonaOmakeMMAEventNewGame.md#onelonaomakemmaeventnewgame)。

### 説明

神に祈った時に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventNewGame.md](list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventNewGame.md)

- 目次: list/shiori-event-ex/app-elona-omake-mma/index.md

---

## OnElonaOmakeMMAEventOffer

<!-- source: list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventOffer.md -->
**カテゴリ:** アプリ「Elona omake_MMA」

**分類:** SHIORI Event（外部）

### 書式

`OnElonaOmakeMMAEventOffer`

### 引数・Reference

- **Reference\**: *: Reference0～80まで、[※共通リファレンス](OnElonaOmakeMMAEventNewGame.md#onelonaomakemmaeventnewgame)。
- **Reference81**: 捧げたアイテム。

### 説明

祭壇にアイテムを捧げた時に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventNewGame.md](list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventNewGame.md)

- 目次: list/shiori-event-ex/app-elona-omake-mma/index.md

---

## OnElonaOmakeMMAEventPrayFailed

<!-- source: list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventPrayFailed.md -->
**カテゴリ:** アプリ「Elona omake_MMA」

**分類:** SHIORI Event（外部）

### 書式

`OnElonaOmakeMMAEventPrayFailed`

### 引数・Reference

- **Reference\**: *: Reference0～80まで、[※共通リファレンス](OnElonaOmakeMMAEventNewGame.md#onelonaomakemmaeventnewgame)。

### 説明

神に祈ったが無関心だった時に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventNewGame.md](list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventNewGame.md)

- 目次: list/shiori-event-ex/app-elona-omake-mma/index.md

---

## OnElonaOmakeMMAEventPrayEyth

<!-- source: list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventPrayEyth.md -->
**カテゴリ:** アプリ「Elona omake_MMA」

**分類:** SHIORI Event（外部）

### 書式

`OnElonaOmakeMMAEventPrayEyth`

### 引数・Reference

- **Reference\**: *: Reference0～80まで、[※共通リファレンス](OnElonaOmakeMMAEventNewGame.md#onelonaomakemmaeventnewgame)。

### 説明

無信仰で神に祈ってみた時に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventNewGame.md](list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventNewGame.md)

- 目次: list/shiori-event-ex/app-elona-omake-mma/index.md

---

## OnElonaOmakeMMAEventAreaChanged\*

<!-- source: list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventAreaChanged-star.md -->
**カテゴリ:** アプリ「Elona omake_MMA」

**分類:** SHIORI Event（外部）

### 書式

`OnElonaOmakeMMAEventAreaChanged\*`

### 引数・Reference

- **Reference\**: *: Reference0～80まで、[※共通リファレンス](OnElonaOmakeMMAEventNewGame.md#onelonaomakemmaeventnewgame)。
- **Reference81**: 移動前にいたエリア名。
- **Reference82**: 移動前にいたエリア番号。

### 説明

別エリアに移動した時に発生（\*はエリア番号）。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventNewGame.md](list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventNewGame.md)

- 目次: list/shiori-event-ex/app-elona-omake-mma/index.md

---

## OnElonaOmakeMMAEventPayTax

<!-- source: list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventPayTax.md -->
**カテゴリ:** アプリ「Elona omake_MMA」

**分類:** SHIORI Event（外部）

### 書式

`OnElonaOmakeMMAEventPayTax`

### 引数・Reference

- **Reference\**: *: Reference0～80まで、[※共通リファレンス](OnElonaOmakeMMAEventNewGame.md#onelonaomakemmaeventnewgame)。
- **Reference81**: 支払った税金額。

### 説明

PCが請求書を納税箱に入れた時に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventNewGame.md](list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventNewGame.md)

- 目次: list/shiori-event-ex/app-elona-omake-mma/index.md

---

## OnElonaOmakeMMAEventCooking

<!-- source: list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventCooking.md -->
**カテゴリ:** アプリ「Elona omake_MMA」

**分類:** SHIORI Event（外部）

### 書式

`OnElonaOmakeMMAEventCooking`

### 引数・Reference

- **Reference\**: *: Reference0～80まで、[※共通リファレンス](OnElonaOmakeMMAEventNewGame.md#onelonaomakemmaeventnewgame)。
- **Reference81**: 料理アイテム名。
- **Reference82**: 料理アイテム識別子。
- **Reference83**: 食物種別(1:肉、2:野菜、3:果物、4:お菓子、5:麺、6:魚、7:パン、8:卵)。
- **Reference84**: 料理ランク(1～9)。

### 説明

PCがアイテムを調理した時に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventNewGame.md](list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventNewGame.md)

- 目次: list/shiori-event-ex/app-elona-omake-mma/index.md

---

## OnElonaOmakeMMAEventAreaChanged

<!-- source: list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventAreaChanged.md -->
**カテゴリ:** アプリ「Elona omake_MMA」

**分類:** SHIORI Event（外部）

### 書式

`OnElonaOmakeMMAEventAreaChanged`

### 引数・Reference

- **Reference\**: *: Reference0～80まで、[※共通リファレンス](OnElonaOmakeMMAEventNewGame.md#onelonaomakemmaeventnewgame)。
- **Reference81**: 移動前にいたエリア名。
- **Reference82**: 移動前にいたエリア番号。

### 説明

不特定の別エリアに移動した時に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventNewGame.md](list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventNewGame.md)

- 目次: list/shiori-event-ex/app-elona-omake-mma/index.md

---

## OnElonaOmakeMMAEventHour

<!-- source: list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventHour.md -->
**カテゴリ:** アプリ「Elona omake_MMA」

**分類:** SHIORI Event（外部）

### 書式

`OnElonaOmakeMMAEventHour`

### 引数・Reference

- **Reference\**: *: Reference0～80まで、[※共通リファレンス](OnElonaOmakeMMAEventNewGame.md#onelonaomakemmaeventnewgame)。

### 説明

ゲーム内時間で1時間が経過した時に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventNewGame.md](list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventNewGame.md)

- 目次: list/shiori-event-ex/app-elona-omake-mma/index.md

---

## OnElonaOmakeMMAEventGrandmapocalypse

<!-- source: list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventGrandmapocalypse.md -->
**カテゴリ:** アプリ「Elona omake_MMA」

**分類:** SHIORI Event（外部）

### 書式

`OnElonaOmakeMMAEventGrandmapocalypse`

### 引数・Reference

- **Reference\**: *: Reference0～80まで、[※共通リファレンス](OnElonaOmakeMMAEventNewGame.md#onelonaomakemmaeventnewgame)。

### 説明

グランマ黙示録が訪れた時に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventNewGame.md](list/shiori-event-ex/app-elona-omake-mma/OnElonaOmakeMMAEventNewGame.md)

- 目次: list/shiori-event-ex/app-elona-omake-mma/index.md

---

## OnMahjong

<!-- source: list/shiori-event-ex/app-mahjong/OnMahjong.md -->
**カテゴリ:** 麻雀通信イベント

**分類:** SHIORI Event（外部）

### 書式

`OnMahjong`

### 引数・Reference

- **Reference0**: バージョン（UKAJONG/0.2）
- **Reference1**: [※サーバコマンド](OnMahjong.md#ukajong02におけるサーバコマンドとその追加情報)
- **Reference\**: *: [※サーバコマンド](OnMahjong.md#ukajong02におけるサーバコマンドとその追加情報)に応じた追加情報
- **Reference1**: gamestart（ゲーム開始時）
- **Reference2**: 席（東|南|西|北）
- **Reference3**: プレイヤー名1
- **Reference4**: プレイヤー名2
- **Reference5**: プレイヤー名3
- **Reference6**: プレイヤー名4
- **Reference1**: gameend（ゲーム終了時）
- **Reference2**: プレイヤー名1（バイト値１）点数
- **Reference3**: プレイヤー名2（バイト値１）点数
- **Reference4**: プレイヤー名3（バイト値１）点数
- **Reference5**: プレイヤー名4（バイト値１）点数
- **Reference1**: kyokustart（一局開始時）
- **Reference2**: 場風（東|南|西|北）
- **Reference3**: 親プレイヤー名
- **Reference4**: 本場（例 1）
- **Reference5**: 供託（例 1000）
- **Reference1**: kyokuend（一局終了時）
- **Reference1**: point（プレイヤーの点数を通知）
- **Reference2**: プレイヤー名
- **Reference3**: (=|+|-) =は点数の直指定、+-は増減を意味する
- **Reference4**: 点数
- **Reference1**: haipai（配牌を配る時）
- **Reference2**: プレイヤー名
- **Reference3**: 配牌（例 1m2m3m4p5p6p7s8s9s1z5z6z7z）
- **Reference1**: dora（ドラ表示牌を送る時）
- **Reference2**: 牌（例 7z）
- **Reference1**: open（手牌を公開する時 チー、ポン、カン等）
- **Reference2**: プレイヤー名
- **Reference3**: 牌（例 1p2p3p）
- **Reference1**: tsumo（ツモの時）
- **Reference2**: プレイヤー名（自分）
- **Reference3**: 残り枚数
- **Reference4**: 牌（例 7z）
- **Reference1**: sutehai（捨牌時）
- **Reference2**: プレイヤー名（自分）
- **Reference3**: 牌（例 7z）
- **Reference1**: say（発声時）
- **Reference2**: プレイヤー名
- **Reference3**: 発声内容（chi|pon|kan|ron|tsumo|richi|tenpai|noten）
- **Reference1**: agari（あがりの時）
- **Reference2**: プレイヤー名
- **Reference3**: 符
- **Reference4**: 役,ハン数
- **Reference5**: 以降、Reference4同様
- **Reference1**: ryukyoku（流局時）
- **Reference1**: hello（接続確認）
- **Reference1**: sutehai?（捨牌を尋ねる）
- **Reference1**: naku?（牌を鳴くか尋ねる。クライアントが可能なコマンドも送る）
- **Reference2**: (ron|kan|pon|chi)
- **Reference3**: 以降、Reference2同様
- **Reference1**: tenpai?（テンパイを宣言するか尋ねる）

### 説明

ゲームの各タイミングで通知。後述の[※サーバコマンド](OnMahjong.md#ukajong02におけるサーバコマンドとその追加情報)参照。


## UKAJONG/0.2におけるサーバコマンドとその追加情報














以下のコマンドは返信が要求されている。要求元がGHOSTである場合は`\![raiseother]`等で返信しても良いが、要求元が外部アプリでSSTPによる通知であった場合はX-SSTP-PassThru-\*ヘッダを用いて返信する必要がある。

`\![raiseother]`で返信する場合はOnMahjongResponseイベントを返す。SHIORIレスポンスヘッダを用いる場合はX-SSTP-PassThru-ID: OnMahjongResponseとする。

要求された対象に空文字を設定した場合、サーバーに対応を委任したものとみなす。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event-ex/app-mahjong/index.md

---

## OnMahjongResponse

<!-- source: list/shiori-event-ex/app-mahjong/OnMahjongResponse.md -->
**カテゴリ:** 麻雀通信イベント

**分類:** SHIORI Event（外部）

### 書式

`OnMahjongResponse`

### 引数・Reference

- **Reference0**: バージョン（UKAJONG/0.2）
- **Reference1**: [※クライアントコマンド](OnMahjongResponse.md#ukajong02におけるクライアントコマンドとその追加情報)
- **Reference\**: *: [※クライアントコマンド](OnMahjongResponse.md#ukajong02におけるクライアントコマンドとその追加情報)に応じた追加情報
- **Reference1**: hello（接続確認の返信）
- **Reference2**: ump=(UMPバージョン)※厳密にUMPに準拠しているわけではないので特に見てないです。ump=?でOK
- **Reference3**: name=(プレイヤー名)※sakura.nameを指定してください。
- **Reference1**: sutehai?（捨牌の返信）
- **Reference2**: (sutehai|ankan|kakan|richi|tsumo)
- **Reference3**: 選択された牌(tsumoの時は空でよい)
- **Reference1**: naku?（牌を鳴くかの返信）
- **Reference2**: (no|ron|kan|pon|chi)
- **Reference3**: 選択された牌1(chiの時に必要。2mに対し1mと3mまたは3mと4mのように指定する。そのうちの1枚目)
- **Reference4**: 選択された牌2(上記の2枚目)
- **Reference1**: tenpai?（テンパイを宣言するかの返信）
- **Reference2**: (yes|no)

### 説明

OnMahjongイベントに対する返信。後述の[※クライアントコマンド](OnMahjongResponse.md#ukajong02におけるクライアントコマンドとその追加情報)参照。


## UKAJONG/0.2におけるクライアントコマンドとその追加情報

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event-ex/app-mahjong/index.md

---

## OnNostr

<!-- source: list/shiori-event-ex/app-nostr/OnNostr.md -->
**カテゴリ:** Nostr通知イベント

**分類:** SHIORI Event（外部）

### 書式

`OnNostr`

### 引数・Reference

- **Reference0**: バージョン（Nostr/0.5）
- **Reference1**: Nostrイベントのkind(数値)(1:note, 7:reaction, ...)
- **Reference2**: Nostrイベントのcontent
- **Reference3**: Nostrイベント署名者のkind0のname
- **Reference4**: Nostrイベント署名者のkind0のdisplay_name
- **Reference5**: Nostrイベント署名者のkind0のpicture
- **Reference6**: NostrイベントのidのNIP-19エンコード(note1...またはnevent1...)
- **Reference7**: Nostrイベント署名者の公開鍵のNIP-19エンコード(npub1...)
- **Reference8**: Nostrイベントのgタグの値
- **Reference9**: Nostrイベントのnタグの値
- **Reference10**: Nostrイベントのtタグの値

### 説明

## Nostr/0.5における通知情報

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event-ex/app-nostr/index.md

---

## OnSatolistBoot

<!-- source: list/shiori-event-ex/app-satorist/OnSatolistBoot.md -->
**カテゴリ:** アプリ「さとりすと」

**分類:** SHIORI Event（外部）

### 書式

`OnSatolistBoot`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

さとりすとが起動した時に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event-ex/app-satorist/index.md

---

## OnSatolistGhostOpened

<!-- source: list/shiori-event-ex/app-satorist/OnSatolistGhostOpened.md -->
**カテゴリ:** アプリ「さとりすと」

**分類:** SHIORI Event（外部）

### 書式

`OnSatolistGhostOpened`

### 引数・Reference

- **Reference0**: 本体側キャラクタ名。
- **Reference1**: ゴースト名。

### 説明

さとりすとがゴーストを読み込んだ時に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event-ex/app-satorist/index.md

---

## OnSatolistSaved

<!-- source: list/shiori-event-ex/app-satorist/OnSatolistSaved.md -->
**カテゴリ:** アプリ「さとりすと」

**分類:** SHIORI Event（外部）

### 書式

`OnSatolistSaved`

### 引数・Reference

- **Reference0**: さとりすと終了時に保存をした場合はclosing、それ以外はedit

### 説明

さとりすとでゴーストを保存した時に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event-ex/app-satorist/index.md

---

## OnSatolistClosed

<!-- source: list/shiori-event-ex/app-satorist/OnSatolistClosed.md -->
**カテゴリ:** アプリ「さとりすと」

**分類:** SHIORI Event（外部）

### 書式

`OnSatolistClosed`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

さとりすとが終了しようとした時に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event-ex/app-satorist/index.md

---

## OnSatolistEventAdded

<!-- source: list/shiori-event-ex/app-satorist/OnSatolistEventAdded.md -->
**カテゴリ:** アプリ「さとりすと」

**分類:** SHIORI Event（外部）

### 書式

`OnSatolistEventAdded`

### 引数・Reference

- **Reference0**: 追加した項目名。
- **Reference1**: 追加先のファイル名。
- **Reference2**: 項目の種別。
- **Reference3**: 項目の発生条件。

### 説明

さとりすとでイベントを作成した時に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event-ex/app-satorist/index.md

---

## OnSatolistDictionaryFolderChanged

<!-- source: list/shiori-event-ex/app-satorist/OnSatolistDictionaryFolderChanged.md -->
**カテゴリ:** アプリ「さとりすと」

**分類:** SHIORI Event（外部）

### 書式

`OnSatolistDictionaryFolderChanged`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

「辞書」で使用する辞書フォルダを変更した時に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event-ex/app-satorist/index.md

---

## OnTourabuConquestStart

<!-- source: list/shiori-event-ex/app-touraburu-extension/OnTourabuConquestStart.md -->
**カテゴリ:** GoogleChrome拡張「とうらぶえくすてんしょん」

**分類:** SHIORI Event（外部）

### 書式

`OnTourabuConquestStart`

### 引数・Reference

- **Reference0**: 部隊の番号（1～4の整数）。
- **Reference1**: 遠征が終わるまでのおよその時間。単位は分。

### 説明

遠征が開始されたときに発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event-ex/app-touraburu-extension/index.md

---

## OnTourabuConquestEnd

<!-- source: list/shiori-event-ex/app-touraburu-extension/OnTourabuConquestEnd.md -->
**カテゴリ:** GoogleChrome拡張「とうらぶえくすてんしょん」

**分類:** SHIORI Event（外部）

### 書式

`OnTourabuConquestEnd`

### 引数・Reference

- **Reference0**: 部隊の番号（1～4の整数）。

### 説明

遠征が終了したとき発生。<br />
仕様上実際の遠征終了より通知が数秒早いことがある。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event-ex/app-touraburu-extension/index.md

---

## OnTourabuDutyStart

<!-- source: list/shiori-event-ex/app-touraburu-extension/OnTourabuDutyStart.md -->
**カテゴリ:** GoogleChrome拡張「とうらぶえくすてんしょん」

**分類:** SHIORI Event（外部）

### 書式

`OnTourabuDutyStart`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

内番が開始されたとき発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event-ex/app-touraburu-extension/index.md

---

## OnTourabuDutyEnd

<!-- source: list/shiori-event-ex/app-touraburu-extension/OnTourabuDutyEnd.md -->
**カテゴリ:** GoogleChrome拡張「とうらぶえくすてんしょん」

**分類:** SHIORI Event（外部）

### 書式

`OnTourabuDutyEnd`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

内番が終了したとき発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event-ex/app-touraburu-extension/index.md

---

## ShioriEcho.Begin

<!-- source: list/shiori-event-ex/app-ghost-terminal/ShioriEcho.Begin.md -->
**カテゴリ:** ゴースト開発用の対話型exe「ゴースト・ターミナル」

**分類:** SHIORI Event（外部）

### 書式

`ShioriEcho.Begin`

### 引数・Reference

- **Reference0**: ターミナルバージョン
- **Reference1**: 端末のセッションタイプ<br /> 端末が \`-s\` で始まる場合は \`SakuraScript\` となる。<br /> 端末が \`-c\` で始まる場合は \`Command\` となる。<br /> 端末が共通で起動する場合は \`Common\` となる。

### 説明

このゴーストが起動したときのghost_terminalイベント

- **戻り値：X-SSTP-PassThru-Tittle（オプション）**: 端末のタイトルを設定する
- **戻り値：X-SSTP-PassThru-Icon（オプション）**: 端末のアイコンを設定する
- **戻り値：X-SSTP-PassThru-SmallIcon（オプション）**: 端末の小さいアイコンを設定する<br />
  設定されていない場合、\`X-SSTP-PassThru-Icon\`と一致する
- **戻り値：X-SSTP-PassThru-CustomLoginInfo（オプション）**: 設定された場合、端末はデフォルトのログイン情報を表示せず、この<br />
  この戻り値は、単純にエスケープされます：<br />
  \- \``\n`\` は改行に変換されます。<br />
  \- \``\t`\` はタブに変換されます。<br />
  \- \`\\\\\` は \`\\\` に変換される。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event-ex/app-ghost-terminal/index.md

---

## ShioriEcho.End

<!-- source: list/shiori-event-ex/app-ghost-terminal/ShioriEcho.End.md -->
**カテゴリ:** ゴースト開発用の対話型exe「ゴースト・ターミナル」

**分類:** SHIORI Event（外部）

### 書式

`ShioriEcho.End`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

通常のプログラム終了時に発生するghost_terminalイベント

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event-ex/app-ghost-terminal/index.md

---

## ShioriEcho.GetName

<!-- source: list/shiori-event-ex/app-ghost-terminal/ShioriEcho.GetName.md -->
**カテゴリ:** ゴースト開発用の対話型exe「ゴースト・ターミナル」

**分類:** SHIORI Event（外部）

### 書式

`ShioriEcho.GetName`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

ghost_terminalが名前を取得したときのイベント

- **戻り値：X-SSTP-PassThru-GhostName（オプション）**: ゴーストの名前を表示する
- **戻り値：X-SSTP-PassThru-UserName（オプション）**: ユーザー名を表示する

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event-ex/app-ghost-terminal/index.md

---

## 補足

<!-- source: list/shiori-event-ex/app-ghost-terminal/note-1.md -->
**分類:** SHIORI Event（外部）

### 書式

`補足`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

<br />

---

## コマンドを実行する

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event-ex/app-ghost-terminal/index.md

---

## ShioriEcho

<!-- source: list/shiori-event-ex/app-ghost-terminal/ShioriEcho.md -->
**カテゴリ:** ゴースト開発用の対話型exe「ゴースト・ターミナル」

**分類:** SHIORI Event（外部）

### 書式

`ShioriEcho`

### 引数・Reference

- **Reference0**: 端末で収集したコマンド

### 説明

コマンドが入力された後のイベント

- **戻り値**: もし\`ShioriEcho.GetResult\`を定義していない場合、ここで\`ShioriEcho.GetResult\`でサポートされている任意の返値を返すことができます。これらの返値は、ターミナルによって正しく処理されます（ただし、戻り値3は、\`ShioriEcho.GetResult\`を定義せずに何も返さない場合、次のコマンド取得に入ります）。<br />
  \`ShioriEcho.GetResult\`を定義している場合、ここでの返値は無視されます（\*\*ただし、sakura scriptは正常に実行される\*\*）。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event-ex/app-ghost-terminal/index.md

---

## ShioriEcho.GetResult

<!-- source: list/shiori-event-ex/app-ghost-terminal/ShioriEcho.GetResult.md -->
**カテゴリ:** ゴースト開発用の対話型exe「ゴースト・ターミナル」

**分類:** SHIORI Event（外部）

### 書式

`ShioriEcho.GetResult`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

バリューリザルトイベントのクエリ

返信可能ヘッダ 1：

- **戻り値：X-SSTP-PassThru-Result**: コンテンツを表示し、次のコマンド取得に進む。
- **戻り値（オプション）：X-SSTP-PassThru-Type**: 付加情報：値型

返信可能ヘッダ 2：

- **戻り値：X-SSTP-PassThru-Special**: コンテンツを表示し、次のコマンド取得に進む。<br />
  この戻り値は、単純にエスケープされます：<br />
  \- \``\n`\` は改行に変換されます。<br />
  \- \``\t`\` はタブに変換されます。<br />
  \- \`\\\\\` は \`\\\` に変換される。

返信可能ヘッダ 3：エンプティ

1秒待ってShioriEcho.GetResultを再実行する。

その他

- **戻り値：X-SSTP-PassThru-Status**: この返り値は、上記の返り値に重ね合わせることができます<br />
  もし\`End\`であれば、端末は終了する。<br />
  \`Continue\`であれば、端末は何も表示せず、次のコマンドの取得に進みます。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event-ex/app-ghost-terminal/index.md

---

## 補足

<!-- source: list/shiori-event-ex/app-ghost-terminal/note-2.md -->
**分類:** SHIORI Event（外部）

### 書式

`補足`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

<br />

---

## その他

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event-ex/app-ghost-terminal/index.md

---

## ShioriEcho.TabPress

<!-- source: list/shiori-event-ex/app-ghost-terminal/ShioriEcho.TabPress.md -->
**カテゴリ:** ゴースト開発用の対話型exe「ゴースト・ターミナル」

**分類:** SHIORI Event（外部）

### 書式

`ShioriEcho.TabPress`

### 引数・Reference

- **Reference0**: 端末で収集したコマンド。
- **Reference1**: タブを押したときにカーソルがあったコマンドの最初の文字（開始値0）。
- **Reference2**: ユーザーが最初に連続してタブを押した回数（開始値0）。
- **Reference3**: この一連のタブ補完の中で、最初にタブを押したときにカーソルがあったコマンドの最初の文字（開始値0）。

### 説明

コマンドは、タブでイベントを完了させます。

- **戻り値（オプション）：X-SSTP-PassThru-Command**: コマンドをこの内容で置き換える。
- **戻り値（オプション）：X-SSTP-PassThru-InsertIndex**: カーソルをこの位置に移動させる（提供されない場合は変更しない）。
- **戻り値（オプション）：X-SSTP-PassThru-OldInsertIndex**: 後続の \`Reference3\` をこの内容に更新し、この一連のタブコンプリートが終了するまで有効とする（提供されない場合は変更しない）。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event-ex/app-ghost-terminal/index.md

---

## ShioriEcho.CommandUpdate

<!-- source: list/shiori-event-ex/app-ghost-terminal/ShioriEcho.CommandUpdate.md -->
**カテゴリ:** ゴースト開発用の対話型exe「ゴースト・ターミナル」

**分類:** SHIORI Event（外部）

### 書式

`ShioriEcho.CommandUpdate`

### 引数・Reference

- **Reference0**: 端末で収集したコマンド

### 説明

コマンド更新時のイベント

- **戻り値（オプション）：X-SSTP-PassThru-CommandForDisplay**: 表示されているコマンドをこの内容に置き換えます。<br />
  ゴーストはこのイベントを利用して、パスワード入力時のマスク、通常読み上げ時のシンタックスハイライトなどの機能を実装することができます。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event-ex/app-ghost-terminal/index.md

---

## ShioriEcho.CommandPrompt

<!-- source: list/shiori-event-ex/app-ghost-terminal/ShioriEcho.CommandPrompt.md -->
**カテゴリ:** ゴースト開発用の対話型exe「ゴースト・ターミナル」

**分類:** SHIORI Event（外部）

### 書式

`ShioriEcho.CommandPrompt`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

コマンドプロンプトが更新されたときのイベント

- **戻り値（オプション）：X-SSTP-PassThru-Prompt**: 表示されているコマンドプロンプトをこの内容で置き換える<br />
  ゴーストはこのイベントでコマンドプロンプトを動的に変更することができます。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event-ex/app-ghost-terminal/index.md

---

## ShioriEcho.CommandComplete

<!-- source: list/shiori-event-ex/app-ghost-terminal/ShioriEcho.CommandComplete.md -->
**カテゴリ:** ゴースト開発用の対話型exe「ゴースト・ターミナル」

**分類:** SHIORI Event（外部）

### 書式

`ShioriEcho.CommandComplete`

### 引数・Reference

- **Reference0**: 端末が収集したコマンド
- **Reference1**: カーソルがある位置で \`→\` を押したときのコマンドの最初の文字（開始値は0）。

### 説明

ユーザーがコマンドラインの右端にある \`→\` を押したときのイベント

- **戻り値（オプション）：X-SSTP-PassThru-Command**: コマンドをこの内容で置き換える。<br />
  ゴーストは、このイベントでコマンドをオートコンプリートすることができます。
- **戻り値（オプション）：X-SSTP-PassThru-InsertIndex**: カーソルをこの位置に移動させる（提供されない場合はそのままにする）。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event-ex/app-ghost-terminal/index.md

---

## 補足

<!-- source: list/shiori-event-ex/app-ghost-terminal/note-3.md -->
**分類:** SHIORI Event（外部）

### 書式

`補足`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

<br />

---

## コマンド履歴

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event-ex/app-ghost-terminal/index.md

---

## ShioriEcho.CommandHistory.New

<!-- source: list/shiori-event-ex/app-ghost-terminal/ShioriEcho.CommandHistory.New.md -->
**カテゴリ:** ゴースト開発用の対話型exe「ゴースト・ターミナル」

**分類:** SHIORI Event（外部）

### 書式

`ShioriEcho.CommandHistory.New`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

コマンドヒストリーの末尾に空のコマンドが追加されたときのイベント

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event-ex/app-ghost-terminal/index.md

---

## ShioriEcho.CommandHistory.Update

<!-- source: list/shiori-event-ex/app-ghost-terminal/ShioriEcho.CommandHistory.Update.md -->
**カテゴリ:** ゴースト開発用の対話型exe「ゴースト・ターミナル」

**分類:** SHIORI Event（外部）

### 書式

`ShioriEcho.CommandHistory.Update`

### 引数・Reference

- **Reference0**: historyコマンドの内容
- **Reference1**: 履歴コマンドのインデックス（逆順、開始値0）

### 説明

コマンドヒストリーが更新されたときのイベント

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event-ex/app-ghost-terminal/index.md

---

## ShioriEcho.CommandHistory.Get

<!-- source: list/shiori-event-ex/app-ghost-terminal/ShioriEcho.CommandHistory.Get.md -->
**カテゴリ:** ゴースト開発用の対話型exe「ゴースト・ターミナル」

**分類:** SHIORI Event（外部）

### 書式

`ShioriEcho.CommandHistory.Get`

### 引数・Reference

- **Reference0**: 履歴コマンドのインデックス（逆順、開始値0）

### 説明

コマンドヒストリーを取得したときのイベント

- **戻り値（オプション）：X-SSTP-PassThru-Command**: コマンドをこの内容で置き換える

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event-ex/app-ghost-terminal/index.md

---

## ShioriEcho.CommandHistory.ForwardIndex

<!-- source: list/shiori-event-ex/app-ghost-terminal/ShioriEcho.CommandHistory.ForwardIndex.md -->
**カテゴリ:** ゴースト開発用の対話型exe「ゴースト・ターミナル」

**分類:** SHIORI Event（外部）

### 書式

`ShioriEcho.CommandHistory.ForwardIndex`

### 引数・Reference

- **Reference0**: 履歴コマンドのインデックス（逆順、開始値0）
- **Reference1**: \`index\`の値上がりが予想される量。

### 説明

ユーザが \`↑\` を押したときにインデックスが更新されるときのイベント

- **戻り値（オプション）：X-SSTP-PassThru-Index**: インデックスをこの値に更新する

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event-ex/app-ghost-terminal/index.md

---

## OnElinAllyCondition

<!-- source: list/shiori-event-ex/app-elin/OnElinAllyCondition.md -->
**カテゴリ:** アプリ「Elin」

**分類:** SHIORI Event（外部）

### 書式

`OnElinAllyCondition`

### 引数・Reference

- **Reference0**: ペットの名前
- **Reference1**: 状態異常の名前

### 説明

ペットが何らかの状態異常にかかると発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event-ex/app-elin/index.md

---

## OnElinAllyDead

<!-- source: list/shiori-event-ex/app-elin/OnElinAllyDead.md -->
**カテゴリ:** アプリ「Elin」

**分類:** SHIORI Event（外部）

### 書式

`OnElinAllyDead`

### 引数・Reference

- **Reference0**: ペットの名前
- **Reference1**: 死因
- **Reference2**: (存在すれば)ペットを殺したNPCの名前

### 説明

ペットが死ぬと発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event-ex/app-elin/index.md

---

## OnElinCatchFish

<!-- source: list/shiori-event-ex/app-elin/OnElinCatchFish.md -->
**カテゴリ:** アプリ「Elin」

**分類:** SHIORI Event（外部）

### 書式

`OnElinCatchFish`

### 引数・Reference

- **Reference0**: 釣り上げたアイテムの名前

### 説明

何かを釣り上げると発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event-ex/app-elin/index.md

---

## OnElinMapCharaGenerate

<!-- source: list/shiori-event-ex/app-elin/OnElinMapCharaGenerate.md -->
**カテゴリ:** アプリ「Elin」

**分類:** SHIORI Event（外部）

### 書式

`OnElinMapCharaGenerate`

### 引数・Reference

- **Reference0**: 敵NPCの情報
- **Reference1**: 中立NPCの情報
- **Reference2**: 友好NPCの情報
- **Reference3**: 味方NPCの情報

### 説明

NPCが生成されると発生。Reference0-3のいずれかが値を持つ。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event-ex/app-elin/index.md

---

## OnElinMapEnter

<!-- source: list/shiori-event-ex/app-elin/OnElinMapEnter.md -->
**カテゴリ:** アプリ「Elin」

**分類:** SHIORI Event（外部）

### 書式

`OnElinMapEnter`

### 引数・Reference

- **Reference0**: マップの名前
- **Reference1**: 敵NPCの情報
- **Reference2**: 中立NPCの情報
- **Reference3**: 友好NPCの情報
- **Reference4**: 味方NPCの情報
- **Reference5**: 床に落ちている/設置されているアイテムの情報
- **Reference6**: 街かどうか
- **Reference7**: ネフィアかどうか
- **Reference8**: PCの所有物件(?)かどうか
- **Reference9**: 固定ネフィアかどうか
- **Reference10**: 何も無いフィールドマップかどうか

### 説明

マップに入ると発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event-ex/app-elin/index.md

---

## OnElinMapItemGenerate

<!-- source: list/shiori-event-ex/app-elin/OnElinMapItemGenerate.md -->
**カテゴリ:** アプリ「Elin」

**分類:** SHIORI Event（外部）

### 書式

`OnElinMapItemGenerate`

### 引数・Reference

- **Reference0**: アイテムの情報

### 説明

宝箱が生成されたとき等に発生

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event-ex/app-elin/index.md

---

## OnElinPCCondition

<!-- source: list/shiori-event-ex/app-elin/OnElinPCCondition.md -->
**カテゴリ:** アプリ「Elin」

**分類:** SHIORI Event（外部）

### 書式

`OnElinPCCondition`

### 引数・Reference

- **Reference0**: 状態異常の名前

### 説明

PCが状態異常にかかると発生

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event-ex/app-elin/index.md

---

## OnElinPCDead

<!-- source: list/shiori-event-ex/app-elin/OnElinPCDead.md -->
**カテゴリ:** アプリ「Elin」

**分類:** SHIORI Event（外部）

### 書式

`OnElinPCDead`

### 引数・Reference

- **Reference0**: PCの名前
- **Reference1**: 死因
- **Reference2**: (存在すれば)PCを殺したNPCの名前

### 説明

PCが死ぬと発生

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event-ex/app-elin/index.md

---

## OnElinTarget

<!-- source: list/shiori-event-ex/app-elin/OnElinTarget.md -->
**カテゴリ:** アプリ「Elin」

**分類:** SHIORI Event（外部）

### 書式

`OnElinTarget`

### 引数・Reference

- **Reference0**: ターゲッティングしたNPCの名前

### 説明

NPCにShift+Fでターゲッティングすると発生

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event-ex/app-elin/index.md

---

## 補足

<!-- source: list/shiori-event-ex/app-elin/note-1.md -->
**分類:** SHIORI Event（外部）

### 書式

`補足`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

## キャラクターとアイテムの情報

## アイテムの情報

アイテムはバイト値1で区切られている。例：土0x01金塊0x01鉄のつるはし0x01…

## キャラクターの情報

1キャラクターはキャラクターの名前と持っているアイテムがバイト値1で区切られており、さらにキャラクター毎にバイト値2で区切られている。例：イーク0x02銅の短剣0x01ゴブリン0x02紙の大剣0x02珊瑚の軽外套0x01侍…

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event-ex/app-elin/index.md

---

## OnMusicPlayer.SongInfo

<!-- source: list/shiori-event-ex/app-music-player/OnMusicPlayer.SongInfo.md -->
**カテゴリ:** Music player通知イベント

**分類:** SHIORI Event（外部）

### 書式

`OnMusicPlayer.SongInfo`

### 引数・Reference

- **Reference0**: イベントを送ったゴーストのsakura名。
- **Reference1**: 現在読み込まれている曲のファイルパス。曲が読み込まれていなければ空。
- **Reference2**: 現在読み込まれている曲のプレイリスト内の番号。曲が読み込まれていない場合は-1。曲がプレイリストから削除されたあとも再生が続いているなど、一部の状況でも-1になる。
- **Reference3**: 再生状態。停止中は0、再生中は1、一時停止中は2。
- **Reference4**: 現在の音量。0〜100。
- **Reference5**: 現在の再生速度。通常は0〜400。実装によっては400を超える速度を使えるものもある。
- **Reference6**: 現在の左右バランス。-100が完全に左、0が中央、100が完全に右。
- **Reference7**: 再生モード。数値は次のモードに対応する。 - 0 - プレイリストをループ - 1 - シャッフルしてループ - 2 - 1曲をループ - 3 - 1曲だけ再生 - 4 - ランダム
- **Reference8**: 再生を止めるための特別なフラグ。"stop after playback"は現在の曲が終わったときに、"stop after playlist"は現在のプレイリストが終わったときに再生を止めることを表す（「プレイリストをループ」と「シャッフルしてループ」のどちらのモードでも該当する）。どちらのフラグも設定されていなければ空。
- **Reference9**: 現在のプレイリストの曲数。

### 説明

音楽プレーヤーの内部状態に関する情報を、起動中のすべてのゴーストに通知する。*\[NOTIFY\]*<br />
実装はゴースト側で追加・更新されるため、古いバージョンを使っていて、Referenceが少ないゴーストもある。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event-ex/app-music-player/index.md

---

## OnApplicationBoot

<!-- source: list/shiori-event-ex/app-common/OnApplicationBoot.md -->
**カテゴリ:** 外部アプリ汎用イベント

**分類:** SHIORI Event（外部）

**対応:** Materia / SSP / CROW

### 書式

`OnApplicationBoot`

### 引数・Reference

- **Reference0**: アプリケーション名。
- **Reference1**: アプリケーションの情報。

### 説明

外部アプリケーションが起動した際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event-ex/app-common/index.md

---

## OnApplicationClose

<!-- source: list/shiori-event-ex/app-common/OnApplicationClose.md -->
**カテゴリ:** 外部アプリ汎用イベント

**分類:** SHIORI Event（外部）

**対応:** Materia / SSP / CROW

### 書式

`OnApplicationClose`

### 引数・Reference

- **Reference0**: アプリケーション名。
- **Reference1**: アプリケーションの情報。

### 説明

外部アプリケーションが終了した際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event-ex/app-common/index.md

---

## OnApplicationExist

<!-- source: list/shiori-event-ex/app-common/OnApplicationExist.md -->
**カテゴリ:** 外部アプリ汎用イベント

**分類:** SHIORI Event（外部）

**対応:** Materia / SSP / CROW

### 書式

`OnApplicationExist`

### 引数・Reference

- **Reference0**: アプリケーション名。
- **Reference1**: アプリケーションの情報。

### 説明

外部アプリケーションの存在を通知された際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event-ex/app-common/index.md

---

## OnApplicationVersion

<!-- source: list/shiori-event-ex/app-common/OnApplicationVersion.md -->
**カテゴリ:** 外部アプリ汎用イベント

**分類:** SHIORI Event（外部）

**対応:** Materia / SSP / CROW

### 書式

`OnApplicationVersion`

### 引数・Reference

- **Reference0**: アプリケーション名。
- **Reference1**: アプリケーションの情報。
- **Reference2**: バージョン番号。
- **Reference3**: 著作権。
- **Reference4**: 開発元のURL。

### 説明

外部アプリケーションのバージョン情報を通知された際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event-ex/app-common/index.md

---

## OnApplicationOperationFinish

<!-- source: list/shiori-event-ex/app-common/OnApplicationOperationFinish.md -->
**カテゴリ:** 外部アプリ汎用イベント

**分類:** SHIORI Event（外部）

**対応:** Materia / SSP / CROW

### 書式

`OnApplicationOperationFinish`

### 引数・Reference

- **Reference0**: アプリケーション名。
- **Reference1**: 処理の内容。
- **Reference2**: 処理の対象。

### 説明

外部アプリケーションか何らかの処理が完了した際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event-ex/app-common/index.md

---

## OnApplicationFileOpen

<!-- source: list/shiori-event-ex/app-common/OnApplicationFileOpen.md -->
**カテゴリ:** 外部アプリ汎用イベント

**分類:** SHIORI Event（外部）

**対応:** Materia / SSP / CROW

### 書式

`OnApplicationFileOpen`

### 引数・Reference

- **Reference0**: アプリケーション名。
- **Reference1**: ファイルのフルパス。

### 説明

外部アプリケーションがドキュメントファイルを開いた際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event-ex/app-common/index.md

---

## OnWebsiteUpdateNotify

<!-- source: list/shiori-event-ex/app-common/OnWebsiteUpdateNotify.md -->
**カテゴリ:** 外部アプリ汎用イベント

**分類:** SHIORI Event（外部）

**対応:** Materia / SSP / CROW

### 書式

`OnWebsiteUpdateNotify`

### 引数・Reference

- **Reference0**: ウェブサイト名。
- **Reference1**: 最終更新日時。
- **Reference2**: 更新内容。

### 説明

ウェブサイトの更新・新着情報を通知された際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event-ex/app-common/index.md

---

## OnUkadocScriptExample

<!-- source: list/shiori-event-ex/ukadoc/OnUkadocScriptExample.md -->
**カテゴリ:** UKADOC

**分類:** SHIORI Event（外部）

### 書式

`OnUkadocScriptExample`

### 引数・Reference

- **Reference0**: 実行するスクリプト。

### 説明

UkadocのSakuraScript Listにあるサンプルスクリプトを実行した際に発生。<br />
このイベントを実装する場合は、危険なSakuraScriptタグを自分でエスケープする必要があることに注意。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event-ex/ukadoc/index.md

---

