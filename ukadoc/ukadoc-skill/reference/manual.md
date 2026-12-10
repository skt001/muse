# ファイル構成

出典: UKADOC project「UKADOC」 https://ukatech.shillest.net/ukadoc-spec/ (各ページの Markdown 原稿)。ライセンスは CC BY 4.0 https://creativecommons.org/licenses/by/4.0/deed.ja です。原著作者は UKADOC project です。

原稿範囲: `manual/`（8 項目）。項目は原稿の目次順です。各項目の末尾に原稿パスを示すコメントがあります。

## 全体の構成

<!-- source: manual/directory.md -->
**分類:** ファイル構成

### 書式

`全体の構成`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

## ゴーストとシェル

ゴーストの構成ファイルは、ベースウェア(SSP,materiaなど)のゴースト格納フォルダに配置される。

全てのゴーストは必ずひとつのmasterゴーストとmasterシェルを持つ必要がある。

シェルの立場から見ると、全てのシェルは必ずいずれか一つのゴーストに所属している。

従って両者のファイル構成は、下記のようにシェルがゴーストに含まれる形になる。

```filetree
+-(myghost)
　　+-ghost
　　　　+-master
　　　　　　+-descript.txt
　　　　　　+-shiori.dll
　　　　　　+-makoto.dll
　　　　　　+-updates2.dau
　　　　　　+-*.ico
　　　　　　+-*.cur
　　+-shell
　　　　+-master
　　　　　　+-descript.txt
　　　　　　+-surface*.png
　　　　　　+-surface*.pna
　　　　　　+-(element).png
　　　　　　+-(element).pna
　　　　　　+-surfaces.txt
　　　　　　+-makoto.dll (必要な時のみ)
　　　　　　+-menu_background.png
　　　　　　+-menu_foreground.png
　　　　　　+-menu_sidebar.png
　　　　　　+-readme.txt (必要な時のみ)
　　　　　　+-thumbnail.png
　　　　　　+-surfaces**.txt (SSPのみ）
　　　　　　+-surfacetable.txt (必要な時のみ)(SSPのみ)
　　　　　　+-alias.txt (必要な時のみ)(旧仕様）
　　　　+-(additional_shell)
　　+-delete.txt (必要な時のみ)
　　+-delete1.txt (delete[数字].txtも追加で認識できる)
　　+-developer_options.txt (必要な時のみ)(SSPのみ)
　　+-.narignore (必要な時のみ)(SSPのみ)
　　+-.updateignore (必要な時のみ)(SSPのみ)
　　+-.narinclude (必要な時のみ)(SSPのみ)
　　+-.updateinclude (必要な時のみ)(SSPのみ)
　　+-.ukagaka (必要な時のみ)
　　+-readme.txt または readme.md (必要な時のみ)
　　+-terms.txt または terms.md (必要な時のみ)
　　+-thumbnail.png
```

## バルーン

バルーンはゴーストごとでなく、一つのベースウェアの元に統括的に管理され、全ゴーストで共有される。

各バルーン構成ファイルはベースウェアのバルーン格納フォルダ以下に、下記のような形で配置される。

```filetree
+-(myballoon)
　　+-descript.txt
　　+-balloons*s.txt
　　+-balloonk*s.txt
　　+-readme.txt または readme.md (必要な時のみ)
　　+-terms.txt または terms.md (必要な時のみ)
　　+-balloons*.png
　　+-balloonk*.png
　　+-balloons*.pna （MATERIA不可）
　　+-balloonk*.pna （MATERIA不可）
　　+-balloonc*.png
　　+-online*.png
　　+-sstp.png
　　+-arrow*.png
　　+-thumbnail.png
　　+-ok_down.png/ok_up.png （SSPのみ）
　　+-cancel_down.png/cancel_up.png （SSPのみ）
　　+-mode_down.png/mode_up.png （SSPのみ）
　　+-sstp_new.png （SSPのみ）
　　+-marker.png （SSPのみ）
　　+-delete.txt (SSPのみ・必要な時のみ)
　　+-delete1.txt (delete[数字].txtも追加で認識できる)
```

- **(myghost)\\**: 各ゴーストホームディレクトリ（ルートフォルダ）。

  フォルダ名称は英数推奨。

- **(myghost)\\ghost\\**: ゴーストの内部動作用ファイルのフォルダ。

- **(myghost)\\ghost\\master\\**: ゴーストのデフォルトで使用されるフォルダ。

  現在はmasterしか使用されない（過去の設計の名残）。

ゴーストフォルダ内のファイル構成の詳細は「[ゴースト](ghost.md)」のページへ。

makoto.dllについては「[トランスレータ](translator.md)」のページへ。

- **(myghost)\\shell\\**: ゴーストのシェル（グラフィック表示用ファイル群）のフォルダを格納するフォルダ。

- **(myghost)\\shell\\master\\**: デフォルトシェルのフォルダ。必須。

- **(myghost)\\shell\\(additional_shell)\\**: 追加シェルのフォルダ。任意名（英数字推奨）。ファイル構成はmasterと同じ。

  いくつでも存在できる。存在するとオーナードローメニューなどから切替選択できる。

シェルフォルダ内のファイル構成の詳細は「[シェル](shell.md)」のページへ。

menu_background.png、menu_foreground.png、menu_sidebar.pngについては「[オーナードローメニュー](owner-draw-menu.md)」のページへ。

