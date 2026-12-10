# PLUGIN Event

出典: UKADOC project「UKADOC」 https://ukatech.shillest.net/ukadoc-spec/ (各ページの Markdown 原稿)。ライセンスは CC BY 4.0 https://creativecommons.org/licenses/by/4.0/deed.ja です。原著作者は UKADOC project です。

原稿範囲: `list/plugin-event/`（19 項目）。項目は原稿の目次順です。各項目の末尾に原稿パスを示すコメントがあります。

## version

<!-- source: list/plugin-event/plugin-event/version.md -->
**カテゴリ:** PLUGIN Event

**分類:** PLUGIN Event

**対応:** SSP

### 書式

`version`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

プラグインのロード直後に発生。<br />
プラグインはこのイベントに対し、Valueヘッダでプラグインのバージョン情報を返却する。<br />
Charsetヘッダで文字コードを指定すると、以後のリクエストに用いる文字コードを指定可能（規定値Shift_JIS）。<br />
他のイベントとレスポンス形式が異なる事に注意。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/plugin-event/plugin-event/index.md

---

## installedplugin

<!-- source: list/plugin-event/plugin-event/installedplugin.md -->
**カテゴリ:** PLUGIN Event

**分類:** PLUGIN Event

**対応:** SSP

### 書式

`installedplugin`

### 引数・Reference

- **Reference\**: *: バイト値1区切りで、プラグイン名,プラグインID

### 説明

インストール済プラグインを列挙して通知。*\[NOTIFY\]*

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/plugin-event/plugin-event/index.md

---

## installedghostname

<!-- source: list/plugin-event/plugin-event/installedghostname.md -->
**カテゴリ:** PLUGIN Event

**分類:** PLUGIN Event

**対応:** SSP

### 書式

`installedghostname`

### 引数・Reference

- **Reference0**: バイト値1区切りのゴースト名のリスト
- **Reference1**: バイト値1区切りの`\0`名のリスト
- **Reference2**: バイト値1区切りの`\1`名のリスト

### 説明

インストール済ゴーストを列挙して通知。*\[NOTIFY\]*

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/plugin-event/plugin-event/index.md

---

## installedballoonname

<!-- source: list/plugin-event/plugin-event/installedballoonname.md -->
**カテゴリ:** PLUGIN Event

**分類:** PLUGIN Event

**対応:** SSP

### 書式

`installedballoonname`

### 引数・Reference

- **Reference0**: バイト値1区切りのバルーン名のリスト

### 説明

インストール済バルーンを列挙して通知。*\[NOTIFY\]*

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/plugin-event/plugin-event/index.md

---

## ghostpathlist

<!-- source: list/plugin-event/plugin-event/ghostpathlist.md -->
**カテゴリ:** PLUGIN Event

**分類:** PLUGIN Event

**対応:** SSP

### 書式

`ghostpathlist`

### 引数・Reference

- **Reference\**: *: 読み込んでいるゴーストフォルダのフルパス。<br /> 複数フォルダが指定されている場合Reference1以降もありうる。

### 説明

読み込んでいるゴーストフォルダのパス。*\[NOTIFY\]*

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/plugin-event/plugin-event/index.md

---

## balloonpathlist

<!-- source: list/plugin-event/plugin-event/balloonpathlist.md -->
**カテゴリ:** PLUGIN Event

**分類:** PLUGIN Event

**対応:** SSP

### 書式

`balloonpathlist`

### 引数・Reference

- **Reference0**: 読み込んでいるバルーンフォルダのフルパス。

### 説明

読み込んでいるバルーンフォルダのパス。*\[NOTIFY\]*

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/plugin-event/plugin-event/index.md

---

## headlinepathlist

<!-- source: list/plugin-event/plugin-event/headlinepathlist.md -->
**カテゴリ:** PLUGIN Event

**分類:** PLUGIN Event

**対応:** SSP

### 書式

`headlinepathlist`

### 引数・Reference

- **Reference\**: *: 読み込んでいるヘッドラインフォルダのフルパス。

### 説明

読み込んでいるヘッドラインフォルダのパス。*\[NOTIFY\]*

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/plugin-event/plugin-event/index.md

---

## pluginpathlist

<!-- source: list/plugin-event/plugin-event/pluginpathlist.md -->
**カテゴリ:** PLUGIN Event

**分類:** PLUGIN Event

**対応:** SSP

### 書式

`pluginpathlist`

### 引数・Reference

- **Reference\**: *: 読み込んでいるプラグインフォルダのフルパス。

### 説明

読み込んでいるプラグインフォルダのパス。*\[NOTIFY\]*

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/plugin-event/plugin-event/index.md

---

## OnSecondChange

<!-- source: list/plugin-event/plugin-event/OnSecondChange.md -->
**カテゴリ:** PLUGIN Event

**分類:** PLUGIN Event

**対応:** SSP

### 書式

`OnSecondChange`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

