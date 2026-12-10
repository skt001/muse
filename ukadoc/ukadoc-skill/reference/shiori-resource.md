# SHIORI Resource

出典: UKADOC project「UKADOC」 https://ukatech.shillest.net/ukadoc-spec/ (各ページの Markdown 原稿)。ライセンスは CC BY 4.0 https://creativecommons.org/licenses/by/4.0/deed.ja です。原著作者は UKADOC project です。

原稿範囲: `list/shiori-resource/`（162 項目）。項目は原稿の目次順です。各項目の末尾に原稿パスを示すコメントがあります。

## SHIORI Resource

<!-- source: list/shiori-resource/caption_shioriresource.md -->
**分類:** SHIORI Resource

### 書式

`SHIORI Resource`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

SHIORI Resourceは、旧プロトコル[SHIORI/2.5](http://usada.sakura.vg/contents/shiori.html#shiori25)において、オーナードローメニューの表示やhomeurlなどの*単純な文字列情報を取得するためのリクエスト*として定義されたものが元になっています。<br />
この仕様によって、そうした情報をゴースト側の状態に応じて制御することができます。

SHIORI/3.0以降では、旧仕様の整理の結果通常のSHIORI Eventと実装上明確には区別されていません。

通常のSHIORI Eventと異なる特徴として、戻り値はさくらスクリプトでなく単なる（短い）テキスト（bool値様の物含む）として扱われることが挙げられます。またリクエストIDは「On」から始まらず、英字は小文字で表記されます。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/index.md

---

## version

<!-- source: list/shiori-resource/shiori/version.md -->
**カテゴリ:** SHIORI情報

**分類:** SHIORI Resource

**対応:** Materia / SSP / CROW

### 書式

`version`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

SHIORIのロード直後に発生。<br />
SHIORIはこのイベントに対し、SHIORIのバージョン情報を返却する（*SHIORIプロトコルのバージョンではない*）。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/shiori/index.md

---

## craftman

<!-- source: list/shiori-resource/shiori/craftman.md -->
**カテゴリ:** SHIORI情報

**分類:** SHIORI Resource

**対応:** Materia / SSP / CROW

### 書式

`craftman`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

SHIORIのロード直後に発生。<br />
SHIORIはこのイベントに対し、SHIORIの作者名を返却する。使用できるのは7ビット文字のみ。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/shiori/index.md

---

## craftmanw

<!-- source: list/shiori-resource/shiori/craftmanw.md -->
**カテゴリ:** SHIORI情報

**分類:** SHIORI Resource

**対応:** Materia / SSP / CROW

### 書式

`craftmanw`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

SHIORIのロード直後に発生。<br />
SHIORIはこのイベントに対し、SHIORIの作者名を返却する。7ビット文字に加え8ビット文字およびデフォルトエンコーディングのマルチバイト文字も使用可能。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/shiori/index.md

---

## name

<!-- source: list/shiori-resource/shiori/name.md -->
**カテゴリ:** SHIORI情報

**分類:** SHIORI Resource

**対応:** Materia / SSP / CROW

### 書式

`name`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

SHIORIのロード直後に発生。<br />
SHIORIはこのイベントに対し、SHIORIの名前を返却する（*ゴースト名ではない*）。使用できるのは7ビット文字のみ。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/shiori/index.md

---

## log_path

<!-- source: list/shiori-resource/shiori/log_path.md -->
**カテゴリ:** SHIORI情報

**分類:** SHIORI Resource

**対応:** SSP

### 書式

`log_path`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

開発者用パレットの「開く」を操作した際に発生。SHIORIログファイルまでのフルパスを返す。<br />
[SHIORI Event : enable_log](../../shiori-event/notify/enable_log.md) も参照。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event/notify/enable_log.md](list/shiori-event/notify/enable_log.md)

- 目次: list/shiori-resource/shiori/index.md

---

## homeurl

<!-- source: list/shiori-resource/ghost/homeurl.md -->
**カテゴリ:** ゴースト情報

**分類:** SHIORI Resource

**対応:** Materia / SSP / CROW / Ninix

### 書式

`homeurl`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

ネットワーク更新用ファイルの位置。<br />
何かSHIORIに重大な不具合が生じた際のバックアップ用に[descript.txtにも書ける](../../../descript/ghost/descript-txt/homeurl.md)。<br />
どちらの記述が優先されるかはdescript.txtの説明を参照。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/ghost/descript-txt/homeurl.md](descript/ghost/descript-txt/homeurl.md)

- 目次: list/shiori-resource/ghost/index.md

---

## useorigin1

<!-- source: list/shiori-resource/ghost/useorigin1.md -->
**カテゴリ:** ゴースト情報

**分類:** SHIORI Resource

**対応:** SSP / CROW

### 書式

`useorigin1`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

ネットワーク更新時のファイル数の開始数値。<br />
1でファイル数1から開始、0でMATERIAと同じ0から開始。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ghost/index.md

---

## username

<!-- source: list/shiori-resource/ghost/username.md -->
**カテゴリ:** ゴースト情報

**分類:** SHIORI Resource

**対応:** Materia / SSP / CROW / Ninix

### 書式

`username`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

ユーザーの名称。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ghost/index.md

---

## sakura.defaultx

<!-- source: list/shiori-resource/ghost/sakura.defaultx.md -->
**カテゴリ:** ゴースト情報

**分類:** SHIORI Resource

**対応:** SSP

### 書式

`sakura.defaultx`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

本体側(`\0`)の既定位置のX座標。サーフェスの基準点(通常はサーフェスの中央下)をこの位置に置く。<br />
既定位置は、表示位置の記憶が無いとき(初回起動時や、表示位置を初期化したときなど)に使われる。どれも指定しなければ、プライマリモニタの作業領域の右下に置かれる。<br />
値の単位はピクセルで、プライマリモニタの左上を原点とするスクリーン座標(マルチモニタの場合は仮想デスクトップ全体での位置)。<br />
負の値は、プライマリモニタの作業領域の右端からの距離になる。-0は右端そのもの。\[2.9.13\]<br />
プライマリモニタより左にあるモニタを指すなど、負の座標そのものを指定したいときは、--100のように-を2つ重ねる(この例はX座標-100)。\[2.9.13\]<br />
同じ軸に[sakura.defaultleft](sakura.defaultleft.md)も指定されている場合は、こちら(defaultx)が優先される。<br />
[ゴースト](../../../descript/shell/descript-txt/sakura.defaultx.md)・[シェル](../../../descript/shell/descript-txt/sakura.defaultx.md)のdescript.txtにも同じ項目を書ける\[2.9.13\]。SHIORIリソースのほうが優先される。<br />
デスクトップの左端/右端に沿って表示する設定のときは、X座標はその設定で決まるため無効。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-resource/ghost/sakura.defaultleft.md](list/shiori-resource/ghost/sakura.defaultleft.md)
- [descript/shell/descript-txt/sakura.defaultx.md](descript/shell/descript-txt/sakura.defaultx.md)

- 目次: list/shiori-resource/ghost/index.md

---

## kero.defaultx

<!-- source: list/shiori-resource/ghost/kero.defaultx.md -->
**カテゴリ:** ゴースト情報

**分類:** SHIORI Resource

**対応:** SSP

### 書式

`kero.defaultx`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

相方側(`\1`)の既定位置のX座標。書式と意味は[sakura.defaultx](sakura.defaultx.md)と同様。<br />
どれも指定しなければ、本体側の左隣に置かれる。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-resource/ghost/sakura.defaultx.md](list/shiori-resource/ghost/sakura.defaultx.md)

- 目次: list/shiori-resource/ghost/index.md

---

## char\*.defaultx

<!-- source: list/shiori-resource/ghost/char-star-.defaultx.md -->
**カテゴリ:** ゴースト情報

**分類:** SHIORI Resource

**対応:** SSP

### 書式

`char\*.defaultx`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

\*番目のキャラクター(`\p[*]`)の既定位置のX座標。書式と意味は[sakura.defaultx](sakura.defaultx.md)と同様。<br />
主に3人目以降(char2以降)に使う。char0・char1は、sakura・keroの指定が無いときに使われる。<br />
どれも指定しなければ、1つ前のキャラクターの左隣に置かれる。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-resource/ghost/sakura.defaultx.md](list/shiori-resource/ghost/sakura.defaultx.md)

- 目次: list/shiori-resource/ghost/index.md

---

## sakura.defaulty

<!-- source: list/shiori-resource/ghost/sakura.defaulty.md -->
**カテゴリ:** ゴースト情報

**分類:** SHIORI Resource

**対応:** SSP

### 書式

`sakura.defaulty`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

本体側(`\0`)の既定位置のY座標。サーフェスの基準点(通常はサーフェスの中央下)をこの位置に置く。<br />
既定位置が使われる場面と、値の単位・座標系は[sakura.defaultx](sakura.defaultx.md)と同じ。<br />
負の値は、プライマリモニタの作業領域の下端からの距離になる。-0は下端そのもの。ここでの下端は、SSPの設定の「デスクトップ下端オフセット」の分だけ上にずらした位置。\[2.9.13\]<br />
-を2つ重ねると負の座標そのものになる(--100はY座標-100)。\[2.9.13\]<br />
同じ軸に[sakura.defaulttop](sakura.defaulttop.md)も指定されている場合は、こちら(defaulty)が優先される。<br />
[ゴースト](../../../descript/shell/descript-txt/sakura.defaulty.md)・[シェル](../../../descript/shell/descript-txt/sakura.defaulty.md)のdescript.txtにも同じ項目を書ける\[2.9.13\]。SHIORIリソースのほうが優先される。<br />
デスクトップの上端/下端に沿って表示する設定のときは、Y座標はその設定で決まるため無効(自由移動モードなどのときに有効)。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-resource/ghost/sakura.defaultx.md](list/shiori-resource/ghost/sakura.defaultx.md)
- [list/shiori-resource/ghost/sakura.defaulttop.md](list/shiori-resource/ghost/sakura.defaulttop.md)
- [descript/shell/descript-txt/sakura.defaulty.md](descript/shell/descript-txt/sakura.defaulty.md)

