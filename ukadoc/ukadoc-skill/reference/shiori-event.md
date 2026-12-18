# SHIORI Event

出典: UKADOC project「UKADOC」 https://ukatech.shillest.net/ukadoc-spec/ (各ページの Markdown 原稿)。ライセンスは CC BY 4.0 https://creativecommons.org/licenses/by/4.0/deed.ja です。原著作者は UKADOC project です。

原稿範囲: `list/shiori-event/`（335 項目）。項目は原稿の目次順です。各項目の末尾に原稿パスを示すコメントがあります。

## このページの書式について

<!-- source: list/shiori-event/caption_format.md -->
**分類:** SHIORI Event

### 書式

`このページの書式について`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

このページでは、SHIORI/3.0および3.1（SSP拡張定義）において発行されるSHIORI Eventの各IDについての解説しています。<br />
ここに載っていないイベントについては、[SHIORI Resource](../shiori-resource/index.md)または[外部からのSHIORI Event](../shiori-event-ex/index.md)のページにある可能性があります。

SHIORI Event自体についての解説が必要な場合は、「[補足: SHIORI Eventとは](../../memo/shiori-event.md)」のページを参考にしてください。

## Reference一覧について

ReferenceがあるSHIORI Eventについては、それぞれReferenceの一覧が設けられています。<br />
もしReferenceの番号部分が「\*」となっている場合、それは不定数のReferenceである事を意味します。<br />
すなわち、そのReferenceは*動作環境によって数が異なるものを扱っているために番号が不定*であり、またその不定数のReferenceは*全て同じ形式の内容*だということです。<br />
この場合でもReferenceには0から始まる通し番号が与えられる原則は変わらないので、例えばReference一覧に番号が\*のものしかない場合は、0から不定の番号まで同じ形式のReferenceが（その環境に応じた数だけ）並び、もし一覧にReference2までがあってその次の行がReference\*ならば、3から不定の番号まで同じ形式のReferenceが並びます。

## \[NOTIFY\]表示について

説明文中に*\[NOTIFY\]*と記載があるSHIORI Eventは、普通NOTIFYコマンドで発行されます。<br />
何も記載がない場合は普通GETコマンドで発行されます。

### 使用例

原稿に記述例はありません。

### 関連項目

- [memo/shiori-event.md](memo/shiori-event.md)

- 目次: list/shiori-event/index.md

---

## OnFirstBoot

<!-- source: list/shiori-event/boot-close-change/OnFirstBoot.md -->
**カテゴリ:** 起動・終了・切り替えイベント

**分類:** SHIORI Event

**対応:** Materia / SSP / CROW / Ninix

### 書式

`OnFirstBoot`

### 引数・Reference

- **Reference0**: vanishされた回数。

### 説明

初回起動した際に発生。<br />
SSPでは、このイベントにスクリプトが返されなかった（204）場合、続けて[OnBoot](OnBoot.md)が発生する。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event/boot-close-change/OnBoot.md](list/shiori-event/boot-close-change/OnBoot.md)

- 目次: list/shiori-event/boot-close-change/index.md

---

## OnBoot

<!-- source: list/shiori-event/boot-close-change/OnBoot.md -->
**カテゴリ:** 起動・終了・切り替えイベント

**分類:** SHIORI Event

**対応:** Materia / SSP / CROW / Ninix

### 書式

`OnBoot`

### 引数・Reference

- **Reference0**: 起動時のシェル名。
- **Reference6**: ※MATERIA、SSPのみ　前回の処理中で落ちた時にhalt。
- **Reference7**: ※MATERIA、SSPのみ　前回の処理中で落ちたゴースト名 。

### 説明

起動した際に発生。<br />
SSPでは、[OnGhostChanged](OnGhostChanged.md)、[OnGhostCalled](OnGhostCalled.md)、[OnFirstBoot](OnFirstBoot.md)、[OnVanished](../vanish/OnVanished.md)に対してスクリプトが返されなかった（204）場合、続けてこのイベントが発生する。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event/boot-close-change/OnGhostChanged.md](list/shiori-event/boot-close-change/OnGhostChanged.md)
- [list/shiori-event/boot-close-change/OnGhostCalled.md](list/shiori-event/boot-close-change/OnGhostCalled.md)
- [list/shiori-event/boot-close-change/OnFirstBoot.md](list/shiori-event/boot-close-change/OnFirstBoot.md)
- [list/shiori-event/vanish/OnVanished.md](list/shiori-event/vanish/OnVanished.md)

- 目次: list/shiori-event/boot-close-change/index.md

---

## OnClose

<!-- source: list/shiori-event/boot-close-change/OnClose.md -->
**カテゴリ:** 起動・終了・切り替えイベント

**分類:** SHIORI Event

**対応:** Materia / SSP / CROW / Ninix

### 書式

`OnClose`

### 引数・Reference

- **Reference0**: ※SSPのみ　終了理由。<br /> ユーザーが終了した場合、user<br /> シャットダウンした場合、systemが返される。
- **Reference1**: ※SSPのみ　終了操作したメニューが属するキャラクターのスコープ番号。popupmenu.typeに影響される。(本体側0,相方1...)
- **Reference2**: ※SSPのみ　終了操作したウインドウのキャラクターのスコープ番号。popupmenu.typeに影響されない。(本体側0,相方1...)

### 説明

終了が指示された際に発生。<br />
SSPでは、[OnGhostChanging](OnGhostChanging.md)、[OnCloseAll](OnCloseAll.md)に対してスクリプトが返されなかった（204）場合、続けてこのイベントが発生する。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event/boot-close-change/OnGhostChanging.md](list/shiori-event/boot-close-change/OnGhostChanging.md)
- [list/shiori-event/boot-close-change/OnCloseAll.md](list/shiori-event/boot-close-change/OnCloseAll.md)

- 目次: list/shiori-event/boot-close-change/index.md

---

## OnCloseAll

<!-- source: list/shiori-event/boot-close-change/OnCloseAll.md -->
**カテゴリ:** 起動・終了・切り替えイベント

**分類:** SHIORI Event

**対応:** SSP / Ninix

### 書式

`OnCloseAll`

### 引数・Reference

- **Reference0**: ※SSPのみ　終了理由。<br /> ユーザーが終了した場合、user<br /> シャットダウンした場合、systemが返される。
- **Reference1**: ※SSPのみ　終了操作したメニューが属するキャラクターのスコープ番号。popupmenu.typeに影響される。(本体側0,相方1...)
- **Reference2**: ※SSPのみ　終了操作したウインドウのキャラクターのスコープ番号。popupmenu.typeに影響されない。(本体側0,相方1...)

### 説明

SSP自体が終了する際に発生。<br />
オーナードローメニューの「すべて終了」が指示された場合の他、唯一起動中のゴーストにおいて「終了」が指示された場合、およびOSのシャットダウンに伴いSSPが終了する場合にも発生する。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/boot-close-change/index.md

---

## OnGhostChanged

<!-- source: list/shiori-event/boot-close-change/OnGhostChanged.md -->
**カテゴリ:** 起動・終了・切り替えイベント

**分類:** SHIORI Event

**対応:** Materia / SSP / CROW / Ninix

### 書式

`OnGhostChanged`

### 引数・Reference

- **Reference0**: 直前のゴーストの本体側の名前。
- **Reference1**: 直前のゴーストの切り替え時のスクリプト。
- **Reference2**: 直前のゴーストの名前。 \[SSPのみ\]
- **Reference3**: 直前のゴーストのパス（ファイルの場所）。 \[SSPのみ\]
- **Reference7**: *切り替わったゴーストの*シェル名。 \[SSPのみ\]

### 説明

他のゴーストから自ゴーストに切り替えられた際に発生。<br />
SSPでは、このイベントにスクリプトが返されなかった（204）場合、続けて[OnBoot](OnBoot.md)が発生する。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event/boot-close-change/OnBoot.md](list/shiori-event/boot-close-change/OnBoot.md)

- 目次: list/shiori-event/boot-close-change/index.md

---

## OnGhostChanging

<!-- source: list/shiori-event/boot-close-change/OnGhostChanging.md -->
**カテゴリ:** 起動・終了・切り替えイベント

**分類:** SHIORI Event

**対応:** Materia / SSP / CROW / Ninix

### 書式

`OnGhostChanging`

### 引数・Reference

- **Reference0**: 切り替わるゴーストの本体側の名前。
- **Reference1**: 手動で切り替えた場合、manual<br /> システムにより切り替えられた場合、automatic<br /> が返される。
- **Reference2**: 切り替わるゴーストの名前。\[SSPのみ\]
- **Reference3**: 切り替わるゴーストのパス。\[SSPのみ\]

### 説明

他のゴーストへの切り替え指示があった際に発生。<br />
SSPでは、このイベントにスクリプトが返されなかった（204）場合、続けて[OnClose](OnClose.md)が発生する。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event/boot-close-change/OnClose.md](list/shiori-event/boot-close-change/OnClose.md)

- 目次: list/shiori-event/boot-close-change/index.md

---

## OnGhostCalled

<!-- source: list/shiori-event/boot-close-change/OnGhostCalled.md -->
**カテゴリ:** 起動・終了・切り替えイベント

**分類:** SHIORI Event

**対応:** SSP

### 書式

`OnGhostCalled`

### 引数・Reference

- **Reference0**: 呼び出したゴーストの本体側の名前。
- **Reference1**: 呼び出したゴーストの呼び出し時のスクリプト。
- **Reference2**: 呼び出したゴーストの名前。
- **Reference3**: 呼び出したゴーストのパス。
- **Reference7**: *呼び出されたゴーストの*シェル名。

### 説明

他のゴーストから呼び出された際に発生。<br />
SSPでは、このイベントにスクリプトが返されなかった（204）場合、続けて[OnBoot](OnBoot.md)が発生する。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event/boot-close-change/OnBoot.md](list/shiori-event/boot-close-change/OnBoot.md)

- 目次: list/shiori-event/boot-close-change/index.md

---

## OnGhostCalling

<!-- source: list/shiori-event/boot-close-change/OnGhostCalling.md -->
**カテゴリ:** 起動・終了・切り替えイベント

**分類:** SHIORI Event

**対応:** SSP / Ninix

### 書式

`OnGhostCalling`

### 引数・Reference

- **Reference0**: 呼び出すゴーストの本体側の名前。
- **Reference1**: 手動で切り替えた場合、manual<br /> システムにより切り替えられた場合、automatic<br /> が返される。
- **Reference2**: 呼び出すゴーストの名前。
- **Reference3**: 呼び出すゴーストのパス。

### 説明

他のゴーストの呼び出しが指示された際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/boot-close-change/index.md

---

## OnGhostCallComplete

<!-- source: list/shiori-event/boot-close-change/OnGhostCallComplete.md -->
**カテゴリ:** 起動・終了・切り替えイベント

**分類:** SHIORI Event

**対応:** SSP

### 書式

`OnGhostCallComplete`

### 引数・Reference

- **Reference0**: 呼び出したゴーストの本体側の名前。
- **Reference1**: 呼び出したゴーストの起動時のスクリプト。
- **Reference2**: 呼び出したゴーストの名前。
- **Reference7**: 呼び出したゴーストのシェル名。

### 説明

他のゴーストを呼び出し、そのゴーストが起動スクリプトを完了後発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/boot-close-change/index.md

---

## OnOtherGhostBooted

<!-- source: list/shiori-event/boot-close-change/OnOtherGhostBooted.md -->
**カテゴリ:** 起動・終了・切り替えイベント

**分類:** SHIORI Event

**対応:** SSP / Ninix

### 書式

`OnOtherGhostBooted`

### 引数・Reference

- **Reference0**: 起動したゴーストの本体側名。
- **Reference1**: 起動したゴーストの起動時のスクリプト。
- **Reference2**: 起動したゴースト名。
- **Reference7**: 起動したゴーストのシェル名。

### 説明

他のゴーストに呼び出された、他のゴーストが起動した際に発生。<br />
言い換えると、呼び出したゴーストにOnGhostCallCompleteが発生するタイミングで、無関係なゴーストに発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/boot-close-change/index.md

---

## OnOtherGhostChanged

<!-- source: list/shiori-event/boot-close-change/OnOtherGhostChanged.md -->
**カテゴリ:** 起動・終了・切り替えイベント

**分類:** SHIORI Event

**対応:** SSP / Ninix

### 書式

`OnOtherGhostChanged`

### 引数・Reference

- **Reference0**: 直前のゴーストの本体側の名前。
- **Reference1**: 切り替わったゴーストの本体側の名前。
- **Reference2**: 直前のゴーストの切り替え時のスクリプト。
- **Reference3**: 切り替わったゴーストの切り替わり時のスクリプト。
- **Reference4**: 直前のゴースト名。
- **Reference5**: 切り替わったゴースト名。
- **Reference14**: 直前のゴーストのシェル名。
- **Reference15**: 切り替わったゴーストのシェル名。

### 説明

他のゴースト間で切り替わった際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/boot-close-change/index.md

---

## OnOtherGhostClosed

<!-- source: list/shiori-event/boot-close-change/OnOtherGhostClosed.md -->
**カテゴリ:** 起動・終了・切り替えイベント

**分類:** SHIORI Event

**対応:** SSP / Ninix

### 書式

`OnOtherGhostClosed`

### 引数・Reference

- **Reference0**: 終了したゴーストの本体側の名前。
- **Reference1**: 終了したゴーストの最後のスクリプト。
- **Reference2**: 終了したゴースト名。
- **Reference7**: 終了したゴーストのシェル名。

### 説明

複数起動中、他のゴーストが終了された際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/boot-close-change/index.md

---

## OnShellChanged

<!-- source: list/shiori-event/boot-close-change/OnShellChanged.md -->
**カテゴリ:** 起動・終了・切り替えイベント

**分類:** SHIORI Event

**対応:** Materia / SSP / CROW / Ninix

### 書式

`OnShellChanged`

### 引数・Reference

- **Reference0**: 現在のシェル名。
- **Reference1**: （CROWのみ）Reference0と同じ。（SSPのみ）現在のゴースト名。
- **Reference2**: （SSPのみ）現在のシェルのパス。

### 説明

他のシェルから切り替わった際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/boot-close-change/index.md

---

## OnShellChanging

<!-- source: list/shiori-event/boot-close-change/OnShellChanging.md -->
**カテゴリ:** 起動・終了・切り替えイベント

**分類:** SHIORI Event

**対応:** Materia / SSP / CROW / Ninix

### 書式

`OnShellChanging`

### 引数・Reference

- **Reference0**: 切り替わるシェル名。
- **Reference1**: （SSPのみ）切り替わる前（現在）のシェル名。
- **Reference2**: （SSPのみ）切り替わるシェルのパス。

### 説明

他のシェルへ切り替えた際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/boot-close-change/index.md

---

## OnDressupChanged

<!-- source: list/shiori-event/boot-close-change/OnDressupChanged.md -->
**カテゴリ:** 起動・終了・切り替えイベント

**分類:** SHIORI Event

**対応:** SSP / Ninix

### 書式

`OnDressupChanged`

### 引数・Reference

- **Reference0**: 着せ替え対象のキャラクターID。
- **Reference1**: パーツの名称。
- **Reference2**: 有効になった時に1、無効になった時に0。
- **Reference3**: パーツのカテゴリ名。
- **Reference4**: スクリプトから実行された時はscript、メニューから実行された時はuser \[2.5.90～\]

### 説明

着せ替えが切替えられた際に発生する。<br />
複数回通知される場合があり、その場合は一番最後のOnDressupChangedが*\[GET\]*、それ以外が*\[NOTIFY\]*となる。<br />
このイベントの後に発生する[OnNotifyDressupInfo](../notify/OnNotifyDressupInfo.md)も参照すること。

**着せ替えフラグ変更差分が大量になった場合(今のところ100要素)この通知はスキップされる。大量変更の受け取りはOnNotifyDressupInfoを利用すること。**

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event/notify/OnNotifyDressupInfo.md](list/shiori-event/notify/OnNotifyDressupInfo.md)

- 目次: list/shiori-event/boot-close-change/index.md

---

## OnBalloonChange

<!-- source: list/shiori-event/boot-close-change/OnBalloonChange.md -->
**カテゴリ:** 起動・終了・切り替えイベント

**分類:** SHIORI Event

**対応:** SSP / Ninix

### 書式

`OnBalloonChange`

### 引数・Reference

- **Reference0**: 切り替わったバルーン名。
- **Reference1**: 切り替わったバルーンのパス。

### 説明

他のバルーンから切り替わった際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/boot-close-change/index.md

---

## OnWindowStateRestore

<!-- source: list/shiori-event/boot-close-change/OnWindowStateRestore.md -->
**カテゴリ:** 起動・終了・切り替えイベント

**分類:** SHIORI Event

**対応:** Materia / SSP / CROW / Ninix

### 書式

`OnWindowStateRestore`

### 引数・Reference

- **Reference0**: （SSPのみ）最小化された理由。<br /> system : OSからの強制的な最小化操作（タスクバーから最小化された場合を含む）<br /> script : SakuraScriptから<br /> sakuraapi : Sakura APIから<br /> user : メニュー操作

### 説明

最小化が解除された際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/boot-close-change/index.md

---

## OnWindowStateMinimize

<!-- source: list/shiori-event/boot-close-change/OnWindowStateMinimize.md -->
**カテゴリ:** 起動・終了・切り替えイベント

**分類:** SHIORI Event

**対応:** Materia / SSP / CROW / Ninix

### 書式

`OnWindowStateMinimize`

### 引数・Reference

- **Reference0**: （SSPのみ）最小化された理由。<br /> system : OSからの強制的な最小化操作（タスクバーから最小化された場合を含む）<br /> script : SakuraScriptから<br /> sakuraapi : Sakura APIから<br /> user : メニュー操作

### 説明

最小化が指示された際に発生。<br />
※SSPのみ設定で喋らせることが可能。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/boot-close-change/index.md

---

## OnFullScreenAppMinimize

<!-- source: list/shiori-event/boot-close-change/OnFullScreenAppMinimize.md -->
**カテゴリ:** 起動・終了・切り替えイベント

**分類:** SHIORI Event

**対応:** SSP

### 書式

`OnFullScreenAppMinimize`

### 引数・Reference

- **Reference0**: （SSPのみ）最小化された理由。常に fullscreen になる。

### 説明

全画面表示のアプリ起動に対するSSP最小化の際に発生。<br />
通常の最小化時に発生するOnWindowStateMinimizeに上書きされる。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/boot-close-change/index.md

---

## OnFullScreenAppRestore

<!-- source: list/shiori-event/boot-close-change/OnFullScreenAppRestore.md -->
**カテゴリ:** 起動・終了・切り替えイベント

**分類:** SHIORI Event

**対応:** SSP

### 書式

`OnFullScreenAppRestore`

### 引数・Reference

- **Reference0**: （SSPのみ）最小化された理由。常に fullscreen になる。

### 説明

全画面表示のアプリ終了に対するSSP最小化復帰の際に発生。<br />
通常の最小化復帰時に発生するOnWindowStateRestoreに上書きされる。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/boot-close-change/index.md

---

## OnVirtualDesktopChanged

<!-- source: list/shiori-event/boot-close-change/OnVirtualDesktopChanged.md -->
**カテゴリ:** 起動・終了・切り替えイベント

**分類:** SHIORI Event

**対応:** SSP

### 書式

`OnVirtualDesktopChanged`

### 引数・Reference

- **Reference0**: current：現在の仮想デスクトップとゴースト表示中のデスクトップが同じ<br /> hidden：仮想デスクトップが切り替えられ、非表示状態<br /> minimize：ウインドウが最小化されておりどの仮想デスクトップに属するかわからない
- **Reference1**: 現在の仮想デスクトップID。

### 説明

仮想デスクトップが切り替わった際に発生。<br />
現状Windows 10上でのみ有効。<br />
**実験的機能のため今後仕様が変わる可能性がある**。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/boot-close-change/index.md

---

## OnCacheSuspend

<!-- source: list/shiori-event/boot-close-change/OnCacheSuspend.md -->
**カテゴリ:** 起動・終了・切り替えイベント

**分類:** SHIORI Event

**対応:** SSP

### 書式

`OnCacheSuspend`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

ゴーストキャッシュに入った際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/boot-close-change/index.md

---

## OnCacheRestore

<!-- source: list/shiori-event/boot-close-change/OnCacheRestore.md -->
**カテゴリ:** 起動・終了・切り替えイベント

**分類:** SHIORI Event

**対応:** SSP

### 書式

`OnCacheRestore`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

ゴーストキャッシュから出た際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/boot-close-change/index.md

---

## OnInitialize

<!-- source: list/shiori-event/boot-close-change/OnInitialize.md -->
**カテゴリ:** 起動・終了・切り替えイベント

**分類:** SHIORI Event

**対応:** SSP

### 書式

`OnInitialize`

### 引数・Reference

- **Reference0**: リロード時にreload、それ以外は無し（空文字列またはReference0自体が来ない）

### 説明

起動した際に発生。*\[NOTIFY\]*

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/boot-close-change/index.md

---

## OnDestroy

<!-- source: list/shiori-event/boot-close-change/OnDestroy.md -->
**カテゴリ:** 起動・終了・切り替えイベント

**分類:** SHIORI Event

**対応:** SSP / Ninix

### 書式

`OnDestroy`

### 引数・Reference

- **Reference0**: リロード時にreload、それ以外は無し（空文字列またはReference0自体が来ない）

### 説明

終了が指示された際に発生。*\[NOTIFY\]*

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/boot-close-change/index.md

---

## OnSysResume

<!-- source: list/shiori-event/boot-close-change/OnSysResume.md -->
**カテゴリ:** 起動・終了・切り替えイベント

**分類:** SHIORI Event

**対応:** SSP

### 書式

`OnSysResume`

### 引数・Reference

- **Reference0**: 解除理由。通常normal、システムのスケジュールによる自動解除時auto、バッテリー切れで非常停止した場合critical（Windows Vista以降廃止）

### 説明

サスペンド（スリープ・休止状態（ハイバネーション）両方）解除の際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/boot-close-change/index.md

---

## OnSysSuspend

<!-- source: list/shiori-event/boot-close-change/OnSysSuspend.md -->
**カテゴリ:** 起動・終了・切り替えイベント

**分類:** SHIORI Event

**対応:** SSP

### 書式

`OnSysSuspend`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

サスペンド（スリープ・休止状態（ハイバネーション）両方）開始の際に発生。*\[NOTIFY\]*

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/boot-close-change/index.md

---

## OnBasewareUpdating

<!-- source: list/shiori-event/boot-close-change/OnBasewareUpdating.md -->
**カテゴリ:** 起動・終了・切り替えイベント

**分類:** SHIORI Event

**対応:** SSP

### 書式

`OnBasewareUpdating`

### 引数・Reference

- **Reference0**: 更新前のバージョン番号　例：2.3.58
- **Reference1**: 更新前のWindowsエクスプローラで見られるプロパティと同じバージョン番号　例：2.3.58.3000

### 説明

本体更新時、ダウンロードが終わりファイル更新を開始する前に発生。このイベントに反応がない場合はOnCloseAll、OnCloseの順に発生する。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/boot-close-change/index.md

---

## OnBasewareUpdated

<!-- source: list/shiori-event/boot-close-change/OnBasewareUpdated.md -->
**カテゴリ:** 起動・終了・切り替えイベント

**分類:** SHIORI Event

**対応:** SSP

### 書式

`OnBasewareUpdated`

### 引数・Reference

- **Reference0**: 更新後のバージョン番号　例：2.3.59
- **Reference1**: 更新後のWindowsエクスプローラで見られるプロパティと同じバージョン番号　例：2.3.59.3000

### 説明

本体更新終了後、ゴーストが起動する時に発生。このイベントに反応がない場合はOnBootが発生する。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/boot-close-change/index.md

---

## OnTeachStart

<!-- source: list/shiori-event/inputbox/OnTeachStart.md -->
**カテゴリ:** 入力ボックスイベント

**分類:** SHIORI Event

**対応:** Materia / SSP / Ninix

### 書式

`OnTeachStart`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

TeachBoxがオープンした際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/inputbox/index.md

---

## OnTeachInputCancel

<!-- source: list/shiori-event/inputbox/OnTeachInputCancel.md -->
**カテゴリ:** 入力ボックスイベント

**分類:** SHIORI Event

**対応:** SSP / Ninix

### 書式

`OnTeachInputCancel`

### 引数・Reference

- **Reference0**: (空文字列。OnUserInputCancelとReferenceの番号をあわせるための空席。)
- **Reference1**: 閉じられた場合、cancel。

### 説明

TeachBoxが閉じられた際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/inputbox/index.md

---

## OnTeach

<!-- source: list/shiori-event/inputbox/OnTeach.md -->
**カテゴリ:** 入力ボックスイベント

**分類:** SHIORI Event

**対応:** SSP / Ninix

### 書式

`OnTeach`

### 引数・Reference

- **Reference\**: *: 入力された言葉の履歴。Reference0が1回目～最新の入力が末尾(n回目の入力がReference\[n-1\])

### 説明

TeachBoxからの入力があった際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/inputbox/index.md

---

## OnCommunicate

<!-- source: list/shiori-event/inputbox/OnCommunicate.md -->
**カテゴリ:** 入力ボックスイベント

**分類:** SHIORI Event

**対応:** Materia / SSP / Ninix

### 書式

`OnCommunicate`

### 引数・Reference

- **Reference0**: Boxからはuser、ゴーストからはゴーストの本体側名。
- **Reference1**: スクリプトの内容。
- **Reference\**: *: 拡張情報。

### 説明

CommunicateBox、または他ゴーストからスクリプトを渡された際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/inputbox/index.md

---

## OnCommunicateInputCancel

<!-- source: list/shiori-event/inputbox/OnCommunicateInputCancel.md -->
**カテゴリ:** 入力ボックスイベント

**分類:** SHIORI Event

**対応:** SSP / Ninix

### 書式

`OnCommunicateInputCancel`

### 引数・Reference

- **Reference0**: (空文字列。OnUserInputCancelとReferenceの番号をあわせるための空席。)
- **Reference1**: 閉じられた場合、cancel。

### 説明

CommunicateBoxが閉じられた際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/inputbox/index.md

---

## OnUserInput

<!-- source: list/shiori-event/inputbox/OnUserInput.md -->
**カテゴリ:** 入力ボックスイベント

**分類:** SHIORI Event

**対応:** Materia / SSP / CROW / Ninix

### 書式

`OnUserInput`

### 引数・Reference

- **Reference0**: InputBoxのID。
- **Reference1**: 入力された内容。
- **Reference2**: 入力内容補足(sliderinputのみ、最小,最大。ほかは空欄)
- **Reference3～**: --reference=で指定した追加情報

### 説明

InputBoxに入力され決定された際に発生。

[InputBoxのID](../../sakura-script/open/bang-close-textareabox-ID.note-2.md)も参照のこと。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/sakura-script/open/bang-close-textareabox-ID.note-2.md](list/sakura-script/open/bang-close-textareabox-ID.note-2.md)

- 目次: list/shiori-event/inputbox/index.md

---

## OnUserInputCancel

<!-- source: list/shiori-event/inputbox/OnUserInputCancel.md -->
**カテゴリ:** 入力ボックスイベント

**分類:** SHIORI Event

**対応:** SSP / Ninix

### 書式

`OnUserInputCancel`

### 引数・Reference

- **Reference0**: 入力のイベントID。
- **Reference1**: タイムアウトした場合、timeout。閉じられた場合、close。
- **Reference2**: 入力内容補足(sliderinputのみ、最小,最大。ほかは空欄)
- **Reference3～**: --reference=で指定した追加情報

### 説明

InputBoxが閉じられた際に発生。<br />
タイムアウトした場合、かつこのイベントに反応がない場合は、互換性確保のため、OnUserInput Reference1=timeout が送られる。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/inputbox/index.md

---

## OnTextAreaInput

<!-- source: list/shiori-event/inputbox/OnTextAreaInput.md -->
**カテゴリ:** 入力ボックスイベント

**分類:** SHIORI Event

**対応:** SSP 2.9.10

### 書式

`OnTextAreaInput`

### 引数・Reference

- **Reference0**: textareaboxのID。
- **Reference1**: 入力された内容。改行はバイト値1の文字(`\1`)で区切られる。
- **Reference2**: 空欄(OnUserInputとReferenceの位置を揃えるため)
- **Reference3～**: --reference=で指定した追加情報

### 説明

[複数行入力ボックス(textareabox)](../../sakura-script/open/bang-open-textareabox-ID.md)に入力され決定された際に発生。<br />
IDが「On」で始まる場合はこのイベントの代わりにID名のイベントが発生し、Reference0に入力内容が入る(以降は1つずつ前へずれる)。[InputBoxのID](../../sakura-script/open/bang-close-textareabox-ID.note-2.md)と同じ規則。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/sakura-script/open/bang-open-textareabox-ID.md](list/sakura-script/open/bang-open-textareabox-ID.md)
- [list/sakura-script/open/bang-close-textareabox-ID.note-2.md](list/sakura-script/open/bang-close-textareabox-ID.note-2.md)

- 目次: list/shiori-event/inputbox/index.md

---

## OnTextAreaInputCancel

<!-- source: list/shiori-event/inputbox/OnTextAreaInputCancel.md -->
**カテゴリ:** 入力ボックスイベント

**分類:** SHIORI Event

**対応:** SSP 2.9.10

### 書式

`OnTextAreaInputCancel`

### 引数・Reference

- **Reference0**: textareaboxのID。
- **Reference1**: タイムアウトした場合、timeout。閉じられた場合、close。
- **Reference2**: 閉じるまでに入力されていた内容。改行はバイト値1の文字(`\1`)で区切られる。
- **Reference3～**: --reference=で指定した追加情報

### 説明

複数行入力ボックス(textareabox)が閉じられた際に発生。<br />
IDにかかわらずこのイベントが発生する。OnUserInputCancelと違い、タイムアウト時に入力決定のイベントへ投げ直すことはない。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/inputbox/index.md

---

## inputbox.autocomplete

<!-- source: list/shiori-event/inputbox/inputbox.autocomplete.md -->
**カテゴリ:** 入力ボックスイベント

**分類:** SHIORI Event

**対応:** SSP

### 書式

`inputbox.autocomplete`

### 引数・Reference

- **Reference0**: 入力ボックスの種類。inputbox・teachbox・communicateboxのいずれか。
- **Reference1**: inputboxの場合のみ、入力完了時に起きるイベント名／識別子。

### 説明

ボックス展開時に発生。このイベントにバイト値1区切りでテキストのリストを返すと、入力ボックスでオートコンプリート機能が動作。<br />
(WinMe/2000以降)

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/inputbox/index.md

---

## OnSystemDialog

<!-- source: list/shiori-event/dialogbox/OnSystemDialog.md -->
**カテゴリ:** ダイアログボックスイベント

**分類:** SHIORI Event

**対応:** SSP

### 書式

`OnSystemDialog`

### 引数・Reference

- **Reference0**: open・save・folder・colorのいずれか。
- **Reference1**: イベントID。
- **Reference2**: ファイルのパスまたはカンマ区切りのRGB値。

### 説明

ファイル関連のダイアログで保存/OKが押された際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/dialogbox/index.md

---

## OnSystemDialogCancel

<!-- source: list/shiori-event/dialogbox/OnSystemDialogCancel.md -->
**カテゴリ:** ダイアログボックスイベント

**分類:** SHIORI Event

**対応:** SSP

### 書式

`OnSystemDialogCancel`

### 引数・Reference

- **Reference0**: open・save・folder・colorのいずれか。
- **Reference1**: イベントID。

### 説明

ファイル関連のダイアログでキャンセルが押された際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/dialogbox/index.md

---

## OnConfigurationDialogHelp

<!-- source: list/shiori-event/dialogbox/OnConfigurationDialogHelp.md -->
**カテゴリ:** ダイアログボックスイベント

**分類:** SHIORI Event

**対応:** SSP

### 書式

`OnConfigurationDialogHelp`

### 引数・Reference

- **Reference0**: ダイアログID。種類とページとの対応は以下。 - setup …… 一般 - ghost …… ゴースト(1) - ghost2 …… ゴースト(2) - folder …… フォルダ - display …… 表示 - dictation …… 音声合成/認識 - talk …… 喋り/バルーン - network …… 接続(1) - network2 …… 接続(2) - biff …… メール - application …… 外部アプリ - messenger …… IM - ipmessenger …… IPMessenger - international …… 国際化 - developer …… 開発/その他
- **Reference1**: ダイアログタイトル。
- **Reference2**: 項目タイプ:項目名。
- **Reference3**: 項目内容テキスト。

### 説明

設定ダイアログのヘルプボタンで項目をクリックした際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/dialogbox/index.md

---

## OnGhostTermsAccept

<!-- source: list/shiori-event/dialogbox/OnGhostTermsAccept.md -->
**カテゴリ:** ダイアログボックスイベント

**分類:** SHIORI Event

**対応:** SSP 2.5.33

### 書式

`OnGhostTermsAccept`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

利用条件ダイアログで受諾が押された際に発生。<br />
右上の閉じるボタンでは何もイベントは発生しない。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/dialogbox/index.md

---

## OnGhostTermsDecline

<!-- source: list/shiori-event/dialogbox/OnGhostTermsDecline.md -->
**カテゴリ:** ダイアログボックスイベント

**分類:** SHIORI Event

**対応:** SSP 2.5.33

### 書式

`OnGhostTermsDecline`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

利用条件ダイアログで拒否が押された際に発生。<br />
右上の閉じるボタンでは何もイベントは発生しない。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/dialogbox/index.md

---

## OnSecondChange

<!-- source: list/shiori-event/time/OnSecondChange.md -->
**カテゴリ:** 時間イベント

**分類:** SHIORI Event

**対応:** Materia / SSP / CROW / Ninix

### 書式

`OnSecondChange`

### 引数・Reference

- **Reference0**: OSの連続起動時間（hour）
- **Reference1**: 見切れ時に1、それ以外は0。
- **Reference2**: 重なり時に1、それ以外は0。
- **Reference3**: トーク再生可能なときに1、それ以外は0。
- **Reference4**: ※SSPのみ　(OSレベルで)何も操作せず放置されている時間。秒単位。

### 説明

1秒ごとに発生。

トーク再生不能な時は、Reference3が0になった上でNOTIFYでイベント通知される。**返されたスクリプトは無視される。**

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/time/index.md

---

## OnMinuteChange

<!-- source: list/shiori-event/time/OnMinuteChange.md -->
**カテゴリ:** 時間イベント

**分類:** SHIORI Event

**対応:** Materia / SSP / CROW / Ninix

### 書式

`OnMinuteChange`

### 引数・Reference

- **Reference0**: OSの連続起動時間（hour）
- **Reference1**: 見切れ時に1、それ以外は0。
- **Reference2**: 重なり時に1、それ以外は0。
- **Reference3**: トーク再生可能なときに1、それ以外は0。
- **Reference4**: ※SSPのみ　(OSレベルで)何も操作せず放置されている時間。秒単位。

### 説明

1分ごとに発生。

トーク再生不能な時は、Reference3が0になった上でNOTIFYでイベント通知される。**返されたスクリプトは無視される。**

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/time/index.md

---

## OnHourTimeSignal

<!-- source: list/shiori-event/time/OnHourTimeSignal.md -->
**カテゴリ:** 時間イベント

**分類:** SHIORI Event

**対応:** SSP

### 書式

`OnHourTimeSignal`

### 引数・Reference

- **Reference0**: OSの連続起動時間（hour）
- **Reference1**: 見切れ時に1、それ以外は0。
- **Reference2**: 重なり時に1、それ以外は0。
- **Reference3**: 常に1。(トーク再生可能になるまで待つため)
- **Reference4**: ※SSPのみ　(OSレベルで)何も操作せず放置されている時間。秒単位。

### 説明

時報イベント。毎正時(?時0分0秒近く)に発生。

トーク再生不能な時はトークできるようになるまで待つ。そのため**少しずれた時間に通知されることがある。**

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/time/index.md

---

## OnVanishSelecting

<!-- source: list/shiori-event/vanish/OnVanishSelecting.md -->
**カテゴリ:** 消滅イベント

**分類:** SHIORI Event

**対応:** Materia / SSP / CROW / Ninix

### 書式

`OnVanishSelecting`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

消滅が指示された際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/vanish/index.md

---

## OnVanishSelected

<!-- source: list/shiori-event/vanish/OnVanishSelected.md -->
**カテゴリ:** 消滅イベント

**分類:** SHIORI Event

**対応:** Materia / SSP / CROW / Ninix

### 書式

`OnVanishSelected`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

確認ダイアログでYESが選択された際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/vanish/index.md

---

## OnVanishCancel

<!-- source: list/shiori-event/vanish/OnVanishCancel.md -->
**カテゴリ:** 消滅イベント

**分類:** SHIORI Event

**対応:** Materia / SSP / CROW / Ninix

### 書式

`OnVanishCancel`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

確認ダイアログでNOが選択された際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/vanish/index.md

---

## OnVanishButtonHold

<!-- source: list/shiori-event/vanish/OnVanishButtonHold.md -->
**カテゴリ:** 消滅イベント

**分類:** SHIORI Event

**対応:** Materia / SSP / CROW / Ninix

### 書式

`OnVanishButtonHold`

### 引数・Reference

- **Reference0**: 中断の操作が起きたスクリプト。
- **Reference1**: 中断の操作が起きたバルーンのスコープ番号。本体側0、相方側1、それ以降も。
- **Reference2**: 中断位置。スクリプト先頭からの文字数で表現。文字数はさくらスクリプトのタグも含めたもの。<br /> 例）`\s[2]`あいうえお　の「あ」までで中断された場合、6

### 説明

消滅イベント中ダブルクリックでキャンセルされた際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/vanish/index.md

---

## OnVanished

<!-- source: list/shiori-event/vanish/OnVanished.md -->
**カテゴリ:** 消滅イベント

**分類:** SHIORI Event

**対応:** Materia / SSP / CROW / Ninix

### 書式

`OnVanished`

### 引数・Reference

- **Reference0**: 消滅したゴーストの本体側の名前。
- **Reference1**: ※SSPのみ　消滅したゴーストのOnVanishSelectedイベントのスクリプト。
- **Reference2**: ※SSPのみ　消滅したゴースト名。
- **Reference7**: ※SSPのみ　*切り替わったゴーストの*シェル名。

### 説明

直前のゴーストの消滅により自分に切り替わった際に発生。<br />
SSPでは、このイベントにスクリプトが返されなかった（204）場合、続けて[OnBoot](../boot-close-change/OnBoot.md)が発生する。<br />
またSSPでは同時起動中の他のゴーストが消滅した際に、OnOtherGhostVanishedへスクリプトが返却されなかった際にも発生するため注意。この場合OnBootへのフォールバックはない。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event/boot-close-change/OnBoot.md](list/shiori-event/boot-close-change/OnBoot.md)

- 目次: list/shiori-event/vanish/index.md

---

## OnOtherGhostVanished

<!-- source: list/shiori-event/vanish/OnOtherGhostVanished.md -->
**カテゴリ:** 消滅イベント

**分類:** SHIORI Event

**対応:** SSP

### 書式

`OnOtherGhostVanished`

### 引数・Reference

- **Reference0**: 消滅したゴーストの本体側の名前。
- **Reference1**: 消滅したゴーストのOnVanishSelectedイベントのスクリプト。
- **Reference2**: 消滅したゴースト名。
- **Reference7**: *切り替わったゴーストの*シェル名。