makoto.dllについては「[トランスレータ](translator.md)」のページへ。

- **(myghost)\\[delete.txt](../descript/install/delete.txt/index.md)**: ファイルの削除設定ファイル。

  詳細は[リンク先](../descript/install/delete.txt/index.md)を参照。

  省略可能。

- **(myghost)\\[developer_options.txt](../descript/install/developer_options.txt/index.md)**: SSP専用。narおよび更新ファイル作成機能の設定ファイル。

  詳細は[リンク先](../descript/install/developer_options.txt/index.md)を参照。

  省略可能。

- **(myghost)\\readme.txt または readme.md**: ゴースト全体のreadme。

  配布者や配布元など明記するのが一般的。

  1行目にcharset,UTF-8と書いておくか、BOMを含んでおけばShift JIS以外も使える。

  インストール時に開かれるほか、オーナードローメニューなどからも開ける。

  省略可能だが存在するのが望ましい。

  readme.txtの代わりにreadme.mdを使用することができ、その場合はMarkdown形式を解釈して文字サイズや表などの装飾つきで表示される。<br />
  画像埋込 `\![画像説明]`(画像パス) も解釈できるが、画像パスが相対パスで、ゴーストの中に実際にファイルが存在し、かつPNGかJPEGの場合のみ利用可能となる。

- **(myghost)\\terms.txt または terms.md**: 利用条件表示。NAR/ZIPファイルのインストール前にこの内容を表示するダイアログが出る。

  インストールを中断してダイアログ表示するので、どうしても必要な場合のみ入れること。

  readmeと同じく、1行目にcharset,UTF-8と書いておくか、BOMを含んでおけばShift JIS以外も使える。

  省略可能、かつ*不要なら省略することが望ましい*。

  readme.mdと同じ条件でterms.mdも利用可能。

- **(myghost)\\thumbnail.png**: メニューツリーでゴーストの選択時に表示されるサムネイル。

  使用可能な画像形式はpngもしくはjpg。

  pngをpnrにリネームすると画像左上の1ドット(座標0,0)と同色が透過される。

  省略可能。