- 目次: list/shiori-resource/ghost/index.md

---

## kero.defaulty

<!-- source: list/shiori-resource/ghost/kero.defaulty.md -->
**カテゴリ:** ゴースト情報

**分類:** SHIORI Resource

**対応:** SSP

### 書式

`kero.defaulty`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

相方側(`\1`)の既定位置のY座標。書式と意味は[sakura.defaulty](sakura.defaulty.md)と同様。<br />
どれも指定しなければ、本体側と同じ高さに置かれる。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-resource/ghost/sakura.defaulty.md](list/shiori-resource/ghost/sakura.defaulty.md)

- 目次: list/shiori-resource/ghost/index.md

---

## char\*.defaulty

<!-- source: list/shiori-resource/ghost/char-star-.defaulty.md -->
**カテゴリ:** ゴースト情報

**分類:** SHIORI Resource

**対応:** SSP

### 書式

`char\*.defaulty`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

\*番目のキャラクター(`\p[*]`)の既定位置のY座標。書式と意味は[sakura.defaulty](sakura.defaulty.md)と同様。<br />
char0・char1は、sakura・keroの指定が無いときに使われる。<br />
どれも指定しなければ、1つ前のキャラクターと同じ高さに置かれる。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-resource/ghost/sakura.defaulty.md](list/shiori-resource/ghost/sakura.defaulty.md)

- 目次: list/shiori-resource/ghost/index.md

---

## sakura.defaultleft

<!-- source: list/shiori-resource/ghost/sakura.defaultleft.md -->
**カテゴリ:** ゴースト情報

**分類:** SHIORI Resource

**対応:** Materia / SSP / CROW

### 書式

`sakura.defaultleft`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

本体側(`\0`)の既定位置のX座標。キャラクターウィンドウの左端をこの位置に置く。<br />
既定位置が使われる場面と、値の単位・座標系・無効になる条件は[sakura.defaultx](sakura.defaultx.md)と同じ。[sakura.defaultx](sakura.defaultx.md)も指定されている場合はそちらが優先される。<br />
負の値は、プライマリモニタの作業領域の右端から、キャラクターの右端までの距離になる。-0で右端にぴったり付く。サーフェスの幅を気にせず、画面右端からの余白として指定できる。\[2.9.13\]<br />
-を2つ重ねると負の座標そのものになる(--100はX座標-100)。\[2.9.13\]<br />
[ゴースト](../../../descript/shell/descript-txt/sakura.defaultleft.md)・[シェル](../../../descript/shell/descript-txt/sakura.defaultleft.md)のdescript.txtにも同じ項目を書ける。SHIORIリソースのほうが優先される。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-resource/ghost/sakura.defaultx.md](list/shiori-resource/ghost/sakura.defaultx.md)
- [descript/shell/descript-txt/sakura.defaultleft.md](descript/shell/descript-txt/sakura.defaultleft.md)

- 目次: list/shiori-resource/ghost/index.md

---

## kero.defaultleft

<!-- source: list/shiori-resource/ghost/kero.defaultleft.md -->
**カテゴリ:** ゴースト情報

**分類:** SHIORI Resource

**対応:** Materia / SSP / CROW

### 書式

`kero.defaultleft`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

相方側(`\1`)の既定位置のX座標。書式と意味は[sakura.defaultleft](sakura.defaultleft.md)と同様。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-resource/ghost/sakura.defaultleft.md](list/shiori-resource/ghost/sakura.defaultleft.md)

- 目次: list/shiori-resource/ghost/index.md

---

## char\*.defaultleft

<!-- source: list/shiori-resource/ghost/char-star-.defaultleft.md -->
**カテゴリ:** ゴースト情報

**分類:** SHIORI Resource

**対応:** Materia / SSP / CROW

### 書式

`char\*.defaultleft`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

\*番目のキャラクター(`\p[*]`)の既定位置のX座標。書式と意味は[sakura.defaultleft](sakura.defaultleft.md)と同様。<br />
char0・char1は、sakura・keroの指定が無いときに使われる。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-resource/ghost/sakura.defaultleft.md](list/shiori-resource/ghost/sakura.defaultleft.md)

- 目次: list/shiori-resource/ghost/index.md

---

## sakura.defaulttop

<!-- source: list/shiori-resource/ghost/sakura.defaulttop.md -->
**カテゴリ:** ゴースト情報

**分類:** SHIORI Resource

**対応:** SSP

### 書式

`sakura.defaulttop`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

本体側(`\0`)の既定位置のY座標。キャラクターウィンドウの上端をこの位置に置く。<br />
既定位置が使われる場面と、値の単位・座標系・無効になる条件は[sakura.defaulty](sakura.defaulty.md)と同じ(自由移動モードなどのときに有効)。[sakura.defaulty](sakura.defaulty.md)も指定されている場合はそちらが優先される。<br />
負の値は、プライマリモニタの作業領域の下端から、キャラクターの下端までの距離になる。-0で下端にぴったり付く。ここでの下端は、SSPの設定の「デスクトップ下端オフセット」の分だけ上にずらした位置。\[2.9.13\]<br />
-を2つ重ねると負の座標そのものになる(--100はY座標-100)。\[2.9.13\]<br />
[ゴースト](../../../descript/shell/descript-txt/sakura.defaulttop.md)・[シェル](../../../descript/shell/descript-txt/sakura.defaulttop.md)のdescript.txtにも同じ項目を書ける。SHIORIリソースのほうが優先される。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-resource/ghost/sakura.defaulty.md](list/shiori-resource/ghost/sakura.defaulty.md)
- [descript/shell/descript-txt/sakura.defaulttop.md](descript/shell/descript-txt/sakura.defaulttop.md)

- 目次: list/shiori-resource/ghost/index.md

---

## kero.defaulttop

<!-- source: list/shiori-resource/ghost/kero.defaulttop.md -->
**カテゴリ:** ゴースト情報

**分類:** SHIORI Resource

**対応:** SSP

### 書式

`kero.defaulttop`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

相方側(`\1`)の既定位置のY座標。書式と意味は[sakura.defaulttop](sakura.defaulttop.md)と同様。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-resource/ghost/sakura.defaulttop.md](list/shiori-resource/ghost/sakura.defaulttop.md)

- 目次: list/shiori-resource/ghost/index.md

---

## char\*.defaulttop

<!-- source: list/shiori-resource/ghost/char-star-.defaulttop.md -->
**カテゴリ:** ゴースト情報

**分類:** SHIORI Resource

**対応:** SSP

### 書式

`char\*.defaulttop`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

\*番目のキャラクター(`\p[*]`)の既定位置のY座標。書式と意味は[sakura.defaulttop](sakura.defaulttop.md)と同様。<br />
char0・char1は、sakura・keroの指定が無いときに使われる。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-resource/ghost/sakura.defaulttop.md](list/shiori-resource/ghost/sakura.defaulttop.md)

- 目次: list/shiori-resource/ghost/index.md

---

## (入力ボックス種類).defaultleft　(入力ボックス種類).defaulttop

<!-- source: list/shiori-resource/ghost/boxname.defaultleft.md -->
**カテゴリ:** ゴースト情報

**分類:** SHIORI Resource

**対応:** SSP

### 書式

`(入力ボックス種類).defaultleft　(入力ボックス種類).defaulttop`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

入力ボックスの初期スクリーンX・Y座標。leftがX、topがY。leftとtopの両方を返したときだけ有効。<br />
ユーザーが入力ボックスを動かした位置を記憶している場合は、そちらが優先される。<br />
負の値は、本体側が表示されているモニタの作業領域の右端/下端から、入力ボックスの右端/下端までの距離になる。-0で右端/下端にぴったり付く。\[2.9.13\]<br />
-を2つ重ねると負の座標そのものになる(--100は座標-100)。\[2.9.13\]<br />
ボックス種類は以下の通り：communicatebox、scriptbox、addressbar、teachbox、dateinput、timeinput、ipinput、sliderinput、passwordinput、inputbox

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ghost/index.md

---

## sakura.recommendsites

<!-- source: list/shiori-resource/ghost/sakura.recommendsites.md -->
**カテゴリ:** ゴースト情報

**分類:** SHIORI Resource

**対応:** Materia / SSP / CROW / Ninix

### 書式

`sakura.recommendsites`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

本体側のおすすめリスト。<br />
値は<br />
項目名1\[バイト値1\]url1\[バイト値1\]バナー画像パス1\[バイト値1\]選択時トークスクリプト1\[バイト値2\]項目名2\[バイト値1\]...<br />
という形式で返す。<br />
ただしその形式への変換はSHIORIが内部的に行っている場合があるので詳しくは各SHIORIの解説を参照。<br />
トークスクリプト部分は単なる文字列ではなくさくらスクリプト。<br />
url部分にurlの変わりにscript:から始まる記述でそのスクリプトが実行される（[`\![raise]`](../../sakura-script/event/bang-raise-r0-r1-r2.md)なども可能）。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/sakura-script/event/bang-raise-r0-r1-r2.md](list/sakura-script/event/bang-raise-r0-r1-r2.md)

- 目次: list/shiori-resource/ghost/index.md

---

## sakura.portalsites

<!-- source: list/shiori-resource/ghost/sakura.portalsites.md -->
**カテゴリ:** ゴースト情報

**分類:** SHIORI Resource

**対応:** Materia / SSP / CROW / Ninix

### 書式

`sakura.portalsites`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