### 説明

複数起動中、他のゴーストが消滅した際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/vanish/index.md

---

## OnChoiceSelect

<!-- source: list/shiori-event/choice/OnChoiceSelect.md -->
**カテゴリ:** 選択肢イベント

**分類:** SHIORI Event

**対応:** Materia / SSP / CROW / Ninix

### 書式

`OnChoiceSelect`

### 引数・Reference

- **Reference0**: 選択された選択肢のID。
- **Reference\**: *: ※CROWのみ　選択肢の２番目以降のID。

### 説明

選択肢が選択された際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/choice/index.md

---

## OnChoiceSelectEx

<!-- source: list/shiori-event/choice/OnChoiceSelectEx.md -->
**カテゴリ:** 選択肢イベント

**分類:** SHIORI Event

**対応:** SSP

### 書式

`OnChoiceSelectEx`

### 引数・Reference

- **Reference0**: 選択肢のテキスト（ラベル）。
- **Reference1**: 選択肢のID。
- **Reference\**: *: 拡張情報(`\q`タグ内の3番目以降の引数)。

### 説明

選択肢が選択された際に発生。<br />
OnChoiceSelectよりも先に開始。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/choice/index.md

---

## OnChoiceEnter

<!-- source: list/shiori-event/choice/OnChoiceEnter.md -->
**カテゴリ:** 選択肢イベント

**分類:** SHIORI Event

**対応:** Materia / SSP / CROW / Ninix

### 書式

`OnChoiceEnter`

### 引数・Reference

- **Reference0**: 選択肢のテキスト（ラベル）。
- **Reference1**: 選択肢のID。
- **Reference\**: *: 拡張情報(`\q`タグ内の3番目以降の引数)。

### 説明

選択肢上にカーソルが乗った際と*外れた際*に発生。<br />
選択肢から外れた際のOnChoiceEnterはReferenceなしで発生する。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/choice/index.md

---

## OnChoiceTimeout

<!-- source: list/shiori-event/choice/OnChoiceTimeout.md -->
**カテゴリ:** 選択肢イベント

**分類:** SHIORI Event

**対応:** Materia / SSP / CROW / Ninix

### 書式

`OnChoiceTimeout`

### 引数・Reference

- **Reference0**: タイムアウトしたスクリプト。

### 説明

選択肢待ち時間がタイムアウトした際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/choice/index.md

---

## OnChoiceHover

<!-- source: list/shiori-event/choice/OnChoiceHover.md -->
**カテゴリ:** 選択肢イベント

**分類:** SHIORI Event

**対応:** SSP

### 書式

`OnChoiceHover`

### 引数・Reference

- **Reference0**: 選択肢のテキスト（ラベル）。
- **Reference1**: 選択肢のID。
- **Reference\**: *: 拡張情報(`\q`タグ内の3番目以降の引数)。

### 説明

選択肢上で静止された際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/choice/index.md

---

## OnAnchorSelect

<!-- source: list/shiori-event/choice/OnAnchorSelect.md -->
**カテゴリ:** 選択肢イベント

**分類:** SHIORI Event

**対応:** Materia / SSP / CROW / Ninix

### 書式

`OnAnchorSelect`

### 引数・Reference

- **Reference0**: 選択されたジャンパのID。

### 説明

`\_a`ジャンパがクリックされた瞬間に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/choice/index.md

---

## OnAnchorSelectEx

<!-- source: list/shiori-event/choice/OnAnchorSelectEx.md -->
**カテゴリ:** 選択肢イベント

**分類:** SHIORI Event

**対応:** SSP

### 書式

`OnAnchorSelectEx`

### 引数・Reference

- **Reference0**: 選択されたジャンパのテキスト。
- **Reference1**: 選択されたジャンパのID。
- **Reference\**: *: 拡張情報(`\_a`タグ内の2番目以降の引数)。

### 説明

`\_a`ジャンパがクリックされた瞬間に発生。このイベントにSHIORIが何も返さなかった場合にのみ、続けてOnAnchorSelectが発生する。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/choice/index.md

---

## OnAnchorEnter

<!-- source: list/shiori-event/choice/OnAnchorEnter.md -->
**カテゴリ:** 選択肢イベント

**分類:** SHIORI Event

**対応:** SSP

### 書式

`OnAnchorEnter`

### 引数・Reference

- **Reference0**: ジャンパのテキスト。
- **Reference1**: ジャンパのID。
- **Reference\**: *: 拡張情報(`\_a`タグ内の2番目以降の引数)。

### 説明

`\_a`ジャンパ上にカーソルが乗った際と*外れた際*に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/choice/index.md

---

## OnAnchorHover

<!-- source: list/shiori-event/choice/OnAnchorHover.md -->
**カテゴリ:** 選択肢イベント

**分類:** SHIORI Event

**対応:** SSP

### 書式

`OnAnchorHover`

### 引数・Reference

- **Reference0**: ジャンパのテキスト。
- **Reference1**: ジャンパのID。
- **Reference\**: *: 拡張情報(`\_a`タグ内の2番目以降の引数)。

### 説明

`\_a`ジャンパ上で静止された際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/choice/index.md

---

## OnSurfaceChange

<!-- source: list/shiori-event/surface/OnSurfaceChange.md -->
**カテゴリ:** サーフェスイベント

**分類:** SHIORI Event

**対応:** SSP / CROW / Ninix

### 書式

`OnSurfaceChange`

### 引数・Reference

- **Reference0**: 本体側の現在サーフェス。
- **Reference1**: 相方側の現在サーフェス。
- **Reference2**: ※SSPのみ　キャラID,サーフェス番号,幅,高さ

### 説明

サーフェスが変わった際に発生。<br />
*\[NOTIFY\]*

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/surface/index.md

---

## OnSurfaceRestore

<!-- source: list/shiori-event/surface/OnSurfaceRestore.md -->
**カテゴリ:** サーフェスイベント

**分類:** SHIORI Event

**対応:** Materia / SSP / CROW / Ninix

### 書式

`OnSurfaceRestore`

### 引数・Reference

- **Reference0**: 本体側の現在サーフェス。
- **Reference1**: 相方側の現在サーフェス。

### 説明

トーク後一定時間経過後に一度発生。<br />
SSPの場合は本体設定の喋りタイムアウトで設定された秒数+１５秒後に発生（つまりバルーンが閉じてから１５秒後）。<br />
※喋りタイムアウト設定が０のときだけOnSurfaceRestoreが発生するまでバルーンが表示され続ける。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/surface/index.md

---

## OnOtherSurfaceChange

<!-- source: list/shiori-event/surface/OnOtherSurfaceChange.md -->
**カテゴリ:** サーフェスイベント

**分類:** SHIORI Event

**対応:** SSP / Ninix

### 書式

`OnOtherSurfaceChange`

### 引数・Reference

- **Reference0**: ゴースト名
- **Reference1**: ゴーストSakura名
- **Reference2**: サーフェスが切り替わったウインドウID(Sakura=0)
- **Reference3**: 新サーフェスID
- **Reference4**: 旧サーフェスID
- **Reference5**: 新しいサーフェスの大きさ(座標：左,上,右,下)

### 説明

（自分以外の）他のゴーストのサーフェス（表情）が変わった際に通知されます。<br />
負荷対策のため、標準では無効のイベントです。このイベントを使用するためには、事前に `\![set,othersurfacechange,true]` で有効化する必要があります。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/surface/index.md

---

## OnMoveComplete

<!-- source: list/shiori-event/surface/OnMoveComplete.md -->
**カテゴリ:** サーフェスイベント

**分類:** SHIORI Event

**対応:** SSP 2.9.45

### 書式

`OnMoveComplete`

### 引数・Reference

- **Reference0**: `--event=`・`--async=` で指定したID。
- **Reference1**: 動かしたキャラクターのスコープ番号。
- **Reference2**: 結果。`complete`（目的地に着いた。動かない移動・即時の移動もこれ）か `canceled`（`\![moveasync,cancel]`で止められた、同じ移動に置き換えられた、キャラクターのウインドウが無い、のいずれか）。
- **Reference3**: 終了時の位置X。動かしたキャラクターのサーフェス画像の外接枠の左端で、`--base=global` と同じ座標系。ウインドウが無いときは空。
- **Reference4**: 終了時の位置Y（同じく上端）。ウインドウが無いときは空。
- **Reference5**: 残り移動量X（ピクセル。符号つき。「元の目標 − 実際の位置」）。`complete` では0。ウインドウが無いときは空。
- **Reference6**: 残り移動量Y。
- **Reference7**: 移動を始めてからの経過ミリ秒。

### 説明

`\![move]`・`\![moveasync]`（SSTP の `EXECUTE MoveAsync` も同じ）に `--event=` か `--async=`（同じ意味）でIDを付けたとき、その移動が終わった際に発生。<br />
IDを付けなければ発生しない。<br />
移動の終わり（完了・中断）・終了時の位置・残りの移動量・経過時間が届く。<br />
IDが `On` で始まらないときは、この `OnMoveComplete` が発生し、IDはReference0に入る。IDが `On` で始まるときは、そのIDをイベント名として発生する（Reference0にはIDが入る）。<br />
着いたときも、途中で止められたときも、イベントは1本で、結果はReference2で区別する。


`\![move]`（同期）では、このイベントの処理が終わってから、止まっていたスクリプトが再開する。イベントの処理で変数に記録した結果を、再開後のスクリプトが読める。ただし同期のときは通知として送られるので、応答のスクリプトは再生されない。<br />
`\![moveasync]` では、通常のイベントと同じに応答のスクリプトが再生される（着いたらしゃべらせられる）。<br />
ゴーストの終了・シェルの切り替えで移動が捨てられるときは、発生しない。

続きの移動は `--base=me`（動かすキャラクター自身との相対座標）で書ける。止まった位置から残りの距離をそのまま進めるなら、Reference5・Reference6を `--X=`・`--Y=` に入れる。壁に沿って滑らせるなら `--X=0` にして縦だけ進める。

### 使用例

```sakurascript
\0\![moveasync,--X=1000,--Y=300,--base=global,--time=3000,--event=MV1]歩いて行く。
```

```
OnMoveComplete
{
	if reference0 == 'MV1' && reference2 == 'canceled' {
		'\0\![moveasync,--base=me,--X=' + reference5 + ',--Y=' + reference6 + ',--time=1000,--event=MV1]'
	}
}
```

### 関連項目

- 目次: list/shiori-event/surface/index.md

---

## OnMouseClick

<!-- source: list/shiori-event/mouse/OnMouseClick.md -->
**カテゴリ:** マウスイベント

**分類:** SHIORI Event

**対応:** Materia / SSP / CROW / Ninix

### 書式

`OnMouseClick`

### 引数・Reference

- **Reference0**: マウスカーソルの x 座標（ローカル座標）
- **Reference1**: マウスカーソルの y 座標（ローカル座標）
- **Reference2**: 常に0。
- **Reference3**: 本体の場合は0、相方の場合は1。SSP/CROWでは2以降もある。
- **Reference4**: 当たり判定の識別子。
- **Reference5**: 左クリックは0、右クリックは1、中クリックは2(互換仕様：OnMouseClickExへの移行を推奨)。
- **Reference6**: ※SSP/NINIXのみ　マルチタッチ対応環境のタッチパネル（※タッチパッド不可）からの入力でtouch、ペンタブレットでpen、ペンタブの消しゴム側でeraser、マウスなどからの入力でmouse

### 説明

左・右ボタン（＋中ボタン）でマウスクリックされた時(マウスボタンを1回押して放された瞬間)に、OnMouseUpに反応しない場合に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/mouse/index.md

---

## OnMouseClickEx

<!-- source: list/shiori-event/mouse/OnMouseClickEx.md -->
**カテゴリ:** マウスイベント

**分類:** SHIORI Event

**対応:** SSP / Ninix

### 書式

`OnMouseClickEx`

### 引数・Reference

- **Reference0**: マウスカーソルの x 座標（ローカル座標）
- **Reference1**: マウスカーソルの y 座標（ローカル座標）
- **Reference2**: 常に0。
- **Reference3**: 本体の場合は0、相方の場合は1。SSP/CROWでは2以降もある。
- **Reference4**: 当たり判定の識別子。
- **Reference5**: ホイールクリック(または3ボタンマウスの中ボタン)はmiddle、拡張ボタン1(通常「戻る」に割当)はxbutton1、拡張ボタン2(通常「進む」に割当)はxbutton2。
- **Reference6**: マルチタッチ対応環境のタッチパネル（※タッチパッド不可）からの入力でtouch、ペンタブレットでpen、ペンタブの消しゴム側でeraser、マウスなどからの入力でmouse

### 説明

左・右ボタン以外でマウスクリックされた時(マウスボタンを1回押して放された瞬間)に、OnMouseUpExに反応しない場合に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/mouse/index.md

---

## OnMouseDoubleClick

<!-- source: list/shiori-event/mouse/OnMouseDoubleClick.md -->
**カテゴリ:** マウスイベント

**分類:** SHIORI Event

**対応:** Materia / SSP / CROW / Ninix

### 書式

`OnMouseDoubleClick`

### 引数・Reference

- **Reference0**: マウスカーソルの x 座標（ローカル座標）
- **Reference1**: マウスカーソルの y 座標（ローカル座標）
- **Reference2**: 常に0。
- **Reference3**: 本体の場合は0、相方の場合は1。SSP/CROWでは2以降もある。
- **Reference4**: 当たり判定の識別子。
- **Reference5**: 左クリックは0、右クリックは1。
- **Reference6**: ※SSP/NINIXのみ　マルチタッチ対応環境のタッチパネル（※タッチパッド不可）からの入力でtouch、ペンタブレットでpen、ペンタブの消しゴム側でeraser、マウスなどからの入力でmouse

### 説明

左・右ボタンでダブルクリックされた際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/mouse/index.md

---

## OnMouseDoubleClickEx

<!-- source: list/shiori-event/mouse/OnMouseDoubleClickEx.md -->
**カテゴリ:** マウスイベント

**分類:** SHIORI Event

**対応:** SSP / Ninix

### 書式

`OnMouseDoubleClickEx`

### 引数・Reference

- **Reference0**: マウスカーソルの x 座標（ローカル座標）
- **Reference1**: マウスカーソルの y 座標（ローカル座標）
- **Reference2**: 常に0。
- **Reference3**: 本体の場合は0、相方の場合は1。SSP/CROWでは2以降もある。
- **Reference4**: 当たり判定の識別子。
- **Reference5**: ホイールクリック(または3ボタンマウスの中ボタン)はmiddle、拡張ボタン1(通常「戻る」に割当)はxbutton1、拡張ボタン2(通常「進む」に割当)はxbutton2。
- **Reference6**: マルチタッチ対応環境のタッチパネル（※タッチパッド不可）からの入力でtouch、ペンタブレットでpen、ペンタブの消しゴム側でeraser、マウスなどからの入力でmouse

### 説明

左・右ボタン以外でダブルクリックされた際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/mouse/index.md

---

## OnMouseMultipleClick

<!-- source: list/shiori-event/mouse/OnMouseMultipleClick.md -->
**カテゴリ:** マウスイベント

**分類:** SHIORI Event

**対応:** SSP

### 書式

`OnMouseMultipleClick`

### 引数・Reference

- **Reference0**: マウスカーソルの x 座標（ローカル座標）
- **Reference1**: マウスカーソルの y 座標（ローカル座標）
- **Reference2**: 常に0。
- **Reference3**: 本体の場合は0、相方の場合は1。それ以降2～
- **Reference4**: 当たり判定の識別子。
- **Reference5**: 左クリックは0、右クリックは1
- **Reference6**: マルチタッチ対応環境のタッチパネル（※タッチパッド不可）からの入力でtouch、ペンタブレットでpen、ペンタブの消しゴム側でeraser、マウスなどからの入力でmouse
- **Reference7**: 連続クリック回数

### 説明

3回以上連続でクリックされた際に発生。<br />
※SHIORIから同イベントに応答が無い場合、通常通りOnMouseClickとOnMouseDoubleClickの流れに戻る。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/mouse/index.md

---

## OnMouseMultipleClickEx

<!-- source: list/shiori-event/mouse/OnMouseMultipleClickEx.md -->
**カテゴリ:** マウスイベント

**分類:** SHIORI Event

**対応:** SSP

### 書式

`OnMouseMultipleClickEx`

### 引数・Reference

- **Reference0**: マウスカーソルの x 座標（ローカル座標）
- **Reference1**: マウスカーソルの y 座標（ローカル座標）
- **Reference2**: 常に0。
- **Reference3**: 本体の場合は0、相方の場合は1。それ以降2～
- **Reference4**: 当たり判定の識別子。
- **Reference5**: ホイールクリック(または3ボタンマウスの中ボタン)はmiddle、拡張ボタン1(通常「戻る」に割当)はxbutton1、拡張ボタン2(通常「進む」に割当)はxbutton2。
- **Reference6**: マルチタッチ対応環境のタッチパネル（※タッチパッド不可）からの入力でtouch、ペンタブレットでpen、ペンタブの消しゴム側でeraser、マウスなどからの入力でmouse
- **Reference7**: 連続クリック回数

### 説明

左・右ボタン以外で3回以上連続でクリックされた際に発生。<br />
※SHIORIから同イベントに応答が無い場合、通常通りOnMouseClickExとOnMouseDoubleClickExの流れに戻る。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/mouse/index.md

---

## OnMouseUp

<!-- source: list/shiori-event/mouse/OnMouseUp.md -->
**カテゴリ:** マウスイベント

**分類:** SHIORI Event

**対応:** SSP / Ninix

### 書式

`OnMouseUp`

### 引数・Reference

- **Reference0**: マウスカーソルの x 座標（ローカル座標）
- **Reference1**: マウスカーソルの y 座標（ローカル座標）
- **Reference2**: 常に0。
- **Reference3**: 本体の場合は0、相方の場合は1。SSP/CROWでは2以降もある。
- **Reference4**: 当たり判定の識別子。
- **Reference5**: 左クリックは0、右クリックは1、中クリックは2(互換仕様：OnMouseClickExへの移行を推奨)。
- **Reference6**: マルチタッチ対応環境のタッチパネル（※タッチパッド不可）からの入力でtouch、ペンタブレットでpen、ペンタブの消しゴム側でeraser、マウスなどからの入力でmouse

### 説明

左・右のマウスボタンが放された際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/mouse/index.md

---

## OnMouseUpEx

<!-- source: list/shiori-event/mouse/OnMouseUpEx.md -->
**カテゴリ:** マウスイベント

**分類:** SHIORI Event

**対応:** SSP / Ninix

### 書式

`OnMouseUpEx`

### 引数・Reference

- **Reference0**: マウスカーソルの x 座標（ローカル座標）
- **Reference1**: マウスカーソルの y 座標（ローカル座標）
- **Reference2**: 常に0。
- **Reference3**: 本体の場合は0、相方の場合は1。SSP/CROWでは2以降もある。
- **Reference4**: 当たり判定の識別子。
- **Reference5**: ホイールクリック(または3ボタンマウスの中ボタン)はmiddle、拡張ボタン1(通常「戻る」に割当)はxbutton1、拡張ボタン2(通常「進む」に割当)はxbutton2。
- **Reference6**: マルチタッチ対応環境のタッチパネル（※タッチパッド不可）からの入力でtouch、ペンタブレットでpen、ペンタブの消しゴム側でeraser、マウスなどからの入力でmouse

### 説明

左・右以外のマウスボタンが放された際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/mouse/index.md

---

## OnMouseDown

<!-- source: list/shiori-event/mouse/OnMouseDown.md -->
**カテゴリ:** マウスイベント

**分類:** SHIORI Event

**対応:** SSP / Ninix

### 書式

`OnMouseDown`

### 引数・Reference

- **Reference0**: マウスカーソルの x 座標（ローカル座標）
- **Reference1**: マウスカーソルの y 座標（ローカル座標）
- **Reference2**: 常に0。
- **Reference3**: 本体の場合は0、相方の場合は1。SSP/CROWでは2以降もある。
- **Reference4**: 当たり判定の識別子。
- **Reference5**: 左クリックは0、右クリックは1、中クリックは2(互換仕様：OnMouseClickExへの移行を推奨)。
- **Reference6**: マルチタッチ対応環境のタッチパネル（※タッチパッド不可）からの入力でtouch、ペンタブレットでpen、ペンタブの消しゴム側でeraser、マウスなどからの入力でmouse

### 説明

左・右のマウスボタンが押された際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/mouse/index.md

---

## OnMouseDownEx

<!-- source: list/shiori-event/mouse/OnMouseDownEx.md -->
**カテゴリ:** マウスイベント

**分類:** SHIORI Event

**対応:** SSP / Ninix

### 書式

`OnMouseDownEx`

### 引数・Reference

- **Reference0**: マウスカーソルの x 座標（ローカル座標）
- **Reference1**: マウスカーソルの y 座標（ローカル座標）
- **Reference2**: 常に0。
- **Reference3**: 本体の場合は0、相方の場合は1。SSP/CROWでは2以降もある。
- **Reference4**: 当たり判定の識別子。
- **Reference5**: ホイールクリック(または3ボタンマウスの中ボタン)はmiddle、拡張ボタン1(通常「戻る」に割当)はxbutton1、拡張ボタン2(通常「進む」に割当)はxbutton2。
- **Reference6**: マルチタッチ対応環境のタッチパネル（※タッチパッド不可）からの入力でtouch、ペンタブレットでpen、ペンタブの消しゴム側でeraser、マウスなどからの入力でmouse

### 説明

左・右以外のマウスボタンが押された際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/mouse/index.md

---

## OnMouseMove

<!-- source: list/shiori-event/mouse/OnMouseMove.md -->
**カテゴリ:** マウスイベント

**分類:** SHIORI Event

**対応:** Materia / SSP / CROW / Ninix

### 書式

`OnMouseMove`

### 引数・Reference

- **Reference0**: マウスカーソルの x 座標（ローカル座標）
- **Reference1**: マウスカーソルの y 座標（ローカル座標）
- **Reference2**: マウスホイールの回転量および回転方向。
- **Reference3**: 本体の場合は0、相方の場合は1。SSP/CROWでは2以降もある。
- **Reference4**: 当たり判定の識別子。
- **Reference5**: ※SSP/NINIXのみ　常に0。
- **Reference6**: ※SSPのみ　マルチタッチ対応環境のタッチパネル（※タッチパッド不可）からの入力でtouch、ペンタブレットでpen、ペンタブの消しゴム側でeraser、マウスなどからの入力でmouse

### 説明

マウスが移動した際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/mouse/index.md

---

## OnMouseWheel

<!-- source: list/shiori-event/mouse/OnMouseWheel.md -->
**カテゴリ:** マウスイベント

**分類:** SHIORI Event

**対応:** Materia / SSP / CROW / Ninix

### 書式

`OnMouseWheel`

### 引数・Reference

- **Reference0**: マウスカーソルの x 座標（ローカル座標）
- **Reference1**: マウスカーソルの y 座標（ローカル座標）
- **Reference2**: マウスホイールの回転量および回転方向。
- **Reference3**: 本体の場合は0、相方の場合は1。SSP/CROWでは2以降もある。
- **Reference4**: 当たり判定の識別子。
- **Reference5**: ※SSP/NINIXのみ　常に0。
- **Reference6**: ※SSP/NINIXのみ　マルチタッチ対応環境のタッチパネル（※タッチパッド不可）からの入力でtouch、ペンタブレットでpen、ペンタブの消しゴム側でeraser、マウスなどからの入力でmouse

### 説明

マウスホイールが回転した際に発生。<br />
SSP2.3.53以降、タッチパネル環境であった場合に、[OnMouseGesture](OnMouseGesture.md)のReference5がupまたはdownであるようなものに対してSHIORIが何も返さなかった（204 No Contentが返された）時にも代替イベントとしてOnMouseWheelが発生する。その場合Reference2の数値は元々のOnMouseGestureの移動量とup・downの方向から変換される（upなら正数、downなら負数）。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event/mouse/OnMouseGesture.md](list/shiori-event/mouse/OnMouseGesture.md)

- 目次: list/shiori-event/mouse/index.md

---

## OnMouseEnterAll

<!-- source: list/shiori-event/mouse/OnMouseEnterAll.md -->
**カテゴリ:** マウスイベント

**分類:** SHIORI Event

**対応:** SSP / Ninix

### 書式

`OnMouseEnterAll`

### 引数・Reference

- **Reference0**: マウスカーソルの x 座標（ローカル座標）
- **Reference1**: マウスカーソルの y 座標（ローカル座標）
- **Reference2**: 常に0。
- **Reference3**: 本体の場合は0、相方の場合は1。SSP/CROWでは2以降もある。
- **Reference4**: 当たり判定の識別子。
- **Reference5**: 常に0。
- **Reference6**: マルチタッチ対応環境のタッチパネル（※タッチパッド不可）からの入力でtouch、ペンタブレットでpen、ペンタブの消しゴム側でeraser、マウスなどからの入力でmouse

### 説明

マウスがキャラクターウインドウに入った際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/mouse/index.md

---

## OnMouseLeaveAll

<!-- source: list/shiori-event/mouse/OnMouseLeaveAll.md -->
**カテゴリ:** マウスイベント

**分類:** SHIORI Event

**対応:** SSP / Ninix

### 書式

`OnMouseLeaveAll`

### 引数・Reference

- **Reference0**: マウスカーソルの x 座標（ローカル座標）
- **Reference1**: マウスカーソルの y 座標（ローカル座標）
- **Reference2**: 常に0。
- **Reference3**: 本体の場合は0、相方の場合は1。SSP/CROWでは2以降もある。
- **Reference4**: 当たり判定の識別子。
- **Reference5**: 常に0。
- **Reference6**: マルチタッチ対応環境のタッチパネル（※タッチパッド不可）からの入力でtouch、ペンタブレットでpen、ペンタブの消しゴム側でeraser、マウスなどからの入力でmouse

### 説明

マウスがキャラクターウインドウから出た際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/mouse/index.md

---

## OnMouseEnter

<!-- source: list/shiori-event/mouse/OnMouseEnter.md -->
**カテゴリ:** マウスイベント

**分類:** SHIORI Event

**対応:** SSP / Ninix

### 書式

`OnMouseEnter`

### 引数・Reference

- **Reference0**: マウスカーソルの x 座標（ローカル座標）
- **Reference1**: マウスカーソルの y 座標（ローカル座標）
- **Reference2**: 常に0。
- **Reference3**: 本体の場合は0、相方の場合は1。SSP/CROWでは2以降もある。
- **Reference4**: 当たり判定の識別子。
- **Reference5**: 常に0。
- **Reference6**: マルチタッチ対応環境のタッチパネル（※タッチパッド不可）からの入力でtouch、ペンタブレットでpen、ペンタブの消しゴム側でeraser、マウスなどからの入力でmouse

### 説明

マウスが当たり判定に入った際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/mouse/index.md

---

## OnMouseLeave

<!-- source: list/shiori-event/mouse/OnMouseLeave.md -->
**カテゴリ:** マウスイベント

**分類:** SHIORI Event

**対応:** SSP / Ninix

### 書式

`OnMouseLeave`

### 引数・Reference

- **Reference0**: マウスカーソルの x 座標（ローカル座標）
- **Reference1**: マウスカーソルの y 座標（ローカル座標）
- **Reference2**: 常に0。
- **Reference3**: 本体の場合は0、相方の場合は1。SSP/CROWでは2以降もある。
- **Reference4**: 当たり判定の識別子。
- **Reference5**: 常に0。
- **Reference6**: マルチタッチ対応環境のタッチパネル（※タッチパッド不可）からの入力でtouch、ペンタブレットでpen、ペンタブの消しゴム側でeraser、マウスなどからの入力でmouse

### 説明

マウスが当たり判定から出た際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/mouse/index.md

---

## OnMouseDragStart

<!-- source: list/shiori-event/mouse/OnMouseDragStart.md -->
**カテゴリ:** マウスイベント

**分類:** SHIORI Event

**対応:** SSP / Ninix

### 書式

`OnMouseDragStart`

### 引数・Reference

- **Reference0**: マウスカーソルの x 座標（ローカル座標）
- **Reference1**: マウスカーソルの y 座標（ローカル座標）
- **Reference2**: マウスホイールの回転量および回転方向。
- **Reference3**: 本体の場合は0、相方の場合は1。SSP/CROWでは2以降もある。
- **Reference4**: 当たり判定の識別子。
- **Reference5**: 左クリックは0、右クリックは1。
- **Reference6**: マルチタッチ対応環境のタッチパネル（※タッチパッド不可）からの入力でtouch、ペンタブレットでpen、ペンタブの消しゴム側でeraser、マウスなどからの入力でmouse

### 説明

マウスをドラッグし始めた際に発生。ただしパッシブモードでは抑制される。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/mouse/index.md

---

## OnMouseDragEnd

<!-- source: list/shiori-event/mouse/OnMouseDragEnd.md -->
**カテゴリ:** マウスイベント

**分類:** SHIORI Event

**対応:** SSP / Ninix

### 書式

`OnMouseDragEnd`

### 引数・Reference

- **Reference0**: マウスカーソルの x 座標（ローカル座標）
- **Reference1**: マウスカーソルの y 座標（ローカル座標）
- **Reference2**: マウスホイールの回転量および回転方向。
- **Reference3**: 本体の場合は0、相方の場合は1。SSP/CROWでは2以降もある。
- **Reference4**: 当たり判定の識別子。
- **Reference5**: 左クリックは0、右クリックは1。
- **Reference6**: マルチタッチ対応環境のタッチパネル（※タッチパッド不可）からの入力でtouch、ペンタブレットでpen、ペンタブの消しゴム側でeraser、マウスなどからの入力でmouse

### 説明

マウスをドラッグし終えた際に発生。ただしパッシブモードでは抑制される。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/mouse/index.md

---

## OnMouseHover

<!-- source: list/shiori-event/mouse/OnMouseHover.md -->
**カテゴリ:** マウスイベント

**分類:** SHIORI Event

**対応:** SSP

### 書式

`OnMouseHover`

### 引数・Reference

- **Reference0**: マウスカーソルの x 座標（ローカル座標）
- **Reference1**: マウスカーソルの y 座標（ローカル座標）
- **Reference2**: 常に0。
- **Reference3**: 本体の場合は0、相方の場合は1。SSP/CROWでは2以降もある。
- **Reference4**: 当たり判定の識別子。
- **Reference5**: 常に0。
- **Reference6**: マルチタッチ対応環境のタッチパネル（※タッチパッド不可）からの入力でtouch、ペンタブレットでpen、ペンタブの消しゴム側でeraser、マウスなどからの入力でmouse

### 説明

マウスが静止している際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/mouse/index.md

---

## OnMouseGesture

<!-- source: list/shiori-event/mouse/OnMouseGesture.md -->
**カテゴリ:** マウスイベント

**分類:** SHIORI Event

**対応:** SSP

### 書式

`OnMouseGesture`

### 引数・Reference

- **Reference0**: 本体の場合は0、相方の場合は1。SSP/CROWでは2以降もある。
- **Reference1**: マウスカーソルの xy 座標（バイト値1区切り）
- **Reference2**: 当たり判定の識別子。
- **Reference3**: 右ドラッグを開始したマウスカーソルの xy 座標（バイト値1区切り）
- **Reference4**: 右ドラッグを開始した当たり判定の識別子。
- **Reference5**: ジェスチャー方向。<br /> left_up(左上) up(上) right_up(右上)<br /> left(左) right(右)<br /> left_down(左下) down(下) right_down(右下)<br /> circle.cw(時計回り) circle.ccw(反時計回り)<br /> end(右ボタンをはなした)
- **Reference6**: ジェスチャー移動角度。<br /> 右0度から反時計回りに360度。

### 説明

マウスを右ドラッグまたはホイールをドラッグした際に発生。<br />
なおSSP2.3.53以降、タッチパネル環境でOnMouseGestureのReference5がupまたはdownであるようなものに対してSHIORIが何も返さなかった（204 No Contentが返された）場合、代替イベントとして[OnMouseWheel](OnMouseWheel.md)が発生する。詳細はOnMouseWheelの節を参照。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event/mouse/OnMouseWheel.md](list/shiori-event/mouse/OnMouseWheel.md)

- 目次: list/shiori-event/mouse/index.md

---

## OnGamepadButtonDown

<!-- source: list/shiori-event/gamepad/OnGamepadButtonDown.md -->
**カテゴリ:** ゲームパッドイベント

**分類:** SHIORI Event

**対応:** SSP 2.7.54

### 書式

`OnGamepadButtonDown`

### 引数・Reference

- **Reference0**: [パッドインデックス](caption_gamepad_padindex.md)。
- **Reference1**: [ボタン名](caption_gamepad_button.md)。
- **Reference2**: \[2.9.45\] 入力元。実機のゲームパッドは `xinput`、キーアサインの仮想ゲームパッドは `keyboard`。

### 説明

ゲームパッドのボタンが押された瞬間に発生。<br />
ボタンを押し続けている間は発生しない（押した瞬間のみ）。<br />
複数のボタンが同時に変化した場合、ボタンごとに個別のイベントが発生する。<br />
実機のゲームパッドのイベントは起動中の全ゴーストに同時にブロードキャストされる。<br />
\[2.9.45\] [キーアサイン](../../sakura-script/gamepad/notes_gamepad_keyassign.md)で割り当てたキーを押したときは、仮想ゲームパッド（パッドインデックス4）のボタンが押されたものとして、キーを割り当てたゴーストにだけ発生する。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/sakura-script/gamepad/notes_gamepad_keyassign.md](list/sakura-script/gamepad/notes_gamepad_keyassign.md)
- [list/shiori-event/gamepad/caption_gamepad_padindex.md](list/shiori-event/gamepad/caption_gamepad_padindex.md)
- [list/shiori-event/gamepad/caption_gamepad_button.md](list/shiori-event/gamepad/caption_gamepad_button.md)

- 目次: list/shiori-event/gamepad/index.md

---

## OnGamepadButtonUp

<!-- source: list/shiori-event/gamepad/OnGamepadButtonUp.md -->
**カテゴリ:** ゲームパッドイベント

**分類:** SHIORI Event

**対応:** SSP 2.7.54

### 書式

`OnGamepadButtonUp`

### 引数・Reference

- **Reference0**: [パッドインデックス](caption_gamepad_padindex.md)。
- **Reference1**: [ボタン名](caption_gamepad_button.md)。
- **Reference2**: \[2.9.45\] 入力元。実機のゲームパッドは `xinput`、キーアサインの仮想ゲームパッドは `keyboard`。

### 説明

ゲームパッドのボタンが離された瞬間に発生。<br />
複数のボタンが同時に変化した場合、ボタンごとに個別のイベントが発生する。<br />
実機のゲームパッドのイベントは起動中の全ゴーストに同時にブロードキャストされる。<br />
\[2.9.45\] [キーアサイン](../../sakura-script/gamepad/notes_gamepad_keyassign.md)で割り当てたキーを離したときは、仮想ゲームパッド（パッドインデックス4）のボタンが離されたものとして、キーを割り当てたゴーストにだけ発生する。押下中のキーの解放がSSPに届かなくなったとき（他のアプリへの切り替えなど）にも、同じ形で発生する。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/sakura-script/gamepad/notes_gamepad_keyassign.md](list/sakura-script/gamepad/notes_gamepad_keyassign.md)
- [list/shiori-event/gamepad/caption_gamepad_padindex.md](list/shiori-event/gamepad/caption_gamepad_padindex.md)
- [list/shiori-event/gamepad/caption_gamepad_button.md](list/shiori-event/gamepad/caption_gamepad_button.md)

- 目次: list/shiori-event/gamepad/index.md

---

## OnGamepadAxisMove

<!-- source: list/shiori-event/gamepad/OnGamepadAxisMove.md -->
**カテゴリ:** ゲームパッドイベント

**分類:** SHIORI Event

**対応:** SSP 2.7.54

### 書式

`OnGamepadAxisMove`

### 引数・Reference

- **Reference0**: [パッドインデックス](caption_gamepad_padindex.md)。
- **Reference1**: [軸名](caption_gamepad_axis.md)。
- **Reference2**: 生値（整数）。範囲はベースウェアの実装に依存する。
- **Reference3**: 正規化値（小数）。スティックは-1.0～1.0、トリガーは0.0～1.0の範囲。通常はこちらを使用する。
- **Reference4**: \[2.9.45\] 入力元。実機のゲームパッドは `xinput`、キーアサインの仮想ゲームパッドは `keyboard`。

### 説明

ゲームパッドのアナログスティックやトリガーの値が前回通知時から大きく変化した場合に発生。<br />
微小な揺れではイベントは発生しない。スティック中央付近やトリガーの遊び部分（デッドゾーン）の値は自動的に0に丸められる。<br />
スティックやトリガーが中央位置（ニュートラル）に戻った場合は、変化量に関わらず必ず発生する。<br />
実機のゲームパッドのイベントは起動中の全ゴーストに同時にブロードキャストされる。<br />
\[2.9.45\] [キーアサイン](../../sakura-script/gamepad/notes_gamepad_keyassign.md)で割り当てたキーによる仮想ゲームパッド（パッドインデックス4）の軸は、キーを割り当てたゴーストにだけ発生する。キーでは値がなだらかに変わらず、スティックは-32767・0・32767（正規化値は-1.0・0.0・1.0）、トリガーは0・255（正規化値は0.0・1.0）のどれかになる。値が変わったときだけ発生し、キーを離して0に戻ったときも発生する。<br />
軸イベントはスティック操作中に高頻度で発生する可能性があるため、重い処理を行う場合はゴースト側で頻度制御を検討すること。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/sakura-script/gamepad/notes_gamepad_keyassign.md](list/sakura-script/gamepad/notes_gamepad_keyassign.md)
- [list/shiori-event/gamepad/caption_gamepad_padindex.md](list/shiori-event/gamepad/caption_gamepad_padindex.md)
- [list/shiori-event/gamepad/caption_gamepad_axis.md](list/shiori-event/gamepad/caption_gamepad_axis.md)

- 目次: list/shiori-event/gamepad/index.md

---

## OnGamepadConnected

<!-- source: list/shiori-event/gamepad/OnGamepadConnected.md -->
**カテゴリ:** ゲームパッドイベント

**分類:** SHIORI Event

**対応:** SSP 2.7.54

### 書式

`OnGamepadConnected`

### 引数・Reference

- **Reference0**: [パッドインデックス](caption_gamepad_padindex.md)。
- **Reference1**: \[2.9.45\] 入力元。実機のゲームパッドは `xinput`、キーアサインの仮想ゲームパッドは `keyboard`。

### 説明

ゲームパッドが接続された際に発生。SSP起動時に既に接続されていた場合も発生する。<br />
実機のゲームパッドのイベントは起動中の全ゴーストに同時にブロードキャストされる。<br />
\[2.9.45\] [キーアサイン](../../sakura-script/gamepad/notes_gamepad_keyassign.md)の仮想ゲームパッド（パッドインデックス4）では、そのゴーストで最初のキーを割り当てたときに、そのゴーストにだけ発生する。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/sakura-script/gamepad/notes_gamepad_keyassign.md](list/sakura-script/gamepad/notes_gamepad_keyassign.md)
- [list/shiori-event/gamepad/caption_gamepad_padindex.md](list/shiori-event/gamepad/caption_gamepad_padindex.md)

