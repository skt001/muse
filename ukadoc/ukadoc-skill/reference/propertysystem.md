# プロパティシステム

出典: UKADOC project「UKADOC」 https://ukatech.shillest.net/ukadoc-spec/ (各ページの Markdown 原稿)。ライセンスは CC BY 4.0 https://creativecommons.org/licenses/by/4.0/deed.ja です。原著作者は UKADOC project です。

原稿範囲: `list/propertysystem/`（201 項目）。項目は原稿の目次順です。各項目の末尾に原稿パスを示すコメントがあります。

## プロパティシステム

<!-- source: list/propertysystem/property-system/introduction_propertysystem.md -->
**分類:** プロパティシステム

### 書式

`プロパティシステム`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

## 概要

プロパティシステムはベースウェアが起動中に保持している各種パラメータに、ゴースト側からアクセスして読み書きする仕組みである。

- [参考:CROW テスト項目資料](http://crow.aqrs.jp/devtest.html)

### 使用例

プロパティシステムを利用するには、環境変数と通常のタグの二つの方法がある。<br />
SAKURA Scriptおよび環境変数のプロパティシステムの項もそれぞれ参照のこと。

- **[%property\[プロパティ名\]](../../sakura-script/environment-variable/pct-property.md)**: 環境変数としてプロパティを参照し、値を埋め込む。<br />
  単に値をそのまま表示したい場合に用いる。<br />
  以下はベースウェアの名前とバージョンをその場に埋め込む（表示する）。

  ```
  %property[baseware.name] ver,%property[baseware.version]
  ```

- **[`\![get,property,イベント名,プロパティ名]`](../../sakura-script/property-system-operation/bang-get-property.md)**: さくらスクリプトのタグによって任意名のSHIORI Eventを発生させ、そのReferenceを通じてプロパティを取得する。<br />
  プロパティをもとにSHIORI側でアクションを起こしたい場合に用いる。<br />
  以下はID「OnGetSakuraName」というSHIORI Eventを発生させ、そのreference0としてゴースト「Emily/Phase4.5」の相方側名（Teddy）を通知させる。

  ```
  \![get,property,OnGetSakuraName,ghostlist(Emily/Phase4.5).keroname]
  ```

- **[`\![set,property,プロパティ名,値]`](../../sakura-script/property-system-operation/bang-set-property.md)**: さくらスクリプトのタグによってプロパティを書き替える。<br />
  全てのプロパティに対して書き込みが許されているわけではないが、このページの項目で*\[SET有効\]*とあるものはこのようにして操作可能。<br />
  以下はシェル「ULTIMATE FORM」を、オーナードローメニューのシェル切り替えメニューから隠す例。

  ```
  \![set,property,currentghost.shelllist(ULTIMATE FORM).menu,hidden]
  ```

### 関連項目

- [list/sakura-script/environment-variable/pct-property.md](list/sakura-script/environment-variable/pct-property.md)
- [list/sakura-script/property-system-operation/bang-get-property.md](list/sakura-script/property-system-operation/bang-get-property.md)
- [list/sakura-script/property-system-operation/bang-set-property.md](list/sakura-script/property-system-operation/bang-set-property.md)

- 目次: list/propertysystem/property-system/index.md

---

## system.year

<!-- source: list/propertysystem/property-system/system.year.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP / CROW

### 書式

`system.year`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

現在年。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/index.md

---

## system.month

<!-- source: list/propertysystem/property-system/system.month.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP / CROW

### 書式

`system.month`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

現在月。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/index.md

---

## system.day

<!-- source: list/propertysystem/property-system/system.day.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP / CROW

### 書式

`system.day`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

現在日。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/index.md

---

## system.hour

<!-- source: list/propertysystem/property-system/system.hour.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP / CROW

### 書式

`system.hour`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

現在時。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/index.md

---

## system.minute

<!-- source: list/propertysystem/property-system/system.minute.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP / CROW

### 書式

`system.minute`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

現在分。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/index.md

---

## system.second

<!-- source: list/propertysystem/property-system/system.second.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP / CROW

### 書式

`system.second`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

現在秒。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/index.md

---

## system.millisecond

<!-- source: list/propertysystem/property-system/system.millisecond.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP

### 書式

`system.millisecond`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

現在ミリ秒。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/index.md

---

## system.dayofweek

<!-- source: list/propertysystem/property-system/system.dayofweek.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP

### 書式

`system.dayofweek`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

現在曜日。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/index.md

---

## system.cursor.pos

<!-- source: list/propertysystem/property-system/system.cursor.pos.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP 2.5.43

### 書式

`system.cursor.pos`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

現在のマウスカーソルの位置を直接取得する。カンマ区切りで X,Y。単位ピクセル。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/index.md

---

## system.os.(キー)

<!-- source: list/propertysystem/property-system/system.os.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP 2.6.26/27

### 書式

`system.os.(キー)`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

起動中のOSの情報。(キー)に入る文字列は以下の通り。

- **type**: OSの種類。Windows,MacOS,Darwin,Linux,Android,FreeBSD,ReactOSなど。Web上ランタイムなら"Web"。(歴史的経緯で値はTitleCase)
- **arch**: OSのアーキテクチャ。x86,x64,arm,arm64,ia64,risc-v,ppc,mips,loongarchなど。確定できない・アーキテクチャ非依存なら"unknown"
- **name**: OSの名前。例：Windows 11 22H2
- **version**: OSのカーネルバージョン。例：10.0。OSの呼称と食い違う場合がある点に注意。例：Windows 10も11も10.0になる。
- **build**: OSのビルド番号。例：22621
- **parenttype**: 何らかの互換OS/互換レイヤーで動作している場合はその種類。無い場合は空文字列。今のところ Wine か ReactOS 。
- **parentname**: 互換OS/互換レイヤーのホスト側（親側）OSの名前。無い場合は空文字列。例：Linux 5.19.0-23-generic
- **locale**: OSのUIロケール名。言語コードと国・地域コードを「-」で連結したもの。例：ja-JP （SSP 2.8.17 以降）
- **locale.language**: OSのUI言語コード(ISO 639)。例：ja （SSP 2.8.17 以降）
- **locale.country**: OSのUI国・地域コード(ISO 3166)。例：JP （SSP 2.8.17 以降）
- **timezone.offset**: 現在のタイムゾーンのUTCからのオフセット（分単位）。UTCに対して進んでいる地域では負の値になる。例：日本標準時なら-540 （SSP 2.8.17 以降）
- **dst**: 現在、夏時間（サマータイム）が適用されている場合は1、それ以外は0。SSPの「現在時刻の仮想的変更」（タイムマシン）でずらしている場合は、ずらした先の日時で夏時間かどうかを返す。 （SSP 2.8.17 以降）
- **uptime**: OS起動からの経過時間（秒）。 （SSP 2.8.17 以降）
- **unixtime**: 現在時刻のUNIX時間（1970-01-01 00:00:00 UTCからの経過秒数）。SSPの「現在時刻の仮想的変更」（タイムマシン）でずらしている場合は、ずらした後の時刻を返す。 （SSP 2.8.17 以降）
- **timeshift**: SSPの「現在時刻の仮想的変更」（タイムマシン）による、現在時刻のずれ（秒）。符号つきの整数で、未来へずらしていれば正、過去へなら負、ずらしていなければ0。 （SSP 2.9.39 以降）
- **idletime**: 最後のユーザー入力（キーボード・マウス操作）からの経過時間（秒）。 （SSP 2.8.17 以降）

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/index.md

---

## system.cpu.(キー)

<!-- source: list/propertysystem/property-system/system.cpu.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP 2.6.26

### 書式

`system.cpu.(キー)`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

起動中の環境のCPUの情報。(キー)に入る文字列は以下の通り。

- **load**: 負荷率（単位％、整数、適宜分単位程度で移動平均を計算して均されているもの）
- **num**: OSが認識している全コア数
- **vendor**: ベンダー名。例：GenuineIntel
- **name**: 名前。例：11th Gen Intel(R) Core(TM) i5-1135G7 @ 2.40GHz
- **clock**: クロック周波数
- **features**: 解釈可能な拡張命令のリスト(半角空白区切り)。例：MMX SSE SSE2 SSE3

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/index.md

---

## system.memory.(キー)

<!-- source: list/propertysystem/property-system/system.memory.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP 2.6.26

### 書式

`system.memory.(キー)`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

起動中の環境の物理メモリの情報。(キー)に入る文字列は以下の通り。

- **load**: 使用率（単位％、整数、適宜分単位程度で移動平均を計算して均されているもの）
- **phyt**: 全物理メモリ量(MB)
- **phya**: 空き物理メモリ量(MB)

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/index.md

---

## system.monitor.count

<!-- source: list/propertysystem/property-system/system.monitor.count.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP 2.8.16

### 書式

`system.monitor.count`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

接続されているモニターの数。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/index.md

---

## system.monitor.index(ID).work

<!-- source: list/propertysystem/property-system/system.monitor.index-ID-.work.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP 2.8.16

### 書式

`system.monitor.index(ID).work`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

IDのモニターの作業領域(左,上,右,下)。タスクバー等のシステム予約領域を除いたウインドウを配置できる領域。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/index.md

---

## system.monitor.index(ID).rect

<!-- source: list/propertysystem/property-system/system.monitor.index-ID-.rect.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP 2.8.16

### 書式

`system.monitor.index(ID).rect`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

IDのモニターの矩形座標(左,上,右,下)。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/index.md

---

## system.monitor.index(ID).bpp

<!-- source: list/propertysystem/property-system/system.monitor.index-ID-.bpp.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP 2.8.16

### 書式

`system.monitor.index(ID).bpp`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

IDのモニターの色深度(bits per pixel)。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/index.md

---

## system.monitor.index(ID).dpi

<!-- source: list/propertysystem/property-system/system.monitor.index-ID-.dpi.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP 2.8.16

### 書式

`system.monitor.index(ID).dpi`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

IDのモニターのDPI。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/index.md

---

## system.monitor.index(ID).primary

<!-- source: list/propertysystem/property-system/system.monitor.index-ID-.primary.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP 2.8.16

### 書式

`system.monitor.index(ID).primary`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

IDのモニターがプライマリモニターかどうか。プライマリの場合は1、それ以外は0。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/index.md

---

## system.power.(キー)

<!-- source: list/propertysystem/property-system/system.power.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP 2.8.17

### 書式

`system.power.(キー)`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

電源・バッテリーの状態。(キー)に入る文字列は以下の通り。情報が取得できない環境（デスクトップPC等でバッテリーが存在しない場合を含む）では、各値は下記の「取得不能時」の値になる。

- **source**: 現在の電源供給元。battery（バッテリー駆動）、ac（AC電源/コンセント接続）、ups（UPS経由）のいずれか。取得不能時はunknown。
- **battery.percent**: バッテリー残量（％、整数）。取得不能時・残量不明時は-1。
- **battery.lifetime**: バッテリーのみで動作可能な残り時間（秒）。取得不能時・残り時間不明時は-1。
- **battery.flag**: バッテリーの状態フラグ。該当する状態をカンマ区切りで列挙する。取り得る値は high（残量十分）、low（残量低下）、critical（残量危機的）、charging（充電中）、no_battery（バッテリーなし）、power_saving（バッテリー節約機能が有効、Windows 10以降のみ）。取得不能時は空文字列。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/index.md

---

## system.disk.count

<!-- source: list/propertysystem/property-system/system.disk.count.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP 2.8.17

### 書式

`system.disk.count`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

OSが認識しているドライブ（論理ドライブ）の数。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/index.md

---

## system.network.(キー)

<!-- source: list/propertysystem/property-system/system.network.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP 2.8.17

### 書式

`system.network.(キー)`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

ネットワーク接続の状態。(キー)に入る文字列は以下の通り。

- **status**: ネットワーク接続状態。online（接続あり）またはoffline（接続なし）。
- **ipaddress**: ローカルIPアドレス。
- **type**: 接続の種類。bluetooth、cellular、ethernet、none、wifi、wimax、other、unknown のいずれか。
- **cost**: 接続のコスト区分。unknown（不明）、unrestricted（無制限）、fixed（定額）、variable（従量制）のいずれか。
- **downlink**: 下り方向の最大リンク速度（Mbps）。
- **downlink.estimate**: 下り方向の推定リンク速度（Mbps）。実測に基づき算出される、より控えめな見積もり値。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/index.md

---

## system.theme.app.mode

<!-- source: list/propertysystem/property-system/system.theme.app.mode.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP 2.8.17

### 書式

`system.theme.app.mode`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

SSPのアプリUIのテーマモード。dark（ダークテーマ）またはlight（ライトテーマ）。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/index.md

---

## system.theme.os.mode

<!-- source: list/propertysystem/property-system/system.theme.os.mode.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP 2.8.17

### 書式

`system.theme.os.mode`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

OSのテーマモード。dark（ダークテーマ）またはlight（ライトテーマ）。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/index.md

---

## system.dnd.mode

<!-- source: list/propertysystem/property-system/system.dnd.mode.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP 2.8.17

### 書式

`system.dnd.mode`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

システムのDo Not Disturb（邪魔しない）モードの状態。quiet（有効）またはnormal（無効）。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/index.md

---

## baseware.version

<!-- source: list/propertysystem/property-system/baseware.version.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP / CROW

### 書式

`baseware.version`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

ベースウェアのバージョン情報。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/index.md

---

## baseware.name

<!-- source: list/propertysystem/property-system/baseware.name.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP / CROW

### 書式

`baseware.name`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

ベースウェア名。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/index.md

---

## baseware.windowmode

<!-- source: list/propertysystem/property-system/baseware.windowmode.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP 2.8.93

### 書式

`baseware.windowmode`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

SSPのウインドウモードの状態。normal（通常モード）、shared（ウインドウモード・全ゴーストで1枚のコンテナを共有）、perghost（ウインドウモード・ゴースト1体につき1枚のコンテナ）のいずれか。<br />
切り替えられた際には[OnWindowModeChange](../../shiori-event/os-state/OnWindowModeChange.md)が発生する。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event/os-state/OnWindowModeChange.md](list/shiori-event/os-state/OnWindowModeChange.md)