本体側のポータルリスト。<br />
値は<br />
項目名1\[バイト値1\]url1\[バイト値1\]バナー画像パス1\[バイト値1\]選択時トークスクリプト1\[バイト値2\]項目名2\[バイト値1\]...<br />
という形式で返す。<br />
ただしその形式への変換はSHIORIが内部的に行っている場合があるので詳しくは各SHIORIの解説を参照。<br />
トークスクリプト部分は単なる文字列ではなくさくらスクリプト。<br />
url部分にurlの変わりにscript:から始まる記述でそのスクリプトが実行される（[`\![raise]`](../../sakura-script/event/bang-raise-r0-r1-r2.md)なども可能）。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/sakura-script/event/bang-raise-r0-r1-r2.md](list/sakura-script/event/bang-raise-r0-r1-r2.md)

- 目次: list/shiori-resource/ghost/index.md

---

## kero.recommendsites

<!-- source: list/shiori-resource/ghost/kero.recommendsites.md -->
**カテゴリ:** ゴースト情報

**分類:** SHIORI Resource

**対応:** Materia / SSP / CROW / Ninix

### 書式

`kero.recommendsites`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

相方側のおすすめリスト。<br />
値は<br />
項目名1\[バイト値1\]url1\[バイト値1\]バナー画像パス1\[バイト値1\]選択時トークスクリプト1\[バイト値2\]項目名2\[バイト値1\]...<br />
という形式で返す。<br />
ただしその形式への変換はSHIORIが内部的に行っている場合があるので詳しくは各SHIORIの解説を参照。<br />
トークスクリプト部分は単なる文字列ではなくさくらスクリプト。<br />
url部分にurlの変わりにscript:から始まる記述でそのスクリプトが実行される（[`\![raise]`](../../sakura-script/event/bang-raise-r0-r1-r2.md)なども可能）。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/sakura-script/event/bang-raise-r0-r1-r2.md](list/sakura-script/event/bang-raise-r0-r1-r2.md)

- 目次: list/shiori-resource/ghost/index.md

---

## char\*.recommendsites

<!-- source: list/shiori-resource/ghost/char-star-.recommendsites.md -->
**カテゴリ:** ゴースト情報

**分類:** SHIORI Resource

**対応:** SSP

### 書式

`char\*.recommendsites`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

`\p[*]`側のおすすめリスト。<br />
値は<br />
項目名1\[バイト値1\]url1\[バイト値1\]バナー画像パス1\[バイト値1\]選択時トークスクリプト1\[バイト値2\]項目名2\[バイト値1\]...<br />
という形式で返す。<br />
ただしその形式への変換はSHIORIが内部的に行っている場合があるので詳しくは各SHIORIの解説を参照。<br />
トークスクリプト部分は単なる文字列ではなくさくらスクリプト。<br />
url部分にurlの変わりにscript:から始まる記述でそのスクリプトが実行される（[`\![raise]`](../../sakura-script/event/bang-raise-r0-r1-r2.md)なども可能）。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/sakura-script/event/bang-raise-r0-r1-r2.md](list/sakura-script/event/bang-raise-r0-r1-r2.md)

- 目次: list/shiori-resource/ghost/index.md

---

## sakura.recommendbuttoncaption

<!-- source: list/shiori-resource/ghost/sakura.recommendbuttoncaption.md -->
**カテゴリ:** ゴースト情報

**分類:** SHIORI Resource

**対応:** Materia / SSP / CROW

### 書式

`sakura.recommendbuttoncaption`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

本体側のおすすめの名称。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ghost/index.md

---

## sakura.portalbuttoncaption

<!-- source: list/shiori-resource/ghost/sakura.portalbuttoncaption.md -->
**カテゴリ:** ゴースト情報

**分類:** SHIORI Resource

**対応:** Materia / SSP / CROW / Ninix

### 書式

`sakura.portalbuttoncaption`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

本体側のポータルの名称。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ghost/index.md

---

## kero.recommendbuttoncaption

<!-- source: list/shiori-resource/ghost/kero.recommendbuttoncaption.md -->
**カテゴリ:** ゴースト情報

**分類:** SHIORI Resource

**対応:** Materia / SSP / CROW / Ninix

### 書式

`kero.recommendbuttoncaption`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

相方側のおすすめの名称。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ghost/index.md

---

## char\*.recommendbuttoncaption

<!-- source: list/shiori-resource/ghost/char-star-.recommendbuttoncaption.md -->
**カテゴリ:** ゴースト情報

**分類:** SHIORI Resource

**対応:** SSP / Ninix

### 書式

`char\*.recommendbuttoncaption`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

`\p[*]`のおすすめの名称。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ghost/index.md

---

## updatebuttoncaption

<!-- source: list/shiori-resource/ghost/updatebuttoncaption.md -->
**カテゴリ:** ゴースト情報

**分類:** SHIORI Resource

**対応:** Materia / SSP / CROW / Ninix

### 書式

`updatebuttoncaption`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

ネットワーク更新の名称。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ghost/index.md

---

## vanishbuttoncaption

<!-- source: list/shiori-resource/ghost/vanishbuttoncaption.md -->
**カテゴリ:** ゴースト情報

**分類:** SHIORI Resource

**対応:** Materia / SSP / CROW / Ninix

### 書式

`vanishbuttoncaption`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

消滅通告の名称。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ghost/index.md

---

## readmebuttoncaption

<!-- source: list/shiori-resource/ghost/readmebuttoncaption.md -->
**カテゴリ:** ゴースト情報

**分類:** SHIORI Resource

**対応:** Materia / SSP

### 書式

`readmebuttoncaption`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

Read Me!の名称。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ghost/index.md

---

## vanishbuttonvisible

<!-- source: list/shiori-resource/ghost/vanishbuttonvisible.md -->
**カテゴリ:** ゴースト情報

**分類:** SHIORI Resource

**対応:** Materia / SSP / CROW / Ninix

### 書式

`vanishbuttonvisible`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

消滅通告の表示。1で表示、0で非表示。応答がない場合は表示。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ghost/index.md

---

## sakura.popupmenu.visible

<!-- source: list/shiori-resource/ghost/sakura.popupmenu.visible.md -->
**カテゴリ:** ゴースト情報

**分類:** SHIORI Resource

**対応:** SSP / Ninix

### 書式

`sakura.popupmenu.visible`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

本体側のオーナードローメニューの表示。1で表示、0で非表示。応答がない場合は表示。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ghost/index.md

---

## kero.popupmenu.visible

<!-- source: list/shiori-resource/ghost/kero.popupmenu.visible.md -->
**カテゴリ:** ゴースト情報

**分類:** SHIORI Resource

**対応:** SSP / Ninix

### 書式

`kero.popupmenu.visible`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

相方側のオーナードローメニューの表示。1で表示、0で非表示。応答がない場合は表示。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ghost/index.md

---

## char\*.popupmenu.visible

<!-- source: list/shiori-resource/ghost/char-star-.popupmenu.visible.md -->
**カテゴリ:** ゴースト情報

**分類:** SHIORI Resource

**対応:** SSP

### 書式

`char\*.popupmenu.visible`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

`\p[*]`のオーナードローメニューの表示。1で表示、0で非表示。応答がない場合は表示。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ghost/index.md

---

## sakura.popupmenu.type

<!-- source: list/shiori-resource/ghost/sakura.popupmenu.type.md -->
**カテゴリ:** ゴースト情報

**分類:** SHIORI Resource

**対応:** SSP

### 書式

`sakura.popupmenu.type`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

本体側のオーナードローメニューの変更。0で本体側メニュー、1で省略メニュー。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ghost/index.md

---

## kero.popupmenu.type

<!-- source: list/shiori-resource/ghost/kero.popupmenu.type.md -->
**カテゴリ:** ゴースト情報

**分類:** SHIORI Resource

**対応:** SSP

### 書式

`kero.popupmenu.type`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

相方側のオーナードローメニューの変更。0で本体側メニュー、1で省略メニュー。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ghost/index.md

---

## char\*.popupmenu.type

<!-- source: list/shiori-resource/ghost/char-star-.popupmenu.type.md -->
**カテゴリ:** ゴースト情報

**分類:** SHIORI Resource

**対応:** SSP

### 書式

`char\*.popupmenu.type`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

`\p[*]`のオーナードローメニューの変更。0で本体側メニュー、1で省略メニュー。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ghost/index.md

---

## sakura.popupmenu.applybindtoself

<!-- source: list/shiori-resource/ghost/sakura.popupmenu.applybindtoself.md -->
**カテゴリ:** ゴースト情報

**分類:** SHIORI Resource

**対応:** SSP 2.7.26

### 書式

`sakura.popupmenu.applybindtoself`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

オーナードローメニューの種類を変更した時の着せ替えメニューの挙動を変える。<br />
メニューの種類に応じて変える＝0　メニューが所属するスコープ（キャラクターID）の着せ替えを出す＝1<br />
標準設定は1となり、SSP 2.7.25より前の挙動と異なるので、戻したい場合は明示的に0を設定すること。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ghost/index.md

---

## kero.popupmenu.applybindtoself

<!-- source: list/shiori-resource/ghost/kero.popupmenu.applybindtoself.md -->
**カテゴリ:** ゴースト情報

**分類:** SHIORI Resource

**対応:** SSP 2.7.26

### 書式

`kero.popupmenu.applybindtoself`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

オーナードローメニューの種類を変更した時の着せ替えメニューの挙動を変える。<br />
メニューの種類に応じて変える＝0　メニューが所属するスコープ（キャラクターID）の着せ替えを出す＝1<br />
標準設定は1となり、SSP 2.7.25より前の挙動と異なるので、戻したい場合は明示的に0を設定すること。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ghost/index.md

---

## char\*.popupmenu.applybindtoself

<!-- source: list/shiori-resource/ghost/char-star-.popupmenu.applybindtoself.md -->
**カテゴリ:** ゴースト情報

**分類:** SHIORI Resource

**対応:** SSP 2.7.26

### 書式

`char\*.popupmenu.applybindtoself`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

オーナードローメニューの種類を変更した時の着せ替えメニューの挙動を変える。<br />
メニューの種類に応じて変える＝0　メニューが所属するスコープ（キャラクターID）の着せ替えを出す＝1<br />
標準設定は1となり、SSP 2.7.25より前の挙動と異なるので、戻したい場合は明示的に0を設定すること。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ghost/index.md