- 目次: list/shiori-event/gamepad/index.md

---

## OnGamepadDisconnected

<!-- source: list/shiori-event/gamepad/OnGamepadDisconnected.md -->
**カテゴリ:** ゲームパッドイベント

**分類:** SHIORI Event

**対応:** SSP 2.7.54

### 書式

`OnGamepadDisconnected`

### 引数・Reference

- **Reference0**: [パッドインデックス](caption_gamepad_padindex.md)。
- **Reference1**: \[2.9.45\] 入力元。実機のゲームパッドは `xinput`、キーアサインの仮想ゲームパッドは `keyboard`。

### 説明

ゲームパッドが切断された際に発生。<br />
実機のゲームパッドのイベントは起動中の全ゴーストに同時にブロードキャストされる。<br />
\[2.9.45\] [キーアサイン](../../sakura-script/gamepad/notes_gamepad_keyassign.md)の仮想ゲームパッド（パッドインデックス4）では、そのゴーストの最後の割り当てを外したときに、そのゴーストにだけ発生する。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/sakura-script/gamepad/notes_gamepad_keyassign.md](list/sakura-script/gamepad/notes_gamepad_keyassign.md)
- [list/shiori-event/gamepad/caption_gamepad_padindex.md](list/shiori-event/gamepad/caption_gamepad_padindex.md)

- 目次: list/shiori-event/gamepad/index.md

---

## ボタン名一覧

<!-- source: list/shiori-event/gamepad/caption_gamepad_button.md -->
**分類:** SHIORI Event

### 書式

`ボタン名一覧`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

- **A**: フェイスボタン下
- **B**: フェイスボタン右
- **X**: フェイスボタン左
- **Y**: フェイスボタン上
- **LB**: 左バンパー（L1相当）
- **RB**: 右バンパー（R1相当）
- **LSB**: 左スティック押込み（L3相当）
- **RSB**: 右スティック押込み（R3相当）
- **Start**: スタートボタン
- **Back**: バック / セレクトボタン
- **DPadUp**: 十字キー上
- **DPadDown**: 十字キー下
- **DPadLeft**: 十字キー左
- **DPadRight**: 十字キー右

十字キーの斜め入力は、2つのボタンイベントとして個別に発生する（例：右上ならDPadUpとDPadRight）。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/gamepad/index.md

---

## 軸名一覧

<!-- source: list/shiori-event/gamepad/caption_gamepad_axis.md -->
**分類:** SHIORI Event

### 書式

`軸名一覧`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

- **LeftStickX**: 左スティック水平（右が正、左が負）。正規化値の範囲は-1.0～1.0。
- **LeftStickY**: 左スティック垂直（上が正、下が負）。正規化値の範囲は-1.0～1.0。
- **RightStickX**: 右スティック水平（右が正、左が負）。正規化値の範囲は-1.0～1.0。
- **RightStickY**: 右スティック垂直（上が正、下が負）。正規化値の範囲は-1.0～1.0。
- **LeftTrigger**: 左トリガー（引くほど大きい）。正規化値の範囲は0.0～1.0。
- **RightTrigger**: 右トリガー（引くほど大きい）。正規化値の範囲は0.0～1.0。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/gamepad/index.md

---

## Windows上のSSPにおけるXInput固有の仕様

<!-- source: list/shiori-event/gamepad/caption_gamepad_xinput.md -->
**分類:** SHIORI Event

### 書式

`Windows上のSSPにおけるXInput固有の仕様`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

Windows上のSSPではXInput APIを使用してゲームパッド入力を取得している。そのため以下の制約がある。

- **対応コントローラ**: XInput対応ゲームパッド（Xbox系コントローラ等）のみ。DirectInput専用のコントローラは認識されない。
- **同時接続数**: 最大4台。実機のパッドインデックスは0～3の範囲（\[2.9.45\] [キーアサイン](../../sakura-script/gamepad/notes_gamepad_keyassign.md)の仮想ゲームパッドは4）。
- **OnGamepadAxisMoveのReference2（生値）の範囲**: スティックは-32768～32767、トリガーは0～255。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/sakura-script/gamepad/notes_gamepad_keyassign.md](list/sakura-script/gamepad/notes_gamepad_keyassign.md)

- 目次: list/shiori-event/gamepad/index.md

---

## OnBalloonBreak

<!-- source: list/shiori-event/balloon/OnBalloonBreak.md -->
**カテゴリ:** バルーンイベント

**分類:** SHIORI Event

**対応:** SSP / Ninix

### 書式

`OnBalloonBreak`

### 引数・Reference

- **Reference0**: 中断の操作が起きたスクリプト。
- **Reference1**: 中断の操作が起きたバルーンのスコープ番号。本体側0、相方側1、それ以降も。
- **Reference2**: 中断位置。スクリプト先頭からの文字数で表現。文字数はさくらスクリプトのタグも含めたもの。<br /> 例）`\s[2]`あいうえお　の「あ」までで中断された場合、6

### 説明

SSTP以外でブレイクされた際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/balloon/index.md

---

## OnBalloonClose

<!-- source: list/shiori-event/balloon/OnBalloonClose.md -->
**カテゴリ:** バルーンイベント

**分類:** SHIORI Event

**対応:** SSP / Ninix

### 書式

`OnBalloonClose`

### 引数・Reference

- **Reference0**: 閉じる際に表示されていたスクリプト。

### 説明

バルーンを閉じた際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/balloon/index.md

---

## OnBalloonTimeout

<!-- source: list/shiori-event/balloon/OnBalloonTimeout.md -->
**カテゴリ:** バルーンイベント

**分類:** SHIORI Event

**対応:** SSP / Ninix

### 書式

`OnBalloonTimeout`

### 引数・Reference

- **Reference0**: タイムアウトした際に表示されていたスクリプト。
- **Reference1**: 残り時間。

### 説明

選択肢以外でバルーンがタイムアウトした際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/balloon/index.md

---

## OnTrayBalloonClick

<!-- source: list/shiori-event/tray-balloon/OnTrayBalloonClick.md -->
**カテゴリ:** トレイバルーンイベント

**分類:** SHIORI Event

**対応:** SSP

### 書式

`OnTrayBalloonClick`

### 引数・Reference

- **Reference0**: タイトル文字列。
- **Reference1**: 表示テキスト。

### 説明

トレイアイコンのバルーンをクリックして消した際に発生。<br />
バルーンの代わりにトースト通知で表示した場合([`\![set,trayballoon]`](../../sakura-script/event/bang-set-trayballoon.md)参照)は、トーストをクリックした際に発生。通知センターに移った後のクリックでは発生しない。\[2.9.14\]

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/sakura-script/event/bang-set-trayballoon.md](list/sakura-script/event/bang-set-trayballoon.md)

- 目次: list/shiori-event/tray-balloon/index.md

---

## OnTrayBalloonTimeout

<!-- source: list/shiori-event/tray-balloon/OnTrayBalloonTimeout.md -->
**カテゴリ:** トレイバルーンイベント

**分類:** SHIORI Event

**対応:** SSP

### 書式

`OnTrayBalloonTimeout`

### 引数・Reference

- **Reference0**: タイトル文字列。
- **Reference1**: 表示テキスト。

### 説明

トレイアイコンのバルーンをタイムアウトや閉じるボタンで消した際に発生。<br />
バルーンの代わりにトースト通知で表示した場合([`\![set,trayballoon]`](../../sakura-script/event/bang-set-trayballoon.md)参照)は、トーストを閉じるボタンで閉じた際や、時間切れで通知センターに移った際に発生。\[2.9.14\]

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/sakura-script/event/bang-set-trayballoon.md](list/sakura-script/event/bang-set-trayballoon.md)

- 目次: list/shiori-event/tray-balloon/index.md

---

## OnInstallBegin

<!-- source: list/shiori-event/install/OnInstallBegin.md -->
**カテゴリ:** インストールイベント

**分類:** SHIORI Event

**対応:** Materia / SSP / CROW

### 書式

`OnInstallBegin`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

アーカイブのインストール開始の際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/install/index.md

---

## OnInstallComplete

<!-- source: list/shiori-event/install/OnInstallComplete.md -->
**カテゴリ:** インストールイベント

**分類:** SHIORI Event

**対応:** Materia / SSP / CROW / Ninix

### 書式

`OnInstallComplete`

### 引数・Reference

- **Reference0**: インストールした物の[※識別子](caption_install-identifier.md)。
- **Reference1**: インストールした物の名前（install.txtのname指定）。
- **Reference2**: インストールした物の名前2（ゴーストにバルーンを同梱した場合などのballoon側の名前）。

### 説明

インストールが正常終了した際に発生。<br />
このイベントは旧仕様のため、1回のインストールで同時に入った物のうち*先頭の2件*しか通知されない。<br />
同梱によって3件以上が同時にインストールされうる場合は、[OnInstallCompleteEx](OnInstallCompleteEx.md)を使う事。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event/install/OnInstallCompleteEx.md](list/shiori-event/install/OnInstallCompleteEx.md)
- [list/shiori-event/install/caption_install-identifier.md](list/shiori-event/install/caption_install-identifier.md)

- 目次: list/shiori-event/install/index.md

---

## OnInstallCompleteEx

<!-- source: list/shiori-event/install/OnInstallCompleteEx.md -->
**カテゴリ:** インストールイベント

**分類:** SHIORI Event

**対応:** SSP / Ninix

### 書式

`OnInstallCompleteEx`

### 引数・Reference

- **Reference0**: インストールした物の[※識別子](caption_install-identifier.md)。複数の場合はバイト値1区切り。
- **Reference1**: インストールした物の名前。複数の場合はバイト値1区切り。
- **Reference2**: インストールした場所。複数の場合はバイト値1区切り。

### 説明

インストールが正常終了した際に発生。<br />
このイベントが無かった場合OnInstallCompleteが発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event/install/caption_install-identifier.md](list/shiori-event/install/caption_install-identifier.md)

- 目次: list/shiori-event/install/index.md

---

## OnInstallCompleteAll

<!-- source: list/shiori-event/install/OnInstallCompleteAll.md -->
**カテゴリ:** インストールイベント

**分類:** SHIORI Event

**対応:** SSP 2.9.00 / Ninix

### 書式

`OnInstallCompleteAll`

### 引数・Reference

- **Reference0**: インストールした物の[※識別子](caption_install-identifier.md)。複数の場合はバイト値1区切り。
- **Reference1**: インストールした物の名前。複数の場合はバイト値1区切り。
- **Reference2**: インストールした場所。複数の場合はバイト値1区切り。

### 説明

複数のnarをD&Dした時などに、インストールが**すべて**正常終了した際に、OnInstallComplete/同Exの後に、最後に発生。<br />
SSPでは2.9.00より前のバージョンに実装漏れがあり、実際には発生しない。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event/install/caption_install-identifier.md](list/shiori-event/install/caption_install-identifier.md)

- 目次: list/shiori-event/install/index.md

---

## OnInstallFailure

<!-- source: list/shiori-event/install/OnInstallFailure.md -->
**カテゴリ:** インストールイベント

**分類:** SHIORI Event

**対応:** Materia / SSP / CROW / Ninix

### 書式

`OnInstallFailure`

### 引数・Reference

- **Reference0**: [※失敗理由](caption_install-reasonoffailure.md)。

### 説明

インストールに失敗した際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event/install/caption_install-reasonoffailure.md](list/shiori-event/install/caption_install-reasonoffailure.md)

- 目次: list/shiori-event/install/index.md

---

## OnInstallRefuse

<!-- source: list/shiori-event/install/OnInstallRefuse.md -->
**カテゴリ:** インストールイベント

**分類:** SHIORI Event

**対応:** Materia / SSP Ref1以降は2.4.85 / CROW / Ninix

### 書式

`OnInstallRefuse`

### 引数・Reference

- **Reference0**: 指定されたゴーストの本体側名（install.txtの[accept](../../../descript/install/install-txt/accept.md)指定、つまり本来渡すべき相手）。
- **Reference1**: インストールしようとした物の[※識別子](caption_install-identifier.md)。
- **Reference2**: インストールしようとした物の名前。

### 説明

インストールするファイルが他のゴーストを指名していた際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/install/install-txt/accept.md](descript/install/install-txt/accept.md)
- [list/shiori-event/install/caption_install-identifier.md](list/shiori-event/install/caption_install-identifier.md)

- 目次: list/shiori-event/install/index.md

---

## OnInstallReroute

<!-- source: list/shiori-event/install/OnInstallReroute.md -->
**カテゴリ:** インストールイベント

**分類:** SHIORI Event

**対応:** SSP 2.4 / Ref1以降は2.4.85

### 書式

`OnInstallReroute`

### 引数・Reference

- **Reference0**: 指定されたゴーストの本体側名（install.txtの[accept](../../../descript/install/install-txt/accept.md)指定、つまり本来渡すべき相手）。
- **Reference1**: インストールした物の[※識別子](caption_install-identifier.md)。
- **Reference2**: インストールした物の名前。

### 説明

インストールするファイルが他のゴーストを指名していた際、かつ、指名対象ゴーストが一緒に起動していた時に発生。以降のインストールイベントは指名対象ゴースト側に発生する。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/install/install-txt/accept.md](descript/install/install-txt/accept.md)
- [list/shiori-event/install/caption_install-identifier.md](list/shiori-event/install/caption_install-identifier.md)

- 目次: list/shiori-event/install/index.md

---

## インストールの識別子

<!-- source: list/shiori-event/install/caption_install-identifier.md -->
**分類:** SHIORI Event

### 書式

`インストールの識別子`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

- shell
- ghost
- balloon
- plugin
- headline
- rss
- supplement

以下はOnInstallComplete / OnNarCreatedのみ<br />
SSPでは廃止されており、ゴーストとバルーンがそれぞれ別の識別子として通知される。

- ghost with balloon
- shell with balloon

以下はSSP専用

- calendar skin
- calendar plugin
- package
- language

SSPで[同時インストール](../../../descript/install/install-txt/introduction_install_multi.md)された物の識別子は、install.txtでの指定と同じく*ドット区切り*の calendar.skin / calendar.plugin になる。<br />
アーカイブ本体側の識別子はinstall.txtのtypeの表記のままなので、空白区切りの calendar skin / calendar plugin になる。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/install/install-txt/introduction_install_multi.md](descript/install/install-txt/introduction_install_multi.md)

- 目次: list/shiori-event/install/index.md

---

## インストールの失敗理由

<!-- source: list/shiori-event/install/caption_install-reasonoffailure.md -->
**分類:** SHIORI Event

### 書式

`インストールの失敗理由`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

- **unlha32**: lzh形式ファイルを展開するdllのロードに失敗した
- **extraction**: 解凍失敗（ファイル破損）
- **invalid type**: install.txtに不備がある
- **artificial**: ユーザがインストールを中断した（※SSPのみ）
- **unsupported**: その他サポートしていないアーカイブ
- **password**: パスワードつきアーカイブでパスワード誤りがあった(SSP 2.5.09以降)

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/install/index.md

---

## OnFileDropping

<!-- source: list/shiori-event/file-drop/OnFileDropping.md -->
**カテゴリ:** ファイルドロップイベント

**分類:** SHIORI Event

**対応:** SSP / CROW

### 書式

`OnFileDropping`

### 引数・Reference

- **Reference0**: ドラッグしているファイルパス。
- **Reference1**: ドロップされたキャラクターのスコープ番号。本体側0、相方1、3人目以降は2以降。

### 説明

ファイルをドラッグしたままのカーソルがゴースト上に乗った際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/file-drop/index.md

---

## OnFileDropped

<!-- source: list/shiori-event/file-drop/OnFileDropped.md -->
**カテゴリ:** ファイルドロップイベント

**分類:** SHIORI Event

**対応:** SSP / CROW

### 書式

`OnFileDropped`

### 引数・Reference

- **Reference0**: ドロップされたファイルパス。
- **Reference1**: ドロップされたキャラクターのスコープ番号。本体側0、相方1、3人目以降は2以降。
- **Reference2**: ドロップされたファイルのMIMEタイプ(SSP 2.7.98以降)。

### 説明

\[旧仕様\]ファイルがDnDされた際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/file-drop/index.md

---

## OnFileDrop

<!-- source: list/shiori-event/file-drop/OnFileDrop.md -->
**カテゴリ:** ファイルドロップイベント

**分類:** SHIORI Event

**対応:** SSP / CROW

### 書式

`OnFileDrop`

### 引数・Reference

- **Reference0**: ドロップされたファイルパス。
- **Reference1**: ドロップされたキャラクターのスコープ番号。本体側0、相方1、3人目以降は2以降。
- **Reference2**: ドロップされたファイルのMIMEタイプ(SSP 2.7.98以降)。

### 説明

\[旧仕様\]ファイルがDnDされた際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/file-drop/index.md

---

## OnFileDropEx

<!-- source: list/shiori-event/file-drop/OnFileDropEx.md -->
**カテゴリ:** ファイルドロップイベント

**分類:** SHIORI Event

**対応:** SSP

### 書式

`OnFileDropEx`

### 引数・Reference

- **Reference0**: ドロップされたファイルパス。複数ファイル/ディレクトリがあればbyte値1で区切る。
- **Reference1**: ドロップされたキャラクターのスコープ番号。本体側0、相方1、3人目以降は2以降。
- **Reference2**: ドロップされたファイルのMIMEタイプ(SSP 2.7.98以降)。複数ファイル/ディレクトリがあればbyte値1で区切る。

### 説明

\[旧仕様\]ファイルがDnDされた際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/file-drop/index.md

---

## OnFileDrop2

<!-- source: list/shiori-event/file-drop/OnFileDrop2.md -->
**カテゴリ:** ファイルドロップイベント

**分類:** SHIORI Event

**対応:** Materia / SSP / CROW / Ninix

### 書式

`OnFileDrop2`

### 引数・Reference

- **Reference0**: ドロップされたファイルパス。複数ファイル/ディレクトリがあればbyte値1で区切る。
- **Reference1**: ドロップされたキャラクターのスコープ番号。本体側0、相方1、3人目以降は2以降。
- **Reference2**: ドロップされたファイルのMIMEタイプ(SSP 2.7.98以降)。複数ファイル/ディレクトリがあればbyte値1で区切る。

### 説明

ファイルがDnDされた際に発生。このイベントが現時点での最新仕様となる。<br />
このイベントに応答すると、本体の既定の処理(画像ビューアー・メディアプレーヤー・アーカイブビューアーで開く)は行われない。応答したうえで既定の処理も行わせたい場合は、[`\![execute,dropdefault,file]`](../../sakura-script/misc/bang-execute-dropdefault-file-.-bang-execute-dropdefault-url-URL.md)を使う。\[2.9.10\]

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/sakura-script/misc/bang-execute-dropdefault-file-.-bang-execute-dropdefault-url-URL.md](list/sakura-script/misc/bang-execute-dropdefault-file-.-bang-execute-dropdefault-url-URL.md)

- 目次: list/shiori-event/file-drop/index.md

---

## OnMediaPlayerOpen

<!-- source: list/shiori-event/file-drop/OnMediaPlayerOpen.md -->
**カテゴリ:** ファイルドロップイベント

**分類:** SHIORI Event

**対応:** SSP 2.8.51

### 書式

`OnMediaPlayerOpen`

### 引数・Reference

- **Reference0**: ドロップされたファイルパス。複数ファイル/ディレクトリがあればbyte値1で区切る。
- **Reference1**: ドロップされたキャラクターのスコープ番号。本体側0、相方1、3人目以降は2以降。
- **Reference2**: ドロップされたファイルのMIMEタイプ。複数ファイル/ディレクトリがあればbyte値1で区切る。

### 説明

ファイルがDnDされて、OnFileDrop2にゴーストが応答せず(または[`\![execute,dropdefault,file]`](../../sakura-script/misc/bang-execute-dropdefault-file-.-bang-execute-dropdefault-url-URL.md)を実行して\[2.9.10\])、かつメディアプレーヤーが開かれた際に発生。ReferenceはOnFileDrop2と同一。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/sakura-script/misc/bang-execute-dropdefault-file-.-bang-execute-dropdefault-url-URL.md](list/sakura-script/misc/bang-execute-dropdefault-file-.-bang-execute-dropdefault-url-URL.md)

- 目次: list/shiori-event/file-drop/index.md

---

## OnPictureViewerOpen

<!-- source: list/shiori-event/file-drop/OnPictureViewerOpen.md -->
**カテゴリ:** ファイルドロップイベント

**分類:** SHIORI Event

**対応:** SSP 2.8.51

### 書式

`OnPictureViewerOpen`

### 引数・Reference

- **Reference0**: ドロップされたファイルパス。複数ファイル/ディレクトリがあればbyte値1で区切る。
- **Reference1**: ドロップされたキャラクターのスコープ番号。本体側0、相方1、3人目以降は2以降。
- **Reference2**: ドロップされたファイルのMIMEタイプ。複数ファイル/ディレクトリがあればbyte値1で区切る。

### 説明

ファイルがDnDされて、OnFileDrop2にゴーストが応答せず(または[`\![execute,dropdefault,file]`](../../sakura-script/misc/bang-execute-dropdefault-file-.-bang-execute-dropdefault-url-URL.md)を実行して\[2.9.10\])、かつ画像ビューアーが開かれた際に発生。ReferenceはOnFileDrop2と同一。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/sakura-script/misc/bang-execute-dropdefault-file-.-bang-execute-dropdefault-url-URL.md](list/sakura-script/misc/bang-execute-dropdefault-file-.-bang-execute-dropdefault-url-URL.md)

- 目次: list/shiori-event/file-drop/index.md

---

## OnArchiveViewerOpen

<!-- source: list/shiori-event/file-drop/OnArchiveViewerOpen.md -->
**カテゴリ:** ファイルドロップイベント

**分類:** SHIORI Event

**対応:** SSP 2.8.57

### 書式

`OnArchiveViewerOpen`

### 引数・Reference

- **Reference0**: ドロップされたファイルパス。複数ファイル/ディレクトリがあればbyte値1で区切る。
- **Reference1**: ドロップされたキャラクターのスコープ番号。本体側0、相方1、3人目以降は2以降。
- **Reference2**: ドロップされたファイルのMIMEタイプ。複数ファイル/ディレクトリがあればbyte値1で区切る。

### 説明

ファイルがDnDされて、OnFileDrop2にゴーストが応答せず(または[`\![execute,dropdefault,file]`](../../sakura-script/misc/bang-execute-dropdefault-file-.-bang-execute-dropdefault-url-URL.md)を実行して\[2.9.10\])、かつアーカイブビューアーが開かれた際に発生。ReferenceはOnFileDrop2と同一。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/sakura-script/misc/bang-execute-dropdefault-file-.-bang-execute-dropdefault-url-URL.md](list/sakura-script/misc/bang-execute-dropdefault-file-.-bang-execute-dropdefault-url-URL.md)

- 目次: list/shiori-event/file-drop/index.md

---

## OnOtherObjectDropping

<!-- source: list/shiori-event/file-drop/OnOtherObjectDropping.md -->
**カテゴリ:** ファイルドロップイベント

**分類:** SHIORI Event

**対応:** SSP 2.6.41

### 書式

`OnOtherObjectDropping`

### 引数・Reference

- **Reference0**: ドロップされたキャラクターのスコープ番号。本体側0、相方1、3人目以降は2以降。
- **Reference1**: ドロップされたものの名前(OSの言語設定に影響される)。<br /> 複数ある場合はバイト値1区切り。
- **Reference2**: ドロップされたもののOSの言語設定に識別されないIDのようなもの。<br /> 複数ある場合はバイト値1区切り。以下はWindows上の例。 - PC(マイコンピュータ) = ::\{20D04FE0-3AEA-1069-A2D8-08002B30309D\} - ゴミ箱 = ::\{645FF040-5081-101B-9F08-00AA002F954E\} - (マイ)ネットワーク = ::\{F02C1A0D-BE21-4350-88B0-7367FC96EF3C\}

### 説明

「ファイル」として扱えないもののカーソルがゴースト上に乗った際に発生。例：Windowsの「マイコンピュータ」など

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/file-drop/index.md

---

## OnOtherObjectDropped

<!-- source: list/shiori-event/file-drop/OnOtherObjectDropped.md -->
**カテゴリ:** ファイルドロップイベント

**分類:** SHIORI Event

**対応:** SSP 2.6.41

### 書式

`OnOtherObjectDropped`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

「ファイル」として扱えないものをゴースト上にドロップした際に発生。例：Windowsの「マイコンピュータ」など。<br />
Referenceは OnOtherObjectDropping とまったく同じ。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/file-drop/index.md

---

## OnDirectoryDrop

<!-- source: list/shiori-event/file-drop/OnDirectoryDrop.md -->
**カテゴリ:** ファイルドロップイベント

**分類:** SHIORI Event

**対応:** SSP / CROW

### 書式

`OnDirectoryDrop`

### 引数・Reference

- **Reference0**: ドロップされたディレクトリのパス。
- **Reference1**: ドロップされたキャラクターのスコープ番号。本体側0、相方1、3人目以降は2以降。

### 説明

ディレクトリがDnD された際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/file-drop/index.md

---

## OnWallpaperChange

<!-- source: list/shiori-event/file-drop/OnWallpaperChange.md -->
**カテゴリ:** ファイルドロップイベント

**分類:** SHIORI Event

**対応:** Materia / SSP / CROW

### 書式

`OnWallpaperChange`

### 引数・Reference

- **Reference0**: ドロップされたファイルパス。
- **Reference1**: ※SSPのみ　ドロップされたキャラクターのスコープ番号。(本体側0,相方1...)

### 説明

画像ファイルのDnDによって壁紙が変更された際に発生。<br />
OS側で壁紙が変更されたことの通知は[OnDesktopWallpaperChange](../os-state/OnDesktopWallpaperChange.md)。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event/os-state/OnDesktopWallpaperChange.md](list/shiori-event/os-state/OnDesktopWallpaperChange.md)

- 目次: list/shiori-event/file-drop/index.md

---

## OnUpdatedataCreating

<!-- source: list/shiori-event/file-drop/OnUpdatedataCreating.md -->
**カテゴリ:** ファイルドロップイベント

**分類:** SHIORI Event

**対応:** Materia / SSP / CROW

### 書式

`OnUpdatedataCreating`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

ゴーストフォルダがDnDされた際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/file-drop/index.md

---

## OnUpdatedataCreated

<!-- source: list/shiori-event/file-drop/OnUpdatedataCreated.md -->
**カテゴリ:** ファイルドロップイベント

**分類:** SHIORI Event

**対応:** Materia / SSP / CROW

### 書式

`OnUpdatedataCreated`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

updates2.dauが作成された際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/file-drop/index.md

---

## OnNarCreating

<!-- source: list/shiori-event/file-drop/OnNarCreating.md -->
**カテゴリ:** ファイルドロップイベント

**分類:** SHIORI Event

**対応:** Materia / SSP / CROW

### 書式

`OnNarCreating`

### 引数・Reference

- **Reference0**: narにするオブジェクト名。
- **Reference1**: 作成されるnarのファイル名と絶対パス。
- **Reference2**: [※識別子](../install/caption_install-identifier.md)。インストールの識別子参照。

### 説明

install.txtの入ったゴーストフォルダがDnDされた際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event/install/caption_install-identifier.md](list/shiori-event/install/caption_install-identifier.md)

- 目次: list/shiori-event/file-drop/index.md

---

## OnNarCreated

<!-- source: list/shiori-event/file-drop/OnNarCreated.md -->
**カテゴリ:** ファイルドロップイベント

**分類:** SHIORI Event

**対応:** Materia / SSP / CROW

### 書式

`OnNarCreated`

### 引数・Reference

- **Reference0**: narにするオブジェクト名。
- **Reference1**: 作成されたnarのファイル名と絶対パス。
- **Reference2**: [※識別子](../install/caption_install-identifier.md)。インストールの識別子参照。

### 説明

narファイルが作成された際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event/install/caption_install-identifier.md](list/shiori-event/install/caption_install-identifier.md)

- 目次: list/shiori-event/file-drop/index.md

---

## OnURLDragDropping

<!-- source: list/shiori-event/url-drop/OnURLDragDropping.md -->
**カテゴリ:** URLドロップイベント

**分類:** SHIORI Event

**対応:** SSP 2.6.37

### 書式

`OnURLDragDropping`

### 引数・Reference

- **Reference0**: ドロップされたURL。
- **Reference1**: ドロップされたキャラクターのスコープ番号。本体側0、相方1、3人目以降は2以降。

### 説明

URLがドロップされようとして、マウスカーソルが重なった際に発生。<br />
このイベントは受け入れ可能なすべてのURLで発生する。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/url-drop/index.md

---

## OnURLDropping

<!-- source: list/shiori-event/url-drop/OnURLDropping.md -->
**カテゴリ:** URLドロップイベント

**分類:** SHIORI Event

**対応:** Materia / SSP Ref1は2.6.36 / CROW

### 書式

`OnURLDropping`

### 引数・Reference

- **Reference0**: ドロップされたURL。
- **Reference1**: ドロップされたキャラクターのスコープ番号。本体側0、相方1、3人目以降は2以降。

### 説明

URLがドロップされた後で、ダウンロードを開始する時に発生。<br />
このイベントはダウンロード処理前に発生する。他(homeurlインストールやfeed(RSS)インストール)では発生しない。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/url-drop/index.md

---

## OnURLDropped

<!-- source: list/shiori-event/url-drop/OnURLDropped.md -->
**カテゴリ:** URLドロップイベント

**分類:** SHIORI Event

**対応:** Materia / SSP Ref1,2は2.6.36 / CROW

### 書式

`OnURLDropped`

### 引数・Reference

- **Reference0**: ダウンロードし終わったファイルのローカルパス。
- **Reference1**: ドロップされたURL。
- **Reference2**: ドロップされたキャラクターのスコープ番号。本体側0、相方1、3人目以降は2以降。

### 説明

ドロップされたURLを受領し終わった際に発生。<br />
このイベントはNARインストールの直前、ダウンロード処理完了直後に発生する。他(homeurlインストールやfeed(RSS)インストール)では発生しない。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/url-drop/index.md

---

## OnURLDropFailure

<!-- source: list/shiori-event/url-drop/OnURLDropFailure.md -->
**カテゴリ:** URLドロップイベント

**分類:** SHIORI Event

**対応:** Materia / SSP Ref2,3は2.6.36 / CROW

### 書式

`OnURLDropFailure`

### 引数・Reference

- **Reference0**: ダウンロードし終わった分のファイルのローカルパス。
- **Reference1**: [※失敗理由](../network-update/caption_updateresultfailure.md)
- **Reference2**: ドロップされたURL。
- **Reference3**: ドロップされたキャラクターのスコープ番号。本体側0、相方1、3人目以降は2以降。

### 説明

ドロップされたURLの受領に失敗したかキャンセルされた際に発生。<br />
このイベントはNARインストールを試行しようとして失敗した際に発生する。他(homeurlインストールやfeed(RSS)インストール)では発生しない。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event/network-update/caption_updateresultfailure.md](list/shiori-event/network-update/caption_updateresultfailure.md)

- 目次: list/shiori-event/url-drop/index.md

---

## OnURLQuery

<!-- source: list/shiori-event/url-drop/OnURLQuery.md -->
**カテゴリ:** URLドロップイベント

**分類:** SHIORI Event

**対応:** SSP Ref3は2.6.35

### 書式

`OnURLQuery`

### 引数・Reference

- **Reference0**: URLパス。
- **Reference1**: 本体の場合は0、相方の場合は1。SSP/CROWでは2以降もある。
- **Reference2**: ドロップされたURLのMIMEタイプ
- **Reference3**: 反応しなかった場合にSSPがこの後実行予定の処理。<br /> feed・nar・homeurl・ical・ssf・unknownのいずれか。<br /> unknownの場合は本体が処理に対応できないURLであり、本体側ではこれ以上の処理ができないことを示す。<br /> それ以外はReference0とともにそのまま [`\![execute,dropdefault,url]`](../../sakura-script/misc/bang-execute-dropdefault-file-.-bang-execute-dropdefault-url-URL.md)\[2.9.10\] または [`\![execute,install,url]`](../../sakura-script/misc/bang-execute-install-url-URL.md) に渡すと処理の続きが行われる。

### 説明

URLがキャラクターウィンドウにドラッグ＆ドロップされた際に通知される。<br />
これに対してスクリプトを返すと、通常のダウンロード処理がキャンセルされる。<br />
ゴースト側でURLを独自に処理したい場合のみスクリプトを返すこと。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/sakura-script/misc/bang-execute-dropdefault-file-.-bang-execute-dropdefault-url-URL.md](list/sakura-script/misc/bang-execute-dropdefault-file-.-bang-execute-dropdefault-url-URL.md)
- [list/sakura-script/misc/bang-execute-install-url-URL.md](list/sakura-script/misc/bang-execute-install-url-URL.md)

- 目次: list/shiori-event/url-drop/index.md

---

## OnXUkagakaLinkOpen

<!-- source: list/shiori-event/url-drop/OnXUkagakaLinkOpen.md -->
**カテゴリ:** URLドロップイベント

**分類:** SHIORI Event

**対応:** SSP

### 書式

`OnXUkagakaLinkOpen`

### 引数・Reference

- **Reference0**: info=以降に指定した文字列(URLデコード済)

### 説明

下記形式のWeb関連づけを開いた、またはドロップした場合に、指定したゴーストに通知される。<br />
x-ukagaka-link:type=event&ghost=(descript.txtの"name"か"sakura.name")&info=(Reference0に入る文字列)<br />
文字コードはUTF-8固定＋URLエンコード済<br />
サンプル：[x-ukagaka-link:type=event&ghost=Emily&info=sweet-potato-feeding](x-ukagaka-link:type=event&ghost=Emily&info=sweet-potato-feeding)<br />
*SecurityLevelは必ずexternalになる。*<br />
\[2.9.41\] SSPが起動していない状態でこのリンクから起動した場合は、指定したゴーストを起動し、起動後に通知する。すでにSSPが起動している場合は、起動中のゴーストにだけ通知し、ゴーストの追加起動はしない。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/url-drop/index.md

---

## OnUpdateProcessExec

<!-- source: list/shiori-event/network-update/OnUpdateProcessExec.md -->
**カテゴリ:** ネットワーク更新イベント

**分類:** SHIORI Event

**対応:** SSP 2.6.23

### 書式

`OnUpdateProcessExec`

### 引数・Reference

- **Reference0**: manual : メニューから更新の操作をした。<br /> auto : あらかじめ設定した定期自動更新処理が動いた。<br /> testonly : 開発用パレットのUpdate Full Checkを実行した。

### 説明

メニューなどから更新を実行する指示がなされた場合に発生する。<br />
このイベントに対して何かスクリプトを返すと、更新処理をカスタマイズできる。<br />
イベントを無視した場合は標準の更新処理に自動的に移行する。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/network-update/index.md

---

## OnUpdateBegin

<!-- source: list/shiori-event/network-update/OnUpdateBegin.md -->
**カテゴリ:** ネットワーク更新イベント

**分類:** SHIORI Event

**対応:** Materia / SSP / CROW / Ninix

### 書式

`OnUpdateBegin`

### 引数・Reference

- **Reference0**: ゴースト名。
- **Reference1**: フルパス。
- **Reference3**: CROW：ゴースト更新の際はghost・本体更新の際はbaseware<br /> SSP：[※更新対象種別](caption_updatetype.md)
- **Reference4**: SSP 2.3：[※更新実行理由](caption_updatereason.md)。

### 説明

ネットワーク更新開始が指示された際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event/network-update/caption_updatetype.md](list/shiori-event/network-update/caption_updatetype.md)
- [list/shiori-event/network-update/caption_updatereason.md](list/shiori-event/network-update/caption_updatereason.md)

- 目次: list/shiori-event/network-update/index.md

---

## OnUpdateReady

<!-- source: list/shiori-event/network-update/OnUpdateReady.md -->
**カテゴリ:** ネットワーク更新イベント

**分類:** SHIORI Event

**対応:** Materia / SSP / CROW / Ninix

### 書式

`OnUpdateReady`

### 引数・Reference

- **Reference0**: 更新を行うファイルの総数から1引かれたもの（0から始まる連番）。
- **Reference1**: カンマでセパレートされた更新されたファイル名のリスト。
- **Reference3**: 更新対象種別。<br /> (shell ghost balloon headline plugin)<br />
- **Reference4**: SSP 2.3：[※更新実行理由](caption_updatereason.md)。

### 説明

更新ファイルが確認された際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event/network-update/caption_updatereason.md](list/shiori-event/network-update/caption_updatereason.md)

- 目次: list/shiori-event/network-update/index.md

---

## OnUpdateComplete

<!-- source: list/shiori-event/network-update/OnUpdateComplete.md -->
**カテゴリ:** ネットワーク更新イベント

**分類:** SHIORI Event

**対応:** Materia / SSP / CROW / Ninix

### 書式

`OnUpdateComplete`

### 引数・Reference

- **Reference0**: [※成功理由](caption_updateresultcomplete.md)
- **Reference1**: カンマでセパレートされた更新されたファイル名のリスト。
- **Reference3**: CROW：ゴースト更新の際はghost本体更新の際はbaseware。<br /> SSP：[※更新対象種別](caption_updatetype.md)
- **Reference4**: SSP 2.3：[※更新実行理由](caption_updatereason.md)。

### 説明

ネットワーク更新が成功し完了した際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event/network-update/caption_updateresultcomplete.md](list/shiori-event/network-update/caption_updateresultcomplete.md)
- [list/shiori-event/network-update/caption_updatetype.md](list/shiori-event/network-update/caption_updatetype.md)
- [list/shiori-event/network-update/caption_updatereason.md](list/shiori-event/network-update/caption_updatereason.md)

- 目次: list/shiori-event/network-update/index.md

---

## OnUpdateFailure

<!-- source: list/shiori-event/network-update/OnUpdateFailure.md -->
**カテゴリ:** ネットワーク更新イベント

**分類:** SHIORI Event

**対応:** Materia / SSP / CROW / Ninix

### 書式

`OnUpdateFailure`

### 引数・Reference

- **Reference0**: [※失敗理由](caption_updateresultfailure.md)
- **Reference1**: カンマでセパレートされた更新されたファイル名のリスト。<br /> ※SSPのみ　失敗したファイル名。
- **Reference3**: CROW：ゴースト更新の際はghost本体更新の際はbaseware。<br /> SSP：[※更新対象種別](caption_updatetype.md)
- **Reference4**: SSP 2.3：[※更新実行理由](caption_updatereason.md)。

### 説明

ネットワーク更新に失敗した際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event/network-update/caption_updateresultfailure.md](list/shiori-event/network-update/caption_updateresultfailure.md)
- [list/shiori-event/network-update/caption_updatetype.md](list/shiori-event/network-update/caption_updatetype.md)
- [list/shiori-event/network-update/caption_updatereason.md](list/shiori-event/network-update/caption_updatereason.md)

- 目次: list/shiori-event/network-update/index.md

---

## OnUpdate.OnDownloadBegin

<!-- source: list/shiori-event/network-update/OnUpdate.OnDownloadBegin.md -->
**カテゴリ:** ネットワーク更新イベント

**分類:** SHIORI Event

**対応:** Materia / SSP / CROW / Ninix

### 書式

`OnUpdate.OnDownloadBegin`

### 引数・Reference