秒経過で発生。<br />
何秒ごとに通知されるかは、descript.txtの[secondchangeintervalで設定可能。](../../../descript/plugin/descript-txt/secondchangeinterval.md)

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/plugin/descript-txt/secondchangeinterval.md](descript/plugin/descript-txt/secondchangeinterval.md)

- 目次: list/plugin-event/plugin-event/index.md

---

## OnOtherGhostTalk

<!-- source: list/plugin-event/plugin-event/OnOtherGhostTalk.md -->
**カテゴリ:** PLUGIN Event

**分類:** PLUGIN Event

**対応:** SSP

### 書式

`OnOtherGhostTalk`

### 引数・Reference

- **Reference0**: ゴースト名。
- **Reference1**: ゴーストの本体側名。
- **Reference2**: トークを中断した場合、break。<br /> コミュニケートの場合、communicate。<br /> SSTP SENDの場合、sstp-send。<br /> Owned SSTPの場合、owned。<br /> 非ローカルSSTPの場合、remote。<br /> トランスレートしない指定の場合、notranslate<br /> プラグインからのスクリプトの場合、plugin-script<br /> プラグインからのイベント反応の場合、plugin-event<br /> 該当するものがカンマ区切りで返る。
- **Reference3**: ゴーストの話したイベントID。
- **Reference4**: ゴーストの話した内容のスクリプト。
- **Reference5**: バイト値1区切りのゴーストに渡されたReference。

### 説明

ゴーストが話した際に発生。<br />
descript.txtの[otherghosttalkで設定可能。](../../../descript/plugin/descript-txt/otherghosttalk.md)

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/plugin/descript-txt/otherghosttalk.md](descript/plugin/descript-txt/otherghosttalk.md)

- 目次: list/plugin-event/plugin-event/index.md

---

## OnGhostBoot

<!-- source: list/plugin-event/plugin-event/OnGhostBoot.md -->
**カテゴリ:** PLUGIN Event

**分類:** PLUGIN Event

**対応:** SSP

### 書式

`OnGhostBoot`

### 引数・Reference