---

## getaistate

<!-- source: list/shiori-resource/ghost/getaistate.md -->
**カテゴリ:** ゴースト情報

**分類:** SHIORI Resource

**対応:** SSP 2.4.26から小数点以下認識

### 書式

`getaistate`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

AIグラフのSHIORI/3.0版。<br />
ゴースト内部状態(トーク数、好感度など)に関するレーダーチャートを描く。<br />
以下のフォーマットで返す。

グラフ表示値群 \[バイト値1\] グラフラベル群 \[バイト値1\] グラフ加算値群 \[バイト値1\] グラフ最大値群

- **グラフ表示値群**: グラフに表示したい値を半角数値・カンマ区切りで返してください。<br />
  2.4.26から小数点以下可。
- **グラフラベル群(省略可)**: グラフに表示したいラベルをカンマ区切りで返してください。<br />
  省略時：Neuron,NeuronM,NeuronK,NeuronD,NeuronE,Synapse
- **グラフ加算値群(省略可)**: グラフの「加算値」を半角数値・カンマ区切りで返してください。<br />
  2.4.26から小数点以下可。<br />
  加算値とは、学習で増えた値や、直近で変化した値などを強調表示する機能で、グラフ表示値に加算されて表示されます。<br />
  省略時：すべてゼロで非表示
- **グラフ最大値群(省略可)**: グラフの最大値を半角数値・カンマ区切りで返してください。最大値 ≧ (表示値 + 加算値) です。<br />
  2.4.26から小数点以下可。<br />
  省略時：表示値＋加算値を計算しその最大値をすべての要素に設定

例：1250,1500,45,65,19500,4\[b1\]馬力,rpm,km/h,t,kgf,軸\[b1\]100,50,40,0,0,1\[b1\]1350,1550,130,96,20000,8<br />
\[b1\]はバイト値1を示す。<br />
表示結果は以下の通りとなる。<br />
![AI Graph](../../../assets/image/aigraph.png)

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ghost/index.md

---

## getaistateex

<!-- source: list/shiori-resource/ghost/getaistateex.md -->
**カテゴリ:** ゴースト情報

**分類:** SHIORI Resource

**対応:** SSP 2.4.26

### 書式

`getaistateex`

### 引数・Reference

- **Reference0**: 何個目のグラフ用のデータか（ゼロベース）。0、1、2…

### 説明

getaisateの複数指定可能版。Reference0に何個目のグラフ用のデータを要求しているかが渡される(数値は0スタート)。<br />
グラフを2コだけ表示したい場合は、Reference0が0,1の時応答し、2以上なら値なし(204)を返すこと。<br />
フォーマットはgetaistateと同じ。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ghost/index.md

---

## legacyinterface

<!-- source: list/shiori-resource/ghost/legacyinterface.md -->
**カテゴリ:** ゴースト情報

**分類:** SHIORI Resource

**対応:** Materia

### 書式

`legacyinterface`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

右クリックメニュー中の、レガシーインターフェースを使うか否か。<br />
これに 0 を返すと、「ゴースト、シェル、バルーンの各切り替えボタン」が表示されなくなる。<br />
materia582でのみ動作。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ghost/index.md

---

## other_homeurl_override

<!-- source: list/shiori-resource/update/other_homeurl_override.md -->
**カテゴリ:** 更新情報

**分類:** SHIORI Resource

**対応:** SSP 2.5.33

### 書式

`other_homeurl_override`

### 引数・Reference

- **Reference0**: 更新対象の種類(shell,balloon,headline,plugin,languageなど)
- **Reference1**: 更新対象の名前(descript.txtのname)
- **Reference2**: 更新対象の作者名(descript.txtのcraftmanname)
- **Reference3**: 更新対象のフォルダ名。
- **Reference4**: 本来更新に使用すべきだったhomeurl。

### 説明

`\![updateother]`やシェル・バルーン同時更新機能において、更新対象の更新先URL(homeurl)を強制的に置き換える。<br />
置き換える必要がない場合は、204を返すか空文字列とすること。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/update/index.md

---

## menu.sidebar.bitmap.filename

<!-- source: list/shiori-resource/ownerdraw-image/menu.sidebar.bitmap.filename.md -->
**カテゴリ:** オーナードローメニュー画像

**分類:** SHIORI Resource

**対応:** Materia / SSP / CROW / Ninix

### 書式

`menu.sidebar.bitmap.filename`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

サイドバー表示画像ファイル名。SHIORIの位置からの相対パス。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ownerdraw-image/index.md

---

## menu.background.bitmap.filename

<!-- source: list/shiori-resource/ownerdraw-image/menu.background.bitmap.filename.md -->
**カテゴリ:** オーナードローメニュー画像

**分類:** SHIORI Resource

**対応:** Materia / SSP / CROW / Ninix

### 書式

`menu.background.bitmap.filename`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

バックグラウンド表示画像ファイル名。SHIORIの位置からの相対パス。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ownerdraw-image/index.md

---

## menu.foreground.bitmap.filename

<!-- source: list/shiori-resource/ownerdraw-image/menu.foreground.bitmap.filename.md -->
**カテゴリ:** オーナードローメニュー画像

**分類:** SHIORI Resource

**対応:** Materia / SSP / CROW / Ninix

### 書式

`menu.foreground.bitmap.filename`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

フォアグラウンド表示画像ファイル名。SHIORIの位置からの相対パス。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ownerdraw-image/index.md

---

## menu.background.font.color.r

<!-- source: list/shiori-resource/ownerdraw-color/menu.background.font.color.r.md -->
**カテゴリ:** オーナードローメニュー文字色

**分類:** SHIORI Resource

**対応:** Materia / SSP / CROW / Ninix

### 書式

`menu.background.font.color.r`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

バックグラウンド文字色赤(0～255)

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ownerdraw-color/index.md

---

## menu.background.font.color.g

<!-- source: list/shiori-resource/ownerdraw-color/menu.background.font.color.g.md -->
**カテゴリ:** オーナードローメニュー文字色

**分類:** SHIORI Resource

**対応:** Materia / SSP / CROW / Ninix

### 書式

`menu.background.font.color.g`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

バックグラウンド文字色緑(0～255)

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ownerdraw-color/index.md

---

## menu.background.font.color.b

<!-- source: list/shiori-resource/ownerdraw-color/menu.background.font.color.b.md -->
**カテゴリ:** オーナードローメニュー文字色

**分類:** SHIORI Resource

**対応:** Materia / SSP / CROW / Ninix

### 書式

`menu.background.font.color.b`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

バックグラウンド文字色青(0～255)

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ownerdraw-color/index.md

---

## menu.foreground.font.color.r

<!-- source: list/shiori-resource/ownerdraw-color/menu.foreground.font.color.r.md -->
**カテゴリ:** オーナードローメニュー文字色

**分類:** SHIORI Resource

**対応:** Materia / SSP / CROW / Ninix

### 書式

`menu.foreground.font.color.r`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

フォアグラウンド文字色赤(0～255)

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ownerdraw-color/index.md

---

## menu.foreground.font.color.g

<!-- source: list/shiori-resource/ownerdraw-color/menu.foreground.font.color.g.md -->
**カテゴリ:** オーナードローメニュー文字色

**分類:** SHIORI Resource

**対応:** Materia / SSP / CROW / Ninix

### 書式

`menu.foreground.font.color.g`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

フォアグラウンド文字色緑(0～255)

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ownerdraw-color/index.md

---

## menu.foreground.font.color.b

<!-- source: list/shiori-resource/ownerdraw-color/menu.foreground.font.color.b.md -->
**カテゴリ:** オーナードローメニュー文字色

**分類:** SHIORI Resource

**対応:** Materia / SSP / CROW / Ninix

### 書式

`menu.foreground.font.color.b`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

フォアグラウド文字色青(0～255)

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ownerdraw-color/index.md

---

## menu.separator.color.r

<!-- source: list/shiori-resource/ownerdraw-color/menu.separator.color.r.md -->
**カテゴリ:** オーナードローメニュー文字色

**分類:** SHIORI Resource

**対応:** Materia / SSP / CROW

### 書式

`menu.separator.color.r`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

セパレータ色赤(0～255)

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ownerdraw-color/index.md

---

## menu.separator.color.g

<!-- source: list/shiori-resource/ownerdraw-color/menu.separator.color.g.md -->
**カテゴリ:** オーナードローメニュー文字色

**分類:** SHIORI Resource

**対応:** Materia / SSP / CROW

### 書式

`menu.separator.color.g`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

セパレータ色緑(0～255)

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ownerdraw-color/index.md

---

## menu.separator.color.b

<!-- source: list/shiori-resource/ownerdraw-color/menu.separator.color.b.md -->
**カテゴリ:** オーナードローメニュー文字色

**分類:** SHIORI Resource

**対応:** Materia / SSP / CROW

### 書式

`menu.separator.color.b`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

セパレータ色青(0～255)

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ownerdraw-color/index.md

---

## menu.frame.color.r

<!-- source: list/shiori-resource/ownerdraw-color/menu.frame.color.r.md -->
**カテゴリ:** オーナードローメニュー文字色

**分類:** SHIORI Resource

**対応:** SSP 2.5.41

### 書式

`menu.frame.color.r`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

枠の色赤(0～255)

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ownerdraw-color/index.md

---

## menu.frame.color.g

<!-- source: list/shiori-resource/ownerdraw-color/menu.frame.color.g.md -->
**カテゴリ:** オーナードローメニュー文字色

**分類:** SHIORI Resource

**対応:** SSP 2.5.41

### 書式

`menu.frame.color.g`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

枠の色緑(0～255)

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ownerdraw-color/index.md

---

## menu.frame.color.b

<!-- source: list/shiori-resource/ownerdraw-color/menu.frame.color.b.md -->
**カテゴリ:** オーナードローメニュー文字色

**分類:** SHIORI Resource

**対応:** SSP 2.5.41