- **Reference0**: ダウンロードするファイル名。
- **Reference1**: （CROW以外）ダウンロード中の更新ファイルの番号（0から始まる連番）。
- **Reference2**: （CROW以外）更新を行うファイルの総数から1引かれたもの（0から始まる連番）。
- **Reference3**: （SSPのみ）[※更新対象種別](caption_updatetype.md)。
- **Reference4**: SSP 2.3：[※更新実行理由](caption_updatereason.md)。

### 説明

ファイルダウンロード開始の際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event/network-update/caption_updatetype.md](list/shiori-event/network-update/caption_updatetype.md)
- [list/shiori-event/network-update/caption_updatereason.md](list/shiori-event/network-update/caption_updatereason.md)

- 目次: list/shiori-event/network-update/index.md

---

## OnUpdate.OnMD5CompareBegin

<!-- source: list/shiori-event/network-update/OnUpdate.OnMD5CompareBegin.md -->
**カテゴリ:** ネットワーク更新イベント

**分類:** SHIORI Event

**対応:** Materia / SSP / CROW / Ninix

### 書式

`OnUpdate.OnMD5CompareBegin`

### 引数・Reference

- **Reference0**: 比較するファイル名。
- **Reference1**: 正しいMD5値。
- **Reference2**: 落としたファイルのMD5値。
- **Reference3**: SSP　[※更新対象種別](caption_updatetype.md)
- **Reference4**: SSP 2.3：[※更新実行理由](caption_updatereason.md)。

### 説明

MD5の照合開始の際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event/network-update/caption_updatetype.md](list/shiori-event/network-update/caption_updatetype.md)
- [list/shiori-event/network-update/caption_updatereason.md](list/shiori-event/network-update/caption_updatereason.md)

- 目次: list/shiori-event/network-update/index.md

---

## OnUpdate.OnMD5CompareComplete

<!-- source: list/shiori-event/network-update/OnUpdate.OnMD5CompareComplete.md -->
**カテゴリ:** ネットワーク更新イベント

**分類:** SHIORI Event

**対応:** Materia / SSP / CROW / Ninix

### 書式

`OnUpdate.OnMD5CompareComplete`

### 引数・Reference

- **Reference0**: 落としたファイル名。
- **Reference1**: 正しいMD5値。
- **Reference2**: 落としたファイルのMD5値。
- **Reference3**: SSP　[※更新対象種別](caption_updatetype.md)
- **Reference4**: SSP 2.3：[※更新実行理由](caption_updatereason.md)。

### 説明

MD5が一致した際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event/network-update/caption_updatetype.md](list/shiori-event/network-update/caption_updatetype.md)
- [list/shiori-event/network-update/caption_updatereason.md](list/shiori-event/network-update/caption_updatereason.md)

- 目次: list/shiori-event/network-update/index.md

---

## OnUpdate.OnMD5CompareFailure

<!-- source: list/shiori-event/network-update/OnUpdate.OnMD5CompareFailure.md -->
**カテゴリ:** ネットワーク更新イベント

**分類:** SHIORI Event

**対応:** Materia / SSP / CROW / Ninix

### 書式

`OnUpdate.OnMD5CompareFailure`

### 引数・Reference

- **Reference0**: 落としたファイル名。
- **Reference1**: 正しいMD5値。
- **Reference2**: 落としたファイルのMD5値。
- **Reference3**: SSP　[※更新対象種別](caption_updatetype.md)
- **Reference4**: SSP 2.3：[※更新実行理由](caption_updatereason.md)。

### 説明

MD5が一致しなかった際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event/network-update/caption_updatetype.md](list/shiori-event/network-update/caption_updatetype.md)
- [list/shiori-event/network-update/caption_updatereason.md](list/shiori-event/network-update/caption_updatereason.md)

- 目次: list/shiori-event/network-update/index.md

---

## OnUpdateOtherBegin

<!-- source: list/shiori-event/network-update/OnUpdateOtherBegin.md -->
**カテゴリ:** ネットワーク更新イベント

**分類:** SHIORI Event

**対応:** SSP

### 書式

`OnUpdateOtherBegin`

### 引数・Reference

- **Reference0**: ゴースト名。
- **Reference1**: フルパス。
- **Reference3**: [※更新対象種別](caption_updatetype.md)
- **Reference4**: SSP 2.3：[※更新実行理由](caption_updatereason.md)。

### 説明

ゴースト以外のネットワーク更新開始が指示された際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event/network-update/caption_updatetype.md](list/shiori-event/network-update/caption_updatetype.md)
- [list/shiori-event/network-update/caption_updatereason.md](list/shiori-event/network-update/caption_updatereason.md)

- 目次: list/shiori-event/network-update/index.md

---

## OnUpdateOtherReady

<!-- source: list/shiori-event/network-update/OnUpdateOtherReady.md -->
**カテゴリ:** ネットワーク更新イベント

**分類:** SHIORI Event

**対応:** SSP

### 書式

`OnUpdateOtherReady`

### 引数・Reference

- **Reference0**: 更新を行うファイルの総数から1引かれたもの（0から始まる連番）。
- **Reference1**: カンマでセパレートされた更新されたファイル名のリスト。
- **Reference3**: [※更新対象種別](caption_updatetype.md)
- **Reference4**: SSP 2.3：[※更新実行理由](caption_updatereason.md)。

### 説明

ゴースト以外の更新ファイルが確認された際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event/network-update/caption_updatetype.md](list/shiori-event/network-update/caption_updatetype.md)
- [list/shiori-event/network-update/caption_updatereason.md](list/shiori-event/network-update/caption_updatereason.md)

- 目次: list/shiori-event/network-update/index.md

---

## OnUpdateOtherComplete

<!-- source: list/shiori-event/network-update/OnUpdateOtherComplete.md -->
**カテゴリ:** ネットワーク更新イベント

**分類:** SHIORI Event

**対応:** SSP

### 書式

`OnUpdateOtherComplete`

### 引数・Reference

- **Reference0**: [※成功理由](caption_updateresultcomplete.md)
- **Reference1**: カンマでセパレートされた更新されたファイル名のリスト。
- **Reference3**: [※更新対象種別](caption_updatetype.md)
- **Reference4**: SSP 2.3：[※更新実行理由](caption_updatereason.md)。

### 説明

ゴースト以外のネットワーク更新が成功し完了した際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event/network-update/caption_updateresultcomplete.md](list/shiori-event/network-update/caption_updateresultcomplete.md)
- [list/shiori-event/network-update/caption_updatetype.md](list/shiori-event/network-update/caption_updatetype.md)
- [list/shiori-event/network-update/caption_updatereason.md](list/shiori-event/network-update/caption_updatereason.md)

- 目次: list/shiori-event/network-update/index.md

---

## OnUpdateOtherFailure

<!-- source: list/shiori-event/network-update/OnUpdateOtherFailure.md -->
**カテゴリ:** ネットワーク更新イベント

**分類:** SHIORI Event

**対応:** SSP

### 書式

`OnUpdateOtherFailure`

### 引数・Reference

- **Reference0**: [※失敗理由](caption_updateresultfailure.md)
- **Reference1**: カンマでセパレートされた更新されたファイル名のリスト。
- **Reference3**: [※更新対象種別](caption_updatetype.md)
- **Reference4**: SSP 2.3：[※更新実行理由](caption_updatereason.md)。

### 説明

ゴースト以外のネットワーク更新に失敗した際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event/network-update/caption_updateresultfailure.md](list/shiori-event/network-update/caption_updateresultfailure.md)
- [list/shiori-event/network-update/caption_updatetype.md](list/shiori-event/network-update/caption_updatetype.md)
- [list/shiori-event/network-update/caption_updatereason.md](list/shiori-event/network-update/caption_updatereason.md)

- 目次: list/shiori-event/network-update/index.md

---

## OnUpdateOther.OnDownloadBegin

<!-- source: list/shiori-event/network-update/OnUpdateOther.OnDownloadBegin.md -->
**カテゴリ:** ネットワーク更新イベント

**分類:** SHIORI Event

**対応:** SSP

### 書式

`OnUpdateOther.OnDownloadBegin`

### 引数・Reference

- **Reference0**: ダウンロードするファイル名。
- **Reference1**: ダウンロード中の更新ファイルの番号（0から始まる連番）。
- **Reference2**: 更新を行うファイルの総数から1引かれたもの（0から始まる連番）。
- **Reference3**: [※更新対象種別](caption_updatetype.md)
- **Reference4**: SSP 2.3：[※更新実行理由](caption_updatereason.md)。

### 説明

ゴースト以外のファイルダウンロード開始の際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event/network-update/caption_updatetype.md](list/shiori-event/network-update/caption_updatetype.md)
- [list/shiori-event/network-update/caption_updatereason.md](list/shiori-event/network-update/caption_updatereason.md)

- 目次: list/shiori-event/network-update/index.md

---

## OnUpdateOther.OnMD5CompareBegin

<!-- source: list/shiori-event/network-update/OnUpdateOther.OnMD5CompareBegin.md -->
**カテゴリ:** ネットワーク更新イベント

**分類:** SHIORI Event

**対応:** SSP

### 書式

`OnUpdateOther.OnMD5CompareBegin`

### 引数・Reference

- **Reference0**: 比較するファイル名。
- **Reference1**: 正しいMD5値。
- **Reference2**: 落としたファイルのMD5値。
- **Reference3**: [※更新対象種別](caption_updatetype.md)
- **Reference4**: SSP 2.3：[※更新実行理由](caption_updatereason.md)。

### 説明

ゴースト以外のMD5の照合開始の際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event/network-update/caption_updatetype.md](list/shiori-event/network-update/caption_updatetype.md)
- [list/shiori-event/network-update/caption_updatereason.md](list/shiori-event/network-update/caption_updatereason.md)

- 目次: list/shiori-event/network-update/index.md

---

## OnUpdateOther.OnMD5CompareComplete

<!-- source: list/shiori-event/network-update/OnUpdateOther.OnMD5CompareComplete.md -->
**カテゴリ:** ネットワーク更新イベント

**分類:** SHIORI Event

**対応:** SSP

### 書式

`OnUpdateOther.OnMD5CompareComplete`

### 引数・Reference

- **Reference1**: 正しいMD5値。
- **Reference2**: 落としたファイルのMD5値。
- **Reference3**: [※更新対象種別](caption_updatetype.md)
- **Reference4**: SSP 2.3：[※更新実行理由](caption_updatereason.md)。

### 説明

ゴースト以外のMD5が一致した際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event/network-update/caption_updatetype.md](list/shiori-event/network-update/caption_updatetype.md)
- [list/shiori-event/network-update/caption_updatereason.md](list/shiori-event/network-update/caption_updatereason.md)

- 目次: list/shiori-event/network-update/index.md

---

## OnUpdateOther.OnMD5CompareFailure

<!-- source: list/shiori-event/network-update/OnUpdateOther.OnMD5CompareFailure.md -->
**カテゴリ:** ネットワーク更新イベント

**分類:** SHIORI Event

**対応:** SSP

### 書式

`OnUpdateOther.OnMD5CompareFailure`

### 引数・Reference

- **Reference1**: 正しいMD5値。
- **Reference2**: 落としたファイルのMD5値。
- **Reference3**: [※更新対象種別](caption_updatetype.md)
- **Reference4**: SSP 2.3：[※更新実行理由](caption_updatereason.md)。

### 説明

ゴースト以外のMD5が一致しなかった際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event/network-update/caption_updatetype.md](list/shiori-event/network-update/caption_updatetype.md)
- [list/shiori-event/network-update/caption_updatereason.md](list/shiori-event/network-update/caption_updatereason.md)

- 目次: list/shiori-event/network-update/index.md

---

## OnUpdateCheckComplete

<!-- source: list/shiori-event/network-update/OnUpdateCheckComplete.md -->
**カテゴリ:** ネットワーク更新イベント

**分類:** SHIORI Event

**対応:** SSP

### 書式

`OnUpdateCheckComplete`

### 引数・Reference

- **Reference0**: 更新ファイルがあった場合は、更新を行うファイルの総数（OnUpdateReady と異なり、1は引かれない）。<br /> 更新ファイルが無かった場合は none。
- **Reference1**: カンマでセパレートされた更新されたファイル名のリスト。
- **Reference3**: [※更新対象種別](caption_updatetype.md)
- **Reference4**: SSP 2.3：更新実行理由。scriptのみ。

### 説明

ネットワーク更新のチェックに成功した際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event/network-update/caption_updatetype.md](list/shiori-event/network-update/caption_updatetype.md)

- 目次: list/shiori-event/network-update/index.md

---

## OnUpdateCheckFailure

<!-- source: list/shiori-event/network-update/OnUpdateCheckFailure.md -->
**カテゴリ:** ネットワーク更新イベント

**分類:** SHIORI Event

**対応:** SSP

### 書式

`OnUpdateCheckFailure`

### 引数・Reference

- **Reference0**: [※失敗理由](caption_updateresultfailure.md)
- **Reference4**: SSP 2.3：更新実行理由。scriptのみ。

### 説明

ネットワーク更新のチェックに失敗した際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event/network-update/caption_updateresultfailure.md](list/shiori-event/network-update/caption_updateresultfailure.md)

- 目次: list/shiori-event/network-update/index.md

---

## OnUpdateResult

<!-- source: list/shiori-event/network-update/OnUpdateResult.md -->
**カテゴリ:** ネットワーク更新イベント

**分類:** SHIORI Event

**対応:** SSP

### 書式

`OnUpdateResult`

### 引数・Reference

- **Reference\**: *: 更新を実行した順に、更新結果が以下のフォーマットで入っている（`\1`はバイト値1）

### 説明

ネットワーク更新を実行した際に発生し、バルーン・シェル一括更新機能も含めてすべての更新結果を一括で通知する。


  (※1)\[`\1`\](※2)\[`\1`\](※3)\[`\1`\](※4)<br />
  または<br />
  (※1)\[`\1`\](※2)\[`\1`\](※3)

  - ※1……[ネットワーク更新対象の種別](caption_updatetype.md)
  - ※2……成功時「OK」　失敗時「NG」
  - ※3……成功した場合は更新ファイル数(更新ファイルなし=noneの場合0)、失敗した場合は[失敗理由](caption_updateresultfailure.md)。
  - ※4……失敗して、かつ失敗原因のファイルがわかる場合、そのファイル名。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event/network-update/caption_updatetype.md](list/shiori-event/network-update/caption_updatetype.md)
- [list/shiori-event/network-update/caption_updateresultfailure.md](list/shiori-event/network-update/caption_updateresultfailure.md)

- 目次: list/shiori-event/network-update/index.md

---

## OnUpdateResultEx

<!-- source: list/shiori-event/network-update/OnUpdateResultEx.md -->
**カテゴリ:** ネットワーク更新イベント

**分類:** SHIORI Event

**対応:** SSP

### 書式

`OnUpdateResultEx`

### 引数・Reference

- **Reference\**: *: 更新を実行した順に、更新結果が以下のフォーマットで入っている（`\1`はバイト値1）

### 説明

ネットワーク更新を実行した際に発生し、バルーン・シェル一括更新機能も含めてすべての更新結果を一括で通知する。


  (※1)\[`\1`\](※2)\[`\1`\](※3)\[`\1`\](※4)\[`\1`\](※5)<br />
  または<br />
  (※1)\[`\1`\](※2)\[`\1`\](※3)\[`\1`\](※4)

  - ※1……ネットワーク更新対象の名前
  - ※2……[ネットワーク更新対象の種別](caption_updatetype.md)
  - ※3……成功時「OK」　失敗時「NG」
  - ※4……成功した場合は更新ファイル数(更新ファイルなし=noneの場合0)、失敗した場合は[失敗理由](caption_updateresultfailure.md)。
  - ※5……失敗して、かつ失敗原因のファイルがわかる場合、そのファイル名。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event/network-update/caption_updatetype.md](list/shiori-event/network-update/caption_updatetype.md)
- [list/shiori-event/network-update/caption_updateresultfailure.md](list/shiori-event/network-update/caption_updateresultfailure.md)

- 目次: list/shiori-event/network-update/index.md

---

## OnUpdateCheckResult

<!-- source: list/shiori-event/network-update/OnUpdateCheckResult.md -->
**カテゴリ:** ネットワーク更新イベント

**分類:** SHIORI Event

**対応:** SSP

### 書式

`OnUpdateCheckResult`

### 引数・Reference

- **Reference\**: *: OnUpdateResultと同じ

### 説明

更新チェックのみオプションをつけた時に最後に発生。OnUpdateResultのエクスプローラ版。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/network-update/index.md

---

## OnUpdateCheckResultEx

<!-- source: list/shiori-event/network-update/OnUpdateCheckResultEx.md -->
**カテゴリ:** ネットワーク更新イベント

**分類:** SHIORI Event

**対応:** SSP

### 書式

`OnUpdateCheckResultEx`

### 引数・Reference

- **Reference\**: *: OnUpdateResultExと同じ

### 説明

更新チェックのみオプションをつけた時に最後に発生。OnUpdateResultExのエクスプローラ版。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/network-update/index.md

---

## OnUpdateResultExplorer

<!-- source: list/shiori-event/network-update/OnUpdateResultExplorer.md -->
**カテゴリ:** ネットワーク更新イベント

**分類:** SHIORI Event

**対応:** SSP

### 書式

`OnUpdateResultExplorer`

### 引数・Reference

- **Reference\**: *: OnUpdateResultと同じ

### 説明

ゴーストエクスプローラからネットワーク更新を実行した際に発生。OnUpdateResultのエクスプローラ版。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/network-update/index.md

---

## ネットワーク更新成功理由

<!-- source: list/shiori-event/network-update/caption_updateresultcomplete.md -->
**分類:** SHIORI Event

### 書式

`ネットワーク更新成功理由`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

- **none**: 更新するファイルが無かった。
- **changed**: 更新された。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/network-update/index.md

---

## ネットワーク失敗理由

<!-- source: list/shiori-event/network-update/caption_updateresultfailure.md -->
**分類:** SHIORI Event

### 書式

`ネットワーク失敗理由`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

- **timeout**: タイムアウトした。
- **too slow**: *SSPではtimeoutになるため不出*。回線が非常に重い。
- **md5 miss**: MD5が一致しなかった。
- **artificial**: ユーザ操作による更新中断。
- **404 等**: そのステータスコードでの失敗。
- **fileio**: ※SSPのみ。容量不足による更新対象への書き込み失敗。
- **readonly**: ※SSPのみ。読み取り専用フラグによる更新対象への書き込み失敗。ファイルやフォルダに読み取り専用フラグがついていると発生。
- **virusdetect**: ※SSPのみ。データ内にウイルスを検出した可能性がある。 \[2.5.15\]
- **toomanyredirect**: ※SSPのみ。リダイレクトが発生しすぎたので処理を中止した。 \[2.5.15\]
- **executing**: ※SSPのみ。すでに更新を実行中のため、二重起動を阻止した。 \[2.5.26\]
- **parse**: ※SSPのみ。取得はできたが、内容の解析に失敗した。rss-get/rss-post・ical-get/ical-postで発生する。
- **downloading**: ※SSPのみ。同じURLの取得がすでに進行中のため、二重取得を阻止した。execute-http/rss/icalで発生する。 \[2.8.90\]
- **paramerror**: ※SSPのみ。更新実行タグの設定ミスにより更新を実行できなかった。 \[2.5.26\]

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/network-update/index.md

---

## ネットワーク更新対象の種別

<!-- source: list/shiori-event/network-update/caption_updatetype.md -->
**分類:** SHIORI Event

### 書式

`ネットワーク更新対象の種別`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

- ghost
- shell
- balloon
- plugin
- headline
- baseware　※CROWのみ

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/network-update/index.md

---

## ネットワーク更新理由

<!-- source: list/shiori-event/network-update/caption_updatereason.md -->
**分類:** SHIORI Event

### 書式

`ネットワーク更新理由`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

- **auto**: SSPの設定などによる自動更新。
- **manual**: オーナードローメニューからの選択などによる手動実行。
- **script**: さくらスクリプトタグ（[`\![updatebymyself]`](../../sakura-script/event/bang-updatebymyself.md)など）による更新。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/sakura-script/event/bang-updatebymyself.md](list/sakura-script/event/bang-updatebymyself.md)

- 目次: list/shiori-event/network-update/index.md

---

## ネットワーク更新イベントの発生順序

<!-- source: list/shiori-event/network-update/caption_updateorder.md -->
**分類:** SHIORI Event

### 書式

`ネットワーク更新イベントの発生順序`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

SSPの通常のネットワーク更新（ゴースト更新）でのイベント発生順序は以下の通り。

1. OnUpdateProcessExec　※メニューなどからの実行時のみ。スクリプトを返した場合、以降の標準の更新処理は行われない。

2. OnUpdateBegin

3. OnUpdateReady　※更新ファイルがあった場合のみ。更新ファイルが無い場合は、以降のイベントは飛ばして OnUpdateComplete（Reference0 が none）が発生する。

4. 更新ファイル1つごとに、以下を繰り返す。

   1. OnUpdate.OnDownloadBegin
   2. OnUpdate.OnMD5CompareBegin
   3. OnUpdate.OnMD5CompareComplete または OnUpdate.OnMD5CompareFailure<br />
      MD5が一致しなかった場合は、同じファイルについて OnUpdate.OnDownloadBegin からやり直す。リトライ回数を超えても一致しなかった場合は、OnUpdateFailure（md5 miss）となり、以降のファイルは処理されない。

5. 全ファイルの取得後、更新ファイルの置き換えとSHIORI・シェルなどの再読み込みを行ってから、OnUpdateComplete が発生する。したがって、OnUpdateComplete は再読み込み後のゴーストが受け取る。

- 途中で失敗（中断を含む）した場合は、その時点で OnUpdateFailure が発生して終了する。同じ更新で OnUpdateFailure と OnUpdateComplete の両方が発生することはない。
- OnUpdateReady・各ファイルの処理の後・置き換え前には、それまでに発生したイベントのスクリプトの再生が終わるまで待ってから次へ進む。そのため、これらのイベントでスクリプトを返すと、その再生が終わるまで更新は次の段階に進まない。
- OnUpdateReady のスクリプトの再生が終わり、ファイルの取得を始める時点で早送りキー（SSPの設定「早送りキーを有効にする」で指定したキー。標準では Ctrl）が押されていた場合、その更新では全てのファイルについて OnUpdate.OnDownloadBegin・OnUpdate.OnMD5Compare\* が発生しない（ファイルの取得とMD5の照合そのものは行われる）。OnUpdateBegin・OnUpdateReady・OnUpdateComplete・OnUpdateFailure は通常通り発生する。
- 自動更新（更新理由が auto）の場合、OnUpdateBegin は更新ファイルの有無が確認できた時点、つまり OnUpdateReady の直前に発生する。更新ファイルが無い場合と、更新ファイルの確認前に失敗した場合は、OnUpdateBegin・OnUpdateComplete・OnUpdateFailure のいずれも発生しない。
- 更新チェックのみ（ゴーストエクスプローラなどからのチェック）の場合、OnUpdateBegin・OnUpdateReady・OnUpdate.OnDownloadBegin・OnUpdate.OnMD5Compare\*・OnUpdateComplete・OnUpdateFailure は発生せず、代わりに OnUpdateCheckComplete または OnUpdateCheckFailure が発生する。
- ゴースト以外（シェル・バルーンなど）の更新では、上記のイベント名が OnUpdateOther〜（OnUpdateOtherBegin、OnUpdateOther.OnDownloadBegin など）に置き換わる。発生順序は同じ。

ゴースト本体・シェル・バルーンをまとめて更新する場合は、ゴースト → シェル → バルーン（→ 推奨バルーン）の順に、それぞれ上記の一連のイベントが発生する。全ての更新が終わった後に、最後に一度だけ OnUpdateResultEx が発生する。OnUpdateResultEx がスクリプトを返さなかった場合に限り、続けて OnUpdateResult が発生する。更新チェックのみの場合は、それぞれ OnUpdateCheckResultEx・OnUpdateCheckResult となる。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/network-update/index.md

---

## OnSNTPBegin

<!-- source: list/shiori-event/sntp/OnSNTPBegin.md -->
**カテゴリ:** 時計合わせイベント

**分類:** SHIORI Event

**対応:** Materia / SSP / CROW

### 書式

`OnSNTPBegin`

### 引数・Reference

- **Reference0**: 接続先サーバ名。

### 説明

時計合わせが開始が指示された際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/sntp/index.md

---

## OnSNTPCompareEx

<!-- source: list/shiori-event/sntp/OnSNTPCompareEx.md -->
**カテゴリ:** 時計合わせイベント

**分類:** SHIORI Event

**対応:** SSP 2.5.66

### 書式

`OnSNTPCompareEx`

### 引数・Reference

- **Reference0**: 接続先サーバ名。
- **Reference1**: カンマでセパレートされたサーバ側の現時刻 : 年,月,日,時,分,秒,ミリ秒
- **Reference2**: カンマでセパレートされたローカル側の現時刻 : 年,月,日,時,分,秒,ミリ秒
- **Reference3**: サーバとローカルの時刻のずれ。秒単位かつ小数点以下あり。正の値がローカル時刻遅れ、負の値がローカル時刻進み状態。
- **Reference4**: サーバとローカルの時刻のずれ。ミリ秒単位の整数。

### 説明

サーバに接続が確立された際に発生。修正を実行したい場合は[`\6`タグ](../../sakura-script/event/6.md)を含むスクリプトを返すこと。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/sakura-script/event/6.md](list/sakura-script/event/6.md)

- 目次: list/shiori-event/sntp/index.md

---

## OnSNTPCompare

<!-- source: list/shiori-event/sntp/OnSNTPCompare.md -->
**カテゴリ:** 時計合わせイベント

**分類:** SHIORI Event

**対応:** Materia / SSP / CROW

### 書式

`OnSNTPCompare`

### 引数・Reference

- **Reference0**: 接続先サーバ名。
- **Reference1**: カンマでセパレートされたサーバ側の現時刻 : 年,月,日,時,分,秒 (差が1秒未満はローカル時刻と同じ)
- **Reference2**: カンマでセパレートされたローカル側の現時刻 : 年,月,日,時,分,秒
- **Reference3**: サーバとローカルの時刻のずれ。秒単位の常に正の整数。
- **Reference4**: ※SSPのみ　サーバとローカルの時刻のずれ。ミリ秒単位の常に正の整数。

### 説明

サーバに接続が確立された際に発生。修正を実行したい場合は[`\6`タグ](../../sakura-script/event/6.md)を含むスクリプトを返すこと。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/sakura-script/event/6.md](list/sakura-script/event/6.md)

- 目次: list/shiori-event/sntp/index.md

---

## OnSNTPCorrectEx

<!-- source: list/shiori-event/sntp/OnSNTPCorrectEx.md -->
**カテゴリ:** 時計合わせイベント

**分類:** SHIORI Event

**対応:** SSP 2.5.66

### 書式

`OnSNTPCorrectEx`

### 引数・Reference

- **Reference0**: 接続先サーバ名。
- **Reference1**: カンマでセパレートされたサーバ側の現時刻 : 年,月,日,時,分,秒,ミリ秒
- **Reference2**: カンマでセパレートされたローカル側の現時刻 : 年,月,日,時,分,秒,ミリ秒
- **Reference3**: サーバとローカルの時刻のずれ。秒単位かつ小数点以下あり。正の値がローカル時刻がサーバ時刻より遅れ、負の値がローカル時刻がサーバより進んだ状態。
- **Reference4**: サーバとローカルの時刻のずれ。ミリ秒単位の整数。正負はReference3と同様。
- **Reference5**: ※SSPのみ　OSの時計を実際に修正したか(SSP 2.9.40以降)。修正したなら1、修正しなかったなら0。OSの自動時刻同期が有効でずれが60秒以内のときは、OSに任せて修正しない。

### 説明

[`\6`タグで](../../sakura-script/event/6.md)ローカル時刻をサーバ時刻に修正した際に発生。

OSの自動時刻同期が有効で、ずれが小さい(60秒以内)ときなど、OSの時計を実際には修正しなかった場合にも発生する(SSP 2.9.40以降)。修正したかどうかはReference5で区別できる。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/sakura-script/event/6.md](list/sakura-script/event/6.md)

- 目次: list/shiori-event/sntp/index.md

---

## OnSNTPCorrect

<!-- source: list/shiori-event/sntp/OnSNTPCorrect.md -->
**カテゴリ:** 時計合わせイベント

**分類:** SHIORI Event

**対応:** Materia / SSP / CROW

### 書式

`OnSNTPCorrect`

### 引数・Reference

- **Reference0**: 接続先サーバ名。
- **Reference1**: カンマでセパレートされたサーバ側の現時刻 : 年,月,日,時,分,秒 (差が1秒未満はローカル時刻と同じ)
- **Reference2**: カンマでセパレートされたローカル側の現時刻 : 年,月,日,時,分,秒
- **Reference3**: サーバとローカルの時刻のずれ。秒単位の整数。正の値がローカル時刻遅れ、負の値がローカル時刻進み状態。
- **Reference4**: ※SSPのみ　サーバとローカルの時刻のずれ。ミリ秒単位の整数。
- **Reference5**: ※SSPのみ　OSの時計を実際に修正したか(SSP 2.9.40以降)。修正したなら1、修正しなかったなら0。OSの自動時刻同期が有効でずれが60秒以内のときは、OSに任せて修正しない。

### 説明

[`\6`タグで](../../sakura-script/event/6.md)ローカル時刻をサーバ時刻に修正した際に発生。

OSの自動時刻同期が有効で、ずれが小さい(60秒以内)ときなど、OSの時計を実際には修正しなかった場合にも発生する(SSP 2.9.40以降)。修正したかどうかはReference5で区別できる。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/sakura-script/event/6.md](list/sakura-script/event/6.md)

- 目次: list/shiori-event/sntp/index.md

---

## OnSNTPFailure

<!-- source: list/shiori-event/sntp/OnSNTPFailure.md -->
**カテゴリ:** 時計合わせイベント

**分類:** SHIORI Event

**対応:** Materia / SSP / CROW

### 書式

`OnSNTPFailure`

### 引数・Reference

- **Reference0**: 接続先サーバ名。

### 説明

時計合わせに失敗した際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/sntp/index.md

---

## OnBIFFBegin

<!-- source: list/shiori-event/biff/OnBIFFBegin.md -->
**カテゴリ:** メールチェックイベント

**分類:** SHIORI Event

**対応:** Materia / SSP / CROW

### 書式

`OnBIFFBegin`

### 引数・Reference

- **Reference2**: チェックするメールサーバ名、SSP、CROWはアカウント名。

### 説明

メールチェック開始が指示された際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/biff/index.md

---

## OnBIFFComplete

<!-- source: list/shiori-event/biff/OnBIFFComplete.md -->
**カテゴリ:** メールチェックイベント

**分類:** SHIORI Event

**対応:** Materia / SSP / CROW

### 書式

`OnBIFFComplete`

### 引数・Reference

- **Reference0**: スプールされているメールの通数、１オリジン表記。
- **Reference1**: スプールされているメールのバイト数。
- **Reference2**: チェックするメールサーバ名。
- **Reference3**: メールの新着差分。
- **Reference4**: 全メールのTopResult。POP通信全ヘッダリスト。メールごとバイト値2区切りの、ヘッダごとバイト値1区切り（通常はReference7の情報を利用すればよい）。
- **Reference5**: ListResult。メールサーバ上のID。POPコマンドの「LIST」の結果に相当する内容。
- **Reference6**: UidlResult。メールを区別するためのID。POPコマンドの「UIDL」の結果に相当する内容。
- **Reference7**: バイト値1区切りの送信者とタイトル。

### 説明

メールチェックが成功した際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/biff/index.md

---

## OnBIFF2Complete

<!-- source: list/shiori-event/biff/OnBIFF2Complete.md -->
**カテゴリ:** メールチェックイベント

**分類:** SHIORI Event

**対応:** Materia / SSP

### 書式

`OnBIFF2Complete`

### 引数・Reference

- **Reference0**: スプールされているメールの通数、１オリジン表記。
- **Reference1**: スプールされているメールのバイト数。
- **Reference2**: チェックするメールサーバ名、SSP、CROWはアカウント名。
- **Reference3**: 全メールのTopResult。

### 説明

メールスプール数が増加した際に発生。<br />
SSPではOnBIFFCompleteにスクリプトを返さなかった場合にのみ発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/biff/index.md

---

## OnBIFFFailure

<!-- source: list/shiori-event/biff/OnBIFFFailure.md -->
**カテゴリ:** メールチェックイベント

**分類:** SHIORI Event

**対応:** Materia / SSP / CROW

### 書式

`OnBIFFFailure`

### 引数・Reference

- **Reference0**: ※失敗理由
- **Reference2**: チェックするメールサーバ名、SSP、CROWはアカウント名。

### 説明

メールチェックに失敗した際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/biff/index.md

---

## OnHeadlinesenseBegin

<!-- source: list/shiori-event/headline-rss/OnHeadlinesenseBegin.md -->
**カテゴリ:** ヘッドライン/RSSセンスイベント

**分類:** SHIORI Event

**対応:** Materia / SSP

### 書式

`OnHeadlinesenseBegin`

### 引数・Reference

- **Reference0**: ヘッドラインセンスするサイト名。
- **Reference1**: ヘッドラインセンスするURL。

### 説明

ヘッドラインセンス開始が指示された際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/headline-rss/index.md

---

## OnHeadlinesense.OnFind

<!-- source: list/shiori-event/headline-rss/OnHeadlinesense.OnFind.md -->
**カテゴリ:** ヘッドライン/RSSセンスイベント

**分類:** SHIORI Event

**対応:** Materia / SSP

### 書式

`OnHeadlinesense.OnFind`

### 引数・Reference

- **Reference0**: ヘッドラインセンスするサイト名。
- **Reference1**: ヘッドラインセンスするURL。
- **Reference2**: [※OnFind フェーズ](caption_headlinesensephase.md)
- **Reference3**: ヘッドラインの内容。内容はベースウェア側でサニタイズ済み。<br /> ベースウェア側で制御用のSakuraScriptが追加されている場合がある。

### 説明

読み上げるべきヘッドラインセンスがあった際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event/headline-rss/caption_headlinesensephase.md](list/shiori-event/headline-rss/caption_headlinesensephase.md)

- 目次: list/shiori-event/headline-rss/index.md

---

## OnHeadlinesenseComplete

<!-- source: list/shiori-event/headline-rss/OnHeadlinesenseComplete.md -->
**カテゴリ:** ヘッドライン/RSSセンスイベント

**分類:** SHIORI Event

**対応:** Materia / SSP

### 書式

`OnHeadlinesenseComplete`

### 引数・Reference

- **Reference0**: [※終了理由](caption_headlinesenseresult.md)　現状「no update」固定。

### 説明

ヘッドラインセンスが正常に終了した際に発生。<br />
現状ヘッドラインセンスの成功は読み上げの開始を意味するので、このイベントは取得に成功したが更新が無かった場合のみ通知。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event/headline-rss/caption_headlinesenseresult.md](list/shiori-event/headline-rss/caption_headlinesenseresult.md)

- 目次: list/shiori-event/headline-rss/index.md

---

## OnHeadlinesenseFailure

<!-- source: list/shiori-event/headline-rss/OnHeadlinesenseFailure.md -->
**カテゴリ:** ヘッドライン/RSSセンスイベント

**分類:** SHIORI Event

**対応:** Materia / SSP

### 書式

`OnHeadlinesenseFailure`

### 引数・Reference

- **Reference0**: [※終了理由](caption_headlinesenseresult.md)

### 説明

ヘッドラインセンスに失敗した際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event/headline-rss/caption_headlinesenseresult.md](list/shiori-event/headline-rss/caption_headlinesenseresult.md)

- 目次: list/shiori-event/headline-rss/index.md

---

## OnRSSBegin

<!-- source: list/shiori-event/headline-rss/OnRSSBegin.md -->
**カテゴリ:** ヘッドライン/RSSセンスイベント

**分類:** SHIORI Event

**対応:** SSP

### 書式

`OnRSSBegin`

### 引数・Reference

- **Reference0**: RSSセンスするサイト名。
- **Reference1**: RSSセンスするURL。

### 説明

RSSセンス開始が指示された際に発生。本イベントに反応しない場合は、OnHeadlineSenseBeginが呼び出される。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/headline-rss/index.md

---

## OnRSSComplete

<!-- source: list/shiori-event/headline-rss/OnRSSComplete.md -->
**カテゴリ:** ヘッドライン/RSSセンスイベント

**分類:** SHIORI Event

**対応:** SSP 作者名・内容 2.4.10～

### 書式

`OnRSSComplete`

### 引数・Reference

- **Reference0**: 更新が無い時：no update　[※終了理由](caption_headlinesenseresult.md)<br /> 更新が無い時はReference0のみでかつ"no update"という文字列のみ<br /> 更新が有る時：RSS配信サイト名。
- **Reference1**: 更新が有る時のみ：RSSの配信元URL(フィードそのものではなく配信サイトを指すもの)
- **Reference2～**: 更新が有る時のみ：タイトル \[`\1`\] URL \[`\1`\] 更新日時（フォーマットはカンマ区切り：年,月,日,時,分,秒）\[`\1`\] 作者名 \[`\1`\] 内容または要約<br /> 更新がある時はRSSの要素数分Reference0,1,2～と続く<br /> \[`\1`\]はバイト値1

### 説明

ヘッドラインセンスが正常に終了した際に発生。本イベントに反応しない場合は、表示に適切なスクリプトを生成しヘッドライン完了系イベントが呼び出される。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event/headline-rss/caption_headlinesenseresult.md](list/shiori-event/headline-rss/caption_headlinesenseresult.md)

- 目次: list/shiori-event/headline-rss/index.md

---

## OnRSSFailure

<!-- source: list/shiori-event/headline-rss/OnRSSFailure.md -->
**カテゴリ:** ヘッドライン/RSSセンスイベント

**分類:** SHIORI Event

**対応:** SSP

### 書式

`OnRSSFailure`

### 引数・Reference

- **Reference0**: [※終了理由](caption_headlinesenseresult.md)

### 説明

RSSセンスに失敗した際に発生。本イベントに反応しない場合は、OnHeadlineSenseFailureが呼び出される。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event/headline-rss/caption_headlinesenseresult.md](list/shiori-event/headline-rss/caption_headlinesenseresult.md)

- 目次: list/shiori-event/headline-rss/index.md

---

## ヘッドラインセンスOnFindフェーズ

<!-- source: list/shiori-event/headline-rss/caption_headlinesensephase.md -->
**分類:** SHIORI Event

### 書式

`ヘッドラインセンスOnFindフェーズ`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

- **First**: 1ページ目
- **First and Last**: 1ページ目で次がない
- **Last**: 最後のページ
- **Next**: いずれでもないページ

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/headline-rss/index.md

---

## ヘッドラインセンス終了理由

<!-- source: list/shiori-event/headline-rss/caption_headlinesenseresult.md -->
**分類:** SHIORI Event

### 書式

`ヘッドラインセンス終了理由`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

- **no update**: （現状OnHeadlinesenseCompleteのみ）更新がなかった
- **can't download**: ファイルが取れなかった
- **can't analyze**: ファイルは取れたが、有効なヘッドラインを取得できなかった

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/headline-rss/index.md

---

## OnScheduleTodayNotify

<!-- source: list/shiori-event/calendar/OnScheduleTodayNotify.md -->
**カテゴリ:** カレンダーイベント