- 目次: list/propertysystem/property-system/index.md

---

## ghostlist.count

<!-- source: list/propertysystem/property-system/ghostlist.count.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP / CROW

### 書式

`ghostlist.count`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

インストールされているゴーストの数。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/index.md

---

## ghostlist(ゴースト名/本体側名/パス).汎用プロパティ名

<!-- source: list/propertysystem/property-system/ghostlist.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP / CROW

### 書式

`ghostlist(ゴースト名/本体側名/パス).汎用プロパティ名`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

そのゴーストのゴースト名（name）、本体側名（sakuraname）、パスのいずれかから情報を取得。<br />
\[SSP 2.9.35\] ゴーストの[UUID](general-property/uuid.md)でも指定できる(`ghostlist(R5dVNluBvKjtQqjP0dAuoA==).name`)。ID・パス・名前のどれにも一致しなかったときに照合する。同じUUIDのゴーストが複数あれば、並びの先頭のものになる。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/propertysystem/property-system/general-property/uuid.md](list/propertysystem/property-system/general-property/uuid.md)

- 目次: list/propertysystem/property-system/index.md

---

## ghostlist(ゴースト名/本体側名/パス).icon

<!-- source: list/propertysystem/property-system/ghostlist-.icon.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP

### 書式

`ghostlist(ゴースト名/本体側名/パス).icon`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

そのゴーストのアイコンのパス。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/index.md

---

## ghostlist.index(ID).汎用プロパティ名

<!-- source: list/propertysystem/property-system/ghostlist.index-ID.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP / CROW

### 書式

`ghostlist.index(ID).汎用プロパティ名`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

リスト内のIDの位置のゴーストから情報を取得。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/index.md

---

## ghostlist.current.汎用プロパティ名

<!-- source: list/propertysystem/property-system/ghostlist.current.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP

### 書式

`ghostlist.current.汎用プロパティ名`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

リスト内の現在の位置のゴーストから情報を取得。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/index.md

---

## activeghostlist(ゴースト名/本体側名/パス).汎用プロパティ名

<!-- source: list/propertysystem/property-system/activeghostlist.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP

### 書式

`activeghostlist(ゴースト名/本体側名/パス).汎用プロパティ名`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

起動中ゴーストのゴースト名（name）、本体側名（sakuraname）、パスのいずれかから情報を取得。<br />
\[SSP 2.9.35\] ゴーストの[UUID](general-property/uuid.md)でも指定できる。ID・パス・名前のどれにも一致しなかったときに照合する。同じUUIDのゴーストが複数起動していれば、並びの先頭のものになる。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/propertysystem/property-system/general-property/uuid.md](list/propertysystem/property-system/general-property/uuid.md)

- 目次: list/propertysystem/property-system/index.md

---

## activeghostlist(ゴースト名/本体側名/パス).ext.拡張プロパティ名

<!-- source: list/propertysystem/property-system/activeghostlist-.ext.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP 2.7.85

### 書式

`activeghostlist(ゴースト名/本体側名/パス).ext.拡張プロパティ名`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

SHIORIイベント（[property.get](../../shiori-event/other/property.get.md)・[property.set](../../shiori-event/other/property.set.md)）を起こし、ゴースト内部の拡張プロパティを取得・設定する。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event/other/property.get.md](list/shiori-event/other/property.get.md)
- [list/shiori-event/other/property.set.md](list/shiori-event/other/property.set.md)

- 目次: list/propertysystem/property-system/index.md

---

## activeghostlist.index(ID).汎用プロパティ名

<!-- source: list/propertysystem/property-system/activeghostlist.index-ID.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP

### 書式

`activeghostlist.index(ID).汎用プロパティ名`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

起動中ゴーストのリスト内のID位置のゴーストから情報を取得。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/index.md

---

## activeghostlist.index(ID).ext.拡張プロパティ名

<!-- source: list/propertysystem/property-system/activeghostlist.index-ID-.ext.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP 2.7.85

### 書式

`activeghostlist.index(ID).ext.拡張プロパティ名`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

SHIORIイベント（[property.get](../../shiori-event/other/property.get.md)・[property.set](../../shiori-event/other/property.set.md)）を起こし、ゴースト内部の拡張プロパティを取得・設定する。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event/other/property.get.md](list/shiori-event/other/property.get.md)
- [list/shiori-event/other/property.set.md](list/shiori-event/other/property.set.md)

- 目次: list/propertysystem/property-system/index.md

---

## activeghostlist.current.汎用プロパティ名

<!-- source: list/propertysystem/property-system/activeghostlist.current.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP

### 書式

`activeghostlist.current.汎用プロパティ名`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

起動中ゴーストの現在のゴーストから情報を取得。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/index.md

---

## currentghost.汎用プロパティ名

<!-- source: list/propertysystem/property-system/currentghost.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP

### 書式

`currentghost.汎用プロパティ名`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

現在のゴーストから情報を取得。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/index.md

---

## currentghost.status

<!-- source: list/propertysystem/property-system/currentghost.status.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP

### 書式

`currentghost.status`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

現在のゴーストの状態（SHIORI Statusヘッダ）。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/index.md

---

## 補足

<!-- source: list/propertysystem/property-system/note-1.md -->
**分類:** プロパティシステム

### 書式

`補足`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

## ※SHIORI Statusヘッダ

複数がカンマ(,)区切りで返ったり、空が返る場合もある

- **talking**: 現在スクリプトを実行中（喋り中）。
- **passive**: passiveモード中（`\![enter,passivemode]`）。
- **induction**: inductionモード中（`\![enter,inductionmode]`）。
- **timecritical**: `\t`タグでロック中。
- **nouserbreak**: nouserbreakモード中（`\![enter,nouserbreak]`）。
- **online**: オンライン中（ヘッドラインデータ取得中や時刻あわせ中、自分自身のネットワーク更新中など）。
- **choosing**: `\q`、`\__q`タグによる選択肢表示中。
- **minimizing**: 最小化中（タスクトレイアイコン化中）。
- **opening(種類)**: 入力ウィンドウ展開中。<br />
  種類の部分にはcommunicate,input,teach,textarea,dialogのうち、開いている物がスラッシュ区切りで入る。<br />
  例：opening(input/dialog)<br />
  ※SSP 2.3.97よりスラッシュ。それ以前はカンマ区切り<br />
  ※textareaはSSP 2.9.10から
- **balloon(情報)**: バルーン表示中。<br />
  情報の部分には(キャラID)=(バルーンID)の形式で表示中のバルーンが列挙される。バルーンIDは左右の区別はない(常に偶数)。<br />
  例：balloon(0=2/1=0)<br />
  ※SSP 2.3.97よりスラッシュ。それ以前はカンマ区切り

※Statusヘッダは、SHIORI毎に以下のようにも取得出来ます。

- 華和梨……System.Request.Statusエントリ
- YAYA……status変数内
- 里々……情報取得変数（Status）

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/index.md

---

## currentghost.shelllist(シェル名/パス).汎用プロパティ名

<!-- source: list/propertysystem/property-system/currentghost.shelllist.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP / CROW

### 書式

`currentghost.shelllist(シェル名/パス).汎用プロパティ名`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

現在のゴーストのシェル名もしくはパスから情報を取得。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/index.md

---

## currentghost.shelllist.index(ID).汎用プロパティ名

<!-- source: list/propertysystem/property-system/currentghost.shelllist.index-ID.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP / CROW

### 書式

`currentghost.shelllist.index(ID).汎用プロパティ名`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

現在のゴーストのリスト内ID位置のシェルから情報を取得。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/index.md

---

## currentghost.shelllist.current.汎用プロパティ名

<!-- source: list/propertysystem/property-system/currentghost.shelllist.current.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP / CROW

### 書式

`currentghost.shelllist.current.汎用プロパティ名`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

現在のゴーストの現在のシェルから情報を取得。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/index.md

---

## currentghost.shelllist.count

<!-- source: list/propertysystem/property-system/currentghost.shelllist.count.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP / CROW

### 書式

`currentghost.shelllist.count`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

インストールされているシェルの数。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/index.md

---

## currentghost.scope.count

<!-- source: list/propertysystem/property-system/currentghost.scope.count.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP

### 書式

`currentghost.scope.count`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

現在有効な最大キャラ数。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/index.md

---

## currentghost.scope(ID).surface.num

<!-- source: list/propertysystem/property-system/currentghost.scope-ID-.surface.num.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP / CROW

### 書式

`currentghost.scope(ID).surface.num`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

現在のゴーストのスコープIDのサーフェスID。設定も可能で`\s[]`タグと同じ挙動になる。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/index.md

---

## currentghost.scope(ID).animation.num

<!-- source: list/propertysystem/property-system/currentghost.scope-ID-.animation.num.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP 2.8.28

### 書式

`currentghost.scope(ID).animation.num`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

現在のゴーストのスコープIDのアニメーションID。<br />
取得時：現在実行中のアニメーションIDのカンマ区切りのリスト。あくまでも取得した瞬間の実行状態であり、結果を受け取って処理した後でなおアニメーションが実行中であるかは保証されない。<br />
設定時：指定したアニメーションIDを追加で実行する。指定されていないIDのアニメーションが停止するわけではなくあくまで追加。カンマ区切りで複数一括設定でき、`\i[]`タグを複数連続指定した場合と同じ挙動になる。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/index.md

---

## currentghost.scope(ID).seriko.defaultsurface

<!-- source: list/propertysystem/property-system/currentghost.scope-ID-.seriko.defaultsurface.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP

### 書式

`currentghost.scope(ID).seriko.defaultsurface`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

現在のゴーストのデフォルトサーフェス。設定も可能。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/index.md

---

## currentghost.scope(ID).surface.x

<!-- source: list/propertysystem/property-system/currentghost.scope-ID-.surface.x.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** CROW

### 書式

`currentghost.scope(ID).surface.x`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

現在のゴーストのスコープIDのサーフェスのX座標。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/index.md

---

## currentghost.scope(ID).surface.y

<!-- source: list/propertysystem/property-system/currentghost.scope-ID-.surface.y.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** CROW

### 書式

`currentghost.scope(ID).surface.y`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

現在のゴーストのスコープIDのサーフェスY座標。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/index.md

---

## currentghost.scope(ID).x

<!-- source: list/propertysystem/property-system/currentghost.scope-ID-.x.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP

### 書式

`currentghost.scope(ID).x`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

現在のゴーストのスコープIDのサーフェスの基準点のスクリーンにおけるX座標。<br />
マルチモニタの場合、プライマリモニタ左上を原点とする仮想デスクトップ全体での位置。<br />
基準点は通常サーフェス中央下。GHOSTおよびSHELLのdescript.txtの、[sakura(kero、char\*).defaultx](../../../descript/shell/descript-txt/sakura.defaultx.md)で設定可能。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell/descript-txt/sakura.defaultx.md](descript/shell/descript-txt/sakura.defaultx.md)

- 目次: list/propertysystem/property-system/index.md

---

## currentghost.scope(ID).y

<!-- source: list/propertysystem/property-system/currentghost.scope-ID-.y.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP

### 書式

`currentghost.scope(ID).y`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

現在のゴーストのスコープIDのサーフェスの基準点のスクリーンにおけるY座標。<br />
マルチモニタの場合、プライマリモニタ左上を原点とする仮想デスクトップ全体での位置。<br />
基準点は通常サーフェス中央下。GHOSTおよびSHELLのdescript.txtの、[sakura(kero、char\*).defaulty](../../../descript/shell/descript-txt/sakura.defaulty.md)で設定可能。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell/descript-txt/sakura.defaulty.md](descript/shell/descript-txt/sakura.defaulty.md)

- 目次: list/propertysystem/property-system/index.md

---

## currentghost.scope(ID).rect

<!-- source: list/propertysystem/property-system/currentghost.scope-ID-.rect.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP

### 書式

`currentghost.scope(ID).rect`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

現在のゴーストのスコープIDのウインドウ矩形座標(左,上,右,下)。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/index.md

---

## currentghost.scope(ID).name

<!-- source: list/propertysystem/property-system/currentghost.scope-ID-.name.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP 2.6.67

### 書式

`currentghost.scope(ID).name`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

現在のゴーストのスコープIDの名前。<br />
0番はdescript.txtのsakura.nameと同じ、1番はkero.nameと同じ、以降2番以降はchar?.nameと同じ。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/index.md

---

## currentghost.scope(ID).scaling

<!-- source: list/propertysystem/property-system/currentghost.scope-ID-.scaling.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP 2.7.89

### 書式

`currentghost.scope(ID).scaling`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

現在のゴーストのスコープIDの実効拡大率。ユーザー設定×タグ設定×SERIKO設定の結果なので、小数点以下が出る場合あり。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/index.md

---

## currentghost.scope(ID).currentmonitor.work

<!-- source: list/propertysystem/property-system/currentghost.scope-ID-.currentmonitor.work.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP 2.8.16

### 書式

`currentghost.scope(ID).currentmonitor.work`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

現在のゴーストのスコープIDのウインドウが表示されているモニターの作業領域(左,上,右,下)。タスクバー等のシステム予約領域を除いたウインドウを配置できる領域。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/index.md

---

## currentghost.scope(ID).currentmonitor.rect

<!-- source: list/propertysystem/property-system/currentghost.scope-ID-.currentmonitor.rect.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP 2.8.16

### 書式

