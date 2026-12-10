# 設定ファイル

出典: UKADOC project「UKADOC」 https://ukatech.shillest.net/ukadoc-spec/ (各ページの Markdown 原稿)。ライセンスは CC BY 4.0 https://creativecommons.org/licenses/by/4.0/deed.ja です。原著作者は UKADOC project です。

原稿範囲: `descript/`（568 項目）。項目は原稿の目次順です。各項目の末尾に原稿パスを示すコメントがあります。

## descript.txt（Ghostの）

<!-- source: descript/ghost/descript-txt/introduction_descript.txt.md -->
**分類:** 設定ファイル

### 書式

`descript.txt（Ghostの）`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

## 概要

ゴーストの基本設定ファイル。<br />
ゴースト名や作者名を始め、shioriの設定や、バルーンの基本位置情報、アイコンなど様々な情報を設定する（できる）。

!!! note "シェルのdescript.txtで上書きできる項目"
    シェルの`descript.txt`と共通の項目（`sakura.name` / `kero.name`、オーナードローメニューの画像・色、バルーンやキャラクターの位置、サーフェスの位置情報、マウスカーソル、`don't need ...`、`shiori.logo.*` など）は、ゴーストの`descript.txt`にも書ける。<br />
    ゴースト側に書いたものはゴースト全体の既定値になり、シェルの`descript.txt`に同じ項目があれば、シェル側が優先される（上書きされる）。<br />
    これらの項目は[Shell設定](../../shell/descript-txt/index.md)に載せてある。該当する項目には「ゴースト側のdescript.txtにも書ける」と記してある。

### 使用例

```
charset,Shift_JIS
type,ghost
name,凡例さん
sakura.name,凡例さん
kero.name,斑糲岩
homeurl,http://ssp.shillest.net/ukadoc/manual/hogehoge/example/

craftman,ukadog
craftmanw,うか犬
craftmanurl,http://ssp.shillest.net/ukadoc/manual/index.html

shiori,satori.dll
```

type、name、sakuraname、keroname、craftman、craftmanwは必須（SSPの場合省略可能なものもある）。

SHIORIに里々などのdll名が「shiori.dll」でないものを使う場合、shioriにdll名の指定を忘れないように注意。

homeurlはdescript.txtに書く他、ベースウェアからの[SHIORI Resource](../../../list/shiori-resource/ghost/homeurl.md)要求に返却する方法でも設定可能（方法はSHIORIによるため略）。<br />
基本的にどちらか一方で指定すればよく、両方指定する場合はサイト移転時などに片方を修正し忘れるなどのミスに要注意。

なお、\\や%で始まる文字列はさくらスクリプトや環境変数のタグと見なされ、セキュリティ上のリスクから破棄される。もし単なる文字としてそれらを含めたい場合は、\\\\や\\%などとしてエスケープする必要がある。

### 関連項目

- [list/shiori-resource/ghost/homeurl.md](list/shiori-resource/ghost/homeurl.md)

- 目次: descript/ghost/descript-txt/index.md

---

## charset,文字コード

<!-- source: descript/ghost/descript-txt/charset.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** (OSの標準設定またはSSP-\>国際化-\>省略時の文字コード-\>テキスト定義)

**対応:** SSP / CROW

### 書式

`charset,文字コード`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

表示する文字コード。旧い環境との互換性を考慮する場合はShift_JIS、それ以外はUTF-8を推奨。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/ghost/descript-txt/index.md

---

## name,ゴースト名

<!-- source: descript/ghost/descript-txt/name.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 省略不可

**対応:** Materia / SSP / CROW

### 書式

`name,ゴースト名`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

そのゴーストの名前。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/ghost/descript-txt/index.md

---

## type,種別

<!-- source: descript/ghost/descript-txt/type.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 省略不可/SSPではghost/masterにあるdescript.txtならghostと識別される

**対応:** Materia / SSP / CROW

### 書式

`type,種別`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

ファイルセットの種別。ゴーストの場合はghost。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/ghost/descript-txt/index.md

---

## craftman,作者名

<!-- source: descript/ghost/descript-txt/craftman.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 省略不可/SSPでは値なし

**対応:** Materia / SSP / CROW

### 書式

`craftman,作者名`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

そのゴーストの作者名。半角英数のみ。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/ghost/descript-txt/index.md

---

## craftmanw,作者名

<!-- source: descript/ghost/descript-txt/craftmanw.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 省略不可/SSPでは値なし

**対応:** Materia / SSP / CROW

### 書式

`craftmanw,作者名`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

そのゴーストの作者名。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/ghost/descript-txt/index.md

---

## id,ID名

<!-- source: descript/ghost/descript-txt/id.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 値なし

**対応:** Materia / SSP / CROW

### 書式

`id,ID名`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

そのゴーストのID名。半角英数のみ。(SSPは全文字許容)<br />
今のところ起動時のコンソールのような表示に出てくる以外の用途はない。<br />
SSPは設定-一般-透明ステータス表示ウインドウを有効にする をONしないと見えない。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/ghost/descript-txt/index.md

---

## title,表示名

<!-- source: descript/ghost/descript-txt/title.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 値なし

**対応:** Materia / SSP / CROW

### 書式

`title,表示名`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

そのゴーストの起動ログでIDの変わりに表示される名前。半角英数のみ。<br />
SSPでは起動ログ表示モードでのみ有効。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/ghost/descript-txt/index.md

---

## craftmanurl,URL

<!-- source: descript/ghost/descript-txt/craftmanurl.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 値なし

**対応:** Materia / SSP / CROW

### 書式

`craftmanurl,URL`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

作者のURL。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/ghost/descript-txt/index.md

---

## homeurl,URL

<!-- source: descript/ghost/descript-txt/homeurl.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 値なし

**対応:** SSP

### 書式

`homeurl,URL`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

ネットワーク更新用のURL。<br />
ゴースト起動中はSHIORI側の記述が優先され、エクスプローラ上での更新やプロパティシステムによる呼出は(SHIORI読み込みコストを避けるため)こちらが優先される。<br />
urlの末尾に/を忘れないように注意。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/ghost/descript-txt/index.md

---

## metainfo,URL

<!-- source: descript/ghost/descript-txt/metainfo.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 値なし

**対応:** SSP 2.9.35

### 書式

`metainfo,URL`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

ゴーストの情報を置いた metainfo フォルダの URL。[metainfo-standard](https://ukatech.shillest.net/metainfo-standard/) で、ゴースト側の descript.txt にも書くことを推奨されているエントリのひとつ。<br />
metainfo フォルダを持つゴーストは、アプリケーションがこのゴーストから metainfo フォルダへたどり着けるように、また[ネットワークなしで UUID を計算できるように](../../../list/propertysystem/property-system/general-property/uuid.md)、ここに URL を書いておく。<br />
UUID は URL の文字列そのものから作られる。末尾の `/` の有無を含め、URL を書き換えると UUID が変わる。

```txt
metainfo,https://raw.githubusercontent.com/Taromati2/Taromati2/master/.ukagaka/
```

[githubrepo](githubrepo.md) と同時に書いてもよい。両方あるときは `metainfo` を優先する。<br />
SSP は metainfo フォルダへのアクセスはせず、書かれた値を保持するだけである。値はプロパティシステムの [metainfo](../../../list/propertysystem/property-system/general-property/metainfo.md) で取得できる。

metainfo-standard では、metainfo フォルダ(`.ukagaka`)をネット上に置くだけでなく、ゴーストの NAR とネットワーク更新にも含めることを推奨している。ゴーストの中の `.ukagaka` は、[ファイル構成](../../../manual/directory.md)ではゴーストのフォルダの直下に置く。ここに書く URL は、ゴーストの中に `.ukagaka` を含めた場合も、ネット上のものを指す。<br />
以前の metainfo-standard にあった、`metainfo.tags` のように `metainfo.` を頭に付けて metainfo の項目を書く方法は廃止された。接頭辞のない `metainfo` は、これまでどおり metainfo フォルダの URL である。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/propertysystem/property-system/general-property/uuid.md](list/propertysystem/property-system/general-property/uuid.md)
- [descript/ghost/descript-txt/githubrepo.md](descript/ghost/descript-txt/githubrepo.md)
- [list/propertysystem/property-system/general-property/metainfo.md](list/propertysystem/property-system/general-property/metainfo.md)
- [manual/directory.md](manual/directory.md)

- 目次: descript/ghost/descript-txt/index.md

---

## githubrepo,URL

<!-- source: descript/ghost/descript-txt/githubrepo.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 値なし

**対応:** SSP 2.9.35

### 書式

`githubrepo,URL`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

ゴーストの GitHub プロジェクトの URL。[metainfo-standard](https://ukatech.shillest.net/metainfo-standard/) で、ゴースト側の descript.txt にも書くことを推奨されているエントリのひとつ。<br />
[metainfo](metainfo.md) と同じ効果を持ち、同時に書いてもよい。両方あるときは `metainfo` を優先する。

```txt
githubrepo,https://github.com/Taromati2/Taromati2
```

metainfo-standard では `githubrepo` だけが書かれたゴーストの metainfo フォルダは `https://github.com/<owner>/<repo>/tree/<default-branch>/.ukagaka` にあるものとして扱う。<br />
SSP は既定ブランチを調べるためのネットワークアクセスをしないので、[UUID の計算](../../../list/propertysystem/property-system/general-property/uuid.md)では既定ブランチを `master` とみなし、`https://raw.githubusercontent.com/<owner>/<repo>/master/.ukagaka/` を metainfo フォルダの URL として使う。<br />
既定ブランチが `master` でないリポジトリでは、SSP が計算した UUID と、アプリケーションが求める UUID が一致しないことがある。そのようなゴーストは `metainfo` も書いておくとよい。

値はプロパティシステムの [githubrepo](../../../list/propertysystem/property-system/general-property/githubrepo.md) で取得できる。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/ghost/descript-txt/metainfo.md](descript/ghost/descript-txt/metainfo.md)
- [list/propertysystem/property-system/general-property/uuid.md](list/propertysystem/property-system/general-property/uuid.md)
- [list/propertysystem/property-system/general-property/githubrepo.md](list/propertysystem/property-system/general-property/githubrepo.md)

- 目次: descript/ghost/descript-txt/index.md

---

## uuid_base,文字列

<!-- source: descript/ghost/descript-txt/uuid_base.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 値なし

**対応:** SSP 2.9.35

### 書式

`uuid_base,文字列`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

UUID の衝突を防ぐためのベース文字列。[metainfo-standard](https://ukatech.shillest.net/metainfo-standard/) で、metainfo フォルダの descript.txt に `uuid_base` を書いたゴーストは、ゴースト側の descript.txt にも同じ値を書くことが推奨されている。<br />
UUID の元になる文字列(metainfo の URL など)の後ろに、この文字列がそのまま足される。ネットワークなしで UUID を計算できるように、ゴースト側にも書いておく。

```txt
uuid_base,sample-ghost-1
```

値はプロパティシステムの [uuid_base](../../../list/propertysystem/property-system/general-property/uuid_base.md) で取得できる。

metainfo-standard では、`metainfo.uuid_base` のように `metainfo.` を頭に付ける書き方は廃止された。ここに書くのは、接頭辞のない `uuid_base` である。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/propertysystem/property-system/general-property/uuid_base.md](list/propertysystem/property-system/general-property/uuid_base.md)

- 目次: descript/ghost/descript-txt/index.md

---

## readme,ファイル名

<!-- source: descript/ghost/descript-txt/readme.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** readme.txt

**対応:** SSP

### 書式

`readme,ファイル名`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

インストール時やオーナードローメニューから開かれるゴーストの説明テキストファイル名。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/ghost/descript-txt/index.md

---

## readme.charset,文字コード

<!-- source: descript/ghost/descript-txt/readme.charset.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** (OSの標準設定またはSSP-\>国際化-\>省略時の文字コード-\>readme)

**対応:** SSP 2.5.10

### 書式

`readme.charset,文字コード`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

説明テキストファイルの文字コード。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/ghost/descript-txt/index.md

---

## seriko.defaultsurfacedirectoryname,ディレクトリ名

<!-- source: descript/ghost/descript-txt/seriko.defaultsurfacedirectoryname.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** master

**対応:** SSP

### 書式

`seriko.defaultsurfacedirectoryname,ディレクトリ名`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

初回起動時や一度もシェルを切り替えたことのない時に、標準で読み込まれるシェルのディレクトリ名を指定する。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/ghost/descript-txt/index.md

---

## sstp.allowunspecifiedsend,数値

<!-- source: descript/ghost/descript-txt/sstp.allowunspecifiedsend.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 1

**対応:** Materia / SSP / CROW

### 書式

`sstp.allowunspecifiedsend,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

0でゴーストを指名しないSSTPを受けない。デフォルトは1。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/ghost/descript-txt/index.md

---

## sstp.allowcommunicate,数値

<!-- source: descript/ghost/descript-txt/sstp.allowcommunicate.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 1

**対応:** SSP

### 書式

`sstp.allowcommunicate,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

0でCOMMUNICATEを受けない。デフォルトは1。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/ghost/descript-txt/index.md

---

## sstp.alwaystranslate,数値

<!-- source: descript/ghost/descript-txt/sstp.alwaystranslate.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 0

**対応:** SSP

### 書式

`sstp.alwaystranslate,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

1でSSTPオプションにかかわらず常時MAKOTOトランスレート+SHIORI OnTranslateを実行。デフォルトは0。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/ghost/descript-txt/index.md

---

## name.allowoverride,数値

<!-- source: descript/ghost/descript-txt/name.allowoverride.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 1

**対応:** SSP

### 書式

`name.allowoverride,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

0でシェル側の名前の指定を使用しない。対象はシェル側の`sakura.name` / `kero.name` / `char*.name` / `sakura.name2` / `sakura.friend.name`。デフォルトは1。<br />
シェル側の`name`(シェル名)はこの設定に関係なく使われる。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/ghost/descript-txt/index.md

---

## shiori.version,バージョン

<!-- source: descript/ghost/descript-txt/shiori.version.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 値なし（2.0で呼び出し施行した後、応答がない場合に3.0で呼び出し）

**対応:** SSP

### 書式

`shiori.version,バージョン`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

SHIORIのプロトコルバージョン指定。<br />
SHIORI/ 2.0のみに対応する古い栞等で指定が必要になる場合がある。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/ghost/descript-txt/index.md

---

## shiori.cache,数値

<!-- source: descript/ghost/descript-txt/shiori.cache.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 1

**対応:** SSP

### 書式

`shiori.cache,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

0でゴーストキャッシュが動作する条件下でも常にSHIORIをunloadする。デフォルトはSSP 2.4.73まで1、2.4.74以降は0。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/ghost/descript-txt/index.md

---

## shiori.encoding,文字コード

<!-- source: descript/ghost/descript-txt/shiori.encoding.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 値なし

**対応:** SSP

### 書式

`shiori.encoding,文字コード`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

SHIORIとの通信を指定した文字コードで行う。SHIORI側からCharsetヘッダが返された場合はSHIORI側が優先される。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/ghost/descript-txt/index.md

---

## shiori.forceencoding,文字コード

<!-- source: descript/ghost/descript-txt/shiori.forceencoding.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 値なし

**対応:** SSP

### 書式

`shiori.forceencoding,文字コード`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

SHIORIがCharsetヘッダを返したか否かに関係なく、SHIORIとの通信を指定した文字コードで強制的に行う。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/ghost/descript-txt/index.md

---

## shiori.escape_unknown,0/1

<!-- source: descript/ghost/descript-txt/shiori.escape_unknown.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 0(false)

**対応:** SSP 2.6.89

### 書式

`shiori.escape_unknown,0/1`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

SHIORIとの通信中の文字コードに変換できないUnicode文字があった時に、特殊なエスケープを行い、まったく文字として認識できない事態を最低限回避する。<br />
具体的には、?escape!unicode\[0xABCD\]のような形で、変換できない文字列を特別な形態に書き換えてSHIORIに渡し、同じ形態のままSHIORIから返ってきた時に適切に再変換する。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/ghost/descript-txt/index.md

---

## icon,ファイル名

<!-- source: descript/ghost/descript-txt/icon.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 値なし（SSPではSSPの標準アイコンを表示）

**対応:** Materia / SSP / CROW

### 書式

`icon,ファイル名`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

そのゴーストのタスクトレイアイコン。

SSPでは .ico のほか、アニメーション画像（ANI・GIF・APNG・WebP）や静止画（PNGなど）も指定できる。アニメーション画像はファイルに入っている各コマの待ち時間とループ回数のとおりにタスクトレイのアイコンがアニメーションする。再生のしかたは[icon.interval](icon.interval.md)で変えられる。ファイルの指定やアニメーションの詳しい仕様は[\![set,tasktrayicon]](../../../list/sakura-script/event/bang-set-tasktrayicon-.ico-duration-eq-runcount-eq.md)を参照。他のベースウェアは .ico しか読めない。 \[SSP 2.9.40～\]

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/ghost/descript-txt/icon.interval.md](descript/ghost/descript-txt/icon.interval.md)
- [list/sakura-script/event/bang-set-tasktrayicon-.ico-duration-eq-runcount-eq.md](list/sakura-script/event/bang-set-tasktrayicon-.ico-duration-eq-runcount-eq.md)

- 目次: descript/ghost/descript-txt/index.md

---

## icon.minimize,ファイル名

<!-- source: descript/ghost/descript-txt/icon.minimize.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** icon

**対応:** SSP

### 書式

`icon.minimize,ファイル名`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

そのゴーストの最小化した際のアイコン。
.ico のほかに、アニメーション画像も指定できる（[icon](icon.md)と同じ）。再生のしかたは[icon.minimize.interval](icon.minimize.interval.md)で変えられる。 \[SSP 2.9.40～\]

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/ghost/descript-txt/icon.md](descript/ghost/descript-txt/icon.md)
- [descript/ghost/descript-txt/icon.minimize.interval.md](descript/ghost/descript-txt/icon.minimize.interval.md)

- 目次: descript/ghost/descript-txt/index.md

---

## icon.interval,再生間隔

<!-- source: descript/ghost/descript-txt/icon.interval.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 値なし（ファイルが持つループ回数に従う）

**対応:** SSP 2.9.40

### 書式

`icon.interval,再生間隔`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

[icon](icon.md)で指定したアニメーション画像（ANI・GIF・APNG・WebP）の、アニメーションが動くタイミング。
指定できる語は[\![set,tasktrayicon]](../../../list/sakura-script/event/bang-set-tasktrayicon-.ico-duration-eq-runcount-eq.md)の --interval と同じ（always・runonce・runcount,N・never・rarely・sometimes・random,N・periodic,N）。descript.txtでは `icon.interval,random,5` のようにそのまま書ける。

指定がなければ、ファイルが持つループ回数に従う。再生が終わったら最後のコマで止まる。
タグ（`\![set,tasktrayicon]`）で指定したアイコンには使われない（タグの --interval だけが使われる）。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/ghost/descript-txt/icon.md](descript/ghost/descript-txt/icon.md)
- [list/sakura-script/event/bang-set-tasktrayicon-.ico-duration-eq-runcount-eq.md](list/sakura-script/event/bang-set-tasktrayicon-.ico-duration-eq-runcount-eq.md)

- 目次: descript/ghost/descript-txt/index.md

---

## icon.minimize.interval,再生間隔

<!-- source: descript/ghost/descript-txt/icon.minimize.interval.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 値なし（ファイルが持つループ回数に従う）

**対応:** SSP 2.9.40

### 書式

`icon.minimize.interval,再生間隔`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

[icon.minimize](icon.minimize.md)で指定した、最小化した際のアニメーション画像の、アニメーションが動くタイミング。
指定できる語は[icon.interval](icon.interval.md)と同じ。最小化中だけ止める（`never`）、などができる。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/ghost/descript-txt/icon.minimize.md](descript/ghost/descript-txt/icon.minimize.md)
- [descript/ghost/descript-txt/icon.interval.md](descript/ghost/descript-txt/icon.interval.md)

- 目次: descript/ghost/descript-txt/index.md

---

## shiori,ファイル名

<!-- source: descript/ghost/descript-txt/shiori.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** shiori.dll

**対応:** Materia / SSP / CROW

### 書式

`shiori,ファイル名`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

そのゴーストが使用するSHIORIのファイル名。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/ghost/descript-txt/index.md

---

## makoto,ファイル名

<!-- source: descript/ghost/descript-txt/makoto.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** makoto.dll

**対応:** Materia / SSP / CROW

### 書式

`makoto,ファイル名`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

そのゴーストが使用するMAKOTOのファイル名。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/ghost/descript-txt/index.md

---

## install.accept,名前1,名前2,名前3...

<!-- source: descript/ghost/descript-txt/install.accept.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 挙動なし

**対応:** SSP

### 書式

`install.accept,名前1,名前2,名前3...`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

カンマ区切りで列挙した名前のゴースト用narファイルをインストール可能にする。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/ghost/descript-txt/index.md

---

## balloon,バルーン名

<!-- source: descript/ghost/recommended-balloon/balloon.md -->
**カテゴリ:** descript.txt - 推奨バルーン

**分類:** 設定ファイル

**既定値:** 不明 | SSPバルーンか、ユーザーが設定した標準バルーン( on SSP)

**対応:** Materia / SSP

### 書式

`balloon,バルーン名`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

標準で使用するバルーン名。<br />
シェルのdescript.txtの[balloon](../../shell/descript-txt/balloon.md)にも書け、シェル側の指定のほうが優先される。切り替え先のバルーンが決まる順序は、シェル側の[balloon](../../shell/descript-txt/balloon.md)を参照。<br />
\[SSP 2.9.35\] バルーン名の代わりに、バルーンの[UUID](../../../list/propertysystem/property-system/general-property/uuid.md)も書ける。名前を変えたり、同名のバルーンがあったりしても、指すバルーンが変わらない。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell/descript-txt/balloon.md](descript/shell/descript-txt/balloon.md)
- [list/propertysystem/property-system/general-property/uuid.md](list/propertysystem/property-system/general-property/uuid.md)

- 目次: descript/ghost/recommended-balloon/index.md

---

## default.balloon.path,パス

<!-- source: descript/ghost/recommended-balloon/default.balloon.path.md -->
**カテゴリ:** descript.txt - 推奨バルーン

**分類:** 設定ファイル

**既定値:** 不明 | SSPバルーンか、ユーザーが設定した標準バルーン( on SSP)

**対応:** SSP

### 書式

`default.balloon.path,パス`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

標準で使用するバルーンの相対パス。<br />
シェルのdescript.txtの[default.balloon.path](../../shell/descript-txt/default.balloon.path.md)にも書け、シェル側の指定のほうが優先される。切り替え先のバルーンが決まる順序は、シェル側の[balloon](../../shell/descript-txt/balloon.md)を参照。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell/descript-txt/default.balloon.path.md](descript/shell/descript-txt/default.balloon.path.md)
- [descript/shell/descript-txt/balloon.md](descript/shell/descript-txt/balloon.md)

- 目次: descript/ghost/recommended-balloon/index.md

---

## recommended.balloon,バルーン名

<!-- source: descript/ghost/recommended-balloon/recommended.balloon.md -->
**カテゴリ:** descript.txt - 推奨バルーン

**分類:** 設定ファイル

**既定値:** 指定なし

**対応:** SSP 2.4

### 書式

`recommended.balloon,バルーン名`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

推奨使用バルーン名。これ以外に切り替えようとすると強い内容の警告が出る。<br />
\[SSP 2.9.35\] バルーン名の代わりに、バルーンの[UUID](../../../list/propertysystem/property-system/general-property/uuid.md)も書ける。バルーンの切り替え時の警告の判定もUUIDの指定に従う。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/propertysystem/property-system/general-property/uuid.md](list/propertysystem/property-system/general-property/uuid.md)

- 目次: descript/ghost/recommended-balloon/index.md

---

## recommended.balloon.path,パス

<!-- source: descript/ghost/recommended-balloon/recommended.balloon.path.md -->
**カテゴリ:** descript.txt - 推奨バルーン

**分類:** 設定ファイル

**既定値:** 指定なし

**対応:** SSP 2.4

### 書式

`recommended.balloon.path,パス`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

推奨使用バルーンの相対パス。これ以外に切り替えようとすると強い内容の警告が出る。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/ghost/recommended-balloon/index.md

---

## 標準と推奨の使い分け

<!-- source: descript/ghost/recommended-balloon/caption_recommended.md -->
**分類:** 設定ファイル

### 書式

`標準と推奨の使い分け`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

- **標準**: 初回起動時、または設定リセット時に選択すべきもの。<br />
  後からユーザーが自由に変えられる。
- **推奨**: 「標準」と同じ挙動だが、*より強い依存関係を示す*もの。<br />
  他のバルーンに切り替えようとすると警告が出たりする。<br />
  安易に設定するとユーザーの選択肢を奪うことになるため、よほど強い依存関係がない限り、*みだりに指定しない*こと。<br />
  単に一部バルーンの削除を抑制したいだけなら、「標準」指定でも警告は出る。
- **シェルの標準**: シェルのdescript.txtの[balloon](../../shell/descript-txt/balloon.md)でも標準を指定できる。<br />
  シェルを切り替えたときは、そのシェルでユーザーがバルーンを切り替えた履歴があればそのバルーンに、なければ「ゴーストの推奨 ＞ シェルの標準 ＞ ゴーストの標準」の順で決まったバルーンに切り替わる。
- **その他**: バルーン側からも「推奨」関係を設定できる。詳しくは[Balloonのdescript.txtの記述](../../balloon/index.md)を参照。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell/descript-txt/balloon.md](descript/shell/descript-txt/balloon.md)

- 目次: descript/ghost/recommended-balloon/index.md

---

## descript.txt（Shellの）

<!-- source: descript/shell/descript-txt/introduction_descript.txt.md -->
**分類:** 設定ファイル

### 書式

`descript.txt（Shellの）`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

## 概要

シェルの基本設定ファイル。<br />
シェル名や作者情報の他、バルーンの表示位置設定や、オーナードローメニュー（右クリックメニュー）の画像設定、着せ替えのオーナードローメニューでの表示設定などもここで行う。

!!! note "ゴーストのdescript.txtにも書ける項目"
    このページの項目のうち「ゴースト側のdescript.txtにも書ける」と記したものは、[ゴーストの`descript.txt`](../../ghost/descript-txt/index.md)にも同じ書式で書ける。ゴースト側に書いたものは全てのシェルに共通の既定値になり、シェルの`descript.txt`に同じ項目があれば、シェル側が優先される（上書きする）。

### 使用例

```
charset,Shift_JIS
type,shell
name,master

craftman,ukadog
craftmanw,うか犬
craftmanurl,http://ssp.shillest.net/ukadoc/manual/index.html

menu.background.bitmap.filename,menu_background.png
menu.foreground.bitmap.filename,menu_foreground.png
menu.sidebar.bitmap.filename,menu_sidebar.png

sakura.balloon.offsetx,0
sakura.balloon.offsety,80
kero.balloon.offsetx,-20
kero.balloon.offsety,10
sakura.balloon.alignment,none
kero.balloon.alignment,none

sakura.bindgroup0.name,服,エプロンドレス,apron
sakura.bindgroup1.name,リボン,白リボン,ribbonwhite
sakura.bindgroup2.name,服,黒服,black
sakura.bindgroup3.name,リボン,黒リボン,ribbonblack
sakura.bindgroup0.default,1
sakura.bindgroup1.default,1

kero.bindgroup0.name,ネクタイ,ネクタイ
kero.bindgroup1.name,腕章,黒腕章
kero.bindgroup2.name,腕,ドリル
kero.bindgroup0.default,1
kero.bindgroup1.default,1

sakura.menuitem0,2
sakura.menuitem1,3
sakura.menuitem2,-
sakura.menuitem3,0
sakura.menuitem4,1

kero.menuitem0,0
kero.menuitem1,1
kero.menuitem2,-
kero.menuitem3,2
```

type、nameは必須。

SSPでは、シェルに対してもhomeurlを設定しておくことで、エクスプローラなどからネットワーク更新が可能になる。

着せ替え設定の各項目については後述のそれぞれの節を参照。<br />
基本的な仕組みは、[surfaces.txt](../../shell-surfaces/index.md)で定義した、タイミングbindのanimationIDに対して、着せ替え名と着せ替えカテゴリ名を与え（sakura(kero).bindgroup\*.name,～）、またオーナードローメニュー上での配置を指定する必要がある（sakura(kero).menuitem\*,～）。

なお、\\や%で始まる文字列はさくらスクリプトや環境変数のタグと見なされ、セキュリティ上のリスクから破棄される。もし単なる文字としてそれらを含めたい場合は、\\\\や\\%などとしてエスケープする必要がある。

### 関連項目

- 目次: descript/shell/descript-txt/index.md

---

## charset,文字コード

<!-- source: descript/shell/descript-txt/charset.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** (OSの標準設定またはSSP-\>国際化-\>省略時の文字コード-\>テキスト定義)

**対応:** SSP / CROW

### 書式

`charset,文字コード`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

表示する文字コード。旧い環境との互換性を考慮する場合はShift_JIS、それ以外はUTF-8を推奨。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell/descript-txt/index.md

---

## name,シェル名

<!-- source: descript/shell/descript-txt/name.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 省略不可

**対応:** Materia / SSP / CROW

### 書式

`name,シェル名`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

そのシェルの名前。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell/descript-txt/index.md

---

## id,ID名

<!-- source: descript/shell/descript-txt/id.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 値なし

**対応:** Materia / SSP / CROW

### 書式

`id,ID名`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

そのシェルのID名。半角英数のみ。(SSPは全文字許容)<br />
今のところ起動時のコンソールのような表示に出てくる以外の用途はない。<br />
SSPは設定-一般-透明ステータス表示ウインドウを有効にする をONしないと見えない。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell/descript-txt/index.md

---

## type,種別

<!-- source: descript/shell/descript-txt/type.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 省略不可/SSPの場合はシェルフォルダ内にあるものはshellと自動識別される

**対応:** Materia / SSP / CROW

### 書式

`type,種別`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

ファイルセットの種別。シェルの場合はshell。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell/descript-txt/index.md

---

## craftman,作者名

<!-- source: descript/shell/descript-txt/craftman.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 値なし

**対応:** Materia / SSP / CROW

### 書式

`craftman,作者名`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

そのシェルの作者名。半角英数のみ。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell/descript-txt/index.md

---

## craftmanw,作者名

<!-- source: descript/shell/descript-txt/craftmanw.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 値なし

**対応:** Materia / SSP / CROW

### 書式

`craftmanw,作者名`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

そのシェルの作者名。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell/descript-txt/index.md

---

## craftmanurl,URL

<!-- source: descript/shell/descript-txt/craftmanurl.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 値なし

**対応:** Materia / SSP / CROW

### 書式

`craftmanurl,URL`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

作者のURL。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell/descript-txt/index.md

---

## homeurl,URL

<!-- source: descript/shell/descript-txt/homeurl.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 値なし

**対応:** SSP

### 書式

`homeurl,URL`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

ネットワーク更新用のURL。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell/descript-txt/index.md

---

## metainfo,URL

<!-- source: descript/shell/descript-txt/metainfo.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 値なし

**対応:** SSP 2.9.35

### 書式

`metainfo,URL`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

シェルの情報を置いた metainfo フォルダの URL。書式と意味は[ゴーストの descript.txt の metainfo](../../ghost/descript-txt/metainfo.md) と同じ。<br />
値はプロパティシステムの [metainfo](../../../list/propertysystem/property-system/general-property/metainfo.md) で取得できる。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/ghost/descript-txt/metainfo.md](descript/ghost/descript-txt/metainfo.md)
- [list/propertysystem/property-system/general-property/metainfo.md](list/propertysystem/property-system/general-property/metainfo.md)

- 目次: descript/shell/descript-txt/index.md

---

## githubrepo,URL

<!-- source: descript/shell/descript-txt/githubrepo.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 値なし

**対応:** SSP 2.9.35

### 書式

`githubrepo,URL`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

シェルの GitHub プロジェクトの URL。書式と意味は[ゴーストの descript.txt の githubrepo](../../ghost/descript-txt/githubrepo.md) と同じ。<br />
値はプロパティシステムの [githubrepo](../../../list/propertysystem/property-system/general-property/githubrepo.md) で取得できる。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/ghost/descript-txt/githubrepo.md](descript/ghost/descript-txt/githubrepo.md)
- [list/propertysystem/property-system/general-property/githubrepo.md](list/propertysystem/property-system/general-property/githubrepo.md)

- 目次: descript/shell/descript-txt/index.md

---

## uuid_base,文字列

<!-- source: descript/shell/descript-txt/uuid_base.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 値なし

**対応:** SSP 2.9.35

### 書式

`uuid_base,文字列`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

UUID の衝突を防ぐためのベース文字列。書式と意味は[ゴーストの descript.txt の uuid_base](../../ghost/descript-txt/uuid_base.md) と同じ。<br />
値はプロパティシステムの [uuid_base](../../../list/propertysystem/property-system/general-property/uuid_base.md) で取得できる。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/ghost/descript-txt/uuid_base.md](descript/ghost/descript-txt/uuid_base.md)
- [list/propertysystem/property-system/general-property/uuid_base.md](list/propertysystem/property-system/general-property/uuid_base.md)

- 目次: descript/shell/descript-txt/index.md

---

## readme,ファイル名

<!-- source: descript/shell/descript-txt/readme.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** readme.txt

**対応:** Materia / SSP

### 書式

`readme,ファイル名`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

インストール時やメニューから開かれるシェルの説明テキストファイル名。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell/descript-txt/index.md

---

## readme.charset,文字コード

<!-- source: descript/shell/descript-txt/readme.charset.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** (OSの標準設定またはSSP-\>国際化-\>省略時の文字コード-\>readme)

**対応:** SSP 2.5.10

### 書式

`readme.charset,文字コード`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

説明テキストファイルの文字コード。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell/descript-txt/index.md

---

## menu,hidden

<!-- source: descript/shell/descript-txt/menu.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 値なし

**対応:** SSP

### 書式

`menu,hidden`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

シェルをゴーストのシェル切り替えメニューに表示しなくなる。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell/descript-txt/index.md

---

## sakura.name,名前

<!-- source: descript/shell/descript-txt/sakura.name.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 省略不可

**対応:** Materia / SSP / CROW

### 書式

`sakura.name,名前`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

本題側のゴーストの名前。

ゴースト側のdescript.txtにも書ける。シェル側に書かれていればシェル側が優先され、書かれていなければゴースト側の値が使われる。ただし、ゴースト側の[name.allowoverride](../../ghost/descript-txt/name.allowoverride.md)が0のときは、シェル側の指定は使われない。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/ghost/descript-txt/name.allowoverride.md](descript/ghost/descript-txt/name.allowoverride.md)

- 目次: descript/shell/descript-txt/index.md

---

## sakura.name2,名前

<!-- source: descript/shell/descript-txt/sakura.name2.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 値なし

**対応:** SSP

### 書式

`sakura.name2,名前`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

本題側のゴーストの名前。愛称等。

ゴースト側のdescript.txtにも書ける。シェル側に書かれていればシェル側が優先され、書かれていなければゴースト側の値が使われる。ただし、ゴースト側の[name.allowoverride](../../ghost/descript-txt/name.allowoverride.md)が0のときは、シェル側の指定は使われない。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/ghost/descript-txt/name.allowoverride.md](descript/ghost/descript-txt/name.allowoverride.md)

- 目次: descript/shell/descript-txt/index.md

---

## sakura.friend.name,名前

<!-- source: descript/shell/descript-txt/sakura.friend.name.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 値なし

**対応:** SSP

### 書式

`sakura.friend.name,名前`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

環境変数`%friendname`の値になる名前。

ゴースト側のdescript.txtにも書ける。シェル側に書かれていればシェル側が優先され、書かれていなければゴースト側の値が使われる。ただし、ゴースト側の[name.allowoverride](../../ghost/descript-txt/name.allowoverride.md)が0のときは、シェル側の指定は使われない。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/ghost/descript-txt/name.allowoverride.md](descript/ghost/descript-txt/name.allowoverride.md)

- 目次: descript/shell/descript-txt/index.md

---

## kero.name,名前

<!-- source: descript/shell/descript-txt/kero.name.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 省略不可/SSPの場合省略した場合はsakura.name　※ウインドウのタイトル設定に使用される

**対応:** Materia / SSP / CROW

### 書式

`kero.name,名前`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

相方側のゴーストの名前。

ゴースト側のdescript.txtにも書ける。シェル側に書かれていればシェル側が優先され、書かれていなければゴースト側の値が使われる。ただし、ゴースト側の[name.allowoverride](../../ghost/descript-txt/name.allowoverride.md)が0のときは、シェル側の指定は使われない。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/ghost/descript-txt/name.allowoverride.md](descript/ghost/descript-txt/name.allowoverride.md)

- 目次: descript/shell/descript-txt/index.md

---

## char\*.name,名前

<!-- source: descript/shell/descript-txt/char-star-.name.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 省略可。　※ウインドウのタイトル設定に使用される

**対応:** SSP 2.6.66

### 書式

`char\*.name,名前`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

`\p[*]`の名前。

ゴースト側のdescript.txtにも書ける。シェル側に書かれていればシェル側が優先され、書かれていなければゴースト側の値が使われる。ただし、ゴースト側の[name.allowoverride](../../ghost/descript-txt/name.allowoverride.md)が0のときは、シェル側の指定は使われない。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/ghost/descript-txt/name.allowoverride.md](descript/ghost/descript-txt/name.allowoverride.md)

- 目次: descript/shell/descript-txt/index.md

---

## sakura.seriko.defaultsurface,数値

<!-- source: descript/shell/descript-txt/sakura.seriko.defaultsurface.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 0

**対応:** SSP

### 書式

`sakura.seriko.defaultsurface,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

本体側のゴーストのデフォルトのサーフェス番号。

ゴースト側のdescript.txtにも書ける。シェル側に書かれていればシェル側が優先され、書かれていなければゴースト側の値が使われる。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell/descript-txt/index.md

---

## kero.seriko.defaultsurface,数値

<!-- source: descript/shell/descript-txt/kero.seriko.defaultsurface.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 10

**対応:** SSP

### 書式

`kero.seriko.defaultsurface,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

相方側のゴーストのデフォルトのサーフェス番号。

ゴースト側のdescript.txtにも書ける。シェル側に書かれていればシェル側が優先され、書かれていなければゴースト側の値が使われる。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell/descript-txt/index.md

---

## char\*.seriko.defaultsurface,数値

<!-- source: descript/shell/descript-txt/char-star-.seriko.defaultsurface.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 10

**対応:** SSP

### 書式

`char\*.seriko.defaultsurface,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

`\p[*]`のゴーストのデフォルトのサーフェス番号。

ゴースト側のdescript.txtにも書ける。シェル側に書かれていればシェル側が優先され、書かれていなければゴースト側の値が使われる。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell/descript-txt/index.md

---

## balloon.defaultsurface,数値

<!-- source: descript/shell/descript-txt/balloon.defaultsurface.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 0

**対応:** SSP

### 書式

`balloon.defaultsurface,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

バルーンのデフォルトのサーフェス番号。全てのキャラクターに共通で使われる。<br />
[sakura.balloon.defaultsurface](sakura.balloon.defaultsurface.md)・[kero.balloon.defaultsurface](kero.balloon.defaultsurface.md)・[char\*.balloon.defaultsurface](char-star-.balloon.defaultsurface.md)でキャラクターごとに指定した場合は、そちらが優先される(ゴースト側・シェル側のどちらで指定したものでも同じ)。

ゴースト側のdescript.txtにも書ける。シェル側に書かれていればシェル側が優先され、書かれていなければゴースト側の値が使われる。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell/descript-txt/sakura.balloon.defaultsurface.md](descript/shell/descript-txt/sakura.balloon.defaultsurface.md)
- [descript/shell/descript-txt/kero.balloon.defaultsurface.md](descript/shell/descript-txt/kero.balloon.defaultsurface.md)
- [descript/shell/descript-txt/char-star-.balloon.defaultsurface.md](descript/shell/descript-txt/char-star-.balloon.defaultsurface.md)

- 目次: descript/shell/descript-txt/index.md

---

## sakura.balloon.defaultsurface,数値

<!-- source: descript/shell/descript-txt/sakura.balloon.defaultsurface.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 0

**対応:** SSP

### 書式

`sakura.balloon.defaultsurface,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

本体側のバルーンのデフォルトのサーフェス番号。

ゴースト側のdescript.txtにも書ける。シェル側に書かれていればシェル側が優先され、書かれていなければゴースト側の値が使われる。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell/descript-txt/index.md

---

## kero.balloon.defaultsurface,数値

<!-- source: descript/shell/descript-txt/kero.balloon.defaultsurface.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 0

**対応:** SSP

### 書式

`kero.balloon.defaultsurface,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

相方側のバルーンのデフォルトのサーフェス番号。

ゴースト側のdescript.txtにも書ける。シェル側に書かれていればシェル側が優先され、書かれていなければゴースト側の値が使われる。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell/descript-txt/index.md

---

## char\*.balloon.defaultsurface,数値

<!-- source: descript/shell/descript-txt/char-star-.balloon.defaultsurface.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 0

**対応:** SSP

### 書式

`char\*.balloon.defaultsurface,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

`\p[*]`のバルーンのデフォルトのサーフェス番号。

ゴースト側のdescript.txtにも書ける。シェル側に書かれていればシェル側が優先され、書かれていなければゴースト側の値が使われる。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell/descript-txt/index.md

---

## seriko.zorder,スコープID,スコープID,...

<!-- source: descript/shell/descript-txt/seriko.zorder.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 値なし

**対応:** SSP 2.4/2.9.35(front,back記法)

### 書式

`seriko.zorder,スコープID,スコープID,...`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

[`\![set,zorder,スコープID,スコープID,...]`](../../../list/sakura-script/surface/bang-set-zorder-ID-ID.md)のdescript版。タグを実行しなくてもあらかじめ設定できる。

`front`・`back`の記法も使える(SSP 2.9.35以降)。descript.txtは1行しか書けないので、`front`と`back`は同じ行に続けて書く。<br />
例：`seriko.zorder,front,0` → `\0`を最前面にする。<br />
例：`seriko.zorder,back,0,front,2,1` → `\0`を最背面、`\p[2]`・`\p[1]`の順に最前面側へ並べる。

ゴースト側のdescript.txtにも書ける。シェル側に書かれていればシェル側が優先され、書かれていなければゴースト側の値が使われる。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/sakura-script/surface/bang-set-zorder-ID-ID.md](list/sakura-script/surface/bang-set-zorder-ID-ID.md)

- 目次: descript/shell/descript-txt/index.md

---

## seriko.sticky-window,スコープID,スコープID,...

<!-- source: descript/shell/descript-txt/seriko.sticky-window.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 値なし

**対応:** SSP 2.4

### 書式

`seriko.sticky-window,スコープID,スコープID,...`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

[`\![set,sticky-window,スコープID,スコープID,...]`](../../../list/sakura-script/surface/bang-set-sticky-window-ID-ID.md)のdescript版。タグを実行しなくてもあらかじめ設定できる。

ゴースト側のdescript.txtにも書ける。シェル側に書かれていればシェル側が優先され、書かれていなければゴースト側の値が使われる。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/sakura-script/surface/bang-set-sticky-window-ID-ID.md](list/sakura-script/surface/bang-set-sticky-window-ID-ID.md)

- 目次: descript/shell/descript-txt/index.md

---

## seriko.dpi,推奨DPI

<!-- source: descript/shell/descript-txt/seriko.dpi.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 96

**対応:** SSP 2.7.21

### 書式

`seriko.dpi,推奨DPI`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

このシェルで推奨する画面のDPI値。何も指定しなければWindows標準の96固定となる。<br />
シェルを創った環境のWindows設定で システム-ディスプレイ-拡大縮小を確認し、以下の対照表に合わせて値を選ぶとよい。

- 100% - 96
- 125% - 120
- 150% - 144
- 175% - 168
- 200% - 192

目安：4Kモニタなら144(150%)、最近のノートPCなら120-144(125-150%)

ゴースト側のdescript.txtにも書ける。シェル側に書かれていればシェル側が優先され、書かれていなければゴースト側の値が使われる。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell/descript-txt/index.md

---

## seriko.alignmenttodesktop,位置情報

<!-- source: descript/shell/descript-txt/seriko.alignmenttodesktop.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** bottom

**対応:** SSP / CROW

### 書式

`seriko.alignmenttodesktop,位置情報`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

全体のサーフェスのデフォルト[※表示位置情報](note-1.md#サーフェスの位置情報)。<br />
ゴースト側指定より優先度が高く、シェル側個別指定（[sakura.seriko.alignmenttodesktop](sakura.seriko.alignmenttodesktop.md)など）より優先度が低い。<br />
※ゴースト側全体指定＜ゴースト側スコープ個別指定＜これ＜シェル側スコープ個別指定

ゴースト側のdescript.txtにも書ける。シェル側に書かれていればシェル側が優先され、書かれていなければゴースト側の値が使われる。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell/descript-txt/note-1.md](descript/shell/descript-txt/note-1.md)
- [descript/shell/descript-txt/sakura.seriko.alignmenttodesktop.md](descript/shell/descript-txt/sakura.seriko.alignmenttodesktop.md)

- 目次: descript/shell/descript-txt/index.md

---

## sakura.seriko.alignmenttodesktop,位置情報

<!-- source: descript/shell/descript-txt/sakura.seriko.alignmenttodesktop.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 値なし

**対応:** SSP

### 書式

`sakura.seriko.alignmenttodesktop,位置情報`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

本体側のデフォルト[※表示位置情報](note-1.md#サーフェスの位置情報)。<br />
シェル側全体指定（[seriko.alignmenttodesktop](seriko.alignmenttodesktop.md)）より優先度が高い。すなわち全てのalignmenttodesktop系指定で一番優先度が高い。<br />
※ゴースト側全体指定＜ゴースト側スコープ個別指定＜シェル側全体指定＜これ

ゴースト側のdescript.txtにも書ける。シェル側に書かれていればシェル側が優先され、書かれていなければゴースト側の値が使われる。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell/descript-txt/note-1.md](descript/shell/descript-txt/note-1.md)
- [descript/shell/descript-txt/seriko.alignmenttodesktop.md](descript/shell/descript-txt/seriko.alignmenttodesktop.md)

- 目次: descript/shell/descript-txt/index.md

---

## kero.seriko.alignmenttodesktop,位置情報

<!-- source: descript/shell/descript-txt/kero.seriko.alignmenttodesktop.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 値なし

**対応:** SSP

### 書式

`kero.seriko.alignmenttodesktop,位置情報`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

相方側のデフォルト[※表示位置情報](note-1.md#サーフェスの位置情報)。<br />
シェル側全体指定（[seriko.alignmenttodesktop](seriko.alignmenttodesktop.md)）より優先度が高い。すなわち全てのalignmenttodesktop系指定で一番優先度が高い。<br />
※ゴースト側全体指定＜ゴースト側スコープ個別指定＜シェル側全体指定＜これ

ゴースト側のdescript.txtにも書ける。シェル側に書かれていればシェル側が優先され、書かれていなければゴースト側の値が使われる。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell/descript-txt/note-1.md](descript/shell/descript-txt/note-1.md)
- [descript/shell/descript-txt/seriko.alignmenttodesktop.md](descript/shell/descript-txt/seriko.alignmenttodesktop.md)

- 目次: descript/shell/descript-txt/index.md

---

## char\*.seriko.alignmenttodesktop,位置情報

<!-- source: descript/shell/descript-txt/char-star-.seriko.alignmenttodesktop.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 値なし

**対応:** SSP

### 書式

`char\*.seriko.alignmenttodesktop,位置情報`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

2人目以降の相方側のデフォルト[※表示位置情報](note-1.md#サーフェスの位置情報)。<br />
シェル側全体指定（[seriko.alignmenttodesktop](seriko.alignmenttodesktop.md)）より優先度が高い。すなわち全てのalignmenttodesktop系指定で一番優先度が高い。<br />
※ゴースト側全体指定＜ゴースト側スコープ個別指定＜シェル側全体指定＜これ

ゴースト側のdescript.txtにも書ける。シェル側に書かれていればシェル側が優先され、書かれていなければゴースト側の値が使われる。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell/descript-txt/note-1.md](descript/shell/descript-txt/note-1.md)
- [descript/shell/descript-txt/seriko.alignmenttodesktop.md](descript/shell/descript-txt/seriko.alignmenttodesktop.md)

- 目次: descript/shell/descript-txt/index.md

---

## seriko.overlap.ratio,縮小率

<!-- source: descript/shell/descript-txt/seriko.overlap.ratio.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 80（従来の判定と同じ）

**対応:** SSP 2.9.45

### 書式

`seriko.overlap.ratio,縮小率`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

全体の、見切れ・重なりの判定に使う矩形（重なり判定範囲）の縮小率。[OnOverlap](../../../list/shiori-event/overlap/OnOverlap.md)・[OnOffscreen](../../../list/shiori-event/overlap/OnOffscreen.md)・[OnOtherOverlap](../../../list/shiori-event/overlap/OnOtherOverlap.md)・[OnOtherOffscreen](../../../list/shiori-event/overlap/OnOtherOffscreen.md)と、`#kasanari`・`#mikire`・`#mikirezu`の判定に効く。マウスの当たり判定（collision）には影響しない。<br />
値は整数のパーセント。サーフェスの実描画矩形（透明部分を除いた外形。50ピクセル未満のときはアニメーションを含めた外形）の中心を保ったまま、幅と高さに同じ率を掛ける。`100`で縮めず、`100`を超えると広げる（影やオーラまで判定に含めたいとき）。<br />
有効なのは`10`以上`200`以下の整数。範囲外や整数でない値（`80.5`、`80%`など）は無視され、警告がエラーログに出る。<br />
全体のほか、`sakura.`（本体側）・`kero.`（相方側）・`char*.`（2人目以降の相方側）を前に付けて、スコープごとにも指定できる（[sakura.seriko.overlap.ratio](sakura.seriko.overlap.ratio.md)・[kero.seriko.overlap.ratio](kero.seriko.overlap.ratio.md)・[char\*.seriko.overlap.ratio](char-star-.seriko.overlap.ratio.md)）。

ゴースト側のdescript.txtにも書ける。優先度は[seriko.alignmenttodesktop](seriko.alignmenttodesktop.md)と同じで、後に読んだものが勝つ。<br />
※ゴースト側全体指定＜ゴースト側スコープ個別指定＜これ＜シェル側スコープ個別指定（[sakura.seriko.overlap.ratio](sakura.seriko.overlap.ratio.md)など）<br />
シェル側で全体指定を書くと、それより前に書かれたスコープ個別指定（ゴースト側のものも含む）は消える。

### 使用例

```
seriko.overlap.ratio,100
sakura.seriko.overlap.ratio,60
```

### 関連項目

- [list/shiori-event/overlap/OnOverlap.md](list/shiori-event/overlap/OnOverlap.md)
- [list/shiori-event/overlap/OnOffscreen.md](list/shiori-event/overlap/OnOffscreen.md)
- [list/shiori-event/overlap/OnOtherOverlap.md](list/shiori-event/overlap/OnOtherOverlap.md)
- [list/shiori-event/overlap/OnOtherOffscreen.md](list/shiori-event/overlap/OnOtherOffscreen.md)
- [descript/shell/descript-txt/sakura.seriko.overlap.ratio.md](descript/shell/descript-txt/sakura.seriko.overlap.ratio.md)
- [descript/shell/descript-txt/kero.seriko.overlap.ratio.md](descript/shell/descript-txt/kero.seriko.overlap.ratio.md)
- [descript/shell/descript-txt/char-star-.seriko.overlap.ratio.md](descript/shell/descript-txt/char-star-.seriko.overlap.ratio.md)
- [descript/shell/descript-txt/seriko.alignmenttodesktop.md](descript/shell/descript-txt/seriko.alignmenttodesktop.md)

- 目次: descript/shell/descript-txt/index.md

---

## sakura.seriko.overlap.ratio,縮小率

<!-- source: descript/shell/descript-txt/sakura.seriko.overlap.ratio.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 値なし（全体指定、無ければ80）

**対応:** SSP 2.9.45

### 書式

`sakura.seriko.overlap.ratio,縮小率`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

本体側の、見切れ・重なりの判定に使う矩形（重なり判定範囲）の縮小率。値の意味・有効範囲・影響は[seriko.overlap.ratio](seriko.overlap.ratio.md)と同じ。<br />
全体指定（[seriko.overlap.ratio](seriko.overlap.ratio.md)）より優先度が高い。<br />
※ゴースト側全体指定＜ゴースト側スコープ個別指定＜シェル側全体指定＜これ

ゴースト側のdescript.txtにも書ける。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell/descript-txt/seriko.overlap.ratio.md](descript/shell/descript-txt/seriko.overlap.ratio.md)

- 目次: descript/shell/descript-txt/index.md

---

## kero.seriko.overlap.ratio,縮小率

<!-- source: descript/shell/descript-txt/kero.seriko.overlap.ratio.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 値なし（全体指定、無ければ80）

**対応:** SSP 2.9.45

### 書式

`kero.seriko.overlap.ratio,縮小率`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

相方側の、見切れ・重なりの判定に使う矩形（重なり判定範囲）の縮小率。値の意味・有効範囲・影響は[seriko.overlap.ratio](seriko.overlap.ratio.md)と同じ。<br />
全体指定（[seriko.overlap.ratio](seriko.overlap.ratio.md)）より優先度が高い。<br />
※ゴースト側全体指定＜ゴースト側スコープ個別指定＜シェル側全体指定＜これ

ゴースト側のdescript.txtにも書ける。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell/descript-txt/seriko.overlap.ratio.md](descript/shell/descript-txt/seriko.overlap.ratio.md)

- 目次: descript/shell/descript-txt/index.md

---

## char\*.seriko.overlap.ratio,縮小率

<!-- source: descript/shell/descript-txt/char-star-.seriko.overlap.ratio.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 値なし（全体指定、無ければ80）

**対応:** SSP 2.9.45

### 書式

`char\*.seriko.overlap.ratio,縮小率`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

2人目以降の相方側の、見切れ・重なりの判定に使う矩形（重なり判定範囲）の縮小率。値の意味・有効範囲・影響は[seriko.overlap.ratio](seriko.overlap.ratio.md)と同じ。<br />
全体指定（[seriko.overlap.ratio](seriko.overlap.ratio.md)）より優先度が高い。<br />
※ゴースト側全体指定＜ゴースト側スコープ個別指定＜シェル側全体指定＜これ

ゴースト側のdescript.txtにも書ける。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell/descript-txt/seriko.overlap.ratio.md](descript/shell/descript-txt/seriko.overlap.ratio.md)

- 目次: descript/shell/descript-txt/index.md

---

## sakura.defaultx,X座標

<!-- source: descript/shell/descript-txt/sakura.defaultx.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 値なし(本体側はプライマリモニタの作業領域の右下に置かれる)

**対応:** SSP

### 書式

`sakura.defaultx,X座標`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

本体側(`\0`)の既定位置のX座標。サーフェスの基準点(通常はサーフェスの中央下)をこの位置に置く。\[2.9.13\]<br />
値の書式と意味(単位・座標系・負の値・--の扱い・無効になる条件)は、SHIORIリソースの[sakura.defaultx](../../../list/shiori-resource/ghost/sakura.defaultx.md)と同じ。<br />
優先順位はSHIORIリソース＞シェル側のdescript.txt(これ)＞ゴースト側のdescript.txt。<br />
同じdescript.txtに[sakura.defaultleft](sakura.defaultleft.md)も書かれている場合は、こちら(defaultx)が優先される。

ゴースト側のdescript.txtにも書ける。シェル側に書かれていればシェル側が優先され、書かれていなければゴースト側の値が使われる。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-resource/ghost/sakura.defaultx.md](list/shiori-resource/ghost/sakura.defaultx.md)
- [descript/shell/descript-txt/sakura.defaultleft.md](descript/shell/descript-txt/sakura.defaultleft.md)

- 目次: descript/shell/descript-txt/index.md

---

## kero.defaultx,X座標

<!-- source: descript/shell/descript-txt/kero.defaultx.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 値なし(本体側の左隣に置かれる)

**対応:** SSP

### 書式

`kero.defaultx,X座標`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

相方側(`\1`)の既定位置のX座標。[sakura.defaultx](sakura.defaultx.md)と同様。\[2.9.13\]

ゴースト側のdescript.txtにも書ける。シェル側に書かれていればシェル側が優先され、書かれていなければゴースト側の値が使われる。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell/descript-txt/sakura.defaultx.md](descript/shell/descript-txt/sakura.defaultx.md)

- 目次: descript/shell/descript-txt/index.md

---

## char\*.defaultx,X座標

<!-- source: descript/shell/descript-txt/char-star-.defaultx.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 値なし(1つ前のキャラクターの左隣に置かれる)

**対応:** SSP

### 書式

`char\*.defaultx,X座標`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

\*番目のキャラクター(`\p[*]`)の既定位置のX座標。[sakura.defaultx](sakura.defaultx.md)と同様。\[2.9.13\]

ゴースト側のdescript.txtにも書ける。シェル側に書かれていればシェル側が優先され、書かれていなければゴースト側の値が使われる。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell/descript-txt/sakura.defaultx.md](descript/shell/descript-txt/sakura.defaultx.md)

- 目次: descript/shell/descript-txt/index.md

---

## sakura.defaulty,Y座標

<!-- source: descript/shell/descript-txt/sakura.defaulty.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 値なし(本体側は作業領域の下端に置かれる)

**対応:** SSP

### 書式

`sakura.defaulty,Y座標`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

本体側(`\0`)の既定位置のY座標。サーフェスの基準点(通常はサーフェスの中央下)をこの位置に置く。\[2.9.13\]<br />
値の書式と意味(単位・座標系・負の値・--の扱い・無効になる条件)は、SHIORIリソースの[sakura.defaulty](../../../list/shiori-resource/ghost/sakura.defaulty.md)と同じ。<br />
優先順位はSHIORIリソース＞シェル側のdescript.txt(これ)＞ゴースト側のdescript.txt。<br />
同じdescript.txtに[sakura.defaulttop](sakura.defaulttop.md)も書かれている場合は、こちら(defaulty)が優先される。

ゴースト側のdescript.txtにも書ける。シェル側に書かれていればシェル側が優先され、書かれていなければゴースト側の値が使われる。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-resource/ghost/sakura.defaulty.md](list/shiori-resource/ghost/sakura.defaulty.md)
- [descript/shell/descript-txt/sakura.defaulttop.md](descript/shell/descript-txt/sakura.defaulttop.md)

- 目次: descript/shell/descript-txt/index.md

---

## kero.defaulty,Y座標

<!-- source: descript/shell/descript-txt/kero.defaulty.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 値なし(本体側と同じ高さに置かれる)

**対応:** SSP

### 書式

`kero.defaulty,Y座標`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

相方側(`\1`)の既定位置のY座標。[sakura.defaulty](sakura.defaulty.md)と同様。\[2.9.13\]

ゴースト側のdescript.txtにも書ける。シェル側に書かれていればシェル側が優先され、書かれていなければゴースト側の値が使われる。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell/descript-txt/sakura.defaulty.md](descript/shell/descript-txt/sakura.defaulty.md)

- 目次: descript/shell/descript-txt/index.md

---

## char\*.defaulty,Y座標

<!-- source: descript/shell/descript-txt/char-star-.defaulty.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 値なし(1つ前のキャラクターと同じ高さに置かれる)

**対応:** SSP

### 書式

`char\*.defaulty,Y座標`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

\*番目のキャラクター(`\p[*]`)の既定位置のY座標。[sakura.defaulty](sakura.defaulty.md)と同様。\[2.9.13\]

ゴースト側のdescript.txtにも書ける。シェル側に書かれていればシェル側が優先され、書かれていなければゴースト側の値が使われる。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell/descript-txt/sakura.defaulty.md](descript/shell/descript-txt/sakura.defaulty.md)

- 目次: descript/shell/descript-txt/index.md

---

## sakura.defaultleft,X座標

<!-- source: descript/shell/descript-txt/sakura.defaultleft.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 値なし(本体側はプライマリモニタの作業領域の右下に置かれる)

**対応:** SSP

### 書式

`sakura.defaultleft,X座標`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

本体側(`\0`)の既定位置のX座標。キャラクターウィンドウの左端をこの位置に置く。<br />
値の書式と意味(単位・座標系・負の値・--の扱い・無効になる条件)は、SHIORIリソースの[sakura.defaultleft](../../../list/shiori-resource/ghost/sakura.defaultleft.md)と同じ。負の値は右端からの余白になる。\[2.9.13\]<br />
優先順位はSHIORIリソース＞シェル側のdescript.txt(これ)＞ゴースト側のdescript.txt。同じdescript.txtに[sakura.defaultx](sakura.defaultx.md)も書かれている場合はそちらが優先される。

ゴースト側のdescript.txtにも書ける。シェル側に書かれていればシェル側が優先され、書かれていなければゴースト側の値が使われる。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-resource/ghost/sakura.defaultleft.md](list/shiori-resource/ghost/sakura.defaultleft.md)
- [descript/shell/descript-txt/sakura.defaultx.md](descript/shell/descript-txt/sakura.defaultx.md)

- 目次: descript/shell/descript-txt/index.md

---

## kero.defaultleft,X座標

<!-- source: descript/shell/descript-txt/kero.defaultleft.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 値なし(本体側の左隣に置かれる)

**対応:** SSP

### 書式

`kero.defaultleft,X座標`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

相方側(`\1`)の既定位置のX座標。[sakura.defaultleft](sakura.defaultleft.md)と同様。

ゴースト側のdescript.txtにも書ける。シェル側に書かれていればシェル側が優先され、書かれていなければゴースト側の値が使われる。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell/descript-txt/sakura.defaultleft.md](descript/shell/descript-txt/sakura.defaultleft.md)

- 目次: descript/shell/descript-txt/index.md

---

## char\*.defaultleft,X座標

<!-- source: descript/shell/descript-txt/char-star-.defaultleft.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 値なし(1つ前のキャラクターの左隣に置かれる)

**対応:** SSP

### 書式

`char\*.defaultleft,X座標`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

\*番目のキャラクター(`\p[*]`)の既定位置のX座標。[sakura.defaultleft](sakura.defaultleft.md)と同様。

ゴースト側のdescript.txtにも書ける。シェル側に書かれていればシェル側が優先され、書かれていなければゴースト側の値が使われる。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell/descript-txt/sakura.defaultleft.md](descript/shell/descript-txt/sakura.defaultleft.md)

- 目次: descript/shell/descript-txt/index.md

---

## sakura.defaulttop,Y座標

<!-- source: descript/shell/descript-txt/sakura.defaulttop.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 値なし(本体側は作業領域の下端に置かれる)

**対応:** SSP

### 書式

`sakura.defaulttop,Y座標`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

本体側(`\0`)の既定位置のY座標。キャラクターウィンドウの上端をこの位置に置く。<br />
値の書式と意味(単位・座標系・負の値・--の扱い・無効になる条件)は、SHIORIリソースの[sakura.defaulttop](../../../list/shiori-resource/ghost/sakura.defaulttop.md)と同じ。負の値は下端からの余白になる。\[2.9.13\]<br />
[seriko.alignmenttodesktop](seriko.alignmenttodesktop.md)がfreeである場合など、上端/下端に沿わない設定のときだけ有効。<br />
優先順位はSHIORIリソース＞シェル側のdescript.txt(これ)＞ゴースト側のdescript.txt。同じdescript.txtに[sakura.defaulty](sakura.defaulty.md)も書かれている場合はそちらが優先される。

ゴースト側のdescript.txtにも書ける。シェル側に書かれていればシェル側が優先され、書かれていなければゴースト側の値が使われる。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-resource/ghost/sakura.defaulttop.md](list/shiori-resource/ghost/sakura.defaulttop.md)
- [descript/shell/descript-txt/seriko.alignmenttodesktop.md](descript/shell/descript-txt/seriko.alignmenttodesktop.md)
- [descript/shell/descript-txt/sakura.defaulty.md](descript/shell/descript-txt/sakura.defaulty.md)

- 目次: descript/shell/descript-txt/index.md

---

## kero.defaulttop,Y座標

<!-- source: descript/shell/descript-txt/kero.defaulttop.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 値なし(本体側と同じ高さに置かれる)

**対応:** SSP

### 書式

`kero.defaulttop,Y座標`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

相方側(`\1`)の既定位置のY座標。[sakura.defaulttop](sakura.defaulttop.md)と同様。

ゴースト側のdescript.txtにも書ける。シェル側に書かれていればシェル側が優先され、書かれていなければゴースト側の値が使われる。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell/descript-txt/sakura.defaulttop.md](descript/shell/descript-txt/sakura.defaulttop.md)

- 目次: descript/shell/descript-txt/index.md

---

## char\*.defaulttop,Y座標

<!-- source: descript/shell/descript-txt/char-star-.defaulttop.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 値なし(1つ前のキャラクターと同じ高さに置かれる)

**対応:** SSP

### 書式

`char\*.defaulttop,Y座標`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

\*番目のキャラクター(`\p[*]`)の既定位置のY座標。[sakura.defaulttop](sakura.defaulttop.md)と同様。

ゴースト側のdescript.txtにも書ける。シェル側に書かれていればシェル側が優先され、書かれていなければゴースト側の値が使われる。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell/descript-txt/sakura.defaulttop.md](descript/shell/descript-txt/sakura.defaulttop.md)

- 目次: descript/shell/descript-txt/index.md

---

## don't need onmousemove,数値

<!-- source: descript/shell/descript-txt/don-t.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 0

**対応:** Materia / SSP

### 書式

`don't need onmousemove,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

1でOnMouseMoveを送らなくなる。

別名として`disable.onmousemove`も使える(SSPのみ)。

ゴースト側のdescript.txtにも書ける。シェル側に書かれていればシェル側が優先され、書かれていなければゴースト側の値が使われる。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell/descript-txt/index.md

---

## don't need bind,数値

<!-- source: descript/shell/descript-txt/don-t-2.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 0

**対応:** Materia / SSP

### 書式

`don't need bind,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

1で着せ替えを無効にする。

別名として`disable.bind`も使える(SSPのみ)。

ゴースト側のdescript.txtにも書ける。シェル側に書かれていればシェル側が優先され、書かれていなければゴースト側の値が使われる。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell/descript-txt/index.md

---

## don't need seriko talk,数値

<!-- source: descript/shell/descript-txt/don-t-3.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 0

**対応:** Materia / SSP

### 書式

`don't need seriko talk,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

1でSERIKO talkメソッド(口パク)機能を無効化する。

別名として`disable.seriko.talk`も使える(SSPのみ)。

ゴースト側のdescript.txtにも書ける。シェル側に書かれていればシェル側が優先され、書かれていなければゴースト側の値が使われる。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell/descript-txt/index.md

---

## balloon.dontmove,true

<!-- source: descript/shell/descript-txt/balloon.dontmove.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** false

**対応:** SSP

### 書式

`balloon.dontmove,true`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

バルーン位置調整の標準設定をOFFにする。

ゴースト側のdescript.txtにも書ける。シェル側に書かれていればシェル側が優先され、書かれていなければゴースト側の値が使われる。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell/descript-txt/index.md

---

## balloon.syncscale,true

<!-- source: descript/shell/descript-txt/balloon.syncscale.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** false

**対応:** SSP 2.7 RC1

### 書式

`balloon.syncscale,true`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

バルーン拡大縮小率のゴーストとの連動を強制的にONにする(trueのみ有効)。<br />
ユーザーの操作を阻害するので、濫用しないこと。

ゴースト側のdescript.txtにも書ける。シェル側に書かれていればシェル側が優先され、書かれていなければゴースト側の値が使われる。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell/descript-txt/index.md

---

## cursor,ファイル名 / mousecursor,ファイル名

<!-- source: descript/shell/descript-txt/cursor.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** OSで設定されたカーソル(指先) (system:finger)

**対応:** Materia / SSP / CROW

### 書式

`cursor,ファイル名 / mousecursor,ファイル名`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

ゴーストの操作できる部分に使用するカーソル（指先）。mousecursorと書けるのはSSP 2.5.41から。

ゴースト側のdescript.txtにも書ける。シェル側に書かれていればシェル側が優先され、書かれていなければゴースト側の値が使われる。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell/descript-txt/index.md

---

## mousecursor.text,ファイル名

<!-- source: descript/shell/descript-txt/mousecursor.text.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** OSで設定されたカーソル(I型) (system:text)

**対応:** SSP 2.5.41

### 書式

`mousecursor.text,ファイル名`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

ゴーストの入力ボックスに使用するカーソル(I-BEAM)。

ゴースト側のdescript.txtにも書ける。シェル側に書かれていればシェル側が優先され、書かれていなければゴースト側の値が使われる。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell/descript-txt/index.md

---

## mousecursor.wait,ファイル名

<!-- source: descript/shell/descript-txt/mousecursor.wait.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** OSで設定されたカーソル(腕時計) (system:wait)

**対応:** SSP 2.5.43

### 書式

`mousecursor.wait,ファイル名`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

ゴーストがなにか処理中で応答できないときに使用するカーソル(腕時計型)。

ゴースト側のdescript.txtにも書ける。シェル側に書かれていればシェル側が優先され、書かれていなければゴースト側の値が使われる。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell/descript-txt/index.md

---

## mousecursor.hand,ファイル名

<!-- source: descript/shell/descript-txt/mousecursor.hand.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 手の形をしたカーソル (system:hand)

**対応:** SSP 2.6.11

### 書式

`mousecursor.hand,ファイル名`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

ゴーストの掴める部分を示すカーソル（手を開いた形）。通常はBust当たり判定に自動で使用される。

ゴースト側のdescript.txtにも書ける。シェル側に書かれていればシェル側が優先され、書かれていなければゴースト側の値が使われる。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell/descript-txt/index.md

---

## mousecursor.grip,ファイル名

<!-- source: descript/shell/descript-txt/mousecursor.grip.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 手を握ったカーソル (system:grip)

**対応:** SSP 2.6.11

### 書式

`mousecursor.grip,ファイル名`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

ゴーストの掴める部分を掴んだ状態を示すカーソル（手を握った形）。通常はBust当たり判定でマウスボタンを押した状態に自動で使用される。

ゴースト側のdescript.txtにも書ける。シェル側に書かれていればシェル側が優先され、書かれていなければゴースト側の値が使われる。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell/descript-txt/index.md

---

## mousecursor.arrow,ファイル名

<!-- source: descript/shell/descript-txt/mousecursor.arrow.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 矢印カーソル (system:arrow)

**対応:** SSP 2.6.11

### 書式

`mousecursor.arrow,ファイル名`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

ゴーストの操作できない部分を示すカーソル（矢印）。

ゴースト側のdescript.txtにも書ける。シェル側に書かれていればシェル側が優先され、書かれていなければゴースト側の値が使われる。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell/descript-txt/index.md

---

## balloon,バルーン名

<!-- source: descript/shell/descript-txt/balloon.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** ghostのdescript設定

**対応:** SSP

### 書式

`balloon,バルーン名`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

このシェルの標準バルーン名。このシェルに切り替えたときに使うバルーンの候補になる。<br />
切り替え先のバルーンは次の順で決まる。上にあるものが優先される。

1. このシェルを使っている間に、ユーザーがバルーンを切り替えた履歴があれば、そのバルーン
2. ゴースト側の[recommended.balloon](../../ghost/recommended-balloon/recommended.balloon.md)（推奨バルーン）
3. このシェルの標準バルーン（この項目）
4. ゴースト側の[balloon](../../ghost/recommended-balloon/balloon.md)（標準バルーン）

どれも指定がなければ、シェルを切り替えてもバルーンは変わらない。<br />
2〜4で決まったバルーンが使用中のバルーンと違うときは、そのバルーンに切り替わる。<br />
1の履歴はシェルごとに残る。メニューなどでの切り替えのほか、`\![change,balloon,...]` による切り替えも履歴になる。標準や推奨に従って自動で切り替わっただけでは履歴にならず、バルーンの再読み込みや設定のリセットでも履歴は増えない（設定のリセットは履歴を消す）。<br />
複数書いた場合は、見つかった最初のバルーンが使われる([default.balloon.path](default.balloon.path.md)の指定が先)。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/ghost/recommended-balloon/recommended.balloon.md](descript/ghost/recommended-balloon/recommended.balloon.md)
- [descript/ghost/recommended-balloon/balloon.md](descript/ghost/recommended-balloon/balloon.md)
- [descript/shell/descript-txt/default.balloon.path.md](descript/shell/descript-txt/default.balloon.path.md)

- 目次: descript/shell/descript-txt/index.md

---

## default.balloon.path,パス

<!-- source: descript/shell/descript-txt/default.balloon.path.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** ghostのdescript設定

**対応:** SSP

### 書式

`default.balloon.path,パス`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

このシェルの標準バルーンの相対パス。[balloon](balloon.md)と同じ扱いで、切り替え先のバルーンが決まる順序なども[balloon](balloon.md)を参照。<br />
ゴースト側のdescript.txtの[default.balloon.path](../../ghost/recommended-balloon/default.balloon.path.md)は、ゴースト側の標準バルーンとして、シェル側より低い順位で使われる。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell/descript-txt/balloon.md](descript/shell/descript-txt/balloon.md)
- [descript/ghost/recommended-balloon/default.balloon.path.md](descript/ghost/recommended-balloon/default.balloon.path.md)

- 目次: descript/shell/descript-txt/index.md

---

## sakura.balloon.offsetx,座標

<!-- source: descript/shell/descript-txt/sakura.balloon.offsetx.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 値なし

**対応:** Materia / SSP / CROW

### 書式

`sakura.balloon.offsetx,座標`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

本体側バルーン位置X座標。<br />
offsetx / offsety の後ろに方向を表す1文字を付けると、バルーンをどこに出すかによって違う値を使わせることができる(SSPのみ)。

- **offsetx / offsety**: 方向指定なし。下記が書かれていない時に使われる既定値。
- **offsetxl / offsetyl**: バルーンをシェルの左に出す時。
- **offsetxr / offsetyr**: バルーンをシェルの右に出す時。
- **offsetxc / offsetyc**: バルーンをシェルの頭上・足元に出す時。中央寄せになる2通りで共通。
- **offsetxb / offsetyb**: バルーンをシェルの足元に出す時。頭上と足元で違う値にしたい場合に使う。

書かれていない時に何が使われるかは以下の通り。X座標とY座標はそれぞれ独立に決まる。

- **offsetxb が無い時**: offsetxc → offsetx の順に探す。
- **offsetxc / offsetxl / offsetxr が無い時**: offsetx を使う。

どちらに出すかは、バルーンのdescript.txtの[windowposition.x](../../balloon/descript-txt/windowposition.x.md)、 シェルの[sakura.balloon.alignment](sakura.balloon.alignment.md)、 さくらスクリプトの[`\![set,balloonalign,ID]`](../../../list/sakura-script/balloon-text/bang-set-balloonalign-ID.md)で決まる。

**符号に注意。**X座標の＋はどの場合もシェルに近づく向きで、左に出す時は右方向、右に出す時は**左方向**が＋になる (頭上・足元は右方向が＋)。Y座標の＋は常に下方向。<br />
ただし0の位置(基準)が方向ごとに違う。左右はバルーンの上端とシェル画像の上端が揃う位置、頭上はバルーンの下端がシェル画像の上端に接する位置、足元はバルーンの上端がシェル画像の下端に接する位置。

ゴースト側のdescript.txtにも書ける。シェル側に書かれていればシェル側が優先され、書かれていなければゴースト側の値が使われる。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/balloon/descript-txt/windowposition.x.md](descript/balloon/descript-txt/windowposition.x.md)
- [descript/shell/descript-txt/sakura.balloon.alignment.md](descript/shell/descript-txt/sakura.balloon.alignment.md)
- [list/sakura-script/balloon-text/bang-set-balloonalign-ID.md](list/sakura-script/balloon-text/bang-set-balloonalign-ID.md)

- 目次: descript/shell/descript-txt/index.md

---

## sakura.balloon.offsety,座標

<!-- source: descript/shell/descript-txt/sakura.balloon.offsety.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 値なし

**対応:** Materia / SSP / CROW

### 書式

`sakura.balloon.offsety,座標`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

本体側バルーン位置Y座標。<br />
方向を表す1文字(l / r / c / b)を後ろに付ける書き方については[sakura.balloon.offsetx](sakura.balloon.offsetx.md)を参照。

ゴースト側のdescript.txtにも書ける。シェル側に書かれていればシェル側が優先され、書かれていなければゴースト側の値が使われる。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell/descript-txt/sakura.balloon.offsetx.md](descript/shell/descript-txt/sakura.balloon.offsetx.md)

- 目次: descript/shell/descript-txt/index.md

---

## kero.balloon.offsetx,座標

<!-- source: descript/shell/descript-txt/kero.balloon.offsetx.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 値なし

**対応:** Materia / SSP / CROW

### 書式

`kero.balloon.offsetx,座標`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

相方側バルーン位置X座標。<br />
方向を表す1文字(l / r / c / b)を後ろに付ける書き方については[sakura.balloon.offsetx](sakura.balloon.offsetx.md)を参照。

ゴースト側のdescript.txtにも書ける。シェル側に書かれていればシェル側が優先され、書かれていなければゴースト側の値が使われる。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell/descript-txt/sakura.balloon.offsetx.md](descript/shell/descript-txt/sakura.balloon.offsetx.md)

- 目次: descript/shell/descript-txt/index.md

---

## kero.balloon.offsety,座標

<!-- source: descript/shell/descript-txt/kero.balloon.offsety.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 値なし

**対応:** Materia / SSP / CROW

### 書式

`kero.balloon.offsety,座標`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

相方側バルーン位置Y座標。<br />
方向を表す1文字(l / r / c / b)を後ろに付ける書き方については[sakura.balloon.offsetx](sakura.balloon.offsetx.md)を参照。

ゴースト側のdescript.txtにも書ける。シェル側に書かれていればシェル側が優先され、書かれていなければゴースト側の値が使われる。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell/descript-txt/sakura.balloon.offsetx.md](descript/shell/descript-txt/sakura.balloon.offsetx.md)

- 目次: descript/shell/descript-txt/index.md

---

## char\*.balloon.offsetx,座標

<!-- source: descript/shell/descript-txt/char-star-.balloon.offsetx.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 値なし

**対応:** SSP

### 書式

`char\*.balloon.offsetx,座標`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

`\p[*]`のバルーン位置X座標。`char0`は`sakura`、`char1`は`kero`と同じ指定になる。<br />
座標の意味と、方向を表す1文字(l / r / c / b)を後ろに付ける書き方は、[sakura.balloon.offsetx](sakura.balloon.offsetx.md)と同じ。

ゴースト側のdescript.txtにも書ける。シェル側に書かれていればシェル側が優先され、書かれていなければゴースト側の値が使われる。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell/descript-txt/sakura.balloon.offsetx.md](descript/shell/descript-txt/sakura.balloon.offsetx.md)

- 目次: descript/shell/descript-txt/index.md

---

## char\*.balloon.offsety,座標

<!-- source: descript/shell/descript-txt/char-star-.balloon.offsety.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 値なし

**対応:** SSP

### 書式

`char\*.balloon.offsety,座標`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

`\p[*]`のバルーン位置Y座標。<br />
方向を表す1文字(l / r / c / b)を後ろに付ける書き方は、[char\*.balloon.offsetx](char-star-.balloon.offsetx.md)を参照。

ゴースト側のdescript.txtにも書ける。シェル側に書かれていればシェル側が優先され、書かれていなければゴースト側の値が使われる。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell/descript-txt/char-star-.balloon.offsetx.md](descript/shell/descript-txt/char-star-.balloon.offsetx.md)

- 目次: descript/shell/descript-txt/index.md

---

## sakura.balloon.alignment,位置情報

<!-- source: descript/shell/descript-txt/sakura.balloon.alignment.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 値なし

**対応:** Materia / SSP / CROW

### 書式

`sakura.balloon.alignment,位置情報`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

本体側の吹き出しの[※位置情報](note-1.md#バルーンの位置情報)。

ゴースト側のdescript.txtにも書ける。シェル側に書かれていればシェル側が優先され、書かれていなければゴースト側の値が使われる。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell/descript-txt/note-1.md](descript/shell/descript-txt/note-1.md)

- 目次: descript/shell/descript-txt/index.md

---

## kero.balloon.alignment,位置情報

<!-- source: descript/shell/descript-txt/kero.balloon.alignment.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 値なし

**対応:** Materia / SSP / CROW

### 書式

`kero.balloon.alignment,位置情報`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

相方側の吹き出しの[※位置情報](note-1.md#バルーンの位置情報)。

ゴースト側のdescript.txtにも書ける。シェル側に書かれていればシェル側が優先され、書かれていなければゴースト側の値が使われる。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell/descript-txt/note-1.md](descript/shell/descript-txt/note-1.md)

- 目次: descript/shell/descript-txt/index.md

---

## char\*.balloon.alignment,位置情報

<!-- source: descript/shell/descript-txt/char-star-.balloon.alignment.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 値なし

**対応:** SSP

### 書式

`char\*.balloon.alignment,位置情報`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

`\p[*]`の吹き出しの[※位置情報](note-1.md#バルーンの位置情報)。`char0`は`sakura`、`char1`は`kero`と同じ指定になる。

ゴースト側のdescript.txtにも書ける。シェル側に書かれていればシェル側が優先され、書かれていなければゴースト側の値が使われる。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell/descript-txt/note-1.md](descript/shell/descript-txt/note-1.md)

- 目次: descript/shell/descript-txt/index.md

---

## sakura.balloon.dontmove,数値

<!-- source: descript/shell/descript-txt/sakura.balloon.dontmove_.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** [balloon.dontmove](balloon.dontmove.md)の設定

**対応:** SSP 2.4.96

### 書式

`sakura.balloon.dontmove,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

本体側の吹き出しのユーザーによる移動操作を禁止する。1(もしくはtrue)で禁止。<br />
ユーザーの操作を阻害するので、濫用しないこと。

ゴースト側のdescript.txtにも書ける。シェル側に書かれていればシェル側が優先され、書かれていなければゴースト側の値が使われる。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell/descript-txt/balloon.dontmove.md](descript/shell/descript-txt/balloon.dontmove.md)

- 目次: descript/shell/descript-txt/index.md

---

## kero.balloon.dontmove,数値

<!-- source: descript/shell/descript-txt/kero.balloon.dontmove_.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** [balloon.dontmove](balloon.dontmove.md)の設定

**対応:** SSP 2.4.96

### 書式

`kero.balloon.dontmove,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

相方側の吹き出しのユーザーによる移動操作を禁止する。1(もしくはtrue)で禁止。

ゴースト側のdescript.txtにも書ける。シェル側に書かれていればシェル側が優先され、書かれていなければゴースト側の値が使われる。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell/descript-txt/balloon.dontmove.md](descript/shell/descript-txt/balloon.dontmove.md)

- 目次: descript/shell/descript-txt/index.md

---

## char\*.balloon.dontmove,数値

<!-- source: descript/shell/descript-txt/char-star-.balloon.dontmove.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** [balloon.dontmove](balloon.dontmove.md)の設定

**対応:** SSP 2.4.96

### 書式

`char\*.balloon.dontmove,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

2人目以降の吹き出しのユーザーによる移動操作を禁止する。1(もしくはtrue)で禁止。

ゴースト側のdescript.txtにも書ける。シェル側に書かれていればシェル側が優先され、書かれていなければゴースト側の値が使われる。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell/descript-txt/balloon.dontmove.md](descript/shell/descript-txt/balloon.dontmove.md)

- 目次: descript/shell/descript-txt/index.md

---

## sakura.balloon.syncscale,true

<!-- source: descript/shell/descript-txt/sakura.balloon.syncscale_.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** [balloon.syncscale](balloon.syncscale.md)の設定

**対応:** SSP 2.7 RC1

### 書式

`sakura.balloon.syncscale,true`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

本体側のバルーン拡大縮小率のゴーストとの連動を強制的にONにする(trueのみ有効)。<br />
ユーザーの操作を阻害するので、濫用しないこと。

ゴースト側のdescript.txtにも書ける。シェル側に書かれていればシェル側が優先され、書かれていなければゴースト側の値が使われる。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell/descript-txt/balloon.syncscale.md](descript/shell/descript-txt/balloon.syncscale.md)

- 目次: descript/shell/descript-txt/index.md

---

## kero.balloon.syncscale,true

<!-- source: descript/shell/descript-txt/kero.balloon.syncscale_.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** [balloon.syncscale](balloon.syncscale.md)の設定

**対応:** SSP 2.7 RC1

### 書式

`kero.balloon.syncscale,true`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

相方側のバルーン拡大縮小率のゴーストとの連動を強制的にONにする(trueのみ有効)。

ゴースト側のdescript.txtにも書ける。シェル側に書かれていればシェル側が優先され、書かれていなければゴースト側の値が使われる。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell/descript-txt/balloon.syncscale.md](descript/shell/descript-txt/balloon.syncscale.md)

- 目次: descript/shell/descript-txt/index.md

---

## char\*.balloon.syncscale,true

<!-- source: descript/shell/descript-txt/char-star-.balloon.syncscale.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** [balloon.syncscale](balloon.syncscale.md)の設定

**対応:** SSP 2.7 RC1

### 書式

`char\*.balloon.syncscale,true`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

2人目以降のバルーン拡大縮小率のゴーストとの連動を強制的にONにする(trueのみ有効)。

ゴースト側のdescript.txtにも書ける。シェル側に書かれていればシェル側が優先され、書かれていなければゴースト側の値が使われる。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell/descript-txt/balloon.syncscale.md](descript/shell/descript-txt/balloon.syncscale.md)

- 目次: descript/shell/descript-txt/index.md

---

## menu.font.name,フォント名

<!-- source: descript/shell/descript-txt/menu.font.name.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** OSで設定されたUI標準フォント

**対応:** SSP

### 書式

`menu.font.name,フォント名`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

オーナードローメニューに使用するフォント。

ゴースト側のdescript.txtにも書ける。シェル側に書かれていればシェル側が優先され、書かれていなければゴースト側の値が使われる。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell/descript-txt/index.md

---

## menu.font.height,フォントサイズ

<!-- source: descript/shell/descript-txt/menu.font.height.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** OSで設定されたUI標準フォントの高さ

**対応:** SSP

### 書式

`menu.font.height,フォントサイズ`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

オーナードローメニューに使用する文字の大きさ。

ゴースト側のdescript.txtにも書ける。シェル側に書かれていればシェル側が優先され、書かれていなければゴースト側の値が使われる。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell/descript-txt/index.md

---

## menu.background.bitmap.filename,ファイル名

<!-- source: descript/shell/descript-txt/menu.background.bitmap.filename.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** ベースウェア標準の画像

**対応:** Materia / SSP / CROW

### 書式

`menu.background.bitmap.filename,ファイル名`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

バックグラウンド表示画像ファイル名。

ゴースト側のdescript.txtにも書ける。シェル側に書かれていればシェル側が優先され、書かれていなければゴースト側の値が使われる。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell/descript-txt/index.md

---

## menu.foreground.bitmap.filename,ファイル名

<!-- source: descript/shell/descript-txt/menu.foreground.bitmap.filename.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** ベースウェア標準の画像

**対応:** Materia / SSP / CROW

### 書式

`menu.foreground.bitmap.filename,ファイル名`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

フォアグラウンド表示画像ファイル名。

ゴースト側のdescript.txtにも書ける。シェル側に書かれていればシェル側が優先され、書かれていなければゴースト側の値が使われる。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell/descript-txt/index.md

---

## menu.sidebar.bitmap.filename,ファイル名

<!-- source: descript/shell/descript-txt/menu.sidebar.bitmap.filename.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** ベースウェア標準の画像

**対応:** Materia / SSP / CROW

### 書式

`menu.sidebar.bitmap.filename,ファイル名`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

サイドバー表示画像ファイル名。

ゴースト側のdescript.txtにも書ける。シェル側に書かれていればシェル側が優先され、書かれていなければゴースト側の値が使われる。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell/descript-txt/index.md

---

## menu.background.color,色

<!-- source: descript/shell/descript-txt/menu.background.color.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** OSのメニュー色

**対応:** SSP

### 書式

`menu.background.color,色`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

オーナードローメニューの、通常時の項目の背景色。背景画像([menu.background.bitmap.filename](menu.background.bitmap.filename.md))が覆わない部分(画像を指定しない場合は項目全体)をこの色で塗る。<br />
色の指定は色名(`red` など)、`#RRGGBB`、`#RGB`のいずれか(`#`は省略可)。<br />
`menu.background.color.r` / `menu.background.color.g` / `menu.background.color.b` に0～255の数値を書いて、赤・緑・青を別々に指定することもできる。

ゴースト側のdescript.txtにも書ける。シェル側に書かれていればシェル側が優先され、書かれていなければゴースト側の値が使われる。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell/descript-txt/menu.background.bitmap.filename.md](descript/shell/descript-txt/menu.background.bitmap.filename.md)

- 目次: descript/shell/descript-txt/index.md

---

## menu.foreground.color,色

<!-- source: descript/shell/descript-txt/menu.foreground.color.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** OSの選択項目(ハイライト)の色

**対応:** SSP

### 書式

`menu.foreground.color,色`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

オーナードローメニューの、選択中(カーソルが載っている)項目の背景色。選択中の背景画像([menu.foreground.bitmap.filename](menu.foreground.bitmap.filename.md))が覆わない部分(画像を指定しない場合は項目全体)をこの色で塗る。<br />
色の指定は色名(`red` など)、`#RRGGBB`、`#RGB`のいずれか(`#`は省略可)。<br />
`menu.foreground.color.r` / `menu.foreground.color.g` / `menu.foreground.color.b` に0～255の数値を書いて、赤・緑・青を別々に指定することもできる。

ゴースト側のdescript.txtにも書ける。シェル側に書かれていればシェル側が優先され、書かれていなければゴースト側の値が使われる。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell/descript-txt/menu.foreground.bitmap.filename.md](descript/shell/descript-txt/menu.foreground.bitmap.filename.md)

- 目次: descript/shell/descript-txt/index.md

---

## menu.sidebar.color,色

<!-- source: descript/shell/descript-txt/menu.sidebar.color.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** [menu.foreground.color](menu.foreground.color.md)と同じ色

**対応:** SSP

### 書式

`menu.sidebar.color,色`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

オーナードローメニューの、サイドバーの背景色。サイドバー画像([menu.sidebar.bitmap.filename](menu.sidebar.bitmap.filename.md))が覆わない部分をこの色で塗る。サイドバー画像がなく、[menu.sidebar.text](menu.sidebar.text.md)または[menu.sidebar.width](menu.sidebar.width.md)だけを指定した場合は、サイドバー全体をこの色で塗る。<br />
色の指定は色名(`red` など)、`#RRGGBB`、`#RGB`のいずれか(`#`は省略可)。<br />
`menu.sidebar.color.r` / `menu.sidebar.color.g` / `menu.sidebar.color.b` に0～255の数値を書いて、赤・緑・青を別々に指定することもできる。

ゴースト側のdescript.txtにも書ける。シェル側に書かれていればシェル側が優先され、書かれていなければゴースト側の値が使われる。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell/descript-txt/menu.sidebar.bitmap.filename.md](descript/shell/descript-txt/menu.sidebar.bitmap.filename.md)
- [descript/shell/descript-txt/menu.sidebar.text.md](descript/shell/descript-txt/menu.sidebar.text.md)
- [descript/shell/descript-txt/menu.sidebar.width.md](descript/shell/descript-txt/menu.sidebar.width.md)
- [descript/shell/descript-txt/menu.foreground.color.md](descript/shell/descript-txt/menu.foreground.color.md)

- 目次: descript/shell/descript-txt/index.md

---

## menu.sidebar.width,数値

<!-- source: descript/shell/descript-txt/menu.sidebar.width.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** サイドバー画像の幅(画像がなく[menu.sidebar.text](menu.sidebar.text.md)だけがある場合は、文字の高さに合わせた幅)

**対応:** SSP

### 書式

`menu.sidebar.width,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

オーナードローメニューの、サイドバーの幅(ピクセル)。0は指定なしと同じ扱いになる。<br />
サイドバー画像([menu.sidebar.bitmap.filename](menu.sidebar.bitmap.filename.md))より大きい値を指定すると、余った部分を[menu.sidebar.color](menu.sidebar.color.md)で塗る。画像も[menu.sidebar.text](menu.sidebar.text.md)もなく、この値だけを指定した場合は、その幅のサイドバーが色だけで表示される。

ゴースト側のdescript.txtにも書ける。シェル側に書かれていればシェル側が優先され、書かれていなければゴースト側の値が使われる。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell/descript-txt/menu.sidebar.bitmap.filename.md](descript/shell/descript-txt/menu.sidebar.bitmap.filename.md)
- [descript/shell/descript-txt/menu.sidebar.color.md](descript/shell/descript-txt/menu.sidebar.color.md)
- [descript/shell/descript-txt/menu.sidebar.text.md](descript/shell/descript-txt/menu.sidebar.text.md)

- 目次: descript/shell/descript-txt/index.md

---

## menu.sidebar.text,文字列

<!-- source: descript/shell/descript-txt/menu.sidebar.text.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 値なし

**対応:** SSP

### 書式

`menu.sidebar.text,文字列`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

オーナードローメニューのサイドバーに表示する文字列。下から上へ読む向き(左へ90度回転した向き)で表示する。<br />
サイドバー画像([menu.sidebar.bitmap.filename](menu.sidebar.bitmap.filename.md))がある場合は、画像が使われ、この文字列は表示されない。<br />
背景色は[menu.sidebar.color](menu.sidebar.color.md)、文字色は[menu.sidebar.font.color](menu.sidebar.font.color.md)で指定する。フォントはメニューの項目と同じものが使われる([menu.font.name](menu.font.name.md) / [menu.font.height](menu.font.height.md))。

ゴースト側のdescript.txtにも書ける。シェル側に書かれていればシェル側が優先され、書かれていなければゴースト側の値が使われる。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell/descript-txt/menu.sidebar.bitmap.filename.md](descript/shell/descript-txt/menu.sidebar.bitmap.filename.md)
- [descript/shell/descript-txt/menu.sidebar.color.md](descript/shell/descript-txt/menu.sidebar.color.md)
- [descript/shell/descript-txt/menu.sidebar.font.color.md](descript/shell/descript-txt/menu.sidebar.font.color.md)
- [descript/shell/descript-txt/menu.font.name.md](descript/shell/descript-txt/menu.font.name.md)
- [descript/shell/descript-txt/menu.font.height.md](descript/shell/descript-txt/menu.font.height.md)

- 目次: descript/shell/descript-txt/index.md

---

## menu.background.font.color.r,数値

<!-- source: descript/shell/descript-txt/menu.background.font.color.r.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** OSで設定されたメニュー文字色

**対応:** Materia / SSP / CROW

### 書式

`menu.background.font.color.r,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

バックグラウンド文字色赤(0～255)

ゴースト側のdescript.txtにも書ける。シェル側に書かれていればシェル側が優先され、書かれていなければゴースト側の値が使われる。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell/descript-txt/index.md

---

## menu.background.font.color.g,数値

<!-- source: descript/shell/descript-txt/menu.background.font.color.g.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** OSで設定されたメニュー文字色

**対応:** Materia / SSP / CROW

### 書式

`menu.background.font.color.g,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

バックグラウンド文字色緑(0～255)

ゴースト側のdescript.txtにも書ける。シェル側に書かれていればシェル側が優先され、書かれていなければゴースト側の値が使われる。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell/descript-txt/index.md

---

## menu.background.font.color.b,数値

<!-- source: descript/shell/descript-txt/menu.background.font.color.b.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** OSで設定されたメニュー文字色

**対応:** Materia / SSP / CROW

### 書式

`menu.background.font.color.b,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

バックグラウンド文字色青(0～255)

ゴースト側のdescript.txtにも書ける。シェル側に書かれていればシェル側が優先され、書かれていなければゴースト側の値が使われる。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell/descript-txt/index.md

---

## menu.foreground.font.color.r,数値

<!-- source: descript/shell/descript-txt/menu.foreground.font.color.r.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** OSで設定されたハイライト文字色

**対応:** Materia / SSP / CROW

### 書式

`menu.foreground.font.color.r,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

フォアグラウンド文字色赤(0～255)

ゴースト側のdescript.txtにも書ける。シェル側に書かれていればシェル側が優先され、書かれていなければゴースト側の値が使われる。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell/descript-txt/index.md

---

## menu.foreground.font.color.g,数値

<!-- source: descript/shell/descript-txt/menu.foreground.font.color.g.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** OSで設定されたハイライト文字色

**対応:** Materia / SSP / CROW

### 書式

`menu.foreground.font.color.g,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

フォアグラウンド文字色緑(0～255)

ゴースト側のdescript.txtにも書ける。シェル側に書かれていればシェル側が優先され、書かれていなければゴースト側の値が使われる。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell/descript-txt/index.md

---

## menu.foreground.font.color.b,数値

<!-- source: descript/shell/descript-txt/menu.foreground.font.color.b.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** OSで設定されたハイライト文字色

**対応:** Materia / SSP / CROW

### 書式

`menu.foreground.font.color.b,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

フォアグラウンド文字色青(0～255)

ゴースト側のdescript.txtにも書ける。シェル側に書かれていればシェル側が優先され、書かれていなければゴースト側の値が使われる。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell/descript-txt/index.md

---

## menu.sidebar.font.color,色

<!-- source: descript/shell/descript-txt/menu.sidebar.font.color.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** [menu.foreground.font.color](menu.foreground.font.color.r.md)と同じ色

**対応:** SSP

### 書式

`menu.sidebar.font.color,色`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

オーナードローメニューのサイドバーに表示する文字([menu.sidebar.text](menu.sidebar.text.md))の色。<br />
色の指定は色名(`red` など)、`#RRGGBB`、`#RGB`のいずれか(`#`は省略可)。<br />
`menu.sidebar.font.color.r` / `menu.sidebar.font.color.g` / `menu.sidebar.font.color.b` に0～255の数値を書いて、赤・緑・青を別々に指定することもできる。

ゴースト側のdescript.txtにも書ける。シェル側に書かれていればシェル側が優先され、書かれていなければゴースト側の値が使われる。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell/descript-txt/menu.sidebar.text.md](descript/shell/descript-txt/menu.sidebar.text.md)
- [descript/shell/descript-txt/menu.foreground.font.color.r.md](descript/shell/descript-txt/menu.foreground.font.color.r.md)

- 目次: descript/shell/descript-txt/index.md

---

## shiori.logo.file,ファイル名

<!-- source: descript/shell/descript-txt/shiori.logo.file.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** ai.png（ai0.png、ai1.png…/ai0_dark.png、ai1_dark.png…）、なければベースウェア標準背景

**対応:** Materia廃止仕様 / SSP 複数指定は2.4.26～ ダークモードは2.8.56～

### 書式

`shiori.logo.file,ファイル名`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

AIグラフ背景に使用する画像ファイル名。<br />
複数グラフ表示の場合は拡張子の前に数字をつけたものを読み込む。<br />
例：aigraph.pngと指定した場合、aigraph0.png、aigraph1.png…<br />
画像サイズは288x288pxでグラフ描画面一杯になる。<br />
ダークモード時はさらに後ろに\_darkがついたファイル名のものが使われる。上記の例であればaigraph0_dark.png。ない時はライトモード固定表示。

ゴースト側のdescript.txtにも書ける。シェル側に書かれていればシェル側が優先され、書かれていなければゴースト側の値が使われる。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell/descript-txt/index.md

---

## shiori.logo.x,X座標

<!-- source: descript/shell/descript-txt/shiori.logo.x.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 0

**対応:** Materia廃止仕様 / SSP

### 書式

`shiori.logo.x,X座標`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

AIグラフ背景に使用する画像ファイルを表示するX座標。<br />
shiori.logo.alignも参照してください。

ゴースト側のdescript.txtにも書ける。シェル側に書かれていればシェル側が優先され、書かれていなければゴースト側の値が使われる。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell/descript-txt/index.md

---

## shiori.logo.y,Y座標

<!-- source: descript/shell/descript-txt/shiori.logo.y.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 0

**対応:** Materia廃止仕様 / SSP

### 書式

`shiori.logo.y,Y座標`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

AIグラフ背景に使用する画像ファイルを表示するY座標。<br />
shiori.logo.alignも参照してください。

ゴースト側のdescript.txtにも書ける。シェル側に書かれていればシェル側が優先され、書かれていなければゴースト側の値が使われる。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell/descript-txt/index.md

---

## shiori.logo.align,位置情報

<!-- source: descript/shell/descript-txt/shiori.logo.align.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** lefttop(左上基準)

**対応:** Materia廃止仕様 / SSP

### 書式

`shiori.logo.align,位置情報`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

shiori.logo.x,yで指定した座標の基準点を指定。通常は左上。<br />
左上(lefttop)・左下(leftbottom)・右上(righttop)・右下(rightbottom)を指定可能。

ゴースト側のdescript.txtにも書ける。シェル側に書かれていればシェル側が優先され、書かれていなければゴースト側の値が使われる。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell/descript-txt/index.md

---

## menu.separator.color.r,数値

<!-- source: descript/shell/descript-txt/menu.separator.color.r.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** menu.background.font.color.r

**対応:** Materia / SSP / CROW

### 書式

`menu.separator.color.r,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

セパレータ色赤(0～255)

ゴースト側のdescript.txtにも書ける。シェル側に書かれていればシェル側が優先され、書かれていなければゴースト側の値が使われる。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell/descript-txt/index.md

---

## menu.separator.color.g,数値

<!-- source: descript/shell/descript-txt/menu.separator.color.g.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** menu.background.font.color.g

**対応:** Materia / SSP / CROW

### 書式

`menu.separator.color.g,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

セパレータ色緑(0～255)

ゴースト側のdescript.txtにも書ける。シェル側に書かれていればシェル側が優先され、書かれていなければゴースト側の値が使われる。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell/descript-txt/index.md

---

## menu.separator.color.b,数値

<!-- source: descript/shell/descript-txt/menu.separator.color.b.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** menu.background.font.color.b

**対応:** Materia / SSP / CROW

### 書式

`menu.separator.color.b,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

セパレータ色青(0～255)

ゴースト側のdescript.txtにも書ける。シェル側に書かれていればシェル側が優先され、書かれていなければゴースト側の値が使われる。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell/descript-txt/index.md

---

## menu.frame.color.r,数値

<!-- source: descript/shell/descript-txt/menu.frame.color.r.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 0

**対応:** SSP 2.5.41

### 書式

`menu.frame.color.r,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

枠の色赤(0～255)

ゴースト側のdescript.txtにも書ける。シェル側に書かれていればシェル側が優先され、書かれていなければゴースト側の値が使われる。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell/descript-txt/index.md

---

## menu.frame.color.g,数値

<!-- source: descript/shell/descript-txt/menu.frame.color.g.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 0

**対応:** SSP 2.5.41

### 書式

`menu.frame.color.g,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

枠の色緑(0～255)

ゴースト側のdescript.txtにも書ける。シェル側に書かれていればシェル側が優先され、書かれていなければゴースト側の値が使われる。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell/descript-txt/index.md

---

## menu.frame.color.b,数値

<!-- source: descript/shell/descript-txt/menu.frame.color.b.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 0

**対応:** SSP 2.5.41

### 書式

`menu.frame.color.b,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

枠の色青(0～255)

ゴースト側のdescript.txtにも書ける。シェル側に書かれていればシェル側が優先され、書かれていなければゴースト側の値が使われる。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell/descript-txt/index.md

---

## menu.disable.font.color.r

<!-- source: descript/shell/descript-txt/menu.disable.font.color.r.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** (background画像の0,0の色 + menu.background.font.color \* 2 ) / 3

**対応:** Materia / SSP / CROW

### 書式

`menu.disable.font.color.r`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

選択不可文字色赤(0～255)

ゴースト側のdescript.txtにも書ける。シェル側に書かれていればシェル側が優先され、書かれていなければゴースト側の値が使われる。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell/descript-txt/index.md

---

## menu.disable.font.color.g

<!-- source: descript/shell/descript-txt/menu.disable.font.color.g.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** (background画像の0,0の色 + menu.background.font.color \* 2 ) / 3

**対応:** Materia / SSP / CROW

### 書式

`menu.disable.font.color.g`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

選択不可文字色緑(0～255)

ゴースト側のdescript.txtにも書ける。シェル側に書かれていればシェル側が優先され、書かれていなければゴースト側の値が使われる。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell/descript-txt/index.md

---

## menu.disable.font.color.b

<!-- source: descript/shell/descript-txt/menu.disable.font.color.b.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** (background画像の0,0の色 + menu.background.font.color \* 2 ) / 3

**対応:** Materia / SSP / CROW

### 書式

`menu.disable.font.color.b`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

選択不可文字色青(0～255)

ゴースト側のdescript.txtにも書ける。シェル側に書かれていればシェル側が優先され、書かれていなければゴースト側の値が使われる。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell/descript-txt/index.md

---

## menu.background.alignment,位置

<!-- source: descript/shell/descript-txt/menu.background.alignment.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** lefttop

**対応:** Materia / SSP / CROW

### 書式

`menu.background.alignment,位置`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

バックグラウンド画像の位置を指定する。[メニュー画像の位置指定](note-1.md#メニュー画像の位置指定)を参照。

ゴースト側のdescript.txtにも書ける。シェル側に書かれていればシェル側が優先され、書かれていなければゴースト側の値が使われる。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell/descript-txt/note-1.md](descript/shell/descript-txt/note-1.md)

- 目次: descript/shell/descript-txt/index.md

---

## menu.foreground.alignment,位置

<!-- source: descript/shell/descript-txt/menu.foreground.alignment.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** lefttop

**対応:** Materia / SSP / CROW

### 書式

`menu.foreground.alignment,位置`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

フォアグラウンド画像の位置を指定する。[メニュー画像の位置指定](note-1.md#メニュー画像の位置指定)を参照。

ゴースト側のdescript.txtにも書ける。シェル側に書かれていればシェル側が優先され、書かれていなければゴースト側の値が使われる。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell/descript-txt/note-1.md](descript/shell/descript-txt/note-1.md)

- 目次: descript/shell/descript-txt/index.md

---

## menu.sidebar.alignment,位置

<!-- source: descript/shell/descript-txt/menu.sidebar.alignment.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** bottom

**対応:** Materia / SSP / CROW

### 書式

`menu.sidebar.alignment,位置`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

サイドバー画像の位置を指定する。[メニュー画像の位置指定](note-1.md#メニュー画像の位置指定)を参照。

ゴースト側のdescript.txtにも書ける。シェル側に書かれていればシェル側が優先され、書かれていなければゴースト側の値が使われる。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell/descript-txt/note-1.md](descript/shell/descript-txt/note-1.md)

- 目次: descript/shell/descript-txt/index.md

---

## sakura.bindgroup\*.name,カテゴリ名,パーツ名,サムネイル名

<!-- source: descript/shell/descript-txt/sakura.bindgroup-star-.name.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 動作なし

**対応:** Materia / SSP

### 書式

`sakura.bindgroup\*.name,カテゴリ名,パーツ名,サムネイル名`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

アニメーションID\*番のパーツにカテゴリ名とパーツ名を定義。(本体側)<br />
アニメーションIDはsurfaces.txtにおけるアニメーション定義の「animation\*.interval,bind」の\*にあたる数字。<br />
オーナードローメニューの着せ替えに表示するために必要。<br />
Sakura Scriptの[`\![bind,カテゴリ名,パーツ名,数値]`](../../../list/sakura-script/surface/bang-bind.md)で操作するためにも必要。（SSPのみ）

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/sakura-script/surface/bang-bind.md](list/sakura-script/surface/bang-bind.md)

- 目次: descript/shell/descript-txt/index.md

---

## sakura.bindgroup\*.default,数値

<!-- source: descript/shell/descript-txt/sakura.bindgroup-star-.default.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 0

**対応:** Materia / SSP

### 書式

`sakura.bindgroup\*.default,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

アニメーションID\*番の着せ替えを最初から表示するか否か。1で表示、0で非表示。(本体側)

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell/descript-txt/index.md

---

## sakura.bindgroup\*.addid,ID

<!-- source: descript/shell/descript-txt/sakura.bindgroup-star-.addid.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 動作なし

**対応:** SSP

### 書式

`sakura.bindgroup\*.addid,ID`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

着せ替えの同時実行設定。アニメーションID\*番の着せ替えが有効になった（表示された）時に、addidとして指定した着せ替えも同時に有効にする。カンマ区切りで複数指定可。<br />
同時実行中の着せ替えは、元となった着せ替えが無効になった時点で無効になる。複数の着せ替えのaddidとして同一の着せ替えが同時実行指定されている場合、元となったすべての着せ替えが無効になるまで同時実行指定の着せ替えも無効にならない。(本体側)

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell/descript-txt/index.md

---

## sakura.bindoption\*.group,カテゴリ名,オプション

<!-- source: descript/shell/descript-txt/sakura.bindoption-star-.group.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 選択解除可能、複数選択不可

**対応:** SSP

### 書式

`sakura.bindoption\*.group,カテゴリ名,オプション`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

その着せ替えカテゴリにオプションを設定。\*は単に0から始まる通し番号(本体側)。<br />
mustselectでパーツを必ず1つ選択、multipleで複数のパーツを選択可能。<br />
オプションは+区切りで複数可。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell/descript-txt/index.md

---

## sakura.menuitem\*,ID

<!-- source: descript/shell/descript-txt/sakura.menuitem-star.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 動作なし

**対応:** Materia / SSP

### 書式

`sakura.menuitem\*,ID`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

着せ替えメニュー上の\*の位置にそのアニメーションIDの着せ替えを表示。\*は0から始まる通し番号。(本体側)<br />
IDの代わりに「-」を指定すると、その位置に仕切り線表示。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell/descript-txt/index.md

---

## sakura.menuitemex\*,メニュー名,ID

<!-- source: descript/shell/descript-txt/sakura.menuitemex-star.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 動作なし

**対応:** Materia / SSP

### 書式

`sakura.menuitemex\*,メニュー名,ID`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

着せ替えメニュー上の\*の位置にそのアニメーションIDの着せ替えを「メニュー名」で示した階層以下に表示。\*は0から始まる通し番号。(本体側)<br />
IDの代わりに「-」を指定すると、その位置に仕切り線表示。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell/descript-txt/index.md

---

## sakura.menu,autoまたはhidden

<!-- source: descript/shell/descript-txt/sakura.menu.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 動作なし（手動設定）

**対応:** SSP

### 書式

`sakura.menu,autoまたはhidden`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

シェルの本体側の着せ替えメニューの表示。<br />
autoで自動表示、hiddenで非表示。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell/descript-txt/index.md

---

## kero.bindgroup\*.name,カテゴリ名,パーツ名,サムネイル名

<!-- source: descript/shell/descript-txt/kero.bindgroup-star-.name.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 動作なし

**対応:** Materia / SSP

### 書式

`kero.bindgroup\*.name,カテゴリ名,パーツ名,サムネイル名`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

アニメーションID\*番のパーツにカテゴリ名とパーツ名を定義。(相方側)<br />
アニメーションIDはsurfaces.txtにおけるアニメーション定義の「animation\*.interval,bind」の\*にあたる数字。<br />
オーナードローメニューの着せ替えに表示するために必要。<br />
Sakura Scriptの[`\![bind,カテゴリ名,パーツ名,数値]`](../../../list/sakura-script/surface/bang-bind.md)で操作するためにも必要。（SSPのみ）

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/sakura-script/surface/bang-bind.md](list/sakura-script/surface/bang-bind.md)

- 目次: descript/shell/descript-txt/index.md

---

## kero.bindgroup\*.default,数値

<!-- source: descript/shell/descript-txt/kero.bindgroup-star-.default.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 0

**対応:** Materia / SSP

### 書式

`kero.bindgroup\*.default,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

アニメーションID\*番の着せ替えを最初から表示するか否か。1で表示、0で非表示。(相方側)

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell/descript-txt/index.md

---

## kero.bindgroup\*.addid,ID

<!-- source: descript/shell/descript-txt/kero.bindgroup-star-.addid.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 動作なし

**対応:** SSP

### 書式

`kero.bindgroup\*.addid,ID`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

着せ替えの同時実行設定。アニメーションID\*番の着せ替えが有効になった（表示された）時に、addidとして指定した着せ替えも同時に有効にする。カンマ区切りで複数指定可。<br />
同時実行中の着せ替えは、元となった着せ替えが無効になった時点で無効になる。複数の着せ替えのaddidとして同一の着せ替えが同時実行指定されている場合、元となったすべての着せ替えが無効になるまで同時実行指定の着せ替えも無効にならない。(相方側)

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell/descript-txt/index.md

---

## kero.bindoption\*.group,カテゴリ名,オプション

<!-- source: descript/shell/descript-txt/kero.bindoption-star-.group.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 選択解除可能、複数選択不可

**対応:** SSP

### 書式

`kero.bindoption\*.group,カテゴリ名,オプション`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

その着せ替えカテゴリにオプションを設定。\*は単に0から始まる通し番号(相方側)。<br />
mustselectでパーツを必ず1つ選択、multipleで複数のパーツを選択可能。<br />
オプションは+区切りで複数可。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell/descript-txt/index.md

---

## kero.menuitem\*,ID

<!-- source: descript/shell/descript-txt/kero.menuitem-star.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 動作なし

**対応:** Materia / SSP

### 書式

`kero.menuitem\*,ID`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

着せ替えメニュー上の\*の位置にそのアニメーションIDの着せ替えを表示。\*は0から始まる通し番号。(相方側)<br />
IDの代わりに「-」を指定すると、その位置に仕切り線表示。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell/descript-txt/index.md

---

## kero.menuitemex\*,メニュー名,ID

<!-- source: descript/shell/descript-txt/kero.menuitemex-star.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 動作なし

**対応:** SSP

### 書式

`kero.menuitemex\*,メニュー名,ID`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

着せ替えメニュー上の\*の位置にそのアニメーションIDの着せ替えを「メニュー名」で示した階層以下に表示。\*は0から始まる通し番号。(相方側)<br />
IDの代わりに「-」を指定すると、その位置に仕切り線表示。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell/descript-txt/index.md

---

## kero.menu,autoまたはhidden

<!-- source: descript/shell/descript-txt/kero.menu.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 動作なし（手動設定）

**対応:** SSP

### 書式

`kero.menu,autoまたはhidden`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

シェルの相方側の着せ替えメニューの表示。<br />
autoで自動表示、hiddenで非表示。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell/descript-txt/index.md

---

## char\*.bindgroup\*.name,カテゴリ名,パーツ名,サムネイル名

<!-- source: descript/shell/descript-txt/char-star-.bindgroup-star-.name.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 動作なし

**対応:** SSP

### 書式

`char\*.bindgroup\*.name,カテゴリ名,パーツ名,サムネイル名`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

アニメーションID\*番のパーツにカテゴリ名とパーツ名を定義。(3人目以降)<br />
アニメーションIDはsurfaces.txtにおけるアニメーション定義の「animation\*.interval,bind」の\*にあたる数字。<br />
オーナードローメニューの着せ替えに表示するために必要。<br />
Sakura Scriptの[`\![bind,カテゴリ名,パーツ名,数値]`](../../../list/sakura-script/surface/bang-bind.md)で操作するためにも必要。（SSPのみ）

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/sakura-script/surface/bang-bind.md](list/sakura-script/surface/bang-bind.md)

- 目次: descript/shell/descript-txt/index.md

---

## char\*.bindgroup\*.default,数値

<!-- source: descript/shell/descript-txt/char-star-.bindgroup-star-.default.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 0

**対応:** SSP

### 書式

`char\*.bindgroup\*.default,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

アニメーションID\*番の着せ替えを最初から表示するか否か。1で表示、0で非表示。(3人目以降)

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell/descript-txt/index.md

---

## char\*.bindgroup\*.addid,ID

<!-- source: descript/shell/descript-txt/char-star-.bindgroup-star-.addid.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 動作なし

**対応:** SSP

### 書式

`char\*.bindgroup\*.addid,ID`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

着せ替えの同時実行設定。アニメーションID\*番の着せ替えが有効になった（表示された）時に、addidとして指定した着せ替えも同時に有効にする。カンマ区切りで複数指定可。<br />
同時実行中の着せ替えは、元となった着せ替えが無効になった時点で無効になる。複数の着せ替えのaddidとして同一の着せ替えが同時実行指定されている場合、元となったすべての着せ替えが無効になるまで同時実行指定の着せ替えも無効にならない。(3人目以降)

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell/descript-txt/index.md

---

## char\*.bindoption\*.group,カテゴリ名,オプション

<!-- source: descript/shell/descript-txt/char-star-.bindoption-star-.group.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 選択解除可能、複数選択不可

**対応:** SSP

### 書式

`char\*.bindoption\*.group,カテゴリ名,オプション`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

その着せ替えカテゴリにオプションを設定。\*は単に0から始まる通し番号(3人目以降)。<br />
mustselectでパーツを必ず1つ選択、multipleで複数のパーツを選択可能。<br />
オプションは+区切りで複数可。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell/descript-txt/index.md

---

## char\*.menuitem\*,ID

<!-- source: descript/shell/descript-txt/char-star-.menuitem-star.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 動作なし

**対応:** SSP

### 書式

`char\*.menuitem\*,ID`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

着せ替えメニュー上の\*の位置にそのアニメーションIDの着せ替えを表示。\*は0から始まる通し番号。(3人目以降)<br />
IDの代わりに「-」を指定すると、その位置に仕切り線表示。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell/descript-txt/index.md

---

## char\*.menuitemex\*,メニュー名,ID

<!-- source: descript/shell/descript-txt/char-star-.menuitemex-star.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 動作なし

**対応:** SSP

### 書式

`char\*.menuitemex\*,メニュー名,ID`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

着せ替えメニュー上の\*の位置にそのアニメーションIDの着せ替えを「メニュー名」で示した階層以下に表示。\*は0から始まる通し番号。(3人目以降)<br />
IDの代わりに「-」を指定すると、その位置に仕切り線表示。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell/descript-txt/index.md

---

## char\*.menu,autoまたはhidden

<!-- source: descript/shell/descript-txt/char-star-.menu.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 動作なし（手動設定）

**対応:** SSP

### 書式

`char\*.menu,autoまたはhidden`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

シェルの3人目以降の着せ替えメニューの表示。<br />
autoで自動表示、hiddenで非表示。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell/descript-txt/index.md

---

## seriko.paint_transparent_region_black,数値

<!-- source: descript/shell/descript-txt/seriko.paint_transparent_region_black.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 指定なし（pnaを透明度としている画像では1相当、[画像自体のアルファチャンネルを透明度としている画像](seriko.use_self_alpha.md)では0相当の動作になる）

**対応:** SSP

### 書式

`seriko.paint_transparent_region_black,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

画像の透過色（画像左上の色）になっているにも関わらず、透明度の値では透明でない領域の表示設定。<br />
0の場合は画像本来の色（透過色）を指定の透明度で表示する。<br />
1の場合は画像の色の替わりに黒で塗りつぶされてから指定の透明度で表示する。<br />
例えば0を指定した上で全面真っ白のpnaを用意した画像は、透過色なしで画像のまま表示される。

ゴースト側のdescript.txtにも書ける。シェル側に書かれていればシェル側が優先され、書かれていなければゴースト側の値が使われる。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell/descript-txt/seriko.use_self_alpha.md](descript/shell/descript-txt/seriko.use_self_alpha.md)

- 目次: descript/shell/descript-txt/index.md

---

## seriko.use_self_alpha,値

<!-- source: descript/shell/descript-txt/seriko.use_self_alpha.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 0

**対応:** SSP

### 書式

`seriko.use_self_alpha,値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

1またはtrueを指定した場合は、透明度のある画像（アルファチャンネル付きPNG）および.pnaのある画像はアルファチャンネルを参照して透明度として使用する。アルファチャンネルも.pnaも存在しない場合は画像左上の色をキー色とする従来挙動になる。<br />
fullを指定した場合は上記に加え、アルファチャンネルのない画像も全て不透明として扱う（左上のキー色透過を行わない）。

ゴースト側のdescript.txtにも書ける。シェル側に書かれていればシェル側が優先され、書かれていなければゴースト側の値が使われる。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell/descript-txt/index.md

---

## seriko.force_disable_crossfade,値

<!-- source: descript/shell/descript-txt/seriko.force_disable_crossfade.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 0

**対応:** SSP 2.8.43

### 書式

`seriko.force_disable_crossfade,値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

1またはtrueを指定した場合は、サーフェス切り替え時のクロスフェード効果を強制的に無効化する。

ゴースト側のdescript.txtにも書ける。シェル側に書かれていればシェル側が優先され、書かれていなければゴースト側の値が使われる。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell/descript-txt/index.md

---

## sakura.icon.frame.color.r,数値

<!-- source: descript/shell/descript-txt/sakura.icon.frame.color.r.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 値なし

**対応:** SSP 2.8.53

### 書式

`sakura.icon.frame.color.r,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

本体側のアイコン(顔サムネイル)が[バックログ(発言履歴)ウィンドウ](../../../list/sakura-script/open/bang-open-backlogviewer.md)に表示される際の、枠の赤成分(0～255)。[※注意](note-1.md#アイコン枠色の明度調整について)

ゴースト側のdescript.txtにも書ける。シェル側に書かれていればシェル側が優先され、書かれていなければゴースト側の値が使われる。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/sakura-script/open/bang-open-backlogviewer.md](list/sakura-script/open/bang-open-backlogviewer.md)
- [descript/shell/descript-txt/note-1.md](descript/shell/descript-txt/note-1.md)

- 目次: descript/shell/descript-txt/index.md

---

## sakura.icon.frame.color.g,数値

<!-- source: descript/shell/descript-txt/sakura.icon.frame.color.g.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 値なし

**対応:** SSP 2.8.53

### 書式

`sakura.icon.frame.color.g,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

本体側のアイコン(顔サムネイル)が[バックログ(発言履歴)ウィンドウ](../../../list/sakura-script/open/bang-open-backlogviewer.md)に表示される際の、枠の緑成分(0～255)。[※注意](note-1.md#アイコン枠色の明度調整について)

ゴースト側のdescript.txtにも書ける。シェル側に書かれていればシェル側が優先され、書かれていなければゴースト側の値が使われる。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/sakura-script/open/bang-open-backlogviewer.md](list/sakura-script/open/bang-open-backlogviewer.md)
- [descript/shell/descript-txt/note-1.md](descript/shell/descript-txt/note-1.md)

- 目次: descript/shell/descript-txt/index.md

---

## sakura.icon.frame.color.b,数値

<!-- source: descript/shell/descript-txt/sakura.icon.frame.color.b.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 値なし

**対応:** SSP 2.8.53

### 書式

`sakura.icon.frame.color.b,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

本体側のアイコン(顔サムネイル)が[バックログ(発言履歴)ウィンドウ](../../../list/sakura-script/open/bang-open-backlogviewer.md)に表示される際の、枠の青成分(0～255)。[※注意](note-1.md#アイコン枠色の明度調整について)

ゴースト側のdescript.txtにも書ける。シェル側に書かれていればシェル側が優先され、書かれていなければゴースト側の値が使われる。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/sakura-script/open/bang-open-backlogviewer.md](list/sakura-script/open/bang-open-backlogviewer.md)
- [descript/shell/descript-txt/note-1.md](descript/shell/descript-txt/note-1.md)

- 目次: descript/shell/descript-txt/index.md

---

## kero.icon.frame.color.r,数値

<!-- source: descript/shell/descript-txt/kero.icon.frame.color.r.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 値なし

**対応:** SSP 2.8.53

### 書式

`kero.icon.frame.color.r,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

相方側のアイコン(顔サムネイル)が[バックログ(発言履歴)ウィンドウ](../../../list/sakura-script/open/bang-open-backlogviewer.md)に表示される際の、枠の赤成分(0～255)。[※注意](note-1.md#アイコン枠色の明度調整について)

ゴースト側のdescript.txtにも書ける。シェル側に書かれていればシェル側が優先され、書かれていなければゴースト側の値が使われる。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/sakura-script/open/bang-open-backlogviewer.md](list/sakura-script/open/bang-open-backlogviewer.md)
- [descript/shell/descript-txt/note-1.md](descript/shell/descript-txt/note-1.md)

- 目次: descript/shell/descript-txt/index.md

---

## kero.icon.frame.color.g,数値

<!-- source: descript/shell/descript-txt/kero.icon.frame.color.g.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 値なし

**対応:** SSP 2.8.53

### 書式

`kero.icon.frame.color.g,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

相方側のアイコン(顔サムネイル)が[バックログ(発言履歴)ウィンドウ](../../../list/sakura-script/open/bang-open-backlogviewer.md)に表示される際の、枠の緑成分(0～255)。[※注意](note-1.md#アイコン枠色の明度調整について)

ゴースト側のdescript.txtにも書ける。シェル側に書かれていればシェル側が優先され、書かれていなければゴースト側の値が使われる。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/sakura-script/open/bang-open-backlogviewer.md](list/sakura-script/open/bang-open-backlogviewer.md)
- [descript/shell/descript-txt/note-1.md](descript/shell/descript-txt/note-1.md)

- 目次: descript/shell/descript-txt/index.md

---

## kero.icon.frame.color.b,数値

<!-- source: descript/shell/descript-txt/kero.icon.frame.color.b.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 値なし

**対応:** SSP 2.8.53

### 書式

`kero.icon.frame.color.b,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

相方側のアイコン(顔サムネイル)が[バックログ(発言履歴)ウィンドウ](../../../list/sakura-script/open/bang-open-backlogviewer.md)に表示される際の、枠の青成分(0～255)。[※注意](note-1.md#アイコン枠色の明度調整について)

ゴースト側のdescript.txtにも書ける。シェル側に書かれていればシェル側が優先され、書かれていなければゴースト側の値が使われる。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/sakura-script/open/bang-open-backlogviewer.md](list/sakura-script/open/bang-open-backlogviewer.md)
- [descript/shell/descript-txt/note-1.md](descript/shell/descript-txt/note-1.md)

- 目次: descript/shell/descript-txt/index.md

---

## char\*.icon.frame.color.r,数値

<!-- source: descript/shell/descript-txt/char-star-.icon.frame.color.r.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 値なし

**対応:** SSP 2.8.53

### 書式

`char\*.icon.frame.color.r,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

2人目以降の相方側のアイコン(顔サムネイル)が[バックログ(発言履歴)ウィンドウ](../../../list/sakura-script/open/bang-open-backlogviewer.md)に表示される際の、枠の赤成分(0～255)。[※注意](note-1.md#アイコン枠色の明度調整について)

ゴースト側のdescript.txtにも書ける。シェル側に書かれていればシェル側が優先され、書かれていなければゴースト側の値が使われる。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/sakura-script/open/bang-open-backlogviewer.md](list/sakura-script/open/bang-open-backlogviewer.md)
- [descript/shell/descript-txt/note-1.md](descript/shell/descript-txt/note-1.md)

- 目次: descript/shell/descript-txt/index.md

---

## char\*.icon.frame.color.g,数値

<!-- source: descript/shell/descript-txt/char-star-.icon.frame.color.g.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 値なし

**対応:** SSP 2.8.53

### 書式

`char\*.icon.frame.color.g,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

2人目以降の相方側のアイコン(顔サムネイル)が[バックログ(発言履歴)ウィンドウ](../../../list/sakura-script/open/bang-open-backlogviewer.md)に表示される際の、枠の緑成分(0～255)。[※注意](note-1.md#アイコン枠色の明度調整について)

ゴースト側のdescript.txtにも書ける。シェル側に書かれていればシェル側が優先され、書かれていなければゴースト側の値が使われる。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/sakura-script/open/bang-open-backlogviewer.md](list/sakura-script/open/bang-open-backlogviewer.md)
- [descript/shell/descript-txt/note-1.md](descript/shell/descript-txt/note-1.md)

- 目次: descript/shell/descript-txt/index.md

---

## char\*.icon.frame.color.b,数値

<!-- source: descript/shell/descript-txt/char-star-.icon.frame.color.b.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 値なし

**対応:** SSP 2.8.53

### 書式

`char\*.icon.frame.color.b,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

2人目以降の相方側のアイコン(顔サムネイル)が[バックログ(発言履歴)ウィンドウ](../../../list/sakura-script/open/bang-open-backlogviewer.md)に表示される際の、枠の青成分(0～255)。[※注意](note-1.md#アイコン枠色の明度調整について)

ゴースト側のdescript.txtにも書ける。シェル側に書かれていればシェル側が優先され、書かれていなければゴースト側の値が使われる。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/sakura-script/open/bang-open-backlogviewer.md](list/sakura-script/open/bang-open-backlogviewer.md)
- [descript/shell/descript-txt/note-1.md](descript/shell/descript-txt/note-1.md)

- 目次: descript/shell/descript-txt/index.md

---

## 補足

<!-- source: descript/shell/descript-txt/note-1.md -->
**分類:** 設定ファイル

### 書式

`補足`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

## サーフェスの位置情報

- **top**: 上部に貼り付き表示。
- **bottom**: 下部に貼り付き表示。
- **free**: 自由移動。
- **osuwari,オプション,…**: \[SSP 2.9.33\] 他のウインドウ・画面の矩形に追尾する（お座り）。オプションは[`\![set,alignmenttodesktop,osuwari,…]`](../../../list/sakura-script/surface/bang-set-alignmenttodesktop.note.md)と同じ`--名前=値`をカンマで区切って並べる。例：`sakura.seriko.alignmenttodesktop,osuwari,--target=active,--origin=tr,--x=-20,--y=-90,--xmove,--area=workarea,--side=bottom`

## バルーンの位置情報

- **none**: 自動調整、shellのY座標が画面中央より左なら右、右なら左に表示。
- **left**: 常に左に表示。
- **right**: 常に右に表示。

## メニュー画像の位置指定

寄せる方向のいずれか+繰り返し(タイリング)指定 という形式で指定する。<br />
例：lefttop<br />
例：leftbottom+repeat-x+repeat-y

- **lefttop**: \[background/foreground\]左上端に寄せる。
- **centertop**: \[background/foreground\]上端中央に寄せる。 \[SSP\]
- **righttop**: \[background/foreground\]右上端に寄せる。
- **leftbottom**: \[background/foreground\]左下端に寄せる。 \[SSP\]
- **centerbottom**: \[background/foreground\]下端中央に寄せる。 \[SSP\]
- **rightbottom**: \[background/foreground\]右下端に寄せる。 \[SSP\]

- **top**: \[sidebar\]上端に寄せる。
- **bottom**: \[sidebar\]下端に寄せる。

- **+repeat-x**: \[background/foreground\]横方向に繰り返して（タイリングして）画像を表示する。 \[SSP 2.5.39\]
- **+repeat-y**: \[background/foreground/sidebar\]縦方向に繰り返して（タイリングして）画像を表示する。 \[SSP 2.5.39\]

## アイコン枠色の明度調整について

sakura(kero/char\*).icon.frame.color.(r/g/b)で指定した色は、そのままバックログ(発言履歴)ウィンドウの枠色として使われるわけではない。<br />
ダークモード/ライトモードなど、ウィンドウのUI配色に合わせて明度を上げ下げする演算が加えられた上で表示される。<br />
そのため、指定はできるだけ混じりけのない原色に近い値が望ましい。(例：赤にしたい場合はRGB＝255,0,0など)

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/sakura-script/surface/bang-set-alignmenttodesktop.note.md](list/sakura-script/surface/bang-set-alignmenttodesktop.note.md)

- 目次: descript/shell/descript-txt/index.md

---

## surfaces.txt

<!-- source: descript/shell-surfaces/introduction_surfaces.txt.md -->
**分類:** 設定ファイル

### 書式

`surfaces.txt`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

## 概要

シェルの各種定義を行うためのファイル。基本的に全て省略可。必要なものだけ書く。<br />
例えば各サーフェス（表情・パーツ・コマ・着せ替えパーツ）へのアニメーション、当り判定、画像の合成などの設定はここで行う。<br />
またサーフェスIDに対して別名（エイリアス）を与えたい場合もここで設定できる。<br />
SSPではその他にも、当り判定にカーソルを乗せ続けた時に表示されるツールチップや、カーソル表示の変更などの設定も行える。

一方で、シェル名、シェル作者名などのシェルの基本情報に関する設定や、着せ替えのオーナードローメニュー（右クリックメニュー）の表示設定などはここではなく[descript.txt](../shell/index.md)で行うので注意。

## 基本の書式

基本的にほとんどの設定が*省略可能*であり、必要に応じて各設定を行えばよい。

設定は、書くとすれば必ず一行目に書く必要がある[charset](file/charset.md)の他は、それぞれ「\{」と「\}」で囲まれた各ブレス内に記述する（各ブレスについてはこのページ内のそれぞれの項目参照）。

「\{」および「\}」はそれのみが書かれた行として存在する必要があり、例えば「surface1 \{」のようにブレス名に続けて書く事はできない。

```
ブレス名
{
// 設定内容
}
```

ブレス名、\{\}、各設定として認識されない行はすべてコメント行として扱われる。慣例的には行頭を「//」から始める。

各行インデント可。

SSPのみ「surfaces\*\*\*.txt（\*\*\*は任意の文字列）」という名前のテキストファイルは全て読み込まれ、surfaces.txtと同様に扱われる。読み込み対象となるファイルが複数ある場合、読み込まれる順序はファイル名順となる。

なお、複数のsurfaces\*\*\*.txtを用意した場合、[descriptブレス](descript-brace/introduction_descriptbrace.md)の設定（および[charset](file/charset.md)）はそれぞれのファイルに設定する必要がある（逆に言うとそれぞれのファイルで異なる設定が可能）。

### 使用例

```
charset,Shift_JIS

descript
{
version,1
}

surface0
{
animation0.interval,sometimes
animation0.pattern0,overlay,101,100,168,67
animation0.pattern1,overlay,100,100,168,67
animation0.pattern2,overlay,101,100,168,67
animation0.pattern3,overlay,-1,100,168,67
}

surface1
{
element0,overlay,body0.png,0,0
element1,overlay,face1.png,0,0
}

surface10
{
collision0,40,56,95,90,Head

sakura.balloon.offsetx,80
sakura.balloon.offsety,-100
kero.balloon.offsetx,-30
kero.balloon.offsety,20
}

// SSPのみで有効な記法 ←このようにコメント行は//から始める
surface.append0-9
{
collision0,188,25,252,63,Head
collision1,190,92,236,118,Face
collision2,180,191,220,222,Bust
collision3,154,311,248,362,Skirt
}
```

### 関連項目

- [descript/shell-surfaces/file/charset.md](descript/shell-surfaces/file/charset.md)
- [descript/shell-surfaces/descript-brace/introduction_descriptbrace.md](descript/shell-surfaces/descript-brace/introduction_descriptbrace.md)

- 目次: descript/shell-surfaces/index.md

---

## charset,文字コード

<!-- source: descript/shell-surfaces/file/charset.md -->
**カテゴリ:** surfaces.txt または surfaces\*\*.txt(SSPのみ)

**分類:** 設定ファイル

**既定値:** (OSの標準設定またはSSP-\>国際化-\>省略時の文字コード-\>テキスト定義)

**対応:** SSP / CROW

### 書式

`charset,文字コード`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

表示する文字コード。旧い環境との互換性を考慮する場合はShift_JIS、それ以外はUTF-8を推奨。

SSPにおいて複数の[surfaces\*\*\*.txtを用意](../introduction_surfaces.txt.md)した場合はそれぞれのファイルに設定する必要がある（逆に言うとそれぞれのファイルで異なる設定が可能）。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell-surfaces/introduction_surfaces.txt.md](descript/shell-surfaces/introduction_surfaces.txt.md)

- 目次: descript/shell-surfaces/file/index.md

---

## descriptブレス記述例

<!-- source: descript/shell-surfaces/descript-brace/introduction_descriptbrace.md -->
**分類:** 設定ファイル

### 書式

`descriptブレス記述例`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

SSPで複数の[surfaces\*\*\*.txtを用意](../introduction_surfaces.txt.md)した場合はそれぞれのファイルに設定する必要がある（逆に言うとそれぞれのファイルで異なる設定が可能）。

```
descript
{
version,1
collision-sort,ascend
animation-sort,ascend
}
```

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell-surfaces/introduction_surfaces.txt.md](descript/shell-surfaces/introduction_surfaces.txt.md)

- 目次: descript/shell-surfaces/descript-brace/index.md

---

## version,\*

<!-- source: descript/shell-surfaces/descript-brace/version.md -->
**カテゴリ:** descriptブレス

**分類:** 設定ファイル

**既定値:** 0

**対応:** Materia / SSP / CROW

### 書式

`version,\*`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

使用する[SERIKO定義の書式](../surface-brace/caption_seriko-redefine.md)のバージョン指定。0でSERIKO/1.x系書式（旧定義）、1でSERIKO/2.0書式。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell-surfaces/surface-brace/caption_seriko-redefine.md](descript/shell-surfaces/surface-brace/caption_seriko-redefine.md)

- 目次: descript/shell-surfaces/descript-brace/index.md

---

## maxwidth,ピクセル

<!-- source: descript/shell-surfaces/descript-brace/maxwidth.md -->
**カテゴリ:** descriptブレス

**分類:** 設定ファイル

**既定値:** 定義なし/SSPでは実際のsurface定義における最大横幅

**対応:** Materia / SSP / CROW

### 書式

`maxwidth,ピクセル`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

※SSPでは自動的に検出されるためこの情報は利用されない。<br />
サーフェスの最大幅。単位はピクセル。重なり判定などで利用される。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell-surfaces/descript-brace/index.md

---

## collision-sort,ソート順序

<!-- source: descript/shell-surfaces/descript-brace/collision-sort.md -->
**カテゴリ:** descriptブレス

**分類:** 設定ファイル

**既定値:** none（IDによらず先に書かれている方が手前）

**対応:** SSP

### 書式

`collision-sort,ソート順序`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

当たり判定の判定順ソート。手前から奥にどの順で表示するか。<br />
ascendで昇順(1,2,3...) descendで降順(10,9,8...)

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell-surfaces/descript-brace/index.md

---

## animation-sort,ソート順序

<!-- source: descript/shell-surfaces/descript-brace/animation-sort.md -->
**カテゴリ:** descriptブレス

**分類:** 設定ファイル

**既定値:** descend

**対応:** SSP

### 書式

`animation-sort,ソート順序`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

アニメーションID表示順ソート。手前から奥にどの順で表示するか。<br />
ascendで昇順(1,2,3...) descendで降順(10,9,8...)

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell-surfaces/descript-brace/index.md

---

## surfaceブレス記述例

<!-- source: descript/shell-surfaces/surface-brace/introduction_surfacebrace.md -->
**分類:** 設定ファイル

### 書式

`surfaceブレス記述例`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

```
surface1
{
element0,overlay,body0.png,0,0
element1,overlay,face0.png,0,0

collision0,188,25,252,63,Head
collision1,190,92,236,118,Face
collision2,180,191,220,222,Bust
collision3,154,311,248,362,Skirt

animation0.interval,sometimes
animation0.pattern0,overlay,101,100,168,67
animation0.pattern1,overlay,100,100,168,67
animation0.pattern2,overlay,101,100,168,67
animation0.pattern3,overlay,-1,100,168,67
}
```

SSPのみ追加指定（すでに定義済みのものに対してさらに定義を後付けする）用記法surace.appendがある。<br />
詳細は[後述](caption_surface.append.md)。

```
surface.append1-9,20-29
{
// 略（ふつうのsurfaceブレスと同様）
}
```

surface(.append)\*の\*部分に、サーフェスIDとなる数字を指定。複数指定、範囲指定が可能（[後述](caption_surfacebraceid.md)）。

なおそれ以外の各行の数字部分については各定義の説明参照。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell-surfaces/surface-brace/caption_surface.append.md](descript/shell-surfaces/surface-brace/caption_surface.append.md)
- [descript/shell-surfaces/surface-brace/caption_surfacebraceid.md](descript/shell-surfaces/surface-brace/caption_surfacebraceid.md)

- 目次: descript/shell-surfaces/surface-brace/index.md

---

## アニメーション（SERIKO）

<!-- source: descript/shell-surfaces/surface-brace/introduction_seriko.md -->
**分類:** 設定ファイル

### 書式

`アニメーション（SERIKO）`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

## 概要

伺かのシェルはアニメーション機能を持つ。これは静止画像であるコマを連続的に描画することによって動画的表現を行うものである。

アニメーションは各サーフェスに対して設定される。そしてアニメーションの各コマとして用いる画像もまた別のサーフェスである。このときコマとして参照された側がまたさらにアニメーション定義を持っていたとしても、普通それは無視される（ただしSSPに限り、多重着せ替えと言う仕組みがある。[着せ替え](introduction_mayuna.md)の節参照）。

各サーフェスへの設定では、アニメーション自体をいつ開始するか、各コマにどのサーフェスを使い、どのような方法・時間間隔で描画するかといった内容を定義する必要がある。

なお、surfaces.txtにおける一連のアニメーションに関する仕様にはSERIKOという名前が与えられている。

## 各アニメーションの関係

全てのアニメーションにはIDが与えられる（具体的な指定はanimation\*.intervalの節参照）。

IDは単一のサーフェス内で重複が許されず、また異なるサーフェス間において同じIDをもつアニメーションは同じ意味を持つことが期待される。例えばキャラクターが正面を向いているsurface0と、横を向いているsurface1があったときに、その両方に「瞬き」のアニメーションを設定するとする。この時、キャラクターの姿勢の違いから実際に瞬きを表現するコマにあたる画像は違うものになるはずであるが、それにもかかわらず両方のサーフェスで同じアニメーションIDが与えられるべきである。特に後述の[着せ替え](introduction_mayuna.md)においてはこのIDと意味との関連付けは必須となる。

全ての異なるアニメーションは基本的に独立しており、非同期的に開始・終了する。<br />
例えば瞬きをするアニメーションと、トークに合わせて口元が動くアニメーションは、互いに他方が動いていようがいまいが気にせず開始・終了すべきであろうし、実際IDの異なるアニメーションとして定義されている限りはそのように動作する。

しかしその一方で、startやalternativestartなどの、他のアニメーションを実行するための特殊な描画メソッドによって、アニメーション自体を他のアニメーションを実行するトリガとする仕組みも用意されている。<br />
また、exclusiveオプションの指定により、排他的なアニメーションを実行することも可能である。

### 使用例

```
surface0
{
// 瞬き
animation0.interval,rarely
animation0.pattern0,overlay,101,700,200,100
animation0.pattern1,overlay,102,700,200,100
animation0.pattern2,overlay,101,700,200,100
animation0.pattern3,overlay,-1,700,0,0

// トークに合わせて口を動かす
animation10.interval,talk,2
animation10.pattern0,overlay,200,700,200,120
animation10.pattern1,overlay,201,700,200,120
animation10.pattern2,overlay,202,700,200,120
animation10.pattern3,overlay,-1,700,0,0
}
```

surfaces.txtにおけるアニメーションの定義は、例えば以上のようになる。

上記では、surface0に対して「瞬き」「トークに合わせて口を動かす」の2つアニメーションを定義している。

全てのアニメーション定義はinterval定義とpattern定義を含んでいる。他にオプション定義や、SSPの場合はアニメーション専用の触り判定定義もあるが、それらが省略可能なのに対して、interval定義は省略不能であり、また一連のアニメーション定義の先頭に出現する必要がある。pattern定義も少なくとも一つは存在する必要がある。

[interval定義](animation-star-.interval.md)はアニメーションがいつ再生されるかの設定である。上例では「rarely」「talk」「never」の三種類の指定が登場している。詳細は[アニメーションインターバルの節](h-animationinterval/introduction_animationinterval.md)を参照されたいが、大意として「瞬き」アニメーションはときどき再生され、「トークに合わせて口を動かす」アニメーションはキャラクターが2文字喋るごとに再生されるようになっている。

[pattern定義](animation-star-.pattern-star.md)はアニメーションの各「コマ」の設定である。そのコマの描画メソッド（[描画メソッド](h-drowmethod/introduction_drawmethod.md)の節参照）、表示するまでの待ち時間、そのコマを下のコマに対してどれだけ位置をずらして描画するかについて設定を行う。pattern定義はコマが必要なだけ用意すればよい。pattern\*の\*にある数字は、0から始まる連番である。

### 関連項目

- [descript/shell-surfaces/surface-brace/introduction_mayuna.md](descript/shell-surfaces/surface-brace/introduction_mayuna.md)
- [descript/shell-surfaces/surface-brace/animation-star-.interval.md](descript/shell-surfaces/surface-brace/animation-star-.interval.md)
- [descript/shell-surfaces/surface-brace/h-animationinterval/introduction_animationinterval.md](descript/shell-surfaces/surface-brace/h-animationinterval/introduction_animationinterval.md)
- [descript/shell-surfaces/surface-brace/animation-star-.pattern-star.md](descript/shell-surfaces/surface-brace/animation-star-.pattern-star.md)
- [descript/shell-surfaces/surface-brace/h-drowmethod/introduction_drawmethod.md](descript/shell-surfaces/surface-brace/h-drowmethod/introduction_drawmethod.md)

- 目次: descript/shell-surfaces/surface-brace/index.md

---

## 着せ替え（MAYUNA）

<!-- source: descript/shell-surfaces/surface-brace/introduction_mayuna.md -->
**分類:** 設定ファイル

### 書式

`着せ替え（MAYUNA）`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

## 概要

伺かのシェルは、着せ替えと呼ばれる仕組みを持つ。これは単一のシェル内で、複数の衣装などのパーツの表示・非表示や種類の切り替えを行うためのものである。

伺かのシェルにおける着せ替えは、アニメーションの一種として位置づけられる。<br />
ただし他のアニメーションのようにコマ送りされず、アニメーションの開始時に即時全てのコマ（pattern）およびベースのサーフェスが合成されて、以後静止画として扱われる点が特徴である（従ってpattern定義のウェイトパラメータは無視される）。<br />
この「描画があたかもベースサーフェスと一体化したかのように振舞う」という性質は、衣服のようなものを表現する目的に良く適う。

着せ替えのアニメーションとしての開始・終了は、主にオーナードローメニューの着せ替えメニューからスイッチする事で制御される。SSPの場合はそれに加えて、さくらスクリプトの[`\![bind]`](../../../list/sakura-script/surface/bang-bind.md)タグを用いたゴースト側からの制御が可能である。<br />
オーナードローメニュー側の設定は、surfaces.txtではなく[descript.txt](../../shell/index.md)で行うので、そちらのページを参照。

なお、surfaces.txtにおける一連のアニメーションに関する仕様にはMAYUNAという名前が与えられている。

## 利用可能な描画メソッド

MATERIA（本家伺か）においては、着せ替えのために用意された4つのメソッド、すなわち「bind」「add」「reduce」「insert」が利用可能であった。このうちbindは旧仕様で、addが上位互換にあたる。

SSPにおいては、普通のアニメーション描画メソッドとして用意されたものの一部が着せ替えでも利用可能である。

具体的に着せ替えで利用できる描画メソッドなどの詳細については[描画メソッド](h-drowmethod/introduction_drawmethod.md)の節参照。

## インターバルの組み合わせ指定におけるbind

SSPにおいては、[アニメーションインターバルの節](h-animationinterval/introduction_animationinterval.md)で触れているように、インターバルの組み合わせ指定が可能である。

組み合わせ指定の中にbindを含めた場合のアニメーションは、bind単体であれば本来持っていた静止画仕様であるという性質は失う（pattern定義のウェイトパラメータが無視されなくなる）。しかしアニメーションの寿命は変わらないので、例えばbind+runonceのような組み合わせ指定の場合、すべてのpatternの描画が終わった時点の表示が、以後ベースサーフェスの変更または着せ替え状態の変化があるまで継続し続けることになる。

従って、bindを含むインターバル組み合わせ指定では、pattern定義の最終行においてアニメーションの終了を行わず、静止画として残したい描画を合成しておくべきである。

## 多重着せ替え定義（SSPのみ）

アニメーションのコマとして参照した先のsurfaceに、そのsurfaceのアニメーションが定義されていた場合、通常それらは無視される。

しかしSSPではintervalがbindのアニメーション（＝着せ替え）のみ無視されず反映されるようになっている。

これによって、着せ替えの影響を受けるような構造のアニメーションについて、アニメーションのコマ側で着せ替えに応じた定義を行う事が可能である。

なお多重着せ替えを入れ子にする事も可能であるが、循環的な参照は無視される。

### 使用例

```
surface0
{
// 服1の定義　アニメーションIDは0
animation0.interval,bind
animation0.pattern0,add,500,0,50,100

// 服2の定義　アニメーションIDは1
animation1.interval,bind
animation1.pattern0,add,501,0,50,100
}

//--- 以下着せ替えパーツ定義 ---
// 服1
surface500
{
element0,overlay,dress1.png,0,0
}

// 服2
surface501
{
element0,overlay,dress2.png,0,0
}
```

surfaces.txtにおける着せ替えの定義は、例えば以上のようになる。

上記では、surface0に対して「服1」と「服2」の二つの着せ替えを定義している。

通常のアニメーション定義同様、interval定義とpattern定義が必要である。interval定義にbindを指定する事で、そのアニメーションが着せ替えの定義である事を示す。

アニメーションの場合pattern定義はコマの数だけ行うが、着せ替えの場合は静止画仕様であるので、コマというよりはパーツを必要なだけ合成することになる。例のように着せ替えを構成するパーツが一つで済むならば、pattern行は1行のみになる。また着せ替えの場合各パーツは即時合成されるので、ウェイトパラメータは無視される。

pattern定義の描画メソッドについては後述。

### 関連項目

- [list/sakura-script/surface/bang-bind.md](list/sakura-script/surface/bang-bind.md)
- [descript/shell-surfaces/surface-brace/h-drowmethod/introduction_drawmethod.md](descript/shell-surfaces/surface-brace/h-drowmethod/introduction_drawmethod.md)
- [descript/shell-surfaces/surface-brace/h-animationinterval/introduction_animationinterval.md](descript/shell-surfaces/surface-brace/h-animationinterval/introduction_animationinterval.md)

- 目次: descript/shell-surfaces/surface-brace/index.md

---

## SERIKOの旧定義と新定義について

<!-- source: descript/shell-surfaces/surface-brace/caption_seriko-redefine.md -->
**分類:** 設定ファイル

### 書式

`SERIKOの旧定義と新定義について`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

## SERIKOの新定義と旧定義とは

本家伺か（MATERIA）の開発末期のバージョンで、surfaces.txtへのSERIKO（アニメーション）に関する設定書式に変更がありました。<br />
これについて[本家仕様書](http://usada.sakura.vg/contents/seriko.html)にあるSERIKO/1.x系の従来書式の事を旧定義、対する公式にドキュメント化されないままとなった新たな書式（SERIKO/2.0）のことを新定義と呼ぶ事があります。

なお、*これとは全く別に*、MATERIA開発終了後にSSPなどがsufraces.txtの書式について独自に追加した記法などがあります（例えばsurface.appendや、surface1-9といった範囲指定）。<br />
これを含めて新定義と呼ぶ人や文献があるかもしれませんが、少なくともukadocで言う新旧定義はあくまでそのような用法ではなく、SERIKOの書式についての言葉である点に注意してください。

## 新定義と旧定義の違い

新定義における書式の変更点は以下の四つです。

1. [SERIKO関連の定義行](animation-star-.interval.md)を全て「animation」の語からはじめるように変更。
2. [pattern定義行](animation-star-.pattern-star.md)のパラメータの順序が変更された（描画メソッド指定を先頭に移動）。
3. pattern定義のウェイトパラメータの単位が、10ミリ秒から1ミリ秒に変更された。
4. 描画メソッドの[alternativestart](h-drowmethod/alternativestart.md)で、ID指定の括弧が\[\]から()に変更された。

これに加え、descriptブレスを設けて「[version,1](../descript-brace/version.md)」の定義を行うことが必要です。

以下は*同じ定義内容*の旧定義と新定義の例です。

```
// 旧定義
surface1
{
0interval,rarely
0pattern0,0,0,alternativestart,[1,2]

1interval,never
1pattern0,101,70,overlay,200,100
1pattern1,102,70,overlay,200,100
1pattern2,101,70,overlay,200,100
1pattern3,-1,70,overlay,0,0

2interval,never
2pattern0,101,70,overlay,200,100
2pattern1,102,70,overlay,200,100
2pattern2,101,70,overlay,200,100
2pattern3,-1,70,overlay,0,0
2pattern4,101,70,overlay,200,100
2pattern5,102,70,overlay,200,100
2pattern6,101,70,overlay,0,0
2pattern7,-1,70,overlay,0,0
}
```

```
// 新定義
surface1
{
animation0.interval,rarely
animation0.pattern0,alternativestart,(1,2)

animation1.interval,never
animation1.pattern0,overlay,101,700,200,100
animation1.pattern1,overlay,102,700,200,100
animation1.pattern2,overlay,101,700,200,100
animation1.pattern3,overlay,-1,700,0,0

animation2.interval,never
animation2.pattern0,overlay,101,700,200,100
animation2.pattern1,overlay,102,700,200,100
animation2.pattern2,overlay,101,700,200,100
animation2.pattern3,overlay,-1,700,0,0
animation2.pattern4,overlay,101,700,200,100
animation2.pattern5,overlay,102,700,200,100
animation2.pattern6,overlay,101,700,200,100
animation2.pattern7,overlay,-1,700,0,0
}
```

- アニメーションID
- パターンID
- サーフェスID
- 描画メソッド
- ウェイト
- x座標
- y座標

先頭が「animation」から始まるようになった他、ウェイトの数値が10倍になっていること、描画メソッドの指定がパラメータの先頭に移動したことに注意してください。<br />
またalternativestartは\[\]が()に変更されているほか、alternativestartの場合無視されるパラメータである「サーフェスID」「ウェイト」について、旧定義ではダミーの数値0を書いていたのに対し、新定義では描画メソッドが先頭に移動した関係から、「合成位置x,y」含めて丸ごと省略できていることもわかるかと思います。

## 新定義で記述する利点

- SSPが独自に追加した設定（このページにある項目で![Materia](../../../assets/image/icon_m.png)の表示がなく![SSP](../../../assets/image/icon_s.png)の表示のみがあるもの）については、旧定義で書かれる事が想定されていない場合があります。<br />
  今後追加されるあらゆる設定にも同様の事がいえます。<br />
  こうした設定を利用する場合は、新定義で記述することが望ましいでしょう（旧定義だと正常動作しない可能性がある）。<br />
  その場合、新旧定義を混在させるとエラーとなるので、新定義に統一する必要があります。
- ウェイトの単位が10msから1msに変更され、より細やかな設定が可能になります。
- また上例で見た通り、描画メソッドがパラメータの先頭に移動した事で、startやalternativestartのような特殊な描画メソッドで無視されるパラメータが綺麗に省略されることも利点かもしれません。
- 他に、「animation」の語句が明示される事で、SERIKOに関する定義のまとまりが強調され、よりその行の意味が解りやすくなる面もあるかもしれませんが、およそ見やすさというものは慣れや個人差によるところが大であり、旧定義の方が親しんでいるし見やすいというのも自然な感じ方です。

以上のような点にメリットを感じない場合、SSPのみでの対応を考えるなら必ずしも移行する意味はないかもしれません。

なお、UKADOCでは基本的にSERIKOに関しては新定義で記述を行っているため、旧定義の記述で書きたい場合は上記を参考に適宜読み替えてください。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell-surfaces/surface-brace/animation-star-.interval.md](descript/shell-surfaces/surface-brace/animation-star-.interval.md)
- [descript/shell-surfaces/surface-brace/animation-star-.pattern-star.md](descript/shell-surfaces/surface-brace/animation-star-.pattern-star.md)
- [descript/shell-surfaces/surface-brace/h-drowmethod/alternativestart.md](descript/shell-surfaces/surface-brace/h-drowmethod/alternativestart.md)
- [descript/shell-surfaces/descript-brace/version.md](descript/shell-surfaces/descript-brace/version.md)

- 目次: descript/shell-surfaces/surface-brace/index.md

---

## surface\*ブレスで可能なID指定

<!-- source: descript/shell-surfaces/surface-brace/caption_surfacebraceid.md -->
**分類:** 設定ファイル

### 書式

`surface\*ブレスで可能なID指定`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

以下の各記法は併用可能。いずれもSSP専用。

- **列挙指定「,」**:

  ```
  surface1,3,4,6,12
  {
  // 略
  }
  ```

  のように「,」区切りでIDを指定することで、複数のサーフェスに対して同じ内容で定義することが可能。

- **範囲指定「-」**:

  ```
  surface1-12
  {
  // 略
  }
  ```

  のように「-」を用いてIDを指定する事で、番号が連続する範囲の（例の場合surface1から12まで）複数のサーフェスに対して同じ内容で定義することが可能。

- **範囲指定の除外指定「!」**:

  ```
  surface1-30,!15,!20-25
  {
  // 略
  }
  ```

  のように、「!」に続けて単独または範囲指定したIDは、その定義の対象から除外される（例の場合結局surface1-14,16-19,26-30などとした場合と同義）。<br />
  なお、!による除外は記述の位置によらず他の指定よりも優先される（例えばsurface1-10,!2-4,3などと!の後に追記しても3は除外される）。

materia本来の仕様では、以下のようなsurface付での列挙指定のみ許される。

```
surface1,surface3,surface4
{
// 略
}
```

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell-surfaces/surface-brace/index.md

---

## surface\*ブレスとsurface.append\*ブレス

<!-- source: descript/shell-surfaces/surface-brace/caption_surface.append.md -->
**分類:** 設定ファイル

### 書式

`surface\*ブレスとsurface.append\*ブレス`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

surface.appendによる定義は、「既に（surfaceブレス、またはsuface\*.pngの存在によって）ある定義」に対してのみ付け加えられる。

従って例えば、

```
surface1,3
{
collision0,188,25,252,63,Head
collision1,180,191,220,222,Bust
}
```

の後に、追加定義のつもりで

```
surface1-3
{
animation0.interval,sometimes
animation0.pattern0,overlay,101,100,168,67
animation0.pattern1,overlay,100,100,168,67
animation0.pattern2,overlay,101,100,168,67
animation0.pattern3,overlay,-1,100,168,67
}
```

などとすると、本来定義するつもりのない「surface2」が*新設されて*、定義が行われてしまう。

このため、appendを使わない範囲指定の追加定義は「覚えのない重複定義エラー」などの原因になり得る。しかし、

```
surface.append1-3
{
// 略
}
```

とした場合は、既に定義のある「surface1」および「surface3」のみにappendで追加した定義が加わり、予め存在しない「surface2」は内部的にも*新設されない*。

なお、この関係から、*surfaceブレスは*定義ファイル（surfaces.txtなど）内で*surface.appendブレスより先に書く*必要がある事に注意。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell-surfaces/surface-brace/index.md

---

## ベースサーフェス

<!-- source: descript/shell-surfaces/surface-brace/caption_basesurface.md -->
**分類:** 設定ファイル

### 書式

`ベースサーフェス`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

## ベースサーフェス

各surfaceの基本的状態となる、アニメーションが合成される前の画像をベースサーフェスと呼ぶ。

アニメーションは通常ベースサーフェスの上位（画面手前側）に描画されることとなる。

## ベースサーフェスの実体

あるsurfaceのベースサーフェスは、IDに対応するsurface\*.pngと、IDに対応するsurfaceブレスでの[element指定](element-star.md)で定義される。

surface\*.pngがあるサーフェスでは、その画像がsurface\*のベースサーフェスとなる。ただし同時にelement0が定義されている場合、surface\*.pngの内容は破棄されelement0の定義内容で置き換わる（これは互換性確保のための仕様である）。

element1以降の定義がある場合は、それらの上に積み重なる形で順次合成され、最終的な合成結果がベースサーフェスとして扱われる。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell-surfaces/surface-brace/element-star.md](descript/shell-surfaces/surface-brace/element-star.md)

- 目次: descript/shell-surfaces/surface-brace/index.md

---

## 各要素の上下構造

<!-- source: descript/shell-surfaces/surface-brace/caption_z-axis.md -->
**分類:** 設定ファイル

### 書式

`各要素の上下構造`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

## 上位と下位

以下画面手前側を上位、画面奥側を下位として表現する。

## 各パーツの上下構造

elementおよび着せ替え（インターバルがbindのアニメーション）では、それぞれelementID・patternIDが小さい方が下位、大きい方が上位となる。

## ベースサーフェスと各アニメーションの上下構造

ベースサーフェスは基本的にすべての合成の最下位に置かれる画像だが、SSPの[backgroundオプション](animation-star-.option-2.md)が指定されたアニメーションは、ベースサーフェスより下位に（裏に）合成される。

着せ替えを含む各アニメーション間の上下構造は、通常アニメーションIDの大きい方から降順で上位となる（番号が大きい方から画面手前側に配置される）。ただしSSPではdescriptブレスで[animation-sort](../descript-brace/animation-sort.md)定義を行えば、昇順にもできる。

## 当たり判定（collision）の上下構造

あるサーフェスの当たり判定は、基本的にsurfaces.txtにおいて先に登場したcollision定義が上位となる。ただしSSPではdescriptブレスで[collision-sort](../descript-brace/collision-sort.md)定義を行えば、collisionIDを基準として昇順・降順にも設定できる。

またSSPでは[animation\*.collision](animation-star-.collision-star.md)の設定によって、特定のアニメーションが表示されている場合にのみ有効な当たり判定が設定できる。この場合はまず各アニメーションの上下構造が考慮された上で、それぞれアニメーション・ベースサーフェスの当たり判定が通常どおりの順序で評価される。

animation-sortの設定がdescendの場合を例としてまとめると、上位から下位へ順に

1. IDがより大きい通常のアニメーションの、より上位の当たり判定
2. IDがより大きい通常のアニメーションの、より下位の当たり判定
3. IDがより小さい通常のアニメーションの、より上位の当たり判定
4. IDがより小さい通常のアニメーションの、より下位の当たり判定
5. ベースサーフェスの、より上位の当たり判定
6. ベースサーフェスの、より下位の当たり判定
7. IDがより大きいbackgroundオプション付アニメーションの、より上位の当たり判定
8. IDがより大きいbackgroundオプション付アニメーションの、より下位の当たり判定
9. IDがより小さいbackgroundオプション付アニメーションの、より上位の当たり判定
10. IDがより小さいbackgroundオプション付アニメーションの、より下位の当たり判定

となる（ここでいうアニメーションには着せ替えも含む）。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell-surfaces/surface-brace/animation-star-.option-2.md](descript/shell-surfaces/surface-brace/animation-star-.option-2.md)
- [descript/shell-surfaces/descript-brace/animation-sort.md](descript/shell-surfaces/descript-brace/animation-sort.md)
- [descript/shell-surfaces/descript-brace/collision-sort.md](descript/shell-surfaces/descript-brace/collision-sort.md)
- [descript/shell-surfaces/surface-brace/animation-star-.collision-star.md](descript/shell-surfaces/surface-brace/animation-star-.collision-star.md)

- 目次: descript/shell-surfaces/surface-brace/index.md

---

## サーフェスIDの割り振り

<!-- source: descript/shell-surfaces/surface-brace/caption_standarddef.md -->
**分類:** 設定ファイル

### 書式

`サーフェスIDの割り振り`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

どんな表情・内容にどのサーフェスIDを割り振るかは、基本的に自由。

ただしsurface0,surface10はそれぞれデフォルトサーフェスとして必須とされ、たとえ相方側のないゴーストであってもsurface10として透明な画像などを用意する必要がある（SSPに限っては、必須とまではされない。またdescriptなどの設定でデフォルトサーフェスの変更も可能）。

また、一応の「事実上の標準」のようなIDの割り振りがあるので以下に示す。あくまで以下の割り振りは（0,10以外は）必須ではなく参考程度のもので、基本的には自由。

sakura側

- 00 素
- 01 照れ
- 02 驚き
- 03 不安
- 04 落ち込み
- 05 微笑み
- 06 目閉じ
- 07 怒り
- 08 冷笑
- 09 照れ怒り
- 25 歌

kero側

- 10 素
- 11 刮目
- 19 歌

なお、MATERIAではsurfaceIDにつかえる数字は0から8192までという制限がある。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell-surfaces/surface-brace/index.md

---

## element\*,描画メソッド,ファイル名,X座標,Y座標(,オプション...)

<!-- source: descript/shell-surfaces/surface-brace/element-star.md -->
**カテゴリ:** surfaceブレス

**分類:** 設定ファイル

**既定値:** 挙動なし

**対応:** Materia / SSP / CROW

### 書式

`element\*,描画メソッド,ファイル名,X座標,Y座標(,オプション...)`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

ベースサーフェスの合成。<br />
複数の画像を合成し、その合成結果をベースサーフェスとして一枚の画像のように扱う仕組み。<br />
サーフェスに対応するsurface\*.pngという画像がある場合、element0が定義されていると元のsurface\*.pngの内容が破棄されて、element0で置き換えられる<br />
element1以降は、その上に順次合成されていく。<br />
\*の部分（elementID）は同じsurface内で一貫した、0から始まる通し番号。<br />
描画メソッドは下記の[描画メソッド](h-drowmethod/index.md)参照。<br />
surface\*.pngまたはelement定義にアニメGIF/APNG/WebPアニメを指定すると、SERIKO定義を書かなくても自動的にアニメーションする(SSP 2.7.38～)。<br />
element定義されたサーフェスをアニメーションパーツとして用いた場合も、一枚の画像のように振る舞う(SSP 2.3.53～。それ以前は未定義)。

オプションは以下の通り。複数指定する場合は「element0,overlay,face.png,0,0,--clipping,10,10,50,50,--alpha,128」のように続けて記述できる。

- **--clipping,左,上,右,下**: \[SSP 2.8.15～\]左、上、右、下で指定された矩形部分のみを描画する。これを使用するとアニメーション読み込みは無効となる。<br />
  例：element0,overlay,face.png,0,0,--clipping,10,10,50,50
- **--alpha,値(0-255)**: \[SSP 2.8.37～\]描画する際の不透明度を指定する。0で完全透明、255で完全不透明。<br />
  例：element0,overlay,face.png,0,0,--alpha,128
- **--source,値**: \[SSP 2.8.41～\]複数の描画候補を持つ画像またはファイルから、実際に描画に用いる対象を指定する。<br />
  マルチページTIFFの場合は0オリジンのページ番号、DLL/EXE内アイコンの場合は0オリジンのリソース番号、PSDなどの場合はレイヤー名を指定する。<br />
  レイヤーグループの中にあるレイヤーを指定する場合は、::で区切ってグループ名を書く(グループのネスト対応)。<br />
  PSDなどのレイヤー情報に描画方法の情報が含まれる仕様がある場合に限り、描画メソッドの指定をautoにすることができる。<br />
  PSDなどの指定したレイヤーに不透明度設定がある場合、かつalphaオプションが指定されていない場合に、レイヤーの不透明度情報を自動的に使用する。<br />
  例：element0,auto,face.png,0,0,--source,顔::頭
- **--scaling,横,縦**: \[SSP 2.8.73～\]画像を指定サイズに拡大縮小して合成する。clippingと併用した場合は切り抜いた範囲に対して拡大縮小する。<br />
  横・縦の数値は末尾に%を付けると（clipping後の）元画像に対する百分率、無指定または末尾にpxを付けるとピクセル数として扱われる。<br />
  数値を負数にすると、絶対値のサイズで左右または上下を反転して表示する。<br />
  \[SSP 2.8.82～\]横・縦の片方に0を指定すると、0でない方のサイズに合わせて、元画像の縦横比を保ったまま拡大縮小する。<br />
  指定できるサイズは1～4096pxの範囲に制限される。<br />
  例：element0,overlay,face.png,0,0,--scaling,50%,50%<br />
  例：element0,overlay,face.png,0,0,--scaling,150,0（元画像が300x200なら150x100になる）
- **--scaling,サイズ,基準辺**: \[SSP 2.8.82～\]元画像の縦横比を保ったまま、基準辺が指定サイズになるよう拡大縮小して合成する。サイズはピクセル数のみで、%は使用できない。<br />
  基準辺にはlong（長辺）またはshort（短辺）を指定する。<br />
  基準辺の末尾にmaxを付けると縮小のみ（指定サイズより小さい画像は拡大しない）、minを付けると拡大のみ（指定サイズより大きい画像は縮小しない）となる。<br />
  long・shortを省略してmaxまたはminだけを書いた場合は、longを指定したものとして扱われる。<br />
  サイズを負数にすると、絶対値のサイズで左右上下とも反転して表示する。<br />
  指定できるサイズは1～4096pxの範囲に制限される。<br />
  例：element0,overlay,face.png,0,0,--scaling,300,long（元画像が400x300なら300x225になる）<br />
  例：element0,overlay,face.png,0,0,--scaling,300,longmax（長辺が300pxを超える場合のみ300pxまで縮小する）<br />
  例：element0,overlay,face.png,0,0,--scaling,300,shortmin（短辺が300px未満の場合のみ300pxまで拡大する）

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell-surfaces/surface-brace/index.md

---

## animation\*.interval,インターバル

<!-- source: descript/shell-surfaces/surface-brace/animation-star-.interval.md -->
**カテゴリ:** surfaceブレス

**分類:** 設定ファイル

**既定値:** 挙動なし

**対応:** Materia / SSP / CROW

### 書式

`animation\*.interval,インターバル`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

アニメーションが開始するタイミング（周期）の定義。<br />
インターバルは下記の[アニメーションインターバル](h-animationinterval/index.md)参照。SSPのみ+区切りで列挙する事で組み合わせ指定が可能。<br />
\*の部分（animationID）は任意の数字。そのスコープ内（`\0`、`\1`、...）の全surfaceで、共通して同じIDのアニメーションが同じ意味（例えば「瞬き」「口パク」「同じ服の着せ替え」など）を持つようにする。<br />
interval定義はそのIDのアニメーション定義全体の始点を示し、一連のanimation定義の中で必ず最初に記述されなければならない。<br />
アニメーションの重なり方とIDの順序の関係は[animation-sort](../descript-brace/animation-sort.md)参照。<br />
[旧定義](caption_seriko-redefine.md)：\*interval,インターバル

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell-surfaces/descript-brace/animation-sort.md](descript/shell-surfaces/descript-brace/animation-sort.md)
- [descript/shell-surfaces/surface-brace/caption_seriko-redefine.md](descript/shell-surfaces/surface-brace/caption_seriko-redefine.md)

- 目次: descript/shell-surfaces/surface-brace/index.md

---

## animation\*.pattern\*,描画メソッド,サーフェス番号,ウェイト,X座標,Y座標(,オプション...)

<!-- source: descript/shell-surfaces/surface-brace/animation-star-.pattern-star.md -->
**カテゴリ:** surfaceブレス

**分類:** 設定ファイル

**既定値:** 挙動なし

**対応:** Materia / SSP / CROW

### 書式

`animation\*.pattern\*,描画メソッド,サーフェス番号,ウェイト,X座標,Y座標(,オプション...)`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

アニメーションの各コマの定義。各コマは通常それ以前のコマをリセットして新たにベースサーフェスに合成される形で描画される（厳密には描画メソッドによる）。<br />
animationに続く\*の部分はanimationID（animation\*.intervalの\*と同一）。<br />
patternに次ぐ\*の部分（パターンID）は、一連のanimation\*.pattern定義において0から始まる通し番号。materiaでは127が上限。番号の小さい方から積み重なる形で描画される。<br />
描画メソッドは下記の[描画メソッド](h-drowmethod/index.md)参照。<br />
ウェイトはそのコマを描画する*まで*の待ち時間。単位はミリ秒。SSPのみ「最小ウェイト-最大ウェイト」とマイナス文字で区切った書き方もでき、その場合は最小～最大間でランダムに選択される。<br />
X座標、Y座標はそのコマをベース（そのコマまでの描画結果）に対してどれだけずらして表示するかの指定。<br />
サーフェス番号に-1でそのアニメーションの停止、-2で現在実行中の他の全てのアニメーションを停止する事ができる。いずれの場合も描画メソッドやX座標、Y座標は無視される。<br />
サーフェス番号にはname定義で指定したID以外の別名も指定できる。 (SSP 2.8.25～)<br />
[旧定義](caption_seriko-redefine.md)：\*pattern\*,サーフェスID,ウェイト,描画メソッド,X座標,Y座標

オプションは以下の通り。複数指定する場合は「animation0.pattern0,overlay,101,700,0,0,--alpha,128,--option2,...」のように続けて記述できる。

- **--alpha,値(0-255)**: \[SSP 2.8.37～\]描画する際の不透明度を指定する。0で完全透明、255で完全不透明。<br />
  例：animation0.pattern0,overlay,101,700,0,0,--alpha,128

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell-surfaces/surface-brace/caption_seriko-redefine.md](descript/shell-surfaces/surface-brace/caption_seriko-redefine.md)

- 目次: descript/shell-surfaces/surface-brace/index.md

---

## animation\*.option,exclusive

<!-- source: descript/shell-surfaces/surface-brace/animation-star-.option.md -->
**カテゴリ:** surfaceブレス

**分類:** 設定ファイル

**既定値:** 挙動なし

**対応:** Materia / SSP / CROW

### 書式

`animation\*.option,exclusive`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

アニメーションの排他的実行オプション。<br />
即ちexclusiveオプションが指定されたアニメーションが実行された時点で、他のすべてのアニメーションが停止し、またexclusiveオプションのアニメーションの終了まで、他のいかなるアニメーションも新たに開始されない。<br />
animationに続く\*の部分はanimationID（animation\*.intervalの\*と同一）。<br />
なおintervalがbindのアニメーションについてはこの指定は未定義である。<br />
SSPのみ、animation\*.option,exclusive,(1,3,5)のようにすると、指定IDのアニメーションに対してのみ限定的に排他制御することができる。<br />
[旧定義](caption_seriko-redefine.md)：\*option,exclusive

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell-surfaces/surface-brace/caption_seriko-redefine.md](descript/shell-surfaces/surface-brace/caption_seriko-redefine.md)

- 目次: descript/shell-surfaces/surface-brace/index.md

---

## animation\*.option,background

<!-- source: descript/shell-surfaces/surface-brace/animation-star-.option-2.md -->
**カテゴリ:** surfaceブレス

**分類:** 設定ファイル

**既定値:** 挙動なし

**対応:** SSP

### 書式

`animation\*.option,background`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

アニメーションの背面実行オプション。<br />
backgroundオプションが指定されたアニメーションはベースサーフェスの後ろ（画面奥側）で実行される。<br />
animationに続く\*の部分はanimationID（animation\*.intervalの\*と同一）。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell-surfaces/surface-brace/index.md

---

## animation\*.option,shared-index

<!-- source: descript/shell-surfaces/surface-brace/animation-star-.option-3.md -->
**カテゴリ:** surfaceブレス

**分類:** 設定ファイル

**既定値:** 挙動なし

**対応:** SSP 2.6.02

### 書式

`animation\*.option,shared-index`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

`\s`タグでのベースサーフェスの切り替えをまたいで、同じIDのアニメーションを途中から継続して実行する。<br />
具体的には、`\s`実行前にpattern4までアニメーションが実行されていたとして、`\s`実行後もpattern4から再スタートする。<br />
`\s`切り替え元・切り替え先の両方に指定が必要で、どちらか片方だけだとリセットされる。<br />
また、切り替え先のアニメーションでpattern IDが見つからない場合もリセットされる。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell-surfaces/surface-brace/index.md

---

## animation\*.option,オプション

<!-- source: descript/shell-surfaces/surface-brace/animation-star-.option-4.md -->
**カテゴリ:** surfaceブレス

**分類:** 設定ファイル

**既定値:** 挙動なし

**対応:** SSP

### 書式

`animation\*.option,オプション`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

exclusive・background・shared-indexオプションは同時指定可能で、+区切りで複数オプション可。例：exclusive+background<br />
animationに続く\*の部分はanimationID（animation\*.intervalの\*と同一）。<br />
animation\*.option,exclusive+background,(1,3,5) のようにすると、*exclusiveのみ*影響を受ける。<br />
なおintervalがbindのアニメーションについてはexclusive指定はそもそも未定義である。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell-surfaces/surface-brace/index.md

---

## animation\*.collision\*,当たり判定定義 animation\*.collisionex\*,当たり判定定義(ex)

<!-- source: descript/shell-surfaces/surface-brace/animation-star-.collision-star.md -->
**カテゴリ:** surfaceブレス

**分類:** 設定ファイル

**既定値:** 挙動なし

**対応:** SSP

### 書式

`animation\*.collision\*,当たり判定定義 animation\*.collisionex\*,当たり判定定義(ex)`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

通常の[collision](collision-star.md)や[collisionex](collisionex-star.md)のアニメーション動作中限定の定義。インターバルbindにも有効。<br />
animationに続く\*の部分はanimationID（animation\*.intervalの\*と同一）。<br />
collisionに次ぐ\*の部分は、一連のanimation\*.collision定義内で重複しない番号。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell-surfaces/surface-brace/collision-star.md](descript/shell-surfaces/surface-brace/collision-star.md)
- [descript/shell-surfaces/surface-brace/collisionex-star.md](descript/shell-surfaces/surface-brace/collisionex-star.md)

- 目次: descript/shell-surfaces/surface-brace/index.md

---

## animation\*.name,定義名

<!-- source: descript/shell-surfaces/surface-brace/animation-star-.name.md -->
**カテゴリ:** surfaceブレス

**分類:** 設定ファイル

**既定値:** 未定義

**対応:** SSP 2.8.24

### 書式

`animation\*.name,定義名`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

アニメーションの名前。animationIDと同様に、`\i[]`タグ・`\![anim]`タグ・start,stop・exclusivemodeなどのID欄に使用できる。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell-surfaces/surface-brace/index.md

---

## collision\*,始点X,始点Y,終点X,終点Y,ID

<!-- source: descript/shell-surfaces/surface-brace/collision-star.md -->
**カテゴリ:** surfaceブレス

**分類:** 設定ファイル

**既定値:** 挙動なし

**対応:** Materia / SSP / CROW

### 書式

`collision\*,始点X,始点Y,終点X,終点Y,ID`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

当たり判定。囲まれた範囲がIDの領域となる。<br />
\*の部分（collisionID）は、同じsurface内で重複しない通し番号。<br />
当たり判定の重なり方とIDの順序の関係は[collision-sort](../descript-brace/collision-sort.md)参照。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell-surfaces/descript-brace/collision-sort.md](descript/shell-surfaces/descript-brace/collision-sort.md)

- 目次: descript/shell-surfaces/surface-brace/index.md

---

## collisionex\*,ID,タイプ,座標1,座標2...

<!-- source: descript/shell-surfaces/surface-brace/collisionex-star.md -->
**カテゴリ:** surfaceブレス

**分類:** 設定ファイル

**既定値:** 挙動なし

**対応:** SSP

### 書式

`collisionex\*,ID,タイプ,座標1,座標2...`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

不定形当たり判定。<br />
\*の部分（collisionID）は、同じsurface内で重複しない通し番号。<br />
タイプは以下の通り。

- **rect**: 長方形。座標は始点XYと終点XYの4つ。<br />
  例：collisionex0,Head,rect,100,100,200,300
- **ellipse**: 楕円。座標は楕円を囲む長方形、始点XYと終点XYの4つ。<br />
  例：collisionex0,Head,ellipse,100,100,200,300
- **circle**: 真円。中心点のXYの値、半径の順で記述する。<br />
  例：collisionex0,Head,circle,100,200,20
- **polygon**: 多角形。座標は各頂点、交差可。<br />
  例：collisionex0,Head,polygon,100,100,200,300,50,200
- **region**: \[SSP 2.5.19～\]指定した画像ファイルの指定色の領域を当たり判定として扱う。<br />
  大量に(100～)使用すると全体的に動作が重くなるので注意。<br />
  「領域反転」をtrueにすると「指定色でない領域」の意味になる。省略可能。<br />
  指定フォーマット：ファイル名,R,G,B,領域反転(falseかtrue)<br />
  例1: collisionex0,Head,region,atari.png,255,0,0<br />
  例2: collisionex1,Head,region,atari.png,0,255,0,true

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell-surfaces/surface-brace/index.md

---

## sakura.balloon.offsetx,座標

<!-- source: descript/shell-surfaces/surface-brace/sakura.balloon.offsetx.md -->
**カテゴリ:** surfaceブレス

**分類:** 設定ファイル

**既定値:** 左右に出す時：バルーンの左右端と、サーフェスの右左端が揃う位置<br /> 頭上・足元に出す時：サーフェスの中央

**対応:** Materia / SSP / CROW

### 書式

`sakura.balloon.offsetx,座標`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

そのサーフェスでのみの本体側バルーン位置X座標。<br />
offsetx / offsety の後ろに方向を表す1文字を付けると、バルーンをどこに出すかによって違う値を使わせることができる(SSPのみ)。

- **offsetx / offsety**: 方向指定なし。下記が書かれていない時に使われる既定値。
- **offsetxl / offsetyl**: バルーンをシェルの左に出す時。
- **offsetxr / offsetyr**: バルーンをシェルの右に出す時。
- **offsetxc / offsetyc**: バルーンをシェルの頭上・足元に出す時。中央寄せになる2通りで共通。
- **offsetxb / offsetyb**: バルーンをシェルの足元に出す時。頭上と足元で違う値にしたい場合に使う。

offsetxb が無ければ offsetxc、それも無ければ offsetx が使われる。 offsetxc / offsetxl / offsetxr が無い時は offsetx が使われる。X座標とY座標はそれぞれ独立に決まる。<br />
ここで書いた値は、シェルの[descript.txt](../../shell/descript-txt/sakura.balloon.offsetx.md)に書いた同名の値より優先される。

符号の向きは[descript.txtのsakura.balloon.offsetx](../../shell/descript-txt/sakura.balloon.offsetx.md)と同じ。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell/descript-txt/sakura.balloon.offsetx.md](descript/shell/descript-txt/sakura.balloon.offsetx.md)

- 目次: descript/shell-surfaces/surface-brace/index.md

---

## sakura.balloon.offsety,座標

<!-- source: descript/shell-surfaces/surface-brace/sakura.balloon.offsety.md -->
**カテゴリ:** surfaceブレス

**分類:** 設定ファイル

**既定値:** 左右に出す時：バルーンの上端と、サーフェスの上端が揃う位置<br /> 頭上に出す時：バルーンの下端と、サーフェスの上端が揃う位置<br /> 足元に出す時：バルーンの上端と、サーフェスの下端が揃う位置

**対応:** Materia / SSP / CROW

### 書式

`sakura.balloon.offsety,座標`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

そのサーフェスでのみの本体側バルーン位置Y座標。<br />
方向を表す1文字(l / r / c / b)を後ろに付ける書き方については[sakura.balloon.offsetx](sakura.balloon.offsetx.md)を参照。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell-surfaces/surface-brace/sakura.balloon.offsetx.md](descript/shell-surfaces/surface-brace/sakura.balloon.offsetx.md)

- 目次: descript/shell-surfaces/surface-brace/index.md

---

## kero.balloon.offsetx,座標

<!-- source: descript/shell-surfaces/surface-brace/kero.balloon.offsetx.md -->
**カテゴリ:** surfaceブレス

**分類:** 設定ファイル

**既定値:** 左右に出す時：バルーンの左右端と、サーフェスの右左端が揃う位置<br /> 頭上・足元に出す時：サーフェスの中央

**対応:** Materia / SSP / CROW

### 書式

`kero.balloon.offsetx,座標`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

そのサーフェスでのみの相方側バルーン位置X座標。<br />
方向を表す1文字(l / r / c / b)を後ろに付ける書き方については[sakura.balloon.offsetx](sakura.balloon.offsetx.md)を参照。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell-surfaces/surface-brace/sakura.balloon.offsetx.md](descript/shell-surfaces/surface-brace/sakura.balloon.offsetx.md)

- 目次: descript/shell-surfaces/surface-brace/index.md

---

## kero.balloon.offsety,座標

<!-- source: descript/shell-surfaces/surface-brace/kero.balloon.offsety.md -->
**カテゴリ:** surfaceブレス

**分類:** 設定ファイル

**既定値:** 左右に出す時：バルーンの上端と、サーフェスの上端が揃う位置<br /> 頭上に出す時：バルーンの下端と、サーフェスの上端が揃う位置<br /> 足元に出す時：バルーンの上端と、サーフェスの下端が揃う位置

**対応:** Materia / SSP / CROW

### 書式

`kero.balloon.offsety,座標`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

そのサーフェスでのみの相方側バルーン位置Y座標。<br />
方向を表す1文字(l / r / c / b)を後ろに付ける書き方については[sakura.balloon.offsetx](sakura.balloon.offsetx.md)を参照。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell-surfaces/surface-brace/sakura.balloon.offsetx.md](descript/shell-surfaces/surface-brace/sakura.balloon.offsetx.md)

- 目次: descript/shell-surfaces/surface-brace/index.md

---

## balloon.offsetx,座標

<!-- source: descript/shell-surfaces/surface-brace/balloon.offsetx.md -->
**カテゴリ:** surfaceブレス

**分類:** 設定ファイル

**既定値:** 左右に出す時：バルーンの左右端と、サーフェスの右左端が揃う位置<br /> 頭上・足元に出す時：サーフェスの中央

**対応:** SSP

### 書式

`balloon.offsetx,座標`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

そのサーフェスでのみのバルーン位置X座標(本体・相方問わず)。<br />
offset.xとも記述可能。<br />
方向を表す1文字(l / r / c / b)を後ろに付ける書き方については[sakura.balloon.offsetx](sakura.balloon.offsetx.md)を参照。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell-surfaces/surface-brace/sakura.balloon.offsetx.md](descript/shell-surfaces/surface-brace/sakura.balloon.offsetx.md)

- 目次: descript/shell-surfaces/surface-brace/index.md

---

## balloon.offsety,座標

<!-- source: descript/shell-surfaces/surface-brace/balloon.offsety.md -->
**カテゴリ:** surfaceブレス

**分類:** 設定ファイル

**既定値:** 左右に出す時：バルーンの上端と、サーフェスの上端が揃う位置<br /> 頭上に出す時：バルーンの下端と、サーフェスの上端が揃う位置<br /> 足元に出す時：バルーンの上端と、サーフェスの下端が揃う位置

**対応:** SSP

### 書式

`balloon.offsety,座標`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

そのサーフェスでのみのバルーン位置Y座標(本体・相方問わず)。<br />
offset.yとも記述可能。<br />
方向を表す1文字(l / r / c / b)を後ろに付ける書き方については[sakura.balloon.offsetx](sakura.balloon.offsetx.md)を参照。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell-surfaces/surface-brace/sakura.balloon.offsetx.md](descript/shell-surfaces/surface-brace/sakura.balloon.offsetx.md)

- 目次: descript/shell-surfaces/surface-brace/index.md

---

## point.centerx,座標

<!-- source: descript/shell-surfaces/surface-brace/point.centerx.md -->
**カテゴリ:** surfaceブレス

**分類:** 設定ファイル

**既定値:** サーフィスの中心(幅÷2)

**対応:** Materia / SSP / CROW

### 書式

`point.centerx,座標`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

サーフェスの中心X座標。<br />
通常は使用されないが、Sakura APIなど外部から取得可能。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell-surfaces/surface-brace/index.md

---

## point.centery,座標

<!-- source: descript/shell-surfaces/surface-brace/point.centery.md -->
**カテゴリ:** surfaceブレス

**分類:** 設定ファイル

**既定値:** サーフェスの中心(高さ÷2)

**対応:** Materia / SSP / CROW

### 書式

`point.centery,座標`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

サーフェスの中心Y座標。<br />
通常は使用されないが、Sakura APIなど外部から取得可能。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell-surfaces/surface-brace/index.md

---

## point.kinoko.centerx,座標

<!-- source: descript/shell-surfaces/surface-brace/point.kinoko.centerx.md -->
**カテゴリ:** surfaceブレス

**分類:** 設定ファイル

**既定値:** サーフェスの中心(幅÷2)

**対応:** Materia / SSP / CROW

### 書式

`point.kinoko.centerx,座標`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

きのこの生えるX座標。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell-surfaces/surface-brace/index.md

---

## point.kinoko.centery,座標

<!-- source: descript/shell-surfaces/surface-brace/point.kinoko.centery.md -->
**カテゴリ:** surfaceブレス

**分類:** 設定ファイル

**既定値:** サーフェスの上端＋20ピクセル下(SSP)

**対応:** Materia / SSP / CROW

### 書式

`point.kinoko.centery,座標`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

きのこの生えるY座標。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell-surfaces/surface-brace/index.md

---

## point.basepos.x,座標

<!-- source: descript/shell-surfaces/surface-brace/point.basepos.x.md -->
**カテゴリ:** surfaceブレス

**分類:** 設定ファイル

**既定値:** サーフェスの中心(幅÷2)

**対応:** SSP

### 書式

`point.basepos.x,座標`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

ウインドウを初期配置・位置保存する際の基準位置のX座標。<br />
異なるサーフェスサイズの画像に切り替えた際の位置ずれなどを調整することができる。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell-surfaces/surface-brace/index.md

---

## point.basepos.y,座標

<!-- source: descript/shell-surfaces/surface-brace/point.basepos.y.md -->
**カテゴリ:** surfaceブレス

**分類:** 設定ファイル

**既定値:** サーフェスの下端

**対応:** SSP

### 書式

`point.basepos.y,座標`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

ウインドウを初期配置・位置保存する際の基準位置のY座標です。<br />
異なるサーフェスサイズの画像に切り替えた際の位置ずれなどを調整することができる。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell-surfaces/surface-brace/index.md

---

## point.osuwaripos.x,座標

<!-- source: descript/shell-surfaces/surface-brace/point.osuwaripos.x.md -->
**カテゴリ:** surfaceブレス

**分類:** 設定ファイル

**既定値:** `point.basepos.x`と同じ（書いていなければ、その既定のサーフェスの中心(幅÷2)）

**対応:** SSP (2.9.34)

### 書式

`point.osuwaripos.x,座標`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

お座り（[`\![set,alignmenttodesktop,osuwari,…]`](../../../list/sakura-script/surface/bang-set-alignmenttodesktop.note.md)の`--origin=osuwari`）で、他のウインドウや画面の矩形に合わせる点のX座標。サーフェスの左端からの距離で、サーフェスの拡大縮小に合わせて拡大縮小される。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/sakura-script/surface/bang-set-alignmenttodesktop.note.md](list/sakura-script/surface/bang-set-alignmenttodesktop.note.md)

- 目次: descript/shell-surfaces/surface-brace/index.md

---

## point.osuwaripos.y,座標

<!-- source: descript/shell-surfaces/surface-brace/point.osuwaripos.y.md -->
**カテゴリ:** surfaceブレス

**分類:** 設定ファイル

**既定値:** `point.basepos.y`と同じ（書いていなければ、その既定のサーフェスの下端）

**対応:** SSP (2.9.34)

### 書式

`point.osuwaripos.y,座標`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

お座り（[`\![set,alignmenttodesktop,osuwari,…]`](../../../list/sakura-script/surface/bang-set-alignmenttodesktop.note.md)の`--origin=osuwari`）で、他のウインドウや画面の矩形に合わせる点のY座標。サーフェスの上端からの距離で、サーフェスの拡大縮小に合わせて拡大縮小される。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/sakura-script/surface/bang-set-alignmenttodesktop.note.md](list/sakura-script/surface/bang-set-alignmenttodesktop.note.md)

- 目次: descript/shell-surfaces/surface-brace/index.md

---

## icon.rect,始点X,始点Y,終点X,終点Y

<!-- source: descript/shell-surfaces/surface-brace/icon.rect.md -->
**カテゴリ:** surfaceブレス

**分類:** 設定ファイル

**既定値:** 未指定(collisionのface/顔・head/頭から自動検出)

**対応:** SSP 2.8.52

### 書式

`icon.rect,始点X,始点Y,終点X,終点Y`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

顔サムネイル(バックログ／発言履歴ウィンドウなどで使用される、キャラクターの顔部分を切り出した縮小画像)の切り出し矩形を明示指定する。<br />
指定した場合、当たり判定のface/顔やhead/頭を用いた自動検出（[collision](collision-star.md)参照）より優先される。

face/headの自動検出と異なり、指定した矩形はそのまま採用され、余白を持たせる拡大処理は行われない。<br />
ただし出力は正方形になるため、指定矩形の縦横のうち長い方の辺を基準に、矩形の中心を基準として正方形に整形される。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell-surfaces/surface-brace/collision-star.md](descript/shell-surfaces/surface-brace/collision-star.md)

- 目次: descript/shell-surfaces/surface-brace/index.md

---

## name,定義名

<!-- source: descript/shell-surfaces/surface-brace/name.md -->
**カテゴリ:** surfaceブレス

**分類:** 設定ファイル

**既定値:** 未定義

**対応:** SSP 2.8.24

### 書式

`name,定義名`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

サーフェスの名前。surface.aliasブレスと同様に扱われ、`\s[]`タグでIDの代わりに使用できる。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell-surfaces/surface-brace/index.md

---

## アニメーションインターバル

<!-- source: descript/shell-surfaces/surface-brace/h-animationinterval/introduction_animationinterval.md -->
**分類:** 設定ファイル

### 書式

`アニメーションインターバル`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

## 概要

[animation\*.interval](../animation-star-.interval.md)において指定される、アニメーションが動作する周期・タイミング（トリガー）の指定。

## 組み合わせ指定（SSP拡張機能）

SSPの場合、アニメーションインターバルは「+」区切りで列挙する事で複数の指定を組み合わせた指定をする事ができる。元来bindに対して指定する事が想定された仕様のため、bindなしでの指定については動いているとしても要注意。

以下に組み合わせの例を挙げる。

- **bind+always**: その着せ替えがONの場合に、常に実行されるアニメーション。
- **bind+runonce**: その着せ替えがONの場合に、その着せ替え定義のされているサーフェスに切り替わった時か、逆にそのサーフェス表示中にその着せ替え定義がONになった場合に一度だけ実行されるアニメーション。
- **bind+random,頻度**: その着せ替えがONの場合に、毎秒(1/頻度)の確率で発生するアニメーション。
- **bind+periodic,間隔**: その着せ替えがONの場合に、(間隔)秒毎に発生するアニメーション。
- **bind+runonce+random,5**: その着せ替えがONの場合に、その着せ替え定義のされているサーフェスに切り替わった時か、逆にそのサーフェス表示中にその着せ替え定義がONになった場合に一度実行され、以後毎秒5分の1の確率で再生されるアニメーション。

bindに対して+区切りで他の指定をした場合、bindインターバルが本来持つ「pattern定義のウェイトパラメータが無視されて静止画としてベースサーフェスと一体化する」といった性質は失われる。

また、random・periodic・talkのようなパラメータが必要な指定では、パラメータは組み合わせ指定の場合も末尾に書く。

以下は*誤り*。

```
animation0.interval,random,5+bind
```

以下は*正しい*。

```
animation1.interval,bind+random,5
```

パラメータのあるインターバル指定同士を組み合わせるのは不可。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell-surfaces/surface-brace/animation-star-.interval.md](descript/shell-surfaces/surface-brace/animation-star-.interval.md)

- 目次: descript/shell-surfaces/surface-brace/h-animationinterval/index.md

---

## sometimes

<!-- source: descript/shell-surfaces/surface-brace/h-animationinterval/sometimes.md -->
**カテゴリ:** surfaceブレス \> アニメーションインターバル

**分類:** 設定ファイル

**対応:** Materia / SSP / CROW

### 書式

`sometimes`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

そのサーフェスである間毎秒2分の1の確率で再生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell-surfaces/surface-brace/h-animationinterval/index.md

---

## rarely

<!-- source: descript/shell-surfaces/surface-brace/h-animationinterval/rarely.md -->
**カテゴリ:** surfaceブレス \> アニメーションインターバル

**分類:** 設定ファイル

**対応:** Materia / SSP / CROW

### 書式

`rarely`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

そのサーフェスである間毎秒4分の1の確率で再生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell-surfaces/surface-brace/h-animationinterval/index.md

---

## random,数値

<!-- source: descript/shell-surfaces/surface-brace/h-animationinterval/random.md -->
**カテゴリ:** surfaceブレス \> アニメーションインターバル

**分類:** 設定ファイル

**対応:** Materia / SSP / CROW

### 書式

`random,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

そのサーフェスである間毎秒数値分の1の確率で再生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell-surfaces/surface-brace/h-animationinterval/index.md

---

## periodic,数値

<!-- source: descript/shell-surfaces/surface-brace/h-animationinterval/periodic.md -->
**カテゴリ:** surfaceブレス \> アニメーションインターバル

**分類:** 設定ファイル

**対応:** SSP

### 書式

`periodic,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

そのサーフェスである間数値秒間隔で定期的に再生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell-surfaces/surface-brace/h-animationinterval/index.md

---

## always

<!-- source: descript/shell-surfaces/surface-brace/h-animationinterval/always.md -->
**カテゴリ:** surfaceブレス \> アニメーションインターバル

**分類:** 設定ファイル

**対応:** Materia / SSP / CROW

### 書式

`always`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

そのサーフェスである間ループ再生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell-surfaces/surface-brace/h-animationinterval/index.md

---

## runonce

<!-- source: descript/shell-surfaces/surface-brace/h-animationinterval/runonce.md -->
**カテゴリ:** surfaceブレス \> アニメーションインターバル

**分類:** 設定ファイル

**対応:** Materia / SSP / CROW

### 書式

`runonce`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

サーフェスに切り替わった瞬間に1回のみ再生。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell-surfaces/surface-brace/h-animationinterval/index.md

---

## never

<!-- source: descript/shell-surfaces/surface-brace/h-animationinterval/never.md -->
**カテゴリ:** surfaceブレス \> アニメーションインターバル

**分類:** 設定ファイル

**対応:** Materia / SSP / CROW

### 書式

`never`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

自動では実行されない。他のアニメーションからのstartメソッドやalternativestartメソッドなどによる呼びだしか、さくらスクリプトの[`\i[*]`](../../../../list/sakura-script/surface/i-ID.md)などによる命令以外では再生しないアニメーションに対して指定する。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/sakura-script/surface/i-ID.md](list/sakura-script/surface/i-ID.md)

- 目次: descript/shell-surfaces/surface-brace/h-animationinterval/index.md

---

## yen-e

<!-- source: descript/shell-surfaces/surface-brace/h-animationinterval/yen-e.md -->
**カテゴリ:** surfaceブレス \> アニメーションインターバル

**分類:** 設定ファイル

**対応:** Materia / SSP / CROW

### 書式

`yen-e`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

SakuraScriptで`\e`が来た時に実行。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell-surfaces/surface-brace/h-animationinterval/index.md

---

## talk,数値

<!-- source: descript/shell-surfaces/surface-brace/h-animationinterval/talk.md -->
**カテゴリ:** surfaceブレス \> アニメーションインターバル

**分類:** 設定ファイル

**対応:** Materia / SSP / CROW

### 書式

`talk,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

そのサーフェスでバルーン内にテキストが表示されていく時に実行。<br />
数値分の文字がくるごとにアニメーションする。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell-surfaces/surface-brace/h-animationinterval/index.md

---

## starttalk

<!-- source: descript/shell-surfaces/surface-brace/h-animationinterval/starttalk.md -->
**カテゴリ:** surfaceブレス \> アニメーションインターバル

**分類:** 設定ファイル

**対応:** SSP 2.7.26

### 書式

`starttalk`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

該当するスコープのトークがはじまった時に実行。<br />
具体的には、吹き出しで何か喋りはじめた時に実行される。（`\_s`タグによるシンクロ表示含む）<br />
短時間の間に頻繁にスコープが切り替わるようなスクリプトでは、アニメーション発動が追いつかず実行されない場合がある点に注意。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell-surfaces/surface-brace/h-animationinterval/index.md

---

## endtalk

<!-- source: descript/shell-surfaces/surface-brace/h-animationinterval/endtalk.md -->
**カテゴリ:** surfaceブレス \> アニメーションインターバル

**分類:** 設定ファイル

**対応:** SSP 2.7.26

### 書式

`endtalk`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

該当するスコープのトークが終わった時に実行。<br />
具体的には、`\0`・`\1`・`\p[2]`タグでスコープが切り替わってスコープから外れた際、かつstarttalkの発動履歴がある場合に実行される。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell-surfaces/surface-brace/h-animationinterval/index.md

---

## bind

<!-- source: descript/shell-surfaces/surface-brace/h-animationinterval/bind.md -->
**カテゴリ:** surfaceブレス \> アニメーションインターバル

**分類:** 設定ファイル

**対応:** Materia / SSP / CROW

### 書式

`bind`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

そのアニメーションをサーフェスの[着せ替え](../introduction_mayuna.md)として定義する。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell-surfaces/surface-brace/introduction_mayuna.md](descript/shell-surfaces/surface-brace/introduction_mayuna.md)

- 目次: descript/shell-surfaces/surface-brace/h-animationinterval/index.md

---

## 描画メソッド

<!-- source: descript/shell-surfaces/surface-brace/h-drowmethod/introduction_drawmethod.md -->
**分類:** 設定ファイル

### 書式

`描画メソッド`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

## 概要

[animationパターン定義](../animation-star-.pattern-star.md)および[element定義](../element-star.md)における、各コマ（パーツ）の合成・描画方法。

画像の合成ではなく、[ベースサーフェス](../caption_basesurface.md)の置き換え(base)、ベースサーフェスの移動（move）や他のアニメーションの挿入・実行（insert、start、stop、alternativestart、alternativestop）といった様々な役割のメソッドが存在する。

## 着せ替えにおける描画メソッドの扱い

着せ替え定義中では、画像の合成でないメソッド（move、insert、start、stop、alternativestart、alternativestop）は無効である（overlayとして扱われる）。ただしbaseは一番最初のpatternに使用した場合のみ有効であり、その着せ替えがONになっている場合のみベースサーフェスを置き換えるような仕組みが実現できる。

着せ替え用のメソッドとして実装されているaddとbindは、実装上はoverlayと同義である。着せ替えにおいてこの三つはどれを指定しても結局同じ効果となる。

## element定義における描画メソッドの扱い

element定義中では、画像の合成でないメソッド（base、move、insert、start、stop、alternativestart、alternativestop）は無効である（overlayとして扱われる）。

その他着せ替え用のメソッドadd、bindも無効である（が、SSPの現実装において無効な指定はoverlayと読み替えられるため、結果的に指定どおりの描画にはなる）。

自明ではあるが、最初のelement（element0、surface\*.pngが存在しない場合のはそれ以降の場合もある）で指定された描画メソッドはほとんどのものがbaseと同義になる。ただしasisメソッドで透過色がそのまま表示される点は有効である。

なお、element合成されたサーフェスがアニメーションパーツとして用いられた場合、element合成の結果が一枚の画像のように扱われる。ただしこの実装はSSP2.3.53からのもので、それ以前は未定義であった事に注意。

## 合成系メソッドのelement・アニメーション・着せ替えでの相違点と共通点

合成系のメソッドの意味合いは、element・アニメーション・着せ替えのそれぞれで異なってくる。

element定義は、ベースサーフェスとなる一枚の静止画を得ることが目的である。element定義では、直前までの合成結果に対してさらに次の合成が繰り返されてゆき、最終的な合成結果として一枚の静止画を得る。

着せ替え定義もelement定義と同様に、静止画を得るための仕組みであるので、描画メソッドの解決の流れはelement定義とよく似ている。着せ替えのpattern定義では、最初のpatternがベースサーフェスに対して合成され、以後直前までの合成結果に対してさらに次の合成が繰り返されてゆき、最終的な合成結果として得られた一枚の静止画を得る。従って、着せ替えはベースサーフェスと一体化したように振る舞うことになる。

対して着せ替えでない通常のアニメーションは、動画的表現であるので、前二者とは流れが大きく異なる。アニメーションの各pattern定義は、あくまでもアニメーションを構成する各コマの定義であり、それぞれ独立している。各pattern定義はベースサーフェスと新たな画像の二つを合成して新たなコマを作り出すので、前のpattern定義（前のコマ）での合成結果は次のコマには影響しない。そうして次々と新しいコマを描画することで、動画的な表現が実現される。

しかしながらいずれの場合も、合成系メソッドは「元の画像」と「新たな画像」の二つ画像を合成する機能を担う点は共通している。そこでukadocでは、便宜上描画メソッドの説明において、*「元の画像」*を*ベースレイヤ*、後者の*「新たな画像」*を*新規レイヤ*と呼ぶことにする。

この二語を用いて言い換えると、アニメーションの各pattern定義は、ベースサーフェスをベースレイヤとして新規レイヤを合成することでコマを作り出すものである。対して着せ替え及びelement合成は、直前までの合成結果をベースレイヤとして新規レイヤを合成してゆく繰り返しの結果として、一枚の静止画を得るものである。

## 描画メソッドと透過色

画像の左上隅1ピクセルの色が透過色として扱われ、実際の表示上は同色の部分が透過されるのは、pattern定義に使われるsurfaceや、element定義に使われる画像についても同様である。

この時合成される各画像の透過色のRGB値は、特に統一されている必要はない。

なお各描画メソッドは、透過色の扱いについてそれぞれ特徴があるため、各項目を参照されたい。

## ベースレイヤと新規レイヤのずれ・重なり

（画像サイズまたは位置の関係で）ベースレイヤの外側の領域に新規レイヤを合成した場合の挙動は、ベースウェアの実装に委ねられている。

MATERIAではベースレイヤの外にはみ出た部分は単に表示されない。

CROWではベースレイヤの外にはみ出るような合成を行うと、正しく描画されなくなる。

SSPにおいてはベースレイヤの外にはみ出るような新規レイヤの合成が許されており、*新規レイヤがはみ出なくなるだけベースレイヤに全透明領域が補われる*ような挙動となる。

また逆に新規レイヤの外側の領域は、*全透明領域とは異なる空の領域*であり、合成に際して*何も起こらず、ベースレイヤの内容がそのまま残る*。この事は、特に新規レイヤの全透明領域が合成結果に影響するreplaceメソッドおよびreduceメソッドを理解する上で注意すべき前提である。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell-surfaces/surface-brace/animation-star-.pattern-star.md](descript/shell-surfaces/surface-brace/animation-star-.pattern-star.md)
- [descript/shell-surfaces/surface-brace/element-star.md](descript/shell-surfaces/surface-brace/element-star.md)
- [descript/shell-surfaces/surface-brace/caption_basesurface.md](descript/shell-surfaces/surface-brace/caption_basesurface.md)

- 目次: descript/shell-surfaces/surface-brace/h-drowmethod/index.md

---

## base

<!-- source: descript/shell-surfaces/surface-brace/h-drowmethod/base.md -->
**カテゴリ:** surfaceブレス \> 描画メソッド

**分類:** 設定ファイル

**対応:** Materia / SSP / CROW

### 書式

`base`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

[ベースサーフェス](../caption_basesurface.md)を*新規レイヤ*で完全に置き換える。collisionもコマのサーフェスに定義されたものに更新される。<br />
このメソッドのパターンを重ねると、サーフェス全面を描画し直すことによるアニメーション（いわばパラパラ漫画）が実現される。<br />
この描画メソッドが指定されたpattern定義では、XY座標は無視される。<br />
着せ替えおよびelementでは、baseメソッドは最初（element0、pattern0）にしか用いることができない。それ以外はoverlayに読み変えられる。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell-surfaces/surface-brace/caption_basesurface.md](descript/shell-surfaces/surface-brace/caption_basesurface.md)

- 目次: descript/shell-surfaces/surface-brace/h-drowmethod/index.md

---

## overlay

<!-- source: descript/shell-surfaces/surface-brace/h-drowmethod/overlay.md -->
**カテゴリ:** surfaceブレス \> 描画メソッド

**分類:** 設定ファイル

**対応:** Materia / SSP / CROW

### 書式

`overlay`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

*ベースレイヤ*に*新規レイヤ*を単に重ねる。<br />
着せ替え・elementでも使用できる（着せ替えの場合、[add](add.md)、[bind](bind.md)も同じ効果となる）。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell-surfaces/surface-brace/h-drowmethod/add.md](descript/shell-surfaces/surface-brace/h-drowmethod/add.md)
- [descript/shell-surfaces/surface-brace/h-drowmethod/bind.md](descript/shell-surfaces/surface-brace/h-drowmethod/bind.md)

- 目次: descript/shell-surfaces/surface-brace/h-drowmethod/index.md

---

## overlay-fast

<!-- source: descript/shell-surfaces/surface-brace/h-drowmethod/overlay-fast.md -->
**カテゴリ:** surfaceブレス \> 描画メソッド

**分類:** 設定ファイル

**対応:** SSP 2.8.36

### 書式

`overlay-fast`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

*ベースレイヤ*の不透明度に応じて、*新規レイヤ*を重ねる。<br />
*ベースレイヤ*の半透明部分では、透明度が低い部分ほど濃く*新規レイヤ*を合成し、不透明であれば完全に合成し、全透明であれば一切合成しない。<br />
[interpolate](interpolate.md)メソッドの対になるメソッド。<br />
着せ替え・elementでも使用できる。<br />
名称中の「fast」は歴史的な経緯によるもので、処理速度が速いわけではない。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell-surfaces/surface-brace/h-drowmethod/interpolate.md](descript/shell-surfaces/surface-brace/h-drowmethod/interpolate.md)

- 目次: descript/shell-surfaces/surface-brace/h-drowmethod/index.md

---

## overlayfast

<!-- source: descript/shell-surfaces/surface-brace/h-drowmethod/overlayfast.md -->
**カテゴリ:** surfaceブレス \> 描画メソッド

**分類:** 設定ファイル

**対応:** Materia / SSP / CROW

### 書式

`overlayfast`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

!!! warning "非推奨"
    この項目は非推奨である。


[overlay-fast](overlay-fast.md)の旧称。互換性のために維持されている（廃止予定なし）。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell-surfaces/surface-brace/h-drowmethod/overlay-fast.md](descript/shell-surfaces/surface-brace/h-drowmethod/overlay-fast.md)

- 目次: descript/shell-surfaces/surface-brace/h-drowmethod/index.md

---

## blend-multiply

<!-- source: descript/shell-surfaces/surface-brace/h-drowmethod/blend-multiply.md -->
**カテゴリ:** surfaceブレス \> 描画メソッド

**分類:** 設定ファイル

**対応:** SSP 2.8.36

### 書式

`blend-multiply`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

*新規レイヤ*を乗算合成で重ねる。<br />
Photoshopなど画像編集ソフトの乗算（Multiply）レイヤー合成に相当する。<br />
着せ替え・elementでも使用できる。<br />
シェルのdescript.txtに[`seriko.use_self_alpha,full`](../../../shell/descript-txt/seriko.use_self_alpha.md)を設定することを推奨する。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell/descript-txt/seriko.use_self_alpha.md](descript/shell/descript-txt/seriko.use_self_alpha.md)

- 目次: descript/shell-surfaces/surface-brace/h-drowmethod/index.md

---

## blend-multiply-fast

<!-- source: descript/shell-surfaces/surface-brace/h-drowmethod/blend-multiply-fast.md -->
**カテゴリ:** surfaceブレス \> 描画メソッド

**分類:** 設定ファイル

**対応:** SSP 2.8.36

### 書式

`blend-multiply-fast`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

*ベースレイヤ*の不透明度に応じて、*新規レイヤ*を乗算合成で重ねる。<br />
挙動はoverlay-fastと同様で外形は変わらないが、上書きの代わりに現在のサーフェスに対して乗算合成処理を行う。<br />
着せ替え・elementでも使用できる。<br />
名称中の「fast」は歴史的な経緯によるもので、処理速度が速いわけではない。<br />
シェルのdescript.txtに[`seriko.use_self_alpha,full`](../../../shell/descript-txt/seriko.use_self_alpha.md)を設定することを推奨する。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell/descript-txt/seriko.use_self_alpha.md](descript/shell/descript-txt/seriko.use_self_alpha.md)

- 目次: descript/shell-surfaces/surface-brace/h-drowmethod/index.md

---

## overlaymultiply

<!-- source: descript/shell-surfaces/surface-brace/h-drowmethod/overlaymultiply.md -->
**カテゴリ:** surfaceブレス \> 描画メソッド

**分類:** 設定ファイル

**対応:** SSP 2.5.91

### 書式

`overlaymultiply`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

!!! warning "非推奨"
    この項目は非推奨である。


[blend-multiply-fast](blend-multiply-fast.md)の旧称。互換性のために維持されている（廃止予定なし）。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell-surfaces/surface-brace/h-drowmethod/blend-multiply-fast.md](descript/shell-surfaces/surface-brace/h-drowmethod/blend-multiply-fast.md)

- 目次: descript/shell-surfaces/surface-brace/h-drowmethod/index.md

---

## blend-screen

<!-- source: descript/shell-surfaces/surface-brace/h-drowmethod/blend-screen.md -->
**カテゴリ:** surfaceブレス \> 描画メソッド

**分類:** 設定ファイル

**対応:** SSP 2.8.36

### 書式

`blend-screen`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

*新規レイヤ*をスクリーン合成で重ねる。<br />
Photoshopなど画像編集ソフトのスクリーン（Screen）レイヤー合成に相当する。<br />
着せ替え・elementでも使用できる。<br />
シェルのdescript.txtに[`seriko.use_self_alpha,full`](../../../shell/descript-txt/seriko.use_self_alpha.md)を設定することを推奨する。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell/descript-txt/seriko.use_self_alpha.md](descript/shell/descript-txt/seriko.use_self_alpha.md)

- 目次: descript/shell-surfaces/surface-brace/h-drowmethod/index.md

---

## blend-screen-fast

<!-- source: descript/shell-surfaces/surface-brace/h-drowmethod/blend-screen-fast.md -->
**カテゴリ:** surfaceブレス \> 描画メソッド

**分類:** 設定ファイル

**対応:** SSP 2.8.36

### 書式

`blend-screen-fast`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

*ベースレイヤ*の不透明度に応じて、*新規レイヤ*をスクリーン合成で重ねる。<br />
挙動はoverlay-fastと同様で外形は変わらないが、上書きの代わりに現在のサーフェスに対してスクリーン合成処理を行う。<br />
着せ替え・elementでも使用できる。<br />
名称中の「fast」は歴史的な経緯によるもので、処理速度が速いわけではない。<br />
シェルのdescript.txtに[`seriko.use_self_alpha,full`](../../../shell/descript-txt/seriko.use_self_alpha.md)を設定することを推奨する。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell/descript-txt/seriko.use_self_alpha.md](descript/shell/descript-txt/seriko.use_self_alpha.md)

- 目次: descript/shell-surfaces/surface-brace/h-drowmethod/index.md

---

## overlayscreen

<!-- source: descript/shell-surfaces/surface-brace/h-drowmethod/overlayscreen.md -->
**カテゴリ:** surfaceブレス \> 描画メソッド

**分類:** 設定ファイル

**対応:** SSP 2.8.35

### 書式

`overlayscreen`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

!!! warning "非推奨"
    この項目は非推奨である。


[blend-screen-fast](blend-screen-fast.md)の旧称。互換性のために維持されている（廃止予定なし）。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell-surfaces/surface-brace/h-drowmethod/blend-screen-fast.md](descript/shell-surfaces/surface-brace/h-drowmethod/blend-screen-fast.md)

- 目次: descript/shell-surfaces/surface-brace/h-drowmethod/index.md

---

## blend-overlay

<!-- source: descript/shell-surfaces/surface-brace/h-drowmethod/blend-overlay.md -->
**カテゴリ:** surfaceブレス \> 描画メソッド

**分類:** 設定ファイル

**対応:** SSP 2.8.36

### 書式

`blend-overlay`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

*新規レイヤ*をオーバーレイ合成で重ねる。<br />
Photoshopなど画像編集ソフトのオーバーレイ（Overlay）レイヤー合成に相当する。<br />
[overlay](overlay.md)メソッドとは無関係で、暗い部分は乗算、明るい部分はスクリーン合成となる。<br />
着せ替え・elementでも使用できる。<br />
シェルのdescript.txtに[`seriko.use_self_alpha,full`](../../../shell/descript-txt/seriko.use_self_alpha.md)を設定することを推奨する。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell-surfaces/surface-brace/h-drowmethod/overlay.md](descript/shell-surfaces/surface-brace/h-drowmethod/overlay.md)
- [descript/shell/descript-txt/seriko.use_self_alpha.md](descript/shell/descript-txt/seriko.use_self_alpha.md)

- 目次: descript/shell-surfaces/surface-brace/h-drowmethod/index.md

---

## blend-overlay-fast

<!-- source: descript/shell-surfaces/surface-brace/h-drowmethod/blend-overlay-fast.md -->
**カテゴリ:** surfaceブレス \> 描画メソッド

**分類:** 設定ファイル

**対応:** SSP 2.8.36

### 書式

`blend-overlay-fast`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

*ベースレイヤ*の不透明度に応じて、*新規レイヤ*をオーバーレイ合成で重ねる。<br />
挙動はoverlay-fastと同様で外形は変わらないが、上書きの代わりに現在のサーフェスに対してオーバーレイ合成処理を行う。<br />
[overlay](overlay.md)メソッドとは無関係で、暗い部分は乗算、明るい部分はスクリーン合成となる。<br />
着せ替え・elementでも使用できる。<br />
名称中の「fast」は歴史的な経緯によるもので、処理速度が速いわけではない。<br />
シェルのdescript.txtに[`seriko.use_self_alpha,full`](../../../shell/descript-txt/seriko.use_self_alpha.md)を設定することを推奨する。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell-surfaces/surface-brace/h-drowmethod/overlay.md](descript/shell-surfaces/surface-brace/h-drowmethod/overlay.md)
- [descript/shell/descript-txt/seriko.use_self_alpha.md](descript/shell/descript-txt/seriko.use_self_alpha.md)

- 目次: descript/shell-surfaces/surface-brace/h-drowmethod/index.md

---

## blend-add

<!-- source: descript/shell-surfaces/surface-brace/h-drowmethod/blend-add.md -->
**カテゴリ:** surfaceブレス \> 描画メソッド

**分類:** 設定ファイル

**対応:** SSP 2.8.36

### 書式

`blend-add`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

*新規レイヤ*を加算合成で重ねる。<br />
Photoshopなど画像編集ソフトの加算（Add）レイヤー合成に相当する。<br />
着せ替え・elementでも使用できる。<br />
シェルのdescript.txtに[`seriko.use_self_alpha,full`](../../../shell/descript-txt/seriko.use_self_alpha.md)を設定することを推奨する。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell/descript-txt/seriko.use_self_alpha.md](descript/shell/descript-txt/seriko.use_self_alpha.md)

- 目次: descript/shell-surfaces/surface-brace/h-drowmethod/index.md

---

## blend-add-fast

<!-- source: descript/shell-surfaces/surface-brace/h-drowmethod/blend-add-fast.md -->
**カテゴリ:** surfaceブレス \> 描画メソッド

**分類:** 設定ファイル

**対応:** SSP 2.8.36

### 書式

`blend-add-fast`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

*ベースレイヤ*の不透明度に応じて、*新規レイヤ*を加算合成で重ねる。<br />
挙動はoverlay-fastと同様で外形は変わらないが、上書きの代わりに現在のサーフェスに対して加算合成処理を行う。<br />
着せ替え・elementでも使用できる。<br />
名称中の「fast」は歴史的な経緯によるもので、処理速度が速いわけではない。<br />
シェルのdescript.txtに[`seriko.use_self_alpha,full`](../../../shell/descript-txt/seriko.use_self_alpha.md)を設定することを推奨する。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell/descript-txt/seriko.use_self_alpha.md](descript/shell/descript-txt/seriko.use_self_alpha.md)

- 目次: descript/shell-surfaces/surface-brace/h-drowmethod/index.md

---

## blend-add-glow

<!-- source: descript/shell-surfaces/surface-brace/h-drowmethod/blend-add-glow.md -->
**カテゴリ:** surfaceブレス \> 描画メソッド

**分類:** 設定ファイル

**対応:** SSP 2.8.46

### 書式

`blend-add-glow`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

*新規レイヤ*を加算(発光)合成で重ねる。<br />
CLIP STUDIO PAINTなど画像編集ソフトの加算(発光)（Add Glow）レイヤー合成に相当する。<br />
着せ替え・elementでも使用できる。<br />
シェルのdescript.txtに[`seriko.use_self_alpha,full`](../../../shell/descript-txt/seriko.use_self_alpha.md)を設定することを推奨する。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell/descript-txt/seriko.use_self_alpha.md](descript/shell/descript-txt/seriko.use_self_alpha.md)

- 目次: descript/shell-surfaces/surface-brace/h-drowmethod/index.md

---

## blend-add-glow-fast

<!-- source: descript/shell-surfaces/surface-brace/h-drowmethod/blend-add-glow-fast.md -->
**カテゴリ:** surfaceブレス \> 描画メソッド

**分類:** 設定ファイル

**対応:** SSP 2.8.46

### 書式

`blend-add-glow-fast`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

*ベースレイヤ*の不透明度に応じて、*新規レイヤ*を加算(発光)合成で重ねる。<br />
挙動はoverlay-fastと同様で外形は変わらないが、上書きの代わりに現在のサーフェスに対して加算(発光)合成処理を行う。<br />
着せ替え・elementでも使用できる。<br />
名称中の「fast」は歴史的な経緯によるもので、処理速度が速いわけではない。<br />
シェルのdescript.txtに[`seriko.use_self_alpha,full`](../../../shell/descript-txt/seriko.use_self_alpha.md)を設定することを推奨する。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell/descript-txt/seriko.use_self_alpha.md](descript/shell/descript-txt/seriko.use_self_alpha.md)

- 目次: descript/shell-surfaces/surface-brace/h-drowmethod/index.md

---

## blend-soft-light

<!-- source: descript/shell-surfaces/surface-brace/h-drowmethod/blend-soft-light.md -->
**カテゴリ:** surfaceブレス \> 描画メソッド

**分類:** 設定ファイル

**対応:** SSP 2.8.39

### 書式

`blend-soft-light`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

*新規レイヤ*をソフトライト合成で重ねる。<br />
Photoshopなど画像編集ソフトのソフトライト（Soft Light）レイヤー合成に相当する。<br />
着せ替え・elementでも使用できる。<br />
シェルのdescript.txtに[`seriko.use_self_alpha,full`](../../../shell/descript-txt/seriko.use_self_alpha.md)を設定することを推奨する。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell/descript-txt/seriko.use_self_alpha.md](descript/shell/descript-txt/seriko.use_self_alpha.md)

- 目次: descript/shell-surfaces/surface-brace/h-drowmethod/index.md

---

## blend-soft-light-fast

<!-- source: descript/shell-surfaces/surface-brace/h-drowmethod/blend-soft-light-fast.md -->
**カテゴリ:** surfaceブレス \> 描画メソッド

**分類:** 設定ファイル

**対応:** SSP 2.8.39

### 書式

`blend-soft-light-fast`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

*ベースレイヤ*の不透明度に応じて、*新規レイヤ*をソフトライト合成で重ねる。<br />
挙動はoverlay-fastと同様で外形は変わらないが、上書きの代わりに現在のサーフェスに対してソフトライト合成処理を行う。<br />
着せ替え・elementでも使用できる。<br />
名称中の「fast」は歴史的な経緯によるもので、処理速度が速いわけではない。<br />
シェルのdescript.txtに[`seriko.use_self_alpha,full`](../../../shell/descript-txt/seriko.use_self_alpha.md)を設定することを推奨する。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell/descript-txt/seriko.use_self_alpha.md](descript/shell/descript-txt/seriko.use_self_alpha.md)

- 目次: descript/shell-surfaces/surface-brace/h-drowmethod/index.md

---

## blend-hard-light

<!-- source: descript/shell-surfaces/surface-brace/h-drowmethod/blend-hard-light.md -->
**カテゴリ:** surfaceブレス \> 描画メソッド

**分類:** 設定ファイル

**対応:** SSP 2.8.39

### 書式

`blend-hard-light`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

*新規レイヤ*をハードライト合成で重ねる。<br />
Photoshopなど画像編集ソフトのハードライト（Hard Light）レイヤー合成に相当する。<br />
着せ替え・elementでも使用できる。<br />
シェルのdescript.txtに[`seriko.use_self_alpha,full`](../../../shell/descript-txt/seriko.use_self_alpha.md)を設定することを推奨する。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell/descript-txt/seriko.use_self_alpha.md](descript/shell/descript-txt/seriko.use_self_alpha.md)

- 目次: descript/shell-surfaces/surface-brace/h-drowmethod/index.md

---

## blend-hard-light-fast

<!-- source: descript/shell-surfaces/surface-brace/h-drowmethod/blend-hard-light-fast.md -->
**カテゴリ:** surfaceブレス \> 描画メソッド

**分類:** 設定ファイル

**対応:** SSP 2.8.39

### 書式

`blend-hard-light-fast`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

*ベースレイヤ*の不透明度に応じて、*新規レイヤ*をハードライト合成で重ねる。<br />
挙動はoverlay-fastと同様で外形は変わらないが、上書きの代わりに現在のサーフェスに対してハードライト合成処理を行う。<br />
着せ替え・elementでも使用できる。<br />
名称中の「fast」は歴史的な経緯によるもので、処理速度が速いわけではない。<br />
シェルのdescript.txtに[`seriko.use_self_alpha,full`](../../../shell/descript-txt/seriko.use_self_alpha.md)を設定することを推奨する。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell/descript-txt/seriko.use_self_alpha.md](descript/shell/descript-txt/seriko.use_self_alpha.md)

- 目次: descript/shell-surfaces/surface-brace/h-drowmethod/index.md

---

## blend-color-dodge

<!-- source: descript/shell-surfaces/surface-brace/h-drowmethod/blend-color-dodge.md -->
**カテゴリ:** surfaceブレス \> 描画メソッド

**分類:** 設定ファイル

**対応:** SSP 2.8.39

### 書式

`blend-color-dodge`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

*新規レイヤ*を覆い焼きカラー合成で重ねる。<br />
Photoshopなど画像編集ソフトの覆い焼きカラー（Color Dodge）レイヤー合成に相当する。<br />
着せ替え・elementでも使用できる。<br />
シェルのdescript.txtに[`seriko.use_self_alpha,full`](../../../shell/descript-txt/seriko.use_self_alpha.md)を設定することを推奨する。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell/descript-txt/seriko.use_self_alpha.md](descript/shell/descript-txt/seriko.use_self_alpha.md)

- 目次: descript/shell-surfaces/surface-brace/h-drowmethod/index.md

---

## blend-color-dodge-fast

<!-- source: descript/shell-surfaces/surface-brace/h-drowmethod/blend-color-dodge-fast.md -->
**カテゴリ:** surfaceブレス \> 描画メソッド

**分類:** 設定ファイル

**対応:** SSP 2.8.39

### 書式

`blend-color-dodge-fast`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

*ベースレイヤ*の不透明度に応じて、*新規レイヤ*を覆い焼きカラー合成で重ねる。<br />
挙動はoverlay-fastと同様で外形は変わらないが、上書きの代わりに現在のサーフェスに対して覆い焼きカラー合成処理を行う。<br />
着せ替え・elementでも使用できる。<br />
名称中の「fast」は歴史的な経緯によるもので、処理速度が速いわけではない。<br />
シェルのdescript.txtに[`seriko.use_self_alpha,full`](../../../shell/descript-txt/seriko.use_self_alpha.md)を設定することを推奨する。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell/descript-txt/seriko.use_self_alpha.md](descript/shell/descript-txt/seriko.use_self_alpha.md)

- 目次: descript/shell-surfaces/surface-brace/h-drowmethod/index.md

---

## blend-color-dodge-glow

<!-- source: descript/shell-surfaces/surface-brace/h-drowmethod/blend-color-dodge-glow.md -->
**カテゴリ:** surfaceブレス \> 描画メソッド

**分類:** 設定ファイル

**対応:** SSP 2.8.46

### 書式

`blend-color-dodge-glow`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

*新規レイヤ*を覆い焼きカラー(発光)合成で重ねる。<br />
CLIP STUDIO PAINTなど画像編集ソフトの覆い焼き(発光)レイヤー合成に相当する（処理内容は覆い焼きカラー(発光)に準ずる）。<br />
着せ替え・elementでも使用できる。<br />
シェルのdescript.txtに[`seriko.use_self_alpha,full`](../../../shell/descript-txt/seriko.use_self_alpha.md)を設定することを推奨する。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell/descript-txt/seriko.use_self_alpha.md](descript/shell/descript-txt/seriko.use_self_alpha.md)

- 目次: descript/shell-surfaces/surface-brace/h-drowmethod/index.md

---

## blend-color-dodge-glow-fast

<!-- source: descript/shell-surfaces/surface-brace/h-drowmethod/blend-color-dodge-glow-fast.md -->
**カテゴリ:** surfaceブレス \> 描画メソッド

**分類:** 設定ファイル

**対応:** SSP 2.8.46

### 書式

`blend-color-dodge-glow-fast`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

*ベースレイヤ*の不透明度に応じて、*新規レイヤ*を覆い焼きカラー(発光)合成で重ねる。<br />
挙動はoverlay-fastと同様で外形は変わらないが、上書きの代わりに現在のサーフェスに対して覆い焼きカラー(発光)合成処理を行う。<br />
着せ替え・elementでも使用できる。<br />
名称中の「fast」は歴史的な経緯によるもので、処理速度が速いわけではない。<br />
シェルのdescript.txtに[`seriko.use_self_alpha,full`](../../../shell/descript-txt/seriko.use_self_alpha.md)を設定することを推奨する。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell/descript-txt/seriko.use_self_alpha.md](descript/shell/descript-txt/seriko.use_self_alpha.md)

- 目次: descript/shell-surfaces/surface-brace/h-drowmethod/index.md

---

## blend-color

<!-- source: descript/shell-surfaces/surface-brace/h-drowmethod/blend-color.md -->
**カテゴリ:** surfaceブレス \> 描画メソッド

**分類:** 設定ファイル

**対応:** SSP 2.8.39

### 書式

`blend-color`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

*新規レイヤ*をカラー合成で重ねる。<br />
Photoshopなど画像編集ソフトのカラー（Color）レイヤー合成に相当する。<br />
着せ替え・elementでも使用できる。<br />
シェルのdescript.txtに[`seriko.use_self_alpha,full`](../../../shell/descript-txt/seriko.use_self_alpha.md)を設定することを推奨する。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell/descript-txt/seriko.use_self_alpha.md](descript/shell/descript-txt/seriko.use_self_alpha.md)

- 目次: descript/shell-surfaces/surface-brace/h-drowmethod/index.md

---

## blend-color-fast

<!-- source: descript/shell-surfaces/surface-brace/h-drowmethod/blend-color-fast.md -->
**カテゴリ:** surfaceブレス \> 描画メソッド

**分類:** 設定ファイル

**対応:** SSP 2.8.39

### 書式

`blend-color-fast`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

*ベースレイヤ*の不透明度に応じて、*新規レイヤ*をカラー合成で重ねる。<br />
挙動はoverlay-fastと同様で外形は変わらないが、上書きの代わりに現在のサーフェスに対してカラー合成処理を行う。<br />
着せ替え・elementでも使用できる。<br />
名称中の「fast」は歴史的な経緯によるもので、処理速度が速いわけではない。<br />
シェルのdescript.txtに[`seriko.use_self_alpha,full`](../../../shell/descript-txt/seriko.use_self_alpha.md)を設定することを推奨する。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell/descript-txt/seriko.use_self_alpha.md](descript/shell/descript-txt/seriko.use_self_alpha.md)

- 目次: descript/shell-surfaces/surface-brace/h-drowmethod/index.md

---

## blend-luminosity

<!-- source: descript/shell-surfaces/surface-brace/h-drowmethod/blend-luminosity.md -->
**カテゴリ:** surfaceブレス \> 描画メソッド

**分類:** 設定ファイル

**対応:** SSP 2.8.39

### 書式

`blend-luminosity`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

*新規レイヤ*を輝度合成で重ねる。<br />
Photoshopなど画像編集ソフトの輝度（Luminosity）レイヤー合成に相当する。<br />
着せ替え・elementでも使用できる。<br />
シェルのdescript.txtに[`seriko.use_self_alpha,full`](../../../shell/descript-txt/seriko.use_self_alpha.md)を設定することを推奨する。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell/descript-txt/seriko.use_self_alpha.md](descript/shell/descript-txt/seriko.use_self_alpha.md)

- 目次: descript/shell-surfaces/surface-brace/h-drowmethod/index.md

---

## blend-luminosity-fast

<!-- source: descript/shell-surfaces/surface-brace/h-drowmethod/blend-luminosity-fast.md -->
**カテゴリ:** surfaceブレス \> 描画メソッド

**分類:** 設定ファイル

**対応:** SSP 2.8.39

### 書式

`blend-luminosity-fast`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

*ベースレイヤ*の不透明度に応じて、*新規レイヤ*を輝度合成で重ねる。<br />
挙動はoverlay-fastと同様で外形は変わらないが、上書きの代わりに現在のサーフェスに対して輝度合成処理を行う。<br />
着せ替え・elementでも使用できる。<br />
名称中の「fast」は歴史的な経緯によるもので、処理速度が速いわけではない。<br />
シェルのdescript.txtに[`seriko.use_self_alpha,full`](../../../shell/descript-txt/seriko.use_self_alpha.md)を設定することを推奨する。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell/descript-txt/seriko.use_self_alpha.md](descript/shell/descript-txt/seriko.use_self_alpha.md)

- 目次: descript/shell-surfaces/surface-brace/h-drowmethod/index.md

---

## blend-hue

<!-- source: descript/shell-surfaces/surface-brace/h-drowmethod/blend-hue.md -->
**カテゴリ:** surfaceブレス \> 描画メソッド

**分類:** 設定ファイル

**対応:** SSP 2.8.39

### 書式

`blend-hue`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

*新規レイヤ*を色相合成で重ねる。<br />
Photoshopなど画像編集ソフトの色相（Hue）レイヤー合成に相当する。<br />
着せ替え・elementでも使用できる。<br />
シェルのdescript.txtに[`seriko.use_self_alpha,full`](../../../shell/descript-txt/seriko.use_self_alpha.md)を設定することを推奨する。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell/descript-txt/seriko.use_self_alpha.md](descript/shell/descript-txt/seriko.use_self_alpha.md)

- 目次: descript/shell-surfaces/surface-brace/h-drowmethod/index.md

---

## blend-hue-fast

<!-- source: descript/shell-surfaces/surface-brace/h-drowmethod/blend-hue-fast.md -->
**カテゴリ:** surfaceブレス \> 描画メソッド

**分類:** 設定ファイル

**対応:** SSP 2.8.39

### 書式

`blend-hue-fast`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

*ベースレイヤ*の不透明度に応じて、*新規レイヤ*を色相合成で重ねる。<br />
挙動はoverlay-fastと同様で外形は変わらないが、上書きの代わりに現在のサーフェスに対して色相合成処理を行う。<br />
着せ替え・elementでも使用できる。<br />
名称中の「fast」は歴史的な経緯によるもので、処理速度が速いわけではない。<br />
シェルのdescript.txtに[`seriko.use_self_alpha,full`](../../../shell/descript-txt/seriko.use_self_alpha.md)を設定することを推奨する。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell/descript-txt/seriko.use_self_alpha.md](descript/shell/descript-txt/seriko.use_self_alpha.md)

- 目次: descript/shell-surfaces/surface-brace/h-drowmethod/index.md

---

## blend-saturation

<!-- source: descript/shell-surfaces/surface-brace/h-drowmethod/blend-saturation.md -->
**カテゴリ:** surfaceブレス \> 描画メソッド

**分類:** 設定ファイル

**対応:** SSP 2.8.39

### 書式

`blend-saturation`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

*新規レイヤ*を彩度合成で重ねる。<br />
Photoshopなど画像編集ソフトの彩度（Saturation）レイヤー合成に相当する。<br />
着せ替え・elementでも使用できる。<br />
シェルのdescript.txtに[`seriko.use_self_alpha,full`](../../../shell/descript-txt/seriko.use_self_alpha.md)を設定することを推奨する。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell/descript-txt/seriko.use_self_alpha.md](descript/shell/descript-txt/seriko.use_self_alpha.md)

- 目次: descript/shell-surfaces/surface-brace/h-drowmethod/index.md

---

## blend-saturation-fast

<!-- source: descript/shell-surfaces/surface-brace/h-drowmethod/blend-saturation-fast.md -->
**カテゴリ:** surfaceブレス \> 描画メソッド

**分類:** 設定ファイル

**対応:** SSP 2.8.39

### 書式

`blend-saturation-fast`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

*ベースレイヤ*の不透明度に応じて、*新規レイヤ*を彩度合成で重ねる。<br />
挙動はoverlay-fastと同様で外形は変わらないが、上書きの代わりに現在のサーフェスに対して彩度合成処理を行う。<br />
着せ替え・elementでも使用できる。<br />
名称中の「fast」は歴史的な経緯によるもので、処理速度が速いわけではない。<br />
シェルのdescript.txtに[`seriko.use_self_alpha,full`](../../../shell/descript-txt/seriko.use_self_alpha.md)を設定することを推奨する。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell/descript-txt/seriko.use_self_alpha.md](descript/shell/descript-txt/seriko.use_self_alpha.md)

- 目次: descript/shell-surfaces/surface-brace/h-drowmethod/index.md

---

## blend-vivid-light

<!-- source: descript/shell-surfaces/surface-brace/h-drowmethod/blend-vivid-light.md -->
**カテゴリ:** surfaceブレス \> 描画メソッド

**分類:** 設定ファイル

**対応:** SSP 2.8.40

### 書式

`blend-vivid-light`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

*新規レイヤ*をビビッドライト合成で重ねる。<br />
Photoshopなど画像編集ソフトのビビッドライト（Vivid Light）レイヤー合成に相当する。<br />
着せ替え・elementでも使用できる。<br />
シェルのdescript.txtに[`seriko.use_self_alpha,full`](../../../shell/descript-txt/seriko.use_self_alpha.md)を設定することを推奨する。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell/descript-txt/seriko.use_self_alpha.md](descript/shell/descript-txt/seriko.use_self_alpha.md)

- 目次: descript/shell-surfaces/surface-brace/h-drowmethod/index.md

---

## blend-vivid-light-fast

<!-- source: descript/shell-surfaces/surface-brace/h-drowmethod/blend-vivid-light-fast.md -->
**カテゴリ:** surfaceブレス \> 描画メソッド

**分類:** 設定ファイル

**対応:** SSP 2.8.40

### 書式

`blend-vivid-light-fast`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

*ベースレイヤ*の不透明度に応じて、*新規レイヤ*をビビッドライト合成で重ねる。<br />
挙動はoverlay-fastと同様で外形は変わらないが、上書きの代わりに現在のサーフェスに対してビビッドライト合成処理を行う。<br />
着せ替え・elementでも使用できる。<br />
名称中の「fast」は歴史的な経緯によるもので、処理速度が速いわけではない。<br />
シェルのdescript.txtに[`seriko.use_self_alpha,full`](../../../shell/descript-txt/seriko.use_self_alpha.md)を設定することを推奨する。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell/descript-txt/seriko.use_self_alpha.md](descript/shell/descript-txt/seriko.use_self_alpha.md)

- 目次: descript/shell-surfaces/surface-brace/h-drowmethod/index.md

---

## blend-linear-light

<!-- source: descript/shell-surfaces/surface-brace/h-drowmethod/blend-linear-light.md -->
**カテゴリ:** surfaceブレス \> 描画メソッド

**分類:** 設定ファイル

**対応:** SSP 2.8.40

### 書式

`blend-linear-light`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

*新規レイヤ*をリニアライト合成で重ねる。<br />
Photoshopなど画像編集ソフトのリニアライト（Linear Light）レイヤー合成に相当する。<br />
着せ替え・elementでも使用できる。<br />
シェルのdescript.txtに[`seriko.use_self_alpha,full`](../../../shell/descript-txt/seriko.use_self_alpha.md)を設定することを推奨する。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell/descript-txt/seriko.use_self_alpha.md](descript/shell/descript-txt/seriko.use_self_alpha.md)

- 目次: descript/shell-surfaces/surface-brace/h-drowmethod/index.md

---

## blend-linear-light-fast

<!-- source: descript/shell-surfaces/surface-brace/h-drowmethod/blend-linear-light-fast.md -->
**カテゴリ:** surfaceブレス \> 描画メソッド

**分類:** 設定ファイル

**対応:** SSP 2.8.40

### 書式

`blend-linear-light-fast`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

*ベースレイヤ*の不透明度に応じて、*新規レイヤ*をリニアライト合成で重ねる。<br />
挙動はoverlay-fastと同様で外形は変わらないが、上書きの代わりに現在のサーフェスに対してリニアライト合成処理を行う。<br />
着せ替え・elementでも使用できる。<br />
名称中の「fast」は歴史的な経緯によるもので、処理速度が速いわけではない。<br />
シェルのdescript.txtに[`seriko.use_self_alpha,full`](../../../shell/descript-txt/seriko.use_self_alpha.md)を設定することを推奨する。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell/descript-txt/seriko.use_self_alpha.md](descript/shell/descript-txt/seriko.use_self_alpha.md)

- 目次: descript/shell-surfaces/surface-brace/h-drowmethod/index.md

---

## blend-pin-light

<!-- source: descript/shell-surfaces/surface-brace/h-drowmethod/blend-pin-light.md -->
**カテゴリ:** surfaceブレス \> 描画メソッド

**分類:** 設定ファイル

**対応:** SSP 2.8.40

### 書式

`blend-pin-light`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

*新規レイヤ*をピンライト合成で重ねる。<br />
Photoshopなど画像編集ソフトのピンライト（Pin Light）レイヤー合成に相当する。<br />
着せ替え・elementでも使用できる。<br />
シェルのdescript.txtに[`seriko.use_self_alpha,full`](../../../shell/descript-txt/seriko.use_self_alpha.md)を設定することを推奨する。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell/descript-txt/seriko.use_self_alpha.md](descript/shell/descript-txt/seriko.use_self_alpha.md)

- 目次: descript/shell-surfaces/surface-brace/h-drowmethod/index.md

---

## blend-pin-light-fast

<!-- source: descript/shell-surfaces/surface-brace/h-drowmethod/blend-pin-light-fast.md -->
**カテゴリ:** surfaceブレス \> 描画メソッド

**分類:** 設定ファイル

**対応:** SSP 2.8.40

### 書式

`blend-pin-light-fast`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

*ベースレイヤ*の不透明度に応じて、*新規レイヤ*をピンライト合成で重ねる。<br />
挙動はoverlay-fastと同様で外形は変わらないが、上書きの代わりに現在のサーフェスに対してピンライト合成処理を行う。<br />
着せ替え・elementでも使用できる。<br />
名称中の「fast」は歴史的な経緯によるもので、処理速度が速いわけではない。<br />
シェルのdescript.txtに[`seriko.use_self_alpha,full`](../../../shell/descript-txt/seriko.use_self_alpha.md)を設定することを推奨する。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell/descript-txt/seriko.use_self_alpha.md](descript/shell/descript-txt/seriko.use_self_alpha.md)

- 目次: descript/shell-surfaces/surface-brace/h-drowmethod/index.md

---

## blend-hard-mix

<!-- source: descript/shell-surfaces/surface-brace/h-drowmethod/blend-hard-mix.md -->
**カテゴリ:** surfaceブレス \> 描画メソッド

**分類:** 設定ファイル

**対応:** SSP 2.8.40

### 書式

`blend-hard-mix`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

*新規レイヤ*をハードミックス合成で重ねる。<br />
Photoshopなど画像編集ソフトのハードミックス（Hard Mix）レイヤー合成に相当する。<br />
着せ替え・elementでも使用できる。<br />
シェルのdescript.txtに[`seriko.use_self_alpha,full`](../../../shell/descript-txt/seriko.use_self_alpha.md)を設定することを推奨する。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell/descript-txt/seriko.use_self_alpha.md](descript/shell/descript-txt/seriko.use_self_alpha.md)

- 目次: descript/shell-surfaces/surface-brace/h-drowmethod/index.md

---

## blend-hard-mix-fast

<!-- source: descript/shell-surfaces/surface-brace/h-drowmethod/blend-hard-mix-fast.md -->
**カテゴリ:** surfaceブレス \> 描画メソッド

**分類:** 設定ファイル

**対応:** SSP 2.8.40

### 書式

`blend-hard-mix-fast`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

*ベースレイヤ*の不透明度に応じて、*新規レイヤ*をハードミックス合成で重ねる。<br />
挙動はoverlay-fastと同様で外形は変わらないが、上書きの代わりに現在のサーフェスに対してハードミックス合成処理を行う。<br />
着せ替え・elementでも使用できる。<br />
名称中の「fast」は歴史的な経緯によるもので、処理速度が速いわけではない。<br />
シェルのdescript.txtに[`seriko.use_self_alpha,full`](../../../shell/descript-txt/seriko.use_self_alpha.md)を設定することを推奨する。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell/descript-txt/seriko.use_self_alpha.md](descript/shell/descript-txt/seriko.use_self_alpha.md)

- 目次: descript/shell-surfaces/surface-brace/h-drowmethod/index.md

---

## blend-darken

<!-- source: descript/shell-surfaces/surface-brace/h-drowmethod/blend-darken.md -->
**カテゴリ:** surfaceブレス \> 描画メソッド

**分類:** 設定ファイル

**対応:** SSP 2.8.40

### 書式

`blend-darken`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

*新規レイヤ*を比較（暗）合成で重ねる。<br />
Photoshopなど画像編集ソフトの比較（暗）（Darken）レイヤー合成に相当する。<br />
着せ替え・elementでも使用できる。<br />
シェルのdescript.txtに[`seriko.use_self_alpha,full`](../../../shell/descript-txt/seriko.use_self_alpha.md)を設定することを推奨する。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell/descript-txt/seriko.use_self_alpha.md](descript/shell/descript-txt/seriko.use_self_alpha.md)

- 目次: descript/shell-surfaces/surface-brace/h-drowmethod/index.md

---

## blend-darken-fast

<!-- source: descript/shell-surfaces/surface-brace/h-drowmethod/blend-darken-fast.md -->
**カテゴリ:** surfaceブレス \> 描画メソッド

**分類:** 設定ファイル

**対応:** SSP 2.8.40

### 書式

`blend-darken-fast`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

*ベースレイヤ*の不透明度に応じて、*新規レイヤ*を比較（暗）合成で重ねる。<br />
挙動はoverlay-fastと同様で外形は変わらないが、上書きの代わりに現在のサーフェスに対して比較（暗）合成処理を行う。<br />
着せ替え・elementでも使用できる。<br />
名称中の「fast」は歴史的な経緯によるもので、処理速度が速いわけではない。<br />
シェルのdescript.txtに[`seriko.use_self_alpha,full`](../../../shell/descript-txt/seriko.use_self_alpha.md)を設定することを推奨する。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell/descript-txt/seriko.use_self_alpha.md](descript/shell/descript-txt/seriko.use_self_alpha.md)

- 目次: descript/shell-surfaces/surface-brace/h-drowmethod/index.md

---

## blend-lighten

<!-- source: descript/shell-surfaces/surface-brace/h-drowmethod/blend-lighten.md -->
**カテゴリ:** surfaceブレス \> 描画メソッド

**分類:** 設定ファイル

**対応:** SSP 2.8.40

### 書式

`blend-lighten`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

*新規レイヤ*を比較（明）合成で重ねる。<br />
Photoshopなど画像編集ソフトの比較（明）（Lighten）レイヤー合成に相当する。<br />
着せ替え・elementでも使用できる。<br />
シェルのdescript.txtに[`seriko.use_self_alpha,full`](../../../shell/descript-txt/seriko.use_self_alpha.md)を設定することを推奨する。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell/descript-txt/seriko.use_self_alpha.md](descript/shell/descript-txt/seriko.use_self_alpha.md)

- 目次: descript/shell-surfaces/surface-brace/h-drowmethod/index.md

---

## blend-lighten-fast

<!-- source: descript/shell-surfaces/surface-brace/h-drowmethod/blend-lighten-fast.md -->
**カテゴリ:** surfaceブレス \> 描画メソッド

**分類:** 設定ファイル

**対応:** SSP 2.8.40

### 書式

`blend-lighten-fast`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

*ベースレイヤ*の不透明度に応じて、*新規レイヤ*を比較（明）合成で重ねる。<br />
挙動はoverlay-fastと同様で外形は変わらないが、上書きの代わりに現在のサーフェスに対して比較（明）合成処理を行う。<br />
着せ替え・elementでも使用できる。<br />
名称中の「fast」は歴史的な経緯によるもので、処理速度が速いわけではない。<br />
シェルのdescript.txtに[`seriko.use_self_alpha,full`](../../../shell/descript-txt/seriko.use_self_alpha.md)を設定することを推奨する。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell/descript-txt/seriko.use_self_alpha.md](descript/shell/descript-txt/seriko.use_self_alpha.md)

- 目次: descript/shell-surfaces/surface-brace/h-drowmethod/index.md

---

## blend-darker-color

<!-- source: descript/shell-surfaces/surface-brace/h-drowmethod/blend-darker-color.md -->
**カテゴリ:** surfaceブレス \> 描画メソッド

**分類:** 設定ファイル

**対応:** SSP 2.8.40

### 書式

`blend-darker-color`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

*新規レイヤ*をカラーが暗い方合成で重ねる。<br />
Photoshopなど画像編集ソフトのカラーが暗い方（Darker Color）レイヤー合成に相当する。<br />
着せ替え・elementでも使用できる。<br />
シェルのdescript.txtに[`seriko.use_self_alpha,full`](../../../shell/descript-txt/seriko.use_self_alpha.md)を設定することを推奨する。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell/descript-txt/seriko.use_self_alpha.md](descript/shell/descript-txt/seriko.use_self_alpha.md)

- 目次: descript/shell-surfaces/surface-brace/h-drowmethod/index.md

---

## blend-darker-color-fast

<!-- source: descript/shell-surfaces/surface-brace/h-drowmethod/blend-darker-color-fast.md -->
**カテゴリ:** surfaceブレス \> 描画メソッド

**分類:** 設定ファイル

**対応:** SSP 2.8.40

### 書式

`blend-darker-color-fast`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

*ベースレイヤ*の不透明度に応じて、*新規レイヤ*をカラーが暗い方合成で重ねる。<br />
挙動はoverlay-fastと同様で外形は変わらないが、上書きの代わりに現在のサーフェスに対してカラーが暗い方合成処理を行う。<br />
着せ替え・elementでも使用できる。<br />
名称中の「fast」は歴史的な経緯によるもので、処理速度が速いわけではない。<br />
シェルのdescript.txtに[`seriko.use_self_alpha,full`](../../../shell/descript-txt/seriko.use_self_alpha.md)を設定することを推奨する。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell/descript-txt/seriko.use_self_alpha.md](descript/shell/descript-txt/seriko.use_self_alpha.md)

- 目次: descript/shell-surfaces/surface-brace/h-drowmethod/index.md

---

## blend-lighter-color

<!-- source: descript/shell-surfaces/surface-brace/h-drowmethod/blend-lighter-color.md -->
**カテゴリ:** surfaceブレス \> 描画メソッド

**分類:** 設定ファイル

**対応:** SSP 2.8.40

### 書式

`blend-lighter-color`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

*新規レイヤ*をカラーが明るい方合成で重ねる。<br />
Photoshopなど画像編集ソフトのカラーが明るい方（Lighter Color）レイヤー合成に相当する。<br />
着せ替え・elementでも使用できる。<br />
シェルのdescript.txtに[`seriko.use_self_alpha,full`](../../../shell/descript-txt/seriko.use_self_alpha.md)を設定することを推奨する。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell/descript-txt/seriko.use_self_alpha.md](descript/shell/descript-txt/seriko.use_self_alpha.md)

- 目次: descript/shell-surfaces/surface-brace/h-drowmethod/index.md

---

## blend-lighter-color-fast

<!-- source: descript/shell-surfaces/surface-brace/h-drowmethod/blend-lighter-color-fast.md -->
**カテゴリ:** surfaceブレス \> 描画メソッド

**分類:** 設定ファイル

**対応:** SSP 2.8.40

### 書式

`blend-lighter-color-fast`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

*ベースレイヤ*の不透明度に応じて、*新規レイヤ*をカラーが明るい方合成で重ねる。<br />
挙動はoverlay-fastと同様で外形は変わらないが、上書きの代わりに現在のサーフェスに対してカラーが明るい方合成処理を行う。<br />
着せ替え・elementでも使用できる。<br />
名称中の「fast」は歴史的な経緯によるもので、処理速度が速いわけではない。<br />
シェルのdescript.txtに[`seriko.use_self_alpha,full`](../../../shell/descript-txt/seriko.use_self_alpha.md)を設定することを推奨する。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell/descript-txt/seriko.use_self_alpha.md](descript/shell/descript-txt/seriko.use_self_alpha.md)

- 目次: descript/shell-surfaces/surface-brace/h-drowmethod/index.md

---

## blend-color-burn

<!-- source: descript/shell-surfaces/surface-brace/h-drowmethod/blend-color-burn.md -->
**カテゴリ:** surfaceブレス \> 描画メソッド

**分類:** 設定ファイル

**対応:** SSP 2.8.40

### 書式

`blend-color-burn`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

*新規レイヤ*を焼き込みカラー合成で重ねる。<br />
Photoshopなど画像編集ソフトの焼き込みカラー（Color Burn）レイヤー合成に相当する。<br />
着せ替え・elementでも使用できる。<br />
シェルのdescript.txtに[`seriko.use_self_alpha,full`](../../../shell/descript-txt/seriko.use_self_alpha.md)を設定することを推奨する。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell/descript-txt/seriko.use_self_alpha.md](descript/shell/descript-txt/seriko.use_self_alpha.md)

- 目次: descript/shell-surfaces/surface-brace/h-drowmethod/index.md

---

## blend-color-burn-fast

<!-- source: descript/shell-surfaces/surface-brace/h-drowmethod/blend-color-burn-fast.md -->
**カテゴリ:** surfaceブレス \> 描画メソッド

**分類:** 設定ファイル

**対応:** SSP 2.8.40

### 書式

`blend-color-burn-fast`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

*ベースレイヤ*の不透明度に応じて、*新規レイヤ*を焼き込みカラー合成で重ねる。<br />
挙動はoverlay-fastと同様で外形は変わらないが、上書きの代わりに現在のサーフェスに対して焼き込みカラー合成処理を行う。<br />
着せ替え・elementでも使用できる。<br />
名称中の「fast」は歴史的な経緯によるもので、処理速度が速いわけではない。<br />
シェルのdescript.txtに[`seriko.use_self_alpha,full`](../../../shell/descript-txt/seriko.use_self_alpha.md)を設定することを推奨する。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell/descript-txt/seriko.use_self_alpha.md](descript/shell/descript-txt/seriko.use_self_alpha.md)

- 目次: descript/shell-surfaces/surface-brace/h-drowmethod/index.md

---

## blend-linear-burn

<!-- source: descript/shell-surfaces/surface-brace/h-drowmethod/blend-linear-burn.md -->
**カテゴリ:** surfaceブレス \> 描画メソッド

**分類:** 設定ファイル

**対応:** SSP 2.8.40

### 書式

`blend-linear-burn`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

*新規レイヤ*を焼き込みリニア合成で重ねる。<br />
Photoshopなど画像編集ソフトの焼き込みリニア（Linear Burn）レイヤー合成に相当する。<br />
着せ替え・elementでも使用できる。<br />
シェルのdescript.txtに[`seriko.use_self_alpha,full`](../../../shell/descript-txt/seriko.use_self_alpha.md)を設定することを推奨する。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell/descript-txt/seriko.use_self_alpha.md](descript/shell/descript-txt/seriko.use_self_alpha.md)

- 目次: descript/shell-surfaces/surface-brace/h-drowmethod/index.md

---

## blend-linear-burn-fast

<!-- source: descript/shell-surfaces/surface-brace/h-drowmethod/blend-linear-burn-fast.md -->
**カテゴリ:** surfaceブレス \> 描画メソッド

**分類:** 設定ファイル

**対応:** SSP 2.8.40

### 書式

`blend-linear-burn-fast`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

*ベースレイヤ*の不透明度に応じて、*新規レイヤ*を焼き込みリニア合成で重ねる。<br />
挙動はoverlay-fastと同様で外形は変わらないが、上書きの代わりに現在のサーフェスに対して焼き込みリニア合成処理を行う。<br />
着せ替え・elementでも使用できる。<br />
名称中の「fast」は歴史的な経緯によるもので、処理速度が速いわけではない。<br />
シェルのdescript.txtに[`seriko.use_self_alpha,full`](../../../shell/descript-txt/seriko.use_self_alpha.md)を設定することを推奨する。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell/descript-txt/seriko.use_self_alpha.md](descript/shell/descript-txt/seriko.use_self_alpha.md)

- 目次: descript/shell-surfaces/surface-brace/h-drowmethod/index.md

---

## blend-difference

<!-- source: descript/shell-surfaces/surface-brace/h-drowmethod/blend-difference.md -->
**カテゴリ:** surfaceブレス \> 描画メソッド

**分類:** 設定ファイル

**対応:** SSP 2.8.40

### 書式

`blend-difference`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

*新規レイヤ*を差の絶対値合成で重ねる。<br />
Photoshopなど画像編集ソフトの差の絶対値（Difference）レイヤー合成に相当する。<br />
着せ替え・elementでも使用できる。<br />
シェルのdescript.txtに[`seriko.use_self_alpha,full`](../../../shell/descript-txt/seriko.use_self_alpha.md)を設定することを推奨する。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell/descript-txt/seriko.use_self_alpha.md](descript/shell/descript-txt/seriko.use_self_alpha.md)

- 目次: descript/shell-surfaces/surface-brace/h-drowmethod/index.md

---

## blend-difference-fast

<!-- source: descript/shell-surfaces/surface-brace/h-drowmethod/blend-difference-fast.md -->
**カテゴリ:** surfaceブレス \> 描画メソッド

**分類:** 設定ファイル

**対応:** SSP 2.8.40

### 書式

`blend-difference-fast`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

*ベースレイヤ*の不透明度に応じて、*新規レイヤ*を差の絶対値合成で重ねる。<br />
挙動はoverlay-fastと同様で外形は変わらないが、上書きの代わりに現在のサーフェスに対して差の絶対値合成処理を行う。<br />
着せ替え・elementでも使用できる。<br />
名称中の「fast」は歴史的な経緯によるもので、処理速度が速いわけではない。<br />
シェルのdescript.txtに[`seriko.use_self_alpha,full`](../../../shell/descript-txt/seriko.use_self_alpha.md)を設定することを推奨する。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell/descript-txt/seriko.use_self_alpha.md](descript/shell/descript-txt/seriko.use_self_alpha.md)

- 目次: descript/shell-surfaces/surface-brace/h-drowmethod/index.md

---

## blend-exclusion

<!-- source: descript/shell-surfaces/surface-brace/h-drowmethod/blend-exclusion.md -->
**カテゴリ:** surfaceブレス \> 描画メソッド

**分類:** 設定ファイル

**対応:** SSP 2.8.40

### 書式

`blend-exclusion`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

*新規レイヤ*を除外合成で重ねる。<br />
Photoshopなど画像編集ソフトの除外（Exclusion）レイヤー合成に相当する。<br />
着せ替え・elementでも使用できる。<br />
シェルのdescript.txtに[`seriko.use_self_alpha,full`](../../../shell/descript-txt/seriko.use_self_alpha.md)を設定することを推奨する。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell/descript-txt/seriko.use_self_alpha.md](descript/shell/descript-txt/seriko.use_self_alpha.md)

- 目次: descript/shell-surfaces/surface-brace/h-drowmethod/index.md

---

## blend-exclusion-fast

<!-- source: descript/shell-surfaces/surface-brace/h-drowmethod/blend-exclusion-fast.md -->
**カテゴリ:** surfaceブレス \> 描画メソッド

**分類:** 設定ファイル

**対応:** SSP 2.8.40

### 書式

`blend-exclusion-fast`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

*ベースレイヤ*の不透明度に応じて、*新規レイヤ*を除外合成で重ねる。<br />
挙動はoverlay-fastと同様で外形は変わらないが、上書きの代わりに現在のサーフェスに対して除外合成処理を行う。<br />
着せ替え・elementでも使用できる。<br />
名称中の「fast」は歴史的な経緯によるもので、処理速度が速いわけではない。<br />
シェルのdescript.txtに[`seriko.use_self_alpha,full`](../../../shell/descript-txt/seriko.use_self_alpha.md)を設定することを推奨する。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell/descript-txt/seriko.use_self_alpha.md](descript/shell/descript-txt/seriko.use_self_alpha.md)

- 目次: descript/shell-surfaces/surface-brace/h-drowmethod/index.md

---

## blend-subtract

<!-- source: descript/shell-surfaces/surface-brace/h-drowmethod/blend-subtract.md -->
**カテゴリ:** surfaceブレス \> 描画メソッド

**分類:** 設定ファイル

**対応:** SSP 2.8.40

### 書式

`blend-subtract`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

*新規レイヤ*を減算合成で重ねる。<br />
Photoshopなど画像編集ソフトの減算（Subtract）レイヤー合成に相当する。<br />
着せ替え・elementでも使用できる。<br />
シェルのdescript.txtに[`seriko.use_self_alpha,full`](../../../shell/descript-txt/seriko.use_self_alpha.md)を設定することを推奨する。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell/descript-txt/seriko.use_self_alpha.md](descript/shell/descript-txt/seriko.use_self_alpha.md)

- 目次: descript/shell-surfaces/surface-brace/h-drowmethod/index.md

---

## blend-subtract-fast

<!-- source: descript/shell-surfaces/surface-brace/h-drowmethod/blend-subtract-fast.md -->
**カテゴリ:** surfaceブレス \> 描画メソッド

**分類:** 設定ファイル

**対応:** SSP 2.8.40

### 書式

`blend-subtract-fast`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

*ベースレイヤ*の不透明度に応じて、*新規レイヤ*を減算合成で重ねる。<br />
挙動はoverlay-fastと同様で外形は変わらないが、上書きの代わりに現在のサーフェスに対して減算合成処理を行う。<br />
着せ替え・elementでも使用できる。<br />
名称中の「fast」は歴史的な経緯によるもので、処理速度が速いわけではない。<br />
シェルのdescript.txtに[`seriko.use_self_alpha,full`](../../../shell/descript-txt/seriko.use_self_alpha.md)を設定することを推奨する。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell/descript-txt/seriko.use_self_alpha.md](descript/shell/descript-txt/seriko.use_self_alpha.md)

- 目次: descript/shell-surfaces/surface-brace/h-drowmethod/index.md

---

## blend-divide

<!-- source: descript/shell-surfaces/surface-brace/h-drowmethod/blend-divide.md -->
**カテゴリ:** surfaceブレス \> 描画メソッド

**分類:** 設定ファイル

**対応:** SSP 2.8.40

### 書式

`blend-divide`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

*新規レイヤ*を除算合成で重ねる。<br />
Photoshopなど画像編集ソフトの除算（Divide）レイヤー合成に相当する。<br />
着せ替え・elementでも使用できる。<br />
シェルのdescript.txtに[`seriko.use_self_alpha,full`](../../../shell/descript-txt/seriko.use_self_alpha.md)を設定することを推奨する。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell/descript-txt/seriko.use_self_alpha.md](descript/shell/descript-txt/seriko.use_self_alpha.md)

- 目次: descript/shell-surfaces/surface-brace/h-drowmethod/index.md

---

## blend-divide-fast

<!-- source: descript/shell-surfaces/surface-brace/h-drowmethod/blend-divide-fast.md -->
**カテゴリ:** surfaceブレス \> 描画メソッド

**分類:** 設定ファイル

**対応:** SSP 2.8.40

### 書式

`blend-divide-fast`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

*ベースレイヤ*の不透明度に応じて、*新規レイヤ*を除算合成で重ねる。<br />
挙動はoverlay-fastと同様で外形は変わらないが、上書きの代わりに現在のサーフェスに対して除算合成処理を行う。<br />
着せ替え・elementでも使用できる。<br />
名称中の「fast」は歴史的な経緯によるもので、処理速度が速いわけではない。<br />
シェルのdescript.txtに[`seriko.use_self_alpha,full`](../../../shell/descript-txt/seriko.use_self_alpha.md)を設定することを推奨する。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell/descript-txt/seriko.use_self_alpha.md](descript/shell/descript-txt/seriko.use_self_alpha.md)

- 目次: descript/shell-surfaces/surface-brace/h-drowmethod/index.md

---

## blend-dither

<!-- source: descript/shell-surfaces/surface-brace/h-drowmethod/blend-dither.md -->
**カテゴリ:** surfaceブレス \> 描画メソッド

**分類:** 設定ファイル

**対応:** SSP 2.8.44

### 書式

`blend-dither`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

*新規レイヤ*をディザ合成で重ねる。<br />
着せ替え・elementでも使用できる。<br />
シェルのdescript.txtに[`seriko.use_self_alpha,full`](../../../shell/descript-txt/seriko.use_self_alpha.md)を設定することを推奨する。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell/descript-txt/seriko.use_self_alpha.md](descript/shell/descript-txt/seriko.use_self_alpha.md)

- 目次: descript/shell-surfaces/surface-brace/h-drowmethod/index.md

---

## auto

<!-- source: descript/shell-surfaces/surface-brace/h-drowmethod/auto.md -->
**カテゴリ:** surfaceブレス \> 描画メソッド

**分類:** 設定ファイル

**対応:** SSP 2.8.41

### 書式

`auto`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

sourceオプションのあるelement定義で使用した場合のみ、レイヤー情報から描画メソッドを自動推定する。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell-surfaces/surface-brace/h-drowmethod/index.md

---

## replace

<!-- source: descript/shell-surfaces/surface-brace/h-drowmethod/replace.md -->
**カテゴリ:** surfaceブレス \> 描画メソッド

**分類:** 設定ファイル

**対応:** SSP

### 書式

`replace`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

*ベースレイヤ*の一部を*新規レイヤ*で置き換える。<br />
透過色部分や、透明度情報があり半透明になっている部分についても、*ベースレイヤ*の情報を残さずに上書きする。<br />
なお*新規レイヤ*の範囲外は、あくまで空の領域であって透明度１００％の領域としては扱われない。この領域では何も合成が行われず、*ベースレイヤ*の描画が単にそのまま残る。<br />
着せ替え・elementでも使用できる。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell-surfaces/surface-brace/h-drowmethod/index.md

---

## interpolate

<!-- source: descript/shell-surfaces/surface-brace/h-drowmethod/interpolate.md -->
**カテゴリ:** surfaceブレス \> 描画メソッド

**分類:** 設定ファイル

**対応:** SSP

### 書式

`interpolate`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

*ベースレイヤ*の透明度に応じて*新規レイヤ*を重ねる。<br />
*ベースレイヤ*の半透明部分では、透明度が高い部分ほど濃く*新規レイヤ*を合成し、全透明であれば完全に合成し、不透明であれば一切合成しない。<br />
[overlayfast](overlayfast.md)メソッドの対になるメソッド。<br />
着せ替え・elementでも使用できる。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell-surfaces/surface-brace/h-drowmethod/overlayfast.md](descript/shell-surfaces/surface-brace/h-drowmethod/overlayfast.md)

- 目次: descript/shell-surfaces/surface-brace/h-drowmethod/index.md

---

## asis

<!-- source: descript/shell-surfaces/surface-brace/h-drowmethod/asis.md -->
**カテゴリ:** surfaceブレス \> 描画メソッド

**分類:** 設定ファイル

**対応:** SSP

### 書式

`asis`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

[overlay](overlay.md)に近いが、*新規レイヤ*の透過（透過色および、pna・または[seriko.use_self_alpha](../../../shell/descript-txt/seriko.use_self_alpha.md)が設定されている場合は画像自体のアルファチャンネル）を無視して重ねる。<br />
着せ替え・elementでも使用できる。<br />
なおelement合成されたサーフェスを他のサーフェスのアニメーションパーツとしてasisメソッドで合成した場合の表示は未定義であるが、Windows上では普通、透過領域は画像本来の透過色に関係なく黒（#000000）で表示されるだろう。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell-surfaces/surface-brace/h-drowmethod/overlay.md](descript/shell-surfaces/surface-brace/h-drowmethod/overlay.md)
- [descript/shell/descript-txt/seriko.use_self_alpha.md](descript/shell/descript-txt/seriko.use_self_alpha.md)

- 目次: descript/shell-surfaces/surface-brace/h-drowmethod/index.md

---

## move

<!-- source: descript/shell-surfaces/surface-brace/h-drowmethod/move.md -->
**カテゴリ:** surfaceブレス \> 描画メソッド

**分類:** 設定ファイル

**対応:** Materia / SSP / CROW

### 書式

`move`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

*ベースレイヤ*の表示位置を、元の表示位置から指定座標分ずらす。<br />
moveによる表示位置の変更は瞬間的なもので、連続的な移動ではない。<br />
x軸方向は右側が正、y軸方向は下側が正である。<br />
この描画メソッドが指定されたpattern定義では、サーフェスIDは無視される。<br />
着せ替え・elementでは使用不可。<br />
注意：ユーザー設定でmove動作を切ることが可能

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell-surfaces/surface-brace/h-drowmethod/index.md

---

## scaling

<!-- source: descript/shell-surfaces/surface-brace/h-drowmethod/scaling.md -->
**カテゴリ:** surfaceブレス \> 描画メソッド

**分類:** 設定ファイル

**対応:** SSP 2.7.28

### 書式

`scaling`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

キャラクターウインドウを指定した倍率で拡大・縮小表示する。<br />
この描画メソッドのみ、X・Y座標に小数点以下の指定が可能(例：92.5)。<br />
拡大率は以下の通りの計算で求められた値となる。<br />
ユーザー拡大率指定 x `\![scaling]`タグ指定 x 実行中のscalingアニメーション指定1 x 実行中のscalingアニメーション指定2 ...<br />
注意1：ウインドウの拡大縮小表示はコストがかなり大きいので濫用しないこと。<br />
注意2：よほど特殊な事情がない限りアニメーションの最後で100％に戻さないとバグの原因になる。<br />
注意3：moveを切る機能を有効にしている場合、scalingも動かなくなる。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell-surfaces/surface-brace/h-drowmethod/index.md

---

## bind

<!-- source: descript/shell-surfaces/surface-brace/h-drowmethod/bind.md -->
**カテゴリ:** surfaceブレス \> 描画メソッド

**分類:** 設定ファイル

**対応:** Materia / SSP

### 書式

`bind`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

*新規レイヤ*を着せ替えパーツとする。<br />
着せ替えパーツとして単純に一つのサーフェスを重ねることしか出来なかった頃の唯一のメソッドで、現在はaddが互換。<br />
処理の内容は[overlay](overlay.md)と同義。<br />
着せ替えでないアニメーション・elementでの使用は未定義。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell-surfaces/surface-brace/h-drowmethod/overlay.md](descript/shell-surfaces/surface-brace/h-drowmethod/overlay.md)

- 目次: descript/shell-surfaces/surface-brace/h-drowmethod/index.md

---

## add

<!-- source: descript/shell-surfaces/surface-brace/h-drowmethod/add.md -->
**カテゴリ:** surfaceブレス \> 描画メソッド

**分類:** 設定ファイル

**対応:** Materia / SSP

### 書式

`add`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

*ベースレイヤ*に*新規レイヤ*を着せ替えパーツとして重ねる。<br />
処理の内容は[overlay](overlay.md)と同義。<br />
着せ替えでないアニメーション・elementでの使用は未定義。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell-surfaces/surface-brace/h-drowmethod/overlay.md](descript/shell-surfaces/surface-brace/h-drowmethod/overlay.md)

- 目次: descript/shell-surfaces/surface-brace/h-drowmethod/index.md

---

## reduce

<!-- source: descript/shell-surfaces/surface-brace/h-drowmethod/reduce.md -->
**カテゴリ:** surfaceブレス \> 描画メソッド

**分類:** 設定ファイル

**対応:** Materia / SSP

### 書式

`reduce`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

*ベースレイヤ*と*新規レイヤ*の透過の合成。新規レイヤの透明度情報でベースレイヤを「切り抜く」イメージ。<br />
*ベースレイヤ*と*新規レイヤ*の*不透明度*が乗算される（有効な透過色は完全に透明な領域として扱われる）。<br />
例えば*ベースレイヤ*が不透明度40%・*新規レイヤ*が不透明度60%の領域は、合成後は不透明度24%＝透明度76%の領域となる。<br />
透明度以外の情報（RGB値）は単に無視される。<br />
なお*新規レイヤ*の範囲外は透明相当として扱われる。<br />
着せ替え用に用意されたメソッドだが、着せ替えでないアニメーション・elementでも使用可能。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell-surfaces/surface-brace/h-drowmethod/index.md

---

## import,ファイル名,ウエイトmsec,X,Y

<!-- source: descript/shell-surfaces/surface-brace/h-drowmethod/import.md -->
**カテゴリ:** surfaceブレス \> 描画メソッド

**分類:** 設定ファイル

**対応:** SSP

### 書式

`import,ファイル名,ウエイトmsec,X,Y`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

指定したAPNG/GIFアニメ/WebPアニメを、冒頭待機時間=ウエイトmsec、表示位置=(X,Y)で再生できるようインポートする。<br />
インポートしたアニメーションはoverlayメソッドで合成される。<br />
このアニメーションは既存のアニメーション定義と並列で動作し共存可能である。<br />
なお、フレームと待機時間のみインポートされ、元のファイルで定義されている「繰り返し回数」は無視される。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell-surfaces/surface-brace/h-drowmethod/index.md

---

## insert,ID

<!-- source: descript/shell-surfaces/surface-brace/h-drowmethod/insert.md -->
**カテゴリ:** surfaceブレス \> 描画メソッド

**分類:** 設定ファイル

**対応:** Materia / SSP

### 書式

`insert,ID`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

指定したID（animation\*の\*の番号）の着せ替えグループ（intervalがbindのアニメーション）をその位置に挿入する。<br />
着せ替え用に用意されたメソッドで、着せ替えでないアニメーション・elementでの使用は未定義。<br />
例えばある着せ替えAが、他の着せ替えBよりも部分的に前・部分的に後ろといった位置関係の構造を持つ場合に、着せ替えAの後ろになる部分のコマと前になる部分のコマとの間に着せ替えBをinsertで挿入する事によって、自然な前後関係の表示が実現される。この時、着せ替えBの表示・非表示の状態に関わらず表示の完全性が維持される。<br />
insert先でのinsert（入れ子）も可能。<br />
ただし、あくまでも*着せ替えAとBの表示順を予約するだけ*で、強制的に着せ替えBを表示するものではない。<br />
実際に着せ替えBを表示するか否かは、着せ替えBの有効/無効状態に依存する。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell-surfaces/surface-brace/h-drowmethod/index.md

---

## start,ID

<!-- source: descript/shell-surfaces/surface-brace/h-drowmethod/start.md -->
**カテゴリ:** surfaceブレス \> 描画メソッド

**分類:** 設定ファイル

**対応:** Materia / SSP

### 書式

`start,ID`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

指定したID（animation\*の\*の番号）のアニメーションを再生させる。<br />
この描画メソッドが指定されたpattern定義では、サーフェスID、ウェイト、XY座標は無視される。<br />
着せ替え・elementでの使用不可。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell-surfaces/surface-brace/h-drowmethod/index.md

---

## stop,ID

<!-- source: descript/shell-surfaces/surface-brace/h-drowmethod/stop.md -->
**カテゴリ:** surfaceブレス \> 描画メソッド

**分類:** 設定ファイル

**対応:** SSP

### 書式

`stop,ID`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

指定したID（animation\*の\*の数字）のアニメーションを停止させる。<br />
この描画メソッドが指定されたpattern定義では、サーフェスID、ウェイト、XY座標は無視される。<br />
着せ替え・elementでの使用不可。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell-surfaces/surface-brace/h-drowmethod/index.md

---

## alternativestart,(ID1,ID2...)

<!-- source: descript/shell-surfaces/surface-brace/h-drowmethod/alternativestart.md -->
**カテゴリ:** surfaceブレス \> 描画メソッド

**分類:** 設定ファイル

**対応:** Materia / SSP

### 書式

`alternativestart,(ID1,ID2...)`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

指定した複数のID（animation\*の\*の数字）の内どれかのアニメーションを再生させる。<br />
この描画メソッドが指定されたpattern定義では、サーフェスID、ウェイト、XY座標は無視される。<br />
SSPの場合括弧が\[\]、区切りが「,」でなく「.」でも読み込まれる。<br />
着せ替え・elementでの使用不可。<br />
[旧定義](../caption_seriko-redefine.md)：alternativestart,\[ID1,ID2...\]

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell-surfaces/surface-brace/caption_seriko-redefine.md](descript/shell-surfaces/surface-brace/caption_seriko-redefine.md)

- 目次: descript/shell-surfaces/surface-brace/h-drowmethod/index.md

---

## alternativestop,(ID1,ID2...)

<!-- source: descript/shell-surfaces/surface-brace/h-drowmethod/alternativestop.md -->
**カテゴリ:** surfaceブレス \> 描画メソッド

**分類:** 設定ファイル

**対応:** SSP

### 書式

`alternativestop,(ID1,ID2...)`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

指定した複数のID（animation\*の\*の数字）の内どれかのアニメーションを停止させる。<br />
この描画メソッドが指定されたpattern定義では、サーフェスID、ウェイト、XY座標は無視される。<br />
SSPの場合括弧が\[\]、区切りが「,」でなく「.」でも読み込まれる。<br />
着せ替え・elementでの使用不可。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell-surfaces/surface-brace/h-drowmethod/index.md

---

## parallelstart,(ID1,ID2...)

<!-- source: descript/shell-surfaces/surface-brace/h-drowmethod/parallelstart.md -->
**カテゴリ:** surfaceブレス \> 描画メソッド

**分類:** 設定ファイル

**対応:** SSP

### 書式

`parallelstart,(ID1,ID2...)`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

指定した複数のID（animation\*の\*の数字）のすべてのアニメーションを再生させる。<br />
この描画メソッドが指定されたpattern定義では、サーフェスID、ウェイト、XY座標は無視される。<br />
SSPの場合括弧が\[\]、区切りが「,」でなく「.」でも読み込まれる。<br />
着せ替え・elementでの使用不可。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell-surfaces/surface-brace/h-drowmethod/index.md

---

## parallelstop,(ID1,ID2...)

<!-- source: descript/shell-surfaces/surface-brace/h-drowmethod/parallelstop.md -->
**カテゴリ:** surfaceブレス \> 描画メソッド

**分類:** 設定ファイル

**対応:** SSP

### 書式

`parallelstop,(ID1,ID2...)`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

指定した複数のID（animation\*の\*の数字）のすべてのアニメーションを停止させる。<br />
この描画メソッドが指定されたpattern定義では、サーフェスID、ウェイト、XY座標は無視される。<br />
SSPの場合括弧が\[\]、区切りが「,」でなく「.」でも読み込まれる。<br />
着せ替え・elementでの使用不可。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell-surfaces/surface-brace/h-drowmethod/index.md

---

## surface.aliasブレス記述例

<!-- source: descript/shell-surfaces/surface-alias-brace/introduction_surface.aliasbrace.md -->
**分類:** 設定ファイル

### 書式

`surface.aliasブレス記述例`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

```
sakura.surface.alias
{
素,[0]
照れ,[1,101,201]
驚き,[2]
}
```

相方側の設定はkero.surface.alias、char\*.surface.alias（char\*はSSPのみ）と書き変える。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell-surfaces/surface-alias-brace/index.md

---

## alias.txt

<!-- source: descript/shell-surfaces/surface-alias-brace/caption_aliastxt.md -->
**分類:** 設定ファイル

### 書式

`alias.txt`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

aliasブレスは、MATERIA period453まではsurfaces.txtでなくalias.txtという専用のファイルに記述される仕様であった。

現在では記述はsurfaces.txtに統合されているが、CROW・SSP共に互換性が保たれているため、別途alias.txtを用意する事も可能である。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell-surfaces/surface-alias-brace/index.md

---

## \*,\[\*\]

<!-- source: descript/shell-surfaces/surface-alias-brace/star.md -->
**カテゴリ:** surface.aliasブレス

**分類:** 設定ファイル

**既定値:** 挙動なし

**対応:** Materia / SSP / CROW

### 書式

`\*,\[\*\]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `\*\`

各要素の意味は「説明」を参照してください。

### 説明

サーフェスIDに対して任意のエイリアスIDを設定する。<br />
例えば驚き,\[2\]とすれば、`\s[驚き]`で`\s[2]`と同じ意味となる。<br />
また、1,\[1,11,21\]などとカンマ区切りで複数のサーフェスを指定することもでき、<br />
この場合`\s[1]`で1,11,21からランダムで選ばれる。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell-surfaces/surface-alias-brace/index.md

---

## cursorブレス記述例

<!-- source: descript/shell-surfaces/cursor-brace/introduction_cursorbrace.md -->
**分類:** 設定ファイル

### 書式

`cursorブレス記述例`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

```
sakura.cursor
{
mouseup0,Head,system:hand
mousedown0,Head,system:finger

mouseup1,Bust,system:hand
mousedown1,Bust,system:grip
}
```

相方側の設定はkero.cursor、char\*.cursor

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell-surfaces/cursor-brace/index.md

---

## mouseup\*,当たり判定ID,ファイル名

<!-- source: descript/shell-surfaces/cursor-brace/mouseup-star.md -->
**カテゴリ:** cursorブレス

**分類:** 設定ファイル

**既定値:** system:finger（当たり判定名がbustの場合のみsystem:hand）

**対応:** SSP

### 書式

`mouseup\*,当たり判定ID,ファイル名`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

当たり判定の上に乗った時表示するカーソルファイルを設定。<br />
\*部分は同じスコープのmouseup定義で重複しない番号。<br />
当り判定名はcollision定義で設定した名前。<br />
ファイル名にはカーソルファイル名(cur/ani)を指定。ファイル名の変わりに、後述のシステムカーソル指定が使用可能。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell-surfaces/cursor-brace/index.md

---

## mousedown\*,当たり判定ID,ファイル名

<!-- source: descript/shell-surfaces/cursor-brace/mousedown-star.md -->
**カテゴリ:** cursorブレス

**分類:** 設定ファイル

**既定値:** system:finger（当たり判定名がbustの場合のみsystem:grip）

**対応:** SSP

### 書式

`mousedown\*,当たり判定ID,ファイル名`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

当たり判定の上でマウスボタンを押した時に表示するカーソルファイルを設定。<br />
\*部分は同じスコープのmousedown定義で重複しない番号。<br />
当り判定名はcollision定義で設定した名前。<br />
ファイル名にはカーソルファイル名(cur/ani)を指定。ファイル名の変わりに、後述のシステムカーソル指定が使用可能。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell-surfaces/cursor-brace/index.md

---

## mouserightdown\*,当たり判定ID,ファイル名

<!-- source: descript/shell-surfaces/cursor-brace/mouserightdown-star.md -->
**カテゴリ:** cursorブレス

**分類:** 設定ファイル

**既定値:** system:finger

**対応:** SSP 2.6.14

### 書式

`mouserightdown\*,当たり判定ID,ファイル名`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

当たり判定の上でマウス右ボタンを押した時に表示するカーソルファイルを設定。<br />
\*部分は同じスコープのmouserightdown定義で重複しない番号。<br />
当り判定名はcollision定義で設定した名前。<br />
ファイル名にはカーソルファイル名(cur/ani)を指定。ファイル名の変わりに、後述のシステムカーソル指定が使用可能。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell-surfaces/cursor-brace/index.md

---

## mousewheel\*,当たり判定ID,ファイル名

<!-- source: descript/shell-surfaces/cursor-brace/mousewheel-star.md -->
**カテゴリ:** cursorブレス

**分類:** 設定ファイル

**既定値:** system:arrow

**対応:** SSP

### 書式

`mousewheel\*,当たり判定ID,ファイル名`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

当たり判定の上でマウスホイールを回した時に表示するカーソルファイルを設定。<br />
\*部分は同じスコープのmousewheel定義で重複しない番号。<br />
当り判定名はcollision定義で設定した名前。<br />
ファイル名にはカーソルファイル名(cur/ani)を指定。ファイル名の変わりに、後述のシステムカーソル指定が使用可能。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell-surfaces/cursor-brace/index.md

---

## mousehover\*,当たり判定ID,ファイル名

<!-- source: descript/shell-surfaces/cursor-brace/mousehover-star.md -->
**カテゴリ:** cursorブレス

**分類:** 設定ファイル

**既定値:** system:arrow

**対応:** SSP

### 書式

`mousehover\*,当たり判定ID,ファイル名`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

当たり判定の上でマウスをしばらく動かさない時に表示するカーソルファイルを設定。<br />
\*部分は同じスコープのmousehover定義で重複しない番号。<br />
当り判定名はcollision定義で設定した名前。<br />
ファイル名にはカーソルファイル名(cur/ani)を指定。ファイル名の変わりに、後述のシステムカーソル指定が使用可能。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell-surfaces/cursor-brace/index.md

---

## system:arrow

<!-- source: descript/shell-surfaces/cursor-brace/system-cursor/system-arrow.md -->
**カテゴリ:** cursorブレス \> システムカーソル

**分類:** 設定ファイル

**対応:** SSP

### 書式

`system:arrow`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

矢印

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell-surfaces/cursor-brace/system-cursor/index.md

---

## system:cross

<!-- source: descript/shell-surfaces/cursor-brace/system-cursor/system-cross.md -->
**カテゴリ:** cursorブレス \> システムカーソル

**分類:** 設定ファイル

**対応:** SSP

### 書式

`system:cross`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

十字

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell-surfaces/cursor-brace/system-cursor/index.md

---

## system:no

<!-- source: descript/shell-surfaces/cursor-brace/system-cursor/system-no.md -->
**カテゴリ:** cursorブレス \> システムカーソル

**分類:** 設定ファイル

**対応:** SSP

### 書式

`system:no`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

禁止

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell-surfaces/cursor-brace/system-cursor/index.md

---

## system:hand

<!-- source: descript/shell-surfaces/cursor-brace/system-cursor/system-hand.md -->
**カテゴリ:** cursorブレス \> システムカーソル

**分類:** 設定ファイル

**対応:** SSP

### 書式

`system:hand`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

手

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell-surfaces/cursor-brace/system-cursor/index.md

---

## system:grip

<!-- source: descript/shell-surfaces/cursor-brace/system-cursor/system-grip.md -->
**カテゴリ:** cursorブレス \> システムカーソル

**分類:** 設定ファイル

**対応:** SSP

### 書式

`system:grip`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

つかんだ手

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell-surfaces/cursor-brace/system-cursor/index.md

---

## system:finger

<!-- source: descript/shell-surfaces/cursor-brace/system-cursor/system-finger.md -->
**カテゴリ:** cursorブレス \> システムカーソル

**分類:** 設定ファイル

**対応:** SSP

### 書式

`system:finger`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

指差し

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell-surfaces/cursor-brace/system-cursor/index.md

---

## system:wait

<!-- source: descript/shell-surfaces/cursor-brace/system-cursor/system-wait.md -->
**カテゴリ:** cursorブレス \> システムカーソル

**分類:** 設定ファイル

**対応:** SSP

### 書式

`system:wait`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

時計

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell-surfaces/cursor-brace/system-cursor/index.md

---

## system:text

<!-- source: descript/shell-surfaces/cursor-brace/system-cursor/system-text.md -->
**カテゴリ:** cursorブレス \> システムカーソル

**分類:** 設定ファイル

**対応:** SSP

### 書式

`system:text`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

I

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell-surfaces/cursor-brace/system-cursor/index.md

---

## system:move

<!-- source: descript/shell-surfaces/cursor-brace/system-cursor/system-move.md -->
**カテゴリ:** cursorブレス \> システムカーソル

**分類:** 設定ファイル

**対応:** SSP

### 書式

`system:move`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

移動

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell-surfaces/cursor-brace/system-cursor/index.md

---

## system:help

<!-- source: descript/shell-surfaces/cursor-brace/system-cursor/system-help.md -->
**カテゴリ:** cursorブレス \> システムカーソル

**分類:** 設定ファイル

**対応:** SSP

### 書式

`system:help`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

？

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell-surfaces/cursor-brace/system-cursor/index.md

---

## tooltipブレス記述例

<!-- source: descript/shell-surfaces/tooltip-brace/introduction_tooltipbrace.md -->
**分類:** 設定ファイル

### 書式

`tooltipブレス記述例`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

```
sakura.tooltips
{
Bust,怒ります。
Head,つつかれると痛いです。
Shoulder,つつくとコミュニケートボックスを表示します。
}
```

相方側の設定はkero.tooltips、char\*.tooltips

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell-surfaces/tooltip-brace/index.md

---

## 当たり判定名,表示内容

<!-- source: descript/shell-surfaces/tooltip-brace/entry.md -->
**カテゴリ:** tooltipブレス

**分類:** 設定ファイル

**既定値:** 挙動なし

**対応:** SSP

### 書式

`当たり判定名,表示内容`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

当たり判定の上に来た時に表示するツールチップのテキストを設定。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell-surfaces/tooltip-brace/index.md

---

## collisionoptionブレス記述例

<!-- source: descript/shell-surfaces/collisionoption-brace/introduction_collisionoptionbrace.md -->
**分類:** 設定ファイル

**対応:** SSP 2.9.38

### 書式

`collisionoptionブレス記述例`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

```
sakura.collisionoption
{
nodrag0,Knob
nodrag1,Bust
nocontextmenu0,Bust
}
```

相方側の設定はkero.collisionoption、char\*.collisionoption

当たり判定の名前に対して、ユーザーのマウス操作に対する本体の既定の動作を止める指定を付けるブレス。<br />
名前で引くので、collision・collisionex・animation\*.collisionのどれで付けた名前にも適用される。指定の単位はサーフェスごとではなく名前ごと。サーフェスによって変えたいときは、別の名前を使うこと。

ユーザーの操作を阻害するので、濫用しないこと。<br />
指定した当たり判定には、cursorブレスのmouseup\*・mousedown\*・mouserightdown\*などで、操作できないことが利用者に伝わるカーソルを必ず指定すること。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell-surfaces/collisionoption-brace/index.md

---

## nodrag\*,当たり判定名

<!-- source: descript/shell-surfaces/collisionoption-brace/nodrag-star.md -->
**カテゴリ:** collisionoptionブレス

**分類:** 設定ファイル

**既定値:** 指定なし（ドラッグ移動に移行する）

**対応:** SSP 2.9.38

### 書式

`nodrag\*,当たり判定名`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

指定した当たり判定の上で左ボタンを押したとき、ウインドウのドラッグ移動に移行しないようにする。<br />
\*部分は同じスコープのnodrag定義で重複しない番号。<br />
当たり判定名はcollision定義で設定した名前。大文字と小文字は区別しない。

ユーザーの操作を阻害するので、濫用しないこと。cursorブレスで、操作できないことが利用者に伝わるカーソルを指定すること。

- ドラッグ移動に移行するかどうかは、左ボタンを押した位置の当たり判定で決まる。押している間は変わらず、カーソルが当たり判定の外へ出ても、ドラッグ移動には移行しない。
- ボタンを押している間も、OnMouseMoveは通常どおり発生する（ウインドウの外へ出ても発生する。当たり判定のない位置ではReference4は空になる）。つまみやスライダーのような操作をゴースト側で作ることができる。
- OnMouseDragStart、OnMouseDragEndは発生しない。
- ドラッグ移動に移行しないので、ボタンを放したときにOnMouseUpが発生する。
- 押した位置から、ドラッグ移動と判定される距離（Windowsのシステム設定）を超えて動かしたときは、OnMouseUpに応答しなかった場合でもOnMouseClickは発生しない。ドラッグ移動のときと同じ扱い。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell-surfaces/collisionoption-brace/index.md

---

## nocontextmenu\*,当たり判定名

<!-- source: descript/shell-surfaces/collisionoption-brace/nocontextmenu-star.md -->
**カテゴリ:** collisionoptionブレス

**分類:** 設定ファイル

**既定値:** 指定なし（コンテキストメニューを出す）

**対応:** SSP 2.9.38

### 書式

`nocontextmenu\*,当たり判定名`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

指定した当たり判定の上で右ボタンを押したとき、マウスの右クリックによるコンテキストメニュー（本体のメニュー）を出さないようにする。<br />
\*部分は同じスコープのnocontextmenu定義で重複しない番号。<br />
当たり判定名はcollision定義で設定した名前。大文字と小文字は区別しない。

ユーザーの操作を阻害するので、濫用しないこと。cursorブレスで、操作できないことが利用者に伝わるカーソルを指定すること。

- メニューを出すかどうかは、右ボタンを押した位置の当たり判定で決まる。
- マウスの右クリックだけが対象。キーボードのメニューキー、Shift+F10、タスクトレイのメニューは通常どおり出る。
- 右ボタンのOnMouseDown、OnMouseUp、OnMouseClick、マウスジェスチャーは通常どおり発生する。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell-surfaces/collisionoption-brace/index.md

---

## surfacetable.txt

<!-- source: descript/shell-surfacetable/introduction_surfacetable.txt.md -->
**分類:** 設定ファイル

### 書式

`surfacetable.txt`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

## 概要

SSP開発用パレットの「サーフィステスト」機能や、そのほかのシェル作成支援ユーティリティでの利用を目的としたサーフェス内容の定義ファイル。

## 基本の書式

記載例

```
charset,Shift_JIS
version,1
option,DisableNoDefineSurfaces

//==========パーツ==========
group,__disabled
{
	19,__parts
}

//==========クー==========
group,[空]平日
{
	scope,0
	
	0,素
	1,照れ
	3,不安
	4,はぅー
	5,笑
}
```

// から始まる行はコメントとみなされ、完全に無視される。

半角スペースおよびタブによるインデントが可能。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell-surfacetable/index.md

---

## charset,文字コード

<!-- source: descript/shell-surfacetable/surfacetable-txt/charset.md -->
**カテゴリ:** surfacetable.txt

**分類:** 設定ファイル

**既定値:** Shift_JIS

**対応:** SSP

### 書式

`charset,文字コード`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

表示する文字コード。記載は必ずファイルの一行目に。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell-surfacetable/surfacetable-txt/index.md

---

## version,数値

<!-- source: descript/shell-surfacetable/surfacetable-txt/version.md -->
**カテゴリ:** surfacetable.txt

**分類:** 設定ファイル

**既定値:** 1

**対応:** SSP

### 書式

`version,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

surfacetable.txtの書式のバージョン。現在のところ常に1でよい。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell-surfacetable/surfacetable-txt/index.md

---

## option,オプション1,オプション2,...

<!-- source: descript/shell-surfacetable/surfacetable-txt/option.md -->
**カテゴリ:** surfacetable.txt

**分類:** 設定ファイル

**既定値:** 挙動なし

**対応:** SSP

### 書式

`option,オプション1,オプション2,...`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

オプション指定。カンマ区切りで複数列挙できる。<br />
現在のところ指定できるのは「DisableNoDefineSurfaces」のみで、surfaces.txt等での定義がなく、surfacetable.txt内でも明示されていないサーフェスについて無視する。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell-surfacetable/surfacetable-txt/index.md

---

## group,グループ名

<!-- source: descript/shell-surfacetable/surfacetable-txt/group.md -->
**カテゴリ:** surfacetable.txt

**分類:** 設定ファイル

**既定値:** 挙動なし

**対応:** SSP

### 書式

`group,グループ名`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

後述の[サーフェス名](ID.md)定義行をまとめたグループに識別上の名前を与える。<br />
すぐ下に「\{」のみの行を続け、「\}」のみの行で閉じる。<br />
グループ名を「\_\_disabled」とした場合、そのグループ内のサーフェスは使用されていないことを示す（SSPのサーフェステストではリストに表示されなくなる）。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell-surfacetable/surfacetable-txt/ID.md](descript/shell-surfacetable/surfacetable-txt/ID.md)

- 目次: descript/shell-surfacetable/surfacetable-txt/index.md

---

## scope,数値

<!-- source: descript/shell-surfacetable/surfacetable-txt/scope.md -->
**カテゴリ:** surfacetable.txt

**分類:** 設定ファイル

**既定値:** 挙動なし

**対応:** SSP

### 書式

`scope,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

そのグループのサーフェスが主に属するスコープの番号。<br />
グループ内に一つ記載する。<br />
本体側なら0、相方側なら1など。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/shell-surfacetable/surfacetable-txt/index.md

---

## サーフェスID,名前

<!-- source: descript/shell-surfacetable/surfacetable-txt/ID.md -->
**カテゴリ:** surfacetable.txt

**分類:** 設定ファイル

**既定値:** 挙動なし/SSPのサーフィステストでは、特定のサーフェスのみ[標準的なサーフェス定義](../../shell-surfaces/surface-brace/caption_standarddef.md)。

**対応:** SSP

### 書式

`サーフェスID,名前`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

サーフェスIDに対して識別上の名前を与える。<br />
普通グループ内に記載する。<br />
グループ内で最初に書かれたものは、そのグループでの標準的なサーフェスとみなされる（scope,0なら0、scope,1なら10といったような）。<br />
名前を「\_\_parts」とした場合、そのサーフェスは主にアニメーションや着せ替えなどのパーツとして用いられるものであることを示す（SSPのサーフェステストでは名前が無指定であるように扱われる）。<br />
名前を省略した場合、名前が未定義であることを明示できる。SSPのサーフィステストでは[特定サーフェス](../../shell-surfaces/surface-brace/caption_standarddef.md)のみ未指定でも初期値が与えられるため、そういったサーフェスについて指定を解除したい場合に利用する。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell-surfaces/surface-brace/caption_standarddef.md](descript/shell-surfaces/surface-brace/caption_standarddef.md)

- 目次: descript/shell-surfacetable/surfacetable-txt/index.md

---

## descript.txt（Balloonの）

<!-- source: descript/balloon/descript-txt/introduction_descript.txt.md -->
**分類:** 設定ファイル

### 書式

`descript.txt（Balloonの）`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

## 概要

バルーンの基本設定ファイル。<br />
バルーン名や作者情報の他、パーツの表示位置や文字の表示に関することなどを設定する。

descript.txtはバルーン全体の標準設定であり、この設定の上でさらにバルーンの各サーフェスについて、それぞれの個別設定ファイルである[balloon(s/k)\*s.txt](../balloonsoption/index.md)で調整する設計になっている。

### 使用例

```
charset,Shift_JIS
type,balloon
name,凡例さんの吹き出し
homeurl,http://ssp.shillest.net/ukadoc/manual/hogehoge/example/

craftman,ukadog
craftmanw,うか犬
craftmanurl,http://ssp.shillest.net/ukadoc/manual/index.html

origin.x,14
origin.y,14

validrect.left,0
validrect.top,0
validrect.right,0
validrect.bottom,-12

wordwrappoint.x,-20

font.color.r,0
font.color.g,0
font.color.b,0

cursor.blendmethod,mergepennot
cursor.style,square
cursor.brush.color.r,0
cursor.brush.color.g,127
cursor.brush.color.b,127
cursor.pen.color.r,0
cursor.pen.color.g,0
cursor.pen.color.b,0
cursor.font.color.r,0
cursor.font.color.g,0
cursor.font.color.b,0

arrow0.x,296
arrow0.y,8
arrow1.x,296
arrow1.y,-18

onlinemarker.x,16
onlinemarker.y,-27

sstpmarker.x,16
sstpmarker.y,-20
sstpmessage.x,28
sstpmessage.y,-21
sstpmessage.font.name,ＭＳ ゴシック
sstpmessage.font.height,7
number.font.name,Arial
number.font.height,10
number.font.color.r,0
number.font.color.g,0
number.font.color.b,0
number.xr,-28
number.y,-24

communicatebox.x,8
communicatebox.y,21
communicatebox.width,385
communicatebox.height,20
```

ゴーストやシェルのdescript.txtと比べても、設定が仕様上・事実上必須の項目が非常に多いという特徴がある。

SSPでは、バルーンに対してもhomeurlを設定しておくことで、エクスプローラなどからネットワーク更新が可能になる。

なお、\\や%で始まる文字列はさくらスクリプトや環境変数のタグと見なされ、セキュリティ上のリスクから破棄される。もし単なる文字としてそれらを含めたい場合は、\\\\や\\%などとしてエスケープする必要がある。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## charset,文字コード

<!-- source: descript/balloon/descript-txt/charset.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** (OSの標準設定またはSSP-\>国際化-\>省略時の文字コード-\>テキスト定義)

**対応:** SSP / CROW

### 書式

`charset,文字コード`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

表示する文字コード。旧い環境との互換性を考慮する場合はShift_JIS、それ以外はUTF-8を推奨。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## name,バルーン名

<!-- source: descript/balloon/descript-txt/name.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 省略不可

**対応:** Materia / SSP / CROW

### 書式

`name,バルーン名`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

そのバルーンの名前。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## type,種別

<!-- source: descript/balloon/descript-txt/type.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 省略不可 | balloon( on SSP)

**対応:** Materia / SSP / CROW

### 書式

`type,種別`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

ファイルセットの種別。バルーンの場合はballoon。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## craftman,作者名

<!-- source: descript/balloon/descript-txt/craftman.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 値なし

**対応:** Materia / SSP / CROW

### 書式

`craftman,作者名`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

そのバルーンの作者名。半角英数のみ。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## craftmanw,作者名

<!-- source: descript/balloon/descript-txt/craftmanw.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 値なし

**対応:** Materia / SSP / CROW

### 書式

`craftmanw,作者名`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

そのバルーンの作者名。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## id,ID名

<!-- source: descript/balloon/descript-txt/id.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 値なし

**対応:** Materia / SSP / CROW

### 書式

`id,ID名`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

そのバルーンのID名。半角英数のみ。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## craftmanurl,URL

<!-- source: descript/balloon/descript-txt/craftmanurl.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 値なし

**対応:** Materia / SSP / CROW

### 書式

`craftmanurl,URL`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

作者のURL。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## homeurl,URL

<!-- source: descript/balloon/descript-txt/homeurl.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 値なし

**対応:** SSP

### 書式

`homeurl,URL`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

ネットワーク更新用のURL。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## metainfo,URL

<!-- source: descript/balloon/descript-txt/metainfo.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 値なし

**対応:** SSP 2.9.35

### 書式

`metainfo,URL`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

バルーンの情報を置いた metainfo フォルダの URL。書式と意味は[ゴーストの descript.txt の metainfo](../../ghost/descript-txt/metainfo.md) と同じ。<br />
値はプロパティシステムの [metainfo](../../../list/propertysystem/property-system/general-property/metainfo.md) で取得できる。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/ghost/descript-txt/metainfo.md](descript/ghost/descript-txt/metainfo.md)
- [list/propertysystem/property-system/general-property/metainfo.md](list/propertysystem/property-system/general-property/metainfo.md)

- 目次: descript/balloon/descript-txt/index.md

---

## githubrepo,URL

<!-- source: descript/balloon/descript-txt/githubrepo.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 値なし

**対応:** SSP 2.9.35

### 書式

`githubrepo,URL`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

バルーンの GitHub プロジェクトの URL。書式と意味は[ゴーストの descript.txt の githubrepo](../../ghost/descript-txt/githubrepo.md) と同じ。<br />
値はプロパティシステムの [githubrepo](../../../list/propertysystem/property-system/general-property/githubrepo.md) で取得できる。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/ghost/descript-txt/githubrepo.md](descript/ghost/descript-txt/githubrepo.md)
- [list/propertysystem/property-system/general-property/githubrepo.md](list/propertysystem/property-system/general-property/githubrepo.md)

- 目次: descript/balloon/descript-txt/index.md

---

## uuid_base,文字列

<!-- source: descript/balloon/descript-txt/uuid_base.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 値なし

**対応:** SSP 2.9.35

### 書式

`uuid_base,文字列`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

UUID の衝突を防ぐためのベース文字列。書式と意味は[ゴーストの descript.txt の uuid_base](../../ghost/descript-txt/uuid_base.md) と同じ。<br />
値はプロパティシステムの [uuid_base](../../../list/propertysystem/property-system/general-property/uuid_base.md) で取得できる。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/ghost/descript-txt/uuid_base.md](descript/ghost/descript-txt/uuid_base.md)
- [list/propertysystem/property-system/general-property/uuid_base.md](list/propertysystem/property-system/general-property/uuid_base.md)

- 目次: descript/balloon/descript-txt/index.md

---

## dpi,推奨DPI

<!-- source: descript/balloon/descript-txt/dpi.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 96

**対応:** SSP 2.7.21

### 書式

`dpi,推奨DPI`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

このバルーンで推奨する画面のDPI値。何も指定しなければWindows標準の96固定となる。<br />
バルーンを創った環境のWindows設定で システム-ディスプレイ-拡大縮小を確認し、以下の対照表に合わせて値を選ぶとよい。

- 100% - 96
- 125% - 120
- 150% - 144
- 175% - 168
- 200% - 192

目安：4Kモニタなら144(150%)、最近のノートPCなら120-144(125-150%)

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## readme,ファイル名

<!-- source: descript/balloon/descript-txt/readme.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** readme.txt

**対応:** SSP

### 書式

`readme,ファイル名`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

インストール時やオーナードローメニューから開かれるバルーンの説明テキストファイル名。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## readme.charset,文字コード

<!-- source: descript/balloon/descript-txt/readme.charset.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** (OSの標準設定またはSSP-\>国際化-\>省略時の文字コード-\>readme)

**対応:** SSP 2.5.10

### 書式

`readme.charset,文字コード`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

説明テキストファイルの文字コード。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## cursor,ファイル名 / mousecursor,ファイル名

<!-- source: descript/balloon/descript-txt/cursor.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** ゴーストで指定されたカーソル→OSで設定されたカーソル(矢印)

**対応:** Materia / SSP

### 書式

`cursor,ファイル名 / mousecursor,ファイル名`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

バルーンで操作できる部分に使用するカーソル。mousecursorと書けるのはSSP 2.5.40から。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## mousecursor.text,ファイル名

<!-- source: descript/balloon/descript-txt/mousecursor.text.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** ゴーストで指定されたカーソル→OSで設定されたカーソル(I型)

**対応:** SSP 2.5.40

### 書式

`mousecursor.text,ファイル名`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

入力ボックスに使用するカーソル(I-BEAM)。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## mousecursor.wait,ファイル名

<!-- source: descript/balloon/descript-txt/mousecursor.wait.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** ゴーストで指定されたカーソル→OSで設定されたカーソル(腕時計)

**対応:** SSP 2.5.43

### 書式

`mousecursor.wait,ファイル名`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

なにか処理中で応答できないときに使用するカーソル(腕時計型)。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## mousecursor.arrow,ファイル名

<!-- source: descript/balloon/descript-txt/mousecursor.arrow.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** ゴーストで指定されたカーソル→OSで設定されたカーソル(矢印)

**対応:** SSP 2.6.11

### 書式

`mousecursor.arrow,ファイル名`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

バルーンで操作できない部分に使用するカーソル（矢印）。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## origin.x,座標 \*1

<!-- source: descript/balloon/descript-txt/origin.x.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 横書き=validrect.left 縦書き=validrect.right

**対応:** Materia / SSP / CROW

### 書式

`origin.x,座標 \*1`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

テキスト開始位置のX座標。<br />
縦書き（[vertical](vertical.md)が1）の場合は1列目の*右端*を指す。<br />
通常は指定せずvalidrectの定義に任せる場合が多い。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/balloon/descript-txt/vertical.md](descript/balloon/descript-txt/vertical.md)

- 目次: descript/balloon/descript-txt/index.md

---

## origin.y,座標 \*1

<!-- source: descript/balloon/descript-txt/origin.y.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** validrect.top

**対応:** Materia / SSP / CROW

### 書式

`origin.y,座標 \*1`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

テキスト開始位置のY座標。<br />
縦書き（[vertical](vertical.md)が1）の場合は字送りの開始位置になる。<br />
通常は指定せずvalidrectの定義に任せる場合が多い。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/balloon/descript-txt/vertical.md](descript/balloon/descript-txt/vertical.md)

- 目次: descript/balloon/descript-txt/index.md

---

## validrect.left,座標 \*1

<!-- source: descript/balloon/descript-txt/validrect.left.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 不明

**対応:** Materia / SSP / CROW

### 書式

`validrect.left,座標 \*1`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

テキスト描画範囲の左位置。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## validrect.top,座標 \*1

<!-- source: descript/balloon/descript-txt/validrect.top.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 不明

**対応:** Materia / SSP / CROW

### 書式

`validrect.top,座標 \*1`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

テキスト描画範囲の上位置。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## validrect.right,座標 \*1

<!-- source: descript/balloon/descript-txt/validrect.right.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 不明

**対応:** Materia / SSP / CROW

### 書式

`validrect.right,座標 \*1`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

テキスト描画範囲の右位置。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## validrect.bottom,座標 \*1

<!-- source: descript/balloon/descript-txt/validrect.bottom.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 不明

**対応:** Materia / SSP / CROW

### 書式

`validrect.bottom,座標 \*1`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

テキスト描画範囲の下位置。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## wordwrappoint.x,座標 \*1

<!-- source: descript/balloon/descript-txt/wordwrappoint.x.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** validrect.right

**対応:** Materia / SSP / CROW

### 書式

`wordwrappoint.x,座標 \*1`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

自動改行で折り返すX座標。<br />
横書き（[vertical](vertical.md)が0）のときのみ使用される。<br />
未指定の場合はvalidrect.rightまで書けるものとして扱う。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/balloon/descript-txt/vertical.md](descript/balloon/descript-txt/vertical.md)

- 目次: descript/balloon/descript-txt/index.md

---

## wordwrappoint.y,座標 \*1

<!-- source: descript/balloon/descript-txt/wordwrappoint.y.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** validrect.bottom

**対応:** SSP 2.8.80

### 書式

`wordwrappoint.y,座標 \*1`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

自動改行で折り返すY座標。<br />
縦書き（[vertical](vertical.md)が1）のときのみ使用され、横書きでは無視される。<br />
未指定の場合はvalidrect.bottomまで書けるものとして扱う。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/balloon/descript-txt/vertical.md](descript/balloon/descript-txt/vertical.md)

- 目次: descript/balloon/descript-txt/index.md

---

## vertical,0/1

<!-- source: descript/balloon/descript-txt/vertical.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 0（横書き）

**対応:** SSP 2.8.80

### 書式

`vertical,0/1`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

1を指定すると、このバルーンのテキストを日本語縦書き（上から下へ字を送り、右から左へ行を送る）で表示する。

縦書きにすると、descript.txtの座標指定の意味が以下のように変わる。座標自体は今までどおりバルーン画像の左上を原点として書けばよい。

- origin.x … *1列目の右端*。ここから左へ向かって列が進む。通常は指定せずvalidrectの定義に任せる場合が多い。
- origin.y … 字送りの開始位置（1文字目の上端）。通常は指定せずvalidrectの定義に任せる場合が多い。
- validrect … 変更なし。テキストを描画してよい範囲。
- 折り返しは[wordwrappoint.y](wordwrappoint.y.md)で指定する。wordwrappoint.xは無視される。
- SSTPメッセージの表示終了位置は[sstpmessage.yb](sstpmessage.yb.md)で指定する。sstpmessage.xrは無視される。
- [number.y](number.y.md)（＝number.yb） … カウンタ数値の*下端*。ここから上へ向かって数値が伸びる。[number.x](number.x.md)（＝number.xr）は数値が置かれる列の位置になる。

origin.xやnumber.xのように右端を基準にしたい座標は、[\*1](../index.md#balloon設定)のルールどおりマイナス値で書ける（例：origin.x,-14 ならバルーン画像の右端から14ピクセル）。

フォントは指定されたフォント名の縦書き用異体（フォント名の頭に@が付いたもの）が自動的に使われる。<br />
指定されたフォントに縦書き用異体が存在しない場合（バルーンフォルダに置いたフォントファイルや欧文フォントなど）は、環境の標準ゴシックの縦書き用異体に自動的に差し替わる。

また、以下の項目は「画面上の向き」ではなく「文字の送り方向を基準にした向き」で働くようになるので注意すること。

- `\f[align,～]`は列内での字寄せ（left＝上寄せ、right＝下寄せ）、`\f[valign,～]`は行の厚み方向の寄せ（top＝右寄せ、bottom＝左寄せ）になる。
- arrow0（スクロール上）・arrow1（スクロール下）は、意味としてはそれぞれ右・左へのスクロールになる。画像と位置はバルーン側で用意すること。
- 下線（font.underlineや`\f[underline,true]`、アンカーの下線）は列の右側に引かれる。

制限として、SSTPマーカーの送信元表示とネットワーク更新の進捗表示も縦書きで描画される。入力ボックス（communicatebox）は横書きのまま。

バルーンの各サーフェスごとの[balloon(s/k)\*s.txt](../balloonsoption/index.md)でも指定できるが、同一バルーン内でサーフェスごとに縦書き・横書きを切り替えると、切り替え前に表示していた文章のレイアウトが崩れる。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/balloon/descript-txt/wordwrappoint.y.md](descript/balloon/descript-txt/wordwrappoint.y.md)
- [descript/balloon/descript-txt/sstpmessage.yb.md](descript/balloon/descript-txt/sstpmessage.yb.md)
- [descript/balloon/descript-txt/number.y.md](descript/balloon/descript-txt/number.y.md)
- [descript/balloon/descript-txt/number.x.md](descript/balloon/descript-txt/number.x.md)

- 目次: descript/balloon/descript-txt/index.md

---

## font.name,フォント名

<!-- source: descript/balloon/descript-txt/font.name.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** ＭＳ ゴシック

**対応:** Materia / SSP / CROW

### 書式

`font.name,フォント名`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

使用するフォント。デフォルトはＭＳ ゴシック。<br />
フォント名には、バルーンのフォルダに置いたフォントファイルも指定可能（SSPのみ）。<br />
カンマ区切りでフォント名を複数指定可で、書いた順＝優先度順で自動的にインストールされている中から選択する（SSPのみ）。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## font.height,数値

<!-- source: descript/balloon/descript-txt/font.height.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 12

**対応:** Materia / SSP / CROW

### 書式

`font.height,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

使用するフォントの高さ方向の大きさ。(単位はピクセル：ポイントではない)

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## font.color.r,数値

<!-- source: descript/balloon/descript-txt/font.color.r.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 0

**対応:** Materia / SSP / CROW

### 書式

`font.color.r,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

フォント色赤(0～255)

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## font.color.g,数値

<!-- source: descript/balloon/descript-txt/font.color.g.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 0

**対応:** Materia / SSP / CROW

### 書式

`font.color.g,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

フォント色緑(0～255)

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## font.color.b,数値

<!-- source: descript/balloon/descript-txt/font.color.b.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 0

**対応:** Materia / SSP / CROW

### 書式

`font.color.b,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

フォント色青(0～255)

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## font.shadowcolor.r,数値

<!-- source: descript/balloon/descript-txt/font.shadowcolor.r.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** none

**対応:** Materia / SSP / CROW

### 書式

`font.shadowcolor.r,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

フォントの陰落ち色赤(0～255) noneで無効化

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## font.shadowcolor.g,数値

<!-- source: descript/balloon/descript-txt/font.shadowcolor.g.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** none

**対応:** Materia / SSP / CROW

### 書式

`font.shadowcolor.g,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

フォントの陰落ち色緑(0～255) noneで無効化

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## font.shadowcolor.b,数値

<!-- source: descript/balloon/descript-txt/font.shadowcolor.b.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** none

**対応:** Materia / SSP / CROW

### 書式

`font.shadowcolor.b,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

フォントの陰落ち色青(0～255) noneで無効化

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## font.shadowstyle,形態指定

<!-- source: descript/balloon/descript-txt/font.shadowstyle.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** offset

**対応:** SSP 2.5.27

### 書式

`font.shadowstyle,形態指定`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

フォントの陰落ち色のスタイル。offsetで右下にずれた表示、outlineで縁取り。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## font.bold,0/1

<!-- source: descript/balloon/descript-txt/font.bold.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 0

**対応:** SSP

### 書式

`font.bold,0/1`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

常に太字フォント。0で無効/1で有効。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## font.italic,0/1

<!-- source: descript/balloon/descript-txt/font.italic.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 0

**対応:** SSP

### 書式

`font.italic,0/1`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

常にイタリックスタイル。0で無効/1で有効。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## font.underline,0/1

<!-- source: descript/balloon/descript-txt/font.underline.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 0

**対応:** SSP

### 書式

`font.underline,0/1`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

常に下線をつける。0で無効/1で有効。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## font.strike,0/1

<!-- source: descript/balloon/descript-txt/font.strike.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 0

**対応:** SSP

### 書式

`font.strike,0/1`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

常に打ち消し線をつける。0で無効/1で有効。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## font.outline,0/1

<!-- source: descript/balloon/descript-txt/font.outline.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 0

**対応:** SSP

### 書式

`font.outline,0/1`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

常に外枠線をつける。0で無効/1で有効。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## disable.font.(フォント定義),(指定)

<!-- source: descript/balloon/descript-txt/disable.font.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** disable.font.colorのみバルーンの画像色とミックスした色、ほかはfont.定義群と同じ。

**対応:** SSP 2.5.51

### 書式

`disable.font.(フォント定義),(指定)`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

操作無効を意味する薄い色の文字を定義する。`\f[disable]`(または`\f[color,disable]`など)で活用する。<br />
「フォント定義」には、font.ではじまる各定義をそのまま定義できる。定義方法も同じ。<br />
例：disable.font.color

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## cursor.style,形状

<!-- source: descript/balloon/descript-txt/cursor.style.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** square

**対応:** Materia / SSP / CROW

### 書式

`cursor.style,形状`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

選択肢マーカーの形状。<br />
squareで矩形を表示。<br />
underlineで下線を表示。<br />
square+underlineで矩形と下線を表示。<br />
noneで矩形も下線もなし。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## cursor.blendmethod,コマンド

<!-- source: descript/balloon/descript-txt/cursor.blendmethod.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** none

**対応:** Materia / SSP / CROW

### 書式

`cursor.blendmethod,コマンド`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

選択肢マーカーのラスタオペレーションコマンド。<br />
noneで無し。<br />
notmaskpenでr2_notmaskpen。<br />
mergepennotでr2_mergepennot。<br />
SSPのみWin32APIのSetROP2関数で使用できる全オペレータが指定可能（参考：[SetROP2関数（外部サイト）](https://learn.microsoft.com/ja-jp/windows/win32/api/wingdi/nf-wingdi-setrop2)）<br />
この場合も「R2\_」を含まず小文字のモード名指定。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## cursor.font.color.r,数値

<!-- source: descript/balloon/descript-txt/cursor.font.color.r.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 0

**対応:** Materia / SSP / CROW

### 書式

`cursor.font.color.r,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

選択肢マーカーのフォント色赤(0～255)<br />
ラスタオペレーションコマンドが無い場合使用。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## cursor.font.color.g,数値

<!-- source: descript/balloon/descript-txt/cursor.font.color.g.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 0

**対応:** Materia / SSP / CROW

### 書式

`cursor.font.color.g,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

選択肢マーカーのフォント色緑(0～255)<br />
ラスタオペレーションコマンドが無い場合使用。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## cursor.font.color.b,数値

<!-- source: descript/balloon/descript-txt/cursor.font.color.b.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 0

**対応:** Materia / SSP / CROW

### 書式

`cursor.font.color.b,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

選択肢マーカーのフォント色青(0～255)<br />
ラスタオペレーションコマンドが無い場合使用。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## cursor.font.shadowcolor.r,数値

<!-- source: descript/balloon/descript-txt/cursor.font.shadowcolor.r.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** font.shadowcolor

**対応:** SSP

### 書式

`cursor.font.shadowcolor.r,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

選択肢マーカーの影色赤(0～255)<br />
ラスタオペレーションコマンドが無い場合使用。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## cursor.font.shadowcolor.g,数値

<!-- source: descript/balloon/descript-txt/cursor.font.shadowcolor.g.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** font.shadowcolor

**対応:** SSP

### 書式

`cursor.font.shadowcolor.g,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

選択肢マーカーの影色緑(0～255)<br />
ラスタオペレーションコマンドが無い場合使用。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## cursor.font.shadowcolor.b,数値

<!-- source: descript/balloon/descript-txt/cursor.font.shadowcolor.b.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** font.shadowcolor

**対応:** SSP

### 書式

`cursor.font.shadowcolor.b,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

選択肢マーカーの影色青(0～255)<br />
ラスタオペレーションコマンドが無い場合使用。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## cursor.font.shadowstyle,形態指定

<!-- source: descript/balloon/descript-txt/cursor.font.shadowstyle.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** font.shadowstyle

**対応:** SSP 2.5.27

### 書式

`cursor.font.shadowstyle,形態指定`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

選択肢マーカーの影表示形態。offsetで右下、outlineで縁取り。<br />
ラスタオペレーションコマンドが無い場合使用。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## cursor.pen.color.r,数値

<!-- source: descript/balloon/descript-txt/cursor.pen.color.r.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** cursor.font.color.r

**対応:** Materia / SSP / CROW

### 書式

`cursor.pen.color.r,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

選択肢マーカーの矩形枠および下線の色赤(0～255)

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## cursor.pen.color.g,数値

<!-- source: descript/balloon/descript-txt/cursor.pen.color.g.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** cursor.font.color.g

**対応:** Materia / SSP / CROW

### 書式

`cursor.pen.color.g,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

選択肢マーカーの矩形枠および下線の色緑(0～255)

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## cursor.pen.color.b,数値

<!-- source: descript/balloon/descript-txt/cursor.pen.color.b.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** cursor.font.color.b

**対応:** Materia / SSP / CROW

### 書式

`cursor.pen.color.b,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

選択肢マーカーの矩形枠および下線の色青(0～255)

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## cursor.brush.color.r,数値

<!-- source: descript/balloon/descript-txt/cursor.brush.color.r.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 0

**対応:** Materia / SSP / CROW

### 書式

`cursor.brush.color.r,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

選択肢マーカーの矩形内の色赤(0～255)

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## cursor.brush.color.g,数値

<!-- source: descript/balloon/descript-txt/cursor.brush.color.g.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 0

**対応:** Materia / SSP / CROW

### 書式

`cursor.brush.color.g,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

選択肢マーカーの矩形内の色緑(0～255)

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## cursor.brush.color.b,数値

<!-- source: descript/balloon/descript-txt/cursor.brush.color.b.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 0

**対応:** Materia / SSP / CROW

### 書式

`cursor.brush.color.b,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

選択肢マーカーの矩形内の色青(0～255)

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## cursor.notselect.style,形状

<!-- source: descript/balloon/descript-txt/cursor.notselect.style.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 不明

**対応:** SSP

### 書式

`cursor.notselect.style,形状`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

非選択中選択肢マーカの形状。<br />
squareで矩形を表示。<br />
underlineで下線を表示。<br />
square+underlineで矩形と下線を表示。<br />
noneで矩形も下線もなし。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## cursor.notselect.font.color.r,数値

<!-- source: descript/balloon/descript-txt/cursor.notselect.font.color.r.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 0

**対応:** SSP

### 書式

`cursor.notselect.font.color.r,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

非選択中の選択肢のフォント色赤(0～255)<br />
ラスタオペレーションコマンドが無い場合使用。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## cursor.notselect.font.color.g,数値

<!-- source: descript/balloon/descript-txt/cursor.notselect.font.color.g.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 0

**対応:** SSP

### 書式

`cursor.notselect.font.color.g,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

非選択中の選択肢のフォント色緑(0～255)<br />
ラスタオペレーションコマンドが無い場合使用。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## cursor.notselect.font.color.b,数値

<!-- source: descript/balloon/descript-txt/cursor.notselect.font.color.b.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 0

**対応:** SSP

### 書式

`cursor.notselect.font.color.b,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

非選択中の選択肢のフォント色青(0～255)<br />
ラスタオペレーションコマンドが無い場合使用。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## cursor.notselect.font.shadowcolor.r,数値

<!-- source: descript/balloon/descript-txt/cursor.notselect.font.shadowcolor.r.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** font.shadowcolor

**対応:** SSP

### 書式

`cursor.notselect.font.shadowcolor.r,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

非選択中の選択肢の影色赤(0～255)

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## cursor.notselect.font.shadowcolor.g,数値

<!-- source: descript/balloon/descript-txt/cursor.notselect.font.shadowcolor.g.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** font.shadowcolor

**対応:** SSP

### 書式

`cursor.notselect.font.shadowcolor.g,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

非選択中の選択肢の影色緑(0～255)

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## cursor.notselect.font.shadowcolor.b,数値

<!-- source: descript/balloon/descript-txt/cursor.notselect.font.shadowcolor.b.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** font.shadowcolor

**対応:** SSP

### 書式

`cursor.notselect.font.shadowcolor.b,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

非選択中の選択肢の影色青(0～255)

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## cursor.notselect.font.shadowstyle,形態指定

<!-- source: descript/balloon/descript-txt/cursor.notselect.font.shadowstyle.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** font.shadowstyle

**対応:** SSP 2.5.27

### 書式

`cursor.notselect.font.shadowstyle,形態指定`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

非選択中の選択肢の影表示形態。offsetで右下、outlineで縁取り。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## cursor.notselect.pen.color.r,数値

<!-- source: descript/balloon/descript-txt/cursor.notselect.pen.color.r.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** cursor.notselect.font.color.r

**対応:** SSP

### 書式

`cursor.notselect.pen.color.r,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

非選択中の選択肢の矩形枠および下線の色赤(0～255)

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## cursor.notselect.pen.color.g,数値

<!-- source: descript/balloon/descript-txt/cursor.notselect.pen.color.g.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** cursor.notselect.font.color.g

**対応:** SSP

### 書式

`cursor.notselect.pen.color.g,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

非選択中の選択肢の矩形枠および下線の色緑(0～255)

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## cursor.notselect.pen.color.b,数値

<!-- source: descript/balloon/descript-txt/cursor.notselect.pen.color.b.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** cursor.notselect.font.color.b

**対応:** SSP

### 書式

`cursor.notselect.pen.color.b,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

非選択中の選択肢の矩形枠および下線の色青(0～255)

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## cursor.notselect.brush.color.r,数値

<!-- source: descript/balloon/descript-txt/cursor.notselect.brush.color.r.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 0

**対応:** SSP

### 書式

`cursor.notselect.brush.color.r,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

非選択中の選択肢の矩形内の色赤(0～255)

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## cursor.notselect.brush.color.g,数値

<!-- source: descript/balloon/descript-txt/cursor.notselect.brush.color.g.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 0

**対応:** SSP

### 書式

`cursor.notselect.brush.color.g,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

非選択中の選択肢の矩形内の色緑(0～255)

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## cursor.notselect.brush.color.b,数値

<!-- source: descript/balloon/descript-txt/cursor.notselect.brush.color.b.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 0

**対応:** SSP

### 書式

`cursor.notselect.brush.color.b,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

非選択中の選択肢の矩形内の色青(0～255)

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## anchor.font.color.r,数値

<!-- source: descript/balloon/descript-txt/anchor.font.color.r.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 0

**対応:** Materia / SSP / CROW

### 書式

`anchor.font.color.r,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

アンカーフォント色赤(0～255)

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## anchor.font.color.g,数値

<!-- source: descript/balloon/descript-txt/anchor.font.color.g.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 0

**対応:** Materia / SSP / CROW

### 書式

`anchor.font.color.g,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

アンカーフォント色緑(0～255)

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## anchor.font.color.b,数値

<!-- source: descript/balloon/descript-txt/anchor.font.color.b.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 0

**対応:** Materia / SSP / CROW

### 書式

`anchor.font.color.b,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

アンカーフォント色青(0～255)

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## anchor.font.shadowcolor.r,数値

<!-- source: descript/balloon/descript-txt/anchor.font.shadowcolor.r.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** font.shadowcolor

**対応:** SSP

### 書式

`anchor.font.shadowcolor.r,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

アンカーの影色赤(0～255)

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## anchor.font.shadowcolor.g,数値

<!-- source: descript/balloon/descript-txt/anchor.font.shadowcolor.g.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** font.shadowcolor

**対応:** SSP

### 書式

`anchor.font.shadowcolor.g,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

アンカーの影色緑(0～255)

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## anchor.font.shadowcolor.b,数値

<!-- source: descript/balloon/descript-txt/anchor.font.shadowcolor.b.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** font.shadowcolor

**対応:** SSP

### 書式

`anchor.font.shadowcolor.b,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

アンカーの影色青(0～255)

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## anchor.font.shadowstyle,形態指定

<!-- source: descript/balloon/descript-txt/anchor.font.shadowstyle.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** font.shadowstyle

**対応:** SSP 2.5.27

### 書式

`anchor.font.shadowstyle,形態指定`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

アンカーの影表示形態。offsetで右下、outlineで縁取り。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## anchor.style,形状

<!-- source: descript/balloon/descript-txt/anchor.style.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** underline

**対応:** SSP

### 書式

`anchor.style,形状`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

選択中アンカーの形状。<br />
squareで矩形を表示。<br />
underlineで下線を表示。<br />
square+underlineで矩形と下線を表示。<br />
noneで矩形も下線もなし。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## anchor.blendmethod,コマンド

<!-- source: descript/balloon/descript-txt/anchor.blendmethod.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** none

**対応:** SSP

### 書式

`anchor.blendmethod,コマンド`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

アンカーのラスタオペレーションコマンド。<br />
noneで無し。<br />
notmaskpenでr2_notmaskpen。<br />
mergepennotでr2_mergepennot。<br />
SSPのみWin32APIのSetROP2関数で使用できる全オペレータが指定可能（参考：[SetROP2関数（外部サイト）](https://learn.microsoft.com/ja-jp/windows/win32/api/wingdi/nf-wingdi-setrop2)）<br />
この場合も「R2\_」を含まず小文字のモード名で指定。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## anchor.pen.color.r,数値

<!-- source: descript/balloon/descript-txt/anchor.pen.color.r.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** anchor.font.color.r

**対応:** SSP

### 書式

`anchor.pen.color.r,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

選択中アンカーの矩形枠および下線の色赤(0～255)

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## anchor.pen.color.g,数値

<!-- source: descript/balloon/descript-txt/anchor.pen.color.g.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** anchor.font.color.g

**対応:** SSP

### 書式

`anchor.pen.color.g,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

選択中アンカーの矩形枠および下線の色緑(0～255)

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## anchor.pen.color.b,数値

<!-- source: descript/balloon/descript-txt/anchor.pen.color.b.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** anchor.font.color.b

**対応:** SSP

### 書式

`anchor.pen.color.b,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

選択中アンカーの矩形枠および下線の色青(0～255)

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## anchor.brush.color.r,数値

<!-- source: descript/balloon/descript-txt/anchor.brush.color.r.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 0

**対応:** SSP

### 書式

`anchor.brush.color.r,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

選択中アンカーの矩形内の色赤(0～255)

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## anchor.brush.color.g,数値

<!-- source: descript/balloon/descript-txt/anchor.brush.color.g.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 0

**対応:** SSP

### 書式

`anchor.brush.color.g,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

選択中アンカーの矩形内の色緑(0～255)

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## anchor.brush.color.b,数値

<!-- source: descript/balloon/descript-txt/anchor.brush.color.b.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 0

**対応:** SSP

### 書式

`anchor.brush.color.b,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

選択中アンカーの矩形内の色青(0～255)

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## anchor.notselect.style,形状

<!-- source: descript/balloon/descript-txt/anchor.notselect.style.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 不明

**対応:** SSP

### 書式

`anchor.notselect.style,形状`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

非選択中アンカーの形状。<br />
squareで矩形を表示。<br />
underlineで下線を表示。<br />
square+underlineで矩形と下線を表示。<br />
noneで矩形も下線もなし。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## anchor.notselect.font.color.r,数値

<!-- source: descript/balloon/descript-txt/anchor.notselect.font.color.r.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 0

**対応:** SSP

### 書式

`anchor.notselect.font.color.r,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

非選択中アンカーのフォント色赤(0～255)<br />
ラスタオペレーションコマンドが無い場合使用。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## anchor.notselect.font.color.g,数値

<!-- source: descript/balloon/descript-txt/anchor.notselect.font.color.g.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 0

**対応:** SSP

### 書式

`anchor.notselect.font.color.g,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

非選択中アンカーのフォント色緑(0～255)<br />
ラスタオペレーションコマンドが無い場合使用。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## anchor.notselect.font.color.b,数値

<!-- source: descript/balloon/descript-txt/anchor.notselect.font.color.b.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 0

**対応:** SSP

### 書式

`anchor.notselect.font.color.b,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

非選択中アンカーのフォント色青(0～255)<br />
ラスタオペレーションコマンドが無い場合使用。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## anchor.notselect.font.shadowcolor.r,数値

<!-- source: descript/balloon/descript-txt/anchor.notselect.font.shadowcolor.r.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** font.shadowcolor

**対応:** SSP

### 書式

`anchor.notselect.font.shadowcolor.r,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

非選択中アンカーの影色赤(0～255)

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## anchor.notselect.font.shadowcolor.g,数値

<!-- source: descript/balloon/descript-txt/anchor.notselect.font.shadowcolor.g.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** font.shadowcolor

**対応:** SSP

### 書式

`anchor.notselect.font.shadowcolor.g,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

非選択中アンカーの影色緑(0～255)

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## anchor.notselect.font.shadowcolor.b,数値

<!-- source: descript/balloon/descript-txt/anchor.notselect.font.shadowcolor.b.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** font.shadowcolor

**対応:** SSP

### 書式

`anchor.notselect.font.shadowcolor.b,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

非選択中アンカーの影色青(0～255)

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## anchor.notselect.font.shadowstyle,形態指定

<!-- source: descript/balloon/descript-txt/anchor.notselect.font.shadowstyle.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** font.shadowstyle

**対応:** SSP 2.5.27

### 書式

`anchor.notselect.font.shadowstyle,形態指定`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

非選択中アンカーの影表示形態。offsetで右下、outlineで縁取り。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## anchor.notselect.pen.color.r,数値

<!-- source: descript/balloon/descript-txt/anchor.notselect.pen.color.r.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** anchor.notselect.font.color.r

**対応:** SSP

### 書式

`anchor.notselect.pen.color.r,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

非選択中アンカーの矩形枠および下線の色赤(0～255)

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## anchor.notselect.pen.color.g,数値

<!-- source: descript/balloon/descript-txt/anchor.notselect.pen.color.g.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** anchor.notselect.font.color.g

**対応:** SSP

### 書式

`anchor.notselect.pen.color.g,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

非選択中アンカーの矩形枠および下線の色緑(0～255)

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## anchor.notselect.pen.color.b,数値

<!-- source: descript/balloon/descript-txt/anchor.notselect.pen.color.b.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** anchor.notselect.font.color.b

**対応:** SSP

### 書式

`anchor.notselect.pen.color.b,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

非選択中アンカーの矩形枠および下線の色青(0～255)

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## anchor.notselect.brush.color.r,数値

<!-- source: descript/balloon/descript-txt/anchor.notselect.brush.color.r.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 0

**対応:** SSP

### 書式

`anchor.notselect.brush.color.r,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

非選択中アンカーの矩形内の色赤(0～255)

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## anchor.notselect.brush.color.g,数値

<!-- source: descript/balloon/descript-txt/anchor.notselect.brush.color.g.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 0

**対応:** SSP

### 書式

`anchor.notselect.brush.color.g,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

非選択中アンカーの矩形内の色緑(0～255)

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## anchor.notselect.brush.color.b,数値

<!-- source: descript/balloon/descript-txt/anchor.notselect.brush.color.b.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 0

**対応:** SSP

### 書式

`anchor.notselect.brush.color.b,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

非選択中アンカーの矩形内の色青(0～255)

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## anchor.visited.style,形状

<!-- source: descript/balloon/descript-txt/anchor.visited.style.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 不明

**対応:** SSP

### 書式

`anchor.visited.style,形状`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

訪問済みアンカーの形状。<br />
squareで矩形を表示。<br />
underlineで下線を表示。<br />
square+underlineで矩形と下線を表示。<br />
noneで矩形も下線もなし。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## anchor.visited.font.color.r,数値

<!-- source: descript/balloon/descript-txt/anchor.visited.font.color.r.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 0

**対応:** SSP

### 書式

`anchor.visited.font.color.r,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

訪問済みアンカーのフォント色赤(0～255)

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## anchor.visited.font.color.g,数値

<!-- source: descript/balloon/descript-txt/anchor.visited.font.color.g.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 0

**対応:** SSP

### 書式

`anchor.visited.font.color.g,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

訪問済みアンカーのフォント色緑(0～255)

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## anchor.visited.font.color.b,数値

<!-- source: descript/balloon/descript-txt/anchor.visited.font.color.b.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 0

**対応:** SSP

### 書式

`anchor.visited.font.color.b,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

訪問済みアンカーのフォント色青(0～255)

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## anchor.visited.font.shadowcolor.r,数値

<!-- source: descript/balloon/descript-txt/anchor.visited.font.shadowcolor.r.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** font.shadowcolor

**対応:** SSP

### 書式

`anchor.visited.font.shadowcolor.r,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

訪問済みアンカーの影色赤(0～255)

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## anchor.visited.font.shadowcolor.g,数値

<!-- source: descript/balloon/descript-txt/anchor.visited.font.shadowcolor.g.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** font.shadowcolor

**対応:** SSP

### 書式

`anchor.visited.font.shadowcolor.g,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

訪問済みアンカーの影色緑(0～255)

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## anchor.visited.font.shadowcolor.b,数値

<!-- source: descript/balloon/descript-txt/anchor.visited.font.shadowcolor.b.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** font.shadowcolor

**対応:** SSP

### 書式

`anchor.visited.font.shadowcolor.b,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

訪問済みアンカーの影色青(0～255)

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## anchor.visited.font.shadowstyle,形態指定

<!-- source: descript/balloon/descript-txt/anchor.visited.font.shadowstyle.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** font.shadowstyle

**対応:** SSP 2.5.27

### 書式

`anchor.visited.font.shadowstyle,形態指定`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

訪問済みアンカーの影表示形態。offsetで右下、outlineで縁取り。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## anchor.visited.pen.color.r,数値

<!-- source: descript/balloon/descript-txt/anchor.visited.pen.color.r.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** anchor.visited.font.color.r

**対応:** SSP

### 書式

`anchor.visited.pen.color.r,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

訪問済みアンカーの選択肢マーカの矩形枠および下線の色赤(0～255)

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## anchor.visited.pen.color.g,数値

<!-- source: descript/balloon/descript-txt/anchor.visited.pen.color.g.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** anchor.visited.font.color.g

**対応:** SSP

### 書式

`anchor.visited.pen.color.g,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

訪問済みアンカーの選択肢マーカの矩形枠および下線の色緑(0～255)

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## anchor.visited.pen.color.b,数値

<!-- source: descript/balloon/descript-txt/anchor.visited.pen.color.b.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** anchor.visited.font.color.b

**対応:** SSP

### 書式

`anchor.visited.pen.color.b,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

訪問済みアンカーの選択肢マーカの矩形枠および下線の色青(0～255)

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## anchor.visited.brush.color.r,数値

<!-- source: descript/balloon/descript-txt/anchor.visited.brush.color.r.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 0

**対応:** SSP

### 書式

`anchor.visited.brush.color.r,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

訪問済みアンカーの選択肢マーカの矩形内の色赤(0～255)

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## anchor.visited.brush.color.g,数値

<!-- source: descript/balloon/descript-txt/anchor.visited.brush.color.g.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 0

**対応:** SSP

### 書式

`anchor.visited.brush.color.g,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

訪問済みアンカーの選択肢マーカの矩形内の色緑(0～255)

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## anchor.visited.brush.color.b,数値

<!-- source: descript/balloon/descript-txt/anchor.visited.brush.color.b.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 0

**対応:** SSP

### 書式

`anchor.visited.brush.color.b,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

訪問済みアンカーの選択肢マーカの矩形内の色青(0～255)

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## clickwaitmarker.x,座標 \*1

<!-- source: descript/balloon/descript-txt/clickwaitmarker.x.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** arrow1と同じ

**対応:** SSP 2.5.54

### 書式

`clickwaitmarker.x,座標 \*1`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

クリック待ちマーカーのX座標。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## clickwaitmarker.y,座標 \*1

<!-- source: descript/balloon/descript-txt/clickwaitmarker.y.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** arrow1と同じ

**対応:** SSP 2.5.54

### 書式

`clickwaitmarker.y,座標 \*1`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

クリック待ちマーカーのY座標。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## sstpmarker.x,座標 \*1

<!-- source: descript/balloon/descript-txt/sstpmarker.x.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 不明

**対応:** Materia / SSP / CROW

### 書式

`sstpmarker.x,座標 \*1`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

SSTPマーカーのX座標。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## sstpmarker.y,座標 \*1

<!-- source: descript/balloon/descript-txt/sstpmarker.y.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 不明

**対応:** Materia / SSP / CROW

### 書式

`sstpmarker.y,座標 \*1`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

SSTPマーカーのY座標。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## sstpmessage.x,座標 \*1

<!-- source: descript/balloon/descript-txt/sstpmessage.x.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 不明

**対応:** Materia / SSP / CROW

### 書式

`sstpmessage.x,座標 \*1`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

SSTPメッセージの表示開始位置X座標。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## sstpmessage.y,座標 \*1

<!-- source: descript/balloon/descript-txt/sstpmessage.y.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 不明

**対応:** Materia / SSP / CROW

### 書式

`sstpmessage.y,座標 \*1`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

SSTPメッセージの表示開始位置Y座標。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## sstpmessage.xr,座標 \*1

<!-- source: descript/balloon/descript-txt/sstpmessage.xr.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 不明

**対応:** SSP

### 書式

`sstpmessage.xr,座標 \*1`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

SSTPメッセージの表示終了位置X座標。左起点。（※負値を指定すると右起点）<br />
横書き（[vertical](vertical.md)が0）のときのみ使用される。縦書きでは[sstpmessage.yb](sstpmessage.yb.md)を使うこと。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/balloon/descript-txt/vertical.md](descript/balloon/descript-txt/vertical.md)
- [descript/balloon/descript-txt/sstpmessage.yb.md](descript/balloon/descript-txt/sstpmessage.yb.md)

- 目次: descript/balloon/descript-txt/index.md

---

## sstpmessage.yb,座標 \*1

<!-- source: descript/balloon/descript-txt/sstpmessage.yb.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 不明

**対応:** SSP 2.8.83

### 書式

`sstpmessage.yb,座標 \*1`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

SSTPメッセージの表示終了位置Y座標。上起点。（※負値を指定すると下起点）<br />
縦書き（[vertical](vertical.md)が1）のときのみ使用され、横書きでは無視される。<br />
縦書きでは文字が上から下へ送られるため、表示終了位置は[sstpmessage.xr](sstpmessage.xr.md)のX座標ではなくY座標で指定する。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/balloon/descript-txt/vertical.md](descript/balloon/descript-txt/vertical.md)
- [descript/balloon/descript-txt/sstpmessage.xr.md](descript/balloon/descript-txt/sstpmessage.xr.md)

- 目次: descript/balloon/descript-txt/index.md

---

## onlinemarker.interval,待機時間

<!-- source: descript/balloon/descript-txt/onlinemarker.interval.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 500ミリ秒

**対応:** SSP 2.5.77

### 書式

`onlinemarker.interval,待機時間`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

オンライン表示のアニメーション表示切り替え間隔。負荷が必要以上に増えるのを避けるため、50ミリ秒未満は設定できない。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## onlinemarker.x,座標 \*1

<!-- source: descript/balloon/descript-txt/onlinemarker.x.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 不明

**対応:** Materia / SSP / CROW

### 書式

`onlinemarker.x,座標 \*1`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

オンライン表示のX座標。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## onlinemarker.y,座標 \*1

<!-- source: descript/balloon/descript-txt/onlinemarker.y.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 不明

**対応:** Materia / SSP / CROW

### 書式

`onlinemarker.y,座標 \*1`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

オンライン表示のY座標。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## sstpmessage.font.name,フォント名

<!-- source: descript/balloon/descript-txt/sstpmessage.font.name.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** ＭＳ ゴシック

**対応:** Materia / SSP / CROW

### 書式

`sstpmessage.font.name,フォント名`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

SSTPメッセージに使用するフォント。デフォルトはＭＳ ゴシック。<br />
フォント名には、バルーンのフォルダに置いたフォントファイルも指定可能（SSPのみ）。<br />
カンマ区切りでフォント名を複数指定可で、書いた順＝優先度順で自動的にインストールされている中から選択する（SSPのみ）。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## sstpmessage.font.height,サイズ

<!-- source: descript/balloon/descript-txt/sstpmessage.font.height.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 10

**対応:** Materia / SSP / CROW

### 書式

`sstpmessage.font.height,サイズ`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

SSTPメッセージの高さ方向の大きさ(単位はピクセル：ポイントではない)。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## sstpmessage.font.color.r,数値

<!-- source: descript/balloon/descript-txt/sstpmessage.font.color.r.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 0

**対応:** Materia / SSP / CROW

### 書式

`sstpmessage.font.color.r,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

SSTPメッセージフォント色赤(0～255)

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## sstpmessage.font.color.g,数値

<!-- source: descript/balloon/descript-txt/sstpmessage.font.color.g.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 0

**対応:** Materia / SSP / CROW

### 書式

`sstpmessage.font.color.g,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

SSTPメッセージフォント色緑(0～255)

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## sstpmessage.font.color.b,数値

<!-- source: descript/balloon/descript-txt/sstpmessage.font.color.b.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 192

**対応:** Materia / SSP / CROW

### 書式

`sstpmessage.font.color.b,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

SSTPメッセージフォント色青(0～255)

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## number.font.name,フォント名

<!-- source: descript/balloon/descript-txt/number.font.name.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** ＭＳ ゴシック

**対応:** Materia / SSP / CROW

### 書式

`number.font.name,フォント名`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

カウンタ数値に使用するフォント。<br />
フォント名には、バルーンのフォルダに置いたフォントファイルも指定可能（SSPのみ）。<br />
カンマ区切りでフォント名を複数指定可で、書いた順＝優先度順で自動的にインストールされている中から選択する（SSPのみ）。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## number.font.height,数値

<!-- source: descript/balloon/descript-txt/number.font.height.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 10

**対応:** Materia / SSP / CROW

### 書式

`number.font.height,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

カウンタ数値の高さ方向の大きさ(単位はピクセル：ポイントではない)。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## number.font.color.r,数値

<!-- source: descript/balloon/descript-txt/number.font.color.r.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 0

**対応:** Materia / SSP / CROW

### 書式

`number.font.color.r,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

カウンタ数値のフォント色赤(0～255)

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## number.font.color.g,数値

<!-- source: descript/balloon/descript-txt/number.font.color.g.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 0

**対応:** Materia / SSP / CROW

### 書式

`number.font.color.g,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

カウンタ数値のフォント色緑(0～255)

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## number.font.color.b,数値

<!-- source: descript/balloon/descript-txt/number.font.color.b.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 0

**対応:** Materia / SSP / CROW

### 書式

`number.font.color.b,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

カウンタ数値のフォント色青(0～255)

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## number.x,座標 \*1

<!-- source: descript/balloon/descript-txt/number.x.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 不明

**対応:** SSP 2.8.83

### 書式

`number.x,座標 \*1`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

カウンタ数値のX座標。[number.xr](number.xr.md)と同じもので、左起点で書きたい場合のための別名。<br />
横書き（[vertical](vertical.md)が0）では数値の右端（＝数値が伸びていく先の端）を指す。縦書きでは数値が置かれる列の位置になり、数値が伸びていく先の端を決めるのは[number.yb](number.yb.md)のほうになる。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/balloon/descript-txt/number.xr.md](descript/balloon/descript-txt/number.xr.md)
- [descript/balloon/descript-txt/vertical.md](descript/balloon/descript-txt/vertical.md)
- [descript/balloon/descript-txt/number.yb.md](descript/balloon/descript-txt/number.yb.md)

- 目次: descript/balloon/descript-txt/index.md

---

## number.xr,座標 \*1

<!-- source: descript/balloon/descript-txt/number.xr.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 不明

**対応:** Materia / SSP / CROW

### 書式

`number.xr,座標 \*1`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

カウンタ数値のX座標。右起点。[number.x](number.x.md)と同じもの。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/balloon/descript-txt/number.x.md](descript/balloon/descript-txt/number.x.md)

- 目次: descript/balloon/descript-txt/index.md

---

## number.y,座標 \*1

<!-- source: descript/balloon/descript-txt/number.y.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 不明

**対応:** Materia / SSP / CROW

### 書式

`number.y,座標 \*1`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

カウンタ数値のY座標。<br />
横書き（[vertical](vertical.md)が0）では数値の上端を指す。縦書きでは数値の下端になる（縦書きの数値は下端を基準に上へ向かって伸びる）。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/balloon/descript-txt/vertical.md](descript/balloon/descript-txt/vertical.md)

- 目次: descript/balloon/descript-txt/index.md

---

## number.yb,座標 \*1

<!-- source: descript/balloon/descript-txt/number.yb.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 不明

**対応:** SSP 2.8.83

### 書式

`number.yb,座標 \*1`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

カウンタ数値のY座標。下起点。[number.y](number.y.md)と同じもので、縦書きで下端が基準になることを明示したい場合のための別名。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/balloon/descript-txt/number.y.md](descript/balloon/descript-txt/number.y.md)

- 目次: descript/balloon/descript-txt/index.md

---

## arrow0.x,座標 \*1

<!-- source: descript/balloon/descript-txt/arrow0.x.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 不明

**対応:** Materia / SSP / CROW

### 書式

`arrow0.x,座標 \*1`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

スクロールマーカ上矢印のX座標。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## arrow0.y,座標 \*1

<!-- source: descript/balloon/descript-txt/arrow0.y.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 不明

**対応:** Materia / SSP / CROW

### 書式

`arrow0.y,座標 \*1`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

スクロールマーカ上矢印のY座標。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## arrow1.x,座標 \*1

<!-- source: descript/balloon/descript-txt/arrow1.x.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 不明

**対応:** Materia / SSP / CROW

### 書式

`arrow1.x,座標 \*1`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

スクロールマーカ下矢印のX座標。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## arrow1.y,座標 \*1

<!-- source: descript/balloon/descript-txt/arrow1.y.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 不明

**対応:** Materia / SSP / CROW

### 書式

`arrow1.y,座標 \*1`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

スクロールマーカ下矢印のY座標。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## communicatebox.font.name,フォント名

<!-- source: descript/balloon/descript-txt/communicatebox.font.name.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** ＭＳ ゴシック

**対応:** SSP

### 書式

`communicatebox.font.name,フォント名`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

入力ボックスに使用するフォント。<br />
フォント名には、バルーンのフォルダに置いたフォントファイルも指定可能（SSPのみ）。<br />
カンマ区切りでフォント名を複数指定可で、書いた順＝優先度順で自動的にインストールされている中から選択する（SSPのみ）。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## communicatebox.font.color.r,数値

<!-- source: descript/balloon/descript-txt/communicatebox.font.color.r.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 0

**対応:** SSP 2.5.36

### 書式

`communicatebox.font.color.r,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

入力ボックスのフォント色赤(0～255)

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## communicatebox.font.color.g,数値

<!-- source: descript/balloon/descript-txt/communicatebox.font.color.g.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 0

**対応:** SSP 2.5.36

### 書式

`communicatebox.font.color.g,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

入力ボックスのフォント色緑(0～255)

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## communicatebox.font.color.b,数値

<!-- source: descript/balloon/descript-txt/communicatebox.font.color.b.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 0

**対応:** SSP 2.5.36

### 書式

`communicatebox.font.color.b,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

入力ボックスのフォント色青(0～255)

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## communicatebox.background.color.r,数値

<!-- source: descript/balloon/descript-txt/communicatebox.background.color.r.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 入力ボックスの画像の中心色

**対応:** SSP 2.6.39

### 書式

`communicatebox.background.color.r,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

入力ボックスの背景色赤(0～255)

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## communicatebox.background.color.g,数値

<!-- source: descript/balloon/descript-txt/communicatebox.background.color.g.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 入力ボックスの画像の中心色

**対応:** SSP 2.6.39

### 書式

`communicatebox.background.color.g,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

入力ボックスの背景色緑(0～255)

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## communicatebox.background.color.b,数値

<!-- source: descript/balloon/descript-txt/communicatebox.background.color.b.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 入力ボックスの画像の中心色

**対応:** SSP 2.6.39

### 書式

`communicatebox.background.color.b,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

入力ボックスの背景色青(0～255)

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## communicatebox.placeholder.color.r,数値

<!-- source: descript/balloon/descript-txt/communicatebox.placeholder.color.r.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 文字色を背景色へ寄せ、さらに彩度を落とした色

**対応:** SSP 2.9.10

### 書式

`communicatebox.placeholder.color.r,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

入力ボックスが空のときに薄く表示する案内文([--placeholder=](../../../list/sakura-script/open/bang-close-textareabox-ID.note.md))の文字色赤(0～255)

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/sakura-script/open/bang-close-textareabox-ID.note.md](list/sakura-script/open/bang-close-textareabox-ID.note.md)

- 目次: descript/balloon/descript-txt/index.md

---

## communicatebox.placeholder.color.g,数値

<!-- source: descript/balloon/descript-txt/communicatebox.placeholder.color.g.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 文字色を背景色へ寄せ、さらに彩度を落とした色

**対応:** SSP 2.9.10

### 書式

`communicatebox.placeholder.color.g,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

入力ボックスが空のときに薄く表示する案内文([--placeholder=](../../../list/sakura-script/open/bang-close-textareabox-ID.note.md))の文字色緑(0～255)

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/sakura-script/open/bang-close-textareabox-ID.note.md](list/sakura-script/open/bang-close-textareabox-ID.note.md)

- 目次: descript/balloon/descript-txt/index.md

---

## communicatebox.placeholder.color.b,数値

<!-- source: descript/balloon/descript-txt/communicatebox.placeholder.color.b.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 文字色を背景色へ寄せ、さらに彩度を落とした色

**対応:** SSP 2.9.10

### 書式

`communicatebox.placeholder.color.b,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

入力ボックスが空のときに薄く表示する案内文([--placeholder=](../../../list/sakura-script/open/bang-close-textareabox-ID.note.md))の文字色青(0～255)

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/sakura-script/open/bang-close-textareabox-ID.note.md](list/sakura-script/open/bang-close-textareabox-ID.note.md)

- 目次: descript/balloon/descript-txt/index.md

---

## communicatebox.x,座標

<!-- source: descript/balloon/descript-txt/communicatebox.x.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 不明

**対応:** Materia / SSP / CROW

### 書式

`communicatebox.x,座標`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

入力可能域始点のX座標。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## communicatebox.y,座標

<!-- source: descript/balloon/descript-txt/communicatebox.y.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 不明

**対応:** Materia / SSP / CROW

### 書式

`communicatebox.y,座標`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

入力可能域始点のY座標。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## communicatebox.width,サイズ

<!-- source: descript/balloon/descript-txt/communicatebox.width.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 不明

**対応:** Materia / SSP / CROW

### 書式

`communicatebox.width,サイズ`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

入力可能域の横幅。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## communicatebox.height,サイズ

<!-- source: descript/balloon/descript-txt/communicatebox.height.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 不明

**対応:** Materia / SSP / CROW

### 書式

`communicatebox.height,サイズ`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

入力可能域の縦幅。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## paint_transparent_region_black,数値

<!-- source: descript/balloon/descript-txt/paint_transparent_region_black.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 指定なし（pnaを透明度としている画像では1相当、[画像自体のアルファチャンネルを透明度としている画像](use_self_alpha.md)では0相当の動作になる）

**対応:** SSP

### 書式

`paint_transparent_region_black,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

画像の透過色（画像左上の色）になっているにも関わらず、透明度の値では透明でない領域の表示設定。<br />
0の場合は画像本来の色（透過色）を指定の透明度で表示する。<br />
1の場合は画像の色の替わりに黒で塗りつぶされてから指定の透明度で表示する。<br />
例えば0を指定した上で全面真っ白のpnaを用意した画像は、透過色なしで画像のまま表示される。<br />
この設定はバルーン全体の一括設定のみで、オーバーライドはできない。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/balloon/descript-txt/use_self_alpha.md](descript/balloon/descript-txt/use_self_alpha.md)

- 目次: descript/balloon/descript-txt/index.md

---

## use_self_alpha,値

<!-- source: descript/balloon/descript-txt/use_self_alpha.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 0

**対応:** SSP

### 書式

`use_self_alpha,値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

1またはtrueを指定した場合は、透明度のある画像（アルファチャンネル付きPNG）および.pnaのあるサーフェスはアルファチャンネルを参照して透明度として使用する。アルファチャンネルも.pnaも存在しない場合は画像左上の色をキー色とする従来挙動になる。<br />
fullを指定した場合は上記に加え、アルファチャンネルのないサーフェスも全て不透明として扱う（左上のキー色透過を行わない）。<br />
入力ボックス系のバルーンはuse_input_alphaも1にしないと半透明化できないため注意。<br />
この設定はバルーン全体の一括設定のみで、オーバーライドはできない。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## use_input_alpha,数値

<!-- source: descript/balloon/descript-txt/use_input_alpha.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 0

**対応:** SSP 2.5.40

### 書式

`use_input_alpha,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

数値が1だった場合は入力ボックス系のバルーンも半透明化する。ただし入力ボックスの枠は半透明にはできない。<br />
この設定はバルーン全体の一括設定のみで、オーバーライドはできない。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## overlay_outside_balloon,数値

<!-- source: descript/balloon/descript-txt/overlay_outside_balloon.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 0

**対応:** SSP 2.5.54

### 書式

`overlay_outside_balloon,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

数値が1だった場合は、オンライン表示・SSTPマーカー等の画像パーツをバルーンの外にも描画できるようにする。<br />
この設定はバルーン全体の一括設定のみで、オーバーライドはできない。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## windowposition.x,座標

<!-- source: descript/balloon/descript-txt/windowposition.x.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 0

**対応:** Materia / SSP / CROW

### 書式

`windowposition.x,座標`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

バルーンの基本位置からのx座標方向の位置調整。<br />
ピクセル単位で数値で指定するか、キーワードで指定する。<br />
数値指定の場合、**バルーンを左右どちらに出していても常に右方向が+**。シェルの[balloon.offsetx](../../shell/descript-txt/sakura.balloon.offsetx.md)と違い、右に出す時も符号が反転しないので注意。<br />
center(SSPのみ top でも同じ)でシェルの中央上に固定。<br />
bottom (SSPのみ)でシェルの中央下に固定。<br />
上記以外の文字列(left、right、free など)は受け付けず、0として扱われる。SSPではエラーログに警告を出す。<br />
またSSPに限り、descript.txtにも書ける。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell/descript-txt/sakura.balloon.offsetx.md](descript/shell/descript-txt/sakura.balloon.offsetx.md)

- 目次: descript/balloon/descript-txt/index.md

---

## windowposition.y,座標

<!-- source: descript/balloon/descript-txt/windowposition.y.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 0

**対応:** Materia / SSP / CROW

### 書式

`windowposition.y,座標`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

バルーンの基本位置からのy座標方向の位置調整。<br />
ピクセル単位で数値で指定する。下が+で、上が-なので注意。

基本位置はwindowposition.xの指定によって変わる：<br />
center,top……バルーン下端とシェル画像の上端が接する位置<br />
bottom……バルーン上端とシェル画像の下端が接する位置<br />
数値指定……バルーンとシェル画像の上端が重なる位置

SSPに限り、descript.txtにも書ける。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## windowposition.limit,0/1

<!-- source: descript/balloon/descript-txt/windowposition.limit.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 1

**対応:** SSP 2.5.10

### 書式

`windowposition.limit,0/1`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

バルーンを強制的に画面内に維持するかどうか。1で維持、0で維持しない(画面から出そうでも無視)

SSPに限り、descript.txtにも書ける。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/descript-txt/index.md

---

## balloons\*s.txt/balloonk\*s.txt

<!-- source: descript/balloon/balloonsoption/balloons-s-txt-balloonk-s-txt.md -->
**分類:** 設定ファイル

**対応:** Materia / SSP / CROW

### 書式

`balloons\*s.txt/balloonk\*s.txt`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

## 概要

バルーンの各サーフェス（balloons0.png、balloonk0.png、...）や入力ボックスに対する個別設定ファイル。<br />
descript.txtでの設定を標準設定とし、こちらに同じ項目を設定すれば、設定した項目のみ上書きされる。

一つのサーフェスに対して一つ（例えばballoons0.pngに対してballoons0s.txt。ファイル名末尾のsに注意）用意できる。

基本的に全ての項目について設定できるが、バルーン全体に関する設定であるname、type、craftman、craftmanurl、id、homeurl、readmeについては設定不可（無意味）。<br />
また、シェル側サーフェスに対する表示位置の調整用にwindowposition.x、windowposition.yという設定が追加されている（SSPのみdescript.txt側でも設定可能）。

複数行入力ボックス用のballoonc5.png(SSP 2.9.10)では、balloonc5s.txtのcommunicatebox.x/y/width/heightが入力欄とその下端のボタン行を合わせた範囲になる。<br />
この範囲はdescript.txt側の値(1行の入力ボックス向け)を引き継がない。balloonc5s.txtで指定しなかった場合は、画像の四辺から8ピクセル内側の範囲になる。<br />
文字の大きさはballoonc5s.txtのfont.height(省略時はdescript.txtのfont.height)、書体と色はcommunicatebox.font.name/font.color/background.colorに従う。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/balloonsoption/index.md

---

## arrow.filename,ファイル名

<!-- source: descript/balloon/balloonsoption/arrow.filename.md -->
**カテゴリ:** balloons\*s.txt/balloonk\*s.txt/balloonc\*s.txt(個別指定)

**分類:** 設定ファイル

**既定値:** arrow / 個別 : arrows,arrowk,arrowp\*def

**対応:** SSP 2.5.51

### 書式

`arrow.filename,ファイル名`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

スクロール用の矢印の画像ファイル名を指定する。拡張子は不要。<br />
例えばarrowと設定すると、arrow0(上)・arrow1(下)を自動的に読み込む。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/balloonsoption/index.md

---

## sstpmarker.filename,ファイル名

<!-- source: descript/balloon/balloonsoption/sstpmarker.filename.md -->
**カテゴリ:** balloons\*s.txt/balloonk\*s.txt/balloonc\*s.txt(個別指定)

**分類:** 設定ファイル

**既定値:** sstpまたはsstp_new / 個別 : sstp_news,sstp_newk,sstp_newp\*def

**対応:** SSP 2.5.51

### 書式

`sstpmarker.filename,ファイル名`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

SSTPマーカーの画像ファイル名を指定する。拡張子は不要。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/balloonsoption/index.md

---

## marker.filename,ファイル名

<!-- source: descript/balloon/balloonsoption/marker.filename.md -->
**カテゴリ:** balloons\*s.txt/balloonk\*s.txt/balloonc\*s.txt(個別指定)

**分類:** 設定ファイル

**既定値:** marker / 個別 : markers,markerk,markerp\*def

**対応:** SSP 2.5.51

### 書式

`marker.filename,ファイル名`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

`\![*]`タグで表示する画像ファイル名を指定する。拡張子は不要。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/balloonsoption/index.md

---

## onlinemarker.filename,ファイル名

<!-- source: descript/balloon/balloonsoption/onlinemarker.filename.md -->
**カテゴリ:** balloons\*s.txt/balloonk\*s.txt/balloonc\*s.txt(個別指定)

**分類:** 設定ファイル

**既定値:** online / 個別 : onlines,onlinek,onlinep\*def

**対応:** SSP 2.5.51

### 書式

`onlinemarker.filename,ファイル名`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

オンライン表示の画像ファイル名を指定する。拡張子は不要。<br />
例えばonlineと設定すると、online0・online1・online2…の順に画像を読み込み、オンライン中にアニメーション表示する。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/balloonsoption/index.md

---

## clickwaitmarker.filename,ファイル名

<!-- source: descript/balloon/balloonsoption/clickwaitmarker.filename.md -->
**カテゴリ:** balloons\*s.txt/balloonk\*s.txt/balloonc\*s.txt(個別指定)

**分類:** 設定ファイル

**既定値:** clickwait / 個別 : clickwaits,clickwaitk,clickwaitp\*def

**対応:** SSP 2.5.54

### 書式

`clickwaitmarker.filename,ファイル名`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

クリック待ち表示の画像ファイル名を指定する。拡張子は不要。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/balloonsoption/index.md

---

## recommended.ghost,ゴースト名

<!-- source: descript/balloon/recommended-ghost/recommended.ghost.md -->
**カテゴリ:** descript.txt - 推奨ゴースト

**分類:** 設定ファイル

**既定値:** 指定なし

**対応:** SSP 2.4

### 書式

`recommended.ghost,ゴースト名`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

推奨使用ゴースト名。これ以外で使おうとすると強い内容の警告が出る。<br />
\[SSP 2.9.35\] ゴースト名の代わりに、ゴーストの[UUID](../../../list/propertysystem/property-system/general-property/uuid.md)も書ける。警告の判定もUUIDの指定に従う(警告に出す推奨ゴーストの一覧では、UUIDで書かれたものも、見つかればゴースト名で表示される)。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/propertysystem/property-system/general-property/uuid.md](list/propertysystem/property-system/general-property/uuid.md)

- 目次: descript/balloon/recommended-ghost/index.md

---

## recommended.ghost.path,パス

<!-- source: descript/balloon/recommended-ghost/recommended.ghost.path.md -->
**カテゴリ:** descript.txt - 推奨ゴースト

**分類:** 設定ファイル

**既定値:** 指定なし

**対応:** SSP 2.4

### 書式

`recommended.ghost.path,パス`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

推奨使用ゴーストの相対パス。これ以外で使おうとすると強い内容の警告が出る。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/recommended-ghost/index.md

---

## 推奨の意味

<!-- source: descript/balloon/recommended-ghost/caption_recommended.md -->
**分類:** 設定ファイル

### 書式

`推奨の意味`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

上記の定義を書く時には、指定するバルーンが、形状・画像などの面で特定のゴースト向けに*極端に特化*して作られていることを示すものであり、特定のゴーストのアンインストール時に一緒に削除するかどうか問い合わせが出るほどである。<br />
言い換えれば、少しでも他のゴーストで使用できる可能性がある設計であるなら、指定しないことを強くおすすめする。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/balloon/recommended-ghost/index.md

---

## descript.txt（Pluginの）

<!-- source: descript/plugin/descript-txt/introduction_descript.txt.md -->
**分類:** 設定ファイル

### 書式

`descript.txt（Pluginの）`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

## 概要

プラグインの基本設定ファイル。

### 使用例

```
charset,Shift_JIS
name,ダミープラグ
id,21AC84B0-6B1F-11E4-9803-0800200C9A66
filename,rei.dll
```

name、id、filenameは必須。

なお、\\や%で始まる文字列はさくらスクリプトや環境変数のタグと見なされ、セキュリティ上のリスクから破棄される。もし単なる文字としてそれらを含めたい場合は、\\\\や\\%などとしてエスケープする必要がある。

### 関連項目

- 目次: descript/plugin/descript-txt/index.md

---

## charset,文字コード

<!-- source: descript/plugin/descript-txt/charset.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** (OSの標準設定またはSSP-\>国際化-\>省略時の文字コード-\>テキスト定義)

**対応:** SSP / CROW

### 書式

`charset,文字コード`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

使用する文字コード。旧い環境との互換性を考慮する場合はShift_JIS、それ以外はUTF-8を推奨。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/plugin/descript-txt/index.md

---

## name,プラグイン名

<!-- source: descript/plugin/descript-txt/name.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 省略不可

**対応:** Materia / SSP / CROW

### 書式

`name,プラグイン名`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

そのプラグインの名前。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/plugin/descript-txt/index.md

---

## id,ID

<!-- source: descript/plugin/descript-txt/id.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 省略不可

**対応:** Materia / SSP / CROW

### 書式

`id,ID`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

そのプラグインのIDとなる、極力重複可能性の低い文字列。<br />
文字列は1バイト文字のみで構成される63バイトまでのもの。通常GUID/UUIDと呼ばれるものを使う。<br />
一度決定したら変更してはならない。<br />
IDの一致は、たとえ別名のプラグインであっても互換性があることを示す。<br />
<br />
※生成方法[http://www.famkruithof.net/uuid/uuidgen](http://www.famkruithof.net/uuid/uuidgen)。<br />
またはそれなりに開発環境が揃っていれば、guidgen.exeのRegistry Formatが利用可能。<br />
[ツール](http://ssp.shillest.net/docs/guid.zip)も配布されている。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/plugin/descript-txt/index.md

---

## filename,dll

<!-- source: descript/plugin/descript-txt/filename.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 省略不可

**対応:** Materia / SSP / CROW

### 書式

`filename,dll`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

pluginの実体となるdllのパス。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/plugin/descript-txt/index.md

---

## type,種別

<!-- source: descript/plugin/descript-txt/type.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 値なし

**対応:** Materia / SSP / CROW

### 書式

`type,種別`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

ファイルセットの種別。プラグインの場合はplugin。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/plugin/descript-txt/index.md

---

## craftman,作者名

<!-- source: descript/plugin/descript-txt/craftman.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 値なし

**対応:** Materia / SSP / CROW

### 書式

`craftman,作者名`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

そのプラグインの作者名。半角英数のみ。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/plugin/descript-txt/index.md

---

## craftmanw,作者名

<!-- source: descript/plugin/descript-txt/craftmanw.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 値なし

**対応:** Materia / SSP / CROW

### 書式

`craftmanw,作者名`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

そのプラグインの作者名。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/plugin/descript-txt/index.md

---

## craftmanurl,URL

<!-- source: descript/plugin/descript-txt/craftmanurl.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 値なし

**対応:** Materia / SSP / CROW

### 書式

`craftmanurl,URL`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

プラグイン作者のURL。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/plugin/descript-txt/index.md

---

## homeurl,URL

<!-- source: descript/plugin/descript-txt/homeurl.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 値なし

**対応:** SSP

### 書式

`homeurl,URL`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

ネットワーク更新用のURL。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/plugin/descript-txt/index.md

---

## readme,ファイル名

<!-- source: descript/plugin/descript-txt/readme.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** readme.txt

**対応:** SSP

### 書式

`readme,ファイル名`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

インストール時に開かれるプラグインの説明テキストファイル名。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/plugin/descript-txt/index.md

---

## readme.charset,文字コード

<!-- source: descript/plugin/descript-txt/readme.charset.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** (OSの標準設定またはSSP-\>国際化-\>省略時の文字コード-\>readme)

**対応:** SSP 2.5.10

### 書式

`readme.charset,文字コード`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

説明テキストファイルの文字コード。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/plugin/descript-txt/index.md

---

## secondchangeinterval,秒数

<!-- source: descript/plugin/descript-txt/secondchangeinterval.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 1

**対応:** Materia / SSP / CROW

### 書式

`secondchangeinterval,秒数`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

PLUGIN Event [OnSecondChange](../../../list/plugin-event/plugin-event/OnSecondChange.md)を通知する間隔（秒）。<br />
0で通知されなくなる。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/plugin-event/plugin-event/OnSecondChange.md](list/plugin-event/plugin-event/OnSecondChange.md)

- 目次: descript/plugin/descript-txt/index.md

---

## otherghosttalk,オプション

<!-- source: descript/plugin/descript-txt/otherghosttalk.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** false

**対応:** SSP

### 書式

`otherghosttalk,オプション`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

PLUGIN Event [OnOtherGhostTalk](../../../list/plugin-event/plugin-event/OnOtherGhostTalk.md)を通知する設定。

- **false**: 通知しない
- **0**: 通知しない
- **true**: 直後通知(喋り終わった直後に通知)
- **1**: 直後通知
- **after**: 直後通知
- **before**: 直前通知(喋る直前に通知)

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/plugin-event/plugin-event/OnOtherGhostTalk.md](list/plugin-event/plugin-event/OnOtherGhostTalk.md)

- 目次: descript/plugin/descript-txt/index.md

---

## descript.txt（Headlineの）

<!-- source: descript/headline/descript-txt/introduction_descript.txt.md -->
**分類:** 設定ファイル

### 書式

`descript.txt（Headlineの）`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

## 概要

ヘッドラインセンサの基本設定ファイル。

### 使用例

```
charset,Shift_JIS
name,ダミーサイト
dllname,dummy.dll
url,http://ほげほげ/hoge.html
openurl,http://ほげほげ/spec/
```

name、dllname、url、openurlは必須。

なお、\\や%で始まる文字列はさくらスクリプトや環境変数のタグと見なされ、セキュリティ上のリスクから破棄される。もし単なる文字としてそれらを含めたい場合は、\\\\や\\%などとしてエスケープする必要がある。

### 関連項目

- 目次: descript/headline/descript-txt/index.md

---

## charset,文字コード

<!-- source: descript/headline/descript-txt/charset.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** (OSの標準設定またはSSP-\>国際化-\>省略時の文字コード-\>テキスト定義)

**対応:** SSP / CROW

### 書式

`charset,文字コード`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

表示する文字コード。旧い環境との互換性を考慮する場合はShift_JIS、それ以外はUTF-8を推奨。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/headline/descript-txt/index.md

---

## name,ヘッドライン名

<!-- source: descript/headline/descript-txt/name.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 省略不可

**対応:** Materia / SSP / CROW

### 書式

`name,ヘッドライン名`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

そのヘッドラインの名前。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/headline/descript-txt/index.md

---

## dllname,ファイル名

<!-- source: descript/headline/descript-txt/dllname.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 省略不可

**対応:** Materia / SSP / CROW

### 書式

`dllname,ファイル名`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

headlineの実体となるdllのパス。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/headline/descript-txt/index.md

---

## url,URL

<!-- source: descript/headline/descript-txt/url.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 省略不可

**対応:** Materia / SSP / CROW

### 書式

`url,URL`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

ヘッドライン読込先URL。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/headline/descript-txt/index.md

---

## openurl,URL

<!-- source: descript/headline/descript-txt/openurl.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 省略不可

**対応:** Materia / SSP / CROW

### 書式

`openurl,URL`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

サイトにジャンプする際に実際にオープンされる URL。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/headline/descript-txt/index.md

---

## homeurl,URL

<!-- source: descript/headline/descript-txt/homeurl.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 値なし

**対応:** SSP

### 書式

`homeurl,URL`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

ネットワーク更新用のURL。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/headline/descript-txt/index.md

---

## readme,ファイル名

<!-- source: descript/headline/descript-txt/readme.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** readme.txt

**対応:** SSP

### 書式

`readme,ファイル名`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

インストール時に開かれるヘッドラインの説明テキストファイル名。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/headline/descript-txt/index.md

---

## readme.charset,文字コード

<!-- source: descript/headline/descript-txt/readme.charset.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** (OSの標準設定またはSSP-\>国際化-\>省略時の文字コード-\>readme)

**対応:** SSP 2.5.10

### 書式

`readme.charset,文字コード`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

説明テキストファイルの文字コード。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/headline/descript-txt/index.md

---

## alwaysdisplay,数値

<!-- source: descript/headline/descript-txt/alwaysdisplay.md -->
**カテゴリ:** descript.txt

**分類:** 設定ファイル

**既定値:** 0

**対応:** SSP

### 書式

`alwaysdisplay,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

1と書くと、常にno updateにならずに表示する内容があるものとして扱う。<br />
*デバッグ用機能*であり、配布時の消し忘れに注意。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/headline/descript-txt/index.md

---

## install.txt

<!-- source: descript/install/install-txt/introduction_install.txt.md -->
**分類:** 設定ファイル

### 書式

`install.txt`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

## 概要

[ファイル構成「インストール」](../../../manual/install.md)のページも参考に。

ゴースト、バルーン、シェル他の伺か/SSPコンテンツアーカイブ（.narなど）のインストール設定ファイル。 全てのアーカイブは解凍して手動でインストールする事もできるが、適切に設定されたinstall.txtの存在によって、インストーラ機能が有効になり、アーカイブのD&Dなどの簡易な手段でのインストールが可能となる。

### 使用例

ゴーストの場合（バルーンやプラグインもtype部分を変えるだけでほぼ同じ）

```
charset,Shift_JIS
name,凡例さん
type,ghost
directory,example
```

追加シェルの場合

```
charset,Shift_JIS
name,凡例さんアルティメットフォーム
type,shell
directory,ultimate
accept,凡例さん
```

ゴーストのサプリメント（追加ファイル）の場合

```
charset,Shift_JIS
name,凡例さん猫化パッチ
type,supplement
accept,凡例さん
```

ゴーストにバルーンを同梱する場合

```
charset,Shift_JIS
name,凡例さん
type,ghost
directory,example
balloon.directory,example_balloon
balloon.source.directory,balloon
```

※SSPのみ　複数インストール用パッケージの場合の最上位に置くもの<br />
（同梱する各内容に置くinstall.txtは普通どおりの記述でよい）

```
charset,Shift_JIS
name,凡例さんファミリー一括入居パッケージ
type,package
```

charset指定は必ず1行目で行う（Shift_JISの場合省略可）。

name、typeは必須。directoryもtypeがsupplementかpackage以外の場合は必須。<br />
それ以外の項目は、必要に応じて指定する。

追加シェルやサプリメントの場合、想定外のゴーストにインストールされる事を避けるためにaccept指定が利用できる。<br />
特にサプリメントは予期せぬファイルの上書き破損事故の危険性があるためほぼ必須。<br />
accept指定に用いるのはゴースト名ではなく*本体側名*であることに注意。

SSPでは、バルーンやプラグインをゴーストかシェルに同梱させる場合、\*.directoryを利用する。<br />
詳しくは[「同時インストール」](introduction_install_multi.md)を参照。

なおnameは主に、[インストール系SHIORI Event](../../../list/shiori-event/install/OnInstallComplete.md)のReferenceでの通知内容に用いられる。<br />
ゴーストによってはこの情報を利用して、インストールされた直後の対象へ切り替えを実行できるような機能を備えている場合があるが、descript.txtにある実際のゴーストのnameとinstall.txtでの表記が異なると、その切り替えが正常に働かなくなるので注意。

### 関連項目

- [manual/install.md](manual/install.md)
- [descript/install/install-txt/introduction_install_multi.md](descript/install/install-txt/introduction_install_multi.md)
- [list/shiori-event/install/OnInstallComplete.md](list/shiori-event/install/OnInstallComplete.md)

- 目次: descript/install/install-txt/index.md

---

## 同時インストール

<!-- source: descript/install/install-txt/introduction_install_multi.md -->
**分類:** 設定ファイル

### 書式

`同時インストール`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

## 概要

SSPでは、ゴーストやシェルのアーカイブにバルーンなどを同梱して、まとめてインストールさせる事ができる。<br />
同梱する内容は「\*.」で始まるエントリで指定し、\*の部分には同梱する内容の種別が入る。

\*に書けるのは下記の5種類。

- **balloon**: バルーン
- **headline**: ヘッドラインセンサ
- **plugin**: プラグイン
- **calendar.skin**: カレンダーの外見ファイル
- **calendar.plugin**: カレンダーのスケジュールセンサ

[type](type.md)での表記と異なり、カレンダー系は*ドット区切り*である事に注意（calendar skinではなくcalendar.skin）。

アーカイブ自身の[type](type.md)を問わず機能するが、実用上はtypeが*ghost*か*shell*のアーカイブで用いる。

## 複数同梱する場合の番号の付け方

同じ種別のものを複数同梱する場合は、\*の部分を balloon0、balloon1、… のように、種別の後ろへ0始まりの番号を付けて並べる。（SSP 2.7.00以降）

探索は*無印→0→1→2…*の順に行われ、*見つからない番号が出た時点で打ち切られる*。<br />
そのため*欠番を作ってはいけない*。例えばballoon0とballoon2だけを書いた場合、balloon1が無い時点で打ち切られるため、balloon2は読まれない。

無印と0は別のものとして扱われる。balloonとballoon0を両方書けば、バルーンが2個インストールされる。

[\*.directory](star-.directory.md)、[\*.source.directory](star-.source.directory.md)、[\*.refresh](star-.refresh.md)、[\*.refreshundeletemask](star-.refreshundeletemask.md)は、いずれも番号ごとに独立して指定できる。

なお、ゴーストやシェルに*紐づくバルーンとして設定されるのは最初の1個だけ*である。<br />
2個目以降はインストールされるだけで、そのゴーストの標準バルーンにはならない。

### 使用例

ゴーストにバルーン2個とプラグイン1個を同梱する場合

```
charset,Shift_JIS
name,凡例さん
type,ghost
directory,example
balloon0.directory,example_balloon
balloon0.source.directory,balloon_normal
balloon1.directory,example_balloon_ex
balloon1.source.directory,balloon_special
plugin0.directory,example_plugin
```

### 関連項目

- [descript/install/install-txt/type.md](descript/install/install-txt/type.md)
- [descript/install/install-txt/star-.directory.md](descript/install/install-txt/star-.directory.md)
- [descript/install/install-txt/star-.source.directory.md](descript/install/install-txt/star-.source.directory.md)
- [descript/install/install-txt/star-.refresh.md](descript/install/install-txt/star-.refresh.md)
- [descript/install/install-txt/star-.refreshundeletemask.md](descript/install/install-txt/star-.refreshundeletemask.md)

- 目次: descript/install/install-txt/index.md

---

## charset,文字コード

<!-- source: descript/install/install-txt/charset.md -->
**カテゴリ:** install.txt

**分類:** 設定ファイル

**既定値:** (OSの標準設定またはSSP-\>国際化-\>省略時の文字コード-\>テキスト定義)

**対応:** SSP / CROW

### 書式

`charset,文字コード`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

表示する文字コード。旧い環境との互換性を考慮する場合はShift_JIS、それ以外はUTF-8を推奨。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/install/install-txt/index.md

---

## name,オブジェクト名

<!-- source: descript/install/install-txt/name.md -->
**カテゴリ:** install.txt

**分類:** 設定ファイル

**既定値:** 省略不可

**対応:** Materia / SSP / CROW

### 書式

`name,オブジェクト名`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

そのオブジェクトの名前。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/install/install-txt/index.md

---

## type,種別

<!-- source: descript/install/install-txt/type.md -->
**カテゴリ:** install.txt

**分類:** 設定ファイル

**既定値:** 省略不可

**対応:** Materia / SSP / CROW

### 書式

`type,種別`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

アーカイブの内容の種別。種類は下記の通り。

- **ghost**: ゴースト
- **shell**: ゴーストへの追加シェル
- **supplement**: ゴーストへの追加ファイル
- **balloon**: バルーン
- **plugin**: プラグイン
- **headline**: ヘッドラインセンサ
- **language**: （SSPのみ）言語パック
- **calendar skin**: （SSPのみ）カレンダーの外見ファイル
- **calendar plugin**: （SSPのみ）カレンダーのスケジュールセンサ
- **package**: （SSPのみ）複数インストール用パッケージ

\[旧仕様\](SSPのみ) calendar のみを書くと calendar skin と同等の扱いになる。<br />
calendar pluginが無かった時代の互換用途であり、現在は書いてはいけない。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/install/install-txt/index.md

---

## accept,本体側名

<!-- source: descript/install/install-txt/accept.md -->
**カテゴリ:** install.txt

**分類:** 設定ファイル

**既定値:** 挙動なし

**対応:** Materia / SSP / CROW

### 書式

`accept,本体側名`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

アーカイブを受け取ることができるゴーストの*本体側の*名前（＝`\0`名,sakura名）。<br />
もしくはゴースト側descript.txtの[install.accept](../../ghost/descript-txt/install.accept.md)に設定してある名前でも可。<br />
追加シェルや追加ファイル（supplement）など、特定ゴーストに渡す内容では必ず用いる。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/ghost/descript-txt/install.accept.md](descript/ghost/descript-txt/install.accept.md)

- 目次: descript/install/install-txt/index.md

---

## directory,ディレクトリ名

<!-- source: descript/install/install-txt/directory.md -->
**カテゴリ:** install.txt

**分類:** 設定ファイル

**既定値:** 省略不可/type,packageの場合のみ不要。

**対応:** Materia / SSP / CROW

### 書式

`directory,ディレクトリ名`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

そのアーカイブインストール後のディレクトリ名。半角英数推奨。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/install/install-txt/index.md

---

## bootghost,ディレクトリ名

<!-- source: descript/install/install-txt/bootghost.md -->
**カテゴリ:** install.txt

**分類:** 設定ファイル

**対応:** SSP 2.7.52

### 書式

`bootghost,ディレクトリ名`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

type,packageのみ有効。[initial_install.nar](../../../dev/nar.md#initial_installnarによるサイレントインストールについて)またはnar関連付けからSSPを起動した際に、起動すべきゴーストのディレクトリ名を指定する。

### 使用例

原稿に記述例はありません。

### 関連項目

- [dev/nar.md](dev/nar.md)

- 目次: descript/install/install-txt/index.md

---

## refresh,数値

<!-- source: descript/install/install-txt/refresh.md -->
**カテゴリ:** install.txt

**分類:** 設定ファイル

**既定値:** 1以外の任意値（refresh無効）

**対応:** Materia / SSP / CROW

### 書式

`refresh,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

数値に1をセットすると同じディレクトリのファイルを全て消去してからインストールする。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/install/install-txt/index.md

---

## refreshundeletemask,ファイル名1:ファイル名2...

<!-- source: descript/install/install-txt/refreshundeletemask.md -->
**カテゴリ:** install.txt

**分類:** 設定ファイル

**既定値:** 挙動なし

**対応:** Materia / SSP / CROW

### 書式

`refreshundeletemask,ファイル名1:ファイル名2...`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

refreshの消去から除外するファイル名。<br />
複数ある場合はコロン「:」で区切る。<br />
パス指定不可。全てのディレクトリの指定したファイル名のファイルが除外される。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/install/install-txt/index.md

---

## \*.directory,ディレクトリ名

<!-- source: descript/install/install-txt/star-.directory.md -->
**カテゴリ:** install.txt

**分類:** 設定ファイル

**既定値:** 挙動なし

**対応:** SSP

### 書式

`\*.directory,ディレクトリ名`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

同時インストールする内容のインストール後のディレクトリ名。半角英数推奨。<br />
\*部分の書き方と、同じ種別を複数同梱する場合の番号の付け方は[「同時インストール」](introduction_install_multi.md)を参照。<br />
ここに指定できるのは*1階層のディレクトリ名だけ*で、パス区切りは使えない（「\_」に置換される）。<br />
アーカイブ自身の[type](type.md)を問わず機能するが、実用上はtypeが*ghost*か*shell*のアーカイブで用いる。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/install/install-txt/introduction_install_multi.md](descript/install/install-txt/introduction_install_multi.md)
- [descript/install/install-txt/type.md](descript/install/install-txt/type.md)

- 目次: descript/install/install-txt/index.md

---

## \*.source.directory,ディレクトリ名

<!-- source: descript/install/install-txt/star-.source.directory.md -->
**カテゴリ:** install.txt

**分類:** 設定ファイル

**既定値:** \*.directoryで設定したディレクトリ名

**対応:** SSP

### 書式

`\*.source.directory,ディレクトリ名`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

同時にインストールする内容のアーカイブ内でのディレクトリ名。半角英数推奨。<br />
同時にインストールする内容の、設置後のディレクトリ名とアーカイブ内でのディレクトリ名が一致しない場合に設定。<br />
番号付き（balloon0.source.directoryなど）も同様に指定できる。

SSP 2.9.00以降は、extra\\bal1 のようにアーカイブ内の階層を辿る相対パスも指定できる。<br />
区切りは「\\」「/」のどちらでもよい。「..」による上位階層への参照はできない（取り除かれる）。<br />
2.9.00未満では区切りが「\_」に置換されるため、1階層のディレクトリ名しか指定できない。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/install/install-txt/index.md

---

## \*.refresh,数値

<!-- source: descript/install/install-txt/star-.refresh.md -->
**カテゴリ:** install.txt

**分類:** 設定ファイル

**既定値:** 1以外の任意値（refresh無効）

**対応:** SSP

### 書式

`\*.refresh,数値`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

同時にインストールする内容の[refresh](refresh.md)設定。<br />
番号付き（balloon0.refreshなど）も同様に指定できる。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/install/install-txt/refresh.md](descript/install/install-txt/refresh.md)

- 目次: descript/install/install-txt/index.md

---

## \*.refreshundeletemask,ファイル名1:ファイル名2...

<!-- source: descript/install/install-txt/star-.refreshundeletemask.md -->
**カテゴリ:** install.txt

**分類:** 設定ファイル

**既定値:** 挙動なし

**対応:** SSP

### 書式

`\*.refreshundeletemask,ファイル名1:ファイル名2...`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

同時にインストールする内容の[refreshundeletemask](refreshundeletemask.md)設定。<br />
番号付き（balloon0.refreshundeletemaskなど）も同様に指定できる。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/install/install-txt/refreshundeletemask.md](descript/install/install-txt/refreshundeletemask.md)

- 目次: descript/install/install-txt/index.md

---

## delete.txt

<!-- source: descript/install/delete.txt/introduction_delete.txt.md -->
**分類:** 設定ファイル

### 書式

`delete.txt`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

## 概要

[ファイル構成「ネットワーク更新」](../../../manual/update.md)のページも参考に。

クライアント（ユーザ）のファイルは、更新時にサーバ（作者）のファイルで上書きされるだけで、同期されるわけではない。<br />
つまり、一度クライアント側にダウンロード・作成されたファイルは、例えサーバ側で削除したとしても取り除く事ができない。<br />
従って、公開後に一度公開したファイルを削除する必要がある場合にはdelete.txtにそのファイルを記載しなければならない。<br />
なおdelete.txtは削除実行後も自動で削除されず、一度記載した内容は、変更しない限り永久に除外され続ける。

以下はSSPのみの仕様。

- **charset,(文字コード)**: ファイルの文字コードを指定する

### 使用例

```
ghost\master\ai.dtx
ghost\master\testdict\
shell\master\surface110.png
```

### 関連項目

- [manual/update.md](manual/update.md)

- 目次: descript/install/delete.txt/index.md

---

## 相対パス

<!-- source: descript/install/delete.txt/entry.md -->
**カテゴリ:** delete.txt

**分類:** 設定ファイル

**既定値:** 挙動なし

**対応:** Materia / SSP / CROW

### 書式

`相対パス`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

ネットワーク更新時に削除するファイルをゴーストのホームフォルダからの相対パスで列挙する。<br />
相対パスの階層は「\\」区切り。<br />
フォルダごとの指定も可能で、その場合は末尾を\\で終える。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/install/delete.txt/index.md

---

## developer_options.txt

<!-- source: descript/install/developer_options.txt/introduction_developeroptions.txt.md -->
**分類:** 設定ファイル

### 書式

`developer_options.txt`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

## 概要

[ファイル構成「ネットワーク更新」](../../../manual/update.md)・[ファイル構成「インストール」](../../../manual/install.md)のページも参考に。

SSPがアーカイブやネットワーク更新情報ファイルの作成時に、対象とするファイルにオプションを設定するためのもの。<br />
SSPにゴーストなどのパッケージのフォルダをD&Dすることで、アーカイブ（.nar）やupdateファイル（updates2.dau）を作成する機能があるが、その機能の実行時に参照される。<br />
従って原則的には他のツール、「そだて」や「ゴースト配布系自動化システム」を使ってそれらのファイルを作成した場合は*全く無関係*なので注意。<br />
例外として、「さとりすと」のようにdeveloper_options.txtを読み取って利用する機能が実装されているものもある。

## 注意点

設定は一つの対象（ファイル・フォルダ）に対して*1行で行う*事に注意。例えば以下のような記述を行うと、*後ろ（下）で行っている設定だけが反映されて、nonarオプションが無効*になる。

```
ghost/master/profile/,nonar
ghost/master/profile/,noupdate
```

二つのオプションを指定する場合、正しくは先述の通り

```
ghost/master/profile/,nonar,noupdate
```

とする。

### 使用例

```
ghost/master/savedata.txt,noupdate
shell/old/,nonar
ghost/master/profile/,nonar,noupdate
```

### 関連項目

- [manual/update.md](manual/update.md)
- [manual/install.md](manual/install.md)

- 目次: descript/install/developer_options.txt/index.md

---

## 相対パス,オプション1,オプション2,...

<!-- source: descript/install/developer_options.txt/entry.md -->
**カテゴリ:** developer_options.txt

**分類:** 設定ファイル

**既定値:** 挙動なし

**対応:** SSP

### 書式

`相対パス,オプション1,オプション2,...`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

ゴーストのホームフォルダからの相対パスで指定したファイル・フォルダについて、カンマ区切りでオプションを指定する。<br />
相対パスの階層は「\\」でなく「/」で区切る。<br />
フォルダを指定する場合は、末尾に/を付ける。<br />
ワイルドカードとして\*と?を使用可能 (SSP 2.5.17より)<br />
オプションの内容は以下。

- **nonar**: nar作成時に対象をnarに含めない。
- **noupdate**: updates2.dau（updates.txt）作成時に対象を更新対象に含めない。

<br />
いずれもファイル作成時の制御であるため、*SSPや本ファイルを認識可能なアプリの機能でnar、更新ファイルを作成する場合*に限って有効である事に注意。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/install/developer_options.txt/index.md

---

## 自動的に除外される対象

<!-- source: descript/install/developer_options.txt/caption_ignore.md -->
**分類:** 設定ファイル

### 書式

`自動的に除外される対象`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

SSPがnar/updates2.dau(updates.txt)を作成する場合、developer_options.txtの指定がなくとも以下のファイル・フォルダは自動的に対象から除外される。

ファイル

- desktop.ini
- thumbs.db
- folder.htt
- mscreate.dir
- .DS_Store
- \_CATALOG.VIX

フォルダ

- profile/
- var/
- \_\_MACOSX/
- XtraStuf.mac/

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/install/developer_options.txt/index.md

---

## .narignore / .updateignore / .narinclude / .updateinclude

<!-- source: descript/install/narignore-updateignore-narinclude-updateinclude.md -->
**分類:** 設定ファイル

**対応:** SSP

### 書式

`.narignore / .updateignore / .narinclude / .updateinclude`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

## .narignore / .updateignore

developer_options.txtの記法より柔軟性をもたせるため、.gitignoreの記法をそのまま使えるようにしたものが、.narignore/.updateignoreである。

記法は [.gitignoreのマニュアル](https://git-scm.com/docs/gitignore/ja) を確認するか、LLM(テキスト生成AI)にやりたいことを質問して生成してもらうとよい。

ただし.gitignoreと異なり、サブディレクトリに置いても機能しない。ゴーストのルートディレクトリ直下に置いた場合のみ有効である。

伺か限定の特殊機能として、include:指定がある。たとえば<br />
include:.narignore<br />
と書くと、.narignoreファイルの内容をまるごとこの行の位置に挿入したかのように処理する。

include:に指定する相対パスは、ゴーストのルートディレクトリを基準とするのではなく、その行が書かれているファイル自身があるディレクトリを基準に解決される。読み込んだ先のファイルの中でさらにinclude:を書くこともでき、その場合の基準ディレクトリは「今読み込んだファイルのあるディレクトリ」へとその都度更新される(親から子、子から孫へと基準が移動していく)。

この再帰読み込みには上限があり、最大3階層まで辿れる。それを超える深さのinclude:は読み込みを拒否される。パスの区切り文字は / と \\ のどちらで書いてもよい。

例えばゴーストのルートディレクトリ直下の.narincludeにinclude:sub/extra.txtと書くと、sub/extra.txtを読み込む。そのextra.txt内でさらにinclude:foo.txtと書いた場合は、ゴーストのルートディレクトリではなく、extra.txtが置かれているsub/ディレクトリを基準に、sub/foo.txtを読み込む。


## .narinclude / .updateinclude

.narignore/.updateignoreのホワイトリスト版。ここに書いたものだけが更新ファイル/NARに格納される。<br />
サブディレクトリの扱いがgitignoreと異なり、たとえばshell/masterとだけ書いてshell/は書かなくても、親ディレクトリをきちんと含んで処理する。

また.narignore/.updateignoreと同様、.gitignoreと異なりサブディレクトリに置いても機能しない。ゴーストのルートディレクトリ直下に置いた場合のみ有効である。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/install/index.md

---

## 補足

<!-- source: descript/install/updates_def-txt/note-1.md -->
**分類:** 設定ファイル

### 書式

`補足`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

*\[旧仕様\]*であり、現在はdeveloper_options.txtで指定する。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/install/updates_def-txt/index.md

---

## 相対パス,ignore

<!-- source: descript/install/updates_def-txt/entry.md -->
**カテゴリ:** updates_def.txt

**分類:** 設定ファイル

**既定値:** 挙動なし

**対応:** SSP

### 書式

`相対パス,ignore`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

ゴーストのホームフォルダからの相対パスで指定したファイルについて、カンマ区切りでオプションを指定する。<br />
フォルダごとの指定は不可。<br />
ignoreオプションがあると、updates2.dau（updates.txt）作成時に対象を更新対象に含めない。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: descript/install/updates_def-txt/index.md

---