**分類:** SHIORI Event

**対応:** SSP 2.8.90

### 書式

`OnScheduleTodayNotify`

### 引数・Reference

- **Reference0～**: イベントの[タイプ](caption_scheduletype.md) \[`\1`\] イベントの内容(caption) \[`\1`\] 追加データ(subtitle) \[`\1`\] スクリプト(script) \[`\1`\] 開始日時 \[`\1`\] 終了日時 \[`\1`\]<br /> 予定の数だけReference0,1,2～と続く。末尾にも区切りの\[`\1`\]が付く点に注意。<br /> 開始日時・終了日時はカンマ区切りの「年,月,日,時,分,秒」形式。時刻を設定していない予定は時・分・秒が空になり「2026,9,10,,,」のようになる。<br /> 終了日時は終了時刻を設定した予定にのみ入る。設定が無ければ空。<br /> caption・subtitle・scriptは本体カレンダーに登録された文字列そのままで、さくらスクリプト用のエスケープは行われない。

### 説明

本体カレンダー機能の「今日の予定」の内容が変化した際に発生。*\[NOTIFY\]*<br />
日付が変わった時、予定を追加・削除した時、スケジュールセンサの取得結果が変わった時など。変化が無ければ発生しない。<br />
特定のゴーストではなく起動中の全ゴーストに通知される。

Reference0以降が更新後の「今日の予定」1件ずつ。各Referenceの中はバイト値1（以下\[`\1`\]）で区切られている。<br />
予定が1件も無くなった場合はReferenceが1つも無い状態で発生する。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event/calendar/caption_scheduletype.md](list/shiori-event/calendar/caption_scheduletype.md)

- 目次: list/shiori-event/calendar/index.md

---

## OnSchedule5MinutesToGo

<!-- source: list/shiori-event/calendar/OnSchedule5MinutesToGo.md -->
**カテゴリ:** カレンダーイベント

**分類:** SHIORI Event

**対応:** SSP

### 書式

`OnSchedule5MinutesToGo`

### 引数・Reference

- **Reference0**: イベントの[タイプ](caption_scheduletype.md)
- **Reference1**: イベントの内容(caption)
- **Reference2**: 追加データ(subtitle)
- **Reference3**: スクリプト(script)

### 説明

本体カレンダー機能に登録されているスケジュールの時間の5分前に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event/calendar/caption_scheduletype.md](list/shiori-event/calendar/caption_scheduletype.md)

- 目次: list/shiori-event/calendar/index.md

---

## OnScheduleRead

<!-- source: list/shiori-event/calendar/OnScheduleRead.md -->
**カテゴリ:** カレンダーイベント

**分類:** SHIORI Event

**対応:** SSP

### 書式

`OnScheduleRead`

### 引数・Reference

- **Reference0**: イベントの[タイプ](caption_scheduletype.md)。
- **Reference1**: イベントの内容(caption)
- **Reference2**: 追加データ(subtitle)
- **Reference3**: スクリプト(script)

### 説明

カレンダーアイコン上でマウスが静止し、そのスケジュールが読まれるタイミングで発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event/calendar/caption_scheduletype.md](list/shiori-event/calendar/caption_scheduletype.md)

- 目次: list/shiori-event/calendar/index.md

---

## OnSchedulesenseBegin

<!-- source: list/shiori-event/calendar/OnSchedulesenseBegin.md -->
**カテゴリ:** カレンダーイベント

**分類:** SHIORI Event

**対応:** SSP

### 書式

`OnSchedulesenseBegin`

### 引数・Reference

- **Reference0**: スケジュールセンサの名前
- **Reference1**: スケジュールセンサの購読URL

### 説明

スケジュールセンサが接続開始する際に発生。<br />
特定のゴーストではなく起動中の全ゴーストに通知される。

**手動更新（カレンダーのメニューからセンサを選んで更新した場合）でのみ発生する。**定期チェックでは[後述](caption_schedulesensetiming.md)の通り発生しない。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event/calendar/caption_schedulesensetiming.md](list/shiori-event/calendar/caption_schedulesensetiming.md)

- 目次: list/shiori-event/calendar/index.md

---

## OnSchedulesenseComplete

<!-- source: list/shiori-event/calendar/OnSchedulesenseComplete.md -->
**カテゴリ:** カレンダーイベント

**分類:** SHIORI Event

**対応:** SSP

### 書式

`OnSchedulesenseComplete`

### 引数・Reference

- **Reference0**: スケジュールセンサの名前
- **Reference1**: スケジュールセンサの返したスケジュールデータの数

### 説明

スケジュールセンサの処理が完了した際に発生。<br />
特定のゴーストではなく起動中の全ゴーストに通知される。

**手動更新でのみ発生する。**定期チェックでは[後述](caption_schedulesensetiming.md)の通り発生しない。<br />
取得はできたが更新が無かった場合（304 Not Modifiedや内容が同一だった場合）も、成功として本イベントが発生する。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event/calendar/caption_schedulesensetiming.md](list/shiori-event/calendar/caption_schedulesensetiming.md)

- 目次: list/shiori-event/calendar/index.md

---

## OnSchedulesenseFailure

<!-- source: list/shiori-event/calendar/OnSchedulesenseFailure.md -->
**カテゴリ:** カレンダーイベント

**分類:** SHIORI Event

**対応:** SSP

### 書式

`OnSchedulesenseFailure`

### 引数・Reference

- **Reference0**: [失敗した理由](../headline-rss/caption_headlinesenseresult.md)（ヘッドラインセンサのものと共通）。取得できなかった場合can't download、取得はできたがiCalとして解析できなかった場合can't analyze。
- **Reference1**: スケジュールセンサの名前。定期チェックではBeginが無いため、これが無いとどのセンサが失敗したのか分からない

### 説明

スケジュールセンサの処理に失敗した場合に発生。<br />
特定のゴーストではなく起動中の全ゴーストに通知される。

Begin/Completeと違い、[定期チェックでも発生する](caption_schedulesensetiming.md)。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event/calendar/caption_schedulesensetiming.md](list/shiori-event/calendar/caption_schedulesensetiming.md)
- [list/shiori-event/headline-rss/caption_headlinesenseresult.md](list/shiori-event/headline-rss/caption_headlinesenseresult.md)

- 目次: list/shiori-event/calendar/index.md

---

## OnSchedulepostBegin

<!-- source: list/shiori-event/calendar/OnSchedulepostBegin.md -->
**カテゴリ:** カレンダーイベント

**分類:** SHIORI Event

**対応:** SSP

### 書式

`OnSchedulepostBegin`

### 引数・Reference

- **Reference0**: スケジュールセンサの名前

### 説明

\[旧仕様\]スケジュールセンサが投稿モードで接続開始する際に発生。<br />
**投稿機能自体が廃止されているため、現在のSSPでは発生しない。**

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/calendar/index.md

---

## OnSchedulepostComplete

<!-- source: list/shiori-event/calendar/OnSchedulepostComplete.md -->
**カテゴリ:** カレンダーイベント

**分類:** SHIORI Event

**対応:** SSP

### 書式

`OnSchedulepostComplete`

### 引数・Reference

- **Reference0**: スケジュールセンサの名前

### 説明

\[旧仕様\]スケジュールセンサが投稿処理を完了した際に発生。<br />
**投稿機能自体が廃止されているため、現在のSSPでは発生しない。**

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/calendar/index.md

---

## スケジュールセンサの更新タイミングとイベント

<!-- source: list/shiori-event/calendar/caption_schedulesensetiming.md -->
**分類:** SHIORI Event

### 書式

`スケジュールセンサの更新タイミングとイベント`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

- **手動更新**: カレンダーのメニューからセンサを選んで更新した場合。Begin→Complete（または Failure）が全て発生する。
- **定期チェック**: SSPが30分おきに全センサを自動で巡回する場合。[OnSchedulesenseFailure](OnSchedulesenseFailure.md)のみ発生する。<br />
  全センサぶんのBegin/Completeが定期的に流れるとゴーストが喋りすぎるため、異常時だけ通知される。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event/calendar/OnSchedulesenseFailure.md](list/shiori-event/calendar/OnSchedulesenseFailure.md)

- 目次: list/shiori-event/calendar/index.md

---

## スケジュールタイプ

<!-- source: list/shiori-event/calendar/caption_scheduletype.md -->
**分類:** SHIORI Event

### 書式

`スケジュールタイプ`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

- **default**: 認識できないタイプ
- **event**: 汎用
- **meeting**: 会議
- **appointment**: アポイントメント
- **reservation**: 病院などの予約
- **duedate**: しめきり
- **party**: パーティー・飲み会
- **date**: デート
- **work**: 仕事
- **go**: お出かけ
- **tv**: テレビ番組
- **recording**: 録画予約
- **cd**: CD発売日
- **game**: ゲーム発売日
- **video**: 映像メディアの発売日
- **book**: 書籍発売日
- **release**: その他発売日

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/calendar/index.md

---

## OnSSTPBreak

<!-- source: list/shiori-event/sstp/OnSSTPBreak.md -->
**カテゴリ:** SSTPイベント

**分類:** SHIORI Event

**対応:** Materia / SSP

### 書式

`OnSSTPBreak`

### 引数・Reference

- **Reference0**: 中断の操作が起きたスクリプト。
- **Reference1**: 中断の操作が起きたバルーンのスコープ番号。本体側0、相方側1、それ以降も。
- **Reference2**: 中断位置。スクリプト先頭からの文字数で表現。文字数はさくらスクリプトのタグも含めたもの。<br /> 例）`\s[2]`あいうえお　の「あ」までで中断された場合、6

### 説明

SSTPがブレイクされた際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/sstp/index.md

---

## OnSSTPBlacklisting

<!-- source: list/shiori-event/sstp/OnSSTPBlacklisting.md -->
**カテゴリ:** SSTPイベント

**分類:** SHIORI Event

**対応:** Materia

### 書式

`OnSSTPBlacklisting`

### 引数・Reference

- **Reference0**: 最終クライアントのIPアドレス。

### 説明

最終クライアントのブラックリスト行きが指示された際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/sstp/index.md

---

## OnExecuteHTTPComplete

<!-- source: list/shiori-event/other-communication/OnExecuteHTTPComplete.md -->
**カテゴリ:** その他通信イベント

**分類:** SHIORI Event

**対応:** SSP / Ninix

### 書式

`OnExecuteHTTPComplete`

### 引数・Reference

- **Reference0**: post/get/head/put/delete/patch/options のいずれか
- **Reference1**: --sync・--asyncオプションで指定した文字列。
- **Reference2**: 対象のURL。
- **Reference3**: --nofileオプションがある場合、取得したデータの中身。ただし改行コードはバイト値1に置き換えられている。<br /> そうでない場合は取得したファイルのフルパス。
- **Reference4**: 取得結果コード。正常に取得できたときは200が入る。失敗したときは[OnExecuteHTTPFailure](OnExecuteHTTPFailure.md)が発生し、そちらのReference4に失敗の理由かステータス番号が入る。[\[失敗理由\]](../network-update/caption_updateresultfailure.md)も参照。
- **Reference5**: Cookieの文字列。
- **Reference6**: 受け取ったすべてのレスポンスヘッダ。改行の代わりにバイト値1で区切られている。 \[2.6.40\]

### 説明

execute-httpで正常に取得完了した際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event/other-communication/OnExecuteHTTPFailure.md](list/shiori-event/other-communication/OnExecuteHTTPFailure.md)
- [list/shiori-event/network-update/caption_updateresultfailure.md](list/shiori-event/network-update/caption_updateresultfailure.md)

- 目次: list/shiori-event/other-communication/index.md

---

## OnExecuteHTTPFailure

<!-- source: list/shiori-event/other-communication/OnExecuteHTTPFailure.md -->
**カテゴリ:** その他通信イベント

**分類:** SHIORI Event

**対応:** SSP / Ninix

### 書式

`OnExecuteHTTPFailure`

### 引数・Reference

- **Reference3**: --nofileオプションがある場合は取得したデータの中身、そうでない場合は保存先のファイルのフルパス。エラー応答(4xxや5xxなど)の本文が入るのは`--keep-error-body`を付けたときだけで、付けなければ--nofileのときは空になり、--fileのときのファイルの中身は変わらない。\[2.9.47\]
- **Reference4**: 失敗の理由か、HTTPのステータス番号(404、500など)。理由には timeout、fileio、readonly、artificial(中断)、parse、virusdetect、toomanyredirect、downloading、paramerror、error がある。[\[失敗理由\]](../network-update/caption_updateresultfailure.md)も参照。
- **Reference6**: 応答を受け取れたときの応答ヘッダ。--keep-error-bodyの指定の有無にかかわらず入る。

### 説明

execute-httpで取得エラーした際に発生。ReferenceはCompleteと同じ。ただし次の点が異なる。


\[2.8.90\] 同じURLの取得がすでに進行中の場合、後から出したリクエストは実行されずこのイベント(Reference4=downloading)が発生する。それ以前はタグが黙って無視されていた。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event/network-update/caption_updateresultfailure.md](list/shiori-event/network-update/caption_updateresultfailure.md)

- 目次: list/shiori-event/other-communication/index.md

---

## OnExecuteHTTPProgress

<!-- source: list/shiori-event/other-communication/OnExecuteHTTPProgress.md -->
**カテゴリ:** その他通信イベント

**分類:** SHIORI Event

**対応:** SSP \[2.6.44\]

### 書式

`OnExecuteHTTPProgress`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

execute-httpで--progress-notifyを指定した際に発生。ReferenceはCompleteと同じ。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/other-communication/index.md

---

## OnExecuteHTTPStreaming

<!-- source: list/shiori-event/other-communication/OnExecuteHTTPStreaming.md -->
**カテゴリ:** その他通信イベント

**分類:** SHIORI Event

**対応:** SSP \[2.8.14\]

### 書式

`OnExecuteHTTPStreaming`

### 引数・Reference

- **Reference4**: Streamingデータのうち、改行をバイト値1に置き換えたもの。

### 説明

execute-httpで--streamingを指定した際に発生。Reference4以外はCompleteと同じ。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/other-communication/index.md

---

## OnExecuteHTTPSSLInfo

<!-- source: list/shiori-event/other-communication/OnExecuteHTTPSSLInfo.md -->
**カテゴリ:** その他通信イベント

**分類:** SHIORI Event

**対応:** SSP

### 書式

`OnExecuteHTTPSSLInfo`

### 引数・Reference

- **Reference0**: async ID (無ければからっぽ)
- **Reference1**: 取得URL
- **Reference2**: httpレスポンスコード (エラーでも通知される)。証明書の検証に失敗してTLSの接続が成立しなかったとき(\[2.9.47\])は、レスポンスが無いので`sslverify`が入る。理由は[OnExecuteHTTPInfo](OnExecuteHTTPInfo.md)の`errormsg`に入る(`--info`を付けたとき)
- **Reference3**: 通信バージョン。使われた暗号スイートが使えるTLSの最低のバージョンで、"TLSv1.2"や"TLSv1.3"などが入る。交渉された実際のバージョンではない(交渉されたバージョンは[OnExecuteHTTPInfo](OnExecuteHTTPInfo.md)の`ssl_version`で分かる)。
- **Reference4**: 暗号化方法<br /> 例：TLS_AES_256_GCM_SHA384、ECDHE-ECDSA-AES256-GCM-SHA384
- **Reference5**: 発行先 名前を確認したい場合は、/O=の後に続く文字列を抜き出すと良い<br /> プログラマさん向け：OpenSSLのX509_NAME_onelineに通した結果が入る<br /> 例：/1.3.6.1.4.1.311.60.2.1.3=US/1.3.6.1.4.1.311.60.2.1.2=Delaware/businessCategory=Private Organization/serialNumber=4337446/C=US/postalCode=94107/ST=California/L=San Francisco/street=795 Folsom St, Suite 600/O=Twitter, Inc./OU=Twitter Operations/CN=twitter.com
- **Reference6**: 有効期限開始日時 年,月,日,時,分,秒<br /> 例：2011,7,7,9,0,0
- **Reference7**: 有効期限終了日時 年,月,日,時,分,秒<br /> 例：2012,7,28,8,59,59
- **Reference8**: 発行者 名前を確認したい場合は、/O=の後に続く文字列を抜き出すと良い<br /> プログラマさん向け：OpenSSLのX509_NAME_onelineに通した結果が入る<br /> 例：/C=US/O=VeriSign, Inc./OU=VeriSign Trust Network/OU=Terms of use at https://www.verisign.com/rpa (c)06/CN=VeriSign Class 3 Extended Validation SSL CA
- **Reference9 (2.4.51～)**: 証明書チェーン CommonName(CN)をカンマ区切りで順番に列挙
- **Reference10 (2.9.50～)**: 証明書のシリアル番号。大文字の16進数で、区切りは入らない<br /> 例：FB3A17E4DCC74B6810C9B065269B22B4
- **Reference11 (2.9.50～)**: 証明書(DER)のSHA-256フィンガープリント。大文字の16進数64桁
- **Reference12 (2.9.50～)**: 証明書(DER)のSHA-1フィンガープリント。大文字の16進数40桁
- **Reference13 (2.9.50～)**: 証明書のSCT(Signed Certificate Timestamp。証明書がCTログに登録された証拠)の一覧。1件は「ログID\[バイト値1\]タイムスタンプ\[バイト値1\]出どころ」で、件と件の間はバイト値2で区切る。SCTが無いとき(自己署名の証明書など)はからっぽ。 - ログID: CTログの識別子(32バイト)をBase64にしたもの。CTログの一覧(log_list.json)のlog_idと同じ形 - タイムスタンプ: CTログが受け付けた日時。UTCの1970年1月1日0時からのミリ秒 - 出どころ: embedded(証明書に埋め込まれていた)、ocsp(OCSPステープリングの応答に入っていた)。ほかの値が増えることがある
- **Reference14 (2.9.51～)**: Windowsで確かめた証明書の失効状態。チェーンの証明書(ルートを除く)について、WindowsがCRLやOCSPを取りにいって確かめた結果が入る。確かめていないとき(Windows 7以前、`--insecure`で初めて接続したときなど)はからっぽ。確かめた結果は証明書ごとに1時間覚えているので、セッションを再開した接続や、`--insecure`を付けた接続でも、その間に確かめた結果が入る。 - good: 失効していない - revoked: 失効している - distrusted: Windowsの「信頼されていない証明書」に入っているなど、明示的に信頼されていない - unknown: オフラインやタイムアウトで、失効状態を確かめられなかった
- **Reference15 (2.9.51～)**: OCSPステープリング(サーバーがTLSの握手で一緒に送ってくる、失効状態の証明)の中身。サーバーが送ってこなかったとき(送らないサーバーが多い)と、`--insecure`を付けたときはからっぽ。 - good: 失効していない - revoked: 失効している - unknown: 応答者(OCSPレスポンダー)がこの証明書を知らない - invalid: 応答が使えない(署名を確かめられない、この証明書についての応答が無い、有効期間の外など)
- **Reference16 (2.9.51～)**: Reference15がrevokedのときの失効日時 年,月,日,時,分,秒。ほかはからっぽ
- **Reference17 (2.9.51～)**: Reference15がrevokedのときの失効の理由。keyCompromise(秘密鍵の漏洩)、superseded(置き換え)、cessationOfOperation(運用の終了)など、RFC 5280のCRLReasonの名前が入る。応答に理由が無いとき、ほかはからっぽ
- **Reference18 (2.9.51～)**: OCSPステープリングの応答の作成日時(thisUpdate) 年,月,日,時,分,秒。Reference15がからっぽのときはからっぽ
- **Reference19 (2.9.51～)**: OCSPステープリングの応答の有効期限(nextUpdate) 年,月,日,時,分,秒。応答に無いとき、Reference15がからっぽのときはからっぽ

### 説明

取得失敗(HTTPレスポンスが200以外)でも、SSL/TLSレベルでは接続に成功しているので通知される。

--async・--syncでOnから始まるIDを指定した場合でも、イベント名は置き換わらず常に本イベントで通知される。どのリクエストのものかはReference0で判別すること。

\[2.9.47\] 最後に接続した相手のTLSの情報を通知する。リダイレクトでTLSでない接続に替わったときは通知されない。それ以前は、取得を終えて接続を閉じたあとに通知の準備をしていたため、https接続でも通知されなかった。証明書の検証に失敗した接続でも、相手の証明書の情報(Reference3以降。取れたもの)が通知される。このときのReference2は`sslverify`で、続けて[OnExecuteHTTPFailure](OnExecuteHTTPFailure.md)が通知される。


  例：ABpdGhwtk3W2SFV4+C9xoa5u7zl9KXyK4xV7yt7hoB4=\[バイト値1\]1796031425359\[バイト値1\]embedded\[バイト値2\]jspHC6zeavOiBrCkeoS3Rv4fxr+VPiXmm07kAkjzxug=\[バイト値1\]1796031425924\[バイト値1\]embedded

Reference10～13は、証明書をCT(Certificate Transparency)ログと突き合わせるためのもの。CTログには、最終的な証明書ではなく事前証明書(precertificate)だけが登録されていることが多い。このため、Reference11やReference12のフィンガープリントで探して見つからないときは、Reference10のシリアル番号とReference8の発行者で探すとよい。


失効している証明書のサイトは、証明書の検証に失敗するので接続できない。このとき、Reference2は`sslverify`で、Reference14かReference15にrevokedが入る。Reference14とReference15がどちらもからっぽのときは、失効していないことではなく、確かめられなかったことを表す。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event/other-communication/OnExecuteHTTPFailure.md](list/shiori-event/other-communication/OnExecuteHTTPFailure.md)
- [list/shiori-event/other-communication/OnExecuteHTTPInfo.md](list/shiori-event/other-communication/OnExecuteHTTPInfo.md)

- 目次: list/shiori-event/other-communication/index.md

---

## OnExecuteHTTPInfo

<!-- source: list/shiori-event/other-communication/OnExecuteHTTPInfo.md -->
**カテゴリ:** その他通信イベント

**分類:** SHIORI Event

**対応:** SSP 2.9.47

### 書式

`OnExecuteHTTPInfo`

### 引数・Reference

- **Reference0**: async ID (無ければからっぽ)
- **Reference1**: 取得URL
- **Reference2～**: `キー`、バイト値1、`値`を並べた文字列を、1件ずつ1つのReferenceに入れる。

### 説明

`--info`オプションを付けた取得ごとに、結果の成否にかかわらず1回発生する。cURLの`-w`で使える変数(`%{time_total}`など)と同じ名前で、転送の情報を通知する。

[OnExecuteHTTPSSLInfo](OnExecuteHTTPSSLInfo.md)が発生するときはその直後、[OnExecuteHTTPComplete](OnExecuteHTTPComplete.md)または[OnExecuteHTTPFailure](OnExecuteHTTPFailure.md)の前に通知される。同じURLの取得がすでに進行中でReference4が`downloading`になる失敗のように、取得を試みなかった場合は発生しない。

--async・--syncでOnから始まるIDを指定した場合でも、イベント名は置き換わらず常に本イベントで通知される。どの取得のものかはReference0とReference1の組で判別すること。


Reference2以降は次の決まりに従う。

- キーは必ず一意で、同じキーが複数並ぶことはない。複数ある値は`名前_N`(Nは1から)とし、個数は別のキーで通知する。
- 並びの順序は保証しない。ゴーストはキーで値を引くこと。知らないキーは無視すること。
- 値が取れなかったキーと、その取得に当てはまらないキーは含まれない。
- 値にバイト値1と改行は含まれない。

## キー

名前はcURLの`-w`の変数に合わせてある。cURLに無い`ssl_version`、`content_encoding`、`redirect_url_N`は、近い名前を付けた独自のキーである。

- **response_code**: 最終応答のステータスコード(10進)。応答が無ければ含まれない。
- **http_version**: `1.1`、`2`、`3`のいずれか。HTTP/2で通信したときは`2`、[--http3 / --http3-only](../../sakura-script/misc/bang-execute-http-options-URL.note.md)で指定してHTTP/3で通信したときは`3`になる。
- **url_effective**: 最後に取得しようとしたURL。リダイレクトを追ったときは転送先のURLになる。ユーザー名とパスワードは含まれない。`--param`で付けたパラメータも含まれない。
- **num_redirects**: 追った転送の回数。0のときも含まれる。接続に失敗した転送先も数える。
- **redirect_url_N**: N番目の転送先URL(絶対URL)。Nは1から`num_redirects`まで。ユーザー名とパスワードは含まれない。
- **content_type**: 応答の`Content-Type`ヘッダの値全体(パラメータつき)。
- **content_encoding**: 実際に復号したcontent-coding(`gzip`、`br`など)。圧縮されていなければ含まれない。
- **size_download**: 受信した本文のバイト数。圧縮されていたときは、復号前の転送量になる。本文を読まなかった応答(HEAD、204、304)では含まれない。
- **speed_download**: `size_download`を`time_total`で割った、1秒あたりのバイト数(整数)。
- **remote_ip**: 接続先のIPアドレス。HTTPプロキシやHTTPSプロキシを経由したときは、プロキシのアドレスになる。
- **remote_port**: 接続先のポート番号。`remote_ip`と同じく、プロキシを経由したときはプロキシのポートになる。
- **ssl_version**: 交渉されたTLSのバージョン(`TLSv1.3`など)。TLSでなければ含まれない。
- **time_namelookup**: 取得を始めてから、名前解決が終わるまでの時間。
- **time_connect**: 取得を始めてから、TCP接続が終わるまでの時間。
- **time_appconnect**: 取得を始めてから、TLSハンドシェイクが終わるまでの時間。TLSでなければ含まれない。
- **time_starttransfer**: 取得を始めてから、最終応答の最初の1バイトを受け取るまでの時間。
- **time_total**: 取得を始めてから、終わるまでの時間。
- **errormsg**: 失敗の補足(`connect() Failed.`など)。証明書の検証に失敗したときは、末尾に理由が付く(`TLS handshake failed. Retry limit reached. (certificate verify failed: self-signed certificate)`など。理由はOpenSSLの文言)。補足が無ければ含まれない。Failureイベントの`Reference4`のエラー名とは別のもので、文面は将来変わることがある。

## 時間の表記

`time_`で始まる値は秒を小数点以下3桁で書く(例:`0.164`)。意味はcURLの`%{time_total}`などと同じである。ミリ秒より細かい値は通知しない。

各値は取得を始めてからの累計で、互いに重ならない区間の長さではない。足し算の結果が`time_total`と一致するとは限らない。

- 「取得を始めた時点」は接続を始める直前である。
- リダイレクトを追ったときの`time_namelookup`、`time_connect`、`time_appconnect`、`time_starttransfer`は、最後に接続して送った要求のぶんである。`time_total`は全体の時間である。
- 接続を使い回したときなど、取得を始める前に済んでいた段階は0になる。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event/other-communication/OnExecuteHTTPSSLInfo.md](list/shiori-event/other-communication/OnExecuteHTTPSSLInfo.md)
- [list/shiori-event/other-communication/OnExecuteHTTPComplete.md](list/shiori-event/other-communication/OnExecuteHTTPComplete.md)
- [list/shiori-event/other-communication/OnExecuteHTTPFailure.md](list/shiori-event/other-communication/OnExecuteHTTPFailure.md)
- [list/sakura-script/misc/bang-execute-http-options-URL.note.md](list/sakura-script/misc/bang-execute-http-options-URL.note.md)

- 目次: list/shiori-event/other-communication/index.md

---

## OnExecuteICalComplete

<!-- source: list/shiori-event/other-communication/OnExecuteICalComplete.md -->
**カテゴリ:** その他通信イベント

**分類:** SHIORI Event

**対応:** SSP 2.8.90

### 書式

`OnExecuteICalComplete`

### 引数・Reference

- **Reference0**: カレンダー名(X-WR-CALNAME) \[`\1`\] タイムゾーン(X-WR-TIMEZONE) \[`\1`\] 暦法(CALSCALE。通常はGREGORIAN) \[`\1`\] このイベントで返した予定の件数 \[`\1`\] ファイル中の予定の総数 \[`\1`\] 絞り込み期間の開始日 \[`\1`\] 絞り込み期間の終了日<br /> 期間の開始日・終了日は「年,月,日,,,」形式。--from・--to・--expand・--limitをいずれも指定しなかった場合は空。
- **Reference1～**: UID \[`\1`\] 開始日時 \[`\1`\] 終了日時 \[`\1`\] タイトル(SUMMARY) \[`\1`\] 説明(DESCRIPTION) \[`\1`\] 場所(LOCATION) \[`\1`\] URL \[`\1`\] 状態(STATUS) \[`\1`\] 分類(CATEGORIES) \[`\1`\] 繰り返し規則(RRULEの原文) \[`\1`\] 終日フラグ \[`\1`\] 発生日<br /> 予定の数だけReference1,2,3～と続く。<br /> 開始日時・終了日時・発生日は、RSSと同じカンマ区切りの「年,月,日,時,分,秒」形式。終日予定は時・分・秒が空になり「2026,9,10,,,」のようになる。<br /> 終了日時はその予定の最終日（DTENDの日付値は排他指定なので、1日戻した値が入る）。DTENDの代わりにDURATIONで長さを書いた予定は、開始日時に長さを足した値が入る（終日予定なら同様に1日戻す）。<br /> 分類は複数ある場合カンマ区切り。分類名そのものに含まれるカンマと区切りのカンマは区別されない。<br /> 終日フラグは終日予定なら1、時刻付きなら0。<br /> 発生日は、--from・--to・--expandのいずれかを指定した場合のみ入る。--expandありなら展開した1回ぶんの発生日、--expandなしなら期間内で最初に発生する日。指定が無い場合は空。<br /> RRULEは原文のまま渡されるので、SSPの展開を使わず自前で解釈することもできる。<br /> タイトル・説明・場所・URL・分類・カレンダー名は、さくらスクリプトとして解釈されないようエスケープされている（\\→\\\\、%→\\%、改行とタブ→半角空白）。

### 説明

[`\![execute,ical-get/ical-post]`](../../sakura-script/misc/bang-execute-ical-get-URL.md)で正常に取得・解析完了した際に発生。

Reference0がカレンダー全体の情報、Reference1以降が予定1件ずつ。各Referenceの中はバイト値1（以下\[`\1`\]）で区切られている。<br />
どの予定がいくつ並ぶかは[iCal絞り込みオプション](../../sakura-script/misc/bang-execute-ical-post-URL.note.md)で決まる。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/sakura-script/misc/bang-execute-ical-get-URL.md](list/sakura-script/misc/bang-execute-ical-get-URL.md)
- [list/sakura-script/misc/bang-execute-ical-post-URL.note.md](list/sakura-script/misc/bang-execute-ical-post-URL.note.md)

- 目次: list/shiori-event/other-communication/index.md

---

## OnExecuteICalFailure

<!-- source: list/shiori-event/other-communication/OnExecuteICalFailure.md -->
**カテゴリ:** その他通信イベント

**分類:** SHIORI Event

**対応:** SSP 2.8.90

### 書式

`OnExecuteICalFailure`

### 引数・Reference

- **Reference0～**: 解析失敗時はReference4=parse。同じURLの取得がすでに進行中だった場合はReference4=downloading。他は[OnExecuteHTTPFailureと同じ](OnExecuteHTTPFailure.md)（Completeとは並びが違う点に注意）。

### 説明

`\![execute,ical-get/ical-post]`で取得エラーした際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event/other-communication/OnExecuteHTTPFailure.md](list/shiori-event/other-communication/OnExecuteHTTPFailure.md)

- 目次: list/shiori-event/other-communication/index.md

---

## OnExecuteICalProgress

<!-- source: list/shiori-event/other-communication/OnExecuteICalProgress.md -->
**カテゴリ:** その他通信イベント

**分類:** SHIORI Event

**対応:** SSP 2.8.90

### 書式

`OnExecuteICalProgress`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

`\![execute,ical-get/ical-post]`で--progress-notifyを指定した際に発生。解析前の通知なので、Referenceは[OnExecuteHTTPCompleteと同じ](OnExecuteHTTPComplete.md)。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event/other-communication/OnExecuteHTTPComplete.md](list/shiori-event/other-communication/OnExecuteHTTPComplete.md)

- 目次: list/shiori-event/other-communication/index.md

---

## OnExecuteICal_SSLInfo

<!-- source: list/shiori-event/other-communication/OnExecuteICal_SSLInfo.md -->
**カテゴリ:** その他通信イベント

**分類:** SHIORI Event

**対応:** SSP 2.8.90

### 書式

`OnExecuteICal_SSLInfo`

### 引数・Reference

- **Reference0～**: [OnExecuteHTTPSSLInfoと同じ](OnExecuteHTTPSSLInfo.md)

### 説明

取得失敗(HTTPレスポンスが200以外)でも、SSL/TLSレベルでは接続に成功しているので通知される。

--async・--syncでOnから始まるIDを指定した場合でも、イベント名は置き換わらず常に本イベントで通知される。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event/other-communication/OnExecuteHTTPSSLInfo.md](list/shiori-event/other-communication/OnExecuteHTTPSSLInfo.md)

- 目次: list/shiori-event/other-communication/index.md

---

## OnExecuteICal_Info

<!-- source: list/shiori-event/other-communication/OnExecuteICal_Info.md -->
**カテゴリ:** その他通信イベント

**分類:** SHIORI Event

**対応:** SSP 2.9.47

### 書式

`OnExecuteICal_Info`

### 引数・Reference

- **Reference0～**: [OnExecuteHTTPInfoと同じ](OnExecuteHTTPInfo.md)

### 説明

`--info`オプションを付けた`ical-get`・`ical-post`の取得ごとに、結果の成否にかかわらず1回発生する。[OnExecuteICal_SSLInfo](OnExecuteICal_SSLInfo.md)が発生するときはその直後、iCalendarの解析と[OnExecuteICalComplete](OnExecuteICalComplete.md)または[OnExecuteICalFailure](OnExecuteICalFailure.md)の前に通知される。

--async・--syncでOnから始まるIDを指定した場合でも、イベント名は置き換わらず常に本イベントで通知される。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event/other-communication/OnExecuteICal_SSLInfo.md](list/shiori-event/other-communication/OnExecuteICal_SSLInfo.md)
- [list/shiori-event/other-communication/OnExecuteICalComplete.md](list/shiori-event/other-communication/OnExecuteICalComplete.md)
- [list/shiori-event/other-communication/OnExecuteICalFailure.md](list/shiori-event/other-communication/OnExecuteICalFailure.md)
- [list/shiori-event/other-communication/OnExecuteHTTPInfo.md](list/shiori-event/other-communication/OnExecuteHTTPInfo.md)

- 目次: list/shiori-event/other-communication/index.md

---

## OnExecuteRSSComplete

<!-- source: list/shiori-event/other-communication/OnExecuteRSSComplete.md -->
**カテゴリ:** その他通信イベント

**分類:** SHIORI Event

**対応:** SSP 作者名・内容 2.4.10～

### 書式

`OnExecuteRSSComplete`

### 引数・Reference

- **Reference0～**: タイトル \[`\1`\] URL \[`\1`\] 更新日時（フォーマットはカンマ区切り：年,月,日,時,分,秒）\[`\1`\] 作者名 \[`\1`\] 内容または要約<br /> 更新がある時はRSSの要素数分Reference0,1,2～と続く<br /> \[`\1`\]はバイト値1

### 説明

`\![execute,rss-get/post]`で正常に取得完了した際に発生。

\[2.8.92\] どの項目がいくつ並ぶかは[RSS絞り込みオプション](../../sakura-script/misc/bang-execute-rss-post-URL.note.md)で決まる。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/sakura-script/misc/bang-execute-rss-post-URL.note.md](list/sakura-script/misc/bang-execute-rss-post-URL.note.md)

- 目次: list/shiori-event/other-communication/index.md

---

## OnExecuteRSSFailure

<!-- source: list/shiori-event/other-communication/OnExecuteRSSFailure.md -->
**カテゴリ:** その他通信イベント

**分類:** SHIORI Event

**対応:** SSP

### 書式

`OnExecuteRSSFailure`

### 引数・Reference

- **Reference0～**: 解析失敗時はReference4=parse。同じURLの取得がすでに進行中だった場合はReference4=downloading \[2.8.90\]。他は[OnExecuteHTTPFailureと同じ](OnExecuteHTTPFailure.md)

### 説明

`\![execute,rss-get/post]`で取得エラーした際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event/other-communication/OnExecuteHTTPFailure.md](list/shiori-event/other-communication/OnExecuteHTTPFailure.md)

- 目次: list/shiori-event/other-communication/index.md

---

## OnExecuteRSS_SSLInfo

<!-- source: list/shiori-event/other-communication/OnExecuteRSS_SSLInfo.md -->
**カテゴリ:** その他通信イベント

**分類:** SHIORI Event

**対応:** SSP

### 書式

`OnExecuteRSS_SSLInfo`

### 引数・Reference

- **Reference0～**: [OnExecuteHTTPSSLInfoと同じ](OnExecuteHTTPSSLInfo.md)

### 説明

取得失敗(HTTPレスポンスが200以外)でも、SSL/TLSレベルでは接続に成功しているので通知される。

--async・--syncでOnから始まるIDを指定した場合でも、イベント名は置き換わらず常に本イベントで通知される。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event/other-communication/OnExecuteHTTPSSLInfo.md](list/shiori-event/other-communication/OnExecuteHTTPSSLInfo.md)

- 目次: list/shiori-event/other-communication/index.md

---

## OnExecuteRSS_Info

<!-- source: list/shiori-event/other-communication/OnExecuteRSS_Info.md -->
**カテゴリ:** その他通信イベント

**分類:** SHIORI Event

**対応:** SSP 2.9.47

### 書式

`OnExecuteRSS_Info`

### 引数・Reference

- **Reference0～**: [OnExecuteHTTPInfoと同じ](OnExecuteHTTPInfo.md)

### 説明

`--info`オプションを付けた`rss-get`・`rss-post`の取得ごとに、結果の成否にかかわらず1回発生する。[OnExecuteRSS_SSLInfo](OnExecuteRSS_SSLInfo.md)が発生するときはその直後、RSSの解析と[OnExecuteRSSComplete](OnExecuteRSSComplete.md)または[OnExecuteRSSFailure](OnExecuteRSSFailure.md)の前に通知される。

--async・--syncでOnから始まるIDを指定した場合でも、イベント名は置き換わらず常に本イベントで通知される。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event/other-communication/OnExecuteRSS_SSLInfo.md](list/shiori-event/other-communication/OnExecuteRSS_SSLInfo.md)
- [list/shiori-event/other-communication/OnExecuteRSSComplete.md](list/shiori-event/other-communication/OnExecuteRSSComplete.md)
- [list/shiori-event/other-communication/OnExecuteRSSFailure.md](list/shiori-event/other-communication/OnExecuteRSSFailure.md)
- [list/shiori-event/other-communication/OnExecuteHTTPInfo.md](list/shiori-event/other-communication/OnExecuteHTTPInfo.md)

- 目次: list/shiori-event/other-communication/index.md

---

## OnExecuteScheduleComplete

<!-- source: list/shiori-event/other-communication/OnExecuteScheduleComplete.md -->
**カテゴリ:** その他通信イベント

**分類:** SHIORI Event

**対応:** SSP 2.8.91

### 書式

`OnExecuteScheduleComplete`

### 引数・Reference