`currentghost.scope(ID).currentmonitor.rect`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

現在のゴーストのスコープIDのウインドウが表示されているモニターの矩形座標(左,上,右,下)。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/index.md

---

## currentghost.scope(ID).currentmonitor.bpp

<!-- source: list/propertysystem/property-system/currentghost.scope-ID-.currentmonitor.bpp.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP 2.8.16

### 書式

`currentghost.scope(ID).currentmonitor.bpp`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

現在のゴーストのスコープIDのウインドウが表示されているモニターの色深度(bits per pixel)。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/index.md

---

## currentghost.scope(ID).currentmonitor.dpi

<!-- source: list/propertysystem/property-system/currentghost.scope-ID-.currentmonitor.dpi.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP 2.8.16

### 書式

`currentghost.scope(ID).currentmonitor.dpi`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

現在のゴーストのスコープIDのウインドウが表示されているモニターのDPI。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/index.md

---

## currentghost.scope(ID).currentmonitor.primary

<!-- source: list/propertysystem/property-system/currentghost.scope-ID-.currentmonitor.primary.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP 2.8.16

### 書式

`currentghost.scope(ID).currentmonitor.primary`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

現在のゴーストのスコープIDのウインドウが表示されているモニターがプライマリモニターかどうか。プライマリの場合は1、それ以外は0。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/index.md

---

## currentghost.scope(ID).surface(ID).rect

<!-- source: list/propertysystem/property-system/currentghost.scope-ID-.surface-ID-.rect.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP 2.8.57

### 書式

`currentghost.scope(ID).surface(ID).rect`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

現在のゴーストの指定したスコープIDで、指定したサーフェスIDがどのようなウインドウ矩形座標(左,上,右,下)で表示されるかをあらかじめ確認できる。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/index.md

---

## currentghost.balloon.汎用プロパティ名

<!-- source: list/propertysystem/property-system/currentghost.balloon.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP

### 書式

`currentghost.balloon.汎用プロパティ名`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

現在のゴーストのバルーンから情報を取得。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/index.md

---

## currentghost.balloon.count

<!-- source: list/propertysystem/property-system/currentghost.balloon.count.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP

### 書式

`currentghost.balloon.count`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

現在のゴーストのバルーンの数。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/index.md

---

## currentghost.mousecursor

<!-- source: list/propertysystem/property-system/currentghost.mousecursor.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP \[2.6.11\]

### 書式

`currentghost.mousecursor`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

ゴーストで操作できる部分を示すカーソルファイル名（指先）<br />
以降currentghost.mousecursor / currentghost.balloon.mousecursor で始まるプロパティに共通：<br />
相対パス指定はシェル→ゴーストフォルダ内の順で探索する。<br />
空文字列を指定してSETすると、定義削除扱いとなり、set前の表示に戻すことができる。<br />
カーソル指定は[surfaces.txtのcursorセクション](../../../descript/shell-surfaces/cursor-brace/introduction_cursorbrace.md)と同じ指定が可能。<br />
*\[SET有効\]*

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell-surfaces/cursor-brace/introduction_cursorbrace.md](descript/shell-surfaces/cursor-brace/introduction_cursorbrace.md)

- 目次: list/propertysystem/property-system/index.md

---

## currentghost.mousecursor.text

<!-- source: list/propertysystem/property-system/currentghost.mousecursor.text.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP \[2.6.11\]

### 書式

`currentghost.mousecursor.text`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

入力ボックスのカーソルファイル名

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/index.md

---

## currentghost.mousecursor.wait

<!-- source: list/propertysystem/property-system/currentghost.mousecursor.wait.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP \[2.6.11\]

### 書式

`currentghost.mousecursor.wait`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

なにか処理中で応答できないときに使用するカーソル(腕時計型)のファイル名。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/index.md

---

## currentghost.mousecursor.hand

<!-- source: list/propertysystem/property-system/currentghost.mousecursor.hand.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP \[2.6.11\]

### 書式

`currentghost.mousecursor.hand`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

ゴーストの掴める部分を示すカーソル（手を開いた形）のファイル名。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/index.md

---

## currentghost.mousecursor.grip

<!-- source: list/propertysystem/property-system/currentghost.mousecursor.grip.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP \[2.6.11\]

### 書式

`currentghost.mousecursor.grip`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

ゴーストの掴める部分を掴んだ状態を示すカーソル（手を握った形）のファイル名。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/index.md

---

## currentghost.mousecursor.arrow

<!-- source: list/propertysystem/property-system/currentghost.mousecursor.arrow.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP \[2.6.11\]

### 書式

`currentghost.mousecursor.arrow`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

ゴーストで操作できない部分を示すカーソルファイル名（矢印）

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/index.md

---

## currentghost.balloon.mousecursor

<!-- source: list/propertysystem/property-system/currentghost.balloon.mousecursor.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP \[2.6.11\]

### 書式

`currentghost.balloon.mousecursor`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

バルーンで操作できる部分を示すカーソルファイル名（指先）

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/index.md

---

## currentghost.balloon.mousecursor.text

<!-- source: list/propertysystem/property-system/currentghost.balloon.mousecursor.text.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP \[2.6.11\]

### 書式

`currentghost.balloon.mousecursor.text`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

バルーンの入力ボックスのカーソルファイル名

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/index.md

---

## currentghost.balloon.mousecursor.wait

<!-- source: list/propertysystem/property-system/currentghost.balloon.mousecursor.wait.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP \[2.6.11\]

### 書式

`currentghost.balloon.mousecursor.wait`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

バルーンでなにか処理中で応答できないときに使用するカーソル(腕時計型)のファイル名。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/index.md

---

## currentghost.balloon.mousecursor.arrow

<!-- source: list/propertysystem/property-system/currentghost.balloon.mousecursor.arrow.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP \[2.6.11\]

### 書式

`currentghost.balloon.mousecursor.arrow`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

バルーンで操作できない部分を示すカーソルファイル名（矢印）

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/index.md

---

## currentghost.seriko.cursor.scope(ID).mouse????list(当たり判定名).path

<!-- source: list/propertysystem/property-system/currentghost.seriko.cursor.scope-ID-.mouse-q-q-q-q-list-.path.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP (2.3.83)

### 書式

`currentghost.seriko.cursor.scope(ID).mouse????list(当たり判定名).path`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

指定した当たり判定名のカーソルファイル名(相対パス：シェル→ゴーストフォルダ内の順で探索)<br />
mouse????listは以下の指定が可能：mouseuplist・mousedownlist・mousehoverlist・mousewheellist<br />
空文字列を指定してSETすると、定義削除扱いとなり、シェルの標準カーソルの表示に戻すことができる。<br />
カーソル指定は[surfaces.txtのcursorセクション](../../../descript/shell-surfaces/cursor-brace/introduction_cursorbrace.md)と同じ指定が可能。<br />
*\[SET有効\]*

### 使用例

```
\![set,property,currentghost.seriko.cursor.scope(0).mouseuplist(Head).path,頭.cur]Head当たり判定で使うカーソルを頭.curに変更\![set,property,currentghost.seriko.cursor.scope(0).mouseuplist(Head).path,]空っぽの指定だと定義削除となりシェルの標準カーソルとなる
```

### 関連項目

- [descript/shell-surfaces/cursor-brace/introduction_cursorbrace.md](descript/shell-surfaces/cursor-brace/introduction_cursorbrace.md)

- 目次: list/propertysystem/property-system/index.md

---

## currentghost.seriko.cursor.scope(ID).mouse????list(当たり判定名).name

<!-- source: list/propertysystem/property-system/currentghost.seriko.cursor.scope-ID-.mouse-q-q-q-q-list-.name.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP (2.3.83)

### 書式

`currentghost.seriko.cursor.scope(ID).mouse????list(当たり判定名).name`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

指定した当たり判定名の当たり判定名。index指定との互換用の記述であり、特に意味はない。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/index.md

---

## currentghost.seriko.cursor.scope(ID).mouse????list.index(ID2).path

<!-- source: list/propertysystem/property-system/currentghost.seriko.cursor.scope-ID-.mouse-q-q-q-q-list.index-ID2-.path.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP (2.3.83)

### 書式

`currentghost.seriko.cursor.scope(ID).mouse????list.index(ID2).path`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

マウスカーソル定義リスト内の指定した位置のカーソルファイル名(相対パス)。<br />
*\[SET有効\]*

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/index.md

---

## currentghost.seriko.cursor.scope(ID).mouse????list.index(ID2).name

<!-- source: list/propertysystem/property-system/currentghost.seriko.cursor.scope-ID-.mouse-q-q-q-q-list.index-ID2-.name.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP (2.3.83)

### 書式

`currentghost.seriko.cursor.scope(ID).mouse????list.index(ID2).name`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

マウスカーソル定義リスト内の指定した位置の当たり判定名。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/index.md

---

## currentghost.seriko.cursor.scope(ID).mouse????list.count

<!-- source: list/propertysystem/property-system/currentghost.seriko.cursor.scope-ID-.mouse-q-q-q-q-list.count.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP (2.3.83)

### 書式

`currentghost.seriko.cursor.scope(ID).mouse????list.count`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

マウスカーソル定義リストの数。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/index.md

---

## currentghost.seriko.tooltip.scope(ID).textlist(当たり判定名).text

<!-- source: list/propertysystem/property-system/currentghost.seriko.tooltip.scope-ID-.textlist-.text.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP (2.3.83)

### 書式

`currentghost.seriko.tooltip.scope(ID).textlist(当たり判定名).text`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

指定した当たり判定名のツールチップ表示文字列。<br />
空文字列を指定してSETすると、ツールチップ定義削除扱いとなり、ツールチップを表示しないようにできる。<br />
*\[SET有効\]*

### 使用例

```
\![set,property,currentghost.seriko.tooltip.scope(0).textlist(Head).text,頭をなでる]Head当たり判定で表示するツールチップを「頭をなでる」に変更\![set,property,currentghost.seriko.tooltip.scope(0).textlist(Head).text,]空っぽの指定だと定義削除となり表示されなくなる
```

### 関連項目

- 目次: list/propertysystem/property-system/index.md

---

## currentghost.seriko.tooltip.scope(ID).textlist(当たり判定名).name

<!-- source: list/propertysystem/property-system/currentghost.seriko.tooltip.scope-ID-.textlist-.name.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP (2.3.83)

### 書式

`currentghost.seriko.tooltip.scope(ID).textlist(当たり判定名).name`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

指定した当たり判定名の当たり判定名。index指定との互換用の記述であり、特に意味はない。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/index.md

---

## currentghost.seriko.tooltip.scope(ID).textlist.index(ID2).text

<!-- source: list/propertysystem/property-system/currentghost.seriko.tooltip.scope-ID-.textlist.index-ID2-.text.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP (2.3.83)

### 書式

`currentghost.seriko.tooltip.scope(ID).textlist.index(ID2).text`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

ツールチップ定義リスト内の指定した位置のツールチップ文字列。<br />
*\[SET有効\]*

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/index.md

---

## currentghost.seriko.tooltip.scope(ID).textlist.index(ID2).name

<!-- source: list/propertysystem/property-system/currentghost.seriko.tooltip.scope-ID-.textlist.index-ID2-.name.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP (2.3.83)

### 書式

`currentghost.seriko.tooltip.scope(ID).textlist.index(ID2).name`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

ツールチップ定義リスト内の指定した位置の当たり判定名。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/index.md

---

## currentghost.seriko.tooltip.scope(ID).textlist.count

<!-- source: list/propertysystem/property-system/currentghost.seriko.tooltip.scope-ID-.textlist.count.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP (2.3.83)

### 書式

`currentghost.seriko.tooltip.scope(ID).textlist.count`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

ツールチップ定義リストの数。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/index.md

---

## currentghost.seriko.surfacelist.all

<!-- source: list/propertysystem/property-system/currentghost.seriko.surfacelist.all.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP (2.5.98)

### 書式

`currentghost.seriko.surfacelist.all`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

シェル上で有効なサーフェスIDのすべてのリスト。カンマ区切り。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/index.md

---

## currentghost.seriko.surfacelist.defined

<!-- source: list/propertysystem/property-system/currentghost.seriko.surfacelist.defined.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP (2.5.98)

### 書式

`currentghost.seriko.surfacelist.defined`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

シェル上で有効なサーフェスIDの中で、surfaces.txt内に有効な定義のあるもののリスト。カンマ区切り。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/index.md

---

## currentghost.seriko.sticky-window

<!-- source: list/propertysystem/property-system/currentghost.seriko.sticky-window.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP 2.8.78

### 書式

`currentghost.seriko.sticky-window`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

現在の[`\![set,sticky-window,～]`](../../sakura-script/surface/bang-set-sticky-window-ID-ID.md)の設定状態。<br />
グループ内のスコープIDをカンマ区切り、グループ同士をセミコロン区切りで並べたもの。<br />
例えばスコープ0と1、スコープ2と3をそれぞれくっつけている場合は `0,1;2,3` となる。<br />
設定が一つもない場合は値なし。<br />
*\[SET有効\]*

書き込みの場合は同じ書式で**現在の設定を完全に置き換える**。さくらスクリプトのタグがグループを追加していくのとは異なる点に注意。<br />
空文字列を書き込むとすべてのくっつき設定が解除される。<br />
要素が2つ未満のグループ、および既に他のグループで使われているスコープIDを含むグループは無視される。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/sakura-script/surface/bang-set-sticky-window-ID-ID.md](list/sakura-script/surface/bang-set-sticky-window-ID-ID.md)

- 目次: list/propertysystem/property-system/index.md

---

## currentghost.seriko.zorder

<!-- source: list/propertysystem/property-system/currentghost.seriko.zorder.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP 2.8.78/2.9.35(front,back記法)

### 書式

`currentghost.seriko.zorder`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