### 書式

`menu.frame.color.b`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

枠の色青(0～255)

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ownerdraw-color/index.md

---

## menu.disable.font.color.r

<!-- source: list/shiori-resource/ownerdraw-color/menu.disable.font.color.r.md -->
**カテゴリ:** オーナードローメニュー文字色

**分類:** SHIORI Resource

**対応:** Materia / SSP / CROW

### 書式

`menu.disable.font.color.r`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

選択不可文字色赤(0～255)

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ownerdraw-color/index.md

---

## menu.disable.font.color.g

<!-- source: list/shiori-resource/ownerdraw-color/menu.disable.font.color.g.md -->
**カテゴリ:** オーナードローメニュー文字色

**分類:** SHIORI Resource

**対応:** Materia / SSP / CROW

### 書式

`menu.disable.font.color.g`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

選択不可文字色緑(0～255)

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ownerdraw-color/index.md

---

## menu.disable.font.color.b

<!-- source: list/shiori-resource/ownerdraw-color/menu.disable.font.color.b.md -->
**カテゴリ:** オーナードローメニュー文字色

**分類:** SHIORI Resource

**対応:** Materia / SSP / CROW

### 書式

`menu.disable.font.color.b`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

選択不可文字色青(0～255)

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ownerdraw-color/index.md

---

## オーナードローメニュー項目表示

<!-- source: list/shiori-resource/ownerdraw-item-display.md -->
**分類:** SHIORI Resource

**対応:** Materia / SSP / CROW

### 書式

`オーナードローメニュー項目表示`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

以下項目名の「caption」の部分を「visible」に置き換えたものが、それぞれその項目の表示を制御するためのイベントとして存在する。<br />
返却が1なら表示、0なら非表示（クリックできなくなる）。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/index.md

---

## ショートカットキー

<!-- source: list/shiori-resource/ownerdraw-item-name/caption_menushortcut.md -->
**分類:** SHIORI Resource

### 書式

`ショートカットキー`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

以下の項目名を取得するSHIORI Resource系イベントに対して返却する文字列中で、「&○」というような、&に続けた一字があった場合、○に当たる文字のキーがその項目のショートカットキーになります。<br />
例えば[portalrootbutton.caption](portalrootbutton.caption.md)に対して「きほん(&P)」と返すと、オーナードローメニュー展開中にpキーを押した場合にポータルの項目が選択されるようになります（表示上はPに下線が引かれる）。

半角英数・記号が有効です。入力にshiftキーが必要なものも有効ですが、アルファベットの大文字・小文字は区別されません。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-resource/ownerdraw-item-name/portalrootbutton.caption.md](list/shiori-resource/ownerdraw-item-name/portalrootbutton.caption.md)

- 目次: list/shiori-resource/ownerdraw-item-name/index.md

---

## -

<!-- source: list/shiori-resource/ownerdraw-item-name/entry.md -->
**カテゴリ:** オーナードローメニュー項目名

**分類:** SHIORI Resource

**対応:** SSP

### 書式

`-`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

*\[変更不可\]*Languageの名称。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ownerdraw-item-name/index.md

---

## activaterootbutton.caption

<!-- source: list/shiori-resource/ownerdraw-item-name/activaterootbutton.caption.md -->
**カテゴリ:** オーナードローメニュー項目名

**分類:** SHIORI Resource

**対応:** SSP

### 書式

`activaterootbutton.caption`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

手前に出て来るの名称。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ownerdraw-item-name/index.md

---

## addressbarbutton.caption

<!-- source: list/shiori-resource/ownerdraw-item-name/addressbarbutton.caption.md -->
**カテゴリ:** オーナードローメニュー項目名

**分類:** SHIORI Resource

**対応:** SSP

### 書式

`addressbarbutton.caption`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

アドレスバーの名称。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ownerdraw-item-name/index.md

---

## alignrootbutton.caption

<!-- source: list/shiori-resource/ownerdraw-item-name/alignrootbutton.caption.md -->
**カテゴリ:** オーナードローメニュー項目名

**分類:** SHIORI Resource

**対応:** SSP

### 書式

`alignrootbutton.caption`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

キャラクター自由移動の名称。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ownerdraw-item-name/index.md

---

## alwaysstayontopbutton.caption

<!-- source: list/shiori-resource/ownerdraw-item-name/alwaysstayontopbutton.caption.md -->
**カテゴリ:** オーナードローメニュー項目名

**分類:** SHIORI Resource

**対応:** Materia / SSP / CROW

### 書式

`alwaysstayontopbutton.caption`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

常に手前に表示の名称。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ownerdraw-item-name/index.md

---

## alwaystrayiconvisiblebutton.caption

<!-- source: list/shiori-resource/ownerdraw-item-name/alwaystrayiconvisiblebutton.caption.md -->
**カテゴリ:** オーナードローメニュー項目名

**分類:** SHIORI Resource

**対応:** Materia / CROW

### 書式

`alwaystrayiconvisiblebutton.caption`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

常にトレイアイコンを表示の名称。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ownerdraw-item-name/index.md

---

## balloonhistorybutton.caption

<!-- source: list/shiori-resource/ownerdraw-item-name/balloonhistorybutton.caption.md -->
**カテゴリ:** オーナードローメニュー項目名

**分類:** SHIORI Resource

**対応:** SSP

### 書式

`balloonhistorybutton.caption`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

(最近使ったもの)バルーンの名称。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ownerdraw-item-name/index.md

---

## balloonrootbutton.caption

<!-- source: list/shiori-resource/ownerdraw-item-name/balloonrootbutton.caption.md -->
**カテゴリ:** オーナードローメニュー項目名

**分類:** SHIORI Resource

**対応:** Materia / SSP / CROW

### 書式

`balloonrootbutton.caption`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

バルーンの名称。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ownerdraw-item-name/index.md

---

## biffallbutton.caption

<!-- source: list/shiori-resource/ownerdraw-item-name/biffallbutton.caption.md -->
**カテゴリ:** オーナードローメニュー項目名

**分類:** SHIORI Resource

**対応:** SSP

### 書式

`biffallbutton.caption`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

全アカウントの名称。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ownerdraw-item-name/index.md

---

## biffbutton.caption

<!-- source: list/shiori-resource/ownerdraw-item-name/biffbutton.caption.md -->
**カテゴリ:** オーナードローメニュー項目名

**分類:** SHIORI Resource

**対応:** Materia / SSP / CROW

### 書式

`biffbutton.caption`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

メールチェックの名称。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ownerdraw-item-name/index.md

---

## calendarbutton.caption

<!-- source: list/shiori-resource/ownerdraw-item-name/calendarbutton.caption.md -->
**カテゴリ:** オーナードローメニュー項目名

**分類:** SHIORI Resource

**対応:** SSP

### 書式

`calendarbutton.caption`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

カレンダーの名称。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ownerdraw-item-name/index.md

---

## callghosthistorybutton.caption

<!-- source: list/shiori-resource/ownerdraw-item-name/callghosthistorybutton.caption.md -->
**カテゴリ:** オーナードローメニュー項目名

**分類:** SHIORI Resource

**対応:** SSP

### 書式

`callghosthistorybutton.caption`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

(最近使ったもの)他のゴーストを呼ぶの名称。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ownerdraw-item-name/index.md

---

## callghostrootbutton.caption

<!-- source: list/shiori-resource/ownerdraw-item-name/callghostrootbutton.caption.md -->
**カテゴリ:** オーナードローメニュー項目名

**分類:** SHIORI Resource

**対応:** SSP

### 書式

`callghostrootbutton.caption`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

他のゴーストを呼ぶの名称。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ownerdraw-item-name/index.md

---

## callsstpsendboxbutton.caption

<!-- source: list/shiori-resource/ownerdraw-item-name/callsstpsendboxbutton.caption.md -->
**カテゴリ:** オーナードローメニュー項目名

**分類:** SHIORI Resource

**対応:** Materia

### 書式

`callsstpsendboxbutton.caption`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

SSTPボックスの名称。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ownerdraw-item-name/index.md

---

## char\*.recommendsites.caption

<!-- source: list/shiori-resource/ownerdraw-item-name/char-star-.recommendsites.caption.md -->
**カテゴリ:** オーナードローメニュー項目名

**分類:** SHIORI Resource

**対応:** SSP

### 書式

`char\*.recommendsites.caption`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

`\p[*]`を使用した際のおすすめの名称。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ownerdraw-item-name/index.md

---

## charsetbutton.caption

<!-- source: list/shiori-resource/ownerdraw-item-name/charsetbutton.caption.md -->
**カテゴリ:** オーナードローメニュー項目名

**分類:** SHIORI Resource

**対応:** SSP

### 書式

`charsetbutton.caption`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

文字コードの名称。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ownerdraw-item-name/index.md

---

## closeballoonbutton.caption

<!-- source: list/shiori-resource/ownerdraw-item-name/closeballoonbutton.caption.md -->
**カテゴリ:** オーナードローメニュー項目名

**分類:** SHIORI Resource

**対応:** SSP

### 書式

`closeballoonbutton.caption`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

バルーンを消すの名称。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ownerdraw-item-name/index.md

---

## closebutton.caption

<!-- source: list/shiori-resource/ownerdraw-item-name/closebutton.caption.md -->
**カテゴリ:** オーナードローメニュー項目名

**分類:** SHIORI Resource

**対応:** SSP

### 書式

`closebutton.caption`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

終了の名称。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ownerdraw-item-name/index.md

---

## collisionvisiblebutton.caption

<!-- source: list/shiori-resource/ownerdraw-item-name/collisionvisiblebutton.caption.md -->
**カテゴリ:** オーナードローメニュー項目名

**分類:** SHIORI Resource

**対応:** Materia

### 書式

`collisionvisiblebutton.caption`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

頭／顔／胸当たり判定表示の名称。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ownerdraw-item-name/index.md

---

## configurationbutton.caption