- **Reference0**: 操作の種類。add または delete
- **Reference1**: 対象の予定のUID。schedule-addでUIDを省略した場合は、SSPが割り当てたUIDが入る。

### 説明

[`\![execute,schedule-add]`](../../sakura-script/misc/bang-execute-schedule-add.md)・[`\![execute,schedule-delete]`](../../sakura-script/misc/bang-execute-schedule-delete-UID.md)で、ゴースト用の予定表への登録・削除が完了した際に発生。

--eventでOnから始まるIDを指定した場合は、そのIDがイベント名になる。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/sakura-script/misc/bang-execute-schedule-add.md](list/sakura-script/misc/bang-execute-schedule-add.md)
- [list/sakura-script/misc/bang-execute-schedule-delete-UID.md](list/sakura-script/misc/bang-execute-schedule-delete-UID.md)

- 目次: list/shiori-event/other-communication/index.md

---

## OnExecuteScheduleFailure

<!-- source: list/shiori-event/other-communication/OnExecuteScheduleFailure.md -->
**カテゴリ:** その他通信イベント

**分類:** SHIORI Event

**対応:** SSP 2.8.91

### 書式

`OnExecuteScheduleFailure`

### 引数・Reference

- **Reference0**: 操作の種類。add または delete
- **Reference1**: 失敗の理由<br /> notauthorized : SSTPなど外部から送られたスクリプトで登録・削除しようとした<br /> invalid : --summary・--startが無い、日時の書式が正しくない、UIDに使えない文字が含まれている、schedule-deleteでUIDが無い<br /> notfound : schedule-deleteで指定したUIDの予定が無い<br /> save : ファイルへの保存に失敗した（登録・削除自体は反映されている）
- **Reference2**: 指定されたUID（無ければ空）

### 説明

`\![execute,schedule-add/schedule-delete]`が失敗した際に発生。

--eventでOnから始まるIDを指定した場合は、そのIDの後ろにFailureをつけたイベント名になる。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/other-communication/index.md

---

## OnExecuteScheduleGetComplete

<!-- source: list/shiori-event/other-communication/OnExecuteScheduleGetComplete.md -->
**カテゴリ:** その他通信イベント

**分類:** SHIORI Event

**対応:** SSP 2.8.91

### 書式

`OnExecuteScheduleGetComplete`

### 引数・Reference

- **Reference0～**: [OnExecuteICalCompleteと同じ](OnExecuteICalComplete.md)。<br /> 対象はゴースト用の予定表だけで、ユーザーが登録した予定やスケジュールセンサの予定は含まれない。

### 説明

[`\![execute,schedule-get]`](../../sakura-script/misc/bang-execute-schedule-get.md)で、ゴースト用の予定表を読み出した際に発生。

--eventでOnから始まるIDを指定した場合は、そのIDがイベント名になる。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/sakura-script/misc/bang-execute-schedule-get.md](list/sakura-script/misc/bang-execute-schedule-get.md)
- [list/shiori-event/other-communication/OnExecuteICalComplete.md](list/shiori-event/other-communication/OnExecuteICalComplete.md)

- 目次: list/shiori-event/other-communication/index.md

---

## OnExecuteFileWatchChange

<!-- source: list/shiori-event/other-communication/OnExecuteFileWatchChange.md -->
**カテゴリ:** その他通信イベント

**分類:** SHIORI Event

**対応:** SSP 2.8.91

### 書式

`OnExecuteFileWatchChange`

### 引数・Reference

- **Reference0**: --asyncで指定した文字列そのもの（無ければ空）
- **Reference1**: 指定したパスの文字列そのもの
- **Reference2**: 変化の種類<br /> ファイルの場合 : modified（更新）、created（作成）、deleted（削除）<br /> ディレクトリの場合 : changed（直下で作成・削除・名前変更・更新のいずれかがあった）、deleted（ディレクトリ自体が無くなった）
- **Reference3**: 監視しているファイルまたはディレクトリのフルパス

### 説明

[`\![execute,filewatch]`](../../sakura-script/misc/bang-execute-filewatch.md)で監視しているファイルまたはディレクトリが変化した際に発生。

--asyncでOnから始まるIDを指定した場合は、そのIDがイベント名になる。

ファイルへの書き込みは短い間に何度も起きることがあるため、変化が止んでから--debounceで指定した時間（省略時は500ミリ秒）だけ待ち、まとめて1回発生する。それより長い間隔を空けて書き込まれた場合や、変化が止まないまま最初の変化から指定時間の3倍が経った場合は、1回の保存で複数回発生することがある。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/sakura-script/misc/bang-execute-filewatch.md](list/sakura-script/misc/bang-execute-filewatch.md)

- 目次: list/shiori-event/other-communication/index.md

---

## OnExecuteFileWatchFailure

<!-- source: list/shiori-event/other-communication/OnExecuteFileWatchFailure.md -->
**カテゴリ:** その他通信イベント

**分類:** SHIORI Event

**対応:** SSP 2.8.91

### 書式

`OnExecuteFileWatchFailure`

### 引数・Reference

- **Reference0**: --asyncで指定した文字列そのもの（無ければ空）
- **Reference1**: 指定したパスの文字列そのもの
- **Reference2**: 失敗の理由<br /> notauthorized : SSTPなど外部から送られたスクリプトで監視しようとした<br /> invalid : パスが指定されていない<br /> notfound : 監視先のディレクトリ（ファイルの場合はそのファイルを置くディレクトリ）が無い、監視を始められない、または監視中に無くなった<br /> limit : SSP全体で監視しているディレクトリの種類が上限（63）を超える

### 説明

[`\![execute,filewatch]`](../../sakura-script/misc/bang-execute-filewatch.md)が失敗した際や、監視を続けられなくなった際に発生。この場合、その監視は解除される。

--asyncでOnから始まるIDを指定した場合は、そのIDの後ろにFailureをつけたイベント名になる。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/sakura-script/misc/bang-execute-filewatch.md](list/sakura-script/misc/bang-execute-filewatch.md)

- 目次: list/shiori-event/other-communication/index.md

---

## OnExecuteWebSocketOpen

<!-- source: list/shiori-event/other-communication/OnExecuteWebSocketOpen.md -->
**カテゴリ:** その他通信イベント

**分類:** SHIORI Event

**対応:** SSP 2.8.05

### 書式

`OnExecuteWebSocketOpen`

### 引数・Reference

- **Reference0**: Sakura Scriptの--asyncオプションで指定されたイベント識別子。
- **Reference1**: 接続URL (ws:// または wss://)。
- **Reference2**: "200"（固定）。

### 説明

WebSocket接続確立時（HTTP 101 Upgrade成功後）に発生。初回接続のみ発火し、再接続成功時はOnExecuteWebSocketReconnectが発生する。<br />
--asyncオプションで指定したeventIDが "On" で始まる場合はeventID+"Open" がイベント名となる。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/other-communication/index.md

---

## OnExecuteWebSocketReceive

<!-- source: list/shiori-event/other-communication/OnExecuteWebSocketReceive.md -->
**カテゴリ:** その他通信イベント

**分類:** SHIORI Event

**対応:** SSP 2.8.05

### 書式

`OnExecuteWebSocketReceive`

### 引数・Reference

- **Reference0**: Sakura Scriptの--asyncオプションで指定されたイベント識別子。
- **Reference1**: 接続URL。
- **Reference2**: opcodeの種別。"1"=テキストフレーム (UTF-8)、"2"=バイナリフレーム。
- **Reference3**: 受信データ。テキストフレームの場合はUTF-8文字列そのまま(改行コードはバイト値1に変換)、バイナリフレームの場合はBase64エンコード文字列。

### 説明

WebSocket接続中にサーバーからデータフレームを受信するたびに発生。断片化フレームは自動的に再組み立てされてから発火する。Ping/Pong/Closeフレームでは発火しない。<br />
--asyncオプションで指定したeventIDが "On" で始まる場合はeventIDそのままがイベント名となる。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/other-communication/index.md

---

## OnExecuteWebSocketReconnect

<!-- source: list/shiori-event/other-communication/OnExecuteWebSocketReconnect.md -->
**カテゴリ:** その他通信イベント

**分類:** SHIORI Event

**対応:** SSP 2.8.05

### 書式

`OnExecuteWebSocketReconnect`

### 引数・Reference

- **Reference0**: Sakura Scriptの--asyncオプションで指定されたイベント識別子。
- **Reference1**: 接続URL。
- **Reference2**: "200"（固定）。

### 説明

エラー切断後の自動再接続が成功したときに発生。OnExecuteWebSocketOpenは発火せず、このイベントがOpenに相当する役割を担う。再接続後の受信は通常どおりOnExecuteWebSocketReceiveで通知される。<br />
--asyncオプションで指定したeventIDが "On" で始まる場合はeventID+"Reconnect" がイベント名となる。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/other-communication/index.md

---

## OnExecuteWebSocketClose

<!-- source: list/shiori-event/other-communication/OnExecuteWebSocketClose.md -->
**カテゴリ:** その他通信イベント

**分類:** SHIORI Event

**対応:** SSP 2.8.05

### 書式

`OnExecuteWebSocketClose`

### 引数・Reference

- **Reference0**: Sakura Scriptの--asyncオプションで指定されたイベント識別子。
- **Reference1**: 接続URL。
- **Reference2**: 切断要因コード。"1000"=正常切断（サーバーまたは`\![close,websocket]`による）、"userbreak"=`\![cancel,websocket]`またはゴースト終了による強制中断。

### 説明

WebSocket接続が最終的に切断されたときに発生。自動再接続を試みた場合はその後に発火する。Failure時は発火しない。<br />
--asyncオプションで指定したeventIDが "On" で始まる場合はeventID+"Close" がイベント名となる。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/other-communication/index.md

---

## OnExecuteWebSocketFailure

<!-- source: list/shiori-event/other-communication/OnExecuteWebSocketFailure.md -->
**カテゴリ:** その他通信イベント

**分類:** SHIORI Event

**対応:** SSP 2.8.05

### 書式

`OnExecuteWebSocketFailure`

### 引数・Reference

- **Reference0**: Sakura Scriptの--asyncオプションで指定されたイベント識別子。
- **Reference1**: 接続URL。
- **Reference2**: エラー内容文字列。初回接続失敗時はSPHttpのエラーテキスト、自動再接続全失敗時は"reconnect failed"（固定）。

### 説明

初回接続でHTTP 101 Upgradeに失敗したとき、または接続中にエラー切断が発生し自動再接続を5回試みてもすべて失敗したときに発生。<br />
--asyncオプションで指定したeventIDが "On" で始まる場合はeventID+"Failure" がイベント名となる。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/other-communication/index.md

---

## OnExecuteWebSocket_SSLInfo

<!-- source: list/shiori-event/other-communication/OnExecuteWebSocket_SSLInfo.md -->
**カテゴリ:** その他通信イベント

**分類:** SHIORI Event

**対応:** SSP 2.8.05

### 書式

`OnExecuteWebSocket_SSLInfo`

### 引数・Reference

- **Reference0**: Sakura Scriptの--asyncオプションで指定されたイベント識別子。
- **Reference1～**: [OnExecuteHTTPSSLInfoのReference1以降と同じ](OnExecuteHTTPSSLInfo.md)。

### 説明

wss://接続時にSSL/TLS接続が確立したときに発生。初回接続時のみ発火し、Upgradeの成否にかかわらず発火する。イベント名は常に固定で--asyncオプションによる変更は不可。\[2.9.47\] より、Upgradeが成功したときにも発火する(それ以前は、成功すると発火しなかった)。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event/other-communication/OnExecuteHTTPSSLInfo.md](list/shiori-event/other-communication/OnExecuteHTTPSSLInfo.md)

- 目次: list/shiori-event/other-communication/index.md

---

## OnExecuteWebSocket_Info

<!-- source: list/shiori-event/other-communication/OnExecuteWebSocket_Info.md -->
**カテゴリ:** その他通信イベント

**分類:** SHIORI Event

**対応:** SSP 2.9.47

### 書式

`OnExecuteWebSocket_Info`

### 引数・Reference

- **Reference0**: Sakura Scriptの--asyncオプションで指定されたイベント識別子。
- **Reference1～**: [OnExecuteHTTPInfoのReference1以降と同じ](OnExecuteHTTPInfo.md)。ただし、メッセージ単位の通信になるため`size_download`、`speed_download`、`content_type`、`content_encoding`は含まれない。`time_total`はUpgradeの応答を受け取るまでの時間で、成功したときの`response_code`は通常`101`である。

### 説明

`--info`オプションを付けた`websocket`の初回接続(Upgrade)ごとに、成否にかかわらず1回発生する。自動再接続では発生しない。[OnExecuteWebSocket_SSLInfo](OnExecuteWebSocket_SSLInfo.md)が発生するときはその直後、[OnExecuteWebSocketOpen](OnExecuteWebSocketOpen.md)または[OnExecuteWebSocketFailure](OnExecuteWebSocketFailure.md)の前に通知される。イベント名は常に固定で、--asyncオプションによる変更はできない。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event/other-communication/OnExecuteWebSocket_SSLInfo.md](list/shiori-event/other-communication/OnExecuteWebSocket_SSLInfo.md)
- [list/shiori-event/other-communication/OnExecuteWebSocketOpen.md](list/shiori-event/other-communication/OnExecuteWebSocketOpen.md)
- [list/shiori-event/other-communication/OnExecuteWebSocketFailure.md](list/shiori-event/other-communication/OnExecuteWebSocketFailure.md)
- [list/shiori-event/other-communication/OnExecuteHTTPInfo.md](list/shiori-event/other-communication/OnExecuteHTTPInfo.md)

- 目次: list/shiori-event/other-communication/index.md

---

## OnPingComplete

<!-- source: list/shiori-event/other-communication/OnPingComplete.md -->
**カテゴリ:** その他通信イベント

**分類:** SHIORI Event

**対応:** SSP

### 書式

`OnPingComplete`

### 引数・Reference

- **Reference0**: --eventで指定した文字列そのもの
- **Reference1**: 送信元アドレス \[`\1`\] 全送信回数 \[`\1`\] 成功回数 \[`\1`\] 失敗回数 \[`\1`\]はバイト値1
- **Reference2**: 「OK」またはエラー情報 \[`\1`\] 返答元アドレス \[`\1`\] RTT(往復にかかった時間ms) \[`\1`\]はバイト値1<br /> Reference2以降、送信済みのPingの1回ごとの情報が記録される。Progressの場合は不完全。<br /> エラー情報は[ICMP_ECHO_REPLY Structure の Statusヘッダ](https://learn.microsoft.com/ja-jp/windows/win32/api/ipexport/ns-ipexport-icmp_echo_reply)を参照。

### 説明

`\![execute,ping]`で指定回数のping実行完了時に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/other-communication/index.md

---

## OnPingProgress

<!-- source: list/shiori-event/other-communication/OnPingProgress.md -->
**カテゴリ:** その他通信イベント

**分類:** SHIORI Event

**対応:** SSP

### 書式

`OnPingProgress`

### 引数・Reference

- **Reference0**: --eventで指定した文字列そのもの
- **Reference1**: 送信元アドレス \[`\1`\] 全送信回数 \[`\1`\] 成功回数 \[`\1`\] 失敗回数 \[`\1`\]はバイト値1
- **Reference2**: 「OK」またはエラー情報 \[`\1`\] 返答元アドレス \[`\1`\] RTT(往復にかかった時間ms) \[`\1`\]はバイト値1<br /> Reference2以降、送信済みのPingの1回ごとの情報が記録される。Progressの場合は不完全。<br /> エラー情報は[ICMP_ECHO_REPLY Structure の Statusヘッダ](https://learn.microsoft.com/ja-jp/windows/win32/api/ipexport/ns-ipexport-icmp_echo_reply)を参照。

### 説明

`\![execute,ping]`でping実行中に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/other-communication/index.md

---

## OnNSLookupComplete

<!-- source: list/shiori-event/other-communication/OnNSLookupComplete.md -->
**カテゴリ:** その他通信イベント

**分類:** SHIORI Event

**対応:** SSP

### 書式

`OnNSLookupComplete`

### 引数・Reference

- **Reference0**: --eventで指定した文字列そのもの
- **Reference1**: --hostで指定した文字列そのもの
- **Reference2**: 正引きでlookup、逆引きでreverse
- **Reference3**: 実行結果。正引きでIP、逆引きでホスト名。--typeなどを指定してDNSに直接問い合わせたとき(\[2.9.48\])は、指定した型の最初のレコードの内容(例: MXなら`10 mx.example.com`)。
- **Reference4以降**: \[2.9.48\]: --typeなどを指定してDNSに直接問い合わせたときだけ。見つかったレコード1つにつき1つで、名前・TTL(秒)・型・内容・セクションをバイト値1(`\1`)で区切ったもの。セクションは`answer`・`authority`・`additional`のどれか。指定した型のほかに、CNAMEなど関連するレコードも入ることがある。内容を文字列にできない関連レコードは入らない。

### 説明

`\![execute,nslookup]`で成功時に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/other-communication/index.md

---

## OnNSLookupFailure

<!-- source: list/shiori-event/other-communication/OnNSLookupFailure.md -->
**カテゴリ:** その他通信イベント

**分類:** SHIORI Event

**対応:** SSP

### 書式

`OnNSLookupFailure`

### 引数・Reference

- **Reference0**: --eventで指定した文字列そのもの
- **Reference1**: --hostで指定した文字列そのもの
- **Reference2**: 正引きでlookup、逆引きでreverse
- **Reference3**: \[2.9.48\]: --typeなどを指定してDNSに直接問い合わせたときだけ。失敗の理由で、次のどれか。 - `nxdomain`: その名前がない - `nodata`: 名前はあるが、その型のレコードがない - `servfail`: サーバーが失敗を返した - `refused`: サーバーが問い合わせを拒否した - `timeout`: サーバーが応答しない - `empty`: 成功したが結果が空だった(Windows 10でHTTPSを調べたときなど) - `invalid`: 名前が正しくない、またはIPに対してPTR以外の型を指定した - `unsupported`: 調べられない型を指定した - `unreadable`: 指定した型のレコードの内容を文字列にできなかった - `badserver`: --serverのサーバーがIPv4のアドレスにならない - `failed`: その他の失敗

### 説明

`\![execute,nslookup]`で失敗時に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/other-communication/index.md

---

## OnRaisePluginFailure

<!-- source: list/shiori-event/event-send-failure/OnRaisePluginFailure.md -->
**カテゴリ:** イベント送信失敗イベント

**分類:** SHIORI Event

**対応:** SSP

### 書式

`OnRaisePluginFailure`

### 引数・Reference

- **Reference0**: 見つからなかった場合、notfound。<br /> 無効設定だった場合、disabled。<br /> 他、204など実行結果。
- **Reference1**: プラグインの名前またはID。
- **Reference2**: 実行しようとしたイベントID。
- **Reference3～**: 実行しようとしたイベントのReference。

### 説明

`\![raiseplugin]`が失敗した際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/event-send-failure/index.md

---

## OnNotifyPluginFailure

<!-- source: list/shiori-event/event-send-failure/OnNotifyPluginFailure.md -->
**カテゴリ:** イベント送信失敗イベント

**分類:** SHIORI Event

**対応:** SSP

### 書式

`OnNotifyPluginFailure`

### 引数・Reference

- **Reference0**: 見つからなかった場合、notfound。<br /> 無効設定だった場合、disabled。<br /> 他、204など実行結果。
- **Reference1**: プラグインの名前またはID。
- **Reference2**: 実行しようとしたイベントID。
- **Reference3～**: 実行しようとしたイベントのReference。

### 説明

`\![notifyplugin]`が失敗した際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/event-send-failure/index.md

---

## OnRaiseOtherFailure

<!-- source: list/shiori-event/event-send-failure/OnRaiseOtherFailure.md -->
**カテゴリ:** イベント送信失敗イベント

**分類:** SHIORI Event

**対応:** SSP

### 書式

`OnRaiseOtherFailure`

### 引数・Reference

- **Reference0**: 見つからなかった場合、notfound。<br /> `\t`中だった場合、timecritical。<br /> パッシブモードだった場合、passivemode。<br /> インダクションモードだった場合、inductionmode。<br /> 最小化中だった場合、minimized。<br /> 他、204など実行結果。<br /> \_\_SYSTEM_ALL_GHOST\_\_などの場合バイト値1区切りのリスト。
- **Reference1**: ゴースト名または`\0`名。<br /> \_\_SYSTEM_ALL_GHOST\_\_などの場合バイト値1区切りのリスト。
- **Reference2**: 実行しようとしたイベントID。
- **Reference3～**: 実行しようとしたイベントのReference。

### 説明

`\![raiseother]`が失敗した際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/event-send-failure/index.md

---

## OnNotifyOtherFailure

<!-- source: list/shiori-event/event-send-failure/OnNotifyOtherFailure.md -->
**カテゴリ:** イベント送信失敗イベント

**分類:** SHIORI Event

**対応:** SSP

### 書式

`OnNotifyOtherFailure`

### 引数・Reference

- **Reference0**: 見つからなかった場合、notfound。<br /> `\t`中だった場合、timecritical。<br /> パッシブモードだった場合、passivemode。<br /> インダクションモードだった場合、inductionmode。<br /> 最小化中だった場合、minimized。<br /> 他、204など実行結果。<br /> \_\_SYSTEM_ALL_GHOST\_\_などの場合バイト値1区切りのリスト。
- **Reference1**: ゴースト名または`\0`名。<br /> \_\_SYSTEM_ALL_GHOST\_\_などの場合バイト値1区切りのリスト。
- **Reference2**: 実行しようとしたイベントID。
- **Reference3～**: 実行しようとしたイベントのReference。

### 説明

`\![notifyother]`が失敗した際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/event-send-failure/index.md

---

## OnOverlap

<!-- source: list/shiori-event/overlap/OnOverlap.md -->
**カテゴリ:** 見切れ・重なりイベント

**分類:** SHIORI Event

**対応:** SSP / Ninix

### 書式

`OnOverlap`

### 引数・Reference

- **Reference0**: ID-ID \[`\1`\] ID-ID \[`\1`\] ID-ID ...<br /> \[`\1`\] はバイト値1<br /> 例：0-1 \[`\1`\] 0-2 で、0番ウインドウと1番ウインドウ、0番ウインドウと2番ウインドウが重なっていることを示す。
- **Reference1**: Reference0と同じフォーマットで、状態が変わる前（＝1回前のイベント発生時のReference0）が通知される。
- **Reference2**: `\![move]`・`\![moveasync]`で動いているキャラクターのうち、Reference0かReference1に出てくるもののID（複数は \[`\1`\] 区切り）。動いているキャラクター（`\![set,sticky-window]`で連動する相方を含む）が関わらない変化（ドラッグ・`\![set,position]`・サーフェス切り替えなど）では空。\[2.9.45\]
- **Reference3**: Reference2の各キャラクターを動かしている、このゴースト自身の移動の`--event=`のID（Reference2と同じ並び。IDの無い移動は空要素）。どの移動を`\![moveasync,cancel]`するかの手がかりに使う。\[2.9.45\]

### 説明

キャラクター（サーフェス）のウインドウが重なった時に発生。<br />
重なり状態が変わった際に逐次通知されるので、「重ならなくなった」も工夫すれば検出できる。


`\![move]`・`\![moveasync]`が動いている間は、約100ミリ秒周期で判定される（動いていないときは約2秒周期）。移動中に重なり・見切れを検出して、応答のスクリプトの`\![moveasync,cancel]`で止められる。\[2.9.45\]<br />
利用者設定（ghost.nomikire・ghost.nokasanari）で止められているときは発生しないが、`\![move]`・`\![moveasync]`に`--option=force-overlap-events`を付けると、その移動が動いている間だけ、動かしているゴーストに限って発生する（`#kasanari`・`#mikire`の自動再生とプロパティは設定どおり）。\[2.9.45\]

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/overlap/index.md

---

## OnOtherOverlap

<!-- source: list/shiori-event/overlap/OnOtherOverlap.md -->
**カテゴリ:** 見切れ・重なりイベント

**分類:** SHIORI Event

**対応:** SSP / Ninix

### 書式

`OnOtherOverlap`

### 引数・Reference

- **Reference0**: Sakura名/ID-Sakura名/ID \[`\1`\] Sakura名/ID-Sakura名/ID \[`\1`\] Sakura名/ID-Sakura名/ID ...<br /> \[`\1`\] はバイト値1<br /> 例：Emily/0-マリ/1 \[`\1`\] マリ/0-所長たん/1
- **Reference1**: Reference0と同じフォーマットで、状態が変わる前（＝1回前のイベント発生時のReference0）が通知される。
- **Reference2**: `\![move]`・`\![moveasync]`で動いているキャラクターのうち、Reference0かReference1に出てくるもの（Sakura名/ID。複数は \[`\1`\] 区切り。他のゴーストの移動も含む）。動いているキャラクターが関わらない変化では空。\[2.9.45\]
- **Reference3**: Reference2の各キャラクターのうち、受け取るゴースト自身が動かしているものの、その移動の`--event=`のID（Reference2と同じ並び。他のゴーストのキャラクターやIDの無い移動は空要素）。\[2.9.45\]

### 説明

他も含めて全起動中のキャラクター（サーフェス）のウインドウが重なった時に発生。OnOverlapのグローバル版。<br />
重なり状態が変わった際に逐次通知されるので、「重ならなくなった」も工夫すれば検出できる。<br />
自分自身の情報も一緒に通知されるので注意。


`\![move]`・`\![moveasync]`が動いている間は、約100ミリ秒周期で判定される（動いていないときは約2秒周期）。移動中に重なり・見切れを検出して、応答のスクリプトの`\![moveasync,cancel]`で止められる。\[2.9.45\]<br />
利用者設定（ghost.nomikire・ghost.nokasanari）で止められているときは発生しないが、`\![move]`・`\![moveasync]`に`--option=force-overlap-events`を付けると、その移動が動いている間だけ、動かしているゴーストに限って発生する（`#kasanari`・`#mikire`の自動再生とプロパティは設定どおり）。\[2.9.45\]

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/overlap/index.md

---

## OnOffscreen

<!-- source: list/shiori-event/overlap/OnOffscreen.md -->
**カテゴリ:** 見切れ・重なりイベント

**分類:** SHIORI Event

**対応:** SSP / Ninix

### 書式

`OnOffscreen`

### 引数・Reference

- **Reference0**: ID \[`\1`\] ID \[`\1`\] ID ...<br /> \[`\1`\] はバイト値1<br /> 例：1 \[`\1`\] 2 で、1番ウインドウと2番ウインドウが見切れていることを示す。
- **Reference1**: Reference0と同じフォーマットで、状態が変わる前（＝1回前のイベント発生時のReference0）が通知される。
- **Reference2**: `\![move]`・`\![moveasync]`で動いているキャラクターのうち、Reference0かReference1に出てくるもののID（複数は \[`\1`\] 区切り）。動いているキャラクター（`\![set,sticky-window]`で連動する相方を含む）が関わらない変化（ドラッグ・`\![set,position]`・サーフェス切り替えなど）では空。\[2.9.45\]
- **Reference3**: Reference2の各キャラクターを動かしている、このゴースト自身の移動の`--event=`のID（Reference2と同じ並び。IDの無い移動は空要素）。どの移動を`\![moveasync,cancel]`するかの手がかりに使う。\[2.9.45\]

### 説明

キャラクター（サーフェス）のウインドウがモニタ（作業領域）外にひっかかった、あるいは出た時に発生。見切れ。<br />
見切れ状態が変わった際に逐次通知されるので、「見切れなくなった」も工夫すれば検出できる。


`\![move]`・`\![moveasync]`が動いている間は、約100ミリ秒周期で判定される（動いていないときは約2秒周期）。移動中に重なり・見切れを検出して、応答のスクリプトの`\![moveasync,cancel]`で止められる。\[2.9.45\]<br />
利用者設定（ghost.nomikire・ghost.nokasanari）で止められているときは発生しないが、`\![move]`・`\![moveasync]`に`--option=force-overlap-events`を付けると、その移動が動いている間だけ、動かしているゴーストに限って発生する（`#kasanari`・`#mikire`の自動再生とプロパティは設定どおり）。\[2.9.45\]

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/overlap/index.md

---

## OnOtherOffscreen

<!-- source: list/shiori-event/overlap/OnOtherOffscreen.md -->
**カテゴリ:** 見切れ・重なりイベント

**分類:** SHIORI Event

**対応:** SSP / Ninix

### 書式

`OnOtherOffscreen`

### 引数・Reference

- **Reference0**: Sakura名/ID \[`\1`\] Sakura名/ID \[`\1`\] Sakura名/ID ...<br /> \[`\1`\] はバイト値1<br /> 例：Emily/1 \[`\1`\] 所長たん/0
- **Reference1**: Reference0と同じフォーマットで、状態が変わる前（＝1回前のイベント発生時のReference0）が通知される。
- **Reference2**: `\![move]`・`\![moveasync]`で動いているキャラクターのうち、Reference0かReference1に出てくるもの（Sakura名/ID。複数は \[`\1`\] 区切り。他のゴーストの移動も含む）。動いているキャラクターが関わらない変化では空。\[2.9.45\]
- **Reference3**: Reference2の各キャラクターのうち、受け取るゴースト自身が動かしているものの、その移動の`--event=`のID（Reference2と同じ並び。他のゴーストのキャラクターやIDの無い移動は空要素）。\[2.9.45\]

### 説明

他を含めてキャラクター（サーフェス）のウインドウがモニタ（作業領域）外にひっかかった、あるいは出た時に発生。見切れ。OnOffscreenのグローバル版。<br />
見切れ状態が変わった際に逐次通知されるので、「見切れなくなった」も工夫すれば検出できる。<br />
自分自身の情報も一緒に通知されるので注意。


`\![move]`・`\![moveasync]`が動いている間は、約100ミリ秒周期で判定される（動いていないときは約2秒周期）。移動中に重なり・見切れを検出して、応答のスクリプトの`\![moveasync,cancel]`で止められる。\[2.9.45\]<br />
利用者設定（ghost.nomikire・ghost.nokasanari）で止められているときは発生しないが、`\![move]`・`\![moveasync]`に`--option=force-overlap-events`を付けると、その移動が動いている間だけ、動かしているゴーストに限って発生する（`#kasanari`・`#mikire`の自動再生とプロパティは設定どおり）。\[2.9.45\]

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/overlap/index.md

---

## OnNetworkHeavy

<!-- source: list/shiori-event/os-state/OnNetworkHeavy.md -->
**カテゴリ:** OS状態イベント

**分類:** SHIORI Event

**対応:** Materia / SSP / CROW

### 書式

`OnNetworkHeavy`

### 引数・Reference

- **Reference0**: ※SSPのみ　タイムアウトするまでの時間。(秒単位)
- **Reference1**: ※SSPのみ　今までの経過時間。(秒単位) \[2.6.42～\]

### 説明

相手サーバが時間内に応答しなかった際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/os-state/index.md

---

## OnNetworkStatusChange

<!-- source: list/shiori-event/os-state/OnNetworkStatusChange.md -->
**カテゴリ:** OS状態イベント

**分類:** SHIORI Event

**対応:** SSP

### 書式

`OnNetworkStatusChange`

### 引数・Reference

- **Reference0**: onlineまたはoffline。
- **Reference1**: 現在居るマシンに割り当てられているIPアドレスのバイト値1区切りリスト。
- **Reference2**: 接続の種類。 \[SSP 2.4.22\]<br /> bluetooth : Bluetooth<br /> cellular : 携帯回線もしくは通常のPPP(PPPoE等除く)<br /> ethernet : Ethernet (有線LAN)<br /> none : 接続なし<br /> wifi : 無線LAN<br /> wimax : WiMAX<br /> other : その他不明<br /> unknown : 検出に失敗
- **Reference3**: 接続回線のダウンロード側の最大通信速度を示す数値。単位はMbps。 \[SSP 2.4.22\]
- **Reference4**: 接続回線のダウンロード側の推定有効通信速度を示す数値。単位はMbps。 \[SSP 2.5.26\]<br /> 通信統計が取得できない環境や、統計値が不正確な状態ではReference3と同じ値となる。
- **Reference5**: 接続回線が従量課金回線かどうかを通知する。 \[SSP 2.6.15\]<br /> unknown : 未設定/不明<br /> unrestricted : 完全使い放題<br /> fixed : データ量の上限がある定額制<br /> variable : 従量課金<br /> Windows 10/11で「従量制課金接続」を設定するとfixedになる。

### 説明

ネットワーク接続状態が変わった際に発生。<br />
起動直後のみNOTIFYで通知。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/os-state/index.md

---

## OnScreenSaverStart

<!-- source: list/shiori-event/os-state/OnScreenSaverStart.md -->
**カテゴリ:** OS状態イベント

**分類:** SHIORI Event

**対応:** SSP

### 書式

`OnScreenSaverStart`

### 引数・Reference

- **Reference0**: スクリーンセーバ名
- **Reference1**: スクリーンセーバ実行ファイルのパス
- **Reference2**: スクリーンセーバ実行までの待ち時間(秒)

### 説明

スクリーンセーバーが起動した際に発生。*\[NOTIFY\]*

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/os-state/index.md

---

## OnScreenSaverEnd

<!-- source: list/shiori-event/os-state/OnScreenSaverEnd.md -->
**カテゴリ:** OS状態イベント

**分類:** SHIORI Event

**対応:** SSP

### 書式

`OnScreenSaverEnd`

### 引数・Reference

- **Reference0**: スクリーンセーバ名
- **Reference1**: スクリーンセーバ実行ファイルのパス
- **Reference2**: スクリーンセーバ実行までの待ち時間(秒)

### 説明

スクリーンセーバーが終了した際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/os-state/index.md

---

## OnSessionLock

<!-- source: list/shiori-event/os-state/OnSessionLock.md -->
**カテゴリ:** OS状態イベント

**分類:** SHIORI Event

**対応:** SSP 2.5.50

### 書式

`OnSessionLock`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

ログイン状態のままロック画面に戻った際に発生。Windowsの場合は簡易ユーザー切り替えでも発生する。<br />
本イベントはNOTIFYではないが、当然何を実行してもユーザーには見えないので注意。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/os-state/index.md

---

## OnSessionUnlock

<!-- source: list/shiori-event/os-state/OnSessionUnlock.md -->
**カテゴリ:** OS状態イベント

**分類:** SHIORI Event

**対応:** SSP 2.5.50

### 書式

`OnSessionUnlock`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

ロック画面から通常の操作に戻った際に発生。Windowsの場合は簡易ユーザー切り替えでも発生する。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/os-state/index.md

---

## OnSessionDisconnect

<!-- source: list/shiori-event/os-state/OnSessionDisconnect.md -->
**カテゴリ:** OS状態イベント

**分類:** SHIORI Event

**対応:** SSP 2.5.53

### 書式

`OnSessionDisconnect`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

簡易ユーザー切り替えで他のユーザーアカウントへの切り替え操作を行った時に発生する。<br />
Windows上ではOnSessionLockとセットで通知され、さらに強制最小化されるためOnWindowStateMinimizeも発生する。<br />
この挙動はWindows特有の制約であり、他のOS上で同様の動きになるとは限らない点に注意。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/os-state/index.md

---

## OnSessionReconnect

<!-- source: list/shiori-event/os-state/OnSessionReconnect.md -->
**カテゴリ:** OS状態イベント

**分類:** SHIORI Event

**対応:** SSP 2.5.53

### 書式

`OnSessionReconnect`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

簡易ユーザー切り替えで実行中のユーザーアカウントに戻ってきた時に発生する。<br />
Windows上ではOnSessionUnlockとセットで通知され、さらに強制最小化されたのが解除されるためOnWindowStateRestoreも発生する。<br />
この挙動はWindows特有の制約であり、他のOS上で同様の動きになるとは限らない点に注意。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/os-state/index.md

---

## OnCPULoadHigh

<!-- source: list/shiori-event/os-state/OnCPULoadHigh.md -->
**カテゴリ:** OS状態イベント

**分類:** SHIORI Event

**対応:** SSP 2.5.56

### 書式

`OnCPULoadHigh`

### 引数・Reference

- **Reference0**: 現在の負荷率％

### 説明

CPU負荷が高い時に発生する。(今のところおおよそ80％ぐらいが少し続いたら発動)

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/os-state/index.md

---

## OnCPULoadLow

<!-- source: list/shiori-event/os-state/OnCPULoadLow.md -->
**カテゴリ:** OS状態イベント

**分類:** SHIORI Event

**対応:** SSP 2.5.56

### 書式

`OnCPULoadLow`

### 引数・Reference

- **Reference0**: 現在の負荷率％

### 説明

CPU負荷が高い状態から低く戻った時に発動する。(今のところHigh発動後60％を下回った時)

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/os-state/index.md

---

## OnMemoryLoadHigh

<!-- source: list/shiori-event/os-state/OnMemoryLoadHigh.md -->
**カテゴリ:** OS状態イベント

**分類:** SHIORI Event

**対応:** SSP 2.5.56

### 書式

`OnMemoryLoadHigh`

### 引数・Reference

- **Reference0**: 現在の使用量％

### 説明

メモリ使用量が高い時に発生する。(今のところおおよそ80％ぐらいが少し続いたら発動)

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/os-state/index.md

---

## OnMemoryLoadLow

<!-- source: list/shiori-event/os-state/OnMemoryLoadLow.md -->
**カテゴリ:** OS状態イベント

**分類:** SHIORI Event

**対応:** SSP 2.5.56

### 書式

`OnMemoryLoadLow`

### 引数・Reference

- **Reference0**: 現在の使用量％

### 説明

メモリ使用量が高い状態から低く戻った時に発動する。(今のところHigh発動後60％を下回った時)

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/os-state/index.md

---

## OnDisplayChange

<!-- source: list/shiori-event/os-state/OnDisplayChange.md -->
**カテゴリ:** OS状態イベント

**分類:** SHIORI Event

**対応:** SSP / CROW / Ninix

### 書式

`OnDisplayChange`

### 引数・Reference

- **Reference0**: 変化後の色深度（bpp）
- **Reference1**: 変化後の解像度（width）
- **Reference2**: 変化後の解像度（height）

### 説明

デスクトップ（プライマリスクリーン）の解像度／色深度が変更された際に発生。*\[起動時NOTIFY/他GET\]*

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/os-state/index.md

---

## OnDisplayHandover

<!-- source: list/shiori-event/os-state/OnDisplayHandover.md -->
**カテゴリ:** OS状態イベント

**分類:** SHIORI Event

**対応:** SSP 2.4.09

### 書式

`OnDisplayHandover`

### 引数・Reference

- **Reference0**: init (位置初期化完了時) か update (初期化後の更新) 。<br /> initは起動後ウインドウの位置が決定した際に通知され、OnBootより前とは限らない。
- **Reference1**: 本体の場合は0、相方の場合は1。SSP/CROWでは2以降もある。
- **Reference2**: 移動前　左,上,右,下,ビット深度,プライマリモニタかどうか(0/1)　init時は空欄<br /> 例： 0,0,1600,900,32,1
- **Reference3**: 移動後　左,上,右,下,ビット深度,プライマリモニタかどうか(0/1)

### 説明

スクリーン間を跨いでウインドウを移動させた際に発生。*\[NOTIFY/他GET\]*

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/os-state/index.md

---

## OnDisplayChangeEx

<!-- source: list/shiori-event/os-state/OnDisplayChangeEx.md -->
**カテゴリ:** OS状態イベント

**分類:** SHIORI Event

**対応:** SSP 2.4.09/タスクバーは2.6.35

### 書式

`OnDisplayChangeEx`

### 引数・Reference

- **Reference0**: init (起動時通知) か update (起動後の更新)
- **Reference1～**: 左,上,右,下,ビット深度,プライマリモニタかどうか(0/1),タスクバーの位置(left,top,right,bottom,unknown),タスクバーと作業領域の区切り座標<br /> 例： 0,0,1600,900,32,1,bottom,1560<br /> [ウインドウモード](OnWindowModeChange.md)では、コンテナのクライアント領域を1枚の画面とした1件だけになる(例： 0,0,1280,720,32,1,unknown,0)。実モニタの変更では発生せず、コンテナのサイズ変更やウインドウモードの切り替えで発生する。

### 説明

スクリーンの解像度／色深度が変更された際に発生。マルチモニタ対応。*\[起動時NOTIFY/他GET\]*

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event/os-state/OnWindowModeChange.md](list/shiori-event/os-state/OnWindowModeChange.md)

- 目次: list/shiori-event/os-state/index.md

---

## OnDisplayPowerStatus

<!-- source: list/shiori-event/os-state/OnDisplayPowerStatus.md -->
**カテゴリ:** OS状態イベント

**分類:** SHIORI Event

**対応:** SSP 2.4以降

### 書式

`OnDisplayPowerStatus`

### 引数・Reference

- **Reference0**: 1 = ON / 0 = OFF

### 説明

モニタの電源がON/OFFされた時に発生する。単純にON/OFFされた時だけでなく、ノート型で蓋を閉じた時も対象となる。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/os-state/index.md

---

## OnBatteryNotify

<!-- source: list/shiori-event/os-state/OnBatteryNotify.md -->
**カテゴリ:** OS状態イベント

**分類:** SHIORI Event

**対応:** SSP

### 書式

`OnBatteryNotify`

### 引数・Reference

- **Reference0**: 残りバッテリー％。
- **Reference1**: 残り時間。不明の場合は-1。
- **Reference2**: offline(バッテリー駆動)・online(電源供給中)・backup(UPSなど補助電源)　のいずれか。
- **Reference3**: 以下の状態を示す文字列をカンマ区切りで通知。例： low,charging<br /> high：バッテリー残量が2/3以上<br /> low：バッテリー残量が1/3以下 (OnBatteryLowも発生)<br /> critical：バッテリー残量が5％以下 (OnBatteryCriticalも発生)<br /> charging：バッテリーが充電中（OnBatteryChargingStart/Stopも発生）<br /> no_battery：バッテリーが取り外されている<br /> power_saving：バッテリー節約機能がON (SSP 2.3.94以降/Windows 10以降)

### 説明

残りバッテリー量を通知。起動時のみ*\[NOTIFY\]*で通知され、他はGET。


Windows 7より前のOSでは、high/lowの基準が異なることがある。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/os-state/index.md

---

## OnBatteryLow

<!-- source: list/shiori-event/os-state/OnBatteryLow.md -->
**カテゴリ:** OS状態イベント

**分類:** SHIORI Event

**対応:** SSP

### 書式

`OnBatteryLow`

### 引数・Reference

- **Reference0～**: OnBatteryNotifyと同じ。Reference3がlow以下になった場合、OnBatteryNotifyが発生後に本イベントも発生するので、OnBatteryNotifyに適切な処理を実装している場合こちらの対応は不要。

### 説明

バッテリー残量が少なめ(OnBatteryNotify Reference3がlow以下)になった際に発生する。<br />
外部アプリ「きのこ」が通知するイベントに[同名の物](../../shiori-event-ex/app-kinoko/OnBatteryCritical-kinoko.md)があるので注意。<br />
「きのこ」との互換用イベントとして実装されている。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event-ex/app-kinoko/OnBatteryCritical-kinoko.md](list/shiori-event-ex/app-kinoko/OnBatteryCritical-kinoko.md)