現在の[`\![set,zorder,～]`](../../sakura-script/surface/bang-set-zorder-ID-ID.md)の設定状態。<br />
グループ内の要素をカンマ区切り、グループ同士をセミコロン区切りで並べたもの。要素は手前にあるものから順に並ぶ。<br />
要素を明示指定するモードでは `s0,b0,s1;s2,b2` のように `s`（サーフェス）・`b`（バルーン）＋スコープIDの短縮形で返る。<br />
スコープIDのみを指定する従来のモードでは `0,1;2,3` のように数値だけが返る。<br />
`front`・`back`を指定するモードでは `front,0,1;back,3` のように、前面側・背面側をセミコロンで区切って返る。どちらか一方だけの場合は、その分だけが返る。<br />
設定が一つもない場合は値なし。<br />
*\[SET有効\]*

書き込みの場合は同じ書式で**現在の設定を完全に置き換える**。さくらスクリプトのタグがグループを追加していくのとは異なる点に注意。<br />
空文字列を書き込むとすべてのZオーダー設定が解除される。<br />
読み取った値をそのまま書き戻せば元の状態を再現できる。<br />
要素が2つ未満のグループは無視される(`front`・`back`は1つでもよい)。また明示指定モードと従来モードは排他のため、`s0,b0;2,3` のように**両モードを混在させることはできない**。`front`・`back` も他のモードと混在できず、混在させた場合は後に書いたほうの指定になる。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/sakura-script/surface/bang-set-zorder-ID-ID.md](list/sakura-script/surface/bang-set-zorder-ID-ID.md)

- 目次: list/propertysystem/property-system/index.md

---

## currentghost.balloon.scope(ID).count

<!-- source: list/propertysystem/property-system/currentghost.balloon.scope-ID-.count.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP

### 書式

`currentghost.balloon.scope(ID).count`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

現在のバルーンのバルーン画像数。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/index.md

---

## currentghost.balloon.scope(ID).num

<!-- source: list/propertysystem/property-system/currentghost.balloon.scope-ID-.num.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP

### 書式

`currentghost.balloon.scope(ID).num`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

現在のバルーンのID。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/index.md

---

## currentghost.balloon.scope(ID).x

<!-- source: list/propertysystem/property-system/currentghost.balloon.scope-ID-.x.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP 2.8.39

### 書式

`currentghost.balloon.scope(ID).x`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

現在のバルーンのX座標。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/index.md

---

## currentghost.balloon.scope(ID).y

<!-- source: list/propertysystem/property-system/currentghost.balloon.scope-ID-.y.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP 2.8.39

### 書式

`currentghost.balloon.scope(ID).y`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

現在のバルーンのY座標。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/index.md

---

## currentghost.balloon.scope(ID).rect

<!-- source: list/propertysystem/property-system/currentghost.balloon.scope-ID-.rect.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP 2.8.39

### 書式

`currentghost.balloon.scope(ID).rect`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

現在のバルーンの矩形領域。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/index.md

---

## currentghost.balloon.scope(ID).validwidth

<!-- source: list/propertysystem/property-system/currentghost.balloon.scope-ID-.validwidth.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP

### 書式

`currentghost.balloon.scope(ID).validwidth`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

現在のバルーンの文字描画に使える幅。baseposに関係なく描画範囲全てを示す。<br />
[縦書き](../../../descript/balloon/descript-txt/vertical.md)の場合は列が並ぶ方向（右から左）に使える幅で、スクロール後の描画幅と一致する。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/balloon/descript-txt/vertical.md](descript/balloon/descript-txt/vertical.md)

- 目次: list/propertysystem/property-system/index.md

---

## currentghost.balloon.scope(ID).validwidth.initial

<!-- source: list/propertysystem/property-system/currentghost.balloon.scope-ID-.validwidth.initial.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP (2.3.72)

### 書式

`currentghost.balloon.scope(ID).validwidth.initial`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

現在のバルーンの文字描画に使える幅（basepos.x＝文字開始点を考慮したもの）<br />
[縦書き](../../../descript/balloon/descript-txt/vertical.md)の場合は列が並ぶ方向に使える幅で、1列目の開始位置（basepos）を考慮したもの。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/balloon/descript-txt/vertical.md](descript/balloon/descript-txt/vertical.md)

- 目次: list/propertysystem/property-system/index.md

---

## currentghost.balloon.scope(ID).validheight

<!-- source: list/propertysystem/property-system/currentghost.balloon.scope-ID-.validheight.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP

### 書式

`currentghost.balloon.scope(ID).validheight`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

現在のバルーンの文字描画に使える高さ。baseposに関係なく描画範囲全てを示す。スクロール後の描画高さと一致。<br />
[縦書き](../../../descript/balloon/descript-txt/vertical.md)の場合は1列の長さ（＝1列に書ける字送りの長さ）で、スクロールしても変化しない。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/balloon/descript-txt/vertical.md](descript/balloon/descript-txt/vertical.md)

- 目次: list/propertysystem/property-system/index.md

---

## currentghost.balloon.scope(ID).validheight.initial

<!-- source: list/propertysystem/property-system/currentghost.balloon.scope-ID-.validheight.initial.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP (2.3.72)

### 書式

`currentghost.balloon.scope(ID).validheight.initial`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

現在のバルーンの文字描画に使える高さ。basepos.y＝文字開始点を考慮したもの。スクロール前の描画高さと一致。<br />
[縦書き](../../../descript/balloon/descript-txt/vertical.md)の場合は1列の長さで、字送りの開始位置（basepos）を考慮したもの。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/balloon/descript-txt/vertical.md](descript/balloon/descript-txt/vertical.md)

- 目次: list/propertysystem/property-system/index.md

---

## currentghost.balloon.scope(ID).lines

<!-- source: list/propertysystem/property-system/currentghost.balloon.scope-ID-.lines.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP

### 書式

`currentghost.balloon.scope(ID).lines`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

現在のバルーンのおさまる行数の最大値。baseposに関係なく描画範囲全てを示す。スクロール後の表示行数と一致。<br />
[縦書き](../../../descript/balloon/descript-txt/vertical.md)の場合は「行」が「列」に読み替わり、おさまる列数になる。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/balloon/descript-txt/vertical.md](descript/balloon/descript-txt/vertical.md)

- 目次: list/propertysystem/property-system/index.md

---

## currentghost.balloon.scope(ID).lines.initial

<!-- source: list/propertysystem/property-system/currentghost.balloon.scope-ID-.lines.initial.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP (2.3.72)

### 書式

`currentghost.balloon.scope(ID).lines.initial`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

現在のバルーンのおさまる行数の最大値。basepos.y＝文字開始点を考慮したもの。スクロール前の表示行数と一致。<br />
[縦書き](../../../descript/balloon/descript-txt/vertical.md)の場合は「行」が「列」に読み替わり、おさまる列数になる。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/balloon/descript-txt/vertical.md](descript/balloon/descript-txt/vertical.md)

- 目次: list/propertysystem/property-system/index.md

---

## currentghost.balloon.scope(ID).basepos.x

<!-- source: list/propertysystem/property-system/currentghost.balloon.scope-ID-.basepos.x.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP (2.3.72)

### 書式

`currentghost.balloon.scope(ID).basepos.x`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

現在のバルーンの文字描画開始点(X座標)。描画範囲の左端とは限らない。バルーン画像の左上を原点とした座標。<br />
[縦書き](../../../descript/balloon/descript-txt/vertical.md)の場合は1列目の右端（＝[origin.x](../../../descript/balloon/descript-txt/origin.x.md)）を指す。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/balloon/descript-txt/vertical.md](descript/balloon/descript-txt/vertical.md)
- [descript/balloon/descript-txt/origin.x.md](descript/balloon/descript-txt/origin.x.md)

- 目次: list/propertysystem/property-system/index.md

---

## currentghost.balloon.scope(ID).basepos.y

<!-- source: list/propertysystem/property-system/currentghost.balloon.scope-ID-.basepos.y.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP (2.3.72)

### 書式

`currentghost.balloon.scope(ID).basepos.y`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

現在のバルーンの文字描画開始点(Y座標)。描画範囲の上端とは限らない。バルーン画像の左上を原点とした座標。<br />
[縦書き](../../../descript/balloon/descript-txt/vertical.md)の場合は字送りの開始位置（1文字目の上端。＝[origin.y](../../../descript/balloon/descript-txt/origin.y.md)）を指す。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/balloon/descript-txt/vertical.md](descript/balloon/descript-txt/vertical.md)
- [descript/balloon/descript-txt/origin.y.md](descript/balloon/descript-txt/origin.y.md)

- 目次: list/propertysystem/property-system/index.md

---

## currentghost.balloon.scope(ID).char_width

<!-- source: list/propertysystem/property-system/currentghost.balloon.scope-ID-.char_width.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP

### 書式

`currentghost.balloon.scope(ID).char_width`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

バルーン標準フォントでの半角文字列幅。等幅フォントでは文字高さ÷2、プロポーショナルフォントでは半角大文字A～Zの幅の平均値。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/index.md

---

## currentghost.balloon.scope(ID).background.color

<!-- source: list/propertysystem/property-system/currentghost.balloon.scope-ID-.background.color.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP 2.7.81

### 書式

`currentghost.balloon.scope(ID).background.color`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

バルーンの背景色を R,G,B の値で取得する。<br />
「背景色」とは、バルーンの中で最も頻繁に使われている色（代表色）か、バルーン全体の平均色のいずれかであり、この色とテキストの色が十分コントラストが出るように制御するなどの用途が考えらえる。<br />
参考：SSP 2.7.81時点の実装は「代表色」である。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/index.md

---

## currentghost.balloon.scope(ID).scaling

<!-- source: list/propertysystem/property-system/currentghost.balloon.scope-ID-.scaling.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP 2.7.89

### 書式

`currentghost.balloon.scope(ID).scaling`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

現在のバルーンの実効拡大率。ユーザー設定×タグ設定×SERIKO設定の結果なので、小数点以下が出る場合あり。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/index.md

---

## currentghost.balloon.scope(ID).vertical

<!-- source: list/propertysystem/property-system/currentghost.balloon.scope-ID-.vertical.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP 2.8.80

### 書式

`currentghost.balloon.scope(ID).vertical`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

現在のバルーンが[縦書き](../../../descript/balloon/descript-txt/vertical.md)かどうか。縦書きなら1、横書きなら0。<br />
[validwidth](currentghost.balloon.scope-ID-.validwidth.md)・[validheight](currentghost.balloon.scope-ID-.validheight.md)は縦書きでも名前どおり「画面上の向き」の値で、縦書きではvalidwidthが「列が進む方向に使える幅」、validheightが「1列の長さ」になる。[lines](currentghost.balloon.scope-ID-.lines.md)は縦横どちらでも「収まる行数」（縦書きでは列数）を示す。<br />
1行（1列）に何文字入るかを計算したい場合は、縦書きならvalidheight、横書きならvalidwidthを見ること。この判別のためにこのプロパティを使う。<br />
※SSP 2.8.83で仕様変更。2.8.80では縦書き時のvalidwidth・validheightが「文字の送り方向を基準にした向き」の値だった。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/balloon/descript-txt/vertical.md](descript/balloon/descript-txt/vertical.md)
- [list/propertysystem/property-system/currentghost.balloon.scope-ID-.validwidth.md](list/propertysystem/property-system/currentghost.balloon.scope-ID-.validwidth.md)
- [list/propertysystem/property-system/currentghost.balloon.scope-ID-.validheight.md](list/propertysystem/property-system/currentghost.balloon.scope-ID-.validheight.md)
- [list/propertysystem/property-system/currentghost.balloon.scope-ID-.lines.md](list/propertysystem/property-system/currentghost.balloon.scope-ID-.lines.md)

- 目次: list/propertysystem/property-system/index.md

---

## currentghost.sound.count

<!-- source: list/propertysystem/property-system/currentghost.sound.count.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP 2.8.72

### 書式

`currentghost.sound.count`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

現在のゴーストが管理しているメディアの数。<br />
`\![sound,play]`・`\![sound,loop]`・`\![sound,preload]`などで開かれ、まだ閉じられていないものすべてが対象。再生中のものだけではないことに注意。<br />
個々のメディアが再生中かどうかは[playing](sound-property/sound.playing.md)で判別する。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/propertysystem/property-system/sound-property/sound.playing.md](list/propertysystem/property-system/sound-property/sound.playing.md)

- 目次: list/propertysystem/property-system/index.md

---

## currentghost.sound.index(ID).サウンドプロパティ名

<!-- source: list/propertysystem/property-system/currentghost.sound.index-ID.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP 2.8.72

### 書式

`currentghost.sound.index(ID).サウンドプロパティ名`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

現在のゴーストが管理しているメディアのうち、ID番目のものから情報を取得。<br />
IDは新しく開かれたものから順に0,1,2...となる。範囲外のIDを指定した場合は取得失敗となる。<br />
サウンドプロパティ名は[後述](sound-property/sound.name.md)。書き込みが可能なものと、その際の注意点については[こちら](sound-property/sound.pause.note.md)。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/propertysystem/property-system/sound-property/sound.name.md](list/propertysystem/property-system/sound-property/sound.name.md)
- [list/propertysystem/property-system/sound-property/sound.pause.note.md](list/propertysystem/property-system/sound-property/sound.pause.note.md)

- 目次: list/propertysystem/property-system/index.md

---

## currentghost.sound(要素名).サウンドプロパティ名

<!-- source: list/propertysystem/property-system/currentghost.sound.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP 2.8.72

### 書式

`currentghost.sound(要素名).サウンドプロパティ名`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