<!-- source: list/shiori-resource/ownerdraw-item-name/configurationbutton.caption.md -->
**カテゴリ:** オーナードローメニュー項目名

**分類:** SHIORI Resource

**対応:** Materia / SSP / CROW

### 書式

`configurationbutton.caption`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

設定の名称。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ownerdraw-item-name/index.md

---

## configurationrootbutton.caption

<!-- source: list/shiori-resource/ownerdraw-item-name/configurationrootbutton.caption.md -->
**カテゴリ:** オーナードローメニュー項目名

**分類:** SHIORI Resource

**対応:** SSP

### 書式

`configurationrootbutton.caption`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

設定の名称。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ownerdraw-item-name/index.md

---

## debugballoonbutton.caption

<!-- source: list/shiori-resource/ownerdraw-item-name/debugballoonbutton.caption.md -->
**カテゴリ:** オーナードローメニュー項目名

**分類:** SHIORI Resource

**対応:** Materia

### 書式

`debugballoonbutton.caption`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

バルーンマーカー全表示の名称。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ownerdraw-item-name/index.md

---

## definedsurfaceonlybutton.caption

<!-- source: list/shiori-resource/ownerdraw-item-name/definedsurfaceonlybutton.caption.md -->
**カテゴリ:** オーナードローメニュー項目名

**分類:** SHIORI Resource

**対応:** SSP

### 書式

`definedsurfaceonlybutton.caption`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

定義なしサーフェスを無視の名称。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ownerdraw-item-name/index.md

---

## dressuprootbutton.caption

<!-- source: list/shiori-resource/ownerdraw-item-name/dressuprootbutton.caption.md -->
**カテゴリ:** オーナードローメニュー項目名

**分類:** SHIORI Resource

**対応:** Materia / SSP

### 書式

`dressuprootbutton.caption`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

着せ替えの名称。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ownerdraw-item-name/index.md

---

## duibutton.caption

<!-- source: list/shiori-resource/ownerdraw-item-name/duibutton.caption.md -->
**カテゴリ:** オーナードローメニュー項目名

**分類:** SHIORI Resource

**対応:** Materia

### 書式

`duibutton.caption`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

開発用インターフェイスの名称。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ownerdraw-item-name/index.md

---

## enableballoonmovebutton.caption

<!-- source: list/shiori-resource/ownerdraw-item-name/enableballoonmovebutton.caption.md -->
**カテゴリ:** オーナードローメニュー項目名

**分類:** SHIORI Resource

**対応:** SSP

### 書式

`enableballoonmovebutton.caption`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

バルーン位置補正有効の名称。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ownerdraw-item-name/index.md

---

## firststaffbutton.caption

<!-- source: list/shiori-resource/ownerdraw-item-name/firststaffbutton.caption.md -->
**カテゴリ:** オーナードローメニュー項目名

**分類:** SHIORI Resource

**対応:** Materia / SSP / CROW

### 書式

`firststaffbutton.caption`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

バージョン情報の名称。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ownerdraw-item-name/index.md

---

## ghostexplorerbutton.caption

<!-- source: list/shiori-resource/ownerdraw-item-name/ghostexplorerbutton.caption.md -->
**カテゴリ:** オーナードローメニュー項目名

**分類:** SHIORI Resource

**対応:** Materia / SSP / CROW

### 書式

`ghostexplorerbutton.caption`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

ゴーストエクスプローラの名称。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ownerdraw-item-name/index.md

---

## ghosthistorybutton.caption

<!-- source: list/shiori-resource/ownerdraw-item-name/ghosthistorybutton.caption.md -->
**カテゴリ:** オーナードローメニュー項目名

**分類:** SHIORI Resource

**対応:** SSP

### 書式

`ghosthistorybutton.caption`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

(最近使ったもの)ゴーストに切り替えの名称。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ownerdraw-item-name/index.md

---

## ghostinstallbutton.caption

<!-- source: list/shiori-resource/ownerdraw-item-name/ghostinstallbutton.caption.md -->
**カテゴリ:** オーナードローメニュー項目名

**分類:** SHIORI Resource

**対応:** CROW

### 書式

`ghostinstallbutton.caption`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

ゴーストインストールの名称。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ownerdraw-item-name/index.md

---

## ghostrootbutton.caption

<!-- source: list/shiori-resource/ownerdraw-item-name/ghostrootbutton.caption.md -->
**カテゴリ:** オーナードローメニュー項目名

**分類:** SHIORI Resource

**対応:** Materia / SSP / CROW

### 書式

`ghostrootbutton.caption`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

ゴーストの名称。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ownerdraw-item-name/index.md

---

## headlinesensehistorybutton.caption

<!-- source: list/shiori-resource/ownerdraw-item-name/headlinesensehistorybutton.caption.md -->
**カテゴリ:** オーナードローメニュー項目名

**分類:** SHIORI Resource

**対応:** SSP

### 書式

`headlinesensehistorybutton.caption`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

(最近使ったもの)ヘッドラインの名称。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ownerdraw-item-name/index.md

---

## headlinesenserootbutton.caption

<!-- source: list/shiori-resource/ownerdraw-item-name/headlinesenserootbutton.caption.md -->
**カテゴリ:** オーナードローメニュー項目名

**分類:** SHIORI Resource

**対応:** Materia / SSP / CROW

### 書式

`headlinesenserootbutton.caption`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

ヘッドラインの名称。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ownerdraw-item-name/index.md

---

## helpbutton.caption

<!-- source: list/shiori-resource/ownerdraw-item-name/helpbutton.caption.md -->
**カテゴリ:** オーナードローメニュー項目名

**分類:** SHIORI Resource

**対応:** SSP

### 書式

`helpbutton.caption`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

説明書の名称。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ownerdraw-item-name/index.md

---

## hidebutton.caption

<!-- source: list/shiori-resource/ownerdraw-item-name/hidebutton.caption.md -->
**カテゴリ:** オーナードローメニュー項目名

**分類:** SHIORI Resource

**対応:** Materia / SSP / CROW

### 書式

`hidebutton.caption`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

アイコン化の名称。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ownerdraw-item-name/index.md

---

## historyrootbutton.caption

<!-- source: list/shiori-resource/ownerdraw-item-name/historyrootbutton.caption.md -->
**カテゴリ:** オーナードローメニュー項目名

**分類:** SHIORI Resource

**対応:** SSP

### 書式

`historyrootbutton.caption`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

最近使ったものの名称。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ownerdraw-item-name/index.md

---

## inforootbutton.caption

<!-- source: list/shiori-resource/ownerdraw-item-name/inforootbutton.caption.md -->
**カテゴリ:** オーナードローメニュー項目名

**分類:** SHIORI Resource

**対応:** SSP

### 書式

`inforootbutton.caption`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

情報の名称。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ownerdraw-item-name/index.md

---

## leavepassivebutton.caption

<!-- source: list/shiori-resource/ownerdraw-item-name/leavepassivebutton.caption.md -->
**カテゴリ:** オーナードローメニュー項目名

**分類:** SHIORI Resource

**対応:** SSP

### 書式

`leavepassivebutton.caption`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

制限モード強制解除の名称。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ownerdraw-item-name/index.md

---

## messengerbutton.caption

<!-- source: list/shiori-resource/ownerdraw-item-name/messengerbutton.caption.md -->
**カテゴリ:** オーナードローメニュー項目名

**分類:** SHIORI Resource

**対応:** SSP

### 書式

`messengerbutton.caption`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

SSPメッセンジャの名称。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ownerdraw-item-name/index.md

---

## pluginhistorybutton.caption

<!-- source: list/shiori-resource/ownerdraw-item-name/pluginhistorybutton.caption.md -->
**カテゴリ:** オーナードローメニュー項目名

**分類:** SHIORI Resource

**対応:** SSP

### 書式

`pluginhistorybutton.caption`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

(最近使ったもの)プラグインの名称。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ownerdraw-item-name/index.md

---

## pluginrootbutton.caption

<!-- source: list/shiori-resource/ownerdraw-item-name/pluginrootbutton.caption.md -->
**カテゴリ:** オーナードローメニュー項目名

**分類:** SHIORI Resource

**対応:** Materia / SSP

### 書式

`pluginrootbutton.caption`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

プラグインの名称。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ownerdraw-item-name/index.md

---

## portalrootbutton.caption

<!-- source: list/shiori-resource/ownerdraw-item-name/portalrootbutton.caption.md -->
**カテゴリ:** オーナードローメニュー項目名

**分類:** SHIORI Resource

**対応:** Materia / SSP / CROW

### 書式

`portalrootbutton.caption`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

ポータルの名称。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ownerdraw-item-name/index.md

---

## purgeghostcachebutton.caption

<!-- source: list/shiori-resource/ownerdraw-item-name/purgeghostcachebutton.caption.md -->
**カテゴリ:** オーナードローメニュー項目名

**分類:** SHIORI Resource

**対応:** SSP

### 書式

`purgeghostcachebutton.caption`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

ゴーストキャッシュ開放の名称。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ownerdraw-item-name/index.md

---

## quitbutton.caption

<!-- source: list/shiori-resource/ownerdraw-item-name/quitbutton.caption.md -->
**カテゴリ:** オーナードローメニュー項目名

**分類:** SHIORI Resource

**対応:** Materia / SSP / CROW

### 書式

`quitbutton.caption`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

全て終了の名称。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ownerdraw-item-name/index.md

---

## rateofuseballoonbutton.caption

<!-- source: list/shiori-resource/ownerdraw-item-name/rateofuseballoonbutton.caption.md -->
**カテゴリ:** オーナードローメニュー項目名

**分類:** SHIORI Resource

**対応:** Materia

### 書式

`rateofuseballoonbutton.caption`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

バルーン - 個別の名称。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ownerdraw-item-name/index.md

---

## rateofusebutton.caption

<!-- source: list/shiori-resource/ownerdraw-item-name/rateofusebutton.caption.md -->
**カテゴリ:** オーナードローメニュー項目名

**分類:** SHIORI Resource