- 目次: list/shiori-event/os-state/index.md

---

## OnBatteryCritical

<!-- source: list/shiori-event/os-state/OnBatteryCritical.md -->
**カテゴリ:** OS状態イベント

**分類:** SHIORI Event

**対応:** SSP

### 書式

`OnBatteryCritical`

### 引数・Reference

- **Reference0～**: OnBatteryNotifyと同じ。Reference3がcriticalになった場合、OnBatteryNotifyが発生後に本イベントも発生するので、OnBatteryNotifyに適切な処理を実装している場合こちらの対応は不要。

### 説明

バッテリー残量が極端に少なく(OnBatteryNotify Reference3がcritical以下)になった際に発生する。<br />
外部アプリ「きのこ」が通知するイベントに[同名の物](../../shiori-event-ex/app-kinoko/OnBatteryCritical-kinoko.md)があるので注意。<br />
「きのこ」との互換用イベントとして実装されている。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event-ex/app-kinoko/OnBatteryCritical-kinoko.md](list/shiori-event-ex/app-kinoko/OnBatteryCritical-kinoko.md)

- 目次: list/shiori-event/os-state/index.md

---

## OnBatteryChargingStart

<!-- source: list/shiori-event/os-state/OnBatteryChargingStart.md -->
**カテゴリ:** OS状態イベント

**分類:** SHIORI Event

**対応:** SSP

### 書式

`OnBatteryChargingStart`

### 引数・Reference

- **Reference0～**: OnBatteryNotifyと同じ。

### 説明

バッテリーの充電を開始した場合に発生する。<br />
「[Androidの伺か](http://tatadenden.blog23.fc2.com/)（[アーカイブ](https://web.archive.org/web/20240106101741/http://tatadenden.blog23.fc2.com/)）」互換イベント。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/os-state/index.md

---

## OnBatteryChargingStop

<!-- source: list/shiori-event/os-state/OnBatteryChargingStop.md -->
**カテゴリ:** OS状態イベント

**分類:** SHIORI Event

**対応:** SSP

### 書式

`OnBatteryChargingStop`

### 引数・Reference

- **Reference0～**: OnBatteryNotifyと同じ。

### 説明

バッテリーの充電を停止した場合に発生する。満充電になった時とは限らない。<br />
「[Androidの伺か](http://tatadenden.blog23.fc2.com/)（[アーカイブ](https://web.archive.org/web/20240106101741/http://tatadenden.blog23.fc2.com/)）」互換イベント。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/os-state/index.md

---

## OnDeviceArrival

<!-- source: list/shiori-event/os-state/OnDeviceArrival.md -->
**カテゴリ:** OS状態イベント

**分類:** SHIORI Event

**対応:** SSP

### 書式

`OnDeviceArrival`

### 引数・Reference

- **Reference\**: *: タイプ、名前、製造者名、デバイスファイル名がバイト値1区切りで返る。

### 説明

デバイスを検出された際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/os-state/index.md

---

## OnDeviceRemove

<!-- source: list/shiori-event/os-state/OnDeviceRemove.md -->
**カテゴリ:** OS状態イベント

**分類:** SHIORI Event

**対応:** SSP

### 書式

`OnDeviceRemove`

### 引数・Reference

- **Reference\**: *: タイプ、名前、製造者名、デバイスファイル名がバイト値1区切りで返る。

### 説明

デバイスを削除された際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/os-state/index.md

---

## OnTabletMode

<!-- source: list/shiori-event/os-state/OnTabletMode.md -->
**カテゴリ:** OS状態イベント

**分類:** SHIORI Event

**対応:** SSP 2.5.02

### 書式

`OnTabletMode`

### 引数・Reference

- **Reference0**: 0/1：1がタブレットモード(OSがタブレット機の操作に最適化された状態)、0がモードOFF

### 説明

OSがタブレット機の操作に最適化された状態に切り替えられた際に発生。<br />
起動直後にNOTIFY(喋れない)で通知され、切り替わった時にGET(喋れる)で通知される。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/os-state/index.md

---

## OnDarkTheme

<!-- source: list/shiori-event/os-state/OnDarkTheme.md -->
**カテゴリ:** OS状態イベント

**分類:** SHIORI Event

**対応:** SSP 2.5.02

### 書式

`OnDarkTheme`

### 引数・Reference

- **Reference0**: 0/1：アプリ設定 1がダークテーマ、0が通常（明るい）テーマ
- **Reference1**: 0/1：システム設定 1がダークテーマ、0が通常（明るい）テーマ (2.6.29)

### 説明

OSがダークテーマ(暗めの表示)に切り替えられた際に発生。<br />
起動直後にNOTIFY(喋れない)で通知され、切り替わった時にGET(喋れる)で通知される。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/os-state/index.md

---

## OnDesktopWallpaperChange

<!-- source: list/shiori-event/os-state/OnDesktopWallpaperChange.md -->
**カテゴリ:** OS状態イベント

**分類:** SHIORI Event

**対応:** SSP 2.8.86

### 書式

`OnDesktopWallpaperChange`

### 引数・Reference

- **Reference0**: init (起動時通知) か update (起動後の変更)
- **Reference1**: 変更のきっかけ。<br /> user：利用者が変更した<br /> slideshow：スライドショーの自動送り<br /> spotlight：Windowsスポットライトの自動更新<br /> theme：テーマの切り替えに伴うもの<br /> self：SSP自身が変更した(画像のDnD・プロファイルからの復元)<br /> unknown：変更されたことは確かだが、きっかけが判別できない<br /> ウインドウモードでは、コンテナのメニューやウインドウモードの切り替えによる変更はuser、`\![set,wallpaper]`・`\![restore,wallpaper]`による変更はselfになる。起動時通知(init)でコンテナの背景が「デスクトップ」以外の場合はunknown。
- **Reference2**: 現在の壁紙画像のフルパス。単色背景の場合や取得できなかった場合は空。<br /> Windowsの仕様上、利用者が選んだ元の画像ファイルではなく、OSが作成したキャッシュ(TranscodedWallpaperやスポットライトのキャッシュ)のパスになることがある。<br /> ウインドウモードでは、コンテナの背景が「デスクトップ」ならOS側の壁紙、画像ならその画像のフルパス、白・灰・黒や画像なしの色指定なら空。
- **Reference3**: 直前の壁紙画像のフルパス。Reference0がinitの場合は空。
- **Reference4**: 表示スタイル。center / tile / stretch / fit / fill / span のいずれか。<br /> ウインドウモードでコンテナの背景が画像の場合は stretch-x / stretch-y もあり得る。白・灰・黒の場合は center。
- **Reference5**: デスクトップの背景色。壁紙の余白に出る色。R,G,B の半角カンマ区切り。<br /> ウインドウモードでは、コンテナの背景が画像ならその地色(色の指定があればその色、無ければ画像から求めた色)、白・灰・黒ならその色。
- **Reference6～**: モニタごとの壁紙情報が以下のフォーマットでモニタの数だけ後ろに続く。\[`\1`\]はバイト値1。<br /> モニタ番号\[`\1`\]壁紙画像のフルパス\[`\1`\]表示スタイル<br /> モニタ番号は[OnDisplayChangeEx](OnDisplayChangeEx.md)のReference1～の並び順と対応する(Reference1がモニタ番号0)。<br /> 表示スタイルはOSがモニタごとに保持していないため、現状はすべて同じ値(Reference4と同一)になる。<br /> モニタごとの壁紙を扱えない環境(Windows 7以前)ではReference6以降は付かない。<br /> ウインドウモードでは、コンテナの背景の種類によらず、コンテナを1枚の画面とした1件(モニタ番号0)だけが付く。

### 説明

OS側でデスクトップの壁紙が変更された際に発生。*\[起動時NOTIFY/他GET\]*<br />
利用者が個人用設定などで壁紙を変えた場合のほか、スライドショーやWindowsスポットライトによる自動的な差し替え、テーマの切り替えでも発生する。<br />
スライドショーとスポットライトは最短1分間隔で自動的に切り替わるため、この2つがきっかけの場合は起動後であってもNOTIFY(喋れない)で通知される。<br />
画像ファイルのDnDによって壁紙を変更した際の[OnWallpaperChange](../file-drop/OnWallpaperChange.md)とは別のイベントで、SSP自身が壁紙を変更した場合(Reference1がself)には両方が発生する。両方に反応する場合は二重にならないよう注意。<br />
[ウインドウモード](OnWindowModeChange.md)では、ゴーストにとっての壁紙はコンテナの背景になる。OS側で壁紙が変更されて発生するのはコンテナの背景が「デスクトップ」の場合だけで、白・灰・黒・画像の場合は発生しない。代わりに、コンテナの背景が切り替わった時(コンテナのメニュー、[`\![set,wallpaper]`](../../sakura-script/event/bang-set-wallpaper.md)、[`\![restore,wallpaper]`](../../sakura-script/event/bang-restore-wallpaper.md))と、ウインドウモードの切り替えによってゴーストから見える背景が変わった時に発生する。同じ背景を選び直しただけでは発生しない。<br />
perghost(ゴースト1体につき1枚のコンテナ)の場合は、自分が載っているコンテナの背景が変わった時だけ発生する。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event/file-drop/OnWallpaperChange.md](list/shiori-event/file-drop/OnWallpaperChange.md)
- [list/shiori-event/os-state/OnWindowModeChange.md](list/shiori-event/os-state/OnWindowModeChange.md)
- [list/sakura-script/event/bang-set-wallpaper.md](list/sakura-script/event/bang-set-wallpaper.md)
- [list/sakura-script/event/bang-restore-wallpaper.md](list/sakura-script/event/bang-restore-wallpaper.md)
- [list/shiori-event/os-state/OnDisplayChangeEx.md](list/shiori-event/os-state/OnDisplayChangeEx.md)

- 目次: list/shiori-event/os-state/index.md

---

## OnWindowModeChange

<!-- source: list/shiori-event/os-state/OnWindowModeChange.md -->
**カテゴリ:** OS状態イベント

**分類:** SHIORI Event

**対応:** SSP 2.8.93

### 書式

`OnWindowModeChange`

### 引数・Reference

- **Reference0**: init (起動時通知) か update (起動後の切り替え)
- **Reference1**: 現在のモード。<br /> normal：通常モード(ゴーストをデスクトップ上に表示する)<br /> shared：ウインドウモード。全ゴーストで1枚のコンテナを共有する<br /> perghost：ウインドウモード。ゴースト1体につき1枚のコンテナを使う
- **Reference2**: 直前のモード。値の種類はReference1と同じ。Reference0がinitの場合は空。

### 説明

SSPのウインドウモードが切り替えられた際に発生。*\[起動時NOTIFY/他GET\]*<br />
ウインドウモードは、ゴーストをデスクトップ上ではなくSSPが用意したウインドウ(コンテナ)の中に表示するモード。コンテナの内側がゴーストにとっての画面になる。<br />
切り替えによってゴーストにとっての画面の大きさが変わるため、このイベントの後に[OnDisplayChange](OnDisplayChange.md)も発生する。<br />
現在のモードは[baseware.windowmode](../../propertysystem/property-system/baseware.windowmode.md)でも取得できる。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event/os-state/OnDisplayChange.md](list/shiori-event/os-state/OnDisplayChange.md)
- [list/propertysystem/property-system/baseware.windowmode.md](list/propertysystem/property-system/baseware.windowmode.md)

- 目次: list/shiori-event/os-state/index.md

---

## OnOSUpdateInfo

<!-- source: list/shiori-event/os-state/OnOSUpdateInfo.md -->
**カテゴリ:** OS状態イベント

**分類:** SHIORI Event

**対応:** SSP 2.5.02

### 書式

`OnOSUpdateInfo`

### 引数・Reference

- **Reference0**: 確認日時 年,月,日,時,分,秒 半角カンマ区切り ローカル時刻
- **Reference1**: 実行日時 年,月,日,時,分,秒 半角カンマ区切り ローカル時刻
- **Reference2～**: 以下のフォーマットで更新履歴情報が後ろに続く。\[`\1`\]はバイト値1。<br /> 状態\[`\1`\]エラーコード\[`\1`\]更新時刻\[`\1`\]更新内容(タイトル)<br /> 状態：not_started(未実行)・in_progress(更新中)・success(成功)・success_with_errors(一応成功したがエラーあり)・fail(失敗)・abort(中断)・unknown(不明)のいずれか<br /> エラーコード：更新時にエラーがあれば非0、なければ0。Windowsの場合は16進8桁。<br /> 更新時刻：年,月,日,時,分,秒 半角カンマ区切り ローカル時刻

### 説明

OSの更新確認日時・更新実行日時と、履歴情報の通知。<br />
起動直後にNOTIFY(喋れない)で通知され、更新が実行された時に少し遅れてGET(喋れる)で通知される。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/os-state/index.md

---

## OnRecycleBinEmpty

<!-- source: list/shiori-event/os-state/OnRecycleBinEmpty.md -->
**カテゴリ:** OS状態イベント

**分類:** SHIORI Event

**対応:** SSP 2.6.04/Ref4は2.6.35

### 書式

`OnRecycleBinEmpty`

### 引数・Reference

- **Reference0**: 現在ゴミ箱に入っているファイルの数(空にした直後なのでふつうは0)
- **Reference1**: 現在ゴミ箱に入っているファイルのサイズ(空にした直後なのでふつうは0) 単位バイト
- **Reference2**: 現在ゴミ箱に入っているファイルの数の直前との差(空にした直後なのでふつうは負の値)
- **Reference3**: 現在ゴミ箱に入っているファイルのサイズの直前との差(空にした直後なのでふつうは負の値) 単位バイト
- **Reference4**: 正常に空にできたら1、何かエラーが起きたら0(もとから空っぽでも0)
- **Reference5**: タグを実行したゴーストの本体側の名前(sakuraname)。

### 説明

[`\![execute,emptyrecyclebin]`](../../sakura-script/misc/bang-execute-emptyrecyclebin.md)でゴミ箱を空にした時に発生する。<br />
スクリプトを実行したゴーストだけでなく、起動中の全ゴーストにもOnRecycleBinEmptyFromOtherが通知される。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/sakura-script/misc/bang-execute-emptyrecyclebin.md](list/sakura-script/misc/bang-execute-emptyrecyclebin.md)

- 目次: list/shiori-event/os-state/index.md

---

## OnRecycleBinEmptyFromOther

<!-- source: list/shiori-event/os-state/OnRecycleBinEmptyFromOther.md -->
**カテゴリ:** OS状態イベント

**分類:** SHIORI Event

**対応:** SSP 2.6.35

### 書式

`OnRecycleBinEmptyFromOther`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

`\![execute,emptyrecyclebin]`でゴミ箱を空にする指示を出したゴースト以外に送られる。<br />
ReferenceはOnRecycleBinEmptyと同じ。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/os-state/index.md

---

## OnRecycleBinStatusUpdate

<!-- source: list/shiori-event/os-state/OnRecycleBinStatusUpdate.md -->
**カテゴリ:** OS状態イベント

**分類:** SHIORI Event

**対応:** SSP 2.6.04/Ref4は2.6.35

### 書式

`OnRecycleBinStatusUpdate`

### 引数・Reference

- **Reference0**: 現在ゴミ箱に入っているファイルの数
- **Reference1**: 現在ゴミ箱に入っているファイルのサイズ 単位バイト
- **Reference2**: 現在ゴミ箱に入っているファイルの数の直前との差
- **Reference3**: 現在ゴミ箱に入っているファイルのサイズの直前との差 単位バイト
- **Reference4**: 常に1 (OnRecycleBinEmptyとの互換用のダミー)
- **Reference5**: 常に空 (OnRecycleBinEmptyとの互換用のダミー)

### 説明

ゴミ箱にファイルが投げ込まれた時や、エクスプローラ上でゴミ箱を空にした時に発生し、起動中の全ゴーストに通知される。<br />
また、ゴースト起動時に*\[NOTIFY\]*で通知される。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/os-state/index.md

---

## OnSelectModeBegin

<!-- source: list/shiori-event/select-region-mode/OnSelectModeBegin.md -->
**カテゴリ:** 選択領域モードイベント

**分類:** SHIORI Event

**対応:** SSP

### 書式

`OnSelectModeBegin`

### 引数・Reference

- **Reference0**: 本体の場合は0、相方の場合は1。SSP/CROWでは2以降もある。
- **Reference1**: 選択モード。今のところ "rect" のみ。

### 説明

`\![enter,selectrect]`を実行後に矩形選択モードに入った際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/select-region-mode/index.md

---

## OnSelectModeCancel

<!-- source: list/shiori-event/select-region-mode/OnSelectModeCancel.md -->
**カテゴリ:** 選択領域モードイベント

**分類:** SHIORI Event

**対応:** SSP

### 書式

`OnSelectModeCancel`

### 引数・Reference

- **Reference0**: 本体の場合は0、相方の場合は1。SSP/CROWでは2以降もある。
- **Reference1**: 選択モード。今のところ "rect" のみ。

### 説明

`\![leave,selectrect]`を実行後に、選択していなかった場合や、空の選択領域になっていた場合に発生します。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/select-region-mode/index.md

---

## OnSelectModeComplete

<!-- source: list/shiori-event/select-region-mode/OnSelectModeComplete.md -->
**カテゴリ:** 選択領域モードイベント

**分類:** SHIORI Event

**対応:** SSP

### 書式

`OnSelectModeComplete`

### 引数・Reference

- **Reference0**: 本体の場合は0、相方の場合は1。SSP/CROWでは2以降もある。
- **Reference1**: 選択モード。今のところ "rect" のみ。
- **Reference2**: 選択結果（長方形枠）。カンマ区切りで、左,上,右,下の座標。

### 説明

`\![leave,selectrect]`を実行後に矩形選択モードが解除された際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/select-region-mode/index.md

---

## OnSelectModeMouseDown

<!-- source: list/shiori-event/select-region-mode/OnSelectModeMouseDown.md -->
**カテゴリ:** 選択領域モードイベント

**分類:** SHIORI Event

**対応:** SSP

### 書式

`OnSelectModeMouseDown`

### 引数・Reference

- **Reference0**: 本体の場合は0、相方の場合は1。SSP/CROWでは2以降もある。
- **Reference1**: 選択モード。今のところ "rect" のみ。
- **Reference2**: マウスの位置。カンマ区切りで、X(横),Y(縦)座標。

### 説明

矩形選択モード中にマウスボタンが押された際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/select-region-mode/index.md

---

## OnSelectModeMouseUp

<!-- source: list/shiori-event/select-region-mode/OnSelectModeMouseUp.md -->
**カテゴリ:** 選択領域モードイベント

**分類:** SHIORI Event

**対応:** SSP

### 書式

`OnSelectModeMouseUp`

### 引数・Reference

- **Reference0**: 本体の場合は0、相方の場合は1。SSP/CROWでは2以降もある。
- **Reference1**: 選択モード。今のところ "rect" のみ。
- **Reference2**: マウスの位置。カンマ区切りで、X(横),Y(縦)座標。

### 説明

矩形選択モード中にマウスボタンが離された際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/select-region-mode/index.md

---

## OnSpeechSynthesisStatus

<!-- source: list/shiori-event/speech/OnSpeechSynthesisStatus.md -->
**カテゴリ:** 音声認識・合成イベント

**分類:** SHIORI Event

**対応:** SSP 2.4.01

### 書式

`OnSpeechSynthesisStatus`

### 引数・Reference

- **Reference0**: 0/1 (無効/有効)

### 説明

起動時と音声合成機能がON/OFFされた時に発生。*\[NOTIFY/他GET\]*

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/speech/index.md

---

## OnVoiceRecognitionStatus

<!-- source: list/shiori-event/speech/OnVoiceRecognitionStatus.md -->
**カテゴリ:** 音声認識・合成イベント

**分類:** SHIORI Event

**対応:** SSP 2.4.01

### 書式

`OnVoiceRecognitionStatus`

### 引数・Reference

- **Reference0**: 0/1 (無効/有効)

### 説明

起動時と音声認識機能がON/OFFされた時に発生。*\[NOTIFY/他GET\]*

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/speech/index.md

---

## OnVoiceRecognitionWord

<!-- source: list/shiori-event/speech/OnVoiceRecognitionWord.md -->
**カテゴリ:** 音声認識・合成イベント

**分類:** SHIORI Event

**対応:** SSP 2.4

### 書式

`OnVoiceRecognitionWord`

### 引数・Reference

- **Reference0**: 本体の場合は0、相方の場合は1。SSP/CROWでは2以降もある。
- **Reference1**: 認識した単語。最初の名前呼びかけの時はキャラ名そのものになり、その際はメニューを表示するのが望ましい。

### 説明

音声認識で単語が認識された際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/speech/index.md

---

## 音声認識・合成機能について

<!-- source: list/shiori-event/speech/about_voicetag.md -->
**分類:** SHIORI Event

### 書式

`音声認識・合成機能について`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

音声認識・合成機能については、 `\__v`タグ などSakuraScriptの仕様も参照すること。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/speech/index.md

---

## OnKeyPress

<!-- source: list/shiori-event/other/OnKeyPress.md -->
**カテゴリ:** その他イベント

**分類:** SHIORI Event

**対応:** Materia / SSP / CROW / Ninix

### 書式

`OnKeyPress`

### 引数・Reference

- **Reference0**: 入力されたキー。(キートップに書かれた文字。[キー名一覧](caption_keyname.md)の名前で、名前の無いキーは仮想キーコードの数値)
- **Reference1**: 入力されたキー。(Win32仮想キーコード)
- **Reference2**: ※SSPのみ　キーの押しっぱなしカウント。
- **Reference3**: ※SSPのみ　キーイベントが来たキャラクターウインドウID。
- **Reference4**: ※SSPのみ　修飾キーがカンマ区切りで列挙される。例："ctrl,alt"

### 説明

本体がアクティブな状態でキーが入力された際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event/other/caption_keyname.md](list/shiori-event/other/caption_keyname.md)

- 目次: list/shiori-event/other/index.md

---

## OnRecommendsiteChoice

<!-- source: list/shiori-event/other/OnRecommendsiteChoice.md -->
**カテゴリ:** その他イベント

**分類:** SHIORI Event

**対応:** Materia / SSP / CROW / Ninix

### 書式

`OnRecommendsiteChoice`

### 引数・Reference

- **Reference0**: 選択されたサイト名。
- **Reference1**: 選択されたサイトのURL。
- **Reference2**: ※SSPのみ　重ねた時に表示されるサムネイル画像のURL/パス
- **Reference3**: ※SSPのみ　recommendかportal
- **Reference4**: ※SSPのみ　0か1 (0=sakuraか1=keroか)
- **Reference5**: ※SSPのみ　数値 メニューの上から何番目か (0からはじまる点に注意)

### 説明

メニューからサイトのリンクが選択された際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/other/index.md

---

## OnTranslate

<!-- source: list/shiori-event/other/OnTranslate.md -->
**カテゴリ:** その他イベント

**分類:** SHIORI Event

**対応:** Materia / SSP / CROW / Ninix

### 書式

`OnTranslate`

### 引数・Reference

- **Reference0**: 元のスクリプト。
- **Reference1**: ※SSPのみ　コミュニケートの場合、communicate。<br /> SSTP SENDの場合、sstp-send。<br /> Owned SSTPの場合、owned。<br /> 非ローカルSSTPの場合、remote。<br /> トランスレートしない指定の場合、notranslate。<br /> プラグインからのスクリプトの場合、plugin-script<br /> プラグインからのイベント反応の場合、plugin-event<br /> 該当するものがカンマ区切りで返る。※該当がない場合欠番となる。
- **Reference2**: ※SSPのみ　このスクリプトが発生したイベントID 。イベントが原因ではない場合欠番。
- **Reference3**: ※SSPのみ　バイト値1区切りの上記イベントのReference 。イベントが原因ではない場合欠番。

### 説明

SHIORIがMAKOTOのトランスレート機能を兼任するためのイベント。<br />
主に、GETコマンドのSHIORI Eventに対してベースウェアへスクリプトが返却された場合に、それに応じて発行される。<br />
OnTranslateの元となったSHIORI Eventに対して、SHIORI内部での操作を経てベースウェアへ返却されたスクリプトが、ベースウェアによる環境変数の展開などの後に再びSHIORIに送られる。SHIORIはこのスクリプトに対して再度何らかの処理を行ってベースウェアに最終的なスクリプトとして返却できる。<br />
なおOnTranslate自身では再度発生しない。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/other/index.md

---

## OnAITalk

<!-- source: list/shiori-event/other/OnAITalk.md -->
**カテゴリ:** その他イベント

**分類:** SHIORI Event

**対応:** SSP

### 書式

`OnAITalk`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

[`\a`タグ実行](../../sakura-script/event/a.md)などにより、ランダムトーク発話を求められた際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/sakura-script/event/a.md](list/sakura-script/event/a.md)

- 目次: list/shiori-event/other/index.md

---

## OnOtherGhostTalk

<!-- source: list/shiori-event/other/OnOtherGhostTalk.md -->
**カテゴリ:** その他イベント

**分類:** SHIORI Event

**対応:** SSP / Ninix

### 書式

`OnOtherGhostTalk`

### 引数・Reference

- **Reference0**: ゴースト名。
- **Reference1**: ゴーストの本体側名。
- **Reference2**: トークを中断した場合、break。<br /> コミュニケートの場合、communicate。<br /> SSTP SENDの場合、sstp-send。<br /> Owned SSTPの場合、owned。<br /> 非ローカルSSTPの場合、remote。<br /> トランスレートしない指定の場合、notranslate<br /> プラグインからのスクリプトの場合、plugin-script<br /> プラグインからのイベント反応の場合、plugin-event<br /> 該当するものがカンマ区切りで返る。
- **Reference3**: 他ゴーストの話したイベントID。
- **Reference4**: 他ゴーストの話した内容のスクリプト。
- **Reference5**: バイト値1区切りの他ゴーストに渡されたReference。

### 説明

他のゴーストが話した際に発生。`\![set,otherghosttalk,true]`で有効に。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/other/index.md

---

## OnEmbryoExist

<!-- source: list/shiori-event/other/OnEmbryoExist.md -->
**カテゴリ:** その他イベント

**分類:** SHIORI Event

**対応:** SSP

### 書式

`OnEmbryoExist`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

SSP起動時、先にmateria.exeが起動されていた際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/other/index.md

---

## OnNekodorifExist

<!-- source: list/shiori-event/other/OnNekodorifExist.md -->
**カテゴリ:** その他イベント

**分類:** SHIORI Event

**対応:** SSP

### 書式

`OnNekodorifExist`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

SSP起動時、先に猫どりふが起動されていた際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/other/index.md

---

## OnSoundStop

<!-- source: list/shiori-event/other/OnSoundStop.md -->
**カテゴリ:** その他イベント

**分類:** SHIORI Event

**対応:** SSP

### 書式

`OnSoundStop`

### 引数・Reference

- **Reference0**: 再生ファイル名。
- **Reference1**: 終了理由 end＝再生終了 close＝再生ウインドウを閉じた \[SSP 2.6.65\]

### 説明

サウンドが終了した際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/other/index.md

---

## OnSoundLoop

<!-- source: list/shiori-event/other/OnSoundLoop.md -->
**カテゴリ:** その他イベント

**分類:** SHIORI Event

**対応:** SSP 2.7.93

### 書式

`OnSoundLoop`

### 引数・Reference

- **Reference0**: 再生ファイル名。

### 説明

サウンドがループ再生中に、最後まで再生して次のループに入ろうとする際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/other/index.md

---

## OnSoundSpectrum

<!-- source: list/shiori-event/other/OnSoundSpectrum.md -->
**カテゴリ:** その他イベント

**分類:** SHIORI Event

**対応:** SSP 2.9.18

### 書式

`OnSoundSpectrum`

### 引数・Reference

- **Reference0**: 再生ファイル名。
- **Reference1**: 帯域の数。--spectrum-bands=で指定した数(0・5・10・15・31のどれか、既定は10)。0は帯域なしで、Reference4・5は空になる。各帯域の周波数は[帯域数ごとの固定の表](../../sakura-script/sound/bang-sound-option.note-2.md)で決まっており、ファイルの形式にかかわらず同じ。
- **Reference2**: \[2.9.20\] 全体の音量レベル(0～100)を、チャンネルごとにバイト値1(`\1`)区切りで並べたもの。モノラルなら1個、ステレオなら左・右の2個で、それ以上のチャンネルがある音はその分だけチャンネルの順に並ぶ(最大8個。9チャンネル目以降は含まれない)。並んだ個数がそのまま音のチャンネル数になる。チャンネルの順は、WAVE形式の標準の並び(前方左・前方右・中央・低音・後方左・後方右・側方左・側方右)に従う。<br /> そのため、2チャンネル以上の音なら、先頭の2個(1つめと2つめ)が左右の音量にあたり、5.1chなどでもそこだけを見ればステレオとほぼ同じように扱える(モノラルは1個だけなので、その値が左右共通の音量になる)。<br /> 例：Reference2を`\1`で分けた配列は、ステレオなら\[左, 右\]の2個(例：\[60, 55\])、5.1chなら\[前方左, 前方右, 中央, 低音, 後方左, 後方右\]の6個(例：\[60, 55, 70, 30, 20, 25\])になる。どちらも先頭の2個が左右。<br /> 波形を取り出せずに通知する場合(--spectrum-bands=0のとき)は、チャンネル数が分かっていればその数、分からなければ1個の0になる。<br /> 2.9.19までは、全チャンネルをまとめた1個の値だった。
- **Reference3**: \[2.9.20\] 全体の音量レベル(Reference2)のピークホールド値(0～100)。Reference2と同じ並び・同じ個数。ホールド時間は--spectrum-hold=で指定する(既定は500ミリ秒)。
- **Reference4**: 帯域ごとの音量レベル(0～100)。低音の帯域から高音の帯域の順に、バイト値1(`\1`)区切りで並ぶ。個数はReference1と同じ(0なら空)。帯域は全チャンネルを平均した音から測る(チャンネルごとの帯域は通知しない)。
- **Reference5**: 帯域ごとのピークホールド値(0～100)。Reference4と同じ並び・同じ個数。ホールド時間はReference3と同じ。
- **Reference6**: \[2.9.19\] 再生位置(ミリ秒)。音量レベルを測った時点のメディア上の位置で、--seektime=と同じ尺度。動画なら動画の再生位置になり、ループ再生では繰り返しのたびに0へ戻る([OnSoundLoop](OnSoundLoop.md))。<br /> 再生・停止のときの全レベル0の通知では、最後に通知した位置になる。

### 説明

[--spectrum=](../../sakura-script/sound/bang-sound-option.note.md)を指定したサウンドの再生中に、一定間隔で発生。再生中の音のスペクトラム(チャンネルごとの全体の音量レベルと、低音から高音までの帯域ごとの音量レベル、およびそれぞれのピークホールド値)を通知する。スペクトラムアナライザなどの表示用。<br />
解析するのは再生中の波形で、[--volume=](../../sakura-script/sound/bang-sound-option.note.md)を掛けたあとの値になる(聞こえる音量に合わせる)。音量を絞れば値も小さくなり、0なら全てのレベルが0になる。--balance=は掛けない。\[2.9.29\] 2.9.28以前は、--volumeを掛ける前の波形を解析していたため、音量を絞っても値は小さくならなかった。<br />
\[2.9.29\] [--eq=](../../sakura-script/sound/bang-sound-option.note.md)でイコライザを指定している場合は、イコライザを掛けたあとの波形を解析する(帯域を上げ下げすると、その帯域の値もそのとおりに動く)。--eq-preamp=も同じ。<br />
一時停止中は発生しない。再生が停止・終了するとき、または--spectrum=0で通知を止めるときは、全てのレベルが0の通知を1回発生させる(停止・終了のときは、そのあとに[OnSoundStop](OnSoundStop.md)が発生する)。<br />
\[2.9.33\] [--spectrum-skipbusy=true](../../sakura-script/sound/bang-sound-option.note.md)を指定したサウンドでは、ゴーストのスクリプトが再生中、または再生待ちのあいだは発生しない(間引かれる。上の全てのレベルが0の通知は、間引かれずに発生する)。<br />
MIDI・CDトラック・xWMAのwavのように、再生中の波形を取り出せないサウンドでは発生しない(再生自体は通常どおり行われる)。ただし[--spectrum-bands=0](../../sakura-script/sound/bang-sound-option.note.md)のときは、波形を取り出せなくても発生する(Reference2・3は0になる)。<br />
ADPCM(MS-ADPCM・IMA-ADPCM)のwavは、通知を始めたときに解析用として別に波形を展開する。展開後が64MBを超える長いファイル(44.1kHzステレオで約6分以上)では発生しない(--spectrum-bands=0のときを除く)。<br />
\[2.9.19\] --spectrum-bands=0を指定すると、帯域ごとの解析を行わず、全体の音量レベルと再生位置(Reference6)だけを通知する。音量つきの経過時間通知として使える。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/sakura-script/sound/bang-sound-option.note.md](list/sakura-script/sound/bang-sound-option.note.md)
- [list/shiori-event/other/OnSoundStop.md](list/shiori-event/other/OnSoundStop.md)
- [list/sakura-script/sound/bang-sound-option.note-2.md](list/sakura-script/sound/bang-sound-option.note-2.md)
- [list/shiori-event/other/OnSoundLoop.md](list/shiori-event/other/OnSoundLoop.md)

- 目次: list/shiori-event/other/index.md

---

## OnSoundError

<!-- source: list/shiori-event/other/OnSoundError.md -->
**カテゴリ:** その他イベント

**分類:** SHIORI Event

**対応:** SSP

### 書式

`OnSoundError`

### 引数・Reference

- **Reference0**: エラーを起こした再生コマンド。現在のところplay固定。
- **Reference1**: サウンド再生エンジン内部のエラーコード(数値)。
- **Reference2**: 再生ファイル名。
- **Reference3**: サウンド再生エンジンから出力されたエラーメッセージ。

### 説明

サウンド処理に失敗した際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/other/index.md

---

## OnMusicPlayEx

<!-- source: list/shiori-event/other/OnMusicPlayEx.md -->
**カテゴリ:** その他イベント

**分類:** SHIORI Event

**対応:** SSP 2.7.55

### 書式

`OnMusicPlayEx`

### 引数・Reference

- **Reference0**: 曲タイトル
- **Reference1**: アーティスト名
- **Reference2以降**: 拡張情報名\[バイト値1\]拡張情報の内容 [OnMusicPlayExの拡張情報リスト](caption_musicplayex_codes.md)

### 説明

Windows標準のメディアプレイヤーアプリなど、対応した音楽再生ソフトで再生中の曲情報をゴーストに通知する。<br />
このイベントに反応しない場合はOnMusicPlayにフォールバックする。<br />
ブラウザでの動画・音楽再生は全部OnVideoPlayEx扱いになるので注意。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event/other/caption_musicplayex_codes.md](list/shiori-event/other/caption_musicplayex_codes.md)

- 目次: list/shiori-event/other/index.md

---

## OnVideoPlayEx

<!-- source: list/shiori-event/other/OnVideoPlayEx.md -->
**カテゴリ:** その他イベント

**分類:** SHIORI Event

**対応:** SSP 2.7.59

### 書式

`OnVideoPlayEx`

### 引数・Reference

- **Reference0～**: OnMusicPlayExと同じ

### 説明

Windows標準のメディアプレイヤーアプリなど、対応した音楽再生ソフトで再生中の動画情報をゴーストに通知する。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/other/index.md

---

## OnMusicPlay

<!-- source: list/shiori-event/other/OnMusicPlay.md -->
**カテゴリ:** その他イベント