現在のゴーストが管理しているメディアのうち、要素名が一致する最も新しいものから情報を取得。<br />
要素名は`\![sound,play,～]`などで指定したファイル名/パス/URLそのもの。<br />
ドットを挟まず括弧を直接続けることに注意（`currentghost.sound(～)`であって`currentghost.sound.(～)`ではない）。<br />
サウンドプロパティ名は[後述](sound-property/sound.name.md)。書き込みが可能なものと、その際の注意点については[こちら](sound-property/sound.pause.note.md)。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/propertysystem/property-system/sound-property/sound.name.md](list/propertysystem/property-system/sound-property/sound.name.md)
- [list/propertysystem/property-system/sound-property/sound.pause.note.md](list/propertysystem/property-system/sound-property/sound.pause.note.md)

- 目次: list/propertysystem/property-system/index.md

---

## balloonlist(バルーン名/パス).汎用プロパティ名

<!-- source: list/propertysystem/property-system/balloonlist.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP

### 書式

`balloonlist(バルーン名/パス).汎用プロパティ名`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

バルーンの名前もしくはパスから情報を取得。<br />
\[SSP 2.9.35\] バルーンの[UUID](general-property/uuid.md)でも指定できる。ID・パス・名前のどれにも一致しなかったときに照合する。同じUUIDのバルーンが複数あれば、並びの先頭のものになる。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/propertysystem/property-system/general-property/uuid.md](list/propertysystem/property-system/general-property/uuid.md)

- 目次: list/propertysystem/property-system/index.md

---

## balloonlist.index(ID).汎用プロパティ名

<!-- source: list/propertysystem/property-system/balloonlist.index-ID.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP

### 書式

`balloonlist.index(ID).汎用プロパティ名`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

リスト内のIDの位置のバルーンから情報を取得。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/index.md

---

## balloonlist.count

<!-- source: list/propertysystem/property-system/balloonlist.count.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP

### 書式

`balloonlist.count`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

インストールされているバルーンの数。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/index.md

---

## headlinelist(ヘッドライン名/パス).汎用プロパティ名

<!-- source: list/propertysystem/property-system/headlinelist.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP

### 書式

`headlinelist(ヘッドライン名/パス).汎用プロパティ名`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

ヘッドラインの名前もしくはパスから情報を取得。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/index.md

---

## headlinelist.index(ID).汎用プロパティ名

<!-- source: list/propertysystem/property-system/headlinelist.index-ID.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP

### 書式

`headlinelist.index(ID).汎用プロパティ名`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

リスト内のIDの位置のヘッドラインから情報を取得。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/index.md

---

## headlinelist.count

<!-- source: list/propertysystem/property-system/headlinelist.count.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP

### 書式

`headlinelist.count`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

インストールされているヘッドラインの数。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/index.md

---

## pluginlist(プラグイン名/パス/ID).汎用プロパティ名

<!-- source: list/propertysystem/property-system/pluginlist-ID.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP

### 書式

`pluginlist(プラグイン名/パス/ID).汎用プロパティ名`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

プラグインの名前もしくはパス、IDから情報を取得。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/index.md

---

## pluginlist.index(ID).汎用プロパティ名

<!-- source: list/propertysystem/property-system/pluginlist.index-ID.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP

### 書式

`pluginlist.index(ID).汎用プロパティ名`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

リスト内のIDの位置のプラグインから情報を取得。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/index.md

---

## pluginlist(プラグイン名/パス/ID).ext.拡張プロパティ名

<!-- source: list/propertysystem/property-system/pluginlist-ID-.ext.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP 2.7.85

### 書式

`pluginlist(プラグイン名/パス/ID).ext.拡張プロパティ名`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

プラグインイベント（[property.get](../../plugin-event/plugin-event/property.get.md)・[property.set](../../plugin-event/plugin-event/property.set.md)）を起こし、プラグイン内部の拡張プロパティを取得・設定する。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/plugin-event/plugin-event/property.get.md](list/plugin-event/plugin-event/property.get.md)
- [list/plugin-event/plugin-event/property.set.md](list/plugin-event/plugin-event/property.set.md)

- 目次: list/propertysystem/property-system/index.md

---

## pluginlist.index(ID).ext.拡張プロパティ名

<!-- source: list/propertysystem/property-system/pluginlist.index-ID-.ext.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP 2.7.85

### 書式

`pluginlist.index(ID).ext.拡張プロパティ名`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

プラグインイベント（[property.get](../../plugin-event/plugin-event/property.get.md)・[property.set](../../plugin-event/plugin-event/property.set.md)）を起こし、プラグイン内部の拡張プロパティを取得・設定する。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/plugin-event/plugin-event/property.get.md](list/plugin-event/plugin-event/property.get.md)
- [list/plugin-event/plugin-event/property.set.md](list/plugin-event/plugin-event/property.set.md)

- 目次: list/propertysystem/property-system/index.md

---

## pluginlist.count

<!-- source: list/propertysystem/property-system/pluginlist.count.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP

### 書式

`pluginlist.count`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

インストールされているプラグインの数。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/index.md

---

## history.ghost(ゴースト名/パス).汎用プロパティ名

<!-- source: list/propertysystem/property-system/history.ghost.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP

### 書式

`history.ghost(ゴースト名/パス).汎用プロパティ名`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

最近使ったもののゴースト名もしくはパスから情報を取得。<br />
\[SSP 2.9.35\] ゴーストの[UUID](general-property/uuid.md)でも指定できる。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/propertysystem/property-system/general-property/uuid.md](list/propertysystem/property-system/general-property/uuid.md)

- 目次: list/propertysystem/property-system/index.md

---

## history.ghost.index(ID).汎用プロパティ名

<!-- source: list/propertysystem/property-system/history.ghost.index-ID.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP

### 書式

`history.ghost.index(ID).汎用プロパティ名`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

最近使ったもののリスト内のIDの位置のゴーストから情報を取得。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/index.md

---

## history.ghost.count

<!-- source: list/propertysystem/property-system/history.ghost.count.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP

### 書式

`history.ghost.count`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

最近使ったものゴーストの数。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/index.md

---

## history.balloon(バルーン名/パス).汎用プロパティ名

<!-- source: list/propertysystem/property-system/history.balloon.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP

### 書式

`history.balloon(バルーン名/パス).汎用プロパティ名`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

最近使ったもののバルーンの名前もしくはパスから情報を取得。<br />
\[SSP 2.9.35\] バルーンの[UUID](general-property/uuid.md)でも指定できる。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/propertysystem/property-system/general-property/uuid.md](list/propertysystem/property-system/general-property/uuid.md)

- 目次: list/propertysystem/property-system/index.md

---

## history.balloon.index(ID).汎用プロパティ名

<!-- source: list/propertysystem/property-system/history.balloon.index-ID.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP

### 書式

`history.balloon.index(ID).汎用プロパティ名`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

最近使ったもののリスト内のIDの位置のバルーンから情報を取得。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/index.md

---

## history.balloon.count

<!-- source: list/propertysystem/property-system/history.balloon.count.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP

### 書式

`history.balloon.count`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

最近使ったものバルーンの数。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/index.md

---

## history.headline(ヘッドライン名/パス).汎用プロパティ名

<!-- source: list/propertysystem/property-system/history.headline.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP

### 書式

`history.headline(ヘッドライン名/パス).汎用プロパティ名`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

最近使ったもののヘッドラインの名前もしくはパスから情報を取得。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/index.md

---

## history.headline.index(ID).汎用プロパティ名

<!-- source: list/propertysystem/property-system/history.headline.index-ID.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP

### 書式

`history.headline.index(ID).汎用プロパティ名`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

最近使ったもののリスト内のIDの位置のヘッドラインから情報を取得。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/index.md

---

## history.headline.count

<!-- source: list/propertysystem/property-system/history.headline.count.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP

### 書式

`history.headline.count`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

最近使ったものヘッドラインの数。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/index.md

---

## history.plugin(プラグイン名/パス/ID).汎用プロパティ名

<!-- source: list/propertysystem/property-system/history.plugin-ID.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP

### 書式

`history.plugin(プラグイン名/パス/ID).汎用プロパティ名`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

最近使ったもののプラグインの名前もしくはパス、IDから情報を取得。<br />
\[SSP 2.9.35\] プラグインの[UUID](general-property/uuid.md)でも指定できる。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/propertysystem/property-system/general-property/uuid.md](list/propertysystem/property-system/general-property/uuid.md)

- 目次: list/propertysystem/property-system/index.md

---

## history.plugin.index(ID).汎用プロパティ名

<!-- source: list/propertysystem/property-system/history.plugin.index-ID.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP

### 書式

`history.plugin.index(ID).汎用プロパティ名`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

最近使ったもののリスト内のIDの位置のプラグインから情報を取得。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/index.md

---

## history.plugin.count

<!-- source: list/propertysystem/property-system/history.plugin.count.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP

### 書式

`history.plugin.count`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

最近使ったもののプラグインの数。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/index.md

---

## rateofuselist(名前).name

<!-- source: list/propertysystem/property-system/rateofuselist-.name.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP

### 書式

`rateofuselist(名前).name`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

そのゴーストの名称。<br />
\[SSP 2.9.35\] 括弧の中には名前の代わりにゴーストの[UUID](general-property/uuid.md)も書ける。同じUUIDのゴーストが複数あれば、記録のあるものを採る。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/propertysystem/property-system/general-property/uuid.md](list/propertysystem/property-system/general-property/uuid.md)

- 目次: list/propertysystem/property-system/index.md

---

## rateofuselist(名前).sakuraname

<!-- source: list/propertysystem/property-system/rateofuselist-.sakuraname.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP

### 書式

`rateofuselist(名前).sakuraname`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

そのゴーストの本体側の名前。<br />
\[SSP 2.9.35\] 括弧の中には名前の代わりにゴーストの[UUID](general-property/uuid.md)も書ける。同じUUIDのゴーストが複数あれば、記録のあるものを採る。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/propertysystem/property-system/general-property/uuid.md](list/propertysystem/property-system/general-property/uuid.md)

- 目次: list/propertysystem/property-system/index.md

---

## rateofuselist(名前).keroname

<!-- source: list/propertysystem/property-system/rateofuselist-.keroname.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP

### 書式

`rateofuselist(名前).keroname`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

そのゴーストの相方側の名前。<br />
\[SSP 2.9.35\] 括弧の中には名前の代わりにゴーストの[UUID](general-property/uuid.md)も書ける。同じUUIDのゴーストが複数あれば、記録のあるものを採る。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/propertysystem/property-system/general-property/uuid.md](list/propertysystem/property-system/general-property/uuid.md)

- 目次: list/propertysystem/property-system/index.md

---

## rateofuselist(名前).boottime

<!-- source: list/propertysystem/property-system/rateofuselist-.boottime.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP

### 書式

`rateofuselist(名前).boottime`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

そのゴーストの起動回数。<br />
\[SSP 2.9.35\] 括弧の中には名前の代わりにゴーストの[UUID](general-property/uuid.md)も書ける。同じUUIDのゴーストが複数あれば、記録のあるものを採る。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/propertysystem/property-system/general-property/uuid.md](list/propertysystem/property-system/general-property/uuid.md)

- 目次: list/propertysystem/property-system/index.md

---

## rateofuselist(名前).bootminute

<!-- source: list/propertysystem/property-system/rateofuselist-.bootminute.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP

### 書式

`rateofuselist(名前).bootminute`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

そのゴーストの起動時間。(分単位)<br />
\[SSP 2.9.35\] 括弧の中には名前の代わりにゴーストの[UUID](general-property/uuid.md)も書ける。同じUUIDのゴーストが複数あれば、記録のあるものを採る。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/propertysystem/property-system/general-property/uuid.md](list/propertysystem/property-system/general-property/uuid.md)

- 目次: list/propertysystem/property-system/index.md

---

## rateofuselist(名前).boottimeweekly

<!-- source: list/propertysystem/property-system/rateofuselist-.boottimeweekly.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP 2.8.54

### 書式

`rateofuselist(名前).boottimeweekly`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

そのゴーストの起動回数。(週報版、今日から7日前までの集計)<br />
\[SSP 2.9.35\] 括弧の中には名前の代わりにゴーストの[UUID](general-property/uuid.md)も書ける。同じUUIDのゴーストが複数あれば、記録のあるものを採る。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/propertysystem/property-system/general-property/uuid.md](list/propertysystem/property-system/general-property/uuid.md)

- 目次: list/propertysystem/property-system/index.md

---

## rateofuselist(名前).bootminuteweekly

<!-- source: list/propertysystem/property-system/rateofuselist-.bootminuteweekly.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP 2.8.54

### 書式

`rateofuselist(名前).bootminuteweekly`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

そのゴーストの起動時間。(分単位、週報版、今日から7日前までの集計)<br />
\[SSP 2.9.35\] 括弧の中には名前の代わりにゴーストの[UUID](general-property/uuid.md)も書ける。同じUUIDのゴーストが複数あれば、記録のあるものを採る。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/propertysystem/property-system/general-property/uuid.md](list/propertysystem/property-system/general-property/uuid.md)

- 目次: list/propertysystem/property-system/index.md

---

## rateofuselist(名前).boottimemonthly

<!-- source: list/propertysystem/property-system/rateofuselist-.boottimemonthly.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP 2.8.54

### 書式

`rateofuselist(名前).boottimemonthly`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

そのゴーストの起動回数。(月報版、今日から30日前までの集計)<br />
\[SSP 2.9.35\] 括弧の中には名前の代わりにゴーストの[UUID](general-property/uuid.md)も書ける。同じUUIDのゴーストが複数あれば、記録のあるものを採る。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/propertysystem/property-system/general-property/uuid.md](list/propertysystem/property-system/general-property/uuid.md)

- 目次: list/propertysystem/property-system/index.md

---

## rateofuselist(名前).bootminutemonthly