- **(myghost)\\.ukagaka\\**: metainfoフォルダ。ゴーストの名前、作者、プレビュー画像、タグなどを、ゴーストを紹介するWebサイトや管理ツールが読める形で置く。書式は[metainfo-standard](https://ukatech.shillest.net/metainfo-standard/)で定められている。

  ベースウェアの動作には関係しない(SSPはmetainfoフォルダにアクセスしない)。<br />
  ネット上(GitHubなど)に置くだけでなく、ゴーストのNARとネットワーク更新にも含めることが推奨される。ネット上のmetainfoフォルダのURLは、`ghost\master\descript.txt`の[metainfo](../descript/ghost/descript-txt/metainfo.md)に書く。

  NARと更新ファイルに含めるときは、[.narignore / .updateignore / .narinclude / .updateinclude](../descript/install/narignore-updateignore-narinclude-updateinclude.md)や[developer_options.txt](../descript/install/developer_options.txt/index.md)で`.ukagaka`を除外していないかを確かめる。隠しファイルは[更新ファイルの生成](../spec/update-file/generation.md)で除外される。

  省略可能。

- **(myballoon)\\**: 各バルーンホームディレクトリ（ルートフォルダ）。

  フォルダ名称は英数推奨。

バルーンフォルダ内のファイル構成の詳細は「[バルーン](balloon.md)」のページへ。

### 使用例

原稿に記述例はありません。

### 関連項目

- [manual/ghost.md](manual/ghost.md)
- [manual/translator.md](manual/translator.md)
- [manual/shell.md](manual/shell.md)
- [manual/owner-draw-menu.md](manual/owner-draw-menu.md)
- [descript/ghost/descript-txt/metainfo.md](descript/ghost/descript-txt/metainfo.md)
- [descript/install/narignore-updateignore-narinclude-updateinclude.md](descript/install/narignore-updateignore-narinclude-updateinclude.md)
- [spec/update-file/generation.md](spec/update-file/generation.md)
- [manual/balloon.md](manual/balloon.md)

- 目次: manual/index.md

---

## ゴースト

<!-- source: manual/ghost.md -->
**分類:** ファイル構成

### 書式

`ゴースト`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

masterゴーストフォルダのファイルは以下の通り。

```filetree
+-(myghost)
　　+-ghost
　　　　+-master
　　　　　　+-descript.txt
　　　　　　+-shiori.dll
　　　　　　+-(saori).dll
　　　　　　+-makoto.dll
　　　　　　+-updates2.dau （旧仕様）
　　　　　　+-updates.txt （旧仕様）
　　　　　　+-*.ico
　　　　　　+-*.cur
　　　　　　+-thumbnail.png
　　　　　　+-ai0.png
　　　　　　+-ai0_dark.png
```

- **[descript.txt](../descript/ghost/index.md)**: ゴーストを識別するためのファイル。

  これがないと本体に認識されない。

  テキスト内の記載事項など詳細は[リンク先](../descript/ghost/index.md)を参照。

- **[updates2.dau](update.md)**

- **[updates.txt](update.md)**: 更新情報が記載されたファイル。

  この位置にあるのは旧仕様で、基本的にルート（(myghost)直下）にのみあればよい。

  詳しくは[リンク先](update.md)参照

- **shiori.dll**: ゴーストのコア。ほぼ必須。

  汎用SHIORIが多く出ているので通常はそれを使用する。

  ベースウェア（SSPなど）から送信されてくる[SHIORI Event](../list/shiori-event/index.md)（[補足説明](../memo/shiori-event.md)）を受けて、ゴーストの動作指示である[さくらスクリプト](../list/sakura-script/index.md)を構築してベースウェアに返却する役割を果たす。

  実際のトークの書き方など、ゴーストの中核部分の作り方は、SHIORIによって全く異なるので、各SHIORI側のドキュメントを参照。

- **(saori).dll**: SHIORIの機能拡張モジュール。

  基本的にはshiori.dllと同じ階層に置く。

  ただしSHIORIから呼び出す際に相対パスを指定することもできる。

  使用手順はSHIORI次第なので、SHIORI側のドキュメントを参照。

  このファイルは省略可能。

- **[makoto.dll](translator.md)**: トランスレート用のDLL。

  詳しくは[リンク先](translator.md)参照。[シェル側](shell.md)にも設置可能。

  このファイルは省略可能。

- **\*.ico**: アイコンファイル。

  32×32と16×16を使用することができる。

  アイコン化した時やゴーストエクスプローラなどで表示される。

  このファイルは省略可能。省略時はデフォルトアイコンが使用される。

- **\*.cur**: カーソルファイル。

  ゴーストに乗ったカーソルが指定されたカーソルになる。

  このファイルは省略可能。省略時は普段のカーソルのまま。

- **thumbnail.png**: メニューツリーでゴーストの選択時に表示されるサムネイル。

  使用可能な画像形式はpngもしくはjpg。

  pngをpnrにリネームすると画像左上の1ドット(座標0,0)と同色が透過される。

  このファイルは省略可能。

- **ai0.png / ai0_dark.png**: [AIグラフの説明](../descript/shell/descript-txt/shiori.logo.file.md)参照。

  このファイルは省略可能。

この他、「辞書」と呼ばれる文字列のリソースファイルなど、SHIORI（など）がdll外部にいくつかのファイルを備えることが一般的である（むしろゴースト製作者はそういったファイルを中心的に編集する場合も多い）。<br />
そうしたものの詳細については、利用する各SHIORIのドキュメントを参照すること。

### 使用例

原稿に記述例はありません。

### 関連項目

- [manual/update.md](manual/update.md)
- [memo/shiori-event.md](memo/shiori-event.md)
- [manual/translator.md](manual/translator.md)
- [manual/shell.md](manual/shell.md)
- [descript/shell/descript-txt/shiori.logo.file.md](descript/shell/descript-txt/shiori.logo.file.md)

- 目次: manual/index.md

---

## シェル

<!-- source: manual/shell.md -->
**分類:** ファイル構成

### 書式

`シェル`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

シェルフォルダのファイルは以下の通り。

```filetree
+-(myghost)
　　+-shell
　　　　+-master
　　　　　　+-descript.txt
　　　　　　+-readme.txt
　　　　　　+-surface*.png
　　　　　　+-surface*.pna
　　　　　　+-(element).png
　　　　　　+-(element).pna
　　　　　　+-surfaces.txt
　　　　　　+-surfaces**.txt （SSPのみ）
　　　　　　+-alias.txt（旧仕様）
　　　　　　+-thumbnail.png
　　　　　　+-makoto.dll
　　　　　　+-surfacetable.txt (SSPのみ)
　　　　　　+-menu_background.png
　　　　　　+-menu_foreground.png
　　　　　　+-menu_sidebar.png
```

※menu_background.png、menu_foreground.png、menu_sidebar.pngについては「[オーナードローメニュー](owner-draw-menu.md)」のページへ。

- **[descript.txt](../descript/shell/index.md)**: シェルを識別し、基本的な設定を行うためのファイル。

  テキスト内の記載事項は[リンク先](../descript/shell/index.md)を参照。

- **readme.txt**: シェル製作者が配布元などを記載するためのもの。

  省略可能だが、用意しておくと、インストール時やベースウェアのメニューなどから参照できる。

  特にゴースト作者とシェル作者が異なるような場合には、なるべく用意されることが望ましい。

- **surface\*.png**: サーフェスファイル。

  デスクトップに表示される絵。

  画像サイズ、色数に制限は無い。

  ファイル形式はPNG[※](shell.md#シェル)。

  画像左上の1ドット(座標0,0)と同色の領域は透過色（抜き色）とされ、表示上透過される。

  サーフェスの番号は[ある程度の標準的な割り振り](../descript/shell-surfaces/surface-brace/caption_standarddef.md)があるものの、基本的には自由。

  ただし、surface0とsurface10は必須（SSPの場合推奨だが必須ではない）とされる。

  そのためたとえキャラクター一人のゴーストであっても、surface10.pngとして単色塗りつぶしの画像を用意するなどの必要がある。

  サーフェス番号はベースウェアがMATERIA（embryo、本家の伺か）なら0～8192まで。

  その他のベースウェアは制限なし。

  SSP 2.7.38以降では、surface\*.pngにアニメGIF/APNG/WebPアニメを指定すると、SERIKO定義を書かなくてもアニメーションする。

- **surface\*.pna**: サーフェスのアルファチャンネル定義ファイル。

  グレースケール（黒：透明←→不透明：白）のpng画像の拡張子部分pnaにリネームしたもの。

  サーフェス番号と同じ番号のpnaファイルを置くことによってサーフェスの半透明化ができる。

  | ![](../assets/image/surface0_png1.jpg) | → | ![](../assets/image/surface0_pna.jpg) | → | ![](../assets/image/surface0_png2.jpg) |
  | --- | --- | --- | --- | --- |
  | surface0.png |  | surface0.pna |  | デスクトップの表示 |

  透過が完全でない場所は当たり判定が発生する。

  またWindows9xや非常に古いグラフィックボードなど、非対応環境ではpnaは無視される。

  なおSSPでは、[設定](../descript/shell/descript-txt/seriko.use_self_alpha.md)によりpng自体のアルファチャンネル（透明度情報）を使用するようにもできる。

- **(element).png**: [element](../descript/shell-surfaces/surface-brace/element-star.md)仕様によって、任意名のPNG画像[※](shell.md#シェル)をパーツとして合成し、一つのsurfaceとして扱う事ができる。そのためのパーツ用画像。

  ※(element)の部分を好きな名前に読み換えてよい。何枚でも使用可能で、当然なくてもよい。

  SSP 2.7.38以降では、surfaces.txtのelement定義にアニメGIF/APNG/WebPアニメを指定すると、SERIKO定義を書かなくてもアニメーションする。

  詳しくは後述の「surfaces.txt」も参照。

- **(element).pna**: 各element合成用パーツ画像ごとのpna。

- **[surfaces.txt](../descript/shell-surfaces/index.md)**: サーフェスのID割り当て、レイヤー合成、アニメーション、当たり判定などを定義するファイル。

  定義内容については[surfaces.txt](../descript/shell/index.md)参照。

  アニメーション、着せ替えについてはアニメーションを参照。

- **[surfaces\*\*.txt](../descript/shell-surfaces/index.md)**: SSP専用。

  \*\*には任意の文字列を与えてよい。

  2.01系以降でsurfaces2.txtの名前に対応し、任意の文字列がつけられるようになったのは2.2.57以降。

  機能は`surfaces.txt`と同じ。

  互換性を維持しつつSSP専用の機能を使うためのもの。

  このファイルは省略可能。必要な部分のみを追記する形でも問題ない。

- **[alias.txt](../descript/shell-surfaces/surface-alias-brace/caption_aliastxt.md)**: 旧仕様。sakura(kero).aliasブレスを記述するためのテキストファイル。

  現在はsurfaces.txtに機能が統合されている。

- **thumbnail.png**: メニューツリーでシェルの選択時に表示されるサムネイル。

  使用可能な画像形式はpngもしくはjpg。

  pngをpnrにリネームすると画像左上の1ドット(座標0,0)と同色が透過される。

  このファイルは省略可能。

- **[makoto.dll](translator.md)**: トランスレート機能を使うためのもの。

  [ゴースト側](ghost.md)に用意できるものと同じ。詳しくは[リンク先](translator.md)を参照。

  このファイルは省略可能。

- **[surfacetable.txt](../descript/shell-surfacetable/index.md)**: SSP専用。

  SSP開発用パレットの「サーフィステスト」機能や、そのほかのシェル作成支援ユーティリティでの利用を目的としたサーフェス内容の定義ファイル。

  詳しくは[リンク先](../descript/shell-surfacetable/index.md)を参照。

  このファイルは省略可能。

!!! tip "ヒント"

    - **[※1](shell.md#シェル),[※2](shell.md#シェル)**: SSPでは暗号化PNG(DAP/DDP/DFP/DGP)・GIF（非アニメ）・JPEG・BMPも使用可能だが、*非推奨*。

      過去互換の為読み込みは可能だが、今後追加される機能や仕様についてPNG以外の形式がサポートされる保証はない。

      また現時点でも、PNG以外の全形式で透明度仕様（pnaおよび[seriko.use_self_alpha](../descript/shell/descript-txt/seriko.use_self_alpha.md)）が利用不可であるし、JPEGについては圧縮によって色がずれやすいため透過色と相性が悪いという弊害もある。

### 使用例

原稿に記述例はありません。

### 関連項目

- [manual/owner-draw-menu.md](manual/owner-draw-menu.md)
- [descript/shell-surfaces/surface-brace/caption_standarddef.md](descript/shell-surfaces/surface-brace/caption_standarddef.md)
- [descript/shell/descript-txt/seriko.use_self_alpha.md](descript/shell/descript-txt/seriko.use_self_alpha.md)
- [descript/shell-surfaces/surface-brace/element-star.md](descript/shell-surfaces/surface-brace/element-star.md)
- [descript/shell-surfaces/surface-alias-brace/caption_aliastxt.md](descript/shell-surfaces/surface-alias-brace/caption_aliastxt.md)
- [manual/translator.md](manual/translator.md)
- [manual/ghost.md](manual/ghost.md)

- 目次: manual/index.md

---

## オーナードローメニュー

<!-- source: manual/owner-draw-menu.md -->
**分類:** ファイル構成

### 書式

`オーナードローメニュー`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

オーナードローメニュー（右クリックメニュー）に使用する画像ファイル類。

```filetree
+-(myghost)
　　+-shell
　　　　+-master
　　　　　　+-descript.txt
　　　　　　+-readme.txt
　　　　　　+-surface*.png
　　　　　　+-surface*.pna
　　　　　　+-(element).png
　　　　　　+-(element).pna
　　　　　　+-surfaces.txt
　　　　　　+-surfaces**.txt
　　　　　　+-alias.txt
　　　　　　+-thumbnail.png
　　　　　　+-makoto.dll
　　　　　　+-surfacetable.txt
　　　　　　+-menu_background.png
　　　　　　+-menu_foreground.png
　　　　　　+-menu_sidebar.png
```

実際には必ずしも上記位置にファイルがある必要はなく、フォルダ内などにあってもよい。

SHIORI Resourceによってオーナードローメニューの設定をする場合、ghost/master側にあった方が都合がよい（ghost/master基点の相対パスで指定するので）。

- **menu_background.png**: オーナードローメニューの背景画像。

  メニューの領域は画像ではなくメニューの大きさになる。

  省略可能（標準のメニュー表示になる）。

- **menu_foreground.png**: オーナードローメニューツリーのカーソル選択部分の画像。

  省略可能（標準のメニュー表示になる）。

- **menu_sidebar.png**: オーナードローメニューツリーの左側に追加できる画像。

  横幅のみ画像の幅となる。

  省略可能。

いずれも画像、文字色などの指定はシェルの[descript.txt](../descript/shell/index.md)または[SHIORI Resource](../list/shiori-resource/index.md)によって行う。

SHIORI Resourceで指定する場合は、キャラクターが入れ替わり制であったり、モード切替のような機能を持つゴーストで、その状態に応じてメニュー表示を変更するなどの仕掛けに使える。

shell側descript.txtとSHIORI Resourceの両方で指定した場合、SHIORI Resourceの方が優先される。

また、各画像のファイル名は必ずしも上例の通りにする必要は無い（任意名でよい）。

詳細は[オーナードローメニューの設定](../dev/ownerdraw.md)のページも参照。

メニューの画像が切れた部分はその端の色を単色で塗り潰す。

指定が無かった場合は一般的なポップアップになる。

### 使用例

原稿に記述例はありません。

### 関連項目

- [dev/ownerdraw.md](dev/ownerdraw.md)

- 目次: manual/index.md

---

## インストール

<!-- source: manual/install.md -->
**分類:** ファイル構成

### 書式

`インストール`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

配布用アーカイブの作成方法自体は「[配布用ファイルの作成](../dev/nar.md)」のページを参照。

ゴーストは一般的に`nar`という拡張子のアーカイブで配布される（なー。Nanika ARchive）。

narはzipの拡張子を変えただけのもので、実体はzipなので、サーバによってはzipで配布する場合もある。

lzhでも解凍DLLがあればインストール可能ではあるがよほどの理由が無い場合は使用しない。

SSPではcabや自己解凍exeでも一応インストール可能。

アーカイブは解凍して手動でインストールすることもできるが、`install.txt`が適切に用意されていれば、D&Dなどの手段でインストーラ機能が働き、自動的にインストールできる。

narはinstall.txtを含んだゴーストフォルダをベースウェア（SSP）本体にD&Dすることによって作成可能。

手動でzip圧縮しリネームしたものと同等だが、その場合フォルダの階層を深くしてしまわないように注意。

ゴーストを配布する際にゴーストとシェルのフォルダにあるprofileフォルダや、セーブデータ等を含めないように注意すること。

ネットワーク更新でも同じことがいえる。

SSPでは、その制御のために`developer_options.txt`が用意されている。

- **標準的なゴーストの場合**:

  ```filetree
  +-(myghost)
  　　+-ghost
  　　+-shell
  　　+-install.txt
  　　+-developer_options.txt (SSPのみ)
  　　+-readme.txt
  　　+-thumbnail.png
  　　:
  　　:
  ```

  !!! tip "ヒント"

      *supplement*の場合、上記の内容の*フォルダ構造はそのまま*、追加するファイルのみ含めた状態でアーカイブ化する。

      例えばdic_supplement.txtというファイルをghost/master/に追加したいなら

      ```filetree
      +-(mysupplement)
      　　+-install.txt
      　　+-developer_options.txt (SSPのみ)
      　　+-ghost
      　　　　+-master
      　　　　　　+-dic_supplement.txt
      ```

      となる。

- **標準的な追加シェルの場合**:

  ```filetree
  +-(additional_shell)
  　　+-install.txt
  　　+-developer_options.txt (SSPのみ)
  　　+-descript.txt
  　　+-readme.txt
  　　+-thumbnail.png
  　　+-surface*.png
  　　+-surfaces.txt
  　　:
  　　:
  ```

- **標準的なバルーンの場合**:

  ```filetree
  +-(myballoon)
  　　+-install.txt
  　　+-developer_options.txt (SSPのみ)
  　　+-descript.txt
  　　+-balloonc*.png
  　　+-balloons*.png
  　　+-balloonk*.png
  　　:
  　　:
  ```

- **ゴーストにバルーンなどを同梱する場合**:

  ```filetree
  +-(myghost)
  　　+-install.txt
  　　+-developer_options.txt (SSPのみ)
  　　+-ghost
  　　+-shell
  　　+-(myballoon)
  　　　　+-descript.txt
  　　　　+-balloons0.png
  　　　　:
  　　　　:
  ```

  プラグインなどでも同様（シェルを同梱する場合はこうせずに普通にshellフォルダ以下に置けばよい）。

  また、同梱される側（上例のバルーン）にはinstall.txt不要。あっても無視される。

- **(SSP専用)複数インストール用パッケージ**:

  ```filetree
  +-(mypackage)
  　　+-install.txt (package用)
  　　+-(myghost1)
  　　　　+-install.txt (myghost1用)
  　　　　+-developer_options.txt (SSPのみ)
  　　　　+-ghost
  　　　　+-shell
  　　　　:
  　　+-(myghost2)
  　　　　+-install.txt (myghost2用)
  　　　　+-developer_options.txt (SSPのみ)
  　　　　+-ghost
  　　　　+-shell
  　　　　:
  ```

  パッケージ用および個別の内容用それぞれに、別のinstall.txtが必要な点に注意。

  ghostに限らず単体のアーカイブにできるあらゆるものを同梱可能だが、shellやsupplementなど特定の対象があるものは、異なる対象のものを混ぜないように注意。

その他、ヘッドラインセンサ、プラグイン単体配布なども同様に、その一番上のディレクトリにinstall.txtを置く。

- **[install.txt](../descript/install/index.md)**: インストール設定を記載するテキスト。

  このファイルがなければD&Dなどによる自動インストール機能は動作しない。

  アーカイブの内容種別、アーカイブ名称、ディレクトリ名などを設定する。

  詳細は[リンク先](../descript/install/index.md)を参照。

- **[developer_options.txt](../descript/install/developer_options.txt/index.md)**: SSPのみ。省略可。

  install.txtと同じ場所に配置する。

  ただし複数インストール用パッケージの場合、最上位のinstall.txtではなく、各コンテンツのinstall.txtのある場所に用意する点に注意。

  SSPでnarを作る場合に、対象に含めないファイルなどを設定するためのファイル。

  書式など詳しくは[リンク先](../descript/install/developer_options.txt/index.md)を参照。

### 使用例

原稿に記述例はありません。

### 関連項目

- [dev/nar.md](dev/nar.md)

- 目次: manual/index.md

---

## ネットワーク更新

<!-- source: manual/update.md -->
**分類:** ファイル構成

### 書式

`ネットワーク更新`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

ネットワーク更新のための設定などは「[ネットワーク更新への対応](../dev/update.md)」のページを参照。

ネットワーク更新に関係するファイルの配置は以下の通り。

- **ゴーストの場合**:

  ```filetree
  +-(myghost)
  　　+-ghost
  　　+-shell
  　　+-updates2.dau
  　　+-updates.txt
  　　+-delete.txt
  　　+-delete1.txt (SSPのみ・delete[数字].txtを認識可)
  　　+-developer_options.txt (SSPのみ)
  　　+-readme.txt
  　　+-thumbnail.png
  ```

- **(SSPのみ)追加シェルをネットワーク更新に対応させる場合**:

  ```filetree
  +-(myshell)
  　　+-ghost
  　　+-shell
  　　+-updates2.dau
  　　+-updates.txt
  　　+-delete.txt
  　　+-delete1.txt (SSPのみ・delete[数字].txtを認識可)
  　　+-developer_options.txt
  　　+-readme.txt
  　　+-thumbnail.png
  ```

- **(SSPのみ)バルーンをネットワーク更新に対応させる場合**:

  ```filetree
  +-(myballoon)
  　　+-updates2.dau
  　　+-updates.txt
  　　+-delete.txt
  　　+-delete1.txt (SSPのみ・delete[数字].txtを認識可)
  　　+-developer_options.txt
  　　+-descript.txt
  　　+-balloons*s.txt
  　　+-balloonk*s.txt
  　　+-readme.txt
  　　+-balloons*.png
  　　+-balloonk*.png
  　　:
  　　:
  ```

  他、プラグイン、ヘッドラインなども同様に、そのフォルダ内に設置すればよい。

- **updates2.dau**: 更新対象とするファイルのMD5ハッシュ値などが列挙されたファイル。

  ネットワーク更新で、サーバにあるファイルと実際にダウンロードされたファイルの間で、ファイルが破損・改竄などされていないかを検出する目的で用いられる。

  普通ベースウェアの機能を用いるなどして作成するもので、人が編集する必要はない。

  作成手順などは「[ネットワーク更新への対応](../dev/update.md)」のページを参照

- **updates.txt**: updates2.dauとほぼ同じ意味を果たすもの。どちらか一方があればよい（両方あっても問題ない）。

  書式が多少異なるほか、拡張子制限でdauがアップロードできない等の問題を回避できる。

- **[delete.txt](../descript/install/delete.txt/index.md)**: ファイルの削除設定ファイル。

  サーバ上でupdates2.dauと同じ位置に配置する。

  不要になったファイルが肥大するのを防ぐなどの目的で使う。

  書式など詳しくは[リンク先](../descript/install/delete.txt/index.md)を参照。

- **[developer_options.txt](../descript/install/developer_options.txt/index.md)**: SSPのみ。

  updates2.dauを作成したい位置（一番上のディレクトリ）に配置する。

  SSPでupdates2.dau（updates.txt）を作る場合に、対象に含めないファイルなどを指定するためのファイル。

  サーバ上にアップロードする必要はない（自身を除外ファイルに指定するなどで可能）が、あっても害はないので、ユーザが再度narにしなおすなどの状況を考えつつ自由に。

  書式など詳しくは[リンク先](../descript/install/developer_options.txt/index.md)を参照。

### 使用例

原稿に記述例はありません。

### 関連項目

- [dev/update.md](dev/update.md)

- 目次: manual/index.md

---

## トランスレータ

<!-- source: manual/translator.md -->
**分類:** ファイル構成

### 書式

`トランスレータ`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

トランスレータのことをゴーストではMAKOTOと称する。

ゴースト側・シェル側の両方に配置できる（CROWはゴースト側のみ）。

ゴースト側で使用する場合はmaster直下に`makoto.dll`がある必要がある。

```filetree
+-(myghost)
　　+-ghost
　　　　+-master
　　　　　　+-makoto.dll
　　　　　　+-descript.txt
　　　　　　+-shiori.dll
　　　　　　:
　　　　　　:
```

シェル側で使用する場合は各シェルのフォルダ直下にmakoto.dllがある必要がある。

```filetree
+-(myghost)
　　+-shell
　　　　+-master(またはadditional_shell)
　　　　　　+-makoto.dll
　　　　　　+-descript.txt
　　　　　　+-surface*.png
　　　　　　+-surface*.pna
　　　　　　+-surfaces.txt
　　　　　　:
　　　　　　:
```

SHIORIが作成したスクリプトに対し、フィルタとして働き文字列を置き換えるための仕組み。

ゴースト側とシェル側療法にある場合、先にゴースト側のトランスレートが行われてから、続けてシェル側のトランスレートが行われる。

トランスレートのタイミングはバルーンに表示される直前。

SHIORI同様MAKOTOとして使用できるファイルは多数あり、詳しい使い方はそれぞれのドキュメントを参照する必要がある。

過去、SHIORIのなかった時代にトークに変化を与えるために使用されていたが、今はそのような役割は主にSHIORIが担う。

現在では、シェルによって口調を変化させるなどの仕掛けに利用されることがある。

SHIORI EventのOnTranslateでもトランスレートが可能（＝SHIORIはゴースト側のMAKOTOを兼ねる）。

もしMAKOTOとSHIORIの両方でトランスレートをする場合の処理順序は、SHIORI→MAKOTO。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: manual/index.md

---

## バルーン

<!-- source: manual/balloon.md -->
**分類:** ファイル構成

### 書式

`バルーン`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

バルーンフォルダのファイルは以下の通り。

```filetree
+-(myballoon)
　　+-descript.txt
　　+-readme.txt
　　+-balloons*.png
　　+-balloons*.pna （MATERIA不可）
　　+-balloons*s.txt
　　+-balloonk*.png
　　+-balloonk*.pna （MATERIA不可）
　　+-balloonk*s.txt
　　+-balloonp*def*.png  (SSP 2.5.51～)
　　+-balloonp*def*.pna  (SSP 2.5.51～)
　　+-balloonp*def*s.txt
　　+-balloonc*.png
　　+-balloonc*.pna  (SSP 2.5.37～)
　　+-balloonc*s.txt  (SSP 2.5.37～)
　　+-online*.png
　　+-sstp.png
　　+-arrow0.png
　　+-arrow1.png
　　+-arrows0.png  (SSP 2.4.78～)
　　+-arrows1.png  (SSP 2.4.78～)
　　+-arrowk0.png  (SSP 2.4.78～)
　　+-arrowk1.png  (SSP 2.4.78～)
　　+-arrowp*def0.png  (SSP 2.5.51～)
　　+-arrowp*def1.png  (SSP 2.5.51～)
　　+-thumbnail.png
　　+-ok_down.png/ok_up.png （SSPのみ）
　　+-cancel_down.png/cancel_up.png （SSPのみ）
　　+-mode_down.png/mode_up.png （SSPのみ）
　　+-sstp_new.png （SSPのみ）
　　+-sstp_newk.png  (SSP 2.5.51～)
　　+-sstp_newp*def.png  (SSP 2.5.51～)
　　+-marker.png （SSPのみ）
　　+-markers.png  (SSP 2.4.78～)
　　+-markerk.png  (SSP 2.4.78～)
　　+-markerp*def.png  (SSP 2.5.51～)
　　+-clickwait.png  (SSP 2.5.54～)
　　+-clickwaits.png  (SSP 2.5.54～)
　　+-clickwaitk.png  (SSP 2.5.54～)
　　+-clickwaitp*def.png  (SSP 2.5.54～)
```

- **[descript.txt](../descript/balloon/index.md)**: バルーンを識別するためのファイル。

  ゴーストやシェルのdescript.txtと比べても記載項目が多い。

  詳細は[リンク先](../descript/balloon/index.md)を参照。

- **[balloons\*s.txt/balloonk\*s.txt/balloonc\*s.txt](../descript/balloon/balloonsoption/index.md)**: バルーンごとの個別設定用ファイル。

  対応するIDのサーフェス（balloons1.pngに対してballoons1s.txt）について用意すると、そのサーフェスに対してdescript.txtの記述を上書きする形で適応される。

  特定IDのサーフェスのみ設定を変更したいとき等に使用する。

  ※ファイル名のsに注意（balloons\*.txtではなくてballoons\**s*.txt）

  入力ボックスにも利用できるようになった。balloonc\*s.txtで指定すること。

  詳細は[リンク先](../descript/balloon/balloonsoption/index.md)を参照。

- **readme.txt**: バルーン作者が配布元などを記載するためのもの。

  省略可能だが、用意しておくと、インストール時やベースウェアのメニューなどから参照できる。

- **balloons\*.png**: 本体側の吹き出し。

  \*はバルーンのサーフェスIDになる数字。

  偶数番のIDは左向きのバルーン、奇数番のIDは右向きのバルーンとして、二つセットになる。

  なお一般的に下記のような割り当てになっているが、自由。4-5、6-7とセットを追加していってもよいし0-1だけでもよい。

  - balloons0.png　および　balloons1.png　……　通常の吹き出し(左・右)
  - balloons2.png　および　balloons3.png　……　縦長の吹き出し(左・右)

- **balloons\*.pna**: MATERIAでは不可。

  グレースケール（黒：透明←→不透明：白）のpng画像の拡張子部分pnaにリネームしたもの。

  対応するID（balloons0.pngに対してballoons0.pna）のpngに対応したpnaを用意すると、それを透明度設定として利用できる。

  SSPでは[設定](../descript/balloon/descript-txt/use_self_alpha.md)でpng自体のアルファチャンネルを利用できる点も同じ。

  このファイルは省略可。

- **balloonk\*.png**: 相方側（または三人目以降）の吹き出し。

  基本的にballoons\*.pngと同じだが縦サイズがやや小さめなのが一般的。

  このファイルは省略可。省略時は本体側の対応するIDのものが使われる。

- **balloonk\*.pna**: balloons\*.pnaのballoonk\*.png版。説明は先述のballoons\*.pna参照。

- **balloonp\*def\*.png**: 三人目以降の吹き出し。`\p[2]`に当たるバルーンが balloonp2def0.png / balloonp2def1.png になる。

  このファイルは省略可。省略時はballoonk、さらになければballoonsが使われる。

- **balloonp\*def\*.pna**: balloons\*.pnaのballoonp\*def\*.png版。説明は先述のballoons\*.pna参照。

- **balloonc\*.png**: バルーンの入力ウインドウ。

  \*には0から3（SSPは4）の数字が入り、各番号のファイルは以下に対応している。

  - balloonc0.png　……　Sendボックス
  - balloonc1.png　……　Communicateボックス
  - balloonc2.png　……　Teachボックス
  - balloonc3.png　……　Inputボックス
  - balloonc4.png　……　Address Barボックス(SSP専用)
  - balloonc5.png　……　複数行入力(Textarea)ボックス(SSP 2.9.10以降。無い場合はバルーン本体の画像を使う)

- **balloonc\*.pna**: balloons\*.pnaの入力ボックス版。

- **online\*.png**: ネットワーク情報受信中に表示される画像。

  番号順にアニメーションを繰り返す。

- **arrow\*.png**: 文章をスクロールさせるのに使用する画像。

  0が上向き、1が下向き。

  SSPでは本体・相方専用のものを定義できる。後述。

- **sstp.png**:

  - SSTP受信時に、送信者情報などを表示する際
  - `\![*]`タグ（SSPは%\*でも同様）を実行した際

  に表示される画像。SSPではそれぞれ専用のものを設定できる。後述。

- **thumbnail.png**: メニューツリーでバルーンの選択時に表示されるサムネイル。

  使用可能な画像形式はpngもしくはjpg。

  pngをpnrにリネームすると画像左上の1ドット(座標0,0)と同色が透過される。

  このファイルは省略可能。

以下SSP専用。全て省略可能。

- **ok_down.png/ok_up.png**: 入力ボックス系のOKボタンの画像。

- **cancel_down.png/cancel_up.png**: 入力ボックス系のキャンセルボタンの画像。

- **mode_down.png/mode_up.png**: モード切替ボタンの画像。

- **sstp_new.png / sstp_newk.png / sstp_newp\*def.png**: SSTP受信時に、送信者情報などを表示する際に使用される画像（sstp.pngと異なりこの用途専用）。

- **marker.png / markers.png / markerk.png / markerp\*def.png**: `\![*]`タグ（SSPは%\*でも同様）で表示される画像（sstp.pngと異なりこの用途専用）。

  markersが本体用(旧バージョン対応のためにmarkerで代用を推奨)、markerkが相方用、markerp2def以降が`\p[2]`以降用。

- **arrows\*.png / arrowk\*.png / arrowp\*def.png**: 文章をスクロールさせるのに使用する画像。SSP 2.4.78以降専用。

  0が上向き、1が下向き。

  arrowsが本体用(旧バージョン対応のためにarrowで代用を推奨)、arrowkが相方用、arrowp2def以降が`\p[2]`以降用。

- **clickwait.png / clickwaits\*.png / clickwaitk\*.png / clickwaitp\*def.png**: クリック待ち(`\x`)を表すのに使用する画像。SSP 2.5.54以降専用。

  clickwaitsが本体用、clickwaitkが相方用、clickwaitp2def以降が`\p[2]`以降用。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/balloon/descript-txt/use_self_alpha.md](descript/balloon/descript-txt/use_self_alpha.md)

- 目次: manual/index.md

---