**対応:** Materia / SSP

### 書式

`rateofusebutton.caption`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

使用頻度表示の名称。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ownerdraw-item-name/index.md

---

## rateofuserootbutton.caption

<!-- source: list/shiori-resource/ownerdraw-item-name/rateofuserootbutton.caption.md -->
**カテゴリ:** オーナードローメニュー項目名

**分類:** SHIORI Resource

**対応:** Materia

### 書式

`rateofuserootbutton.caption`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

使用率グラフの名称。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ownerdraw-item-name/index.md

---

## rateofusetotalbutton.caption

<!-- source: list/shiori-resource/ownerdraw-item-name/rateofusetotalbutton.caption.md -->
**カテゴリ:** オーナードローメニュー項目名

**分類:** SHIORI Resource

**対応:** Materia

### 書式

`rateofusetotalbutton.caption`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

ゴースト - 合算の名称。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ownerdraw-item-name/index.md

---

## readmebutton.caption

<!-- source: list/shiori-resource/ownerdraw-item-name/readmebutton.caption.md -->
**カテゴリ:** オーナードローメニュー項目名

**分類:** SHIORI Resource

**対応:** Materia / SSP

### 書式

`readmebutton.caption`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

キャラクタについての名称。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ownerdraw-item-name/index.md

---

## termsbutton.caption

<!-- source: list/shiori-resource/ownerdraw-item-name/termsbutton.caption.md -->
**カテゴリ:** オーナードローメニュー項目名

**分類:** SHIORI Resource

**対応:** SSP

### 書式

`termsbutton.caption`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

キャラクタの利用条件の名称。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ownerdraw-item-name/index.md

---

## recommendrootbutton.caption

<!-- source: list/shiori-resource/ownerdraw-item-name/recommendrootbutton.caption.md -->
**カテゴリ:** オーナードローメニュー項目名

**分類:** SHIORI Resource

**対応:** Materia / SSP / CROW / Ninix

### 書式

`recommendrootbutton.caption`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

おすすめの名称。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ownerdraw-item-name/index.md

---

## regionenabledbutton.caption

<!-- source: list/shiori-resource/ownerdraw-item-name/regionenabledbutton.caption.md -->
**カテゴリ:** オーナードローメニュー項目名

**分類:** SHIORI Resource

**対応:** Materia

### 書式

`regionenabledbutton.caption`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

リージョンを切らずに表示の名称。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ownerdraw-item-name/index.md

---

## reloadinfobutton.caption

<!-- source: list/shiori-resource/ownerdraw-item-name/reloadinfobutton.caption.md -->
**カテゴリ:** オーナードローメニュー項目名

**分類:** SHIORI Resource

**対応:** SSP

### 書式

`reloadinfobutton.caption`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

動作情報再読み込みの名称。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ownerdraw-item-name/index.md

---

## resetballoonpositionbutton.caption

<!-- source: list/shiori-resource/ownerdraw-item-name/resetballoonpositionbutton.caption.md -->
**カテゴリ:** オーナードローメニュー項目名

**分類:** SHIORI Resource

**対応:** SSP

### 書式

`resetballoonpositionbutton.caption`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

バルーン位置初期化の名称。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ownerdraw-item-name/index.md

---

## resettodefaultbutton.caption

<!-- source: list/shiori-resource/ownerdraw-item-name/resettodefaultbutton.caption.md -->
**カテゴリ:** オーナードローメニュー項目名

**分類:** SHIORI Resource

**対応:** SSP

### 書式

`resettodefaultbutton.caption`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

設定を標準に戻すの名称。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ownerdraw-item-name/index.md

---

## scriptlogbutton.caption

<!-- source: list/shiori-resource/ownerdraw-item-name/scriptlogbutton.caption.md -->
**カテゴリ:** オーナードローメニュー項目名

**分類:** SHIORI Resource

**対応:** SSP

### 書式

`scriptlogbutton.caption`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

スクリプトログの名称。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ownerdraw-item-name/index.md

---

## shellrootbutton.caption

<!-- source: list/shiori-resource/ownerdraw-item-name/shellrootbutton.caption.md -->
**カテゴリ:** オーナードローメニュー項目名

**分類:** SHIORI Resource

**対応:** Materia / SSP / CROW

### 書式

`shellrootbutton.caption`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

シェルの名称。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ownerdraw-item-name/index.md

---

## shellscaleotherbutton.caption

<!-- source: list/shiori-resource/ownerdraw-item-name/shellscaleotherbutton.caption.md -->
**カテゴリ:** オーナードローメニュー項目名

**分類:** SHIORI Resource

**対応:** SSP

### 書式

`shellscaleotherbutton.caption`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

その他の倍率の名称。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ownerdraw-item-name/index.md

---

## shellscalerootbutton.caption

<!-- source: list/shiori-resource/ownerdraw-item-name/shellscalerootbutton.caption.md -->
**カテゴリ:** オーナードローメニュー項目名

**分類:** SHIORI Resource

**対応:** SSP / CROW

### 書式

`shellscalerootbutton.caption`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

シェル倍率の名称。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ownerdraw-item-name/index.md

---

## sntpbutton.caption

<!-- source: list/shiori-resource/ownerdraw-item-name/sntpbutton.caption.md -->
**カテゴリ:** オーナードローメニュー項目名

**分類:** SHIORI Resource

**対応:** Materia / SSP / CROW

### 書式

`sntpbutton.caption`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

時計合わせの名称。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ownerdraw-item-name/index.md

---

## switchactivatewhentalkbutton.caption

<!-- source: list/shiori-resource/ownerdraw-item-name/switchactivatewhentalkbutton.caption.md -->
**カテゴリ:** オーナードローメニュー項目名

**分類:** SHIORI Resource

**対応:** SSP

### 書式

`switchactivatewhentalkbutton.caption`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

喋る時は常時の名称。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ownerdraw-item-name/index.md

---

## switchactivatewhentalkexceptupdatebutton.caption

<!-- source: list/shiori-resource/ownerdraw-item-name/switchactivatewhentalkexceptupdatebutton.caption.md -->
**カテゴリ:** オーナードローメニュー項目名

**分類:** SHIORI Resource

**対応:** SSP

### 書式

`switchactivatewhentalkexceptupdatebutton.caption`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

更新時以外の名称。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ownerdraw-item-name/index.md

---

## switchautobiffbutton.caption

<!-- source: list/shiori-resource/ownerdraw-item-name/switchautobiffbutton.caption.md -->
**カテゴリ:** オーナードローメニュー項目名

**分類:** SHIORI Resource

**対応:** Materia

### 書式

`switchautobiffbutton.caption`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

自動メールチェックの名称。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ownerdraw-item-name/index.md

---

## switchautoheadlinesensebutton.caption

<!-- source: list/shiori-resource/ownerdraw-item-name/switchautoheadlinesensebutton.caption.md -->
**カテゴリ:** オーナードローメニュー項目名

**分類:** SHIORI Resource

**対応:** Materia

### 書式

`switchautoheadlinesensebutton.caption`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

自動ヘッドラインセンスの名称。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ownerdraw-item-name/index.md

---

## switchblacklistingbutton.caption

<!-- source: list/shiori-resource/ownerdraw-item-name/switchblacklistingbutton.caption.md -->
**カテゴリ:** オーナードローメニュー項目名

**分類:** SHIORI Resource

**対応:** Materia

### 書式

`switchblacklistingbutton.caption`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

ブラックリスティングの名称。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ownerdraw-item-name/index.md

---

## switchcompatiblemodebutton.caption

<!-- source: list/shiori-resource/ownerdraw-item-name/switchcompatiblemodebutton.caption.md -->
**カテゴリ:** オーナードローメニュー項目名

**分類:** SHIORI Resource

**対応:** SSP

### 書式

`switchcompatiblemodebutton.caption`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

旧仕様をサポートの名称。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ownerdraw-item-name/index.md

---

## switchconsolealwaysvisiblebutton.caption

<!-- source: list/shiori-resource/ownerdraw-item-name/switchconsolealwaysvisiblebutton.caption.md -->
**カテゴリ:** オーナードローメニュー項目名

**分類:** SHIORI Resource

**対応:** Materia

### 書式

`switchconsolealwaysvisiblebutton.caption`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

コンソール常時可視の名称。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ownerdraw-item-name/index.md

---

## switchconsolevisiblebutton.caption

<!-- source: list/shiori-resource/ownerdraw-item-name/switchconsolevisiblebutton.caption.md -->
**カテゴリ:** オーナードローメニュー項目名

**分類:** SHIORI Resource

**対応:** Materia

### 書式

`switchconsolevisiblebutton.caption`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

コンソール不可視の名称。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ownerdraw-item-name/index.md

---

## switchdeactivatebutton.caption

<!-- source: list/shiori-resource/ownerdraw-item-name/switchdeactivatebutton.caption.md -->
**カテゴリ:** オーナードローメニュー項目名

**分類:** SHIORI Resource

**対応:** SSP

### 書式

`switchdeactivatebutton.caption`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

喋り終わると裏へ沈むの名称。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ownerdraw-item-name/index.md

---

## switchdontactivatebutton.caption

<!-- source: list/shiori-resource/ownerdraw-item-name/switchdontactivatebutton.caption.md -->
**カテゴリ:** オーナードローメニュー項目名

**分類:** SHIORI Resource

**対応:** SSP

### 書式

`switchdontactivatebutton.caption`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

常に出て来ないの名称。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ownerdraw-item-name/index.md

---

## switchdontforcealignbutton.caption

<!-- source: list/shiori-resource/ownerdraw-item-name/switchdontforcealignbutton.caption.md -->
**カテゴリ:** オーナードローメニュー項目名

**分類:** SHIORI Resource

**対応:** SSP

### 書式

`switchdontforcealignbutton.caption`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

ゴースト設定の名称。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ownerdraw-item-name/index.md

---

## switchduivisiblebutton.caption