<!-- source: list/propertysystem/property-system/rateofuselist-.bootminutemonthly.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP 2.8.54

### 書式

`rateofuselist(名前).bootminutemonthly`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

そのゴーストの起動時間。(分単位、月報版、今日から30日前までの集計)<br />
\[SSP 2.9.35\] 括弧の中には名前の代わりにゴーストの[UUID](general-property/uuid.md)も書ける。同じUUIDのゴーストが複数あれば、記録のあるものを採る。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/propertysystem/property-system/general-property/uuid.md](list/propertysystem/property-system/general-property/uuid.md)

- 目次: list/propertysystem/property-system/index.md

---

## rateofuselist(名前).percent

<!-- source: list/propertysystem/property-system/rateofuselist-.percent.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP

### 書式

`rateofuselist(名前).percent`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

そのゴーストの起動時間割合。(パーセント、小数)<br />
\[SSP 2.9.35\] 括弧の中には名前の代わりにゴーストの[UUID](general-property/uuid.md)も書ける。同じUUIDのゴーストが複数あれば、記録のあるものを採る。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/propertysystem/property-system/general-property/uuid.md](list/propertysystem/property-system/general-property/uuid.md)

- 目次: list/propertysystem/property-system/index.md

---

## rateofuselist(名前).percentweekly

<!-- source: list/propertysystem/property-system/rateofuselist-.percentweekly.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP 2.8.54

### 書式

`rateofuselist(名前).percentweekly`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

そのゴーストの起動時間割合。(パーセント、小数、週報版、今日から7日前までの集計)<br />
\[SSP 2.9.35\] 括弧の中には名前の代わりにゴーストの[UUID](general-property/uuid.md)も書ける。同じUUIDのゴーストが複数あれば、記録のあるものを採る。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/propertysystem/property-system/general-property/uuid.md](list/propertysystem/property-system/general-property/uuid.md)

- 目次: list/propertysystem/property-system/index.md

---

## rateofuselist(名前).percentmonthly

<!-- source: list/propertysystem/property-system/rateofuselist-.percentmonthly.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP 2.8.54

### 書式

`rateofuselist(名前).percentmonthly`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

そのゴーストの起動時間割合。(パーセント、小数、月報版、今日から30日前までの集計)<br />
\[SSP 2.9.35\] 括弧の中には名前の代わりにゴーストの[UUID](general-property/uuid.md)も書ける。同じUUIDのゴーストが複数あれば、記録のあるものを採る。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/propertysystem/property-system/general-property/uuid.md](list/propertysystem/property-system/general-property/uuid.md)

- 目次: list/propertysystem/property-system/index.md

---

## rateofuselist.index(順位).name

<!-- source: list/propertysystem/property-system/rateofuselist.index-.name.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP

### 書式

`rateofuselist.index(順位).name`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

使用率のその順位のゴーストの名称。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/index.md

---

## rateofuselist.index(順位).sakuraname

<!-- source: list/propertysystem/property-system/rateofuselist.index-.sakuraname.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP

### 書式

`rateofuselist.index(順位).sakuraname`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

使用率のその順位のゴーストの本体側の名前。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/index.md

---

## rateofuselist.index(順位).keroname

<!-- source: list/propertysystem/property-system/rateofuselist.index-.keroname.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP

### 書式

`rateofuselist.index(順位).keroname`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

使用率のその順位のゴーストの相方側の名前。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/index.md

---

## rateofuselist.index(順位).boottime

<!-- source: list/propertysystem/property-system/rateofuselist.index-.boottime.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP

### 書式

`rateofuselist.index(順位).boottime`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

使用率のその順位のゴーストの起動回数。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/index.md

---

## rateofuselist.index(順位).bootminute

<!-- source: list/propertysystem/property-system/rateofuselist.index-.bootminute.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP

### 書式

`rateofuselist.index(順位).bootminute`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

使用率のその順位のゴーストの起動時間。(分単位)

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/index.md

---

## rateofuselist.index(順位).boottimeweekly

<!-- source: list/propertysystem/property-system/rateofuselist.index-.boottimeweekly.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP 2.8.54

### 書式

`rateofuselist.index(順位).boottimeweekly`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

使用率のその順位のゴーストの起動回数。(週報版、今日から7日前までの集計)

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/index.md

---

## rateofuselist.index(順位).bootminuteweekly

<!-- source: list/propertysystem/property-system/rateofuselist.index-.bootminuteweekly.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP 2.8.54

### 書式

`rateofuselist.index(順位).bootminuteweekly`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

使用率のその順位のゴーストの起動時間。(分単位、週報版、今日から7日前までの集計)

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/index.md

---

## rateofuselist.index(順位).boottimemonthly

<!-- source: list/propertysystem/property-system/rateofuselist.index-.boottimemonthly.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP 2.8.54

### 書式

`rateofuselist.index(順位).boottimemonthly`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

使用率のその順位のゴーストの起動回数。(月報版、今日から30日前までの集計)

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/index.md

---

## rateofuselist.index(順位).bootminutemonthly

<!-- source: list/propertysystem/property-system/rateofuselist.index-.bootminutemonthly.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP 2.8.54

### 書式

`rateofuselist.index(順位).bootminutemonthly`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

使用率のその順位のゴーストの起動時間。(分単位、月報版、今日から30日前までの集計)

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/index.md

---

## rateofuselist.index(順位).percent

<!-- source: list/propertysystem/property-system/rateofuselist.index-.percent.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP

### 書式

`rateofuselist.index(順位).percent`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

使用率のその順位のゴーストの起動時間割合。(パーセント、小数)

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/index.md

---

## rateofuselist.index(順位).percentweekly

<!-- source: list/propertysystem/property-system/rateofuselist.index-.percentweekly.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP 2.8.54

### 書式

`rateofuselist.index(順位).percentweekly`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

使用率のその順位のゴーストの起動時間割合。(パーセント、小数、週報版、今日から7日前までの集計)

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/index.md

---

## rateofuselist.index(順位).percentmonthly

<!-- source: list/propertysystem/property-system/rateofuselist.index-.percentmonthly.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP 2.8.54

### 書式

`rateofuselist.index(順位).percentmonthly`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

使用率のその順位のゴーストの起動時間割合。(パーセント、小数、月報版、今日から30日前までの集計)

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/index.md

---

## developer.log.ログ種別.count

<!-- source: list/propertysystem/property-system/developer.log.-.count.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP

### 書式

`developer.log.ログ種別.count`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

SSPが記録しているログの現在の件数。ログ種別に入る文字列は以下の通り。

- **script**: スクリプトログ（ログウインドウの種別Script）。
- **error**: エラーログ（同Error）。
- **network**: ネットワークログ（同Network）。
- **update**: アップデートログ（同Update）。

各ログが保持する件数には上限があり（既定50件）、上限を超えると古いものから消えていく。<br />
developer.log.～ はすべて読み取り専用で、開発者機能の設定に関わらず取得できる。<br />
エラーログでは、同じ内容のログが続くとtypeがSystemの要約1件にまとめられることがある。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/index.md

---

## developer.log.ログ種別.index(ID).ログプロパティ名

<!-- source: list/propertysystem/property-system/developer.log.-.index-ID.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP

### 書式

`developer.log.ログ種別.index(ID).ログプロパティ名`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

ログのうちID番目のものから情報を取得。<br />
IDは新しいものから順に0,1,2...となる。範囲外のIDを指定した場合は取得失敗となる。<br />
ログ種別は[developer.log.ログ種別.count](developer.log.-.count.md)を参照。ログプロパティ名に入る文字列は以下の通り。

- **type**: ログの種類。<br />
  scriptではGhost(～)またはSSTP(～)の形式で、括弧内には該当する属性がカンマ区切りで入る（Ghost：External、Embed、SSF、Plugin　SSTP：LocalまたはRemote、TempGhost、Auth　共通：NoTranslate）。Ghostで該当する属性が無い場合は括弧ごと省略されGhostのみになる。付加情報がある場合は末尾に「:付加情報」が付く。<br />
  その他のログ種別ではInfo、Notice、Warning、Error、Critical、Systemのいずれか。
- **name**: ログの発生元の名前（ゴースト名など）。発生元が無い場合は\[SYSTEM\]。
- **value**: ログの本文。長いものも省略されずに全文が返る。
- **time**: ログが記録された日時。ローカル時刻で、OSの短い日付形式と24時間表記の時:分を半角スペースで区切ったもの。書式はOSの地域設定に依存する。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/propertysystem/property-system/developer.log.-.count.md](list/propertysystem/property-system/developer.log.-.count.md)

- 目次: list/propertysystem/property-system/index.md

---

## developer.log.ログ種別(名前).count

<!-- source: list/propertysystem/property-system/developer.log.-.count-2.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP

### 書式

`developer.log.ログ種別(名前).count`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

ログのうち、nameが名前と一致するものの件数。大文字小文字は区別しない。<br />
ドットを挟まず括弧を直接続けることに注意（`developer.log.script(～)`であって`developer.log.script.(～)`ではない）。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/index.md

---

## developer.log.ログ種別(名前).index(ID).ログプロパティ名

<!-- source: list/propertysystem/property-system/developer.log.-.index-ID-2.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP

### 書式

`developer.log.ログ種別(名前).index(ID).ログプロパティ名`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

ログのうち、nameが名前と一致するものの中でID番目のものから情報を取得。<br />
IDは新しいものから順に0,1,2...となる。`.index(ID)`を省略した場合（`developer.log.ログ種別(名前).ログプロパティ名`）は最も新しいものが対象になる。<br />
ドットを挟まず括弧を直接続けることに注意。ログプロパティ名は[こちら](developer.log.-.index-ID.md)。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/propertysystem/property-system/developer.log.-.index-ID.md](list/propertysystem/property-system/developer.log.-.index-ID.md)

- 目次: list/propertysystem/property-system/index.md

---

## name

<!-- source: list/propertysystem/property-system/general-property/name.md -->
**カテゴリ:** プロパティシステム \> 汎用プロパティ名

**分類:** プロパティシステム

**対応:** SSP / CROW

### 書式

`name`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

対象の名前。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/general-property/index.md

---

## sakuraname

<!-- source: list/propertysystem/property-system/general-property/sakuraname.md -->
**カテゴリ:** プロパティシステム \> 汎用プロパティ名

**分類:** プロパティシステム

**対応:** SSP / CROW

### 書式

`sakuraname`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

対象のゴーストの本体側の名前。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/general-property/index.md

---

## keroname

<!-- source: list/propertysystem/property-system/general-property/keroname.md -->
**カテゴリ:** プロパティシステム \> 汎用プロパティ名

**分類:** プロパティシステム

**対応:** SSP / CROW

### 書式

`keroname`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

対象のゴーストの相方側の名前。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/general-property/index.md

---

## craftmanw

<!-- source: list/propertysystem/property-system/general-property/craftmanw.md -->
**カテゴリ:** プロパティシステム \> 汎用プロパティ名

**分類:** プロパティシステム

**対応:** SSP / CROW

### 書式

`craftmanw`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

対象の作者名。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/general-property/index.md

---

## craftmanurl

<!-- source: list/propertysystem/property-system/general-property/craftmanurl.md -->
**カテゴリ:** プロパティシステム \> 汎用プロパティ名

**分類:** プロパティシステム

**対応:** SSP

### 書式

`craftmanurl`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

対象の配布先URL。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/general-property/index.md

---

## path

<!-- source: list/propertysystem/property-system/general-property/path.md -->
**カテゴリ:** プロパティシステム \> 汎用プロパティ名

**分類:** プロパティシステム

**対応:** SSP / CROW

### 書式

`path`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

対象のパス。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/general-property/index.md

---

## thumbnail

<!-- source: list/propertysystem/property-system/general-property/thumbnail.md -->
**カテゴリ:** プロパティシステム \> 汎用プロパティ名

**分類:** プロパティシステム

**対応:** SSP

### 書式

`thumbnail`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

対象のサムネイル。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/general-property/index.md

---

## update_result

<!-- source: list/propertysystem/property-system/general-property/update_result.md -->
**カテゴリ:** プロパティシステム \> 汎用プロパティ名

**分類:** プロパティシステム

**対応:** SSP

### 書式

`update_result`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

対象のアップデートリザルト。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/general-property/index.md

---

## update_time

<!-- source: list/propertysystem/property-system/general-property/update_time.md -->
**カテゴリ:** プロパティシステム \> 汎用プロパティ名

**分類:** プロパティシステム

**対応:** SSP

### 書式

`update_time`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

対象のアップデート時間。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/general-property/index.md

---

## homeurl

<!-- source: list/propertysystem/property-system/general-property/homeurl.md -->
**カテゴリ:** プロパティシステム \> 汎用プロパティ名

**分類:** プロパティシステム

**対応:** SSP

### 書式

`homeurl`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

対象のhomeurl。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/general-property/index.md

---

## metainfo

<!-- source: list/propertysystem/property-system/general-property/metainfo.md -->
**カテゴリ:** プロパティシステム \> 汎用プロパティ名

**分類:** プロパティシステム

**対応:** SSP 2.9.35

### 書式

`metainfo`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

対象の descript.txt に書かれた [metainfo](../../../../descript/ghost/descript-txt/metainfo.md) の値(metainfo フォルダの URL)。書かれた文字列をそのまま返す。<br />
descript.txt から読む値なので、ゴースト・バルーンの一覧を読み込んだ時点で取得できる(遅延読みではない)。<br />
descript.txt に書かれていないときは、取得に失敗する。`githubrepo` だけが書かれているときも、`metainfo` としては取得に失敗する。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/ghost/descript-txt/metainfo.md](descript/ghost/descript-txt/metainfo.md)

- 目次: list/propertysystem/property-system/general-property/index.md

---

## githubrepo