- **Reference0**: バイト値1区切りで、起動したゴーストの`\0`以降各キャラクターウィンドウのHWND。<br /> 未構築の場合等、0が入る場合がある。
- **Reference1**: 起動したゴースト名。
- **Reference2**: 起動したゴーストの現在のシェル名。
- **Reference3**: 起動したゴーストのID (Owned SSTPで送られるものと同じ）。
- **Reference4**: 起動したゴーストのフルパス。

### 説明

ゴースト起動時に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/plugin-event/plugin-event/index.md

---

## OnGhostExit

<!-- source: list/plugin-event/plugin-event/OnGhostExit.md -->
**カテゴリ:** PLUGIN Event

**分類:** PLUGIN Event

**対応:** SSP

### 書式

`OnGhostExit`

### 引数・Reference

- **Reference0**: バイト値1区切りで、終了したゴーストの`\0`以降各キャラクターウィンドウのHWND。<br /> 未構築の場合等、0が入る場合がある。
- **Reference1**: 終了したゴースト名。
- **Reference2**: 終了したゴーストの現在のシェル名。
- **Reference3**: 終了したゴーストのID (Owned SSTPで送られるものと同じ）。
- **Reference4**: 終了したゴーストのフルパス。

### 説明

ゴースト終了時に発生。*\[NOTIFY\]*

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/plugin-event/plugin-event/index.md

---

## OnGhostInfoUpdate

<!-- source: list/plugin-event/plugin-event/OnGhostInfoUpdate.md -->
**カテゴリ:** PLUGIN Event

**分類:** PLUGIN Event

**対応:** SSP

### 書式

`OnGhostInfoUpdate`

### 引数・Reference

- **Reference0**: バイト値1区切りで、変更があったゴーストの`\0`以降各キャラクターウィンドウのHWND。<br /> 未構築の場合等、0が入る場合がある。
- **Reference1**: 変更があったゴースト名。
- **Reference2**: 変更があったゴーストの現在のシェル名。
- **Reference3**: 変更があったゴーストのID (Owned SSTPで送られるものと同じ）。
- **Reference4**: 変更があったゴーストのフルパス。

### 説明

ゴーストの情報が変更されたときに発生。<br />
ロード時にも発生する事がある。*\[NOTIFY\]*

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/plugin-event/plugin-event/index.md

---

## OnMenuExec

<!-- source: list/plugin-event/plugin-event/OnMenuExec.md -->
**カテゴリ:** PLUGIN Event

**分類:** PLUGIN Event

**対応:** SSP

### 書式

`OnMenuExec`

### 引数・Reference

- **Reference0**: バイト値1区切りで、プラグインを呼び出したゴーストの`\0`以降各キャラクターウィンドウのHWND。<br /> 未構築の場合等、0が入る場合がある。
- **Reference1**: プラグインを呼び出したゴースト名。
- **Reference2**: プラグインを呼び出したゴーストの現在のシェル名。
- **Reference3**: プラグインを呼び出したゴーストのID (Owned SSTPで送られるものと同じ）。
- **Reference4**: プラグインを呼び出したゴーストのフルパス。

### 説明

オーナードローメニューからプラグインが実行された際に発生。<br />
何らかのリアクション推奨。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/plugin-event/plugin-event/index.md

---

## OnInstallComplete

<!-- source: list/plugin-event/plugin-event/OnInstallComplete.md -->
**カテゴリ:** PLUGIN Event

**分類:** PLUGIN Event

**対応:** SSP

### 書式

`OnInstallComplete`

### 引数・Reference

- **Reference0**: バイト値1区切りで、インストールタイプ。
- **Reference1**: バイト値1区切りで、インストールされたものの名前。
- **Reference2**: バイト値1区切りで、インストールされたもののフルパス。

### 説明

何かのインストールが完了した際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/plugin-event/plugin-event/index.md

---

## OnChoiceSelect(Ex)/OnAnchorSelect(Ex)/\q等に指定された任意名イベント

<!-- source: list/plugin-event/plugin-event/OnChoiceSelect-Ex-OnAnchorSelect-Ex-q.md -->
**カテゴリ:** PLUGIN Event

**分類:** PLUGIN Event

**対応:** SSP

### 書式

`OnChoiceSelect(Ex)/OnAnchorSelect(Ex)/\q等に指定された任意名イベント`

### 引数・Reference

- **Reference\**: *: 発生した選択肢・アンカー系SHIORI EventのReference。

### 説明

選択肢・アンカー選択時に発生するSHIORI Eventのプラグイン側フック。<br />
プラグインがゴーストに送信したスクリプトおよび、プラグインがゴーストに通知したイベントに対してゴーストから返信されたスクリプトに、選択肢・アンカー系のさくらスクリプトタグが含まれる場合、その一回に限って選択肢・アンカー選択時にSHIORI側に通知されるのと同じイベントが、プラグイン側にも横流し通知される。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/plugin-event/plugin-event/index.md

---

## \![raiseplugin]および\![notifyplugin]に指定された任意名イベント

<!-- source: list/plugin-event/plugin-event/bang-raiseplugin-bang-notifyplugin.md -->
**カテゴリ:** PLUGIN Event

**分類:** PLUGIN Event

**対応:** SSP

### 書式

`\![raiseplugin]および\![notifyplugin]に指定された任意名イベント`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `raiseplugin`

各要素の意味は「説明」を参照してください。

- **Reference\**: *: 指定された任意の引数。

### 説明

[`\![raiseplugin]`](../../sakura-script/event/bang-raiseplugin-ID-r0-r1-r2.md)および[`\![notifyplugin]`](../../sakura-script/event/bang-notifyplugin-ID-r0-r1-r2.md)の実行で発生。<br />
`\![notifyplugin]`の場合は*\[NOTIFY\]*

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/sakura-script/event/bang-raiseplugin-ID-r0-r1-r2.md](list/sakura-script/event/bang-raiseplugin-ID-r0-r1-r2.md)
- [list/sakura-script/event/bang-notifyplugin-ID-r0-r1-r2.md](list/sakura-script/event/bang-notifyplugin-ID-r0-r1-r2.md)

- 目次: list/plugin-event/plugin-event/index.md

---

## property.get

<!-- source: list/plugin-event/plugin-event/property.get.md -->
**カテゴリ:** PLUGIN Event

**分類:** PLUGIN Event

**対応:** SSP 2.7.85

### 書式

`property.get`

### 引数・Reference

- **Reference0**: 拡張プロパティの名前。

### 説明

[pluginlist(プラグイン名/パス/ID).ext](../../propertysystem/property-system/pluginlist-ID-.ext.md)による拡張プロパティ取得時に発生。<br />
取得できたプロパティの値を返す。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/propertysystem/property-system/pluginlist-ID-.ext.md](list/propertysystem/property-system/pluginlist-ID-.ext.md)

- 目次: list/plugin-event/plugin-event/index.md

---

## property.set

<!-- source: list/plugin-event/plugin-event/property.set.md -->
**カテゴリ:** PLUGIN Event

**分類:** PLUGIN Event

**対応:** SSP 2.7.85

### 書式

`property.set`

### 引数・Reference

- **Reference0**: 拡張プロパティの名前。
- **Reference1**: 設定すべき値。

### 説明

[pluginlist(プラグイン名/パス/ID).ext](../../propertysystem/property-system/pluginlist-ID-.ext.md)による拡張プロパティ設定時に発生。<br />
成功時204、失敗時適切なステータスコードを返す。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/propertysystem/property-system/pluginlist-ID-.ext.md](list/propertysystem/property-system/pluginlist-ID-.ext.md)

- 目次: list/plugin-event/plugin-event/index.md

---