**分類:** SHIORI Event

**対応:** SSP 2.7.55

### 書式

`OnMusicPlay`

### 引数・Reference

- **Reference0**: 曲タイトル
- **Reference1**: アーティスト名

### 説明

Windows標準のメディアプレイヤーアプリなど、対応した音楽再生ソフトで再生中の曲情報をゴーストに通知する。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/other/index.md

---

## OnMusicPlayExの拡張情報リスト

<!-- source: list/shiori-event/other/caption_musicplayex_codes.md -->
**分類:** SHIORI Event

### 書式

`OnMusicPlayExの拡張情報リスト`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

- **album**: アルバム名 iSing4U/SSP2.5.75
- **albumartist**: アルバム制作者名 SSP2.5.75
- **subtitle**: サブタイトル SSP2.5.75
- **source**: 再生アプリ情報 SSP2.5.75
- **duration**: 曲の長さ(秒) iSing4U/SSP2.5.75
- **genre**: ジャンル iSing4U/SSP2.5.75
- **artwork**: アルバムアートワークの画像ファイルパス SSP 2.5.75
- **rating**: レート（マイレート） iSing4U
- **playcount**: 再生回数 iSing4U
- **composer**: 作曲者名 iSing4U
- **uniqueid**: 曲のユニークID iSing4U
- **playlist**: プレイリスト情報 iSing4U

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/other/index.md

---

## OnTextDrop

<!-- source: list/shiori-event/other/OnTextDrop.md -->
**カテゴリ:** その他イベント

**分類:** SHIORI Event

**対応:** SSP

### 書式

`OnTextDrop`

### 引数・Reference

- **Reference0**: テキスト内容。(改行はバイト値1)
- **Reference1**: DnDされたキャラクターのID。

### 説明

テキストデータがDnDされた際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/other/index.md

---

## OnShellScaling

<!-- source: list/shiori-event/other/OnShellScaling.md -->
**カテゴリ:** その他イベント

**分類:** SHIORI Event

**対応:** SSP

### 書式

`OnShellScaling`

### 引数・Reference

- **Reference0**: 横方向の変更された後の倍率。（パーセント）
- **Reference1**: 横方向の変更される前の倍率。（パーセント）
- **Reference2**: 縦方向の変更された後の倍率。（パーセント）
- **Reference3**: 縦方向の変更される前の倍率。（パーセント）

### 説明

シェル倍率が変更された際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/other/index.md

---

## OnBalloonScaling

<!-- source: list/shiori-event/other/OnBalloonScaling.md -->
**カテゴリ:** その他イベント

**分類:** SHIORI Event

**対応:** SSP 2.5

### 書式

`OnBalloonScaling`

### 引数・Reference

- **Reference0**: 横方向の変更された後の倍率。（パーセント）
- **Reference1**: 横方向の変更される前の倍率。（パーセント）
- **Reference2**: 縦方向の変更された後の倍率。（パーセント）
- **Reference3**: 縦方向の変更される前の倍率。（パーセント）

### 説明

バルーン倍率が変更された際に発生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/other/index.md

---

## OnLanguageChange

<!-- source: list/shiori-event/other/OnLanguageChange.md -->
**カテゴリ:** その他イベント

**分類:** SHIORI Event

**対応:** SSP 2.5

### 書式

`OnLanguageChange`

### 引数・Reference

- **Reference0**: 言語名(name)
- **Reference1**: 言語ID(langid)
- **Reference2**: 言語設定ファイル群を格納したフォルダのフルパス
- **Reference3**: ヘルプが記載されているURL

### 説明

言語設定が変更された際と、起動直後に通知される。<br />
起動直後に通知される場合は必ずNOTIFYとなり、イベントに応答してしゃべることはできない。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/other/index.md

---

## OnResetWindowPos

<!-- source: list/shiori-event/other/OnResetWindowPos.md -->
**カテゴリ:** その他イベント

**分類:** SHIORI Event

**対応:** SSP 2.7 RC1

### 書式

`OnResetWindowPos`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

シェル位置初期化メニューが選ばれた際に通知される。<br />
反応しない場合はデフォルトのシェル位置初期化処理 ( `\![execute,resetwindowpos]` ) が行われる。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/other/index.md

---

## OnExtractArchiveComplete

<!-- source: list/shiori-event/other/OnExtractArchiveComplete.md -->
**カテゴリ:** その他イベント

**分類:** SHIORI Event

**対応:** SSP 2.7.23

### 書式

`OnExtractArchiveComplete`

### 引数・Reference

- **Reference0**: Sakura Scriptの--eventオプションで指定されたイベント識別子。
- **Reference1**: 解凍されたファイル数。
- **Reference2**: 圧縮サイズ（バイト）。
- **Reference3**: 非圧縮サイズ（バイト）。

### 説明

アーカイブの解凍が正常に完了した際に発生する。

[`\![execute,extractarchive]`](../../sakura-script/misc/bang-execute-extractarchive.md)にて--eventオプションで指定した識別子がOnではじまる場合、その識別子のイベントが発生する。それ以外の場合は本イベントが発生する。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/sakura-script/misc/bang-execute-extractarchive.md](list/sakura-script/misc/bang-execute-extractarchive.md)

- 目次: list/shiori-event/other/index.md

---

## OnExtractArchiveFailure

<!-- source: list/shiori-event/other/OnExtractArchiveFailure.md -->
**カテゴリ:** その他イベント

**分類:** SHIORI Event

**対応:** SSP 2.7.23

### 書式

`OnExtractArchiveFailure`

### 引数・Reference

- **Reference0**: Sakura Scriptの--eventオプションで指定されたイベント識別子。
- **Reference1**: エラー内容。[※エラーコード一覧](caption_archive_error_codes.md)を参照。

### 説明

アーカイブの解凍が失敗した際に発生する。

[`\![execute,extractarchive]`](../../sakura-script/misc/bang-execute-extractarchive.md)にて--eventオプションで指定した識別子がOnではじまる場合、その識別子に「Failure」を付加したイベントが発生する。それ以外の場合は本イベントが発生する。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/sakura-script/misc/bang-execute-extractarchive.md](list/sakura-script/misc/bang-execute-extractarchive.md)
- [list/shiori-event/other/caption_archive_error_codes.md](list/shiori-event/other/caption_archive_error_codes.md)

- 目次: list/shiori-event/other/index.md

---

## OnCompressArchiveComplete

<!-- source: list/shiori-event/other/OnCompressArchiveComplete.md -->
**カテゴリ:** その他イベント

**分類:** SHIORI Event

**対応:** SSP 2.7.23

### 書式

`OnCompressArchiveComplete`

### 引数・Reference

- **Reference0**: Sakura Scriptの--eventオプションで指定されたイベント識別子。
- **Reference1**: 圧縮されたファイル数。
- **Reference2**: 圧縮サイズ（バイト）。
- **Reference3**: 非圧縮サイズ（バイト）。

### 説明

アーカイブの圧縮が正常に完了した際に発生する。

[`\![execute,compressarchive]`](../../sakura-script/misc/bang-execute-compressarchive.md)にて--eventオプションで指定した識別子がOnではじまる場合、その識別子のイベントが発生する。それ以外の場合は本イベントが発生する。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/sakura-script/misc/bang-execute-compressarchive.md](list/sakura-script/misc/bang-execute-compressarchive.md)

- 目次: list/shiori-event/other/index.md

---

## OnCompressArchiveFailure

<!-- source: list/shiori-event/other/OnCompressArchiveFailure.md -->
**カテゴリ:** その他イベント

**分類:** SHIORI Event

**対応:** SSP 2.7.23

### 書式

`OnCompressArchiveFailure`

### 引数・Reference

- **Reference0**: Sakura Scriptの--eventオプションで指定されたイベント識別子。
- **Reference1**: エラー内容。[※エラーコード一覧](caption_archive_error_codes.md)を参照。

### 説明

アーカイブの圧縮が失敗した際に発生する。

[`\![execute,compressarchive]`](../../sakura-script/misc/bang-execute-compressarchive.md)にて--eventオプションで指定した識別子がOnではじまる場合、その識別子に「Failure」を付加したイベントが発生する。それ以外の場合は本イベントが発生する。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/sakura-script/misc/bang-execute-compressarchive.md](list/sakura-script/misc/bang-execute-compressarchive.md)
- [list/shiori-event/other/caption_archive_error_codes.md](list/shiori-event/other/caption_archive_error_codes.md)

- 目次: list/shiori-event/other/index.md

---

## OnInternalSaoriComplete

<!-- source: list/shiori-event/other/OnInternalSaoriComplete.md -->
**カテゴリ:** その他イベント

**分類:** SHIORI Event

**対応:** SSP 2.9.13

### 書式

`OnInternalSaoriComplete`

### 引数・Reference

- **Reference0**: --async=で指定した識別子。
- **Reference1**: 結果。(同期の呼び出しの Result)
- **Reference2**: モジュール名。(internal_crypto など)
- **Reference3**: 関数名。(Digest など)
- **Reference4以降**: 複数の値を返す関数の値。(同期の呼び出しの Value0 以降)

### 説明

[SAORI over DirectSSTP](../../../spec/saori-ex/index.md)で内蔵モジュールを`--async=識別子`付きで呼び出したとき、処理が成功すると送られる。識別子がOnで始まる場合は、このイベントの代わりに識別子と同じ名前のイベントが送られる。<br />
詳しくは[非同期の呼び出し](../../../spec/saori-ex/async.md)を参照。

### 使用例

原稿に記述例はありません。

### 関連項目

- [spec/saori-ex/async.md](spec/saori-ex/async.md)

- 目次: list/shiori-event/other/index.md

---

## OnInternalSaoriFailure

<!-- source: list/shiori-event/other/OnInternalSaoriFailure.md -->
**カテゴリ:** その他イベント

**分類:** SHIORI Event

**対応:** SSP 2.9.13

### 書式

`OnInternalSaoriFailure`

### 引数・Reference

- **Reference0**: --async=で指定した識別子。
- **Reference1**: 失敗理由。(同期の呼び出しの ErrorDescription と同じ。invalid encoding など)
- **Reference2**: モジュール名。
- **Reference3**: 関数名。

### 説明

[SAORI over DirectSSTP](../../../spec/saori-ex/index.md)で内蔵モジュールを`--async=識別子`付きで呼び出したとき、処理が失敗すると送られる。識別子がOnで始まる場合は、このイベントの代わりに「識別子＋Failure」という名前のイベントが送られる。<br />
詳しくは[非同期の呼び出し](../../../spec/saori-ex/async.md)を参照。

### 使用例

原稿に記述例はありません。

### 関連項目

- [spec/saori-ex/async.md](spec/saori-ex/async.md)

- 目次: list/shiori-event/other/index.md

---

## property.get

<!-- source: list/shiori-event/other/property.get.md -->
**カテゴリ:** その他イベント

**分類:** SHIORI Event

**対応:** SSP 2.7.85

### 書式

`property.get`

### 引数・Reference

- **Reference0**: 拡張プロパティの名前。

### 説明

[activeghostlist(ゴースト名/パス/ID).ext](../../propertysystem/property-system/activeghostlist-.ext.md)による拡張プロパティ取得時に発生。<br />
取得できたプロパティの値を返す。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/propertysystem/property-system/activeghostlist-.ext.md](list/propertysystem/property-system/activeghostlist-.ext.md)

- 目次: list/shiori-event/other/index.md

---

## property.set

<!-- source: list/shiori-event/other/property.set.md -->
**カテゴリ:** その他イベント

**分類:** SHIORI Event

**対応:** SSP 2.7.85

### 書式

`property.set`

### 引数・Reference

- **Reference0**: 拡張プロパティの名前。
- **Reference1**: 設定すべき値。

### 説明

[activeghostlist(ゴースト名/パス/ID).ext](../../propertysystem/property-system/activeghostlist-.ext.md)による拡張プロパティ設定時に発生。<br />
成功時204、失敗時適切なステータスコードを返す。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/propertysystem/property-system/activeghostlist-.ext.md](list/propertysystem/property-system/activeghostlist-.ext.md)

- 目次: list/shiori-event/other/index.md

---

## アーカイブ操作エラーコード

<!-- source: list/shiori-event/other/caption_archive_error_codes.md -->
**分類:** SHIORI Event

### 書式

`アーカイブ操作エラーコード`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

- **none**: エラーなし（正常）
- **invalid parameter**: 無効なパラメータ
- **file not found**: ファイルが見つからない
- **directory not found**: ディレクトリが見つからない
- **create directory failed**: ディレクトリの作成に失敗
- **open failed**: ファイルを開くのに失敗
- **getfileinfo failed**: ファイル情報の取得に失敗
- **goto failed**: ファイル位置の移動に失敗
- **corrupted**: アーカイブが破損している
- **crc**: CRCエラー（データの整合性エラー）
- **stream**: ストリームエラー
- **unknown method**: 不明な圧縮方式
- **password required**: パスワードが必要
- **password mismatch**: パスワードが一致しない
- **close failed**: ファイルのクローズに失敗

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/other/index.md

---

## キー名一覧

<!-- source: list/shiori-event/other/caption_keyname.md -->
**分類:** SHIORI Event

### 書式

`キー名一覧`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

キーを名前で指定する場面（[`\![gamepad,keyassign]`](../../sakura-script/gamepad/bang-gamepad-keyassign.md) のキー名、SSPの設定のスピードアップキーなど）と、[OnKeyPress](OnKeyPress.md) のReference0に入る名前は、同じ表を使う。<br />
名前の大文字小文字は区別しない（Reference0には、ここに書いた小文字で届く）。表に名前の無いキーは、Reference0にも名前が入らず、Reference1と同じ仮想キーコードの数値が入る。<br />
仮想キーコードはWindowsのVK_*の値（10進）。名前の代わりに仮想キーコードを指定できる場面では、`vk:` に続けて書く（例: `vk:96`）。<br />
記号の名前は**日本語配列のキーボードのキートップ**に書かれた文字。他の配列では、同じ文字のキーの位置が違うことがある（その場合は仮想キーコードで指定する）。<br />
\[2.9.45\] 名前の表は、`\![gamepad,keyassign]` のキー名にも使う（`vk:` による指定も同じ版から）。

## 文字・数字・記号

- **a～z**: 英字キー（仮想キーコード 65～90）。Reference0は小文字。
- **0～9**: 数字行のキー（48～57）と、テンキーの数字（96～105）。2つのキーが同じ名前になる。
- **`-`**: 数字行の右にある `-`（189）と、テンキーの `-`（109）。同じ名前になる。
- **`.`**: 英字の下の段にある `.`（190）と、テンキーの `.`（110）。同じ名前になる。
- **`/`**: 英字の下の段にある `/`（191）と、テンキーの `/`（111）。同じ名前になる。
- **`*`**: テンキーの `*`（106）。
- **`+`**: テンキーの `+`（107）。
- **`=`**: テンキーの `=`（146。NEC PC-9800シリーズ配列のテンキー）。
- **`:`**: `:` のキー（186）。
- **`;`**: `;` のキー（187）。
- **`,`**: `,` のキー（188）。
- **`@`**: `@` のキー（192）。
- **`[`**: `[` のキー（219）。
- **`\`**: `\` のキー（220。日本語配列の `¥` と同じキー）。
- **`]`**: `]` のキー（221）。
- **`^`**: `^` のキー（222）。

## 操作キー

- **back**: Backspace（8）
- **tab**: Tab（9）
- **clear**: Clear（12）
- **return**: Enter（13）
- **shift**: Shift（16）。左右の区別なし。
- **control**: Ctrl（17）。左右の区別なし。
- **alt**: Alt（18）。左右の区別なし。
- **pause**: Pause（19）
- **capslock**: Caps Lock（20）
- **kana**: かな（21）
- **kanji**: 半角/全角（25）
- **escape**: Esc（27）
- **space**: スペース（32）
- **pageup**: Page Up（33）
- **pagedown**: Page Down（34）
- **end**: End（35）
- **home**: Home（36）
- **left**: ←（37）
- **up**: ↑（38）
- **right**: →（39）
- **down**: ↓（40）
- **printscreen**: Print Screen（44）
- **insert**: Insert（45）
- **delete**: Delete（46）
- **help**: Help（47）
- **numlock**: Num Lock（144）
- **scrolllock**: Scroll Lock（145）

## ファンクションキー

- **f1～f24**: F1～F24（112～135）

## 左右を区別する名前

次の名前は、左右のキーを区別して指定するときに使う。`OnKeyPress` のReference0には入らない（`OnKeyPress` は左右の区別なしの `shift` `control` `alt` で届く）。Windows NT系のOSでだけ使える。

- **shift-left**: 左Shift（160）
- **shift-right**: 右Shift（161）
- **control-left**: 左Ctrl（162）
- **control-right**: 右Ctrl（163）
- **alt-left**: 左Alt（164）
- **alt-right**: 右Alt（165）

## 名前の無いキー

次のようなキーは表に名前が無い。Reference0には仮想キーコードの数値が入る。

- Windowsキー（91・92）、アプリケーションキー（メニューキー。93）
- 変換（28）・無変換（29）、日本語配列の `\`（`_`）のキー（226）
- IMEの処理中を示す仮想キーコード（229）

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/sakura-script/gamepad/bang-gamepad-keyassign.md](list/sakura-script/gamepad/bang-gamepad-keyassign.md)
- [list/shiori-event/other/OnKeyPress.md](list/shiori-event/other/OnKeyPress.md)

- 目次: list/shiori-event/other/index.md

---

## basewareversion

<!-- source: list/shiori-event/notify/basewareversion.md -->
**カテゴリ:** Notifyイベント

**分類:** SHIORI Event

**対応:** SSP / CROW / Ninix

### 書式

`basewareversion`

### 引数・Reference

- **Reference0**: バージョン番号。
- **Reference1**: 本体の識別。
- **Reference2**: ※SSPのみ　バージョン情報の詳細な数値。

### 説明

ベースウェアの情報を通知。*\[NOTIFY\]*

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/notify/index.md

---

## hwnd

<!-- source: list/shiori-event/notify/hwnd.md -->
**カテゴリ:** Notifyイベント

**分類:** SHIORI Event

**対応:** Materia / SSP

### 書式

`hwnd`

### 引数・Reference

- **Reference0**: ゴーストのhwnd。バイト値１区切りで各スコープ。
- **Reference1**: バルーンのhwnd。バイト値１区切りで各スコープ。

### 説明

hwndを通知。*\[NOTIFY\]*

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/notify/index.md

---

## uniqueid

<!-- source: list/shiori-event/notify/uniqueid.md -->
**カテゴリ:** Notifyイベント

**分類:** SHIORI Event

**対応:** Materia / SSP

### 書式

`uniqueid`

### 引数・Reference

- **Reference0**: ゴーストのユニークID。特殊なSSTPを送信する際に使用する。

### 説明

unique IDを通知。*\[NOTIFY\]*

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/notify/index.md

---

## capability

<!-- source: list/shiori-event/notify/capability.md -->
**カテゴリ:** Notifyイベント

**分類:** SHIORI Event

**対応:** SSP

### 書式

`capability`

### 引数・Reference

- **Reference\**: *: 実装レベルに応じて下記がReferenceに1つずつ送られる。<br /> ヘッダ名を小文字に直したものが通知される点に注意。例：SecurityLevel→securitylevel<br /> [SHIORI/3.0仕様書](../../../spec/shiori3/index.md)も参照。

### 説明

SHIORI拡張実装状態を通知。*\[NOTIFY\]*


  - **request.(ヘッダ名小文字)**: SHIORIリクエストの対応状況。例：request.status
  - **response.(ヘッダ名小文字)**: SHIORIレスポンスの対応状況。例：response.marker

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/notify/index.md

---

## ownerghostname

<!-- source: list/shiori-event/notify/ownerghostname.md -->
**カテゴリ:** Notifyイベント

**分類:** SHIORI Event

**対応:** Materia / SSP / CROW

### 書式

`ownerghostname`

### 引数・Reference

- **Reference0**: 現在のゴースト名。

### 説明

現在のゴースト名を通知。*\[NOTIFY\]*

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/notify/index.md

---

## otherghostname

<!-- source: list/shiori-event/notify/otherghostname.md -->
**カテゴリ:** Notifyイベント

**分類:** SHIORI Event

**対応:** Materia / SSP / CROW

### 書式

`otherghostname`

### 引数・Reference

- **Reference\**: *: バイト値1区切りにされた、他に起動しているゴーストの本体側名、本体側サーフェス番号、相方側サーフェス番号。

### 説明

他に起動しているゴーストの本体側名を通知。*\[NOTIFY\]*

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/notify/index.md

---

## installedsakuraname

<!-- source: list/shiori-event/notify/installedsakuraname.md -->
**カテゴリ:** Notifyイベント

**分類:** SHIORI Event

**対応:** SSP 2.6.47

### 書式

`installedsakuraname`

### 引数・Reference

- **Reference\**: *: インストールされているゴーストのsakura.name。

### 説明

インストールされているゴーストのsakura.nameを通知。*\[NOTIFY\]*<br />
必ずinstalledghostnameの前に通知される。<br />
また、同じゴーストを示す、installedsakuraname/installedkeroname/installedghostnameのReferenceの番号は一致することが保証される。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/notify/index.md

---

## installedkeroname

<!-- source: list/shiori-event/notify/installedkeroname.md -->
**カテゴリ:** Notifyイベント

**分類:** SHIORI Event

**対応:** SSP 2.6.47

### 書式

`installedkeroname`

### 引数・Reference

- **Reference\**: *: インストールされているゴーストのkero.name。

### 説明

インストールされているゴーストのkero.nameを通知。*\[NOTIFY\]*<br />
必ずinstalledghostnameの前に通知される。<br />
また、同じゴーストを示す、installedsakuraname/installedkeroname/installedghostnameのReferenceの番号は一致することが保証される。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/notify/index.md

---

## installedghostname

<!-- source: list/shiori-event/notify/installedghostname.md -->
**カテゴリ:** Notifyイベント

**分類:** SHIORI Event

**対応:** Materia / SSP / CROW / Ninix

### 書式

`installedghostname`

### 引数・Reference

- **Reference\**: *: インストールされているゴースト名。

### 説明

インストールされているゴーストを通知。*\[NOTIFY\]*

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/notify/index.md

---

## installedshellname

<!-- source: list/shiori-event/notify/installedshellname.md -->
**カテゴリ:** Notifyイベント

**分類:** SHIORI Event

**対応:** SSP / CROW / Ninix

### 書式

`installedshellname`

### 引数・Reference

- **Reference\**: *: インストールされているシェル名。

### 説明

インストールされているシェルを通知。*\[NOTIFY\]*

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/notify/index.md

---

## installedballoonname

<!-- source: list/shiori-event/notify/installedballoonname.md -->
**カテゴリ:** Notifyイベント

**分類:** SHIORI Event

**対応:** SSP / CROW / Ninix

### 書式

`installedballoonname`

### 引数・Reference

- **Reference\**: *: インストールされているバルーン名。

### 説明

インストールされているバルーンを通知。*\[NOTIFY\]*

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/notify/index.md

---

## installedheadlinename

<!-- source: list/shiori-event/notify/installedheadlinename.md -->
**カテゴリ:** Notifyイベント

**分類:** SHIORI Event

**対応:** SSP

### 書式

`installedheadlinename`

### 引数・Reference

- **Reference\**: *: インストールされているRSS/ヘッドライン名。

### 説明

インストールされているRSS/ヘッドラインを通知。*\[NOTIFY\]*

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/notify/index.md

---

## installedcalendarskinname

<!-- source: list/shiori-event/notify/installedcalendarskinname.md -->
**カテゴリ:** Notifyイベント

**分類:** SHIORI Event

**対応:** SSP 2.8.93

### 書式

`installedcalendarskinname`

### 引数・Reference

- **Reference\**: *: インストールされているカレンダースキン名。

### 説明

インストールされているカレンダースキンを通知。*\[NOTIFY\]*

[`\![change,calendarskin,カレンダースキン名]`](../../sakura-script/event/bang-change-calendarskin.md)で利用できる。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/sakura-script/event/bang-change-calendarskin.md](list/sakura-script/event/bang-change-calendarskin.md)

- 目次: list/shiori-event/notify/index.md

---

## installedcalendarpluginname

<!-- source: list/shiori-event/notify/installedcalendarpluginname.md -->
**カテゴリ:** Notifyイベント

**分類:** SHIORI Event

**対応:** SSP 2.8.93

### 書式

`installedcalendarpluginname`

### 引数・Reference

- **Reference\**: *: インストールされているカレンダープラグイン名。

### 説明

インストールされているカレンダープラグイン(スケジュールセンサ)を通知。*\[NOTIFY\]*

[`\![execute,calendarplugin,カレンダープラグイン名]`](../../sakura-script/event/bang-execute-calendarplugin.md)で利用できる。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/sakura-script/event/bang-execute-calendarplugin.md](list/sakura-script/event/bang-execute-calendarplugin.md)

- 目次: list/shiori-event/notify/index.md

---

## installedplugin

<!-- source: list/shiori-event/notify/installedplugin.md -->
**カテゴリ:** Notifyイベント

**分類:** SHIORI Event

**対応:** SSP

### 書式

`installedplugin`

### 引数・Reference

- **Reference\**: *: バイト値1区切りで、インストールされているプラグイン名,プラグインID

### 説明

インストールされているプラグインを通知。*\[NOTIFY\]*

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/notify/index.md

---

## configuredbiffname

<!-- source: list/shiori-event/notify/configuredbiffname.md -->
**カテゴリ:** Notifyイベント

**分類:** SHIORI Event

**対応:** SSP 2.5

### 書式

`configuredbiffname`

### 引数・Reference

- **Reference\**: *: メールアカウント名

### 説明

設定済みメールチェックアカウントのリストを通知する。[`\![biff,アカウント名]`](../../sakura-script/event/bang-biff.md)で利用できる。*\[NOTIFY\]*

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/sakura-script/event/bang-biff.md](list/sakura-script/event/bang-biff.md)

- 目次: list/shiori-event/notify/index.md

---

## ghostpathlist

<!-- source: list/shiori-event/notify/ghostpathlist.md -->
**カテゴリ:** Notifyイベント

**分類:** SHIORI Event

**対応:** SSP

### 書式

`ghostpathlist`

### 引数・Reference

- **Reference\**: *: ゴースト格納フォルダの絶対パス

### 説明

ゴースト格納フォルダ（SSPの本体設定-\>フォルダ　のゴーストの設定）のパスを通知。*\[NOTIFY\]*

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/notify/index.md

---

## balloonpathlist

<!-- source: list/shiori-event/notify/balloonpathlist.md -->
**カテゴリ:** Notifyイベント

**分類:** SHIORI Event

**対応:** SSP

### 書式

`balloonpathlist`

### 引数・Reference

- **Reference\**: *: バルーン格納フォルダの絶対パス

### 説明

バルーン格納フォルダ（SSPの本体設定-\>フォルダ　のバルーンの設定）のパスを通知。*\[NOTIFY\]*

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/notify/index.md

---

## headlinepathlist

<!-- source: list/shiori-event/notify/headlinepathlist.md -->
**カテゴリ:** Notifyイベント

**分類:** SHIORI Event

**対応:** SSP

### 書式

`headlinepathlist`

### 引数・Reference

- **Reference\**: *: ヘッドライン格納フォルダの絶対パス

### 説明

ヘッドライン格納フォルダ（SSPの本体設定-\>フォルダ　のヘッドラインの設定）のパスを通知。*\[NOTIFY\]*

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/notify/index.md

---

## pluginpathlist

<!-- source: list/shiori-event/notify/pluginpathlist.md -->
**カテゴリ:** Notifyイベント

**分類:** SHIORI Event

**対応:** SSP

### 書式

`pluginpathlist`

### 引数・Reference

- **Reference\**: *: プラグイン格納フォルダの絶対パス

### 説明

プラグイン格納フォルダ（SSPの本体設定-\>フォルダ　のプラグインの設定）のパスを通知。*\[NOTIFY\]*

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/notify/index.md

---

## calendarskinpathlist

<!-- source: list/shiori-event/notify/calendarskinpathlist.md -->
**カテゴリ:** Notifyイベント

**分類:** SHIORI Event

**対応:** SSP

### 書式

`calendarskinpathlist`

### 引数・Reference

- **Reference\**: *: カレンダースキン格納フォルダの絶対パス

### 説明

カレンダースキン格納フォルダのパスを通知。*\[NOTIFY\]*

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/notify/index.md

---

## calendarpluginpathlist

<!-- source: list/shiori-event/notify/calendarpluginpathlist.md -->
**カテゴリ:** Notifyイベント

**分類:** SHIORI Event

**対応:** SSP

### 書式

`calendarpluginpathlist`

### 引数・Reference

- **Reference\**: *: カレンダーのスケジュールセンサ格納フォルダの絶対パス

### 説明

カレンダーのスケジュールセンサ格納フォルダのパスを通知。*\[NOTIFY\]*

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/notify/index.md

---

## rateofusegraph

<!-- source: list/shiori-event/notify/rateofusegraph.md -->
**カテゴリ:** Notifyイベント

**分類:** SHIORI Event

**対応:** SSP

### 書式

`rateofusegraph`

### 引数・Reference

- **Reference\**: *: バイト値1区切りにされた以下の情報。 - **1番目**: ゴースト名。 - **2番目**: sakura名。 - **3番目**: kero名。 - **4番目**: 起動回数。 - **5番目**: 起動時間。(分) - **6番目**: 起動時間割合。(％) - **7番目**: 状態。<br /> boot(起動中)<br /> install(インストールされている)<br /> vanish(アンインストールした情報が残ってる)<br /> のいずれか。 - **8番目**: 起動回数。(週報、今日から7日前までの集計) \[以下SSP 2.8.54～\] - **9番目**: 起動時間。(週報、分) - **10番目**: 起動時間割合。(週報、％) - **11番目**: 起動回数。(月報、今日から30日前までの集計) - **12番目**: 起動時間。(月報、分) - **13番目**: 起動時間割合。(月報、％)

### 説明

使ってるぞグラフの情報を通知。*\[NOTIFY\]*

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/notify/index.md

---

## enable_log

<!-- source: list/shiori-event/notify/enable_log.md -->
**カテゴリ:** Notifyイベント

**分類:** SHIORI Event

**対応:** SSP

### 書式

`enable_log`

### 引数・Reference

- **Reference0**: ONなら1、OFFなら0

### 説明

開発用パレットの「SHIORI内部ログ機能有効」のON/OFF。*\[NOTIFY\]*<br />
[SHIORI Resource : log_path](../../shiori-resource/shiori/log_path.md) も参照。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-resource/shiori/log_path.md](list/shiori-resource/shiori/log_path.md)

- 目次: list/shiori-event/notify/index.md

---

## enable_debug

<!-- source: list/shiori-event/notify/enable_debug.md -->
**カテゴリ:** Notifyイベント

**分類:** SHIORI Event

**対応:** SSP

### 書式

`enable_debug`

### 引数・Reference

- **Reference0**: ONなら1、OFFなら0

### 説明

開発用パレットの「SHIORIデバッグモード有効」のON/OFF。*\[NOTIFY\]*

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/notify/index.md

---

## OnNotifySelfInfo

<!-- source: list/shiori-event/notify/OnNotifySelfInfo.md -->
**カテゴリ:** Notifyイベント

**分類:** SHIORI Event

**対応:** SSP / CROW

### 書式

`OnNotifySelfInfo`

### 引数・Reference

- **Reference0**: ゴースト名。
- **Reference1**: 本体側の名前。
- **Reference2**: 相方側の名前。
- **Reference3**: 現在のシェル名。
- **Reference4**: 現在のシェルへの絶対パス。
- **Reference5**: 現在のバルーン名。
- **Reference6**: 現在のバルーンへの絶対パス。

### 説明

ゴースト自身の情報を通知。*\[NOTIFY\]*

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/notify/index.md

---

## OnNotifyBalloonInfo

<!-- source: list/shiori-event/notify/OnNotifyBalloonInfo.md -->
**カテゴリ:** Notifyイベント

**分類:** SHIORI Event

**対応:** SSP

### 書式

`OnNotifyBalloonInfo`

### 引数・Reference

- **Reference0**: 選択しているバルーンの名前
- **Reference1**: 選択しているバルーンのフルパス
- **Reference2**: サーフェス番号リスト \[キャラID＋コロン＋カンマ区切り＋スペース\] 例：0:0,1,2,3 1:0,1

### 説明

現在使用中のバルーン情報を通知。*\[NOTIFY\]*

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/notify/index.md

---

## OnNotifyShellInfo

<!-- source: list/shiori-event/notify/OnNotifyShellInfo.md -->
**カテゴリ:** Notifyイベント

**分類:** SHIORI Event

**対応:** SSP

### 書式

`OnNotifyShellInfo`

### 引数・Reference

- **Reference0**: 選択しているシェルの名前
- **Reference1**: 選択しているシェルのフルパス
- **Reference2**: サーフェス番号リスト \[カンマ区切り\] 例：0,1,2,3,4,5,6,7,8,10,11

### 説明

現在使用中のシェル情報を通知。*\[NOTIFY\]*

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/notify/index.md

---

## OnNotifyDressupInfo

<!-- source: list/shiori-event/notify/OnNotifyDressupInfo.md -->
**カテゴリ:** Notifyイベント

**分類:** SHIORI Event

**対応:** SSP

### 書式

`OnNotifyDressupInfo`

### 引数・Reference

- **Reference\**: *: バイト値1区切りにされた以下の情報：\[キャラクターID、カテゴリー名、パーツ名、オプション、有効1/無効0、サムネイルパス\]<br /> オプションはカンマ区切りでいくつも追加されている場合もある。<br /> 着せ替え定義の数だけ繰り返される。<br /> ゴースト側で前回の通知からの有効/無効の差分を処理すると、何が変わったかを把握できる。

### 説明

着せ替えの情報を通知。<br />
起動時のみ*\[NOTIFY\]*で、メニューから切替などユーザーによる操作なら*\[GET\]*で送られる。<br />
このイベントの前に発生する[OnDressupChanged](../boot-close-change/OnDressupChanged.md)も参照すること。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event/boot-close-change/OnDressupChanged.md](list/shiori-event/boot-close-change/OnDressupChanged.md)

- 目次: list/shiori-event/notify/index.md

---

## OnNotifyUserInfo

<!-- source: list/shiori-event/notify/OnNotifyUserInfo.md -->
**カテゴリ:** Notifyイベント

**分類:** SHIORI Event

**対応:** SSP

### 書式

`OnNotifyUserInfo`

### 引数・Reference

- **Reference0**: 呼び方。
- **Reference1**: フルネーム。
- **Reference2**: 誕生日。(2003,5,5のようにカンマ区切りで)
- **Reference3**: 性別。male(男),female(女),undef(未定義)のいずれか。

### 説明

ユーザーの入力情報を通知。起動時＋情報が更新された際に通知。*\[NOTIFY\]*

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/notify/index.md

---

## OnNotifyHolidayInfo

<!-- source: list/shiori-event/notify/OnNotifyHolidayInfo.md -->
**カテゴリ:** Notifyイベント

**分類:** SHIORI Event

**対応:** SSP 2.9.11

### 書式

`OnNotifyHolidayInfo`

### 引数・Reference

- **Reference0**: 祝日名。(元日、Christmas Day など。振替休日は「振替休日」や「Christmas Day (substitute day)」のようになる)
- **Reference1**: 日付。(2026,01,01のようにカンマ区切りで)
- **Reference2**: 読み込んだ祝日表の国コード(ISO 3166。holidays-GB.txtならGB)。国別でない既定の表(holidays.txt)なら空。

### 説明

今日の祝日名を通知。起動時、[OnNotifyUserInfo](OnNotifyUserInfo.md)の直後に送られる。*\[NOTIFY\]*<br />
SSPの言語フォルダにある祝日表(holidays.txt、地域設定の国別の表があればholidays-XX.txt)から今日の祝日名が取れたときだけ送られ、祝日でない日や、名前の載っていない祝日表では送られない。<br />
「今日」はSSPの「現在時刻の仮想的変更」(タイムマシン)の影響を受ける。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event/notify/OnNotifyUserInfo.md](list/shiori-event/notify/OnNotifyUserInfo.md)

- 目次: list/shiori-event/notify/index.md

---

## OnNotifyOSInfo

<!-- source: list/shiori-event/notify/OnNotifyOSInfo.md -->
**カテゴリ:** Notifyイベント

**分類:** SHIORI Event

**対応:** SSP

### 書式

`OnNotifyOSInfo`

### 引数・Reference

- **Reference0**: OSのシステム,バージョン,表示用の名前 \[カンマ区切り\]
- **Reference1**: CPUタイプ,クロックMHz,追加情報 \[カンマ区切り\]
- **Reference2**: 物理,仮想メモリ(KB) \[カンマ区切り\]
- **Reference3**: システム起動からの経過分。

### 説明

OS情報を通知。*\[NOTIFY\]*

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/notify/index.md

---

## OnNotifyFontInfo

<!-- source: list/shiori-event/notify/OnNotifyFontInfo.md -->
**カテゴリ:** Notifyイベント

**分類:** SHIORI Event

**対応:** SSP

### 書式

`OnNotifyFontInfo`

### 引数・Reference

- **Reference\**: *: フォント名。

### 説明

システムにインストールされているフォントを通知。*\[NOTIFY\]*

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/notify/index.md

---

## OnNotifyInternationalInfo

<!-- source: list/shiori-event/notify/OnNotifyInternationalInfo.md -->
**カテゴリ:** Notifyイベント

**分類:** SHIORI Event

**対応:** SSP

### 書式

`OnNotifyInternationalInfo`

### 引数・Reference

- **Reference0**: UTCからの時刻のずれ。単位は分。負の値＝早い　正の値＝遅い<br /> たとえば、日本標準時の場合、9時間早いので、-540になる。
- **Reference1**: 夏時間が有効か否か。有効=1 無効=0
- **Reference2**: [ISO3166準拠の2文字国名](https://ja.wikipedia.org/wiki/ISO_3166-1)。
- **Reference3**: [ISO639準拠の2文字言語](https://ja.wikipedia.org/wiki/ISO_639-1%E3%82%B3%E3%83%BC%E3%83%89%E4%B8%80%E8%A6%A7)名。

### 説明

タイムゾーン、ロケール(言語)名など、国際化関連の情報を通知する。*\[NOTIFY\]*

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-event/notify/index.md

---

## パッドインデックスについて

<!-- source: list/shiori-event/gamepad/caption_gamepad_padindex.md -->
**分類:** SHIORI Event

### 書式

`パッドインデックスについて`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

全イベントのReference0にはパッドインデックスが渡される。<br />
ゲームパッド1台のみを想定する場合、Reference0は無視して構わない（通常は0である）。<br />
\[2.9.45\] [キーアサイン](../../sakura-script/gamepad/notes_gamepad_keyassign.md)を使うゴーストには、実機のゲームパッド（0～3）のほかに、キーボードによる仮想ゲームパッド（**4**）のイベントが届く。実機とキーボードを区別するときは、Reference0か、各イベントの末尾のReference（実機は `xinput`、仮想は `keyboard`）を見る。5～7は将来のために予約されている。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/sakura-script/gamepad/notes_gamepad_keyassign.md](list/sakura-script/gamepad/notes_gamepad_keyassign.md)

- 目次: list/shiori-event/gamepad/index.md

---