<!-- source: list/propertysystem/property-system/general-property/githubrepo.md -->
**カテゴリ:** プロパティシステム \> 汎用プロパティ名

**分類:** プロパティシステム

**対応:** SSP 2.9.35

### 書式

`githubrepo`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

対象の descript.txt に書かれた [githubrepo](../../../../descript/ghost/descript-txt/githubrepo.md) の値(GitHub プロジェクトの URL)。書かれた文字列をそのまま返す。<br />
descript.txt から読む値なので、ゴースト・バルーンの一覧を読み込んだ時点で取得できる(遅延読みではない)。<br />
descript.txt に書かれていないときは、取得に失敗する。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/ghost/descript-txt/githubrepo.md](descript/ghost/descript-txt/githubrepo.md)

- 目次: list/propertysystem/property-system/general-property/index.md

---

## uuid_base

<!-- source: list/propertysystem/property-system/general-property/uuid_base.md -->
**カテゴリ:** プロパティシステム \> 汎用プロパティ名

**分類:** プロパティシステム

**対応:** SSP 2.9.35

### 書式

`uuid_base`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

対象の descript.txt に書かれた [uuid_base](../../../../descript/ghost/descript-txt/uuid_base.md) の値。書かれた文字列をそのまま返す。<br />
descript.txt から読む値なので、ゴースト・バルーンの一覧を読み込んだ時点で取得できる(遅延読みではない)。<br />
descript.txt に書かれていないときは、取得に失敗する。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/ghost/descript-txt/uuid_base.md](descript/ghost/descript-txt/uuid_base.md)

- 目次: list/propertysystem/property-system/general-property/index.md

---

## uuid

<!-- source: list/propertysystem/property-system/general-property/uuid.md -->
**カテゴリ:** プロパティシステム \> 汎用プロパティ名

**分類:** プロパティシステム

**対応:** SSP 2.9.35

### 書式

`uuid`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

対象の UUID。[metainfo-standard](https://ukatech.shillest.net/metainfo-standard/) の手順で、SSP が手元の情報だけから計算する。ネットワークアクセスはしない。

1. `uuidvalue` を選ぶ。
   - metainfo フォルダがあれば、その URL。descript.txt の [metainfo](../../../../descript/ghost/descript-txt/metainfo.md) の値、なければ [githubrepo](../../../../descript/ghost/descript-txt/githubrepo.md) から導いた URL(既定ブランチは `master` とみなす)。
   - なければ、descript.txt の [homeurl](../../../../descript/ghost/descript-txt/homeurl.md)(URL の変換はかけない)。`homeurl` プロパティと違い、var.txt や SHIORI から取った値は使わない。ネットワークや別プロセスを使わず、時間がたっても値が変わらないようにするため。
   - それもなければ、名前(`name`)。
2. descript.txt に [uuid_base](../../../../descript/ghost/descript-txt/uuid_base.md) があれば、その内容を `uuidvalue` の後ろに足す。
3. `uuidvalue` を UTF-8(末尾に改行を足さない)にして MD5 をとり、得られたバイナリを base64 にする。

例えば、`https://raw.githubusercontent.com/Taromati2/Taromati2/master/.ukagaka/` から作られる UUID は `R5dVNluBvKjtQqjP0dAuoA==` である。

metainfo フォルダは読みに行かないので、`jump_to.txt` による移転や、過去の UUID は反映されない。<br />
`uuidvalue` が空になる(名前もない)ときは、取得に失敗する。

[ghostlist](../ghostlist.md)・[balloonlist](../balloonlist.md)・[activeghostlist](../activeghostlist.md)の括弧の中には、名前の代わりにこのUUIDを書ける。SSTPの宛先指定にも使える([ReceiverGhostUUID](../../../../spec/sstp/req_res.md)、[IfGhost](../../../../spec/sstp/method_send.md))。

ゴースト・バルーン・シェル・プラグインの名前を受け取るさくらスクリプト(`\![change,ghost,...]`、`\![call,ghost,...]`、`\![change,shell,...]`、`\![change,balloon,...]`、`\![raiseother,...]`、`\![notifyother,...]`、`\![raiseplugin,...]`、`\![notifyplugin,...]`、`\![timerraiseother,...]`、`\![timernotifyother,...]`、`\![timerraiseplugin,...]`、`\![timernotifyplugin,...]`)と、起動オプションの`--ghost`でも、名前の代わりにUUIDを書ける。名前などと一致しないときに、UUIDの形(base64の22文字と`==`)のものだけを照合する。

プロパティシステムでは、`ghostlist`・`balloonlist`・`activeghostlist`・`pluginlist`のほか、`history.ghost`・`history.balloon`・`history.plugin`と`rateofuselist`の括弧の中にも書ける。履歴と利用統計は、内部では名前やパスで記録していて、UUIDで記録しているわけではない(保存の形式は変わらない)。UUIDで指定すると、導入されているゴーストなどからUUIDが一致するものを探し、そのものの記録を取得する。

ゴーストのdescript.txtの`balloon`・`recommended.balloon`と、バルーンのdescript.txtの`recommended.ghost`にも、名前の代わりにUUIDを書ける。

プラグインにはdescript.txtの`id`(プラグイン自身が決めるGUID。これまでどおり、IDとして一致を見る)と、この`uuid`の両方がある。別のものであり、`id`は`uuid`に置き換わらない。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/ghost/descript-txt/metainfo.md](descript/ghost/descript-txt/metainfo.md)
- [descript/ghost/descript-txt/githubrepo.md](descript/ghost/descript-txt/githubrepo.md)
- [descript/ghost/descript-txt/homeurl.md](descript/ghost/descript-txt/homeurl.md)
- [descript/ghost/descript-txt/uuid_base.md](descript/ghost/descript-txt/uuid_base.md)
- [list/propertysystem/property-system/ghostlist.md](list/propertysystem/property-system/ghostlist.md)
- [list/propertysystem/property-system/balloonlist.md](list/propertysystem/property-system/balloonlist.md)
- [list/propertysystem/property-system/activeghostlist.md](list/propertysystem/property-system/activeghostlist.md)
- [spec/sstp/req_res.md](spec/sstp/req_res.md)
- [spec/sstp/method_send.md](spec/sstp/method_send.md)

- 目次: list/propertysystem/property-system/general-property/index.md

---

## username

<!-- source: list/propertysystem/property-system/general-property/username.md -->
**カテゴリ:** プロパティシステム \> 汎用プロパティ名

**分類:** プロパティシステム

**対応:** SSP

### 書式

`username`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

対象のusername(呼ばれ方)。同時起動している場合、かつ相手がusernameの取得に対応している場合のみ取得できる。 SSP 2.3.51以降。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/general-property/index.md

---

## shiori.変数名

<!-- source: list/propertysystem/property-system/general-property/shiori.md -->
**カテゴリ:** プロパティシステム \> 汎用プロパティ名

**分類:** プロパティシステム

**対応:** CROW

### 書式

`shiori.変数名`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

対象のゴーストのSHIORI。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/general-property/index.md

---

## index

<!-- source: list/propertysystem/property-system/general-property/index-item.md -->
**カテゴリ:** プロパティシステム \> 汎用プロパティ名

**分類:** プロパティシステム

**対応:** SSP / CROW

### 書式

`index`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

対象のリスト内の位置。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/general-property/index.md

---

## menu

<!-- source: list/propertysystem/property-system/general-property/menu.md -->
**カテゴリ:** プロパティシステム \> 汎用プロパティ名

**分類:** プロパティシステム

**対応:** SSP

### 書式

`menu`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

（currentghost.shelllistのみ有効）対象シェルの、シェル変更メニューでの、項目非表示状態。<br />
非表示設定時hidden、さもなくば空<br />
*\[SET有効\]*初期値はshell側descript.txtの「menu」

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/general-property/index.md

---

## sakura.bind.menu

<!-- source: list/propertysystem/property-system/general-property/sakura.bind.menu.md -->
**カテゴリ:** プロパティシステム \> 汎用プロパティ名

**分類:** プロパティシステム

**対応:** SSP

### 書式

`sakura.bind.menu`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

（currentghostのみ有効）対象シェルの本体側スコープの着せ替えのメニューでの、項目非表示状態。<br />
非表示設定時hidden、自動列挙モードはauto、さもなくばnone<br />
*\[SET有効\]*初期値はshell側descript.txtの[sakura.menu](../../../../descript/shell/descript-txt/sakura.menu.md)

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell/descript-txt/sakura.menu.md](descript/shell/descript-txt/sakura.menu.md)

- 目次: list/propertysystem/property-system/general-property/index.md

---

## kero.bind.menu

<!-- source: list/propertysystem/property-system/general-property/kero.bind.menu.md -->
**カテゴリ:** プロパティシステム \> 汎用プロパティ名

**分類:** プロパティシステム

**対応:** SSP

### 書式

`kero.bind.menu`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

（currentghostのみ有効）対象シェルの相方側スコープの着せ替えのメニューでの、項目非表示状態。<br />
非表示設定時hidden、自動列挙モードはauto、さもなくばnone<br />
*\[SET有効\]*初期値はshell側descript.txtの[kero\*.menu](../../../../descript/shell/descript-txt/kero.menu.md)

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell/descript-txt/kero.menu.md](descript/shell/descript-txt/kero.menu.md)

- 目次: list/propertysystem/property-system/general-property/index.md

---

## char\*.bind.menu

<!-- source: list/propertysystem/property-system/general-property/char-star-.bind.menu.md -->
**カテゴリ:** プロパティシステム \> 汎用プロパティ名

**分類:** プロパティシステム

**対応:** SSP

### 書式

`char\*.bind.menu`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

（currentghostのみ有効）対象シェルの\*番スコープの着せ替えのメニューでの、項目非表示状態。<br />
非表示設定時hidden、自動列挙モードはauto、さもなくばnone<br />
*\[SET有効\]*初期値はshell側descript.txtの[char\*.menu](../../../../descript/shell/descript-txt/char-star-.menu.md)

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell/descript-txt/char-star-.menu.md](descript/shell/descript-txt/char-star-.menu.md)

- 目次: list/propertysystem/property-system/general-property/index.md

---

## name

<!-- source: list/propertysystem/property-system/sound-property/sound.name.md -->
**カテゴリ:** プロパティシステム \> サウンドプロパティ名

**分類:** プロパティシステム

**対応:** SSP 2.8.72

### 書式

`name`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

対象のメディアの要素名。`\![sound,play,～]`などで指定したファイル名/パス/URLそのもの。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/sound-property/index.md

---

## path

<!-- source: list/propertysystem/property-system/sound-property/sound.path.md -->
**カテゴリ:** プロパティシステム \> サウンドプロパティ名

**分類:** プロパティシステム

**対応:** SSP 2.8.72

### 書式

`path`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

対象のメディアの解決後のフルパス。URL指定の場合はURLそのもの。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/sound-property/index.md

---

## id

<!-- source: list/propertysystem/property-system/sound-property/sound.id.md -->
**カテゴリ:** プロパティシステム \> サウンドプロパティ名

**分類:** プロパティシステム

**対応:** SSP 2.8.72

### 書式

`id`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

対象のメディアに割り当てられたプロセス内で一意の識別番号。<br />
同じメディアを指し続けているかどうかの確認に使える。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/sound-property/index.md

---

## position

<!-- source: list/propertysystem/property-system/sound-property/sound.position.md -->
**カテゴリ:** プロパティシステム \> サウンドプロパティ名

**分類:** プロパティシステム

**対応:** SSP 2.8.72

### 書式

`position`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

対象のメディアの現在の再生位置。ミリ秒。<br />
位置を取得できない実装・フォーマットの場合は-1。<br />
*\[SET有効\]*SETすると[`\![sound,option,～]`](../../../sakura-script/sound/bang-sound-option.md)の[--seektime=](../../../sakura-script/sound/bang-sound-option.note.md)と同じ効果。<br />
値の書式も--seektime=と同じで、「:」を含まない場合はミリ秒単位の整数、「:」を含む場合は\[\[時:\]分:\]秒\[.ミリ秒\]として解釈する。頭に@をつけると現在の再生位置からの相対指定となり、負の値も指定できる（例：@-5000で5秒巻き戻し）。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/sakura-script/sound/bang-sound-option.md](list/sakura-script/sound/bang-sound-option.md)
- [list/sakura-script/sound/bang-sound-option.note.md](list/sakura-script/sound/bang-sound-option.note.md)

- 目次: list/propertysystem/property-system/sound-property/index.md

---

## duration

<!-- source: list/propertysystem/property-system/sound-property/sound.duration.md -->
**カテゴリ:** プロパティシステム \> サウンドプロパティ名

**分類:** プロパティシステム

**対応:** SSP 2.8.72

### 書式

`duration`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

対象のメディア全体の長さ。ミリ秒。<br />
長さを取得できない実装・フォーマットの場合は-1。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/sound-property/index.md

---

## playing

<!-- source: list/propertysystem/property-system/sound-property/sound.playing.md -->
**カテゴリ:** プロパティシステム \> サウンドプロパティ名

**分類:** プロパティシステム

**対応:** SSP 2.8.72

### 書式

`playing`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

対象のメディアが再生中なら1、さもなくば0。<br />
一時停止中も1のままなので、必要なら[pause](sound.pause.md)と併用する。<br />
*\[SET有効\]*1をSETすると[`\![sound,play,～]`](../../../sakura-script/sound/bang-sound-play.md)、0をSETすると[`\![sound,stop,～]`](../../../sakura-script/sound/bang-sound-stop.md)と同じ効果。<br />
1をSETして再生を開始する場合、対象のメディアの現在のループ指定などはそのまま維持される。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/propertysystem/property-system/sound-property/sound.pause.md](list/propertysystem/property-system/sound-property/sound.pause.md)
- [list/sakura-script/sound/bang-sound-play.md](list/sakura-script/sound/bang-sound-play.md)
- [list/sakura-script/sound/bang-sound-stop.md](list/sakura-script/sound/bang-sound-stop.md)

