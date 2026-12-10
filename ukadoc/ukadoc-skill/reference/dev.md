# HowTo

出典: UKADOC project「UKADOC」 https://ukatech.shillest.net/ukadoc-spec/ (各ページの Markdown 原稿)。ライセンスは CC BY 4.0 https://creativecommons.org/licenses/by/4.0/deed.ja です。原著作者は UKADOC project です。

原稿範囲: `dev/`（6 項目）。項目は原稿の目次順です。各項目の末尾に原稿パスを示すコメントがあります。

## 配布用ファイルの作成

<!-- source: dev/nar.md -->
**分類:** HowTo

**対応:** SSP 2.7.52

### 書式

`配布用ファイルの作成`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

*SSP2.3.00以降の場合、オーナードロー（右クリックメニュー）から「設定」→「本体設定」の「一般」にある「開発者機能を有効にする」がオンになっていないと、このページで使っている「フォルダを投下してupdates2.dauやnarを作成する機能」が使えませんので注意してください。*

ここでは配布用のファイル（アーカイブ）を作成する手順を解説します。

ゴーストに限らず、追加シェル、バルーン、その他の伺か/SSP関連コンテンツのアーカイブ作成をまとめて取り上げています。

ファイル構成の「[インストール](../manual/install.md)」のページも合わせてお読みください。

なおこのページでは、「ゴースト（やシェルやバルーン）の作り方」そのものの解説は行いませんので注意してください。

既にその辺りは済んだ段階を前提とした解説となっています。

## 目次