<!-- source: list/shiori-resource/ownerdraw-item-name/switchduivisiblebutton.caption.md -->
**カテゴリ:** オーナードローメニュー項目名

**分類:** SHIORI Resource

**対応:** Materia

### 書式

`switchduivisiblebutton.caption`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

開発用インターフェースの名称。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ownerdraw-item-name/index.md

---

## switchforcealignfreebutton.caption

<!-- source: list/shiori-resource/ownerdraw-item-name/switchforcealignfreebutton.caption.md -->
**カテゴリ:** オーナードローメニュー項目名

**分類:** SHIORI Resource

**対応:** SSP

### 書式

`switchforcealignfreebutton.caption`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

常に自由移動の名称。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ownerdraw-item-name/index.md

---

## switchforcealignlimitbutton.caption

<!-- source: list/shiori-resource/ownerdraw-item-name/switchforcealignlimitbutton.caption.md -->
**カテゴリ:** オーナードローメニュー項目名

**分類:** SHIORI Resource

**対応:** SSP

### 書式

`switchforcealignlimitbutton.caption`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

常に制限の名称。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ownerdraw-item-name/index.md

---

## switchignoreserikomovebutton.caption

<!-- source: list/shiori-resource/ownerdraw-item-name/switchignoreserikomovebutton.caption.md -->
**カテゴリ:** オーナードローメニュー項目名

**分類:** SHIORI Resource

**対応:** SSP

### 書式

`switchignoreserikomovebutton.caption`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

SERIKO Moveを無視の名称。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ownerdraw-item-name/index.md

---

## switchlocalsstpbutton.caption

<!-- source: list/shiori-resource/ownerdraw-item-name/switchlocalsstpbutton.caption.md -->
**カテゴリ:** オーナードローメニュー項目名

**分類:** SHIORI Resource

**対応:** Materia

### 書式

`switchlocalsstpbutton.caption`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

ローカルSSTPの名称。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ownerdraw-item-name/index.md

---

## switchmovetodefaultpositionbutton.caption

<!-- source: list/shiori-resource/ownerdraw-item-name/switchmovetodefaultpositionbutton.caption.md -->
**カテゴリ:** オーナードローメニュー項目名

**分類:** SHIORI Resource

**対応:** Materia / SSP

### 書式

`switchmovetodefaultpositionbutton.caption`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

シェル位置初期化の名称。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ownerdraw-item-name/index.md

---

## switchproxybutton.caption

<!-- source: list/shiori-resource/ownerdraw-item-name/switchproxybutton.caption.md -->
**カテゴリ:** オーナードローメニュー項目名

**分類:** SHIORI Resource

**対応:** Materia / SSP

### 書式

`switchproxybutton.caption`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

プロキシサーバを有効にするの名称。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ownerdraw-item-name/index.md

---

## switchquietbutton.caption

<!-- source: list/shiori-resource/ownerdraw-item-name/switchquietbutton.caption.md -->
**カテゴリ:** オーナードローメニュー項目名

**分類:** SHIORI Resource

**対応:** Materia / SSP

### 書式

`switchquietbutton.caption`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

サウンドを鳴らさないの名称。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ownerdraw-item-name/index.md

---

## switchreloadbutton.caption

<!-- source: list/shiori-resource/ownerdraw-item-name/switchreloadbutton.caption.md -->
**カテゴリ:** オーナードローメニュー項目名

**分類:** SHIORI Resource

**対応:** SSP

### 書式

`switchreloadbutton.caption`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

ゴースト再読み込みの名称。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ownerdraw-item-name/index.md

---

## switchreloadtempghostbutton.caption

<!-- source: list/shiori-resource/ownerdraw-item-name/switchreloadtempghostbutton.caption.md -->
**カテゴリ:** オーナードローメニュー項目名

**分類:** SHIORI Resource

**対応:** SSP

### 書式

`switchreloadtempghostbutton.caption`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

一時起動ゴーストを保持の名称。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ownerdraw-item-name/index.md

---

## switchremotesstpbutton.caption

<!-- source: list/shiori-resource/ownerdraw-item-name/switchremotesstpbutton.caption.md -->
**カテゴリ:** オーナードローメニュー項目名

**分類:** SHIORI Resource

**対応:** Materia

### 書式

`switchremotesstpbutton.caption`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

リモートSSTPの名称。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ownerdraw-item-name/index.md

---

## switchrootbutton.caption

<!-- source: list/shiori-resource/ownerdraw-item-name/switchrootbutton.caption.md -->
**カテゴリ:** オーナードローメニュー項目名

**分類:** SHIORI Resource

**対応:** Materia

### 書式

`switchrootbutton.caption`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

スイッチ類の名称。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ownerdraw-item-name/index.md

---

## switchtalkghostbutton.caption

<!-- source: list/shiori-resource/ownerdraw-item-name/switchtalkghostbutton.caption.md -->
**カテゴリ:** オーナードローメニュー項目名

**分類:** SHIORI Resource

**対応:** SSP

### 書式

`switchtalkghostbutton.caption`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

話すタイミングをゴースト任せの名称。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ownerdraw-item-name/index.md

---

## systeminfobutton.caption

<!-- source: list/shiori-resource/ownerdraw-item-name/systeminfobutton.caption.md -->
**カテゴリ:** オーナードローメニュー項目名

**分類:** SHIORI Resource

**対応:** SSP

### 書式

`systeminfobutton.caption`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

システム情報を提出の名称。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ownerdraw-item-name/index.md

---

## updatebutton.caption

<!-- source: list/shiori-resource/ownerdraw-item-name/updatebutton.caption.md -->
**カテゴリ:** オーナードローメニュー項目名

**分類:** SHIORI Resource

**対応:** Materia / SSP / CROW

### 書式

`updatebutton.caption`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

ネットワーク更新の名称。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ownerdraw-item-name/index.md

---

## updatefmobutton.caption

<!-- source: list/shiori-resource/ownerdraw-item-name/updatefmobutton.caption.md -->
**カテゴリ:** オーナードローメニュー項目名

**分類:** SHIORI Resource

**対応:** SSP

### 書式

`updatefmobutton.caption`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

FMOの整理／更新の名称。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ownerdraw-item-name/index.md

---

## updateplatformbutton.caption

<!-- source: list/shiori-resource/ownerdraw-item-name/updateplatformbutton.caption.md -->
**カテゴリ:** オーナードローメニュー項目名

**分類:** SHIORI Resource

**対応:** SSP / CROW

### 書式

`updateplatformbutton.caption`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

本体ネットワーク更新の名称。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ownerdraw-item-name/index.md

---

## utilityrootbutton.caption

<!-- source: list/shiori-resource/ownerdraw-item-name/utilityrootbutton.caption.md -->
**カテゴリ:** オーナードローメニュー項目名

**分類:** SHIORI Resource

**対応:** SSP

### 書式

`utilityrootbutton.caption`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

機能の名称。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ownerdraw-item-name/index.md

---

## vanishbutton.caption

<!-- source: list/shiori-resource/ownerdraw-item-name/vanishbutton.caption.md -->
**カテゴリ:** オーナードローメニュー項目名

**分類:** SHIORI Resource

**対応:** Materia / SSP / CROW

### 書式

`vanishbutton.caption`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

消滅通告の名称。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ownerdraw-item-name/index.md

---

## aistatebutton.caption

<!-- source: list/shiori-resource/ownerdraw-item-name/aistatebutton.caption.md -->
**カテゴリ:** オーナードローメニュー項目名

**分類:** SHIORI Resource

**対応:** SSP

### 書式

`aistatebutton.caption`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

AIグラフの名称。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ownerdraw-item-name/index.md

---

## dictationbutton.caption

<!-- source: list/shiori-resource/ownerdraw-item-name/dictationbutton.caption.md -->
**カテゴリ:** オーナードローメニュー項目名

**分類:** SHIORI Resource

**対応:** SSP

### 書式

`dictationbutton.caption`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

音声認識の名称。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ownerdraw-item-name/index.md

---

## texttospeechbutton.caption

<!-- source: list/shiori-resource/ownerdraw-item-name/texttospeechbutton.caption.md -->
**カテゴリ:** オーナードローメニュー項目名

**分類:** SHIORI Resource

**対応:** SSP

### 書式

`texttospeechbutton.caption`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

音声合成の名称。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/ownerdraw-item-name/index.md

---

## tooltip

<!-- source: list/shiori-resource/tooltip/tooltip.md -->
**カテゴリ:** ツールチップ系

**分類:** SHIORI Resource

**対応:** SSP

### 書式

`tooltip`

### 引数・Reference

- **Reference0**: マウスカーソルの x 座標（ローカル座標）
- **Reference1**: マウスカーソルの y 座標（ローカル座標）
- **Reference2**: 常に0。
- **Reference3**: 本体の場合は0、相方の場合は1。SSP/CROWでは2以降もある。
- **Reference4**: 当たり判定の識別子。
- **Reference5**: 常に0。

### 説明

シェルにおけるツールチップ内容の取得。<br />
シェルのサーフェスにマウスカーソルが乗った際に通知。<br />
[シェル側設定](../../../descript/shell-surfaces/tooltip-brace/entry.md)がある場合はそちらが優先される。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell-surfaces/tooltip-brace/entry.md](descript/shell-surfaces/tooltip-brace/entry.md)

- 目次: list/shiori-resource/tooltip/index.md

---

## balloon_tooltip

<!-- source: list/shiori-resource/tooltip/balloon_tooltip.md -->
**カテゴリ:** ツールチップ系

**分類:** SHIORI Resource

**対応:** SSP

### 書式

`balloon_tooltip`

### 引数・Reference

- **Reference0**: 選択肢のテキスト（ラベル）。
- **Reference1**: 選択肢のID。
- **Reference\**: *: 拡張情報(`\q`タグ内の3番目以降の引数)。

### 説明

バルーン選択肢上のツールチップ内容の取得。<br />
選択肢にマウスカーソルが乗った際に通知。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/shiori-resource/tooltip/index.md

---