- 目次: list/propertysystem/property-system/sound-property/index.md

---

## pause

<!-- source: list/propertysystem/property-system/sound-property/sound.pause.md -->
**カテゴリ:** プロパティシステム \> サウンドプロパティ名

**分類:** プロパティシステム

**対応:** SSP 2.8.72

### 書式

`pause`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

対象のメディアが一時停止中なら1、さもなくば0。<br />
*\[SET有効\]*1をSETすると[`\![sound,pause,～]`](../../../sakura-script/sound/bang-sound-pause.md)、0をSETすると[`\![sound,resume,～]`](../../../sakura-script/sound/bang-sound-resume.md)と同じ効果。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/sakura-script/sound/bang-sound-pause.md](list/sakura-script/sound/bang-sound-pause.md)
- [list/sakura-script/sound/bang-sound-resume.md](list/sakura-script/sound/bang-sound-resume.md)

- 目次: list/propertysystem/property-system/sound-property/index.md

---

## preload

<!-- source: list/propertysystem/property-system/sound-property/sound.preload.md -->
**カテゴリ:** プロパティシステム \> サウンドプロパティ名

**分類:** プロパティシステム

**対応:** SSP 2.8.72

### 書式

`preload`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

対象のメディアが`\![sound,preload]`で開かれたものなら1、さもなくば0。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/sound-property/index.md

---

## loop

<!-- source: list/propertysystem/property-system/sound-property/sound.loop.md -->
**カテゴリ:** プロパティシステム \> サウンドプロパティ名

**分類:** プロパティシステム

**対応:** SSP 2.8.72

### 書式

`loop`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

対象のメディアがループ再生指定（`\![sound,loop]`）なら1、さもなくば0。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/sound-property/index.md

---

## error

<!-- source: list/propertysystem/property-system/sound-property/sound.error.md -->
**カテゴリ:** プロパティシステム \> サウンドプロパティ名

**分類:** プロパティシステム

**対応:** SSP 2.8.72

### 書式

`error`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

対象のメディアで直近に発生したエラーメッセージ。エラーがなければ空文字列。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/sound-property/index.md

---

## meta.title

<!-- source: list/propertysystem/property-system/sound-property/sound.meta.title.md -->
**カテゴリ:** プロパティシステム \> サウンドプロパティ名

**分類:** プロパティシステム

**対応:** SSP 2.8.73

### 書式

`meta.title`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

対象のメディアのタグに記録された曲名（タイトル）。<br />
タグが無い場合や取得できない場合の挙動は[こちら](sound.meta.artwork.note.md)。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/propertysystem/property-system/sound-property/sound.meta.artwork.note.md](list/propertysystem/property-system/sound-property/sound.meta.artwork.note.md)

- 目次: list/propertysystem/property-system/sound-property/index.md

---

## meta.artist

<!-- source: list/propertysystem/property-system/sound-property/sound.meta.artist.md -->
**カテゴリ:** プロパティシステム \> サウンドプロパティ名

**分類:** プロパティシステム

**対応:** SSP 2.8.73

### 書式

`meta.artist`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

対象のメディアのタグに記録されたアーティスト名。<br />
複数記録されている場合は「; 」（セミコロンと半角空白）区切りで連結される。<br />
タグが無い場合や取得できない場合の挙動は[こちら](sound.meta.artwork.note.md)。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/propertysystem/property-system/sound-property/sound.meta.artwork.note.md](list/propertysystem/property-system/sound-property/sound.meta.artwork.note.md)

- 目次: list/propertysystem/property-system/sound-property/index.md

---

## meta.albumartist

<!-- source: list/propertysystem/property-system/sound-property/sound.meta.albumartist.md -->
**カテゴリ:** プロパティシステム \> サウンドプロパティ名

**分類:** プロパティシステム

**対応:** SSP 2.8.73

### 書式

`meta.albumartist`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

対象のメディアのタグに記録されたアルバムアーティスト名。<br />
複数記録されている場合は「; 」（セミコロンと半角空白）区切りで連結される。<br />
タグが無い場合や取得できない場合の挙動は[こちら](sound.meta.artwork.note.md)。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/propertysystem/property-system/sound-property/sound.meta.artwork.note.md](list/propertysystem/property-system/sound-property/sound.meta.artwork.note.md)

- 目次: list/propertysystem/property-system/sound-property/index.md

---

## meta.album

<!-- source: list/propertysystem/property-system/sound-property/sound.meta.album.md -->
**カテゴリ:** プロパティシステム \> サウンドプロパティ名

**分類:** プロパティシステム

**対応:** SSP 2.8.73

### 書式

`meta.album`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

対象のメディアのタグに記録されたアルバム名。<br />
タグが無い場合や取得できない場合の挙動は[こちら](sound.meta.artwork.note.md)。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/propertysystem/property-system/sound-property/sound.meta.artwork.note.md](list/propertysystem/property-system/sound-property/sound.meta.artwork.note.md)

- 目次: list/propertysystem/property-system/sound-property/index.md

---

## meta.genre

<!-- source: list/propertysystem/property-system/sound-property/sound.meta.genre.md -->
**カテゴリ:** プロパティシステム \> サウンドプロパティ名

**分類:** プロパティシステム

**対応:** SSP 2.8.73

### 書式

`meta.genre`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

対象のメディアのタグに記録されたジャンル。<br />
複数記録されている場合は「; 」（セミコロンと半角空白）区切りで連結される。<br />
タグが無い場合や取得できない場合の挙動は[こちら](sound.meta.artwork.note.md)。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/propertysystem/property-system/sound-property/sound.meta.artwork.note.md](list/propertysystem/property-system/sound-property/sound.meta.artwork.note.md)

- 目次: list/propertysystem/property-system/sound-property/index.md

---

## meta.year

<!-- source: list/propertysystem/property-system/sound-property/sound.meta.year.md -->
**カテゴリ:** プロパティシステム \> サウンドプロパティ名

**分類:** プロパティシステム

**対応:** SSP 2.8.73

### 書式

`meta.year`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

対象のメディアのタグに記録された年（西暦）。<br />
タグが無い場合や取得できない場合の挙動は[こちら](sound.meta.artwork.note.md)。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/propertysystem/property-system/sound-property/sound.meta.artwork.note.md](list/propertysystem/property-system/sound-property/sound.meta.artwork.note.md)

- 目次: list/propertysystem/property-system/sound-property/index.md

---

## meta.track

<!-- source: list/propertysystem/property-system/sound-property/sound.meta.track.md -->
**カテゴリ:** プロパティシステム \> サウンドプロパティ名

**分類:** プロパティシステム

**対応:** SSP 2.8.73

### 書式

`meta.track`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

対象のメディアのタグに記録されたトラック番号。<br />
タグが無い場合や取得できない場合の挙動は[こちら](sound.meta.artwork.note.md)。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/propertysystem/property-system/sound-property/sound.meta.artwork.note.md](list/propertysystem/property-system/sound-property/sound.meta.artwork.note.md)

- 目次: list/propertysystem/property-system/sound-property/index.md

---

## meta.artwork

<!-- source: list/propertysystem/property-system/sound-property/sound.meta.artwork.md -->
**カテゴリ:** プロパティシステム \> サウンドプロパティ名

**分類:** プロパティシステム

**対応:** SSP 2.8.73

### 書式

`meta.artwork`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

対象のメディアのアルバムアートワークの画像ファイルパス。<br />
\[2.9.32\] ID3の画像、FLACのPICTUREブロック、Ogg（Vorbis / Opus）のMETADATA_BLOCK_PICTUREは、SSPが自分で取り出す。複数あれば表紙（フロントカバー）を優先し、表紙が無ければ最初の1枚を使う。それ以外の形式（MP4など）はOSから取得する。<br />
タグが無い場合や取得できない場合の挙動は[こちら](sound.meta.artwork.note.md)。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/propertysystem/property-system/sound-property/sound.meta.artwork.note.md](list/propertysystem/property-system/sound-property/sound.meta.artwork.note.md)

- 目次: list/propertysystem/property-system/sound-property/index.md

---

## サウンドプロパティのメタデータ（meta.～）について \[2.8.73\]

<!-- source: list/propertysystem/property-system/sound-property/sound.meta.artwork.note.md -->
**分類:** プロパティシステム

### 書式

`サウンドプロパティのメタデータ（meta.～）について \[2.8.73\]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `2.8.73\`

各要素の意味は「説明」を参照してください。

### 説明

meta.で始まるサウンドプロパティは、メディアファイルに埋め込まれたタグ情報（ID3、Vorbis Comment、MP4のメタデータatom、ASFの属性など）を取得する。すべて読み取り専用。

**タグが存在しない場合や、何らかの理由で取得できなかった場合は、そのプロパティ自体が存在しないものとして扱われる。**[error](sound.error.md)のように空文字列が返るのではなく、プロパティの参照自体が失敗する点に注意（存在しないプロパティ名を指定した場合と同じ挙動になる）。タグの有無が不定のメディアを扱う場合は、この前提でスクリプトを書くこと。

なおタグを持たないフォーマットでは、当然ながらすべてのmeta.プロパティが取得失敗となる。

\[2.9.32\] MP3などのID3（v1 / v2.2 / v2.3 / v2.4）、FLAC・Ogg Vorbis・Opusのコメント、WAV・AVIのINFO（WAVのid3チャンクを含む）のタグは、OSに頼らずSSPが自分で読む。OSが読み誤る場合（OSの標準の文字コードで解釈してしまうShift_JISやISO-8859-1のタグ、unsynchronisationや拡張ヘッダの付いたID3v2、ID3v2.2、WAVのタグなど）も読める。SSPが読めなかった項目と、それ以外の形式（MP4・WMAなど）は、従来どおりOSから取得する。<br />
文字コードの指定が無いタグ（ID3v1、ID3v2のISO-8859-1、WAV・AVIのINFO）は、SSPが UTF-8 → Shift_JIS → OSの標準の文字コード の順に推定する。推定なので、特に日本語以外のOSでは、西欧語と日本語の取り違えが起きうる。<br />
取得は項目ごとに、まずSSPが読み、読めなかった項目だけをOSやメディアの再生用の部品から補うようになった。そのため、あるタグで一部の項目だけが取れても、残りの項目はOSやメディアの再生用の部品から補われることがある（その結果、アルバムアーティストが無いタグで、アーティストと同じ値が補われる環境がある）。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/propertysystem/property-system/sound-property/sound.error.md](list/propertysystem/property-system/sound-property/sound.error.md)

- 目次: list/propertysystem/property-system/sound-property/index.md

---

## サウンドプロパティの書き込みについて \[2.8.72\]

<!-- source: list/propertysystem/property-system/sound-property/sound.pause.note.md -->
**分類:** プロパティシステム

### 書式

`サウンドプロパティの書き込みについて \[2.8.72\]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `2.8.72\`

各要素の意味は「説明」を参照してください。

### 説明

サウンドプロパティのうち[position](sound.position.md)・[playing](sound.playing.md)・[pause](sound.pause.md)は[`\![set,property,～]`](../../../sakura-script/property-system-operation/bang-set-property.md)による書き込みに対応する。それ以外のサウンドプロパティは読み取り専用。

書き込みは対応するさくらスクリプトのタグと同じ処理に変換して実行される。したがってタグを直接書いた場合とまったく同じ結果になり、指定が無効な場合（既に停止しているメディアにpauseを書き込んだ場合など）もタグと同様に何も起こらない。

変換されるタグは要素名で対象を指定するため、同じ要素名のメディアが複数ある場合は[index(ID)](../currentghost.sound.index-ID.md)で対象を指定しても、書き込みは要素名が一致する最も新しいメディアに対して行われる。読み取りとは対象が異なる場合があることに注意。

また書き込みは非同期に実行されるため、書き込んだ直後に同じプロパティを読み取っても結果がまだ反映されていない場合がある。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/propertysystem/property-system/sound-property/sound.position.md](list/propertysystem/property-system/sound-property/sound.position.md)
- [list/propertysystem/property-system/sound-property/sound.playing.md](list/propertysystem/property-system/sound-property/sound.playing.md)
- [list/propertysystem/property-system/sound-property/sound.pause.md](list/propertysystem/property-system/sound-property/sound.pause.md)
- [list/sakura-script/property-system-operation/bang-set-property.md](list/sakura-script/property-system-operation/bang-set-property.md)
- [list/propertysystem/property-system/currentghost.sound.index-ID.md](list/propertysystem/property-system/currentghost.sound.index-ID.md)

- 目次: list/propertysystem/property-system/sound-property/index.md

---

## system.disk.index(ID).(キー)

<!-- source: list/propertysystem/property-system/system.disk.index.md -->
**カテゴリ:** プロパティシステム

**分類:** プロパティシステム

**対応:** SSP 2.8.17

### 書式

`system.disk.index(ID).(キー)`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

ID番目（0始まり）のドライブの情報。IDの範囲は0から system.disk.count - 1 まで。(キー)に入る文字列は以下の通り。

- **mountpoint**: Windowsではドライブレター（末尾の「\\」を除いたもの）、他OSではマウントポイント。例： C: /home
- **type**: ドライブの種類。fixed（固定ディスク）、removable（リムーバブルディスク）、network（ネットワークドライブ）、optical（光学ドライブ）、ram（RAMディスク）、unknown（不明）のいずれか。
- **total**: ドライブの総容量（MB）。容量を取得できない場合（メディア未挿入等）は-1。
- **free**: ドライブの空き容量（MB）。容量を取得できない場合（メディア未挿入等）は-1。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/propertysystem/property-system/index.md

---