1. [ファイルの準備](nar.md#ファイルの準備)
2. [初期updates2.dauの作成](nar.md#初期updates2dauの作成)
3. [install.txtの準備](nar.md#installtxtの準備)
4. [アーカイブ化](nar.md#アーカイブ化)

1. [developer_options.txtについて](nar.md#developer_optionstxtについて)
2. [ゴースト配布系自動化システム(GDM)について](nar.md#ゴースト配布系自動化システムgdmについて)
3. [refreshinstallについて](nar.md#refreshinstallについて)
4. [バルーンなどの同梱配布について](nar.md#バルーンなどの同梱配布について)
5. [ゴーストへの追加ファイルについて](nar.md#ゴーストへの追加ファイルについて)
6. [複数インストール用パッケージについて](nar.md#複数インストール用パッケージについて)
7. [initial_install.narによるサイレントインストールについて](nar.md#initial_installnarによるサイレントインストールについて)

## ファイルの準備

まずはアーカイブに含める内容（ゴーストならそのゴーストを構成するファイル一式）を用意します。

もしベースウェア[※](nar.md#initial_installnarによるサイレントインストールについて)にインストールされている内容を直接編集して開発している場合は、それそのものではなくて、その内容を丸ごと別の場所にコピーしたものを配布用のファイルとして用意したうえで以下の作業をするとよいでしょう。

どんなファイルが必要なのかについては、ページ左のメニューの「ファイル構成」のカテゴリーにある、「[全体の構成](../manual/directory.md)」や、「[ゴースト](../manual/ghost.md)」「[シェル](../manual/shell.md)」などそれぞれのページを参考に。

`install.txt`、`updates2.dau`、`developer_options.txt`といったファイルについては、このページで追々用意していきますので今は無くて大丈夫です。

それからユーザにとっては不要なファイルを除去しましょう。例えばこんなものです。

- 各種SHIORIなどのセーブデータファイル(初期値の設定に必要等の場合は別)
- 全てのprofileフォルダ(ghost、shell内両方にできる。SSPでは自動除去)
- 開発用ツール（里々に付属のさとりて、れしば等）
- （MATERIAのみ）ディレクトリ直下のprofile.txt
- desktop.iniなどのウィンドウズが生成する設定ファイル（SSPではある程度自動除去）
- その他開発用辞書ファイル、設定ファイル、ログファイルなど

SSPの場合、`developer_options.txt`を設定するとよいかもしれません。

詳しくは後述の「[developer_options.txtについて](nar.md#developer_optionstxtについて)」を参照してください。

## 初期updates2.dauの作成

次にネットワーク更新用ファイル（`updates2.dau`）の初期ファイルを作成します。

これは、ネットワーク更新時にサーバ側とクライアント側でファイルの内容に違いがないかを調べることで、破損・改竄などの異常を検出するためのしくみです。

従ってネットワーク更新機能に対応する予定のない場合や、そもそもネットワーク更新機能の無効な内容（[ゴーストへの追加ファイル](nar.md#ゴーストへの追加ファイルについて)など）の場合などには無視して先に進んで構いません。

そもそも、実の所アーカイブにネットワーク更新用ファイルは必須ではありません。

しかし作成しておくと、最初のネットワーク更新時に、ベースウェアがユーザの手元でやらなければならない仕事が減ります。

アーカイブの内容ファイル数が多い場合には特に、作成しておく方が親切でしょう。

最初に、MATERIAやCROWで`updates2.dau`を作成する場合には、あらかじめ一番上のディレクトリ（例えばゴーストならghostフォルダ、shellフォルダ、readme.txtなどがある場所）に、`updates2.dau`と言う名前の空のテキストファイルを作っておく必要があります。

SSPでは自動的に作成されます。

そしてベースウェアを起動し、`updates2.dau`や更新したいファイルの入ったフォルダを本体にD&Dします。

この時MATERIAやCROWでは、`install.txt`が入っているとアーカイブの作成が優先されてしまい、`updates2.dau`が作成されないので含めないように気をつけてください。

SSPの場合は逆に、`install.txt`の作成を済ませてからフォルダをD&Dすると、`updates2.dau`の作成とアーカイブ化をいっぺんに済ませることもできます。

D&Dした後、フォルダに`updates2.dau`というファイルが作成され（存在し）、その中身に何ごとか書きこまれているはずです。

`updates2.dau`は右クリックなどから、メモ帳などの普通のテキストエディタで開けますので、中身を確認してみてください（内容自体はわからなくとも構いません）。

## install.txtの準備

続いて、インストール内容について記述・設定設定するためのファイルである`install.txt`を用意します。

一番上のディレクトリ（例えばゴーストならghostフォルダ、shellフォルダ、readme.txtなどがある場所）に、`install.txt`という名前のテキストファイルを用意し、内容に合わせて中身を書きます。

書きこむ内容については、配布したい内容がゴーストなのか、シェルなのかなどに応じて異なりますので、[Install/Update設定](../descript/install/index.md)のページを参照してください。凡例もそちらにあります。

## アーカイブ化

いよいよアーカイブ化の段階に入りますが、ここまで来ればやることはもうあまり残っていません。

なぜならベースウェアは、`install.txt`の入ったフォルダをD&Dされると、それをアーカイブ化する機能を備えているからです。

従って、やることと言えば今まで準備してきたフォルダを丸ごとベースウェア（で起動中のゴースト）にD&Dすることだけです。

これで「\[フォルダ名\].nar[※](nar.md#initial_installnarによるサイレントインストールについて)」というファイルができたかと思います。これが配布用アーカイブファイルになります。

あとはこのnarファイルをサーバやアップローダにアップロードすれば、無事公開開始です。

## developer_options.txtについて

SSPによるアーカイブや`updates2.dau`の作成時に、一番上の階層（アーカイブ作成時にinstall.txtが置かれる場所）に`developer_options.txt`というファイルを用意することで、対象にするファイルを設定できます。

書き方の説明や例は[Install/Update設定のページのdeveloper_options.txtについての節](../descript/install/developer_options.txt/index.md)をご覧ください。

なおこのファイルはあくまでSSPでアーカイブや`updates2.dau`を作成する時に働くので、後述の[ゴースト配布系自動化システム](nar.md#ゴースト配布系自動化システムgdmについて)や、他のベースウェアでそれらを作成する場合には無効であることに注意してください。

## ゴースト配布系自動化システム(GDM)について

ゴースト配布系自動化システム(GDM)は`updates2.dau`、ゴーストのアーカイブ化、そしてサーバへのアップロードまでを一括で行ってくれる支援ツールです。

導入してきちんと設定してしまえば、このページに書いてある内容の大部分が不要になるでしょう。

現在は下記の通り「整備班」で配布されています。

[ゴースト配布系自動化システム](http://ms.shillest.net/#TOOL)

また詳しい導入・設定の解説は以下のサイトを参考にしてください（「1」の内容は不要）。

[ゴースト配布系自動化システム(GDM)のつかいかた](http://navy.nm.land.to/post/jidouhaihu.html)（[アーカイブ](https://web.archive.org/web/20260205013109/http://navy.nm.land.to/post/jidouhaihu.html)）

名前にこそ「ゴースト」とありますが、実際にはシェルやバルーンその他あらゆるもののアーカイブ・ネットワーク更新用ファイルのアップロードに使えます。

また複数の対象（ゴースト1,ゴースト2,シェル1,シェル2,シェル3,バルーン,...といったように）について、アーカイブ作成・ネットワーク更新などの操作ごとに設定を保存しておけて、その時々でしたい操作だけを選んで一括実行できます。

多くのコンテンツを管理している場合にはとても助かります。

最初の導入や設定は少しやることが多く大変ですが、一度済ませてしまえば後はワンクリックで、複数コンテンツのネットワーク更新・アーカイブ更新を済ませてくれるのは非常に楽です。

それだけではなく、`updates2.dau`作成後にファイルを弄ってしまったり、FTP通信をアスキーモードに設定してアップロードしたりといったミスによるmd5不一致エラーを完全に防いでくれます。

もちろん適切な設定によって、不要ファイルの混入防止などにも大いに役立てることができます。

なお先述の[developer_options.txt](nar.md#developer_optionstxtについて)は、SSPの機能でnarや`updates2.dau`を作成する場合にはたらく設定ファイルですので、GDMを使って作成する場合には関係ないことに注意してください。

といってもGDMはそれ自体の機能としてアップロードするファイル/しないファイルの設定ができますので、本来不要です。

## refreshinstallについて

install.txtに下記の記述が含まれていると、特殊なインストールになります。

```
refresh,1
```

この指定があった場合、インストールされるフォルダにすでにファイルがあると、上書きするのではなく全て削除してからインストールされるようになります。

フォルダ・ファイル構成を変えるなどして、上書きされると不要なファイルが残ってしまう場合などに使います。

しかしリフレッシュインストールでは、*セーブデータ等も消えてしまう*点に注意が必要です。

リフレッシュインストールの際に残しておきたいファイルは以下のようにして指定できます。

```
refreshundeletemask,save1.txt:save2.txt
```

詳しい書式など、[Install/Update設定](../descript/install/index.md)のページもご覧ください。

## バルーンなどの同梱配布について

install.txtへの記述とファイルの構成によって、ゴーストにバルーンを同梱して配布することができます。

またSSPの場合、バルーンの他にもプラグインとヘッドラインについて同梱することができ、さらにゴーストに対してでなくシェルにそれらを同梱することも可能です。

以下ではゴーストにバルーンを同梱する例を考えてみましょう。

ファイル構成はこのようになります。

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

この時install.txtを以下のように書けば、ゴーストと同時にバルーンのインストールができます。

```
charset,Shift_JIS
type,ghost
name,ゴースト名
directory,myghost（※ゴーストのフォルダ名。英数）
balloon.directory,myballoon（※バルーンのフォルダ名。英数）
```

この場合balloon側にinstall.txtは不要です<br />
※あっても無視されます。単独配布を見越して入れておいても構いません。

また、もし設置後のバルーンフォルダ名と、配布時のフォルダ名が異なる場合は以下のようにします。

```
charset,Shift_JIS
type,ghost
name,ゴースト名
directory,myghost（※ゴーストのフォルダ名。英数）
balloon.directory,hoge_balloon（※インストール後のバルーンフォルダ名。英数）
balloon.source.directory,myballoon（※アーカイブ内のバルーンフォルダ名。英数）
```

これで上例のmyballoonというバルーンのフォルダは、<br />
実際のインストール後にはhoge_balloonというフォルダ名になります。

同梱するファイルについてのrefreshの設定は以下のようにします。

```
balloon.refresh,1
balloon.refreshundeletemask,hoge.png:huga.txt:...
```

バルーン以外について同梱にする場合（SSPのみ可）には、「balloon.directory」「balloon.source.directiory」「balloon.refresh」などの「balloon」部分を、それぞれ同梱したい内容、すなわち

- headline
- plugin
- calendar.skin
- calendar.plugin

のいずれかに変更した上で、上例のバルーンと同様にファイルを同梱してください。

## ゴーストへの追加ファイルについて

ゴーストへの追加ファイル（supplement）のアーカイブを作りたい場合は、ゴースト本来のフォルダ構造はそのまま、追加したいファイルだけを含めてアーカイブにします。

例えばghost/masterに「dic_supplement.txt」というファイルを追加したいなら、以下のようになります。

```filetree
+-(mysupplement)
　　+-install.txt
　　+-developer_options.txt (SSPのみ)
　　+-ghost
　　　　+-master
　　　　　　+-dic_supplement.txt
```

この時のinstall.txtの内容はこのようになります。

```
charset,Shift_JIS
name,追加トークパッチ
type,supplement
accept,対象ゴーストの本体側名
```

## 複数インストール用パッケージについて

この方法はSSP専用となっています。

以下のようなファイル構成でアーカイブを作ると、複数の内容を同時にインストールするためのパッケージを作ることができます。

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

フォルダにpackage用の`install.txt`を用意して、そのフォルダの中にそれぞれの内容をいれます。

それぞれの内容は*個別のinstall.txt*を持った、単独でもアーカイブにできるような通常のインストール構造です。

いくつもの内容をフォルダで「梱包」して、箱書きとしてpackage用の`install.txt`を別に付ける、と考えると解りやすいかもしれません。

最上位フォルダにあるpackage用のinstall.txtは以下のように書きます。

```
charset,Shift_JIS
type,package
name,パッケージ名
```

個々のinstall.txtは通常通りに記述します（[Install/Update設定](../descript/install/index.md)など参照）。

なお[developer_options.txt](nar.md#developer_optionstxtについて)を使う場合も、最上位のフォルダにではなく*それぞれの内容側に用意する*点に注意してください。

上例のファイル構成はゴーストを二つ同梱している例ですが、もちろん実際にはゴーストに限らずアーカイブとして有効なあらゆる内容を含む事ができます。

ただし、type,shellやtype,supplementのようなacceptを指定する内容で、指定先がバラバラのものを一緒にしてしまわないように注意してください。

## initial_install.narによるサイレントインストールについて

ssp.exeと同じフォルダに`initial_install.nar`というファイル名のnarファイルを配置した状態でSSPを起動すると、起動時にそのnarファイルが自動的にサイレント（確認ダイアログなし）で上書きインストールされる。

インストール完了後、`initial_install.nar`は自動的に削除される。

この機能は主に開発者向けのもので、SSPの配布パッケージにゴーストなどを同梱して配布したい場合に便利である。

例えばSSP本体と一緒に特定のゴーストを同梱した配布パッケージを作りたい場合、ssp.exeと同じ場所に`initial_install.nar`を置いておくだけで、ユーザが初回起動した際に自動的にゴーストがインストールされる。


!!! tip "ヒント"

    - **[※1 ベースウェア](nar.md#ファイルの準備)**: SSP、MATERIA（本家伺か）、CROWなどの、ゴーストを動かす土台となるソフトウェアのこと。
    - **[※2 nar](nar.md#アーカイブ化)**: Nanika ARchiveの略。「Nanika」は、伺かの旧称の一つである「何か」のこと。読みは「なー」。

### 使用例

原稿に記述例はありません。

### 関連項目

- [manual/install.md](manual/install.md)
- [manual/directory.md](manual/directory.md)
- [manual/ghost.md](manual/ghost.md)
- [manual/shell.md](manual/shell.md)

- 目次: dev/index.md

---

## ネットワーク更新への対応

<!-- source: dev/update.md -->
**分類:** HowTo

### 書式

`ネットワーク更新への対応`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

*SSP2.3.00以降の場合、オーナードロー（右クリックメニュー）から「設定」→「本体設定」の「一般」にある「開発者機能を有効にする」がオンになっていないと、このページで使っている「フォルダを投下してupdates2.dauを作成する機能」が使えませんので注意してください。*

ここではネットワーク更新に対応するために必要な、設定や準備について解説します。

なおSSPではゴースト以外にも、シェル、バルーン、プラグイン、ヘッドラインセンサのネットワーク更新が可能ですが、それらも含めて解説しています。

## 目次

1. [サーバを用意する](update.md#サーバを用意する)
2. [更新用URLを設定する](update.md#更新用urlを設定する)
3. [不要なファイルを取り除く](update.md#不要なファイルを取り除く)
4. [updates2.dauを作る](update.md#updates2dauを作る)
5. [サーバにアップロードする](update.md#サーバにアップロードする)

1. [developer_options.txtについて](update.md#developer_optionstxtについて)
2. [ゴースト配布系自動化システム(GDM)について](update.md#ゴースト配布系自動化システムgdmについて)
3. [「.dau」がサーバに弾かれてしまう場合について](update.md#dauがサーバに弾かれてしまう場合について)

二度目以降の更新では、主に3,4,5を繰り返す事になるでしょう。

## サーバを用意する

まずネットワーク更新に必要なサーバを用意します。

個人ウェブサイトを開設する場合などに使われる、無料レンタルサーバなどで構いません。

レンタルサーバの場合（特に無料サービスでは）、制限や設定によってネットワーク更新に不都合がある場合があります。

特に下記のような点に注意してください。

- 必要なファイルの拡張子がアップロードできる。
- テキストファイルに自動的に広告が入らない。

無料レンタルサーバを探す場合は、以下のページが参考になるはずです。

[駄でべwiki：ゴースト配布するならどこがいい？（無料スペース版）](http://emily.shillest.net/specwiki/index.php?%E7%A5%9E%E5%A4%9C%E3%81%BF%E3%82%85%E3%82%93%2F%E3%82%B4%E3%83%BC%E3%82%B9%E3%83%88%E9%85%8D%E5%B8%83%E3%81%99%E3%82%8B%E3%81%AA%E3%82%89)（外部サイト）

## 更新用URLを設定する

基本的には`descript.txt`に記述することになります。

`descript.txt`内に以下のような行を書いて設定します。

```
homeurl,http://xxx.yyy/myghost/
```

ここに書くurlは、ネットワーク更新する内容が入ったフォルダ（後に`updates2.dau`を作成する位置）までの、ネットワーク上でのurlになります。

従ってどのようなurlになるかはサーバによるのですが、仮にそのサーバのルートディレクトリがhttp://xxx.yyy/であったとして、ネットワーク更新に対応したいゴーストのフォルダ（myghost）が、

```filetree
+-root
　　+-ukagaka
　　　　+-myghost1
　　　　　　+-ghost
　　　　　　+-shell
　　　　　　+-readme.txt
　　　　　　+-updates2.dau
+-index.html
+-hogehoge.html
+-style.css
:
:
```

といった配置でサーバ上にを置かれているなら、descript.txtには、

```
homeurl,http://xxx.yyy/ukagaka/myghost1/
```

と書く事になります。

なお、内容がゴーストの場合は`descript.txt`に書く他に、[SHIORI Resource](../list/shiori-resource/index.md)の「[homeurl](../list/shiori-resource/ghost/homeurl.md)」に対してurlを指定する法方があります。

具体的にゴースト側でSHIORI Resourceを利用してhomeurlを指定する方法は、SHIORIによるのでここでは触れません。それぞれのSHIORIのドキュメントを参照してください。

## 不要なファイルを取り除く

次に、ユーザにとっては不要なファイルを除去しましょう。例えばこんなものです。

- 各種SHIORIなどのセーブデータファイル(初期値の設定に必要等の場合は別)
- 全てのprofileフォルダ(ghost、shell内両方にできる。SSPでは自動除去)
- 開発用ツール（里々に付属のさとりて、れしば等）
- （MATERIAのみ）ディレクトリ直下のprofile.txt
- desktop.iniなどのウィンドウズが生成する設定ファイル（SSPではある程度自動除去）
- その他開発用辞書ファイル、設定ファイル、ログファイルなど

SSPの場合、いちいち手動で取り除くのが面倒であれば`developer_options.txt`が役立つでしょう。

詳しいことは[後述の解説](update.md#developer_optionstxtについて)をお読みください。

ところで、もしこれら*不要なファイルが紛れ込んだ状態で更新してしまった*場合や、あるいは更新を重ねるうちに*かつて使っていたファイルが不要になった*（名前を変更した）場合にはどうしたらよいでしょうか。

こうした場合、*単純にサーバから不要なファイルを削除するだけでは、ユーザ側のファイルを削除することはできません*。

なぜなら、ネットワーク更新で行われるのは、サーバにあるファイルでユーザ側にあるファイルを上書きすることであって、同期（ミラーリング）することではないからです。

一度配布してしまった不要ファイルをネットワーク更新を通じて取り除くためには、`delete.txt`を用います。

`delete.txt`は、ネットワーク更新をする内容の最上位のフォルダ（例えばゴーストの場合は、ghostフォルダ、shellフォルダ、`readme.txt`などがある所。ほかはdescript.txtがある所）に配置します。

配置例はページ左側メニューのファイル構成にある「[ネットワーク更新](../manual/update.md)」）をご覧ください。

## updates2.dauを作る

次にネットワーク更新用ファイル（`updates2.dau`）を作成します。

これは、サーバ側とクライアント側でファイルの内容に違いがないかを調べることで、破損・改竄などの異常を検出するためのしくみです。

MATERIAやCROWで`updates2.dau`を作成する場合には、あらかじめ一番上のディレクトリ（例えばゴーストならghostフォルダ、shellフォルダ、readme.txtなどがある場所）に、`updates2.dau`と言う名前の空のテキストファイルを作っておく必要があります。

SSPでは自動的に作成されます。

そしてベースウェア[※](update.md#dauがサーバに弾かれてしまう場合について)を起動し、`updates2.dau`や更新したいファイルの入ったフォルダを本体にD&Dします。

この時MATERIAやCROWでは、`install.txt`が入っているとnarファイルの作成が優先されてしまい、`updates2.dau`が作成されないので含めないように気をつけてください。

D&Dした後、フォルダに`updates2.dau`というファイルが作成され（存在し）、その中身に何ごとか書きこまれているはずです。

`updates2.dau`は右クリックなどから、メモ帳などの普通のテキストエディタで開けますので、中身を確認してみてください（内容自体はわからなくとも構いません）。

## サーバにアップロードする

ここまで来たら、後はいよいよFTP通信ソフトなどを用いてサーバにアップロードすれば終わりです。

ただしその時、通信モードは必ず*全ファイルバイナリモードでアップロード*しなければならない点に注意してください。

アスキーモードでアップロードするとネットワーク更新に失敗してしまいます。

この時自分の手元のベースウェアに「ネットワーク更新される前」のものを残しておいて、アップロード後にネットワーク更新が正常に終了することを確認できると安全でしょう。

## developer_options.txtについて

SSPによるアーカイブや`updates2.dau`の作成時に、一番上の階層（アーカイブ作成時にinstall.txtが置かれる場所）に`developer_options.txt`というファイルを用意することで、対象にするファイルを設定できます。

書き方の説明や例は[Install/Update設定のページのdeveloper_options.txtについての節](../descript/install/developer_options.txt/index.md)をご覧ください。

なおこのファイルはあくまでSSPでアーカイブや`updates2.dau`を作成する時に働くので、後述の[ゴースト配布系自動化システム](update.md#ゴースト配布系自動化システムgdmについて)や、他のベースウェアでそれらを作成する場合には無効であることに注意してください。

## ゴースト配布系自動化システム(GDM)について

ゴースト配布系自動化システム(GDM)は`updates2.dau`、ゴーストのアーカイブ化、そしてサーバへのアップロードまでを一括で行ってくれる支援ツールです。

導入してきちんと設定してしまえば、このページに書いてある内容の大部分が不要になるでしょう。

現在は下記の通り「整備班」で配布されています。

[ゴースト配布系自動化システム](http://ms.shillest.net/#TOOL)

また詳しい導入・設定の解説は以下のサイトを参考にしてください（「1」の内容は不要）。

[ゴースト配布系自動化システム(GDM)のつかいかた](http://navy.nm.land.to/post/jidouhaihu.html)（[アーカイブ](https://web.archive.org/web/20260205013109/http://navy.nm.land.to/post/jidouhaihu.html)）

名前にこそ「ゴースト」とありますが、実際にはシェルやバルーンその他あらゆるもののアーカイブ・ネットワーク更新用ファイルのアップロードに使えます。

また複数の対象（ゴースト1,ゴースト2,シェル1,シェル2,シェル3,バルーン,...といったように）について、アーカイブ作成・ネットワーク更新などの操作ごとに設定を保存しておけて、その時々でしたい操作だけを選んで一括実行できます。

多くのコンテンツを管理している場合にはとても助かります。

最初の導入や設定は少しやることが多く大変ですが、一度済ませてしまえば後はワンクリックで、複数コンテンツのネットワーク更新・アーカイブ更新を済ませてくれるのは非常に楽です。

それだけではなく、`updates2.dau`作成後にファイルを弄ってしまったり、FTP通信をアスキーモードに設定してアップロードしたりといったミスによるmd5不一致エラーを完全に防いでくれます。

もちろん適切な設定によって、不要ファイルの混入防止などにも大いに役立てることができます。

なお先述の[developer_options.txt](update.md#developer_optionstxtについて)は、SSPの機能でnarや`updates2.dau`を作成する場合にはたらく設定ファイルですので、GDMを使って作成する場合には関係ないことに注意してください。

といってもGDMはそれ自体の機能としてアップロードするファイル/しないファイルの設定ができますので、本来不要です。

## 「.dau」がサーバに弾かれてしまう場合について

レンタルサーバの設定によっては、「.dau」という見慣れない拡張子のファイルを扱わない場合があるかもしれません。

そのような場合、`updates.txt`で代用することができます。

使い方は、このページに書かれている「`updates2.dau`」を全て「`updates.txt`」に読み替えてください。

!!! tip "ヒント"

    - **[※1 ベースウェア](update.md#updates2dauを作る)**: SSP、MATERIA（本家伺か）、CROWなどの、ゴーストを動かす土台となるソフトウェアのこと。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-resource/ghost/homeurl.md](list/shiori-resource/ghost/homeurl.md)
- [manual/update.md](manual/update.md)

- 目次: dev/index.md

---

## シェルの作成

<!-- source: dev/shell.md -->
**分類:** HowTo

### 書式

`シェルの作成`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

ここでは基本的なシェルの作成手順について解説しています。

ただし設定ファイルの記述についてが中心で、作画や画像の加工などについてはほとんど触れていませんのでご了承ください。

ファイル構成の[シェル](../manual/shell.md)も参照してください。

## 目次

1. [立ち絵となる画像を用意する](shell.md#立ち絵となる画像を用意する)

2. [descript.txtを書く](shell.md#descripttxtを書く)

3. [surfaces.txtを書く](shell.md#surfacestxtを書く)

   1. [surfaces.txtを書く - 当たり判定編](shell.md#surfacestxtを書く---当たり判定編)
   2. [surfaces.txtを書く - アニメーション編](shell.md#surfacestxtを書く---アニメーション編)
   3. [surfaces.txtを書く - element合成編](shell.md#surfacestxtを書く---element合成編)

4. [readme.txtを書く](shell.md#readmetxtを書く)

1. [半透明のサーフェスについて](shell.md#半透明のサーフェスについて)
2. [追加シェルのネットワーク更新について](shell.md#追加シェルのネットワーク更新について)
3. [着せ替えについて](shell.md#着せ替えについて)
4. [複数のサーフェスで共通の設定をまとめる](shell.md#複数のサーフェスで共通の設定をまとめる)
5. [オーナードローメニューの設定](shell.md#オーナードローメニューを設定する)
6. [サムネイル画像の設定](shell.md#サムネイル画像を設定する)

## 立ち絵となる画像を用意する

まずは立ち絵とする画像を用意します。

自分で絵を描くか、フリーシェルと呼ばれる配布されている既成シェルを使用するなどします。

!!! tip "ヒント"

    フリーシェルは以下のようなサイトから探す事ができます。

    [freeshell wiki](http://wikiwiki.jp/feeshell/)

ゴーストにおける画像形式の基本はpngです。

jpg、bmp等は使えません（SSPでは可）。

pngを使用していれば大きさ、色数に制限はありませんが、透明度は基本的に無効です（SSPのみ設定次第で有効。後述の[半透明のサーフェスについて](shell.md#半透明のサーフェスについて)参照）。

ファイルサイズを小さくしたい場合は何らかのツールで減色してください。

シェルを構成する立ち絵の一枚一枚や、後述のアニメーションの一コマは、*サーフェス*と言う単位で管理されます。

サーフェスは、「surface○○.png」（○○部分には0以上の数字が入る）という名前の画像を用意するか、[後述のsurfaces.txt](shell.md#surfacestxtを書く)で複数の画像を合成することで用意します。

`surface0.png`と`surface10.png`の二つの画像は基本的に必須です。

`surface0.png`はメイン側の基本サーフェス、`surface10.png`は相方側の基本サーフェスとなります。

ゴーストとしてキャラクターが一人だけで相方が要らない場合でも、単色で塗り潰した画像(＝全て透明表示。後述)などを`surface10.png`として用意してください。

サーフェスは`surface0000.png`、`surface0010.png`等の様に記述しても`surface0.png`、`surface10.png`と同様に認識されます。

サーフェス画像では左上端の1ドットが「透過色」としてゴーストとしての表示上透過されます。

透過色と同じ色がキャラクター内にもあった場合、その部分も透過されてしまいますので、透過色にはキャラクターに使っていない系統の色を用いるなどしてください。

サーフェスとして用いる画像を自分で用意する場合、注意すべき特徴として輪郭の処理があります。

| ![](../assets/image/surface0_alias1.gif) | → | ![](../assets/image/surface0_alias2.gif) |
| --- | --- | --- |

キャラクターの輪郭が半透明になって背景と混ざった結果、右のように表示されてしまいます。

| ![](../assets/image/surface0_alias3.gif) | → | ![](../assets/image/surface0_alias4.gif) |
| --- | --- | --- |

この様に輪郭が背景と混ざらないようにすると綺麗に色が抜けます。

!!! tip "ヒント"

    Photoshopをして作成する場合、[ClearBrain Systems](http://homepage3.nifty.com/khsoft/cbs/)（[アーカイブ](https://web.archive.org/web/20100714191818/http://homepage3.nifty.com/khsoft/cbs/)）の[シェル＆縮小サーフェス制作補助プラグインセット for Photoshop](http://homepage3.nifty.com/khsoft/cbs/software/)（[アーカイブ](https://web.archive.org/web/20070103182224/http://homepage3.nifty.com/khsoft/cbs/software/)）を使うと効率よく作業ができると思います。

    また輪郭を識別して「ふち」をつけてくれる「[ふちどり](http://ukiya.sakura.ne.jp/index.php?%E8%87%AA%E4%BD%9C%E3%82%BD%E3%83%95%E3%83%88%E4%B8%80%E8%A6%A7%2F%E3%81%B5%E3%81%A1%E3%81%A9%E3%82%8A%E3%80%82)（[アーカイブ](https://web.archive.org/web/20251119211223/http://ukiya.sakura.ne.jp/index.php?%E8%87%AA%E4%BD%9C%E3%82%BD%E3%83%95%E3%83%88%E4%B8%80%E8%A6%A7%2F%E3%81%B5%E3%81%A1%E3%81%A9%E3%82%8A%E3%80%82)）」というツールが公開されています。

## descript.txtを書く

`descript.txt`は、そのシェルの基本的な情報を設定するためのファイルです。

`descript.txt`が適切に用意されていないと、シェルがゴーストに認識してもらえません。

とりあえずは以下の内容をコピーして`descript.txt`という名前のテキストに貼り付け、自分のシェルに適切な内容へ書き替えましょう。

```
charset,Shift_JIS
type,shell
name,このシェルの名前

craftman,制作者名(英数のみで書いてください)
craftmanw,制作者名(日本語表記でも可能)
craftmanurl,制作者のURL(配布サイトurlなど)
```

charsetは基本的にShift_JISにしておいてください。

他にも色々設定できる項目はありますが、最低限必要なのは上記ぐらいです（厳密にはnameとtypeだけ必須）。

ここで取り上げていない設定や、各設定のより詳細な説明などは、「[Shell設定](../descript/shell/index.md)」のページを参照してください。

例として一つだけあげると、シェル全体の基本バルーン位置を変えるには

```
sakura.balloon.offsetx,0
sakura.balloon.offsety,0
kero.balloon.offsetx,0
kero.balloon.offsety,0
```

といった項目を書き足す事になります。

sakura.balloon.offsetがメイン側、kero.balloon.offsetが相方側のバルーン位置の変更になります。

数字を増やすとx座標はキャラクター寄りにy座標は下に表示されます。

マイナスをつけると表示位置が逆の方向になり、x座標はキャラクターから離れ、y座標は上に表示されるようになります。

着せ替えをメニューに表示する場合も`descript.txt`への記述が必要ですが、そのあたりについての説明は[着せ替えの設定](bind.md)のページをご覧ください。

## surfaces.txtを書く

まずは`surfaces.txt`という名前のテキストを作ります。

これはアニメーションの設定や、画像の合成、マウスカーソルでキャラクターを操作する時の当たり判定の設定などを行うファイルです。

「[Shell設定 - surfaces.txt](../descript/shell-surfaces/index.md)」のページも合わせて参照してください。

`surfaces.txt`を作ったら、まずは先頭に以下をコピーしてください。

```
charset,Shift_JIS

descript
{
version,1
}
```

先頭の一行は`descript.txt`のものと同じ文字コードの指定です。特に理由がなければShift_JISで構いません。

それより下の記述は、アニメーションの設定方法の書式についてのの設定です。

もしこの記述が無い場合は、アニメーション関係を旧来の定義（SERIKO/1.x）で書かねばなりません。

このページで以下登場する例は、新しい定義（SERIKO/2.0）によるものなので、注意してください。

!!! tip "ヒント"

    既に旧定義で書かれているsurfaces.txtは、以下のツールを用いて旧定義から新定義に変換することが可能です。

    - [サクラエディタ用マクロ「SERIKO1to2.js」](http://gallnuts.webcrow.jp/etc/etc.shtml)（[アーカイブ](https://web.archive.org/web/20160621201301/http://gallnuts.webcrow.jp/etc/etc.shtml)）

      使用方法：[サクラエディタ](http://sakura-editor.sourceforge.net/)を導入し、マクロとして使用します。詳細は付属のreadme.txt。

    - [surfaces.txtを旧定義から新定義に変換するツール](http://typehoon.kusakage.com/zip/SurfacesTxtConverter.zip)

      使用方法：解凍された.exeをsurfaces.txtと同じフォルダで実行してください。

### surfaces.txtを書く - 当たり判定編

サーフェスに当たり判定を定義することから始めてみましょう。

最初に、以下を`surfaces.txt`に追記してください。

```
surface0
{
}
```

これは、このブレス（\{\}中括弧）の中で、surface0について設定する、と言うような意味になります。

当たり判定に限らず、後に触れるアニメーションやelementの設定もこの中に書いて行きます。

ここに以下のように書くと、当たり判定の定義になります。

```
surface0
{
collision0,117,71,185,130,Face
collision1,115,174,174,217,Bust
}
```

上のように当たり判定１箇所ごとにcollision0、collision1、collision2と順番に書いていきます。

番号は一つのサーフェス内で重複しないようにしてください。

1サーフェス辺りのcollision最大個数は256個です。

それに続く4つの数字は座標指定です。

サーフェス画像自体の左上を0,0として、四角形の左上x,y座標、右下のx,y座標と言う並びになっています。

最後の文字列はゴースト側で用いる当たり判定の名前になります。

なお、同じ名前（上例のFace、Bust）の当り判定を複数回設定しても構いません（例えば手をHandという名前の当たり判定にしたいとき、多くの場合右手と左手で領域が分かれるはずなので、Handを指定する行も2行に分かれるでしょう）。

!!! tip "ヒント"

    当たり判定の座標の取得には[Coordin](http://ukgk.s34.xrea.com/poskoma/#content_1_11)というツールが便利です。

    Coordinに画像をドロップしドラッグで四角い当たり判定を作ります。

    自動的にクリップボードに座標がコピーされているので当たり判定の数字に貼り付けてください。

!!! tip "ヒント"

    MATERIAの場合、設定で開発インターフェイスにチェックするとオーナードローメニューから当たり判定領域を確認できるようになります。

    SSPの場合、設定→本体設定の「一般」で開発者機能をオンにして、機能→開発用パレットを開き、当たり判定を表示で確認できます。

### surfaces.txtを書く - アニメーション編

伺かにおけるアニメーション（SERIKOと呼ばれます）は、静止画を連続で描画することで表現されます。

ここではアニメーションの実行タイミング、一枚一枚の静止画の重なり方等の設定方法について簡単に紹介します。

以下surface0をまばたきをさせる例でアニメーションを説明します。

```
surface0
{
animation0.interval,sometimes
animation0.pattern0,overlayfast,100,50,0,0
animation0.pattern1,overlayfast,101,50,0,0
animation0.pattern2,overlayfast,100,50,0,0
animation0.pattern3,overlay,-1,100,0,0

collision0,117,71,185,130,Face
collision1,115,174,174,217,Bust
}
```

surface0.pngにアニメーションさせるにはこのようにsurface0と書き、その下のブレス（\{\}中括弧）内にアニメーションの内容を定義していきます。

```
animation0.interval,sometimes
```

animation\*,intervalという行は、その番号のアニメーションが実行されるタイミングの定義です。

「animation」に続く数字は、そのアニメーション定義（タイミングの設定であるintervalと、後に続く「コマ」の設定であるpatternなどのセット）のIDになります。

アニメーションIDは自由な番号でよく、連番である必要もありませんが、*同じ意味のアニメーションについて同じID*が与えられることが期待されます[※](shell.md#surfacestxtを書く---アニメーション編)。

animation0.interval,に続く「sometimes」がインターバル定義の内容です。

例のようにsometimesを指定した場合、そのアニメーションは時々（１秒当たり２分の１の確率）勝手に実行されます。

つまり「IDが0番のアニメーションは時々勝手に動く」といった指定をしていることになります。

他にどんなタイミング指定があるかについては、「Shell設定 - surfaces.txt」の[アニメーションインターバルについての節](../descript/shell-surfaces/surface-brace/h-animationinterval/sometimes.md)をご覧ください。

続けてアニメーションを構成する静止画（コマ）一枚一枚の定義を行います。

それぞれpattern0、pattern1、pattern2というように順番に書いていきます。パターン番号の抜け・重複はできません。

先頭に同じアニメーション群のID（animation\*）を入れるのを忘れないでください。

また、interval定義行と一連のpattern定義行は別々の場所に分けて書いたりせずに、連続して書くようにしてください。

```
animation0.pattern0,overlay,100,50,0,0
```

overlayの部分は描画方法の指定です。

overlayとは元の画像の上に重ねて画像を表示する描画方法です。

この他にも様々な描画方法が用意されています。

詳しくは「Shell設定 - surfaces.txt」の[サーフェス描画メソッドについての節](../descript/shell-surfaces/surface-brace/h-drowmethod/base.md)をご覧ください。

```
animation0.pattern0,overlayfast,100,50,0,0
```

100という部分は、このコマで描画するのはsurface100だという意味です。

基本的には`surface100.png`のことだと考えてよいです。

101とすれば`surface101.png`の画像が用いられます。

-1とすると、そのアニメーションの描画を停止してベース画像（上例の場合はsurface0）の表示にリセットされます。

```
animation0.pattern0,overlayfast,100,50,0,0
```

50の部分は表示時間（単位:ミリ秒）です。

そのコマに*切り替わるまでの時間*を指定してください。

そのコマ自身の表示時間ではないので注意しましょう。

```
animation0.pattern0,overlayfast,100,50,0,0
```

最後の0,0の部分はコマの表示位置です（x座標,y座標）。

元の画像からどれだけずらして表示するか指定します。

x方向は右が正、y方向は下が正です。

!!! note "注"

    #### [※1](shell.md#surfacestxtを書く---アニメーション編)

    例えばキャラクターに正面向きのポーズのsurface0と横向きのポーズのsurface5があったとして、その両方で「まばたき」アニメーションをしたいとします。

    この時、上例のようにsurface0で瞬き定義をする他に、surface5でも同じような定義をすることになりますが、横向きと正面向きという違いがあるために、コマとして用いるサーフェス（画像）は異なるはずです。

    しかし、両方同じように扱われる「まばたき」ではあるので、同じアニメーションID（例えば0）にすることが望ましいでしょう。

    このルールは特に、別項で説明する「[着せ替え](bind.md)」の場合においては必須となります。

### surfaces.txtを書く - element合成編

elementは、複数のパーツ画像を合成して1枚のサーフェスとして扱うための仕組みです。

例えば、全てのサーフェスを必ずsurface0.pngといった画像として用意しなければならないなら、キャラクターの表情を増やす場合には、例え口の形が少し違うだけであっても、表情の数だけ全身の立ち絵を用意する必要があります。

しかし、身体パーツと表情パーツを分け、それを合成することができるならば、表情を増やす場合にも、画像としては表情差分だけ用意すればよくなるので、シェル全体の容量はずいぶん減るでしょう。

さらにもし目元と口元のパーツを分ければ、目と口の組み合わせで様々な表情になるので、実際にその表情自体を作画することなしに、ある程度の表情を作り出すことさえできます。

以下がelement定義の記述例となります。

```
surface1
{
element0,overlay,body0.png,0,0
element1,overlay,face1.png,0,0
}
```

これで、「body0.png」の上に「face1.png」を重ねたものがsurface1として定義されます。

重ねたいパーツの数だけいくつでも書き足して行く事ができます。

なおこの場合surface1.pngは不要です。

```
element0,overlay,body0.png,0,0
```

「element」のすぐ後に続く数字は、そのサーフェスにおけるelementのID（通し番号）です。

IDは0から始まる連番です。数字が小さい方が、より下（画面奥側）に合成されるパーツになります。

なお、surface\*.pngのような名前のpng画像は、element0より下のパーツとみなされる点に注意してください。

```
element0,overlay,body0.png,0,0
```

続くキーワードは描画メソッドです。

基本的に[アニメーションのものと同じ](../descript/shell-surfaces/surface-brace/h-drowmethod/base.md)ですが、startやmoveなど、純粋に画像を合成するのでない一部のメソッドは使用できません。

```
element0,overlay,body0.png,0,0
```

続けて合成するファイル名を指定します。

任意名のpngファイルが指定可能です。

```
element0,overlay,body0.png,0,0
```

最後の二つの数字は合成位置の指定です（x座標,y座標）。

ベース画像に対してどれだけずらして合成するかを指定します。

x方向は右が正、y方向は下が正です。

ところで今回の例では、先述の[当たり判定](shell.md#surfacestxtを書く---当たり判定編)や[アニメーション](shell.md#surfacestxtを書く---アニメーション編)の例の時と違って、surface0ではなくsurface1にelementの定義しています。

あくまで例示についての話ではありますが、これには一応理由があります[※](shell.md#surfacestxtを書く---element合成編)。

シェル（ゴースト）そのものの動作だけ考える時には、surface0や10でelementを用いることにはまったく問題はありません。

!!! note "注"

    #### [※2](shell.md#surfacestxtを書く---element合成編)

    例えばゴーストのデータベースのようなWebサービスなどで、ゴーストのプレビューを表示したい場合を考えます。

    [先にも述べた通り](shell.md#立ち絵となる画像を用意する)、surface0とsurface10は基本サーフェスとされ、基本的に省略できません。

    つまりsurface0と10は必ずあるものと考えられますから、プレビューに用いるのには都合が良いでしょう。

    しかし、もしsurface0や10がelement合成によって構成されていると、プレビュー表示者はelement定義を読み取って意図どおりに合成する必要が出てきてしまいます。

    これは人力はもとよりプログラムで自動化するシステムにおいてもいくらかの障壁になります。

    従って、そうしたサービスの利用を視野に入れる場合には、surface0と10は実体のpngとして用意した方がよいかもしれません。

    なお、こうしたプレビュー表示を行っているサービスとして、更新フィード「[SiReFaSo](https://sirefaso.appspot.com/)（[アーカイブ](https://web.archive.org/web/20170423052451/https://sirefaso.appspot.com/)）」があげられます。

## readme.txtを書く

`readme.txt`というファイルがあるとオーナードローメニューやインストール時などに表示できます。

省略できますが、ゴーストの作者とシェル作者が異なる場合などは、連絡先を明記した方がよいかもしれません。

シェルの説明や連絡事項など必要な事を記入してください。

readmeも他のファイル同様、1行目にcharset,UTF-8などと書いておくか、BOMを含んでおけばShift JIS以外も使えます。

## 半透明のサーフェスについて

半透明にするには半透明にしたい画像と同じファイル名の「pna」を作ります。

例えば`surface0.png`に対して`surface0.pna`となります。

SSPの場合、[element合成](shell.md#surfacestxtを書く---element合成編)のパーツにも用意できます。`face1.png`に対して`face1.pna`といった具合です。

pnaは透明度をグレースケールで表したpngを単にリネームしたものです。

pnaで完全に白くした部分が不透明、完全に黒くした部分が透明となり、その中間が半透明となります。

| ![](../assets/image/surface0_png1.jpg) | → | ![](../assets/image/surface0_pna.jpg) | → | ![](../assets/image/surface0_png2.jpg) |
| --- | --- | --- | --- | --- |
| surface0.png |  | surface0.pna |  | デスクトップの表示 |

半透明の部分はキャラクターとしてクリックできます。

ですので透明部分は完全な黒(RGBが0,0,0)色にしてください。

またSSPの場合、pnaを用いずに、`surface*.png`画像をアルファチャンネル付きPNGとして作成し、そのアルファチャンネルを透明度として利用することができます。

その場合、`descript.txt`に以下の記述を追加する必要があります。

```
seriko.use_self_alpha,1
```

なおアルファチャンネル付きPNGの作成方法自体は各種ペイントソフトなどの説明を参照してください（ソフトによっては扱えないこともあります。透明度付きPNG、32bitPNG、αPNGなどのキーワードでも検索してみてください）。

## 追加シェルのネットワーク更新について

SSPでは、シェル自体にネットワーク更新機能をつけることができます。

詳しくは「[ネットワーク更新への対応](update.md)」のページをお読みください。

## 着せ替えについて

伺かでは、着せ替えはアニメーションの一種として設定されます。

詳しくは「[着せ替えの設定](bind.md)」のページをお読みください。

## 複数のサーフェスで共通の設定をまとめる

例えばキャラクターの姿勢が同じサーフェスがいくつもある場合、当たり判定やアニメーション指定なども全く同じというサーフェスが存在するかもしれません。

そうした場合、それぞれのsurfaceのブレスに何度も同じ設定をコピペする以外にも、便利な記述方法がいくつかあります。

ただし、そのうちのほとんどは*SSP限定*の方法です。

詳細は「Shell設定 - surfaces.txt」のページ内の「[surface\*ブレスで可能なID指定](../descript/shell-surfaces/surface-brace/caption_surfacebraceid.md)」をご覧ください。

## オーナードローメニューを設定する

オーナードローメニュー（右クリックメニュー）の背景画像や文字色なども、シェルで設定できます。

詳しくは「[オーナードローメニューの設定](ownerdraw.md)」を参照してください。

## サムネイル画像を設定する

オーナードローメニューのシェル選択で、シェルにカーソルが乗った時にサムネイル画像を表示することができます。

シェルが複数あるなどして一目でわかりやすくしたい場合などに用意するとよいでしょう。

`thumbnail.png`という画像が同じフォルダに入っていれば自動的に使用されます。

### 使用例

原稿に記述例はありません。

### 関連項目

- [manual/shell.md](manual/shell.md)
- [dev/bind.md](dev/bind.md)
- [descript/shell-surfaces/surface-brace/h-animationinterval/sometimes.md](descript/shell-surfaces/surface-brace/h-animationinterval/sometimes.md)
- [descript/shell-surfaces/surface-brace/h-drowmethod/base.md](descript/shell-surfaces/surface-brace/h-drowmethod/base.md)
- [dev/update.md](dev/update.md)
- [descript/shell-surfaces/surface-brace/caption_surfacebraceid.md](descript/shell-surfaces/surface-brace/caption_surfacebraceid.md)
- [dev/ownerdraw.md](dev/ownerdraw.md)

- 目次: dev/index.md

---

## 着せ替えの設定

<!-- source: dev/bind.md -->
**分類:** HowTo

### 書式

`着せ替えの設定`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

## 着せ替え

伺かのシェルには*着せ替え*を持たせることができます（着せ替え自体の説明は「Shell設定 - surfaces.txt」の「[着せ替え（MAYUNA）](../descript/shell-surfaces/surface-brace/introduction_mayuna.md)」を参照）。

着せ替えを利用すれば、オーナードローメニューから選択した場合に、単一のシェル内でキャラクターの外見の一部を切り替えたり、オン・オフすることができるようになります。

SSPの場合は[さくらスクリプトの命令](../list/sakura-script/surface/bang-bind.md)からも着せ替えを切り替えることが可能です。

着せ替えはMATERIA、SSPのみ可能で、CROWでは着せ替え初期配置のみで表示されます。

ただし、MATERIAはバグにより`\0`側しか着せ替えメニューが表示されません。

従って`\1`以降も含めて完全に実装されているのは実質SSPのみとなっています。

なおこのページの解説は、アニメーションの設定自体には一定の理解がある事が前提となっています。

アニメーション設定については、「シェルの作成」のページの「[surfaces.txtを書く - アニメーション編](shell.md#surfacestxtを書く---アニメーション編)」の節を参照してください。

## 目次

1. [surfaces.txtでの設定](bind.md#surfacestxtでの設定)
2. [descript.txtでの設定](bind.md#descripttxtでの設定)

1. （準備中）SSPの着せ替えメニュー設定あれこれ
2. （準備中）動きのある着せ替え
3. （準備中）ある着せ替えが他の着せ替えの前後にまたがる三次元構造の場合

## surfaces.txtでの設定

```
surface0
{
animation0.interval,bind
animation0.pattern0,add,100,0,0,0
animation0.pattern1,add,101,0,20,35
animation0.pattern2,reduce,102,0,0,0
animation0.pattern3,add,103,0,0,0
}
```

上記のように、intervalにbindを指定したアニメーションが、着せ替えになります。

add、reduceといった描画メソッドについては後述します。

ウェイト指定は0になっていますが、intervalがbindのアニメーションの（つまり着せ替えの）設定の場合、ウェイトに何を指定しても無視されます。

X座標・Y座標のオフセット位置指定は普通のアニメーションパターンと同様に指定できます。

また、animation0の「0」と言う数字は、アニメーションのIDですが、着せ替えの場合特にこのIDが重要になります。

### 着せ替えの描画メソッドについて

本家伺かでは着せ替えは基本的にbind、add、reduce、insertの4つのメソッドを使う事になっていました。

SSPでは、それに加えてbase、overlay、overlayfast、replace、interpolate、asisなどのメソッドが、通常のアニメーションと共通して使える事になっています。

ただし、startやstop、moveなどの単純に画像を合成するのでないメソッドは使用できません。

## descript.txtでの設定

descript.txtで行う内容は、一言で言えば着せ替えをオーナードローメニューの着せ替えメニューに表示するための準備です。

以下のように記述します。

```
sakura.bindgroup0.name,服,エプロンドレス,apron.png
sakura.bindgroup1.name,リボン,白リボン,ribbonwhite.png
sakura.bindgroup2.name,服,黒服,black.png
sakura.bindgroup3.name,リボン,黒リボン,ribbonblack.png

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

上記のように記述することで本体側の着せ替えメニューに「エプロンドレス」「黒服」「白リボン」「黒リボン」

相方側のメニューに「ネクタイ」「腕章」「腕」が出現し、それらを自由に着脱することができるようになります。

?.bindgroup\*は左から順に、カテゴリ名、パーツ名、サムネイルファイル名をカンマで区切って記述します。

この時「bindgroup\*」の\*の数字は、surfaces.txtで設定した着せ替えのアニメーションIDと対応します。

従って、全サーフェス間で、同じ服（着せ替え）に同じアニメーションIDが与えられていなければならないことに注意してください。

?.bindgroup\*.defaultは、アニメーションIDが「\*」の着せ替えを、そのシェルの着せ替えの初期値としてを設定します。

上例の設定ではデフォルトでエプロンドレス＆白リボン、ネクタイ＆黒腕章になります。

0を指定もしくは省略すると着せ替えOFF状態となる。

?.menuitem\*,\* はメニュー項目の構造を表しています。

メニュー表示順に番号を割り振り、カンマで区切りbindgroup\*の\*にあたる番号を指定します（ここでの指定はアニメーションIDではないので注意）。

bindgroupIDの代わりに「-」と記述すると、メニュー内のその位置にセパレータ（区切り線）が表示されます。

上例だと本体側着せ替えメニューの表示は、上から順に黒服、黒リボン、（セパレータ）、エプロンドレス、白リボンとなります。

サムネイルはメニュー選択時のガイドとして表示されます。

不要な場合省略して構いませんが、着せ替えの数が多い場合や、名前から着せ替え内容を連想し難いような場合には指定してあると便利でしょう。

## SSPの着せ替えメニュー設定あれこれ

準備中

## 動きのある着せ替え

準備中

## ある着せ替えが他の着せ替えの前後にまたがる三次元構造の場合

準備中

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell-surfaces/surface-brace/introduction_mayuna.md](descript/shell-surfaces/surface-brace/introduction_mayuna.md)
- [list/sakura-script/surface/bang-bind.md](list/sakura-script/surface/bang-bind.md)
- [dev/shell.md](dev/shell.md)

- 目次: dev/index.md

---

## オーナードローメニューの設定

<!-- source: dev/ownerdraw.md -->
**分類:** HowTo

### 書式

`オーナードローメニューの設定`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

オーナードローメニュー（右クリックメニュー）の表示を設定する方法について解説します。

ファイル構成の「[オーナードローメニュー](../manual/owner-draw-menu.md)」もあわせて参考にしてください。

設定は、シェルの`descript.txt`に記載するか、リソース取得用に発行されるいくつかのSHIORI Eventに対するレスポンスとして設定します。

## 目次

1. [シェルのdescript.txtで設定する](ownerdraw.md#シェルのdescripttxtで設定する)
2. [SHIORI Eventで設定する](ownerdraw.md#shiori-eventで設定する)

## シェルのdescript.txtで設定する

シェルの`descript.txt`で設定できるのは通常時・選択中の背景およびサイドバーとして使われる３枚の画像と、文字色です。

SSPのみ、文字サイズおよびフォントの指定も可能です。

また着せ替えメニューの項目の配置などもシェルの`descript.txt`で行いますが、これについては「[着せ替えの設定](bind.md)」のページを参照してください。

なお、同じ項目についてSHIORI Eventを利用する方法でも同時に設定されている場合、SHIORI Eventによる設定が優先されますので注意してください。

SSPではゴーストの`descript.txt`（`ghost/master/descript.txt`）にも同じ項目を書けます。シェルの`descript.txt`にも同じ項目がある場合は、シェル側が優先されます。

以下が`descript.txt`による記述の例です。

```
menu.background.bitmap.filename,background.png
menu.foreground.bitmap.filename,foreground.png
menu.sidebar.bitmap.filename,sidebar.png

menu.background.alignment,lefttop
menu.foreground.alignment,lefttop
menu.sidebar.alignment,bottom

menu.background.font.color.r,0
menu.background.font.color.g,0
menu.background.font.color.b,0
menu.foreground.font.color.r,0
menu.foreground.font.color.g,0
menu.foreground.font.color.b,255
menu.separator.color.r,0
menu.separator.color.g,0
menu.separator.color.b,0
menu.disable.font.color.r,120
menu.disable.font.color.g,120
menu.disable.font.color.b,120
```

各行の詳細は、「[Shell設定](../descript/shell/descript-txt/menu.font.name.md)」にありますが、以下大まかに説明します。

```
menu.background.bitmap.filename,background.png
menu.foreground.bitmap.filename,foreground.png
menu.sidebar.bitmap.filename,sidebar.png
```

上記三行は、オーナードローメニューに使われる3種類の画像それぞれについての設定です。

backgroundは、通常時のメニュー背景です。

foregroundは、選択されている項目の背景画像です。少しわかり難いですが、オーナードローメニューの現在カーソルが載っている部分だけ、foreground画像のその位置の部分でbackground画像から置き換わります。

sidebarは、オーナードローメニューの左側に付属する画像です。

[![オーナードローメニューに使われる三つの画像](../assets/image/ownerdraw_materials.png)](../assets/image/ownerdraw_materials.png)

[![オーナードローメニューの表示](../assets/image/ownerdraw_view.png)](../assets/image/ownerdraw_view.png)

*上が使われる3つの画像、下が実際の表示（例:Emily/Phase4.5）*

```
menu.background.alignment,lefttop
menu.foreground.alignment,lefttop
menu.sidebar.alignment,bottom
```

上記三行は、3種類の画像それぞれの配置についての設定です。

background、foregroundの画像は上例の場合左上を起点に配置され、もしメニューの文字数や項目数の関係で、メニューが背景画像よりも大きくなる時、はみ出す領域の右側及び下側は、それぞれ画像の右端と左端の色が延長されて表示されます。

```
menu.background.font.color.r,0
menu.background.font.color.g,0
menu.background.font.color.b,0
menu.foreground.font.color.r,0
menu.foreground.font.color.g,0
menu.foreground.font.color.b,255
menu.separator.color.r,0
menu.separator.color.g,0
menu.separator.color.b,0
menu.disable.font.color.r,120
menu.disable.font.color.g,120
menu.disable.font.color.b,120
```

上記は文字色の設定です。

backgroundは通常時のメニュー文字色、foregroundは項目にカーソルが載っている時の文字色、separatorはメニューの区切り字の色、disableは例えば着せ替えがないシェルでの着せ替えメニューやネットワーク更新に非対応なゴーストでのネットワーク更新の項目など、非アクティブな項目の文字色です。

RGBカラーのそれぞれの色要素について、0～255の数値で指定します。rgb全てが255なら白、全てが0なら黒になります。

## SHIORI Eventで設定する

シェル側`descript.txt`による設定と同様の設定に加え、メニュー各項目の表示名や、お気に入り・ポータルのリンク集について内容の設定が可能です。

なお、同じ項目についてシェル側`descript.txt`に設定があったとしても、SHIORI Eventによる設定が優先されます。

メニューに関するリソースを取得するためのSHIORI Eventに対して、どのように値を設定し・返却するかは各SHIORIの解説を参照する必要があります。

例えば里々の場合は以下のページが参考になるでしょう。

[里々wiki - 右クリックメニュー](http://soliton.sub.jp/satori/index.php?%B1%A6%A5%AF%A5%EA%A5%C3%A5%AF%A5%E1%A5%CB%A5%E5%A1%BC)

その他どのようなSHIORI Eventがあるかについては「[SHIORI Resource](../list/shiori-resource/ownerdraw-image/menu.sidebar.bitmap.filename.md)」のページを参照してください。

### 使用例

原稿に記述例はありません。

### 関連項目

- [manual/owner-draw-menu.md](manual/owner-draw-menu.md)
- [dev/bind.md](dev/bind.md)
- [descript/shell/descript-txt/menu.font.name.md](descript/shell/descript-txt/menu.font.name.md)
- [list/shiori-resource/ownerdraw-image/menu.sidebar.bitmap.filename.md](list/shiori-resource/ownerdraw-image/menu.sidebar.bitmap.filename.md)

- 目次: dev/index.md

---

## エラーメッセージの解消

<!-- source: dev/shell-error.md -->
**分類:** HowTo

### 書式

`エラーメッセージの解消`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

## エラーメッセージの解消

開発をしていると、時々SSPがこんなエラーを吐いた、というバグ報告に出くわすことがあります。<br />
ここでは、エラーメッセージの解消方法について、いくつか参考になる情報を列挙しています。<br />
完全に解決するためのマニュアルではありませんが、ちょっとしたヒントになるとは思います。

## 目次

1. [～ 存在していません。](shell-error.md#-存在していません)
2. [旧定義/新定義がどうこう言われた](shell-error.md#旧定義新定義がどうこう言われた)

## ～ 存在していません。

最もよく表示されがちなエラーです。だいたいの場合はアニメーションIDの誤記とか、定義を書き損ねたとか、簡単に修正できる場合が多いのですが、一部対処に悩むものもあります。

### \[GHOST\]default(master) shell 存在していません。

伺かの仕様上、shell/masterフォルダは必ず必要で、無いと互換性の問題が発生します。<br />
ただし、どうしてもmasterシェルを作りたくない場合は、以下の定義で回避できます。

[seriko.defaultsurfacedirectoryname](../descript/ghost/descript-txt/seriko.defaultsurfacedirectoryname.md)

### \[SERIKO\]Surface=0(または10) 存在していません。

伺かの仕様では、0番と10番サーフェスは特殊な扱いで、存在しない番号を`\s`タグで指定した時などに代わりに表示する「デフォルトサーフェス」となります。<br />
0番はともかくとしても、10番を作りたくない場合はそれなりにあると思うので、以下の定義を追加してみてください。

[sakura.seriko.defaultsurface](../descript/shell/descript-txt/sakura.seriko.defaultsurface.md)

[kero.seriko.defaultsurface](../descript/shell/descript-txt/kero.seriko.defaultsurface.md)

[char\*.seriko.defaultsurface](../descript/shell/descript-txt/char-star-.seriko.defaultsurface.md)

## 旧定義/新定義がどうこう言われた

「旧定義を使用しているのに、新しい定義方法が使われている」<br />
「新定義を使用しているのに、旧い定義方法が使われている」<br />
などのようなエラーメッセージに出くわした場合、以下を見てみてください。

[descript - version](../descript/shell-surfaces/descript-brace/version.md)

[SERIKOの旧定義と新定義について](../descript/shell-surfaces/surface-brace/caption_seriko-redefine.md)

場合によっては、以下をsurfaces.txtの一番上に追加するだけでエラーが出なくなる時もあります。

```
descript
{
version,1
}
```

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/ghost/descript-txt/seriko.defaultsurfacedirectoryname.md](descript/ghost/descript-txt/seriko.defaultsurfacedirectoryname.md)
- [descript/shell/descript-txt/sakura.seriko.defaultsurface.md](descript/shell/descript-txt/sakura.seriko.defaultsurface.md)
- [descript/shell/descript-txt/kero.seriko.defaultsurface.md](descript/shell/descript-txt/kero.seriko.defaultsurface.md)
- [descript/shell/descript-txt/char-star-.seriko.defaultsurface.md](descript/shell/descript-txt/char-star-.seriko.defaultsurface.md)
- [descript/shell-surfaces/descript-brace/version.md](descript/shell-surfaces/descript-brace/version.md)
- [descript/shell-surfaces/surface-brace/caption_seriko-redefine.md](descript/shell-surfaces/surface-brace/caption_seriko-redefine.md)

- 目次: dev/index.md

---

