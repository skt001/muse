# 規格

出典: UKADOC project「UKADOC」 https://ukatech.shillest.net/ukadoc-spec/ (各ページの Markdown 原稿)。ライセンスは CC BY 4.0 https://creativecommons.org/licenses/by/4.0/deed.ja です。原著作者は UKADOC project です。

原稿範囲: `spec/`（80 項目）。項目は原稿の目次順です。各項目の末尾に原稿パスを示すコメントがあります。

## SHIORI/3.0

<!-- source: spec/shiori3/chapter0.md -->
**分類:** 規格

### 書式

`SHIORI/3.0`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

参考：[SHIORI/3.0](http://usada.sakura.vg/contents/specification2.html#shioriprotocol)（外部サイト） [SHIORI/2.x](http://usada.sakura.vg/contents/shiori.html)（外部サイト）

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: spec/shiori3/index.md

---

## 実装対応状況の検知

<!-- source: spec/shiori3/capability.md -->
**分類:** 規格

### 書式

`実装対応状況の検知`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

拡張ヘッダの実装対応状況については、[ID: capability](../../list/shiori-event/notify/capability.md)でSHIORI実行の初期に通知される。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event/notify/capability.md](list/shiori-event/notify/capability.md)

- 目次: spec/shiori3/index.md

---

## request

<!-- source: spec/shiori3/request.md -->
**分類:** 規格

### 書式

`request`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

原稿に説明文はありません。

### 使用例

```
GET SHIORI/3.0
Charset: UTF-8
Sender: SSP
SenderType: internal,raise
SecurityLevel: local
Status: choosing,balloon(0=0)
ID: OnFirstBoot
BaseID: OnBoot
Reference0: 1
```

※改行コードはCR+LF。<br />
※最後は空行（前行の終端と合わせて(CR+LF)x2）で終わること。

- **メソッド**:

  - **GET**: レスポンスのValueヘッダでなにかしらを返すことを前提としているメソッド。
  - **NOTIFY**: 何も値を返さないことを前提としているメソッド。レスポンスのValueヘッダは無視される。<br />
    主に何かしらのモードの制約で「喋れない」状態の時や、起動直後の状態通知イベントに使用される。<br />
    同じID(イベント名)でGET/NOTIFYの両方とも使われる場合があるので注意。

- **Charset**: 文字コード。最初の行、または少なくとも文字コードがASCII範囲以外の行の前が望ましい。

- **Sender**: イベント送信元。

- **SenderType \[SSP 2.5.05～拡張\]**: イベント送信元の属性。下記の通り。複数ある場合はカンマでつなげたもの。<br />
  ID: OnTranslateについては、トランスレート元のイベントの属性を引き継ぐ。

  - **internal**: アプリケーション内部からのイベント。
  - **external**: アプリケーション外部からのイベント。
  - **sakuraapi**: Sakura APIによって起こされたイベント。
  - **embed**: `\![embed]`タグによって起こされたイベント。
  - **raise**: `\![raise]`タグによって起こされたイベント。
  - **property**: プロパティシステムの参照命令の結果起こされたイベント。
  - **plugin**: プラグインによって起こされたイベント。
  - **sstp**: SSTPによって起こされたイベント。
  - **communicate**: コミュニケート仕様によって起こされたイベント。

- **SecurityLevel**: スクリプト実行時のセキュリティレベル。下記のいずれか。<br />
  ID: OnTranslateについては、トランスレート元のイベントの属性を引き継ぐ。<br />
  できるだけ最初のほうの行で通知される。少なくともIDヘッダより前に現れる。

  - **local**: 実行中の端末内からの通知。
  - **external**: 実行中端末の外部からの通知。

  externalの場合は実行中マシンの外部からの通知なので、セキュリティ的に取り扱いに注意を要する。<br />
  SenderTypeのinternal/externalとは別の概念であり、アプリケーション外から発生したイベントであっても、安全とみなして良いものはlocal判定となるので、SenderTypeがexternalでもSecurityLevelがlocalとなる場合がある。

- **SecurityOrigin \[SSP拡張\]**: 送信元サーバを示すURL風の文字列。以下の形式となる。[HTTPヘッダのOrigin](https://developer.mozilla.org/ja/docs/Web/HTTP/Headers/Origin)と考え方は同じ。<br />
  SecurityOrigin: null<br />
  SecurityOrigin: &lt;scheme\>://&lt;hostname\><br />
  SecurityOrigin: &lt;scheme\>://&lt;hostname\>:&lt;port\><br />
  scheme は通常、http,https,sstpのいずれか。hostnameは送信元サーバ名かIP。portは返信受付可能なポート。<br />
  SSTPなどでヘッダが指定されていない、そもそも送信元の概念がないなど、情報なしの場合はnullとなる。<br />
  SSTP仕様のSecurityOriginも参照すること。

- **Status \[SSP拡張\]**: ゴーストの実行状態。下記の通り。複数ある場合はカンマでつなげたもの。

  - **talking**: 喋っている途中
  - **choosing**: 選択肢表示中
  - **minimizing**: 最小化中
  - **induction**: `\![enter,inductionmode]`中
  - **passive**: `\![enter,passivemode]`中
  - **timecritical**: タイムクリティカルセクション(`\t`)中
  - **nouserbreak**: `\![enter,nouserbreak]`中
  - **online**: ネットワーク通信中
  - **opening(種類)**: 入力ボックス等が開いている。<br />
    複数種類が開いている場合は/区切りで列挙される。<br />
    "dialog"はファイル選択・カラーピッカー等。<br />
    例：opening(communicate/input/teach/dialog)
  - **balloon(ID群)**: バルーンが表示状態。<br />
    キャラクターID=バルーンID の形式で列挙される。<br />
    複数開いている場合は/区切りで列挙される。<br />
    例：balloon(0=2/1=0) で、`\0`が大きいバルーン、`\1`が通常のバルーンを表示中の意。

- **ID**: イベント名、またはテキストリソースの識別子。

- **BaseID \[SSP拡張\]**: 互換可能な基本のイベント名。<br />
  例：OnFirstBootはOnBootと互換で、かつOnFirstBootはOnBootの亜種なので、OnFirstBootのBaseIDにはOnBootが入る。

- **Reference\***: イベントに付随する追加情報群。Referenceの後には数字が入る。入れられる行数は制限なし（メモリが許す限り）

- **X-SSTP-PassThru-(任意の文字列) \[SSP 2.5.05～拡張\]**: SSTPからイベント通知が来た場合に限り、SSTPのリクエストヘッダ内で"X-SSTP-PassThru-"ではじまるものがそのまま通知される。<br />
  SSTP以外の時は追加されない。

### 関連項目

- 目次: spec/shiori3/index.md

---

## response

<!-- source: spec/shiori3/response.md -->
**分類:** 規格

### 書式

`response`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

原稿に説明文はありません。

### 使用例

```
SHIORI/3.0 200 OK
Charset: UTF-8
Sender: AYA
Value: \1\s[10]\0\s[0]\e
```

※改行コードはCR+LF。<br />
※最後は空行（前行の終端と合わせて(CR+LF)x2）で終わること。

- **ステータスコード**: HTTPと同じく、200番台が成功、ほかはなにかしらの失敗（エラー）を示す。<br />
  現在主に使用されているのは下記の通り。

  - **200**: 200 OK<br />
    成功、返り値(Value)あり。
  - **204**: 204 No Content<br />
    成功、返り値なし。
  - **311**: 311 Not Enough<br />
    ID: OnTeach (SHIORI/2系のTEACHメソッド)において、さらなる追加情報を必要とすることを示す。<br />
    入力ボックスを再度開いてユーザーに問い合わせ、入力完了後に入力文字列を含むReferenceを追加する。
  - **312**: 312 Advice<br />
    ID: OnTeach (SHIORI/2系のTEACHメソッド)において、直近で入力された文字列が解釈不能のため破棄すべきことを示す。<br />
    一番最後のReferenceを破棄し、入力ボックスを再度開いてユーザーに問い合わせ、入力完了後に入力文字列を含むReferenceを追加する。
  - **400**: 400 Bad Request<br />
    リクエスト文字列が解釈不能だった。
  - **500**: 500 Internal Server Error<br />
    SHIORI内部でなにかしらのエラーが起き、レスポンスを返せなかった。

- **Charset**: 文字コード。最初の行、または少なくとも文字コードがASCII範囲以外の行の前が望ましい。

- **Sender**: 送り主。通常はSHIORIの名前。

- **Value**: 喋りたいスクリプト。

- **ValueNotify \[SSP拡張 2.5.35\]**: *\[実験的機能\]*<br />
  リクエストメソッドがNOTIFYの場合でもSakuraScriptを実行するための拡張機能。<br />
  このヘッダでSakuraScriptを返すと、即時実行される。GETの場合はValueヘッダのスクリプトを実行する前に実行される。<br />
  実行できるタグは極めて限られ、他のタグやその他文字列は全て無視される。<br />
  <del>メソッドがNOTIFYでない時や、Valueヘッダがすでにある時は無視される。</del> 2.6.76で制限廃止<br />
  現在実行できるタグは以下の通り：

  - `\![sound]`
  - `\![set,trayicon]`
  - `\![set,trayballoon]`
  - `\![raise]`
  - `\![raiseother]`
  - `\![raiseplugin]`
  - `\![timerraiseother]`
  - `\![timerraiseplugin]`
  - `\![notify]`
  - `\![notifyother]`
  - `\![notifyplugin]`
  - `\![get,property]` ＋2.6.82
  - `\![set,property]` ＋2.6.82
  - `\![gamepad,keyassign]` ＋2.9.45
  - `\![gamepad,keyunassign]` ＋2.9.45
  - `\![gamepad,keyclear]` ＋2.9.45

- **SecurityLevel \[SSP拡張\]**: 下記のいずれか。

  - **local**: 実行中の端末内からのスクリプト相当のセキュリティレベル。
  - **external**: 実行中の端末の外部からのスクリプト相当のセキュリティレベル。

  喋りたいスクリプトのSecurityLevel。externalだと一部のスクリプトがセキュリティ機能により実行不能になる。

- **Marker \[SSP拡張\]**: バルーンマーカー(バルーン下側の追加情報)に表示したい文字列。

- **ErrorLevel \[SSP拡張\]**: SHIORI内部で起きたエラーのレベル。下記のいずれか。複数のエラーを表現したい時はバイト値1で区切る。

  - **info**: 情報。エラーではない。
  - **notice**: 通知。エラーとは言い難いものの修正すべき記述など。
  - **warning**: 警告。記述ミスなどがあり、処理は停止していないが対処したほうがいいもの。
  - **error**: 通常のエラー。記述ミスなどで何か処理が停止して再開できない。
  - **critical**: 致命的エラー。errorより酷く、すぐに何かしら対処をしたほうが良いもの。

  このヘッダがある場合は、ユーザーになにかしらのエラーが起きたことが通知される。<br />
  通知されるレベルはユーザーが設定変更可能。通常はerror以上。<br />
  SSPの場合はエラーログに記録され、エラーアイコンが通知領域に出る。

- **ErrorDescription \[SSP拡張\]**: SHIORI内部で起きたエラーの詳細情報。ErrorLevelがある場合のみ有効。<br />
  複数のエラーを表現したい時はバイト値1で区切る。<br />
  ErrorLevelとErrorDescriptionの要素数は必ず同じでないといけない。

- **BalloonOffset \[SSP拡張\]**: バルーンのオフセット値(X,Y)。

- **Reference0**: コミュニケートを送りたい場合、ゴーストの`\0`側の名前。

- **Reference1～**: コミュニケートの追加情報。<br />
  レスポンスのReference1＝SSTP CommunicateのReference0＝受け手のOnCommunicateのReference2<br />
  互換性の問題で以上のようにずれてしまうことに注意。

- **Age \[SSP拡張\]**: コミュニケートの世代数。初回はゼロ。やりとりを重ねるたびに+1。<br />
  SSP拡張だが、実質はSHIORI/2.x互換処理。

- **MarkerSend \[SSP拡張\]**: コミュニケート中に「相手側に」表示したいバルーンマーカー文字列。<br />
  SSTPのMarkerヘッダとして送信される。

- **X-SSTP-PassThru-(任意の文字列) \[SSP 2.5.03～拡張\]**: SSTPからイベント通知が来た場合のレスポンスに限り、このヘッダがSSTPのレスポンスにそのまま追加される。<br />
  SSTP以外の時は無視される。<br />
  複数のヘッダを指定可能だが、複数返したい場合はヘッダ名を変えること。<br />
  （旧ヘッダ名：X-SSTP-Return- は廃止予定）

### 関連項目

- 目次: spec/shiori3/index.md

---

## SSTP/1.x

<!-- source: spec/sstp/chapter0.md -->
**分類:** 規格

### 書式

`SSTP/1.x`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

参考：[SSTP](http://usada.sakura.vg/contents/sstp.html)（外部サイト）

現在のところDirectSSTPについてはWindowsの仕様に大きく依存しており、他OSでの実装を想定していません。<br />
IPCの仕組み自体は他OSにも存在するため、別途仕様を規定することが望ましいと思われます。<br />
もし仕様が決定した場合は別途掲載を考えておりますので、[Ukadoc Project](https://github.com/ponapalt/ukadoc)までご連絡ください。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: spec/sstp/index.md

---

## 概要

<!-- source: spec/sstp/sstp.md -->
**分類:** 規格

### 書式

`概要`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

SSTPはゴースト間の汎用通信仕様です。単純なSakuraScriptの再生や、外部からのイベント通知等に使えます。<br />
通信は基本的にはTCP/IPで行われます。ポート9801または9821(SSPのみ)をリスニングしており、SSTPプロトコルに従ってリクエストを投げると、処理結果が返ってきます。<br />
セキュリティ上の都合で、現在は設定を変更しない限りlocalhost限定でのリスニングとなり、端末外部からは通信できません。また、昔はポート11000番もリスニングしていましたが、マルウェアによる通信と誤認されたことから現在では廃止されています。<br />
起動時に待ち受け先を一時的に指定する[--sstp-listen](https://ukatech.shillest.net/ukadoc-ssp/functions/option/#一般オプション)など、SSPの起動オプションについては[SSPヘルプの起動オプション](https://ukatech.shillest.net/ukadoc-ssp/functions/option/)を参照してください。<br />
[IANAのPort number registry](https://www.iana.org/assignments/service-names-port-numbers/service-names-port-numbers.xhtml?search=sakura+script)には7743と9801番が登録されていますが、実運用されているのは9801番のみです。<br />
同じ略称のプロトコルにMicrosoftが策定したVPN通信のためのSecure Socket Tunneling Protocolがありますが、技術上の関連性はありません。<br />
既定では毎回通信終了時に切断されます。頻繁に通信する場合は、HTTPと同様の[keep-alive](keepalive.md)で接続を使い回すことができます \[SSP 2.9.03\]。

### 使用例

原稿に記述例はありません。

### 関連項目

- [spec/sstp/keepalive.md](spec/sstp/keepalive.md)

- 目次: spec/sstp/index.md

---

## Direct SSTP

<!-- source: spec/sstp/direct.md -->
**分類:** 規格

### 書式

`Direct SSTP`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

Direct SSTPはOSに強く依存したIPCの仕組みを利用した通信仕様です。プロトコル仕様は(Socket) SSTPと同じですが、比較的処理が重いTCP/IPを使用せず、直接ゴーストを指定して軽量な通信を行うことを目的としています。<br />
現在のところWindows上のみ仕様が決まっており、下記の通りとなります。

[WM_COPYDATA](https://docs.microsoft.com/en-us/windows/win32/dataxchg/wm-copydata)をSendMessage系関数で送信(Postは不可)<br />
SendMessageのhWnd = 通信先ゴーストのHWND [FMOから取得](../fmo-mutex/index.md)<br />
wParam = 返信先の「自身の」HWND レスポンスはWM_COPYDATAを指定したHWND（ウインドウ）で受ける。<br />
lParam = [COPYDATASTRUCT](https://docs.microsoft.com/en-us/windows/win32/api/winuser/ns-winuser-copydatastruct)へのポインタ<br />
copydatastruct.lpData = SSTPプロトコルに従った文字列<br />
copydatastruct.cbData = 文字列の長さ<br />
copydatastruct.dwData = 9801<br />
備考：<br />
送信側は安全のためlpDataにゼロ終端の文字列を用意し、cbDataにはゼロ終端を含むことが望ましい。<br />
受信側は安全のためゼロ終端を期待せず、必ずcbDataを考慮して処理を行うこと。<br />
受信側は通信先として指定されたHWNDを、受信すべきゴーストがSSTPプロトコル内で指定されたものと同等として取り扱い、できる限りそのゴーストを優先する。<br />
受信側・送信側共にウインドウを1つ以上持つGUIアプリのみを想定しており、コンソールアプリでは使用できない。

同じ方法でSAORI/1.0の要求を送り、ベースウェアの内蔵モジュールを呼び出すこともできます。[SAORI over DirectSSTP](../saori-ex/index.md)を参照してください。\[SSP 2.9.13\]

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: spec/sstp/index.md

---

## keep-alive

<!-- source: spec/sstp/keepalive.md -->
**分類:** 規格

### 書式

`keep-alive`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

SSP 2.9.03以降、(Socket) SSTPでもHTTPと同様のkeep-aliveにより、1本のTCP接続で複数のリクエストを続けて送ることができます \[SSP 2.9.03\]。<br />
接続確立の手間を省けるので、短い間隔で何度もSSTPを送るクライアントに向いています。

- requestに `Connection: keep-alive` ヘッダを付けたときだけ接続が維持されます(HTTP/1.0と同じ明示指定方式)。付けなければ従来どおり応答後に切断され、応答の内容も従来と変わりません。
- SSTP/1.xのみが対象です。それ以外のバージョンではConnectionヘッダは無視され、常に切断されます。
- Direct SSTPは接続の概念が無いため対象外です。SSTP over HTTPはHTTP側のkeep-aliveの規則に従います([SSTP over HTTP](http.md)参照)。
- requestにConnectionヘッダがあった場合、responseにも必ずConnectionヘッダが付きます。<br />
  `Connection: keep-alive` と `Keep-Alive: timeout=秒数` が返れば接続は維持されています。<br />
  `Connection: close` が返った場合は応答後に切断されます(同時に維持できる接続数の上限に達した場合など)。
- 接続が維持される応答では、追加データがあれば必ずCharsetとContent-Lengthヘッダが付き、追加データの後ろに空行は付きません。追加データが無ければヘッダ直後の空行で終わります。<br />
  また、切断される従来の応答の末尾に付いていたゼロ終端(0x00)は送られません。応答の終わりは空行とContent-Lengthだけで判断してください。
- 次のrequestは、前のresponseを受け取り終えてから送ってください(パイプライン非対応)。responseより先に次のrequestを送った場合、その応答で切断されることがあります。
- requestの末尾にゼロ終端などの余分なバイトを付けないでください。次のrequestの一部とみなされます。
- responseの後、Keep-Aliveのtimeoutで示された秒数(SSP 2.9.03では5秒)の間に次のrequestが無ければ、SSP側から切断されます。クライアントはいつ切断されても再接続して送り直せるようにしてください。

### 使用例

```
EXECUTE SSTP/1.4
Charset: UTF-8
Sender: SSTPクライアント
Command: GetVersion
Connection: keep-alive
```


```
SSTP/1.4 200 OK
Charset: UTF-8
Connection: keep-alive
Keep-Alive: timeout=5
Content-Length: 24

追加データはここ
```


```
SSTP/1.4 204 No Content
Charset: UTF-8
Connection: close
```

### 関連項目

- 目次: spec/sstp/index.md

---

## request/response

<!-- source: spec/sstp/req_res.md -->
**分類:** 規格

### 書式

`request/response`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

SHIORIなど他のプロトコルと同じく、HTTPに似せた独自プロトコルです。<br />
リクエストのCharset指定は必須で、指定が無い場合はエラーとなるか、OS標準指定の文字コードとして解釈されます。

- 改行コードはCR+LF。
- リクエストの最後は空行（前行の終端と合わせて(CR+LF)x2）で終わる。
- レスポンスの最後にはEXECUTEなどの場合追加データが入ることがある。ヘッダ終了後空行を一つ挟み、追加データが入り、さらに空行が1つ入って終了となる。追加データが無い場合はヘッダ直後の空行だけで終わる場合がある。
- 追加データありのレスポンスでは、互換性の都合でCharsetを含むヘッダが一切無く追加データだけが返る場合がある。その場合はリクエストの文字コードと同じと仮定して良い。
- リクエストとレスポンスのSSTPバージョンが異なる場合がある。バージョン番号に依存する解釈はしないこと。

## request

### requestサンプル

```
SEND SSTP/1.0
Charset: UTF-8
Sender: SSTPクライアント
Script: \h\s0テストー。\u\s[10]テストやな。
Option: notranslate
```

### requestの各メソッドに共通するヘッダ

メソッド固有のものについては、後ろのメソッド別の説明を確認すること。

- **Charset**: リクエストの文字コード。一番最初の行に現れるのが望ましい。<br />
  特に理由がなければUTF-8を推奨する。
- **Sender**: 送信者を示す文字列。「SSTP送信ツール」など。COMMUNICATEメソッドの場合は、送信元のゴースト`\0`名。
- **SecurityLevel**: SHIORIやSakuraScriptで処理する際のセキュリティレベルの指定。local/externalのいずれか。<br />
  DirectSSTP、または127.0.0.1等明らかにローカルから来たリクエストのみ有効。<br />
  SSTP over HTTPは、localhostから配信されたhtml等から送られた場合を除き、常にexternalとみなされる。
- **SecurityOrigin \[SSP 2.6.59\]**: 送信元サーバを示すURL風の文字列。以下の形式となる。[HTTPヘッダのOrigin](https://developer.mozilla.org/ja/docs/Web/HTTP/Headers/Origin)と考え方は同じ。<br />
  SecurityOrigin: null<br />
  SecurityOrigin: &lt;scheme\>://&lt;hostname\><br />
  SecurityOrigin: &lt;scheme\>://&lt;hostname\>:&lt;port\><br />
  scheme は通常、http,https,sstpのいずれか。hostnameは送信元サーバ名かIP。portは返信受付可能なポート。<br />
  特に指定がない場合は、nullが指定されたものとみなされる。<br />
  SSTP over HTTPは、HTTPのOriginヘッダの中身が常に設定され、SSTPの中のSecurityOriginは無視される。
- **Option**: SSTPで実行されるSakuraScriptがどのように扱われるかのオプションを指定する。<br />
  カンマ区切りで複数指定可能。指定する文字列は以下の通り。<br />
  nodescript : バルーンのSSTP表示を無効にする(リモートからのSSTPは無効)<br />
  notranslate : OnTranslateやMAKOTOでのトランスレート処理を行わない<br />
  nobreak : 現在実行中のスクリプトを中断せず、終わるまで待つ<br />
  strict : SakuraScriptの解釈に失敗した箇所をエラーログに記録する。対象は存在しないサーフェス(`\s`)・アニメーション(`\i`)・バルーン(`\b`)の指定、未知のタグ・`\![コマンド]`・`\&[実体参照]`、必要な\[\]や数字の欠け、`\p`・`\b`・`\n`・`\c`・`\q`の不正な値。SENDのスクリプトと、NOTIFY/GIVEでゴーストが返したスクリプトに有効 \[SSP 2.8.94\]
- **ID**: "Owned SSTP"と呼ばれるもの。[SHIORI uniqueid](../../list/shiori-event/notify/uniqueid.md)で送られてきたIDか、[FMOの識別ID(SSPのみ)](../fmo-mutex/index.md)を指定すると、各種セキュリティチェックやロック等を無視して、本SSTPをゴースト内部での処理と同じ優先度で扱う。<br />
  SecurityLevel指定がlocalになり、さらに`\t`などの割り込み禁止状態でも強制的に割り込み再生を可能とする。
- **X-SSTP-PassThru-(任意の文字列)**: NOTIFYなどゴースト側との通信の際に、SHIORIに直接渡されるヘッダ。<br />
  文字コード変換等最低限の処理が行われるだけで、(任意の文字列)の部分や中身はそのまま中継される。
- **HWnd**: DirectSSTP限定で、responseを返信すべきウインドウハンドルを示す。<br />
  ウインドウハンドル(ポインタ相当)のデータを符号なし10進整数として扱い、それを文字列化したもの。<br />
  省略時はWM_COMMUNICATEのwParam。
- **ReceiverGhostHWnd \[SSP 2.5.57\]**: (Socket)SSTP限定で、requestを送るべきゴーストの`\0`のウインドウハンドルを示す。<br />
  これを指定すると、処理すべきゴーストが固定され、Socket経由でもDirectSSTPと同じ処理が可能になる。<br />
  見つからなかった場合は、404 Not Foundで即時エラー終了する。
- **ReceiverGhostName \[SSP 2.5.57\]**: (Socket)SSTP限定で、requestを送るべきゴーストの`\0`名を示す。<br />
  これを指定すると、処理すべきゴーストが固定され、Socket経由でもDirectSSTPと同じ処理が可能になる。HWndの名前版。<br />
  \[SSP 2.9.35\] 名前の代わりにUUIDを書いても、そのUUIDのゴーストに決まる(専用のReceiverGhostUUIDと同じ)。<br />
  見つからなかった場合は、404 Not Foundで即時エラー終了する。
- **ReceiverGhostUUID \[SSP 2.9.35\]**: (Socket)SSTP限定で、requestを送るべき、起動中のゴーストの[UUID](../../list/propertysystem/property-system/general-property/uuid.md)を示す。<br />
  これを指定すると、処理すべきゴーストが固定され、Socket経由でもDirectSSTPと同じ処理が可能になる。HWndのUUID版で、名前が同じゴーストの取り違えを避けられる。<br />
  同じUUIDのゴーストが複数起動している場合は、表示中のゴースト、なければ起動中のゴーストの並びの先頭のものが選ばれる。<br />
  起動中のゴーストにUUIDが一致するものがなければ、404 Not Foundで即時エラー終了する(UUIDの形をしていない値も同じ)。<br />
  ReceiverGhostHWnd・ReceiverGhostUUID・ReceiverGhostNameを複数指定した場合は、この順に評価し、最初に見つかったゴーストを使う。

## response

### responseサンプル(データなし)

```
SSTP/1.4 200 OK
Charset: UTF-8
Script: \h\s0テストー。\u\s[10]テストやな。
```

### responseサンプル(データあり)

```
SSTP/1.4 200 OK
Charset: UTF-8
Script: \h\s0テストー。\u\s[10]テストやな。

追加データはここ
```

### responseの各メソッドに共通するヘッダ

- **Charset**: リクエストの文字コード。一番最初の行に現れるのが望ましい。<br />
  特に理由がなければUTF-8を推奨する。<br />
  互換性の問題解消のため、わざと省略される場合がある。その場合はrequestと同じ文字コードと仮定すること。
- **X-SSTP-PassThru-(任意の文字列)**: NOTIFYなどゴースト側との通信の際に、SHIORIから直接返されてきたヘッダ。<br />
  文字コード変換等最低限の処理が行われるだけで、(任意の文字列)の部分や中身はそのまま中継される。

### responseのステータスコード

HTTPと同じく、200番台は正常受理、その他はエラー。

- **200 OK**: 正常終了（返り値つき）
- **204 No Content**: 正常終了（返り値なし）
- **210 Break**: 実行はされたがスクリプト実行中にブレークされた<br />
  ※EntryつきのSEND/1.xなど極めて限られた状況に限り、通常は即時200か204リターン。
- **400 Bad Request**: リクエストに何かしらカバーしきれない不備がある
- **404 Not Found ※SSPのみ**: ゴースト指定のSSTPで該当ゴーストがインストールや起動がされていない
- **408 Request Timeout**: タイムアウト：ゴースト/SHIORI側と通信できない時など（普段はほぼ起こらない）
- **409 Conflict**: `\t`タグなどの割り込み禁止状態か、他のリクエストの処理中
- **413 Payload Too Large ※SSPのみ**: SSTPリクエストが長すぎて処理を拒否した
- **420 Refuse**: ゴースト側の設定の都合で受信拒否された
- **500 Internal Server Error ※SSPのみ**: 処理系内部で検出されたなにかしらの問題で処理しきれなかった
- **501 Not Implemented**: 未実装のコマンドなどが含まれて処理できなかった
- **503 Service Unavailable**: 処理系内部の都合でSSTPを受け付けられない状態
- **505 Version Not Supported ※SSPのみ**: SSTPのバージョンがおかしい（1.0未満、3.0以上など）
- **512 Invisible**: 最小化などでゴーストが表示されておらず、何も処理できない状態

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event/notify/uniqueid.md](list/shiori-event/notify/uniqueid.md)
- [list/propertysystem/property-system/general-property/uuid.md](list/propertysystem/property-system/general-property/uuid.md)

- 目次: spec/sstp/index.md

---

## メソッド：NOTIFY

<!-- source: spec/sstp/method_notify.md -->
**分類:** 規格

### 書式

`メソッド：NOTIFY`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

ゴーストにイベントを通知するためのメソッドである。<br />
SENDとNOTIFYは同一の処理として扱われ、機能上の差異はない。共通するヘッダの詳細やIfGhostの振り分けルールなどの仕様は[メソッド：SEND](method_send.md)を参照のこと。<br />
Eventヘッダ＝SHIORI/3.0 IDに対応し、Reference\*はそのまま引き渡される。

## request固有ヘッダ

Event、Reference\*、Script、IfGhost、Ghostなどの共通ヘッダの詳細は[メソッド：SEND](method_send.md)を参照。

- **Option**: SSTPで実行されるSakuraScriptや指定されたイベントがどのように扱われるかのオプションを指定する。<br />
  カンマ区切りで複数指定可能。指定する文字列のうち、NOTIFY特有分は以下の通り。<br />
  notify : イベントを強制的にNOTIFYで送る。また、保険用スクリプトは[ValueNotifyヘッダで返された場合](../shiori3/request.md)と同じように強制的に扱われる。 \[SSP 2.6.76\]

## response固有ヘッダ

- **Script**: イベント通知の結果再生されたスクリプト。現在SSPのみ対応。

### 使用例

```
NOTIFY SSTP/1.0
Charset: UTF-8
Sender: Media Player
Event: OnMusicPlay
Reference0: 自由の翼
Reference1: Linked Horizon
```

ゴースト側で指定したイベントIDに反応しない場合に、「保険用の」スクリプトを指定して再生させることができる。<br />
その際に、IfGhostヘッダを指定すると、直後にあるScriptヘッダは指定したゴースト専用のスクリプトとして扱われる。


```
NOTIFY SSTP/1.1
Charset: UTF-8
Sender: Media Player
Event: OnMusicPlay
Reference0: 紅蓮の弓矢
Reference1: Linked Horizon
IfGhost: Emily,Teddy
Script: \0\s[6]その日、エミリは思い出した…\n\s[7]まだ今日は芋食べてない！\1\s[11]わざわざ今思い出したの？
IfGhost: ラーシェ,ティセ
Script: \0\s[3]巨人っていっても、身長は列車数両分しかないよね。\1\s[14]それが縦に立ち上がるとさすがに大きいと思うけどね。
```

### 関連項目

- [spec/sstp/method_send.md](spec/sstp/method_send.md)
- [spec/shiori3/request.md](spec/shiori3/request.md)

- 目次: spec/sstp/index.md

---

## メソッド：SEND

<!-- source: spec/sstp/method_send.md -->
**分類:** 規格

### 書式

`メソッド：SEND`

### 引数・Reference

- **Reference\**: *: イベントのReferenceヘッダ。SHIORIには文字コード変換等最低限の処理を行い、そのまま引き渡される。

### 説明

SENDは、外部アプリケーションからゴーストにSakuraScriptやSHIORIイベントを送信し、再生させるためのメソッドである。<br />
SENDとNOTIFYは同一の処理として扱われる。両者に機能上の差異はない。以下の仕様はNOTIFYにもそのまま適用される。<br />
Scriptヘッダで直接SakuraScriptを指定する方法と、Eventヘッダでイベントを送信しSHIORI応答でスクリプトを得る方法の両方が使用できる。<br />
EventとScriptは併用可能で、Eventに対するSHIORI応答がスクリプトを返さなかった場合、Scriptヘッダのスクリプトにフォールバックする。<br />
対象ゴーストが未指定の場合、現在起動中のゴーストが対象となる。

## request固有ヘッダ

- **Sender**: 共通ヘッダだが、SEND/NOTIFYでの特殊値として`Sender: First`が使用できる。指定すると、初回起動時のゴースト（さくら）を対象にする。<br />
  SenderとUser-Agentの両方が未指定の場合、400 Bad Requestとなる。
- **Script**: 再生するSakuraScript。<br />
  Eventヘッダと併用した場合、Eventに対するSHIORI応答がスクリプトを返さなかった場合のフォールバックとして使用される。
- **Entry**: エントリデータ。SHIORIに渡される。
- **Event**: SHIORIイベント名。SHIORI/3.0ではIDヘッダの指定として取り扱われる。
- **IfGhost**: `\0`側名,`\1`側名 の書式でゴーストの名前を指定すると、直後に来たScriptヘッダを特定のゴースト専用として取り扱う。<br />
  IfGhostの直後ではないScriptヘッダが存在した場合は、IfGhostに該当しない場合のデフォルト処理用Scriptとなる。<br />
  \[SSP 2.9.35\] 名前の代わりに、ゴーストの[UUID](../../list/propertysystem/property-system/general-property/uuid.md)も指定できる(カンマなしで、UUIDの形のもの)。名前が同じゴーストを取り違えずに振り分けられる。<br />
  省略した場合はどのゴーストに対しても同じScriptヘッダが再生される。<br />
  詳細な振り分けルールは後述の[IfGhostによるスクリプト振り分け](method_send.md#ifghostによるスクリプト振り分け)を参照。
- **Ghost**: ゴースト名（descript.txtのname）で対象ゴーストを指定する。
- **Option**: SSTPで実行されるSakuraScriptがどのように扱われるかのオプションを指定する。<br />
  カンマ区切りで複数指定可能。共通オプション(nodescript, notranslate等)に加え、SEND/NOTIFYで使用できるオプションフラグは以下の通り。<br />
  nobreak : 現在再生中のスクリプトを中断せずにキューイングする。<br />
  notify : SHIORIイベントをnotifyモード（応答不要）で送信する。また、スクリプトが[ValueNotifyヘッダで返された場合](../shiori3/request.md)と同じように強制的に扱われる。 \[SSP 2.6.76\]

## response固有ヘッダ

- **Script**: 実際に再生されたスクリプト。改行は除去される。
- **SHIORIカスタムヘッダ**: SHIORIの応答に含まれるヘッダが透過される。

## IfGhostによるスクリプト振り分け

IfGhostヘッダを複数回記述し、対応するScriptヘッダと組み合わせることで、ゴーストごとに異なるスクリプトを指定できる。<br />
IfGhostとScriptは出現順で対応付けられる。最初のIfGhostより前に記述されたScriptはデフォルトスクリプトとなる。

- **名前の照合**: IfGhostが「`\0`側名,`\1`側名」形式の場合、両方の名前が一致する必要がある。<br />
  IfGhostが「`\0`側名」のみの場合、`\0`側名の一致だけで選択される。<br />
  \[SSP 2.9.35\] IfGhostがUUIDの形(base64の22文字と`==`)の場合は、名前ではなくゴーストのUUIDの一致で選択される。UUIDが同じゴーストが複数起動していれば、表示中のゴーストが優先される。<br />
  いずれにも一致しない場合、デフォルトスクリプトが使用される。ただし、ゴースト側が「未指定SSTP拒否」設定の場合はデフォルトスクリプトも使用されない。
- **デフォルトゴースト扱い**: 以下の名前はデフォルトゴースト（さくら）として扱われ、そのスクリプトはデフォルトスクリプトとしても機能する。<br />
  「さくら」「エミリ」「えみりぃ」

### 使用例

```
SEND SSTP/1.4
Charset: UTF-8
Sender: SampleApp
Script: \h\s[0]こんにちは。\w5\u\s[10]ご機嫌いかが？\e
```


```
SEND SSTP/1.4
Charset: UTF-8
Sender: SampleApp
Event: OnExternalEvent
Reference0: param1
Reference1: param2
```


```
SEND SSTP/1.4
Charset: UTF-8
Sender: SampleApp
Event: OnCustomEvent
Reference0: data
Script: \h\s[0]イベント未対応時のスクリプト\e
```

IfGhostヘッダを複数回記述し、対応するScriptヘッダと組み合わせることで、ゴーストごとに異なるスクリプトを指定できる。


```
SEND SSTP/1.4
Charset: UTF-8
Sender: SampleApp
Script: \h\s[0]こんにちは。\e
IfGhost: まゆら
Script: \h\s[0]まゆらさん、こんにちは。\e
IfGhost: 花ちゃん,妹
Script: \h\s[0]花ちゃんと妹さん、こんにちは。\e
```


```
SEND SSTP/1.4
Charset: UTF-8
Sender: SampleApp
Script: \h\s[0]割り込まないで追加。\e
Option: nobreak
```

### 関連項目

- [list/propertysystem/property-system/general-property/uuid.md](list/propertysystem/property-system/general-property/uuid.md)
- [spec/shiori3/request.md](spec/shiori3/request.md)

- 目次: spec/sstp/index.md

---

## メソッド：COMMUNICATE

<!-- source: spec/sstp/method_communicate.md -->
**分類:** 規格

### 書式

`メソッド：COMMUNICATE`

### 引数・Reference

- **Reference\**: *: コミュニケートの拡張情報。SHIORI/3.0ではReference2以降に格納される。SSTP Reference0 = SHIORI Reference2。

### 説明

COMMUNICATEメソッドで、ゴーストに外部から任意の文字列を与えて、反応させることができます。<br />
基本的にゴースト内部でのコミュニケートボックスを使った反応と同じになりますが、SSTPなのでゴースト側で受理されない場合があります。

## 単純なCOMMUNICATE(COMMUNICATE/1.1)

```
COMMUNICATE SSTP/1.1
Charset: UTF-8
Sender: User
Sentence: おはよう。
```

コミュニケートはSSTPサーバ同士（≒ゴースト同士）で送受信を繰り返すことができます。<br />
SHIORI/3.0のレスポンスReference0での送信の場合は、SSTP送信タイミングはSakuraScriptを再生し終わった時となります。<br />
これを用いて、同時起動しているゴースト同士が会話しているような処理を組むことが可能となります。

## ゴースト間コミュニケート(COMMUNICATE/1.2)

```
COMMUNICATE SSTP/1.2
Charset: UTF-8
Sender: Emily
HWnd: 28236
Sentence: \0\s[5]ちゃっらーん！エミリでーす！\nボクのお腹にはまだ若干の余裕が…？\1\s[11]そんなこと言ってたらまた太るよ？
Surface: 5,11
Reference0: 芋ちょうだい
Reference1: たくさんちょうだい
Reference2: 今すぐちょうだい
```

## request固有ヘッダ

- **Surface**: 送信元ゴーストのコミュニケート送信時点（≒スクリプト実行終了時点）での`\0`と`\1`のサーフィス番号。<br />
  OnCommunicateイベントでSurfaceヘッダとして渡される。
- **Option**: *\[旧仕様\]*substituteを指定すると、Sentenceの内容を`\1`が喋る。 ※SSP未実装

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: spec/sstp/index.md

---

## メソッド：EXECUTE

<!-- source: spec/sstp/method_execute.md -->
**分類:** 規格

### 書式

`メソッド：EXECUTE`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

EXECUTEメソッドで、ゴーストの各種情報取得や、SakuraScriptによらない各種コマンド実行などを行うことができます。<br />
このメソッドの実行では、ゴーストは喋りませんが、内部状態が書き換わる可能性があります。

## request固有ヘッダ

- **Command または Command\[param1,param2...\]**: 実行すべきコマンド。実行する内容と返ってくる情報は後述。<br />
  大かっこ以降は実行すべきコマンドに渡すパラメータを指定する。
- **Reference\* \[SSP\]**: 大かっこ指定の代わりにReference0～のヘッダでパラメータを指定することもできる。

Commandヘッダに指定できる文字列と、responseの「追加データ」で返ってくる結果については、下記を参照してください。

## Commandヘッダに指定できるコマンドと、返ってくる追加データ

- **GetName**: 起動中のゴーストの (`\0`名),(`\1`名) カンマ区切り
- **GetNames \[SSP\]**: 現在インストールされている`\0`名のリスト。改行区切り。空行で終端。
- **GetFMO \[SSP 2.5.57\] \[リモート制限あり\]**: [FMO](../fmo-mutex/index.md)の中身と同等の情報を取得する。<br />
  ただしSSTPで通信したアプリケーション内部での管理分に限り、同時実行中のアプリケーション群共用である本来のFMOとは異なる。<br />
  主にウインドウを持たずDirect SSTPを送信できないコンソールアプリなどで、Socket SSTPのみでReceiverGhostHWndヘッダを活用しDirect SSTP相当の機能を実現するために用いられる。<br />
  改行区切り、空行で終端。<br />
  リモートからの要求の場合は、各パス情報が抜け、ヘッダとhwndがダミーに置き換わる。
- **GetGhostName \[SSP\]**: 起動中のゴースト本体の名前(descript.txtのname)
- **GetShellName \[SSP\]**: 起動中のゴーストの現在使用中のシェルの名前
- **GetBalloonName \[SSP\]**: 起動中のゴーストの現在使用中のバルーンの名前
- **GetVersion**: ベースウェア(実行中のソフト)のバージョン
- **GetGhostNameList \[SSP 2.6.53\]**: SSPで認識している全ゴーストの名前(descript.txtのname)の改行区切りリスト
- **GetShellNameList \[SSP 2.6.53\]**: 起動中のゴーストで認識している全シェルの名前(descript.txtのname)の改行区切りリスト
- **GetBalloonNameList \[SSP 2.6.53\]**: SSPで認識している全バルーンの名前(descript.txtのname)の改行区切りリスト
- **GetHeadlineNameList \[SSP 2.6.53\]**: SSPで認識している全ヘッドラインの名前(descript.txtのname)の改行区切りリスト
- **GetPluginNameList \[SSP 2.6.53\]**: SSPで認識している全プラグインの名前(descript.txtのname)の改行区切りリスト
- **GetGhostUUIDList \[SSP 2.9.35\]**: SSPで認識している全ゴーストの[UUID](../../list/propertysystem/property-system/general-property/uuid.md)の改行区切りリスト。並びはGetGhostNameListと同じ。<br />
  **GetBalloonUUIDList \[SSP 2.9.35\]**: 全バルーンのUUID。並びはGetBalloonNameListと同じ。<br />
  **GetShellUUIDList \[SSP 2.9.35\]**: 起動中のゴーストで認識している全シェルのUUID。並びはGetShellNameListと同じ。<br />
  UUIDは[metainfo-standard](https://ukatech.shillest.net/metainfo-standard/)の手順で、descript.txtの値から計算する(プロパティシステムの`uuid`と同じ)。
- **GetGhostMetaInfoList \[SSP 2.9.35\]**: SSPで認識している全ゴーストの、metainfoフォルダのURLの改行区切りリスト。並びはGetGhostNameListと同じ。<br />
  **GetBalloonMetaInfoList \[SSP 2.9.35\]**: 全バルーンのmetainfoフォルダのURL。並びはGetBalloonNameListと同じ。<br />
  **GetShellMetaInfoList \[SSP 2.9.35\]**: 起動中のゴーストで認識している全シェルのmetainfoフォルダのURL。並びはGetShellNameListと同じ。<br />
  descript.txtの[metainfo](../../descript/ghost/descript-txt/metainfo.md)の値。なければ[githubrepo](../../descript/ghost/descript-txt/githubrepo.md)から導いたURL(既定ブランチは`master`とみなす)。どちらもないものは空行になる。
- **GetShortVersion \[SSP 2.6.53\]**: ベースウェア(実行中のソフト)のバージョン(ピリオド区切りのバージョン番号のみ)<br />
  [version.json](https://ssp.shillest.net/archive/version.json)のssp.full.versionなどと単純比較すると最新版かどうかチェックできる
- **GetStatus \[SSP 2.8.94\]**: 起動中のゴーストの現在の実行状態。SHIORI/3.0 requestのStatusヘッダや、プロパティシステムの[currentghost.status](../../list/propertysystem/property-system/currentghost.status.md)と同じ内容。<br />
  複数の状態に当てはまる場合はカンマ区切り。各値の意味は[※SHIORI Statusヘッダ](../../list/propertysystem/property-system/currentghost.status.md)を参照。<br />
  どの状態にも当てはまらない場合は追加データなし(ステータスコード200)<br />
  \[SSP 2.9.39\] EXECUTEのGetStatusには、`scriptbusy`(再生待ちのスクリプトがある、または再生中)も加わる。`talking`は、キューにあるスクリプトの合間や、スクリプトを受け付けてから再生が始まるまでの間は消えるが、`scriptbusy`は残る。SENDの応答は、スクリプトをキューへ積んだあとに返るので、その直後に読めば必ず見える。SHIORI/3.0 requestのStatusヘッダと`currentghost.status`には加わらない(ゴースト側の判定を変えないため)。
- **SetTimeShift \[SSP 2.9.39\] \[リモート不可\]**: 「現在時刻の仮想的変更」(タイムマシン)の差分を、ゴーストのスクリプトを介さず同期で設定する。日付や時刻に依存するゴーストの試験用。<br />
  パラメータ0：差分の指定。[`\![timemachine,set,値]`](../../list/sakura-script/misc/bang-timemachine-set-value.md)の値と同じ書式(`+秒` / `-秒` / `0` / ISO8601形式の日時)。いまの差分に足すのではなく、差分をこの値にする。<br />
  SSPを `--allow-timemachine-control` 付きで起動したときだけ受け付ける。付けていないときは何もせず、420で失敗し、エラーログに警告を記録する。リモートからは実行できない(420)。値が省略されたとき、解釈できないときは400で失敗する(差分は変わらない)。<br />
  成功時は、設定後の差分(秒。符号つき整数)を追加データで返す(ステータスコード200)。応答を受けた時点で差分は反映済みで、プロパティ`system.os.timeshift`もその値を返す。差分はその起動中だけのもので、設定には保存されない。
- **Quiet \[リモート不可\]**: Restoreを実行するか、16秒間が経過するまで黙る。追加データなし(ステータスコード200番台で成功)
- **Restore**: Quietを解除。追加データなし(ステータスコード200番台で成功)
- **CompressArchive \[SSP 2.7.23\] \[リモート不可\]**: 指定したフォルダ内のファイル群をZIPファイルに圧縮する。圧縮先の拡張子が`.7z`なら7z形式で、それ以外はZIP形式になる（`.lzh`や`.cab`を指定しても中身はZIPである）。隠しファイル・隠しフォルダは含まれない。<br />
  パラメータ0：圧縮ファイル名(フルパスで指定、相対パス指定不可)<br />
  パラメータ1：圧縮すべきフォルダのフルパス<br />
  パラメータ2以降：オプション(省略可)<br />
  オプションは以下の通り。<br />
  --event=イベント識別子……イベント識別子を指定すると、レスポンス後に圧縮を続け、終わり次第イベントが起きる。識別子がOnではじまる場合はその識別子のイベントが発生し、それ以外の場合はOnCompressArchiveCompleteまたはOnCompressArchiveFailureが発生する。省略時は処理が完了するまでレスポンスが返らない。<br />
  --password=パスワード……指定したパスワードを使用してAES暗号化ZIPを有効にする。<br />
  動作後のイベントに関する仕様は[OnCompressArchiveComplete](../../list/shiori-event/other/OnCompressArchiveComplete.md)・[OnCompressArchiveFailure](../../list/shiori-event/other/OnCompressArchiveFailure.md)を参照。<br />
  \[SSP 2.9.25\] SAORI over DirectSSTPからは、[internal_fileのCompressArchive](../saori-ex/internal_file/internal_file.CompressArchive.md)でも呼べる（相対パス指定や`/`区切りも書ける）。<br />
  \[SSP 2.9.33\] パラメータ1がフォルダでない（ファイルのパスなど）ときは、圧縮せずに400で失敗する（`--event=`を付けていれば、失敗のイベント（OnCompressArchiveFailure、または識別子に`Failure`を付けたもの）が`invalid parameter`で起きる）。それ以前は、ファイルのパスを渡すと圧縮に失敗した（`file not found`）。<br />
  セキュリティ上の観点から、圧縮先は、SSP管理下のフォルダ(ghostフォルダ、balloonフォルダなど「フォルダ」設定で指定した場所)以下への展開に制限される。<br />
  また、この制限は適宜強化される可能性があるため、ゴースト自身のデータが置かれているフォルダ以下に限定するのが無難。<br />
  追加データなし(ステータスコード200番台で成功)
- **ExtractArchive \[SSP 2.7.23\] \[リモート不可\]**: 指定した書庫を解凍する。ZIPのほか、7zやtarなども解凍できる（対応する形式は[internal_fileのExtractArchive](../saori-ex/internal_file/internal_file.ExtractArchive.md#対応する形式)を参照）。<br />
  パラメータ0：圧縮ファイル名(フルパスで指定、相対パス指定不可)<br />
  パラメータ1：解凍先のフォルダのフルパス<br />
  パラメータ2以降：オプション(省略可)<br />
  オプションは以下の通り。<br />
  --event=イベント識別子……イベント識別子を指定すると、レスポンス後に解凍を続け、終わり次第イベントが起きる。識別子がOnではじまる場合はその識別子のイベントが発生し、それ以外の場合はOnExtractArchiveCompleteまたはOnExtractArchiveFailureが発生する。省略時は処理が完了するまでレスポンスが返らない。<br />
  --password=パスワード……指定したパスワードを使用して展開する。\[SSP 2.9.26\] パスワード入力ダイアログは出さない。パスワードが要るのに指定が無い、または違うときは、ダイアログを出さずに失敗する（レスポンスは500、イベントを指定していれば識別子＋Failure、または[OnExtractArchiveFailure](../../list/shiori-event/other/OnExtractArchiveFailure.md)）。\[SSP 2.9.25\]以前は、このオプションが無視されてダイアログが出ていた。<br />
  \[SSP 2.9.26\] 展開先に`..`を含む絶対パスを指定しても、解決した結果でSSP管理下のフォルダの外なら拒否される（以前は、管理下の外にも展開できた）。<br />
  動作後のイベントに関する仕様は[OnExtractArchiveComplete](../../list/shiori-event/other/OnExtractArchiveComplete.md)・[OnExtractArchiveFailure](../../list/shiori-event/other/OnExtractArchiveFailure.md)を参照。<br />
  \[SSP 2.9.25\] SAORI over DirectSSTPからは、[internal_fileのExtractArchive](../saori-ex/internal_file/internal_file.ExtractArchive.md)でも呼べる（相対パス指定や`/`区切りも書ける）。<br />
  セキュリティ上の観点から、解凍先は、SSP管理下のフォルダ(ghostフォルダ、balloonフォルダなど「フォルダ」設定で指定した場所)以下への展開に制限される。<br />
  また、この制限は適宜強化される可能性があるため、ゴースト自身のデータが置かれているフォルダ以下に限定するのが無難。<br />
  追加データなし(ステータスコード200番台で成功)
- **DumpSurface \[SSP 2.5.98\] \[リモート不可\]**: 合成済みのサーフェス画像を指定したディレクトリに出力する。パラメータは[`\![execute,dumpsurface]`](../../list/sakura-script/misc/bang-execute-dumpsurface-ID-prefix-ID-ID.md)と同じ。<br />
  ただしイベントIDは指定できず、ディレクトリ・スコープID・サーフェスリスト・prefix・ゼロ位置切り出し・アニメーションID \[SSP 2.9.05\] の順に指定する。<br />
  \[SSP 2.9.08\] SakuraScript版と同じく、--dir= / --scope= / --surface= / --prefix= / --fromzero= / --animation= の形式でも順不同で指定でき、上記の順による指定と混在してもよい（--で始まらないパラメータは、現れた順に上記の順で割り当てられる）。ディレクトリ以外は省略でき、スコープIDの省略時は0になる。--event=は無視される。<br />
  DumpSurface\[...\]の形式ではパラメータ中にカンマを書けないため、カンマを含むサーフェスリストはReference0以降で指定すること。<br />
  処理が終わるまでレスポンスが返らないので注意。<br />
  追加データなし(ステータスコード200番台で成功)
- **MoveAsync \[SSP\] \[リモート不可\]**: [`\![moveasync]`](../../list/sakura-script/surface/bang-moveasync.note.md)と同じことをSakuraScriptを介さずに実行する。パラメータ指定方法はSakuraScript版と同じ（`--event=`で指定した完了イベントは、そのキャラクターのウインドウを持つゴーストに届く）。<br />
  SSTPのタイムアウトまでにresponseを返せないのとデッドロックの原因になるため、asyncなしのmoveは実行できない。<br />
  追加データなし(ステータスコード200番台で成功)
- **SetTrayIcon \[SSP\] \[リモート不可\]**: [`\![set,tasktrayicon]`](../../list/sakura-script/event/bang-set-tasktrayicon-.ico-duration-eq-runcount-eq.md)と同じことをSakuraScriptを介さずに実行する。パラメータ指定方法はSakuraScript版と同じ。<br />
  追加データなし(ステータスコード200番台で成功)
- **SetTrayBalloon \[SSP\] \[リモート不可\]**: [`\![set,trayballoon]`](../../list/sakura-script/event/bang-set-trayballoon.md)と同じことをSakuraScriptを介さずに実行する。パラメータ指定方法はSakuraScript版と同じ。<br />
  追加データなし(ステータスコード200番台で成功)
- **SetProperty \[SSP\] \[リモート不可\]**: [プロパティシステム](../../list/propertysystem/index.md)に値を書き込む。<br />
  パラメータ0：プロパティの名前<br />
  パラメータ1：設定すべき値<br />
  追加データなし(ステータスコード200番台で成功)
- **GetProperty \[SSP\]**: [プロパティシステム](../../list/propertysystem/index.md)から値を読み出す。<br />
  パラメータ0：プロパティの名前<br />
  追加データは取得したプロパティの値。
- **SetCookie**: Senderで指定したクライアント名ごとに保存される、汎用データ保存領域に書き込む。<br />
  ブラウザの「クッキー」と同様の使い方を想定している。<br />
  パラメータ0：クッキーの名前<br />
  パラメータ1：設定すべき値<br />
  追加データなし(ステータスコード200番台で成功)
- **GetCookie**: Senderで指定したクライアント名ごとに保存される、汎用データ保存領域から読み出す。<br />
  パラメータ0：クッキーの名前<br />
  追加データは取得したクッキーの値。

### 使用例

```
EXECUTE SSTP/1.1
Charset: UTF-8
Sender: SSTPクライアント
Command: GetName
```

### 関連項目

- [list/propertysystem/property-system/general-property/uuid.md](list/propertysystem/property-system/general-property/uuid.md)
- [descript/ghost/descript-txt/metainfo.md](descript/ghost/descript-txt/metainfo.md)
- [descript/ghost/descript-txt/githubrepo.md](descript/ghost/descript-txt/githubrepo.md)
- [list/propertysystem/property-system/currentghost.status.md](list/propertysystem/property-system/currentghost.status.md)
- [list/sakura-script/misc/bang-timemachine-set-value.md](list/sakura-script/misc/bang-timemachine-set-value.md)
- [list/shiori-event/other/OnCompressArchiveComplete.md](list/shiori-event/other/OnCompressArchiveComplete.md)
- [list/shiori-event/other/OnCompressArchiveFailure.md](list/shiori-event/other/OnCompressArchiveFailure.md)
- [spec/saori-ex/internal_file/internal_file.CompressArchive.md](spec/saori-ex/internal_file/internal_file.CompressArchive.md)
- [spec/saori-ex/internal_file/internal_file.ExtractArchive.md](spec/saori-ex/internal_file/internal_file.ExtractArchive.md)
- [list/shiori-event/other/OnExtractArchiveFailure.md](list/shiori-event/other/OnExtractArchiveFailure.md)
- [list/shiori-event/other/OnExtractArchiveComplete.md](list/shiori-event/other/OnExtractArchiveComplete.md)
- [list/sakura-script/misc/bang-execute-dumpsurface-ID-prefix-ID-ID.md](list/sakura-script/misc/bang-execute-dumpsurface-ID-prefix-ID-ID.md)
- [list/sakura-script/surface/bang-moveasync.note.md](list/sakura-script/surface/bang-moveasync.note.md)
- [list/sakura-script/event/bang-set-tasktrayicon-.ico-duration-eq-runcount-eq.md](list/sakura-script/event/bang-set-tasktrayicon-.ico-duration-eq-runcount-eq.md)
- [list/sakura-script/event/bang-set-trayballoon.md](list/sakura-script/event/bang-set-trayballoon.md)

- 目次: spec/sstp/index.md

---

## メソッド：GIVE

<!-- source: spec/sstp/method_give.md -->
**分類:** 規格

### 書式

`メソッド：GIVE`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

*\[旧仕様\]* ゴーストに各種データを与え、処理したり反応させたりするためのメソッドです。<br />
相当昔の仕様であり、現在これを使用する意味はありません。NOTIFYやCOMMUNICATEを使用してください。

## request固有ヘッダ

- **Document**: 文書（汎用的な文字列）<br />
  SHIORI/3.0ではユーザーコミュニケートと同じ扱いとなり、OnCommunicateイベントが発生する。
- **Song**: 歌の名前。<br />
  SHIORI/3.0ではOnMusicPlayイベントが発生し、Reference0がSongヘッダに指定された文字列となる。

### 使用例

```
GIVE SSTP/1.1
Charset: UTF-8
Sender: SSTPクライアント
Document: まず水や。それから粉やな。
```

```
GIVE SSTP/1.1
Charset: UTF-8
Sender: SSTPクライアント
Song: 佐世保の時雨
```

### 関連項目

- 目次: spec/sstp/index.md

---

## SAORI over DirectSSTP

<!-- source: spec/saori-ex/chapter0.md -->
**分類:** 規格

### 書式

`SAORI over DirectSSTP`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

参考：[SAORI/1.0](http://www.boreas.dti.ne.jp/~sdn/saori.html)（外部サイト）

SAORI/1.0の要求を、DLLのrequest関数ではなく[Direct SSTP](../sstp/direct.md)でベースウェアに送り、ベースウェアに内蔵された機能（内蔵モジュール）をSAORIとして呼び出すための拡張規格です。\[SSP 2.9.13\]<br />
SHIORIから見ると「DLLを置かずに使えるSAORI」になります。ハッシュ・暗号・乱数・日時の計算など、これまでゴーストごとにDLLを同梱していた機能をベースウェアが提供します。<br />
このページの前半（SAORI/1.0の概要～送信側の手順）はベースウェアに依存しない規格、後半（内蔵モジュール）はSSPが内蔵しているモジュールの説明です。

### 使用例

原稿に記述例はありません。

### 関連項目

- [spec/sstp/direct.md](spec/sstp/direct.md)

- 目次: spec/saori-ex/index.md

---

## SAORI/1.0の概要

<!-- source: spec/saori-ex/saori.md -->
**分類:** 規格

### 書式

`SAORI/1.0の概要`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

SAORI/1.0の正しい定義は原典（外部サイト）を参照してください。ここではこのページを読むのに必要な部分だけを簡単にまとめます。

## 要求

```
EXECUTE SAORI/1.0
Charset: UTF-8
Sender: 呼び出し元の名前
SecurityLevel: Local
Argument0: 1つ目の引数
Argument1: 2つ目の引数
```

改行はCR+LF、空行で終わります。引数は`Argument0`から番号順に並べます。値が空の引数も、その位置の引数として数えます。<br />
`Charset`は要求の文字コードで、応答も同じ文字コードで返ります。<br />
機能の有無の確認には`GET Version SAORI/1.0`を使います。

## 応答

```
SAORI/1.0 200 OK
Charset: UTF-8
Result: 結果
Value0: 複数の値を返すときの1つ目
```

- **200 OK**: 成功。`Result`が結果。複数の値を返すときは`Value0`、`Value1`…にも入ります。
- **204 No Content**: 成功しましたが、返す値はありません（結果が空文字列です）。
- **400 Bad Request**: 呼び出し方の誤り。
- **500 Internal Server Error**: 処理の失敗。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: spec/saori-ex/index.md

---

## SAORI over DirectSSTP

<!-- source: spec/saori-ex/directsstp.md -->
**分類:** 規格

### 書式

`SAORI over DirectSSTP`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

## 送り方

[Direct SSTP](../sstp/direct.md)と同じく`WM_COPYDATA`（`dwData = 9801`）を使い、`lpData`にSSTPの要求の代わりにSAORI/1.0の要求を入れて、自分のゴーストの窓（[FMO](../fmo-mutex/index.md)の`hwnd`）へ送ります。<br />
窓・`WM_COPYDATA`の扱い（SendMessage系で送る、`cbData`など）はDirect SSTPと同じです。

```
EXECUTE SAORI/1.0
Module: internal_crypto
Charset: UTF-8
Sender: YAYA
SecurityLevel: Local
HWnd: 1234
Argument0: Digest
Argument1: sha256
Argument2: abc
```

- **Module**: 【必須】呼び出すモジュールの名前。DLL名から`.dll`を除いた形で書きます（例：`internal_crypto`、`string`）。大文字小文字は区別しません。<br />
  無ければ400（`ErrorDescription: invalid parameter`）、知らないモジュールなら400（`ErrorDescription: unknown module`）。
- **HWnd**: 返事を受ける窓。省略時は`WM_COPYDATA`の`wParam`の窓（Direct SSTPのSSTPと同じ規則）。
- **Charset**: 要求の文字コード。応答も同じ文字コードで返ります。
- **SecurityLevel**: Direct SSTPでは常に`Local`として扱います（ヘッダの値は見ません）。
- **Sender**: 呼び出し元の名前。ベースウェアは使いません。
- **Argument\[n\]**: 引数。SAORI/1.0と同じです。

## 応答の受け取り

応答は`HWnd`（または`wParam`）の窓へ、`WM_COPYDATA`（`dwData = 9801`）で返ります。内容は`SAORI/`で始まるSAORI/1.0の応答です。<br />
ベースウェアは要求の処理中に返事を送るので、送信側のSendMessageが戻る前に返事が届きます。

## 受け付ける経路

SAORI over DirectSSTPはDirect SSTPだけで受け付けます。<br />
ソケットのSSTPやSSTP over HTTPでSAORI/1.0の要求を送ると、`SAORI/1.0 400 Bad Request`と`ErrorDescription: direct sstp only`が返ります（SSTP over HTTPでは、HTTPの200の本文としてこの応答が返ります）。<br />
SAORIの要求はSSTPログに記録されません。

## 呼び出し元のゴースト

ゴーストの窓へ送った場合は、そのゴーストが呼び出し元になります。<br />
ベースウェアの主窓へ送ったときなど、呼び出し元のゴーストが分からない場合は「ゴーストなし」として扱います（Direct SSTPのSSTPのように表示中のゴーストを代わりに当てることはしません）。ゴーストを使わない処理は普通に動き、ゴーストに依存する処理（結果をイベントで届ける[非同期の呼び出し](async.md)、ゴーストのフォルダを基準にした相対パスなど）は400（`ErrorDescription: ghost required`）になります。<br />
`ReceiverGhostName` / `ReceiverGhostHWnd` / `ReceiverGhostUUID`ヘッダは見ません。

## 返事の取り違えを防ぐ

ベースウェアは`SAORI/`（および`SSTP/`）で始まる受信を返事とみなし、要求としては扱いません。

## 機能の判定

モジュールが使えるかどうかは、`GET Version SAORI/1.0`に`Module`を付けて送って確かめます。使えれば`SAORI/1.0 200 OK`（SSPでは`Result: SSP Internal`）が返ります。<br />
この拡張に対応していないSSP（2.9.12以前）はSAORI/1.0の要求をSSTPの要求として読み、SSTPのエラー（`GET Version`には`SSTP/1.0 501 Not Implemented`、`EXECUTE`には`SSTP/1.0 400 Bad Request`）を返します。<br />
送信側は「`SAORI/1.0 200`で始まる返事でなければ使えない」「返事が来なければ使えない」と判定してください。<br />
SSPの内蔵モジュールとその関数の一覧は、[internal_system](internal_system/index.md)で取れます（\[SSP 2.9.40\] [互換モジュール](compat.md)の名前も取れます）。関数が受け付けるオプションやアルゴリズム名（新しいSSPで増えたものを含む）は、[Describe](internal_system/internal_system.Describe.md)で調べられます。

## ErrorDescription

失敗したときは、応答に`ErrorDescription`ヘッダで失敗理由（固定の英語の文字列）が付きます。SAORI/1.0の原典には無いヘッダで、SHIORI/3.0の同名のヘッダにならっています。<br />
どのモジュールでも使うものは次のとおりです。ほかは各モジュールの説明を参照してください。

- **direct sstp only**: 400。Direct SSTP以外の経路で送ったとき。
- **unknown module**: 400。`Module`のモジュールが無いとき。
- **unknown function**: 400。関数名（`Argument0`）がモジュールに無いとき。
- **ghost required**: 400。呼び出し元のゴーストが分からないのに、ゴーストに依存する処理を求めたとき。
- **invalid parameter**: 400。`Module`の欠け・引数の欠けや誤り。

互換モジュール（DLLのSAORIの互換）は、原作どおり`ErrorDescription`の付かない400を返すことがあります。

## ヘッダの値に書けないもの

SAORIのヘッダの値には、改行と、先頭・末尾の空白を書けません（カンマは書けます）。こうしたデータは、内蔵モジュールでは`--data-in=base64`などの[形式](internal.md#バイト列の入力の形式)を使って渡してください。

### 使用例

原稿に記述例はありません。

### 関連項目

- [spec/sstp/direct.md](spec/sstp/direct.md)
- [spec/saori-ex/async.md](spec/saori-ex/async.md)
- [spec/saori-ex/compat.md](spec/saori-ex/compat.md)
- [spec/saori-ex/internal_system/internal_system.Describe.md](spec/saori-ex/internal_system/internal_system.Describe.md)
- [spec/saori-ex/internal.md](spec/saori-ex/internal.md)

- 目次: spec/saori-ex/index.md

---

## 非同期の呼び出し

<!-- source: spec/saori-ex/async.md -->
**分類:** 規格

### 書式

`非同期の呼び出し`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

内蔵モジュール（名前が`internal_`で始まるもの）の関数は、オプション`--async=識別子`を付けると非同期で動きます。要求を受け付けると、応答はすぐに204で返り、結果はあとで呼び出し元のゴーストへイベントで届きます。<br />
ゴーストなしの呼び出しでは使えません（400 `ghost required`）。識別子が空なら400（`invalid parameter`）です。<br />
時間のかかる処理（大きなファイルのハッシュ、パスワードのハッシュ、鍵の導出、RSAの鍵ペアの生成など）には`--async`を使ってください。<br />
同時に動く非同期の呼び出しは、SSPではCPUの数ほど（2～4）までです。それを超えた分は、前のものが終わるまで順番を待ちます。

## 結果を届けるイベント

- **イベント名**: 識別子が`On`で始まれば（大文字小文字を区別する）、成功時はその名前、失敗時は「識別子＋`Failure`」。既存のイベントの名前（`OnBoot`など）を識別子にすると、そのイベントとして届いてしまうので避けてください。<br />
  そうでなければ、成功時は[OnInternalSaoriComplete](../../list/shiori-event/other/OnInternalSaoriComplete.md)、失敗時は[OnInternalSaoriFailure](../../list/shiori-event/other/OnInternalSaoriFailure.md)。
- **成功時のReference**: Reference0＝識別子、Reference1＝結果（同期の呼び出しの`Result`）、Reference2＝モジュール名、Reference3＝関数名、Reference4以降＝`Value0`以降。
- **失敗時のReference**: Reference0＝識別子、Reference1＝失敗理由（同期の呼び出しの`ErrorDescription`と同じ文字列）、Reference2＝モジュール名、Reference3＝関数名。

引数の数やオプションの名前の誤りは、受付の時点で400になります。引数の中身の誤り（読めない16進など）は、失敗のイベントで届きます。

## 結果が届く条件と順序

- 呼び出し元のゴーストが終了中でなければ、結果は必ず届きます。ゴーストがタイムクリティカルの間やパッシブモード・誘導モードの間も届きます（キャッシュに退避していても、SHIORIが読み込まれたままなら届きます）。\[SSP 2.9.27\] それ以前は、これらの状態の間に処理が終わった結果は届かないことがありました。
- SHIORIがほかのリクエストを処理している間は、それが終わるのを待ってから届きます。
- 結果が届く前に呼び出し元のゴーストが終了した場合（SHIORIの再読み込みを含む）、結果は届きません。
- 複数の非同期の呼び出しの結果が届く順は、呼び出した順とは限りません（処理が終わった順に届き、同時に動く数を超えて待たされたものは、枠が空いた順に始まります）。順序が要るときは、識別子で結果を対応づけるか、前の結果が届いてから次を呼んでください。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event/other/OnInternalSaoriComplete.md](list/shiori-event/other/OnInternalSaoriComplete.md)
- [list/shiori-event/other/OnInternalSaoriFailure.md](list/shiori-event/other/OnInternalSaoriFailure.md)

- 目次: spec/saori-ex/index.md

---

## 送信側の手順

<!-- source: spec/saori-ex/sender.md -->
**分類:** 規格

### 書式

`送信側の手順`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

SHIORIなどの送信側は次の手順でSAORI over DirectSSTPを使います。

1. [FMO](../fmo-mutex/index.md)などから、自分のゴーストの窓（`hwnd`）を得ます。
2. 返事を受ける窓を用意します。
3. SAORI/1.0の要求を組み立てて、`Module`と`HWnd`（返事を受ける窓）を付けます。
4. ゴーストの窓へ`WM_COPYDATA`（`dwData = 9801`）をSendMessage系の関数で送ります。
5. 返事を受ける窓に`WM_COPYDATA`（`dwData = 9801`）で届いた、`SAORI/`で始まるデータを応答として読みます。

使えるかどうかは最初に[GET Version](directsstp.md)で確かめてください。

### 使用例

YAYA・里々では、上の手順をSHIORI自身が行います。DLLのSAORIと同じ書き方で、モジュール名を`internal_`で始まる名前にするだけです。使えない場合（旧SSPなど）の扱いは、各SHIORIの説明を参照してください。

- **YAYA（`FUNCTIONEX`）**:

  ```
  // 同期
  _hash = FUNCTIONEX('internal_crypto', 'Digest', 'sha256', 'abc')

  // 非同期：結果は OnHashDone に届く（reference[0]=識別子、reference[1]=結果）
  FUNCTIONEX('internal_crypto', 'HashPassword', 'secret', '--async=OnHashDone')
  OnHashDone
  {
  	_phc = reference[1]
  }
  ```

- **里々（登録は不要で、モジュール名をそのまま`（）`で呼ぶ）**:

  ```
  ＊OnBoot
  　（internal_crypto、Digest、sha256、abc）
  　（internal_crypto、HashPassword、secret、--async=OnHashDone）

  ＊OnHashDone
  　（Ｒ１）
  ```

結果が`Result`、追加の値が`Value0`以降として扱われるのは、DLLのSAORIと同じです。`--async`を付けた呼び出しの戻り値は空になります。

### 関連項目

- [spec/saori-ex/directsstp.md](spec/saori-ex/directsstp.md)

- 目次: spec/saori-ex/index.md

---

## 内蔵モジュールの共通規約

<!-- source: spec/saori-ex/internal.md -->
**分類:** 規格

### 書式

`内蔵モジュールの共通規約`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

SSPが内蔵している、名前が`internal_`で始まるモジュールの共通の決まりです。（同じ名前のSAORI DLLと衝突しないように、`internal_`で始まる名前にしています。）<br />
これらのモジュールはDirect SSTPからだけ呼べます。DLLとしてloadすることはできません。

## 関数と引数

`Argument0`が関数名（大文字小文字は区別しない）、`Argument1`以降がその関数の引数です。知らない関数名は400（`unknown function`）です。<br />
引数は関数ごとに決まった数の**位置引数**と、その後ろに並べる**オプション**（`--名前=値`）からなります。

- 位置引数の位置にある値は、`--`で始まっていてもオプションとしては読まず、データとして扱います。
- オプションは位置引数より後ろにだけ書けます。省略できる位置引数を飛ばしてオプションを書くときは、空の引数を置いてください。
- オプションの名前は大文字小文字を区別しません。同じ名前を2回書くと後のものが有効です。
- `=`の無い`--名前`は、値が空の`--名前=`と同じです。値が空のオプションも書けます。たとえば`--aad=`は「空の追加認証データ」になります。ただし、空では意味をなさないもの（`--async=`、`--iv=`など）を空にすると、その関数の失敗（多くは400 `invalid parameter`）になります。
- 数値を受け取る引数とオプションは10進の整数で、符号（`+` `-`）を付けられます。空白・16進・小数は書けません。数値として読めなければ400（`invalid parameter`）、64ビットの符号付き整数に収まらなければ400（`out of range`）です。値の範囲は関数ごとに決まっています。
- 位置引数より後ろにある`--`で始まらない値、関数が受け付けないオプションは400（`invalid parameter`）です。新しいSSPで増えたオプションを古いSSPに渡すとこうなるので、使えるかどうかは[internal_systemのDescribe](internal_system/internal_system.Describe.md)で調べられます。
- \[SSP 2.9.25\] 位置引数の数が決まっていない関数（[internal_fileのMediaInfo](internal_file/internal_file.MediaInfo.md)と、\[SSP 2.9.27\] [ImageInfo](internal_file/internal_file.ImageInfo.md)）は、2番目以降の位置で最初に`--`で始まる値から後ろをオプションとして読みます。
- どの関数も[`--async=識別子`](async.md)を受け付けます。

```
Argument0: Digest
Argument1: sha256
Argument2: SGVsbG8=
Argument3: --data-in=base64
Argument4: --out=base64
```

## バイト列の入力の形式

ハッシュなどはバイト列を扱いますが、SAORIで渡せるのは文字列です。バイト列を受け取る引数にはそれぞれ名前（`data`、`key`、`password`、`salt`、`ciphertext`、`signature`、`a`、`b`など。各関数の説明を参照）があり、`--名前-in=形式`でその引数の読み方を変えられます。例：`--key-in=hex`、`--data-in=base64`。<br />
オプションで渡すバイト列（`--aad=`、`--iv=`、`--info=`）も同じで、`--aad-in=hex`のように読み方を変えられます。

- **text**: 文字列を、`--charset=`の文字コード（既定は**UTF-8**）のバイト列にします。要求の`Charset`ではありません（送り手の文字コードによらず、Web APIの署名などと同じ値になるように）。その文字コードで表せない文字があれば400（`invalid encoding`）です。
- **hex**: 16進。大文字小文字はどちらでもかまいません。奇数桁・16進以外の文字は400（`invalid encoding`）です。
- **base64 / base64url**: パディング（`=`）はあってもなくてもかまいません。どちらの形式でも、base64とbase64urlの両方の文字（`+ / - _`）を読みます。それ以外の文字・パディングの誤りは400（`invalid encoding`）です。
- **base32**: RFC 4648。大文字小文字・パディングの有無は問いません。不正な文字は400（`invalid encoding`）です。
- **url**: パーセントエンコードを戻したもの。`+`は空白に戻しません。`%`の後ろが16進2桁でなければ400（`invalid encoding`）です。
- **bech32**: \[SSP 2.9.14\] BIP-173のbech32（nostrの`npub1...` / `nsec1...`など。bech32mは読めません）。データの部分をバイト列にします。`1`より前の部分（hrp。`npub`など）は見ないので、種類を確かめたいときはスクリプトで文字列の先頭を見てください。大文字だけ・小文字だけのどちらでもかまいません。混在・チェックサムの誤り・不正な文字は400（`invalid encoding`）です。長さ（BIP-173の90文字）の制限はありません。
- **file**: 値をファイルのパスとして、ファイルの中身を読みます。`internal_crypto`の`Digest` / `HMAC`の`data`だけで使えます（ほかの関数や、`data`以外の引数に付けると400 `invalid parameter`です）。<br />
  パスの決まりは[ファイルのパス](#ファイルのパス)のとおりです。ファイルが無ければ400（`file not found`）、途中で読めなくなったら500（`file read failed`）です。

既定の形式は引数ごとに決まっています（各関数の説明を参照）。デコードした後のデータは1つの引数あたり8MBまで（`too large`）ですが、Direct SSTPの要求そのものが1MBまでなので、実際にはそれより小さくなります。`file`は少しずつ読むので大きさの上限はありません。

## バイト列の出力の形式

バイト列を返す関数は、`--out=形式`で結果の書き方を変えられます。既定の形式は関数ごとに決まっています。出力の既定の形式は、同じ名前の入力の既定の形式に合わせてあるので、出した値をそのまま別の関数に渡せます。

- **hex**: 16進（小文字）。
- **HEX**: 16進（大文字）。形式の名前は大文字小文字を区別しませんが、`--out=`の`HEX`だけは例外で、`HEX`と書いたときだけ大文字になります（`Hex`は小文字の16進）。入力の`--名前-in=`では、`HEX`も`hex`と同じ形式として読みます。
- **base64**: パディングあり。
- **base64url**: パディングなし。
- **base32**: RFC 4648。パディングあり。
- **url**: RFC 3986の非予約文字（`A-Z a-z 0-9 - . _ ~`）以外をすべて`%XX`（大文字）にします。
- **bech32**: \[SSP 2.9.14\] BIP-173のbech32（小文字）。hrp（`npub`など。1～83文字）を`--hrp=`で指定します。`--hrp=`を受け付けるのは[internal_dataのConvert](internal_data/internal_data.Convert.md)だけで、ほかの関数で`--out=bech32`にすると400（`invalid parameter`）です。
- **text**: `--charset=`の文字コード（既定はUTF-8）の文字列として返します。その文字コードとして正しく戻せないバイト列や、NUL・改行（SAORIのヘッダに書けない）を含むときは500（`not text`）です。<br />
  応答は要求の`Charset`の文字コードで返るので、そこで表せない文字は`?`に化けます。どんな文字でも受け取れるように、要求は`Charset: UTF-8`で送ってください。

`--charset=`には文字コードの名前（`UTF-8`、`Shift_JIS`、`EUC-JP`など）を書きます。知らない名前やUTF-16・UTF-32は400（`invalid parameter`）です。

## ファイルのパス

ファイルを指定する引数（`--data-in=file`と、[internal_file](internal_file/index.md)の各関数）に共通の決まりです。

- 相対パスはゴーストのフォルダ（ghost/master）が基準です。ゴーストなしの呼び出しで相対パスを渡すと400（`ghost required`）です。
- 区切りは`/`も`\`も書けます。
- ファイルを受け取る引数にフォルダを渡すと、ファイルが無いものとして400（`file not found`）です。
- \[SSP 2.9.33\] フォルダを受け取る引数（`CompressArchive`の圧縮元）にファイルを渡すと、400（`invalid parameter`）です。
- **読み取りの対象は制限しません。** ファイルを読むだけの処理（`--data-in=file`でのハッシュ、`MediaInfo` / `ImageInfo` / `IsMediaLoadable` / `IsImageLoadable`、`ExtractArchive`の書庫、`CompressArchive`の圧縮元）は、絶対パスなら、SSP管理下のフォルダの外のファイルも対象にできます。SSP管理下のフォルダに制限されるのは、書き込み先（`CompressArchive`の圧縮先、`ExtractArchive`の展開先）だけです。ファイルの有無は`file not found`かどうかで分かるので、利用者の入力などをそのままパスにして渡さないでください。

## 応答と失敗理由

成功すれば200で`Result`に結果が入ります。結果が空文字列のときは204です。真偽を返す関数は、200で`1`（真）または`0`（偽）を返します。「一致しない」などは失敗ではありません。<br />
失敗時の[ErrorDescription](directsstp.md)には、共通のもののほかに次のものがあります。

- **unsupported algorithm**: 400。知らないアルゴリズム名。
- **invalid encoding**: 400。`--名前-in=`の形式として読めないとき。圧縮データが壊れているとき。
- **invalid key**: 400。鍵の長さがアルゴリズムに合わないとき。公開鍵暗号の鍵として読めない、鍵の種類が方式に合わないとき。
- **out of range**: 400。数値・日時が扱える範囲の外。
- **too large**: 400。データが大きすぎるとき。
- **file not found**: 400。`--data-in=file`のファイルが無いとき。
- **not text**: 500。`--out=text`で文字列に戻せないとき。
- **file read failed**: 500。ファイルを途中で読めなくなったとき。
- **authentication failed**: 500。復号できないとき（暗号文の改ざん・鍵の違いなど）。JWTを検証できないとき。
- **expired / not yet valid**: 500。JWTの有効期限（`exp`）が切れているとき / 有効になる時刻（`nbf`）より前のとき。
- **internal error**: 500。ベースウェア内部の想定外の失敗。

### 使用例

原稿に記述例はありません。

### 関連項目

- [spec/saori-ex/internal_system/internal_system.Describe.md](spec/saori-ex/internal_system/internal_system.Describe.md)
- [spec/saori-ex/internal_file/internal_file.MediaInfo.md](spec/saori-ex/internal_file/internal_file.MediaInfo.md)
- [spec/saori-ex/internal_file/internal_file.ImageInfo.md](spec/saori-ex/internal_file/internal_file.ImageInfo.md)
- [spec/saori-ex/async.md](spec/saori-ex/async.md)
- [spec/saori-ex/internal_data/internal_data.Convert.md](spec/saori-ex/internal_data/internal_data.Convert.md)
- [spec/saori-ex/directsstp.md](spec/saori-ex/directsstp.md)

- 目次: spec/saori-ex/index.md

---

## Convert

<!-- source: spec/saori-ex/internal_data/internal_data.Convert.md -->
**カテゴリ:** internal_data

**分類:** 規格

**対応:** SSP 2.9.13

### 書式

`Convert`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

データを別の形式で書き直す（base64⇔16進⇔パーセントエンコード⇔文字列など）。入力は`--data-in=`、出力は`--out=`で指定する。

- **Argument1**: data（既定の形式は`text`）
- **オプション**: `--data-in=` / `--out=`（既定は`text`） / `--charset=` / `--hrp=`（\[SSP 2.9.14\] `--out=bech32`のhrp）

### 使用例

```
Argument0: Convert
Argument1: 48656c6c6f
Argument2: --data-in=hex
Argument3: --out=base64

→ Result: SGVsbG8=
```

```
Argument0: Convert
Argument1: 7e7e9c42a91bfef19fa929e5fda1b72e0ebc1a4c1141673e2794234d86addf4e
Argument2: --data-in=hex
Argument3: --out=bech32
Argument4: --hrp=npub

→ Result: npub10elfcs4fr0l0r8af98jlmgdh9c8tcxjvz9qkw038js35mp4dma8qzvjptg
```

### 関連項目

- 目次: spec/saori-ex/internal_data/index.md

---

## Compress

<!-- source: spec/saori-ex/internal_data/internal_data.Compress.md -->
**カテゴリ:** internal_data

**分類:** 規格

**対応:** SSP 2.9.13

### 書式

`Compress`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

データを圧縮する。

- **Argument1**: 方式：`gzip` / `zlib` / `deflate`（ヘッダの無い生のdeflate）
- **Argument2**: data（既定の形式は`text`）
- **オプション**: `--data-in=` / `--level=`（0～9。省略時と`-1`はzlibの既定。範囲の外は400 `out of range`） / `--out=`（既定は`base64`） / `--charset=`

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: spec/saori-ex/internal_data/index.md

---

## Decompress

<!-- source: spec/saori-ex/internal_data/internal_data.Decompress.md -->
**カテゴリ:** internal_data

**分類:** 規格

**対応:** SSP 2.9.13

### 書式

`Decompress`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

圧縮されたデータを展開する。`gzip`は複数のメンバーをつないだものも読む。<br />
壊れている・途中で切れている・後ろに余計なデータがあるときは400（`invalid encoding`）。展開した後の大きさも8MBまで（超えると400 `too large`）。

- **Argument1**: 方式：`gzip` / `zlib` / `deflate` / `brotli` / `zstd`（`brotli`と`zstd`は展開だけ）
- **Argument2**: data（既定の形式は`base64`）
- **オプション**: `--data-in=` / `--out=`（既定は`text`） / `--charset=`

### 使用例

```
Argument0: Decompress
Argument1: gzip
Argument2: H4sIAAAAAAAACvNIzcnJBwCCidH3BQAAAA==

→ Result: Hello
```

### 関連項目

- 目次: spec/saori-ex/internal_data/index.md

---

## Describe

<!-- source: spec/saori-ex/internal_system/internal_system.Describe.md -->
**カテゴリ:** internal_system

**分類:** 規格

**対応:** SSP 2.9.27

### 書式

`Describe`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

内蔵モジュールの関数の呼び方（位置引数の数・受け付けるオプション・名前で選ぶ候補）を返す。<br />
内蔵モジュールの関数は、知らないオプションや、知らないアルゴリズム名を渡されると、400（`invalid parameter`や`unsupported algorithm`）で失敗する。新しいSSPで増えたオプションやアルゴリズムを、古いSSPで使うとこうなる。この関数で先に調べておけば、使えるかどうかを、呼ばずに判断できる。[ListFunctions](internal_system.ListFunctions.md)が答えるのは、関数があるかどうかだけである。

- **Argument1**: モジュール名（大文字小文字は区別しない）
- **Argument2**: 関数名（大文字小文字は区別しない）

登録のない名前は400（`unknown module`）、そのモジュールに無い関数名は400（`unknown function`）。どちらかが足りなければ400（`invalid parameter`）。<br />
\[SSP 2.9.40\] [互換モジュール](../compat.md)は、関数ごとの位置引数やオプションを持たない（原作どおりの`Argument0`と`Argument1`以降だけで、`--async`も受けない）ので、答えられない。400（`unsupported module`）になる。関数名は見ない。互換モジュールの命令名は[ListFunctions](internal_system.ListFunctions.md)で調べられる。SSP 2.9.39以前は、互換モジュールも400（`unknown module`）だった。

結果は次のとおり。

- **Result**: 関数名（正規の綴り）。
- **Value0**: 位置引数の最大数。`Argument1`以降のうち、オプションより前に置ける数である。位置引数が可変個の関数（`internal_file`の`MediaInfo`など）では、その上限になる。
- **Value1**: 必須の位置引数の数。
- **Value2**: 位置引数が可変個なら`1`、決まった数なら`0`。可変個の関数は、2番目以降の位置で最初に`--`で始まる値から後ろを、オプションとして読む（[共通規約](../internal.md#関数と引数)）。
- **Value3**: 受け付けるオプションの名前を、カンマ区切りで並べたもの。`--`は付けない。どの関数も受け付ける`async`を含む。`--データ名-in=`の形のオプション（`data-in`、`key-in`など）も、そのまま並ぶ。
- **Value4以降**: 決まった候補から選ぶ引数とオプションがあれば、1つにつき1つの値が入る。`名前=候補|候補|…`の形で、名前は位置引数なら`Argument1`など（要求の`ArgumentN`と同じ番号）、オプションなら`--digest`など。候補は、各関数の説明に書かれている名前と同じ綴りである。選べる名前が決まっていない関数には、Value4以降は入らない。

`--out=`や`--data-in=`などの形式の名前（[共通規約](../internal.md#バイト列の入力の形式)）と、[Format](../internal_time/internal_time.Format.md)の書式の名前は、候補に含まない。

### 使用例

```
Argument0: Describe
Argument1: internal_crypto
Argument2: KeyAgreement

→ Result: KeyAgreement
→ Value0: 3
→ Value1: 3
→ Value2: 0
→ Value3: key-in,peer-in,out,async
→ Value4: Argument1=secp256k1|x25519|p256
```

この結果から、`x25519`が使えるかどうかは、`Value4`を`=`と`|`で分けて、`x25519`があるかどうかで判断できる。

### 関連項目

- [spec/saori-ex/internal_system/internal_system.ListFunctions.md](spec/saori-ex/internal_system/internal_system.ListFunctions.md)
- [spec/saori-ex/compat.md](spec/saori-ex/compat.md)
- [spec/saori-ex/internal.md](spec/saori-ex/internal.md)
- [spec/saori-ex/internal_time/internal_time.Format.md](spec/saori-ex/internal_time/internal_time.Format.md)

- 目次: spec/saori-ex/internal_system/index.md

---

## Digest

<!-- source: spec/saori-ex/internal_crypto/internal_crypto.Digest.md -->
**カテゴリ:** internal_crypto

**分類:** 規格

**対応:** SSP 2.9.13

### 書式

`Digest`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

ハッシュ値を求める。

- **Argument1**: アルゴリズム名（[一覧](index.md)のハッシュ関数のほか、\[SSP 2.9.27\] 暗号用ではない検査値の`crc32` / `adler32`）
- **Argument2**: data（既定の形式は`text`。`file`も使える）
- **オプション**: `--data-in=` / `--out=`（既定は`hex`） / `--charset=`

### 使用例

```
Argument0: Digest
Argument1: sha256
Argument2: abc

→ Result: ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad
```

文字列は既定でUTF-8のバイト列としてハッシュする。Shift_JISのバイト列のハッシュがほしいときは`--charset=Shift_JIS`を付けてください。

\[SSP 2.9.27\] `crc32`（CRC-32。zlib・gzip・PNGと同じ）と`adler32`（Adler-32。zlibと同じ）は、ファイルが壊れていないかを確かめるための検査値で、暗号としての強さは無い（改ざんの検出には使わない。それにはSHA-256などを使う）。結果は4バイト（上位から）で、`--out=`の既定の`hex`では8文字になる（`123456789`の`crc32`は`cbf43926`、`adler32`は`091e01de`）。`file`も使える。`HMAC`・`DeriveKey`・`TOTP`のアルゴリズムには使えない（400 `unsupported algorithm`）。

### 関連項目

- 目次: spec/saori-ex/internal_crypto/index.md

---

## HMAC

<!-- source: spec/saori-ex/internal_crypto/internal_crypto.HMAC.md -->
**カテゴリ:** internal_crypto

**分類:** 規格

**対応:** SSP 2.9.13

### 書式

`HMAC`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

HMACを求める。

- **Argument1**: アルゴリズム名
- **Argument2**: key（既定の形式は`text`）
- **Argument3**: data（既定の形式は`text`。`file`も使える）
- **オプション**: `--key-in=` / `--data-in=` / `--out=`（既定は`hex`） / `--charset=`

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: spec/saori-ex/internal_crypto/index.md

---

## Compare

<!-- source: spec/saori-ex/internal_crypto/internal_crypto.Compare.md -->
**カテゴリ:** internal_crypto

**分類:** 規格

**対応:** SSP 2.9.13

### 書式

`Compare`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

2つのバイト列を、内容によらず同じ時間で比べる。等しければ`1`、違えば`0`（長さが違えば`0`）。<br />
Webhookの署名の照合など、比べる時間から中身を推測されたくない場面に使う。16進の署名どうしを比べるときは`--a-in=hex --b-in=hex`にすると、大文字小文字の違いを気にしなくてよい。

- **Argument1**: a（既定の形式は`text`）
- **Argument2**: b（既定の形式は`text`）
- **オプション**: `--a-in=` / `--b-in=` / `--charset=`

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: spec/saori-ex/internal_crypto/index.md

---

## 共通鍵暗号（Encrypt / Decrypt）

<!-- source: spec/saori-ex/internal_crypto/internal_crypto_cipher.md -->
**分類:** 規格

### 書式

`共通鍵暗号（Encrypt / Decrypt）`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

アルゴリズムは次のとおり（名前のハイフン・アンダースコアの有無と大文字小文字は区別しない）。これ以外は400（`unsupported algorithm`）。

- **aes-256-gcm（推奨） / aes-128-gcm / chacha20-poly1305**: 認証付き暗号。改ざんされた暗号文は復号できない。暗号文の形は「nonce（12バイト）＋暗号文＋認証タグ（16バイト）」。
- **aes-256-cbc / aes-128-cbc**: PKCS#7のパディング。暗号文の形は「IV（16バイト）＋暗号文」。改ざんを検出できないので、ほかのシステムとやりとりするときだけ使うこと。
- **aes-256-ctr**: 暗号文の形は「IV（16バイト）＋暗号文」。改ざんを検出できない。
- **chacha20**: \[SSP 2.9.14\] 認証の付かないChaCha20（RFC 8439。nonceは12バイト、ブロックのカウンタは0から）。暗号文の形は「nonce（12バイト）＋暗号文」。改ざんを検出できないので、ほかのシステム（nostrのNIP-44など、MACを別に付ける方式）とやりとりするときだけ使うこと。

鍵（key）の長さはアルゴリズムの鍵長ちょうど（AES-256とChaCha20は32バイト、AES-128は16バイト）でなければ400（`invalid key`）。パスワードから鍵を作るときは[DeriveKey](internal_crypto.DeriveKey.md)を通してください。<br />
nonce / IVは暗号化のたびに乱数で作って暗号文の先頭に付ける。`--iv=`（nonce / IVを指定する）と`--pack=none`（先頭に付けない）は、ほかのシステムがnonceを別に受け渡す場合のためだけのものである。**同じ鍵で同じnonce / IVを2回使うと、GCM・ChaCha20-Poly1305・CTRは暗号として破れる**（平文が漏れ、改ざんもできるようになる）。`--iv=`に固定の値を書いて使い回さないでください。

オプションの誤りは、どれも400（`invalid parameter`）である。

- `--aad=`を、認証の付かない方式（CBC・CTR・`chacha20`）に付けた。
- `--iv=`の長さが、方式のnonce / IVの長さ（上の「12バイト」または「16バイト」）ちょうどでない。
- `--pack=`に`none`以外を書いた。

### 使用例

原稿に記述例はありません。

### 関連項目

- [spec/saori-ex/internal_crypto/internal_crypto.DeriveKey.md](spec/saori-ex/internal_crypto/internal_crypto.DeriveKey.md)

- 目次: spec/saori-ex/internal_crypto/index.md

---

## Encrypt

<!-- source: spec/saori-ex/internal_crypto/internal_crypto.Encrypt.md -->
**カテゴリ:** internal_crypto

**分類:** 規格

**対応:** SSP 2.9.13

### 書式

`Encrypt`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

共通鍵暗号で暗号化する。

- **Argument1**: アルゴリズム名（[共通鍵暗号](internal_crypto_cipher.md)を参照）
- **Argument2**: key（既定の形式は`text`）
- **Argument3**: data（既定の形式は`text`）
- **オプション**: `--key-in=` / `--data-in=` / `--aad=`（追加認証データ。認証付き暗号だけ。`--aad-in=`、既定の形式は`text`） / `--iv=`（`--iv-in=`、既定の形式は`hex`） / `--pack=none` / `--out=`（既定は`base64`） / `--charset=`

### 使用例

```
Argument0: Encrypt
Argument1: aes-256-gcm
Argument2: 000102030405060708090a0b0c0d0e0f101112131415161718191a1b1c1d1e1f
Argument3: secret message
Argument4: --key-in=hex

→ Result: （毎回違うbase64）
```

### 関連項目

- [spec/saori-ex/internal_crypto/internal_crypto_cipher.md](spec/saori-ex/internal_crypto/internal_crypto_cipher.md)

- 目次: spec/saori-ex/internal_crypto/index.md

---

## Decrypt

<!-- source: spec/saori-ex/internal_crypto/internal_crypto.Decrypt.md -->
**カテゴリ:** internal_crypto

**分類:** 規格

**対応:** SSP 2.9.13

### 書式

`Decrypt`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

[Encrypt](internal_crypto.Encrypt.md)の暗号文を復号する。<br />
復号できなければ500（`authentication failed`）。認証付き暗号では暗号文・認証タグ・`--aad=`のどれかが違えばこれになる。CBCではパディングが合わないときにこれになる。暗号文が、先頭のnonce / IV（認証付き暗号では、それに加えて末尾の認証タグ）より短いときも、これになる。認証の付かないCTRと`chacha20`は、間違った鍵でも何かしらの値を返す。

- **Argument1**: アルゴリズム名
- **Argument2**: key（既定の形式は`text`）
- **Argument3**: ciphertext（既定の形式は`base64`）
- **オプション**: `--key-in=` / `--ciphertext-in=` / `--aad=` / `--aad-in=` / `--iv=` / `--iv-in=` / `--pack=none` / `--out=`（既定は`text`） / `--charset=`

`--pack=none`のときは`--iv=`が要る。`--pack=none`でないとき（nonce / IVが暗号文の先頭にあるとき）に`--iv=`を付けると400（`invalid parameter`）。

### 使用例

原稿に記述例はありません。

### 関連項目

- [spec/saori-ex/internal_crypto/internal_crypto.Encrypt.md](spec/saori-ex/internal_crypto/internal_crypto.Encrypt.md)

- 目次: spec/saori-ex/internal_crypto/index.md

---

## DeriveKey

<!-- source: spec/saori-ex/internal_crypto/internal_crypto.DeriveKey.md -->
**カテゴリ:** internal_crypto

**分類:** 規格

**対応:** SSP 2.9.13

### 書式

`DeriveKey`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

パスワードなどから、暗号の鍵などに使うバイト列を導出する。方式ごとのパラメータはオプションで指定し、その方式で使わないオプションを書くと400（`invalid parameter`）。<br />
時間とメモリを使う処理なので、[`--async`](../async.md)を推奨。

- **Argument1**: 方式：`pbkdf2` / `hkdf` / `hkdf-extract` / `hkdf-expand` / `scrypt` / `argon2id`
- **Argument2**: password（既定の形式は`text`）
- **Argument3**: salt（既定の形式は`text`）
- **Argument4**: 長さ（バイト。1～1024）
- **オプション**: `--password-in=` / `--salt-in=` / 下の方式ごとのオプション / `--out=`（既定は`hex`） / `--charset=`

- **pbkdf2**: `--digest=`（既定は`sha256`） / `--iterations=`（既定は600000。1～10000000）
- **hkdf**: `--digest=`（既定は`sha256`） / `--info=`（`--info-in=`、既定の形式は`text`）。passwordが入力の鍵（IKM）で、空にはできない（空だと400 `invalid parameter`）。saltは空でもよい。
- **hkdf-extract**: \[SSP 2.9.14\] HKDFのextractだけ（RFC 5869 §2.2）。`--digest=`（既定は`sha256`）。passwordが入力の鍵（IKM。空にはできない。空だと400 `invalid parameter`）、saltはそのまま。結果はPRKで、長さはハッシュの長さちょうど（sha256なら32）でなければ400（`out of range`）。
- **hkdf-expand**: \[SSP 2.9.14\] HKDFのexpandだけ（RFC 5869 §2.3）。`--digest=`（既定は`sha256`） / `--info=`。passwordがPRK（空にはできない。空だと400 `invalid parameter`）。saltは空にする（空でなければ400 `invalid parameter`）。長さはハッシュの長さ×255まで。
- **scrypt**: `--n=`（既定は8192。2の累乗で、2以上。そうでなければ400 `invalid parameter`） / `--r=`（既定は8） / `--p=`（既定は10。1～16）。N×r×128バイトが12MiBまで。
- **argon2id**: `--iterations=`（既定は3。1～1000） / `--memory=`（KiB。既定は12288。lanes×8～12288） / `--lanes=`（既定は1。1～16）。saltは8バイト以上（短いと400 `invalid parameter`）、長さは4以上（短いと400 `out of range`）。バージョンは1.3（0x13）。秘密鍵（secret）と関連データ（associated data）は使えない。

範囲の外は400（`out of range`）。既定のパラメータはOWASPの推奨のうちメモリの上限（12MiB）に収まる組み合わせである。

### 使用例

```
Argument0: DeriveKey
Argument1: pbkdf2
Argument2: password
Argument3: salt
Argument4: 20
Argument5: --digest=sha1
Argument6: --iterations=4096

→ Result: 4b007901b765489abead49d926f721d065a429c1
```

### 関連項目

- [spec/saori-ex/async.md](spec/saori-ex/async.md)

- 目次: spec/saori-ex/internal_crypto/index.md

---

## HashPassword

<!-- source: spec/saori-ex/internal_crypto/internal_crypto.HashPassword.md -->
**カテゴリ:** internal_crypto

**分類:** 規格

**対応:** SSP 2.9.13

### 書式

`HashPassword`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

パスワードを保存用にハッシュし、PHC文字列（方式・パラメータ・ソルト・ハッシュをまとめた1行の文字列）で返す。ソルトは毎回16バイトの乱数、ハッシュは32バイト、パラメータは下の表で固定（OWASPの推奨のうち、メモリの上限12MiBに収まるもの）。<br />
保存した文字列は[VerifyPassword](internal_crypto.VerifyPassword.md)で照合する。[`--async`](../async.md)を推奨。

- **Argument1**: password（既定の形式は`text`）
- **オプション**: `--method=`（下の表。既定は`argon2id`） / `--password-in=` / `--charset=`

- **argon2id**: `$argon2id$v=19$m=12288,t=3,p=1$ソルト$ハッシュ`
- **scrypt**: `$scrypt$ln=13,r=8,p=10$ソルト$ハッシュ`（ln は N の2を底とする対数）
- **pbkdf2-sha256**: `$pbkdf2-sha256$i=600000,l=32$ソルト$ハッシュ`
- **bcrypt**: \[SSP 2.9.23\] `$2b$12$`＋ソルト22文字＋ハッシュ31文字。パスワードは先頭の72バイトまでしか使われない。
- **sha512-crypt**: \[SSP 2.9.23\] `$6$rounds=656000$ソルト$ハッシュ`（ソルトは16文字）
- **sha256-crypt**: \[SSP 2.9.23\] `$5$rounds=535000$ソルト$ハッシュ`（ソルトは16文字）
- **md5-crypt**: \[SSP 2.9.23\] `$1$ソルト$ハッシュ`（ソルトは8文字）
- **apr1**: \[SSP 2.9.23\] `$apr1$ソルト$ハッシュ`（ソルトは8文字。Apacheのhtpasswdの形式）
- **bsdi-crypt**: \[SSP 2.9.23\] `_`＋反復回数4文字＋ソルト4文字＋ハッシュ11文字（BSDiの拡張DES。反復回数は5001）
- **des-crypt**: \[SSP 2.9.23\] ソルト2文字＋ハッシュ11文字（伝統的なcrypt(3)のDES）。パスワードは先頭の8文字までしか使われない。

ソルトとハッシュはbase64（パディングなし）である。<br />
\[SSP 2.9.23\] bcrypt以下はcrypt(3)の形式で、ほかのシステム（/etc/shadow、htpasswd、PHPの`password_hash`など）とやりとりするためのもの。`--method=`の名前のハイフン・アンダースコアと大文字小文字は無視する。ソルトとハッシュは各形式の文字（`./0-9A-Za-z`）で、パラメータは上の表で固定。md5-crypt・apr1・bsdi-crypt・des-cryptは今では弱い方式なので、相互運用のほかには使わないこと。crypt(3)の形式ではパスワードにNUL（0x00）を含められず、含めると400（`invalid parameter`）。1024バイトを超えるパスワードは400（`out of range`）。

### 使用例

原稿に記述例はありません。

### 関連項目

- [spec/saori-ex/internal_crypto/internal_crypto.VerifyPassword.md](spec/saori-ex/internal_crypto/internal_crypto.VerifyPassword.md)
- [spec/saori-ex/async.md](spec/saori-ex/async.md)

- 目次: spec/saori-ex/internal_crypto/index.md

---

## VerifyPassword

<!-- source: spec/saori-ex/internal_crypto/internal_crypto.VerifyPassword.md -->
**カテゴリ:** internal_crypto

**分類:** 規格

**対応:** SSP 2.9.13

### 書式

`VerifyPassword`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

パスワードがPHC文字列と一致するかを調べ、一致すれば`1`、しなければ`0`を返す。パラメータはPHC文字列から読む。[`--async`](../async.md)を推奨。<br />
[HashPassword](internal_crypto.HashPassword.md)の出力のほか、同じ形のものなら他の実装が作った文字列も読める（`$argon2id$`（`v=`の無いもの・`v=16`も可） / `$scrypt$` / `$pbkdf2-sha1$` / `$pbkdf2-sha256$` / `$pbkdf2-sha512$`）。ただしメモリの上限（12MiB）を超えるパラメータのもの（argon2-cffiの既定の64MiBなど）は400（`out of range`）で照合できない。<br />
\[SSP 2.9.23\] crypt(3)の形式も読める（`$2a$` / `$2b$` / `$2y$`（bcrypt。3つとも同じに扱う） / `$6$` / `$5$`（`rounds=`の無いもの・1000未満を1000に切り上げるものも可） / `$1$` / `$apr1$` / `_`で始まる20文字（BSDiの拡張DES） / 13文字（伝統的なDES））。bcryptのコストは16まで、SHA-cryptの`rounds=`は10000000までで、それを超えると400（`out of range`）。`$2x$`・`$2$`は扱わない。<br />
これ以外の方式は400（`unsupported algorithm`）、形の誤りは400（`invalid parameter`）、パラメータが[DeriveKey](internal_crypto.DeriveKey.md)の範囲の外なら400（`out of range`。scryptの`ln=`は1～62でなければ、これになる）。pbkdf2の`l=`がハッシュの長さと合わないときも、形の誤りとして400（`invalid parameter`）である。

- **Argument1**: password（既定の形式は`text`）
- **Argument2**: PHC文字列（\[SSP 2.9.23\] またはcrypt(3)の形式の文字列）
- **オプション**: `--password-in=` / `--charset=`

### 使用例

原稿に記述例はありません。

### 関連項目

- [spec/saori-ex/async.md](spec/saori-ex/async.md)
- [spec/saori-ex/internal_crypto/internal_crypto.HashPassword.md](spec/saori-ex/internal_crypto/internal_crypto.HashPassword.md)
- [spec/saori-ex/internal_crypto/internal_crypto.DeriveKey.md](spec/saori-ex/internal_crypto/internal_crypto.DeriveKey.md)

- 目次: spec/saori-ex/internal_crypto/index.md

---

## Protect

<!-- source: spec/saori-ex/internal_crypto/internal_crypto.Protect.md -->
**カテゴリ:** internal_crypto

**分類:** 規格

**対応:** SSP 2.9.13

### 書式

`Protect`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

データをOSのデータ保護機能（WindowsのDPAPI）で包む。包んだものは同じPCの同じユーザー（`--scope=machine`なら同じPCの全ユーザー）でしか[Unprotect](internal_crypto.Unprotect.md)できない。<br />
セーブデータに置くトークンなどを、ほかのPCやほかのユーザーにコピーされても読めないようにするためのもので、ゴースト同士を分けるものではない（同じユーザーで動くほかのゴーストやプログラムは戻せる）。

- **Argument1**: data（既定の形式は`text`）
- **オプション**: `--data-in=` / `--scope=user`（既定） / `--scope=machine`（これ以外の値は400 `invalid parameter`） / `--out=`（既定は`base64`） / `--charset=`

**セーブデータを別のPCへ持っていった場合（SSPのセーブデータ共有、クラウドストレージでの同期、手でのコピーなど）や、Windowsのユーザーを作り直した場合は、Unprotectできなくなる**。スクリプトはUnprotectの失敗を「ログインし直してもらう」などとして扱ってください。

### 使用例

原稿に記述例はありません。

### 関連項目

- [spec/saori-ex/internal_crypto/internal_crypto.Unprotect.md](spec/saori-ex/internal_crypto/internal_crypto.Unprotect.md)

- 目次: spec/saori-ex/internal_crypto/index.md

---

## Unprotect

<!-- source: spec/saori-ex/internal_crypto/internal_crypto.Unprotect.md -->
**カテゴリ:** internal_crypto

**分類:** 規格

**対応:** SSP 2.9.13

### 書式

`Unprotect`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

[Protect](internal_crypto.Protect.md)で包んだデータを元に戻す。戻せなければ500（`authentication failed`）。

- **Argument1**: data（既定の形式は`base64`）
- **オプション**: `--data-in=` / `--out=`（既定は`text`） / `--charset=`

### 使用例

原稿に記述例はありません。

### 関連項目

- [spec/saori-ex/internal_crypto/internal_crypto.Protect.md](spec/saori-ex/internal_crypto/internal_crypto.Protect.md)

- 目次: spec/saori-ex/internal_crypto/index.md

---

## TOTP

<!-- source: spec/saori-ex/internal_crypto/internal_crypto.TOTP.md -->
**カテゴリ:** internal_crypto

**分類:** 規格

**対応:** SSP 2.9.13

### 書式

`TOTP`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

時刻ベースのワンタイムパスワード（RFC 6238。2段階認証のアプリが出す数字）を求める。桁数に満たなければ先頭を0で埋める。

- **Argument1**: key（既定の形式は`base32`。認証アプリに登録する秘密鍵の文字列）
- **オプション**: `--key-in=` / `--digits=`（既定は6。6～10） / `--period=`（秒。既定は30。1～86400）（範囲の外は400 `out of range`） / `--digest=`（既定は`sha1`。`md5`は使えず、400 `unsupported algorithm`） / `--time=`（日時。[internal_time](../internal_time/index.md)の日時の引数と同じ書き方で、ゾーンの無いものはOSのタイムゾーンの時刻。既定は現在時刻） / `--charset=`

### 使用例

```
Argument0: TOTP
Argument1: GEZDGNBVGY3TQOJQGEZDGNBVGY3TQOJQ
Argument2: --time=59
Argument3: --digits=8

→ Result: 94287082
```

### 関連項目

- 目次: spec/saori-ex/internal_crypto/index.md

---

## 公開鍵暗号（GenerateKeyPair / Sign / Verify / KeyAgreement）

<!-- source: spec/saori-ex/internal_crypto/internal_crypto_pkey.md -->
**分類:** 規格

### 書式

`公開鍵暗号（GenerateKeyPair / Sign / Verify / KeyAgreement）`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

署名の方式は次のとおり（名前のハイフン・アンダースコアの有無と大文字小文字は区別しない）。これ以外は400（`unsupported algorithm`）。`ed25519`～`ps512`は、それぞれJWT（JWS）のalgの`EdDSA` / `ES256` / `ES384` / `ES512` / `RS256` / `RS384` / `RS512` / `PS256` / `PS384` / `PS512`と同じ署名になる。\[SSP 2.9.27\] `es384` `es512` `rs384` `rs512` `ps384` `ps512`が加わった。

- **ed25519**: Ed25519（RFC 8032）。署名は64バイト。
- **es256 / es384 / es512**: ECDSA（es256はP-256 + SHA-256、es384はP-384 + SHA-384、es512はP-521 + SHA-512）。署名はr‖sで、64 / 96 / 132バイト（JWSと同じ形で、DER形式ではない。P-521のrとsは66バイトずつ）。
- **rs256 / rs384 / rs512**: RSA（RSASSA-PKCS1-v1_5）+ SHA-256 / SHA-384 / SHA-512。
- **ps256 / ps384 / ps512**: RSA（RSASSA-PSS）+ SHA-256 / SHA-384 / SHA-512。MGF1も同じハッシュ、ソルトはそのハッシュの長さ（32 / 48 / 64バイト。JWAのPS256 / PS384 / PS512と同じ）。
- **bip340**: secp256k1のSchnorr署名（BIP-340。nostrのイベントの署名と同じ）。署名は64バイト。メッセージはハッシュせずにそのまま署名する（長さは自由。nostrではイベントのID（32バイト）を`--data-in=hex`で渡す）。鍵の渡し方はほかの方式と違う（下を参照）。

鍵は1行のDERのbase64か、PEMで渡す。[GenerateKeyPair](internal_crypto.GenerateKeyPair.md)は前者（秘密鍵はPKCS#8、公開鍵はSubjectPublicKeyInfo）を出力する。<br />
PEMは改行を含みSAORIのヘッダに書けないので、改行を空白にしたもの（または改行を除いて1行にしたもの）を渡してください。`-----BEGIN`で始まればPEMとして、`-----BEGIN ...-----`と`-----END`の間をbase64として読む。<br />
秘密鍵はPKCS#8（`PRIVATE KEY`）のほか、RSAはPKCS#1（`RSA PRIVATE KEY`）、ECDSAはSEC1（`EC PRIVATE KEY`）も読める。パスワードで暗号化された秘密鍵は読めない。公開鍵はSubjectPublicKeyInfo（`PUBLIC KEY`）である。<br />
RSAの鍵は2048～4096ビット、ECDSAの鍵は方式の曲線（es256はP-256、es384はP-384、es512はP-521）だけである。読めない鍵・種類や大きさが方式に合わない鍵は400（`invalid key`）。

**`bip340`は、DER / PEMではなく生の値**である。秘密鍵は32バイト、公開鍵はx座標だけの32バイト（BIP-340の形。nostrの公開鍵と同じ）で、既定の形式は`hex`である。`--key-in=`で読み方を変えられる（`--key-in=bech32`なら`nsec1...` / `npub1...`をそのまま渡せる）。<br />
長さが違う鍵、0や位数以上の秘密鍵は400（`invalid key`）。`--key-in=`は`bip340`でだけ使える（ほかの方式で付けると400 `invalid parameter`）。

[KeyAgreement](internal_crypto.KeyAgreement.md)の鍵（`secp256k1` `x25519` `p256`）も、同じく生の値である（形は`KeyAgreement`の説明を参照）。

### 使用例

原稿に記述例はありません。

### 関連項目

- [spec/saori-ex/internal_crypto/internal_crypto.GenerateKeyPair.md](spec/saori-ex/internal_crypto/internal_crypto.GenerateKeyPair.md)
- [spec/saori-ex/internal_crypto/internal_crypto.KeyAgreement.md](spec/saori-ex/internal_crypto/internal_crypto.KeyAgreement.md)

- 目次: spec/saori-ex/internal_crypto/index.md

---

## GenerateKeyPair

<!-- source: spec/saori-ex/internal_crypto/internal_crypto.GenerateKeyPair.md -->
**カテゴリ:** internal_crypto

**分類:** 規格

**対応:** SSP 2.9.14（`es384` `es512` `x25519` `p256`は SSP 2.9.27）

### 書式

`GenerateKeyPair`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

公開鍵暗号の鍵ペアを作る。`Value0`に秘密鍵（PKCS#8）、`Value1`に公開鍵（SubjectPublicKeyInfo）が、どちらもDERのbase64で入る。`Result`は`Value0`と同じ。<br />
RSAの鍵の生成は数秒かかることがあるので、[`--async`](../async.md)を推奨（非同期の呼び出しでは、秘密鍵がReference4、公開鍵がReference5に入る）。<br />
秘密鍵は必要なら[Protect](internal_crypto.Protect.md)で包んで保存してください。

- **Argument1**: 方式：`ed25519` / `es256`（P-256） / `es384`（P-384。\[SSP 2.9.27\]） / `es512`（P-521。\[SSP 2.9.27\]） / `rsa-2048` / `rsa-3072` / `rsa-4096`（RSAの鍵は`rs256`～`ps512`のどれにも使える） / `bip340`（secp256k1） / `x25519`（\[SSP 2.9.27\]） / `p256`（\[SSP 2.9.27\]）

`bip340` `x25519` `p256`だけは、DERではなく生の値が、どちらも16進（小文字）で入る。

- **bip340**: `Value0`に秘密鍵（32バイト）、`Value1`にx座標だけの公開鍵（32バイト）。nostrの`nsec` / `npub`にするときは[Convert](../internal_data/internal_data.Convert.md)の`--out=bech32`を使う。この鍵は[KeyAgreement](internal_crypto.KeyAgreement.md)の`secp256k1`にもそのまま使える。
- **x25519**: `Value0`に秘密鍵（32バイト）、`Value1`に公開鍵（32バイト）。[KeyAgreement](internal_crypto.KeyAgreement.md)の`x25519`にそのまま使える。
- **p256**: `Value0`に秘密鍵（32バイト）、`Value1`に非圧縮形式の公開鍵（65バイト。先頭が`04`）。[KeyAgreement](internal_crypto.KeyAgreement.md)の`p256`にそのまま使える。署名用の`es256`の鍵（DER）とは形が違う。

### 使用例

原稿に記述例はありません。

### 関連項目

- [spec/saori-ex/async.md](spec/saori-ex/async.md)
- [spec/saori-ex/internal_crypto/internal_crypto.Protect.md](spec/saori-ex/internal_crypto/internal_crypto.Protect.md)
- [spec/saori-ex/internal_data/internal_data.Convert.md](spec/saori-ex/internal_data/internal_data.Convert.md)
- [spec/saori-ex/internal_crypto/internal_crypto.KeyAgreement.md](spec/saori-ex/internal_crypto/internal_crypto.KeyAgreement.md)

- 目次: spec/saori-ex/internal_crypto/index.md

---

## Sign

<!-- source: spec/saori-ex/internal_crypto/internal_crypto.Sign.md -->
**カテゴリ:** internal_crypto

**分類:** 規格

**対応:** SSP 2.9.14

### 書式

`Sign`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

秘密鍵でデータに署名する。

- **Argument1**: 方式（[公開鍵暗号](internal_crypto_pkey.md)を参照）
- **Argument2**: 秘密鍵
- **Argument3**: data（既定の形式は`text`）
- **オプション**: `--data-in=` / `--out=`（既定は`base64url`。`bip340`は`hex`） / `--charset=` / `--key-in=`（`bip340`だけ。既定は`hex`） / `--aux=`（`bip340`だけ。BIP-340の補助の乱数32バイト。`--aux-in=`、既定の形式は`hex`。省略時は毎回乱数。テストベクタと突き合わせるとき以外は使わないこと）

### 使用例

```
Argument0: Sign
Argument1: ed25519
Argument2: MC4CAQAwBQYDK2VwBCIEIJ1hsZ3v/VpguoRK9JLsLMREScVpezJpGXA7rAMcrn9g
Argument3: eyJhbGciOiJFZERTQSJ9.RXhhbXBsZSBvZiBFZDI1NTE5IHNpZ25pbmc

→ Result: hgyY0il_MGCjP0JzlnLWG1PPOt7-09PGcvMg3AIbQR6dWbhijcNR4ki4iylGjg5BhVsPt9g7sVvpAr_MuM0KAg
```

```
Argument0: Sign
Argument1: bip340
Argument2: b7e151628aed2a6abf7158809cf4f3c762e7160f38b4da56a784d9045190cfef
Argument3: 243f6a8885a308d313198a2e03707344a4093822299f31d0082efa98ec4e6c89
Argument4: --data-in=hex
Argument5: --aux=0000000000000000000000000000000000000000000000000000000000000001

→ Result: 6896bd60eeae296db48a229ff71dfe071bde413e6d43f917dc8dcf8c78de33418906d11ac976abccb20b091292bff4ea897efcb639ea871cfa95f6de339e4b0a
```

（BIP-340のテストベクタ1）

Ed25519とRSA（rs256 / rs384 / rs512）は、同じ鍵とデータなら毎回同じ署名になる。es256 / es384 / es512・ps256 / ps384 / ps512・bip340は毎回違う署名になる（どれも[Verify](internal_crypto.Verify.md)で検証できる）。

### 関連項目

- [spec/saori-ex/internal_crypto/internal_crypto_pkey.md](spec/saori-ex/internal_crypto/internal_crypto_pkey.md)
- [spec/saori-ex/internal_crypto/internal_crypto.Verify.md](spec/saori-ex/internal_crypto/internal_crypto.Verify.md)

- 目次: spec/saori-ex/internal_crypto/index.md

---

## Verify

<!-- source: spec/saori-ex/internal_crypto/internal_crypto.Verify.md -->
**カテゴリ:** internal_crypto

**分類:** 規格

**対応:** SSP 2.9.14

### 書式

`Verify`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

署名を公開鍵で検証する。正しければ`1`、正しくなければ`0`（署名の長さが違うときも`0`）。公開鍵の代わりに秘密鍵を渡してもよい（`bip340`を除く）。<br />
`bip340`では、32バイトだが曲線上の点にならない公開鍵も、BIP-340の決まりどおり`0`になる（長さが違えば400 `invalid key`）。

- **Argument1**: 方式（[公開鍵暗号](internal_crypto_pkey.md)を参照）
- **Argument2**: 公開鍵
- **Argument3**: data（既定の形式は`text`）
- **Argument4**: signature（既定の形式は`base64url`。`bip340`は`hex`）
- **オプション**: `--data-in=` / `--signature-in=` / `--charset=` / `--key-in=`（`bip340`だけ。既定は`hex`）

### 使用例

原稿に記述例はありません。

### 関連項目

- [spec/saori-ex/internal_crypto/internal_crypto_pkey.md](spec/saori-ex/internal_crypto/internal_crypto_pkey.md)

- 目次: spec/saori-ex/internal_crypto/index.md

---

## KeyAgreement

<!-- source: spec/saori-ex/internal_crypto/internal_crypto.KeyAgreement.md -->
**カテゴリ:** internal_crypto

**分類:** 規格

**対応:** SSP 2.9.14（`x25519` / `p256`は SSP 2.9.27）

### 書式

`KeyAgreement`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

自分の秘密鍵と相手の公開鍵から、2人だけが同じ値を得られる共有の秘密を求める（ECDH）。結果は32バイトで、ハッシュはしない（`secp256k1`は点のx座標そのままで、nostrのNIP-44と同じ。`x25519`はRFC 7748の結果そのまま、`p256`は点のx座標そのまま）。<br />
**結果をそのまま暗号の鍵にしないこと。**[DeriveKey](internal_crypto.DeriveKey.md)の`hkdf`（または`hkdf-extract`）を通してから使ってください。

- **Argument1**: 方式：`secp256k1` / `x25519`（\[SSP 2.9.27\]） / `p256`（\[SSP 2.9.27\]。NIST P-256 = secp256r1 = prime256v1）
- **Argument2**: 秘密鍵（32バイト。既定の形式は`hex`）
- **Argument3**: 相手の公開鍵（既定の形式は`hex`）
- **オプション**: `--key-in=` / `--peer-in=` / `--out=`（既定は`hex`）

鍵は、DER / PEMではなく生の値である。

- **secp256k1**: 相手の公開鍵は、x座標だけの32バイト（BIP-340 / nostrの形）、圧縮形式の33バイト、非圧縮形式の65バイトのどれでもよい。
- **x25519**: 秘密鍵も相手の公開鍵も32バイト（RFC 7748。秘密鍵のビットの調整（clamping）はSSPがする）。結果が全部0になる公開鍵（位数の小さい点）は、受け付けない。
- **p256**: 相手の公開鍵は、圧縮形式の33バイト（先頭が`02`か`03`）か、非圧縮形式の65バイト（先頭が`04`）。x座標だけの32バイトは受け付けない（`secp256k1`と違い、P-256の公開鍵の形ではない）。

秘密鍵が範囲外（0や位数以上、`x25519`では32バイトでない）、相手の公開鍵が曲線上の点でない・長さが違うときは400（`invalid key`）。`x25519` / `p256`の鍵は[GenerateKeyPair](internal_crypto.GenerateKeyPair.md)で作れる。

### 使用例

```
Argument0: KeyAgreement
Argument1: secp256k1
Argument2: 315e59ff51cb9209768cf7da80791ddcaae56ac9775eb25b6dee1234bc5d2268
Argument3: c2f9d9948dc8c7c38321e4b85c8558872eafa0641cd269db76848a6073e69133

→ Result: 5ad01c0fc57ed5f92a0518b6440ca876eb1f247ddbb237ba1caaabbf4cebbdce
```

```
Argument0: DeriveKey
Argument1: hkdf-extract
Argument2: 5ad01c0fc57ed5f92a0518b6440ca876eb1f247ddbb237ba1caaabbf4cebbdce
Argument3: nip44-v2
Argument4: 32
Argument5: --password-in=hex

→ Result: 3dfef0ce2a4d80a25e7a328accf73448ef67096f65f79588e358d9a0eb9013f1
```

（NIP-44の会話鍵。NIP-44のテストベクタ）

```
Argument0: KeyAgreement
Argument1: x25519
Argument2: 77076d0a7318a57d3c16c17251b26645df4c2f87ebc0992ab177fba51db92c2a
Argument3: de9edb7d7b7dc1b4d35b61c2ece435373f8343c85b78674dadfc7e146f882b4f

→ Result: 4a5d9d5ba4ce2de1728e3bf480350f25e07e21c947d19e3376f09b3c1e161742
```

（RFC 7748 §6.1のテストベクタ。`p256`は、RFC 5903 §8.1の`i`を秘密鍵に、相手の公開鍵を`04`＋`gr`のx・yにして、`d6840f6b42f6edafd13116e0e12565202fef8e9ece7dce03812464d04b9442de`が得られる）

### 関連項目

- [spec/saori-ex/internal_crypto/internal_crypto.DeriveKey.md](spec/saori-ex/internal_crypto/internal_crypto.DeriveKey.md)
- [spec/saori-ex/internal_crypto/internal_crypto.GenerateKeyPair.md](spec/saori-ex/internal_crypto/internal_crypto.GenerateKeyPair.md)

- 目次: spec/saori-ex/internal_crypto/index.md

---

## Bytes

<!-- source: spec/saori-ex/internal_random/internal_random.Bytes.md -->
**カテゴリ:** internal_random

**分類:** 規格

**対応:** SSP 2.9.13

### 書式

`Bytes`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

ランダムなバイト列を返す。ソルトやトークンの生成などに使う。

- **Argument1**: バイト数（1～1024。範囲外は400 `out of range`）
- **オプション**: `--out=`（既定は`hex`）

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: spec/saori-ex/internal_random/index.md

---

## Number

<!-- source: spec/saori-ex/internal_random/internal_random.Number.md -->
**カテゴリ:** internal_random

**分類:** 規格

**対応:** SSP 2.9.13

### 書式

`Number`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

最小以上・最大以下の整数を、偏りなく1つ選ぶ。64ビット符号付き整数の範囲で使える。最小が最大より大きければ400（`invalid parameter`）。

- **Argument1**: 最小
- **Argument2**: 最大

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: spec/saori-ex/internal_random/index.md

---

## UUID

<!-- source: spec/saori-ex/internal_random/internal_random.UUID.md -->
**カテゴリ:** internal_random

**分類:** 規格

**対応:** SSP 2.9.13

### 書式

`UUID`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

UUID（RFC 9562）を小文字の正規の表記（`xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx`）で返す。<br />
バージョン4は全体がランダム。バージョン7は先頭の48ビットが現在時刻（UNIX時刻のミリ秒）で、作った順に並べやすい（同じミリ秒の中での順序は保証しない）。

- **オプション**: `--version=4`（既定） / `--version=7`（これ以外の値は400 `invalid parameter`）

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: spec/saori-ex/internal_random/index.md

---

## 日時の引数

<!-- source: spec/saori-ex/internal_time/datetime-argument.md -->
**分類:** 規格

### 書式

`日時の引数`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

日時を受け取る引数には次のどれかを書く。どれとしても読めなければ400（`invalid parameter`）。存在しない日付（2月30日など）も400。

- **整数**: エポック秒。負の値（1970年より前）も書ける。
- **now**: 現在時刻。
- **ISO 8601**: `2026-10-11`、`2026-10-11T21:00:00+09:00`、`2026-10-11 21:00`、`20261011T210000Z`など。小数秒は読み捨てる。<br />
  ゾーン（`Z`や`+09:00`）の無いものは`--tz=`のゾーンの時刻として読む。夏時間の切り替えで2度ある時刻・存在しない時刻の扱いは、[ゾーン](zone-tz.md#夏時間の切り替えの前後)を参照。
- **HTTPの日付**: `Sun, 11 Oct 2026 12:00:00 GMT`など。

扱える範囲はUTCで0001-01-01～9999-12-31である（`--tz=local`のときは1601年以降）。範囲の外は400（`out of range`）。<br />
ただし、ISO 8601・HTTPの日付の文字列で書けるのは1601年以降である（それより前は400 `invalid parameter`。整数のエポック秒なら書ける）。<br />
範囲はUTCで決まるので、9999-12-31の近くを東（`+09:00`など）のゾーンで整形すると、年が10000（5桁）になることがある。

### 使用例

原稿に記述例はありません。

### 関連項目

- [spec/saori-ex/internal_time/zone-tz.md](spec/saori-ex/internal_time/zone-tz.md)

- 目次: spec/saori-ex/internal_time/index.md

---

## ゾーン（--tz=）

<!-- source: spec/saori-ex/internal_time/zone-tz.md -->
**分類:** 規格

### 書式

`ゾーン（--tz=）`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

- **local**: （既定）OSのタイムゾーン。その日時の夏時間を反映する。
- **UTC / Z**: UTC。
- **+09:00 / +0900 / +09**: UTCからのオフセット（±18:00まで）。
- **名前付きのゾーン**: IANAのタイムゾーン名（`Asia/Tokyo`、`America/New_York`など）か、Windowsのタイムゾーン名（`Tokyo Standard Time`など）。大文字小文字は区別しない。その日時の夏時間を反映する。<br />
  ゾーンの規則はOS（Windows）のタイムゾーン情報を使う。IANAの名前はUnicode CLDRの対応表でWindowsの名前に引き直す。OSが持っていない名前は400（`invalid parameter`）。UTCとして扱うことはしない。

名前付きのゾーンの規則はOSのタイムゾーン情報の範囲のものである。OSの情報に無い昔の規則（多くは2000年代より前）は、OSが持つ最初の年の規則で代用される。

## 夏時間の切り替えの前後

ゾーンの日時（壁時計の時刻）をUTCに直すとき（ゾーンの無いISO 8601の日時を読むとき、[Add](internal_time.Add.md)の`day`以上で足した結果を求めるとき）、夏時間の切り替えの前後には、あいまいな時刻がある。`local`にも名前付きのゾーンにも、ゾーンが西側（オフセットがマイナス）か東側（オフセットがプラス）かによらず、次のとおりに決める。\[SSP 2.9.27\]

- **2度ある時刻**（夏時間が終わって時計が戻る日）: 先の方、つまり夏時間のままの時刻にする。たとえば`America/New_York`の`2026-11-01T01:30`は`2026-11-01T01:30:00-04:00`である。
- **存在しない時刻**（夏時間が始まって時計が進む日）: 切り替え前のオフセットで読むので、進んだ側の時刻になる。たとえば`America/New_York`の`2026-03-08T02:30`は`2026-03-08T03:30:00-04:00`、`Europe/Berlin`の`2026-03-29T02:30`は`2026-03-29T03:30:00+02:00`である。

\[SSP 2.9.26\]以前は、オフセットがマイナスのゾーンで、存在しない時刻が1時間戻っていた（`America/New_York`の`02:30`が`01:30-05:00`になった）。2度ある時刻の選び方も、ゾーンの東西で逆だった。

### 使用例

原稿に記述例はありません。

### 関連項目

- [spec/saori-ex/internal_time/internal_time.Add.md](spec/saori-ex/internal_time/internal_time.Add.md)

- 目次: spec/saori-ex/internal_time/index.md

---

## Format

<!-- source: spec/saori-ex/internal_time/internal_time.Format.md -->
**カテゴリ:** internal_time

**分類:** 規格

**対応:** SSP 2.9.13

### 書式

`Format`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

日時を`--tz=`のゾーンの日時として整形する。曜日・月名は英語で固定（言語・地域の設定によらない）。

- **Argument1**: 日時
- **Argument2**: 書式（省略時・空のときは`iso8601`）
- **オプション**: `--tz=`

書式は次の名前か、`%`を使った書式。知らない書式名・知らない`%`の文字は400（`invalid parameter`）。

- **iso8601 / rfc3339**: `2026-10-11T21:00:00+09:00`。オフセットが0なら末尾は`Z`。
- **http**: `Sun, 11 Oct 2026 12:00:00 GMT`。`--tz=`によらず常にGMT。
- **epoch / epochms**: エポック秒 / エポックミリ秒。
- **%書式**: `%Y`（西暦4桁） `%y`（西暦の下2桁） `%m`（月） `%d`（日） `%H`（時） `%M`（分） `%S`（秒） `%j`（年の何日目） `%u`（曜日 月=1～日=7） `%w`（曜日 日=0～土=6） `%a`（Sun） `%A`（Sunday） `%b`（Jan） `%B`（January） `%z`（+0900） `%:z`（+09:00） `%s`（エポック秒） `%%`（%）。<br />
  `%`以外の文字はそのまま出力する。

### 使用例

```
Argument0: Format
Argument1: 0
Argument2: %Y/%m/%d %H:%M (%a)
Argument3: --tz=+09:00

→ Result: 1970/01/01 09:00 (Thu)
```

### 関連項目

- 目次: spec/saori-ex/internal_time/index.md

---

## Add

<!-- source: spec/saori-ex/internal_time/internal_time.Add.md -->
**カテゴリ:** internal_time

**分類:** 規格

**対応:** SSP 2.9.13

### 書式

`Add`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

日時に量を足した日時を、エポック秒で返す。量は負でもよい。<br />
`second` / `minute` / `hour`は経過時間で足す。`day`以上は`--tz=`のゾーンの暦で足す（夏時間の切り替えをまたいでも同じ時刻になる）。<br />
月末は丸める（1月31日＋1か月＝2月28日または29日）。<br />
足した結果が夏時間の切り替えで存在しない時刻（時計が進んで飛ばされる時刻）になるときは、進んだ側の時刻になる。2度ある時刻になるときは、先の方になる（[夏時間の切り替えの前後](zone-tz.md#夏時間の切り替えの前後)）。

- **Argument1**: 日時
- **Argument2**: 量（整数）
- **Argument3**: 単位：`second` `minute` `hour` `day` `week` `month` `year`（複数形の`days`なども可）
- **オプション**: `--tz=`

### 使用例

原稿に記述例はありません。

### 関連項目

- [spec/saori-ex/internal_time/zone-tz.md](spec/saori-ex/internal_time/zone-tz.md)

- 目次: spec/saori-ex/internal_time/index.md

---

## Diff

<!-- source: spec/saori-ex/internal_time/internal_time.Diff.md -->
**カテゴリ:** internal_time

**分類:** 規格

**対応:** SSP 2.9.13

### 書式

`Diff`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

日時2－日時1を、単位で数えた整数で返す。端数は0の方向へ切り捨てる。<br />
`day`以上は`--tz=`のゾーンの暦で数える。たとえば日時2が日付だけ（その日の0時）なら、「あと何日」は`--tz=`のゾーンで日付が変わる時刻に1つ減る。`month` / `year`は暦の月で数え、[Add](internal_time.Add.md)で足して越えない最大の数を返す（1月31日からは、平年なら2月28日、うるう年なら2月29日の同じ時刻で1か月）。

- **Argument1**: 日時1
- **Argument2**: 日時2
- **Argument3**: 単位（[Add](internal_time.Add.md)と同じ）
- **オプション**: `--tz=`

### 使用例

```
Argument0: Diff
Argument1: 2026-12-20T10:00
Argument2: 2026-12-24
Argument3: day

→ Result: 3（3日と14時間なので3）
```

カレンダーの日付どうしの差（「今日から何日後か」）がほしいときは、日時1も日付だけにしてください（[Format](internal_time.Format.md)の`%Y-%m-%d`で今日の日付を作れる）。

### 関連項目

- [spec/saori-ex/internal_time/internal_time.Add.md](spec/saori-ex/internal_time/internal_time.Add.md)
- [spec/saori-ex/internal_time/internal_time.Format.md](spec/saori-ex/internal_time/internal_time.Format.md)

- 目次: spec/saori-ex/internal_time/index.md

---

## Normalize

<!-- source: spec/saori-ex/internal_text/internal_text.Normalize.md -->
**カテゴリ:** internal_text

**分類:** 規格

**対応:** SSP 2.9.13

### 書式

`Normalize`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

文字列をUnicodeの正規化形式にそろえる。半角カナと全角カナ、合成済みの文字と結合文字の並びなど、見た目が同じで符号が違う文字列を比べる前にそろえるのに使う。<br />
OSの機能（Windows Vista以降の`NormalizeString`。XPでは、IDNの追加パッケージの`normaliz.dll`があればそれを使う）を使う。使えないOSでは500（`internal error`）。結果はOSのUnicodeのバージョンで変わることがある。空文字列は空文字列を返す（204）。対になっていないサロゲートを含む文字列は400（`invalid encoding`）。

- **Argument1**: 形式：`NFC` / `NFD` / `NFKC` / `NFKD`（大文字小文字は区別しない。これ以外は400 `unsupported algorithm`）
- **Argument2**: 文字列

### 使用例

```
Argument0: Normalize
Argument1: NFKC
Argument2: ｶﾞｲﾄﾞ①

→ Result: ガイド1
```

### 関連項目

- 目次: spec/saori-ex/internal_text/index.md

---

## Sign

<!-- source: spec/saori-ex/internal_jwt/internal_jwt.Sign.md -->
**カテゴリ:** internal_jwt

**分類:** 規格

**対応:** SSP 2.9.14

### 書式

`Sign`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

ペイロードに署名して、JWTを作る。<br />
ペイロードはJSONのオブジェクトで、書かれた文字列のまま（UTF-8で）使う。JSONのオブジェクト1つでなければ400（`invalid parameter`）。<br />
ヘッダは`{"alg":"HS256","typ":"JWT"}`の形。`--header=`にJSONのオブジェクトを書くと、その項目（`kid`など）を足せる（`typ`を書けばそれが優先。`alg`を書くときはArgument1と同じ値でなければ400 `invalid parameter`）。

- **Argument1**: alg
- **Argument2**: 鍵（HS\*は共通鍵、ほかは秘密鍵）
- **Argument3**: ペイロード（JSON）
- **オプション**: `--header=`（JSON） / `--key-in=`（HS\*だけ）

### 使用例

```
Argument0: Sign
Argument1: HS256
Argument2: 0123456789abcdef0123456789abcdef
Argument3: {"sub":"sakura","exp":4102444800}

→ Result: eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiJzYWt1cmEiLCJleHAiOjQxMDI0NDQ4MDB9.eJKcQzLKm4FjTltXWvPqonVpfwhVaBgpvf9nZw0szuM
```

### 関連項目

- 目次: spec/saori-ex/internal_jwt/index.md

---

## Verify

<!-- source: spec/saori-ex/internal_jwt/internal_jwt.Verify.md -->
**カテゴリ:** internal_jwt

**分類:** 規格

**対応:** SSP 2.9.14

### 書式

`Verify`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

JWTの署名と有効期限を検証して、正しければペイロード（JSON）を返す。ペイロードに改行があれば空白に置き換えて返す（JSONとしての意味は変わらない）。<br />
**algは`--alg=`で必ず指定する**（無ければ400 `invalid parameter`）。トークンのヘッダの`alg`は信用せず、指定と一致しなければ失敗にする（algのすり替えや`none`による偽造を防ぐため）。<br />
`exp`（有効期限）と`nbf`（有効になる時刻）があれば確かめる。`iss`・`aud`・`iat`などほかの項目は見ないので、必要ならスクリプトで確かめること。

- **Argument1**: トークン
- **Argument2**: 鍵（HS\*は共通鍵、ほかは公開鍵）
- **オプション**: `--alg=`（必須） / `--leeway=`（秒。時計のずれの許容。既定は0。0～86400） / `--key-in=`（HS\*だけ） / `--time=`（現在時刻の代わりに使う日時。[internal_time](../internal_time/index.md)の日時の引数と同じ書き方。既定は現在時刻）

失敗は次のとおり。

- **500 authentication failed**: 署名が合わない。ヘッダの`alg`が`--alg=`と違う（大文字小文字も区別する）。ヘッダに`crit`がある。トークンの形が壊れている（3つに分かれない、base64urlとして読めない、ヘッダ・ペイロードがJSONのオブジェクトでない、UTF-8として正しくない）。`exp` / `nbf`が数値でない。
- **500 expired**: 現在時刻が`exp`＋leeway以降（`exp`の時刻ちょうどで失効）。
- **500 not yet valid**: 現在時刻＋leewayが`nbf`より前。
- **400 invalid key**: 鍵が読めない、種類が合わない、HS\*の鍵が短い。

### 使用例

```
Argument0: Verify
Argument1: eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiJzYWt1cmEiLCJleHAiOjQxMDI0NDQ4MDB9.eJKcQzLKm4FjTltXWvPqonVpfwhVaBgpvf9nZw0szuM
Argument2: 0123456789abcdef0123456789abcdef
Argument3: --alg=HS256

→ Result: {"sub":"sakura","exp":4102444800}
```

### 関連項目

- 目次: spec/saori-ex/internal_jwt/index.md

---

## MediaInfo

<!-- source: spec/saori-ex/internal_file/internal_file.MediaInfo.md -->
**カテゴリ:** internal_file

**分類:** 規格

**対応:** SSP 2.9.25

### 書式

`MediaInfo`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

音声・動画ファイルのタグ・長さ・大きさを、**ファイルをロードせずに**（再生の準備をせずに、ヘッダやタグだけを読んで）取得する。`\![sound]`で要素を作らなくても、パスだけで読める。`sound.*`の一覧に要素は増えず、`OnSound*`イベントも出ず、一時ファイルも作らない。\[SSP 2.9.27\] 画像の大きさは[ImageInfo](internal_file.ImageInfo.md)で読む。画像ファイルをMediaInfoに渡したときの扱いは保証しない（SSPは、\[SSP 2.9.25\]から変わらず、画像の`Result`・`width` / `height`も返す）。<br />
**環境によっては取得できない場合がある**。\[SSP 2.9.32\] MP3などのID3（v1 / v2.2 / v2.3 / v2.4）、FLAC・Ogg Vorbis・Opusのコメント、WAV・AVIのINFOのタグは、SSPが自分で読む。それ以外の形式（MP4・WMA・MKV / WebMなど）と、SSPが読めなかった項目は、OSのプロパティハンドラ（エクスプローラーのファイルの詳細に出るのと同じ仕組み）に頼って読むので、OSにその形式のハンドラが無い、あるいはハンドラが一部の項目を返さない形式では、その値は空になる（タグが無いファイルと区別はできない）。取れなかったことはエラーにならない。<br />
同期で呼ぶと、読み出しの間ゴーストが止まる点に注意。読み出しはファイルの置き場所（ネットワークドライブなど）によっては時間がかかるので、[`--async`](../async.md)の利用も検討する。

- **Argument1**: ファイルのパス。相対パスはゴーストのフォルダ（ghost/master）が基準。区切りは`/`も`\`も書ける。ゴーストなしの呼び出しで相対パスを渡すと400（`ghost required`）。ファイルが無い（フォルダを含む）ときは400（`file not found`）。URLは受け付けない。
- **Argument2以降**: 欲しい値のキー。1個以上必須（1個もなければ400 `invalid parameter`）で、11個まで（12個以上は400 `invalid parameter`）。キーは大文字小文字を区別しない。

キーは次のとおり。値はすべて文字列（数値は10進の整数）。タグの項目は、`sound.(要素名).meta.*`と同じ名前と意味。

- **title / artist / albumartist / album / genre / comment**: 文字列。
- **year**: 4桁の西暦。元の値が日付全体なら先頭の4桁。
- **track**: 曲番号の整数だけ。総数は含めない（`3/12`なら`3`）。
- **duration**: 音声・動画の長さ（ミリ秒）。画像は空。VBRのMP3などは推定値のことがある。
- **width / height**: 画素数（px）。動画は映像のサイズ。音声は空。アルバムアートなど、埋め込まれたジャケット画像だけの映像は動画と数えない。

応答の`Result`は種別で、`audio`（音声）/ `video`（動画）のどちらか。判別できなければ空。\[SSP 2.9.32\] OSが種別を返さないOgg・Opus・WebMなども、ファイルの中身から決まる（Matroska / WebMは映像のトラックがあれば`video`、無ければ`audio`）。種別は目安なので、`Result`が空でも`Value`は埋まることがある。`Result`で分岐せず、`Value`が空かどうかで判断すること。今後、種別が増えることがある。<br />
`Value0`以降は、`Argument2`以降に並べたキーと同じ順に対応する。取れなかった値・知らないキーは**空文字**（エラーにはならない。実装独自のキーは返さない）。読めない・未対応の形式でも、400にはならず、`Result`も`Value`もすべて空の200で返る。

- 値の中の改行は、バイト値`0x01`に置き換える（CRLFも`0x01`1つ。LFだけ・CRだけもそれぞれ`0x01`1つ）。NULは除く。
- 複数の値を持つタグ（複数のアーティストなど）は、` ;  `（セミコロンと半角空白）でつないだ1つの文字列にする。
- 応答の文字コードは要求の`Charset`に従う。
- \[SSP 2.9.32\] SSPが自分で読むタグのうち、文字コードの指定が無いもの（ID3v1、ID3v2のISO-8859-1、WAV・AVIのINFO）は、SSPが UTF-8 → Shift_JIS → OSの標準の文字コード の順に推定する。推定なので、特に日本語以外のOSでは、西欧語と日本語の取り違えが起きうる。SSPが自分で読まない形式のタグの文字コードの推定はOSまかせで、文字化けすることがある。
- どの形式のどの項目が取れるかはOSの環境で異なる。SSPで確かめた範囲では、Windows 11の標準の環境で、MKV / WebMのほとんどのタグと映像サイズなどは取れなかった（\[SSP 2.9.32\]から、WAVのタグとMP3のコメントはSSPが自分で読むので取れる）。

### 使用例

```
Argument0: MediaInfo
Argument1: sound/bgm01.mp3
Argument2: title
Argument3: artist
Argument4: duration
Argument5: --async=OnMediaInfo

→ 204（結果はOnMediaInfoイベントで届く）
　Reference0: OnMediaInfo
　Reference1: audio
　Reference2: internal_file
　Reference3: MediaInfo
　Reference4: タイトル
　Reference5: アーティスト
　Reference6: 215000
```

### 関連項目

- [spec/saori-ex/internal_file/internal_file.ImageInfo.md](spec/saori-ex/internal_file/internal_file.ImageInfo.md)
- [spec/saori-ex/async.md](spec/saori-ex/async.md)

- 目次: spec/saori-ex/internal_file/index.md

---

## ImageInfo

<!-- source: spec/saori-ex/internal_file/internal_file.ImageInfo.md -->
**カテゴリ:** internal_file

**分類:** 規格

**対応:** SSP 2.9.27

### 書式

`ImageInfo`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

画像ファイルの大きさを、**ファイルをロードせずに**（ヘッダだけを読んで）取得する。サーフェスなどを作らなくても、パスだけで読める。<br />
**環境によっては取得できない場合がある**。SSPはまずOSのプロパティハンドラ（エクスプローラーのファイルの詳細に出るのと同じ仕組み）で読み、取れなければ、SSP自身がファイルのヘッダだけを読んで取る（画像を展開しない）。ヘッダから取れるのは、PNG（APNG）/ JPEG / GIF / BMP / TIFF / WebP / ICO・CUR（最大のエントリ）/ PSD / XCF / PSP（バージョン4.0以降）/ QOI / PCX / TGA / PBM・PGM・PPM・PAM・PFM / XBM / XPM / MAG / PI。ORA / KRA / CLIP（中身を展開しないと分からない形式）は、OSのハンドラがなければ空になる。取れなかったことはエラーにならない。<br />
ヘッダから読むときの寸法は、TIFFは最初のページ、GIFは論理スクリーン、ICO・CURは最大のエントリ。EXIFの向き（回転）は反映しない。<br />
同期で呼ぶと、読み出しの間ゴーストが止まる点に注意。読み出しはファイルの置き場所（ネットワークドライブなど）によっては時間がかかるので、[`--async`](../async.md)の利用も検討する。

音声・動画のタグや長さは[MediaInfo](internal_file.MediaInfo.md)で読む。

- **Argument1**: ファイルのパス。相対パスはゴーストのフォルダ（ghost/master）が基準。区切りは`/`も`\`も書ける。ゴーストなしの呼び出しで相対パスを渡すと400（`ghost required`）。ファイルが無い（フォルダを含む）ときは400（`file not found`）。URLは受け付けない。
- **Argument2以降**: 欲しい値のキー。1個以上必須（1個もなければ400 `invalid parameter`）で、11個まで（12個以上は400 `invalid parameter`）。キーは大文字小文字を区別しない。

キーは次のとおり。値は10進の整数の文字列。

- **width / height**: 画像の画素数（px）。

応答の`Result`は`image`（画像と判別できたとき）か空。画像と判別できなければ（音声・動画のファイルを含む）、`Value`はすべて空になる。<br />
`Value0`以降は`Argument2`以降に並べたキーと同じ順に対応する。取れなかった値・知らないキーは**空文字**（エラーにはならない。実装独自のキーは返さない）。読めない・未対応の形式でも、400にはならず、`Result`も`Value`もすべて空の200で返る。<br />
応答の文字コードは要求の`Charset`に従う。

### 使用例

```
Argument0: ImageInfo
Argument1: image/bg01.png
Argument2: width
Argument3: height

→ 200
　Result: image
　Value0: 640
　Value1: 480
```

### 関連項目

- [spec/saori-ex/async.md](spec/saori-ex/async.md)
- [spec/saori-ex/internal_file/internal_file.MediaInfo.md](spec/saori-ex/internal_file/internal_file.MediaInfo.md)

- 目次: spec/saori-ex/internal_file/index.md

---

## IsMediaLoadable

<!-- source: spec/saori-ex/internal_file/internal_file.IsMediaLoadable.md -->
**カテゴリ:** internal_file

**分類:** 規格

**対応:** SSP 2.9.27

### 書式

`IsMediaLoadable`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

音声・動画ファイルを、SSPが扱えるかを調べる。ファイルをロードせずに、拡張子から判定する。<br />
判定は、音声・動画ファイルをSSPにドラッグ＆ドロップしたときに内蔵のメディアプレーヤで開けるかの判定と同じ部品（OSのDirectShow / Media Foundationが再生し得る拡張子の集合）を使う。ファイルの中身は調べないので、`read`でも実際に再生できるとは限らない。<br />
**画像は、どの形式でも`none`**。SSPの内蔵ローダで読める画像（拡張子だけでなく、ファイルの先頭のヘッダで画像と分かる場合を含む）と、OSのWIC（HEICなど）が読める拡張子の画像は、OSのDirectShowの拡張子の表に載っていても、ここでは`none`になる。つまり、[IsImageLoadable](internal_file.IsImageLoadable.md)が`embed` / `write`を返す画像と、拡張子で`read`になる画像は、この関数では`none`。画像が読めるかは`IsImageLoadable`で調べる。

- **Argument1**: ファイルのパス。相対パスはゴーストのフォルダ（ghost/master）が基準。区切りは`/`も`\`も書ける。ゴーストなしの呼び出しで相対パスを渡すと400（`ghost required`）。ファイルが無い（フォルダを含む）ときは400（`file not found`）。URLは受け付けない。

応答の`Result`は取り扱いのレベルで、次のどれか。

- **none**: 読めない。音声・動画ではない（画像は必ずここ）、または未対応の形式。
- **read**: 読み取りのみ。再生できる見込みのある形式。
- **embed**: ゴーストに組み込んで処理できる。**現状は返らない。**
- **write**: 書き込みも可能。**現状は返らない。**

[IsImageLoadable](internal_file.IsImageLoadable.md)と同じ4段階の語を使う。後のレベルは前のレベルを含む。`embed`・`write`は今後、返すようになることがあるので、`read`と等しいかではなく、`none`でないかで判断するのが無難。

### 使用例

```
Argument0: IsMediaLoadable
Argument1: sound/bgm01.mp3

→ 200
　Result: read
```

### 関連項目

- [spec/saori-ex/internal_file/internal_file.IsImageLoadable.md](spec/saori-ex/internal_file/internal_file.IsImageLoadable.md)

- 目次: spec/saori-ex/internal_file/index.md

---

## IsImageLoadable

<!-- source: spec/saori-ex/internal_file/internal_file.IsImageLoadable.md -->
**カテゴリ:** internal_file

**分類:** 規格

**対応:** SSP 2.9.27

### 書式

`IsImageLoadable`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

画像ファイルを、SSPがどこまで取り扱えるかを調べる。ファイルをロードせずに、ヘッダと拡張子から判定する。サーフェスやバルーンの画像として使えるか、保存できるかを、ゴーストが事前に確かめるための関数。<br />
判定は、画像ファイルをSSPにドラッグ＆ドロップしたときに内蔵のピクチャビューアで開けるかの判定と同じ部品を使う。

- **Argument1**: ファイルのパス。相対パスはゴーストのフォルダ（ghost/master）が基準。区切りは`/`も`\`も書ける。ゴーストなしの呼び出しで相対パスを渡すと400（`ghost required`）。ファイルが無い（フォルダを含む）ときは400（`file not found`）。URLは受け付けない。

応答の`Result`は取り扱いのレベルで、次のどれか。

- **none**: 読めない。画像ではない、または未対応の形式。
- **read**: 読み取りのみ。ゴーストやバルーンの素材として組み込んで処理するところまでは保証できないが、読み取りはできる形式。SSPでは、内蔵ローダでは読めないがOSの画像コーデック（WIC）が読める形式がこれにあたる。ビューアなどで表示できるが、先頭の1コマだけで、サーフェスなどとしての保証はない。
- **embed**: ゴーストやバルーンに組み込んで処理できる。サーフェスやバルーンの画像として使える形式。SSPでは、内蔵ローダで読める形式がこれにあたる。
- **write**: 書き込みも可能。embedに加えて、SSPがその形式で画像を保存できる形式（PNG / BMP / JPEG / WebP）。アニメーションPNGと暗号化PNGは含まない。

後のレベルは前のレベルを含む（`write`ならば`embed`でもある）。判定は実際のローダと同じく先頭のヘッダを優先し、ヘッダで分からなければ拡張子を見る。EXE / DLL（アイコンの取り出し用）は画像と数えない。<br />
どのレベルになるかはSSPの版やOSの環境で変わりうる。今後、レベルが増えることがある。

### 使用例

```
Argument0: IsImageLoadable
Argument1: image/bg01.png

→ 200
　Result: write
```

### 関連項目

- 目次: spec/saori-ex/internal_file/index.md

---

## CompressArchive

<!-- source: spec/saori-ex/internal_file/internal_file.CompressArchive.md -->
**カテゴリ:** internal_file

**分類:** 規格

**対応:** SSP 2.9.25

### 書式

`CompressArchive`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

フォルダをZIPファイル（または7zファイル）に圧縮する。[SSTPのEXECUTE](../../sstp/method_execute.md)の`CompressArchive`と同じ処理を、SAORI over DirectSSTPから呼べるようにしたもの。<br />
書庫の形式は圧縮先の拡張子で決まる。`.7z`なら7z（LZMAで固めて圧縮する）、それ以外はすべてZIPである（`.lzh`や`.cab`を指定しても、中身はZIPになる）。<br />
書庫の処理は数秒かかることがあるので、[`--async`](../async.md)を強く推奨する。同期で呼ぶと、処理の間ゴーストが止まる。

- **Argument1**: 圧縮先の書庫のパス。相対パスはゴーストのフォルダ（ghost/master）が基準。区切りは`/`も`\`も書ける。ゴーストなしの呼び出しで相対パスを渡すと400（`ghost required`）。
- **Argument2**: 圧縮するフォルダ（中のファイルを再帰的に含める。ただし、隠しファイルと隠しフォルダ（中身も）は含めない）のパス。書き方はArgument1と同じ。無ければ400（`file not found`）。このパスはSSP管理下のフォルダに限られず、管理下の外のフォルダも圧縮できる（制限されるのは圧縮先だけ）。\[SSP 2.9.33\] フォルダでないもの（ファイルのパスなど）を渡すと400（`invalid parameter`）。それ以前は、ファイルのパスを渡すと500（`file not found`）で失敗した。

オプションは次のとおり（同じ名前を2回書くと後のものが有効）。

- --password=パスワード……指定したパスワードで暗号化する（ZIPならAES暗号化ZIP）。
- --option=オプション……次の値をカンマ区切りで**1つにまとめて**指定する（`--option=overwrite,lzma`のように。`--option=`を2つに分けて書くと後のものだけが有効になる）。<br />
  overwrite……圧縮先の書庫が既にあれば置き換える。<br />
  append……圧縮先の書庫が既にあれば追加する。<br />
  lzma……LZMAで圧縮する（ZIPのとき。7zは常にLZMAなので、指定しても変わらない）。<br />
  headerencrypt……ヘッダ（ファイル名の一覧）も暗号化する（`--password=`が必要）。**7zだけで働き、ZIPでは何も起きない**（ZIPではファイル名が暗号化されずに残る）。<br />
  圧縮先の書庫が既にあって、`overwrite`も`append`も指定していないときは400（`file exists`）。

成功すると200で、`Result`に圧縮したファイル数、`Value0`に圧縮後のバイト数、`Value1`に圧縮前（展開後）のバイト数が入る（10進の整数）。SSTPのEXECUTEの[OnCompressArchiveComplete](../../../list/shiori-event/other/OnCompressArchiveComplete.md)の`Reference1`～`Reference3`と同じ値で、[`--async`](../async.md)では`Reference1`（`Result`）と`Reference4`・`Reference5`（`Value0`・`Value1`）に入る。<br />
ZIPの`Value0`は書庫に増えたバイト数（ヘッダと中央ディレクトリを含む。`append`のときは追加分だけ）で、圧縮したデータだけのサイズより少し大きい。<br />
\[SSP 2.9.26\] ZIPでも、ファイル数とバイト数が正しく入る（\[SSP 2.9.25\]では、ZIPへの圧縮では0になる）。

失敗は次のとおり。400は`file not found`（圧縮元が無い）/ `invalid parameter`（引数が足りない、パスが空、オプションが不正、\[SSP 2.9.33\] 圧縮元がフォルダでない）/ `ghost required` / `file exists` / `path not allowed`（圧縮先がSSP管理下のフォルダの外）。500は`open failed`など、圧縮に失敗した理由。

セキュリティ上の観点から、圧縮先は、SSP管理下のフォルダ（ghostフォルダ、balloonフォルダなど「フォルダ」設定で指定した場所）以下に制限される。パスは`..`などを解決した結果で調べる。また、この制限は適宜強化される可能性があるため、ゴースト自身のデータが置かれているフォルダ以下に限定するのが無難。

### 使用例

```
Argument0: CompressArchive
Argument1: save/backup.zip
Argument2: save/data
Argument3: --option=overwrite
Argument4: --async=OnBackupDone

→ 204（結果はOnBackupDoneイベントで届く）
```

### 関連項目

- [spec/sstp/method_execute.md](spec/sstp/method_execute.md)
- [spec/saori-ex/async.md](spec/saori-ex/async.md)
- [list/shiori-event/other/OnCompressArchiveComplete.md](list/shiori-event/other/OnCompressArchiveComplete.md)

- 目次: spec/saori-ex/internal_file/index.md

---

## ExtractArchive

<!-- source: spec/saori-ex/internal_file/internal_file.ExtractArchive.md -->
**カテゴリ:** internal_file

**分類:** 規格

**対応:** SSP 2.9.25

### 書式

`ExtractArchive`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

書庫（ZIPのほか、7zやtarなども。下の「対応する形式」を参照）を展開する。[SSTPのEXECUTE](../../sstp/method_execute.md)の`ExtractArchive`と同じ処理を、SAORI over DirectSSTPから呼べるようにしたもの。<br />
書庫の処理は数秒かかることがあるので、[`--async`](../async.md)を強く推奨する。同期で呼ぶと、処理の間ゴーストが止まる。

- **Argument1**: 展開する書庫のパス。相対パスはゴーストのフォルダ（ghost/master）が基準。区切りは`/`も`\`も書ける。ゴーストなしの呼び出しで相対パスを渡すと400（`ghost required`）。ファイルが無い（フォルダを含む）ときは400（`file not found`）。
- **Argument2**: 展開先のフォルダのパス。書き方はArgument1と同じ。フォルダが無ければ作る（作れなければ500 `create directory failed`）。

オプションは次のとおり。

- --password=パスワード \[SSP 2.9.26\]……指定したパスワードでパスワード付きのZIPを展開する。パスワードが要るのに指定が無い、または違うときは、パスワードの入力ダイアログは出さず、500（`password mismatch`）で失敗する（\[SSP 2.9.25\]では、指定できず、パスワードの入力ダイアログが出てゴーストが止まる）。
- [`--async`](../async.md)

成功すると200で、`Result`に展開したファイル数、`Value0`に圧縮後のバイト数、`Value1`に展開後のバイト数が入る（10進の整数）。SSTPのEXECUTEの[OnExtractArchiveComplete](../../../list/shiori-event/other/OnExtractArchiveComplete.md)の`Reference1`～`Reference3`と同じ値で、[`--async`](../async.md)では`Reference1`（`Result`）と`Reference4`・`Reference5`（`Value0`・`Value1`）に入る。<br />
7zなど、エントリごとの圧縮後のサイズを持たない書庫では、`Value0`が0になることがある。<br />
\[SSP 2.9.26\] ZIPでも、複数のファイルを含む書庫の合計が正しく入る（\[SSP 2.9.25\]では、バイト数が最後の1ファイル分になる）。

失敗は次のとおり。400は`file not found`（展開する書庫が無い）/ `invalid parameter`（引数が足りない、パスが空）/ `ghost required` / `path not allowed`（展開先がSSP管理下のフォルダの外）。500は`create directory failed`か、展開に失敗した理由（`open failed`、`crc`、`password mismatch`など）。

セキュリティ上の観点から、展開先は、SSP管理下のフォルダ（ghostフォルダ、balloonフォルダなど「フォルダ」設定で指定した場所）以下に制限される。パスは`..`などを解決した結果で調べる。また、この制限は適宜強化される可能性があるため、ゴースト自身のデータが置かれているフォルダ以下に限定するのが無難。

## 対応する形式

書庫の形式は、ファイル名の拡張子で判別する（自己解凍の`exe`は、中身を調べて中のZIPや7zを展開する）。判別できない形式は、500で失敗する。

- **ZIP**: `.zip` `.zipx` `.nar`
- **LZH**: `.lzh` `.lha`
- **CAB**: `.cab`
- **7z**: `.7z`
- **tar系**: `.tar` `.tar.gz`（`.tgz`） `.tar.xz`（`.txz`） `.tar.bz2`（`.tbz2` `.tbz`） `.tar.lzma`（`.tlz`） `.tar.zst`（`.tzst`） `.tar.br`（`.tbr`） `.tar.Z`（`.taz`） `.cpio` `.deb` `.udeb` `.rpm`
- **単体圧縮**: `.gz` `.bz2` `.xz` `.lzma` `.zst` `.zstd` `.br` `.Z`（1つのファイルを含む書庫として展開する）
- **ディスクイメージ**: `.iso` `.img`
- **メール**: `.eml`
- **自己解凍**: `.exe`

`--password=`が意味を持つのはZIPと7zだけで、ほかの形式では無視される。

### 使用例

```
Argument0: ExtractArchive
Argument1: save/backup.zip
Argument2: save/restore
Argument3: --async=OnRestoreDone

→ 204（結果はOnRestoreDoneイベントで届く）
　Reference0: OnRestoreDone
　Reference1: 12（展開したファイル数）
　Reference2: internal_file
　Reference3: ExtractArchive
　Reference4: 圧縮後のバイト数
　Reference5: 展開後のバイト数
```

### 関連項目

- [spec/sstp/method_execute.md](spec/sstp/method_execute.md)
- [spec/saori-ex/async.md](spec/saori-ex/async.md)
- [list/shiori-event/other/OnExtractArchiveComplete.md](list/shiori-event/other/OnExtractArchiveComplete.md)

- 目次: spec/saori-ex/internal_file/index.md

---

## MediaInfoを実装するベースウェア向けの注記

<!-- source: spec/saori-ex/internal_file/internal_file_impl.md -->
**分類:** 規格

### 書式

`MediaInfoを実装するベースウェア向けの注記`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

MediaInfoは他のOSのベースウェアでも既存の部品（ffprobe / libavformat、TagLib、OS標準のメディアAPIなど）で無理なく実装できる範囲に絞ってある。

- **必ず守ること（MUST）**：上のキーの名前・単位・形、取れなかった値は空文字にすること、値の整形（改行の`0x01`、NULの除去）、相対パスの基準（ghost/master）、応答の形（`Result` + `Value0..`）、仕様にないキーは空にして独自のキーを返さないこと、パスの区切りに`/`を受け付けること。
- **望ましいこと（SHOULD）**：パスの区切りに`\`も受け付けること（ゴーストの作者は`\`で書くが、他のOSでは`\`が普通のファイル名の文字になりうる）。複数の値のタグを` ;  `でつなぐこと。
- **実装によって違ってよいこと**：対応する形式（ICO、HEICなどの追加の形式は、取れれば取れたでよく、取れなくても不具合ではない）、元のタグの文字コードの推定、VBRの長さの精度、`Result`の判定方法、どの形式のどの項目が取れるか。形式ごとのタグの対応（ID3v2の`TIT2`が`title`になる、など）は仕様では決めない。
- **適合の確かめ方**：値が出たら正しいこと。出ないこと（空）は合格。`duration`は誤差を許す（目安は±100ミリ秒か1%）。

ffprobe / libavformatで実装するときの目安：

- `duration`は`format.duration`。`width` / `height`は、動画は映像ストリームの値。
- OggやOpusのタグは`format.tags`ではなく`streams[].tags`にある。
- MP3やM4Aの埋め込みジャケット画像は、`attached_pic`つきの映像ストリームとして報告される。これを映像と数えないと、音声が`video`になってしまう。
- `track`（`3/12`の形）と`date`（`2024-05-06`の形）は、仕様の`track`（曲番号だけ）と`year`（先頭の4桁）の形に整える必要がある。

## ImageInfo / IsMediaLoadable / IsImageLoadable を実装するとき

- **ImageInfo**は、MediaInfoと同じ規則（キー・単位・取れなかった値は空文字・パスの扱い）を守る。画像自体の画素数が取れたときだけ`Result`を`image`にし、音声・動画のファイルでは`Value`をすべて空にする。
- **IsMediaLoadable / IsImageLoadable**の4段階（`none` / `read` / `embed` / `write`）は、そのベースウェア自身の能力を答えるもの。`embed`は「ゴーストやバルーンに組み込んで処理できること」（サーフェス・バルーンの画像、`\![sound]`の音声などの素材として自分が読み込めること）、`write`は「自分がその形式で書き出せること」。`read`は「読めるが、組み込んで処理するところまでは保証できない」形式のための段で、SSPでは内蔵ローダを持たず、OSのコーデックに任せている形式がこれにあたる。自前のローダで素材を読む実装では、読める形式のほとんどが`embed`になるので、`read`にあたる形式がなければ`read`は返さなくてよい。後のレベルは前のレベルを含む。
- 判定の根拠（ヘッダか拡張子か）は決めない。ファイルが無い、フォルダのときは400（`file not found`）で、それ以外はエラーにせず、読めないときは`none`を返す。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: spec/saori-ex/internal_file/index.md

---

## 互換モジュール

<!-- source: spec/saori-ex/compat.md -->
**分類:** 規格

### 書式

`互換モジュール`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

SSPはよく使われていた次のSAORI DLLの互換の機能を内蔵しています。ゴーストがこれらのDLLをloadすると、SSPはDLLを読まずに内蔵の機能に差し替えます（ファイル名で判定します）。<br />
\[SSP 2.9.13\] これらはDirect SSTPからも、DLL名から`.dll`を除いた名前（`Module: string`など）で呼べます。引数と戻り値は原作のSAORIのままです。

`houchi` `clipcopy` `textcopy` `saori_ip` `saori_cpuid` `mciaudio` `cpuusage` `httpc` `string` `hanayu` `osuwari`（`osuwari`は \[SSP 2.9.33\]）

\[SSP 2.9.40\] 互換モジュールの名前は、[internal_system](internal_system/index.md)の[ListModulesCompat](internal_system/internal_system.ListModulesCompat.md)で、命令名は[ListFunctions](internal_system/internal_system.ListFunctions.md)で、Direct SSTPから調べられます。

\[SSP 2.9.40\] `dsaudio`は、これらと違ってDLLのloadを内蔵の機能に差し替えません。Direct SSTPから`Module: dsaudio`で呼ぶときだけ使えます（ゴーストが`dsaudio.dll`を持っていれば、本物のDLLが読まれます）。

- Direct SSTPには`load` / `unload`が無いので、ゴーストごとに状態を持つもの（`mciaudio` / `httpc` / `string` / `hanayu` / `dsaudio`）は、そのゴーストの最初の呼び出しで用意し、ゴーストの終了（SHIORIの再読み込みを含む）で捨てます。DLLとしてloadしたものとは状態を共有しません。
- ゴーストなしの呼び出しでは、ゴーストに依存する処理（`httpc`の取得・保存と`bg`、`hanayu`の`show`、`mciaudio`の`load` / `play` / `loop` / `stop`、`dsaudio`の`load` / `play`）は400（`ghost required`）になります。
- `houchi`はloadしたときに働くものなので、Direct SSTPから呼んでも何も起きません。
- Direct SSTPの要求はSSPの主スレッドで処理されるので、`httpc`の取得は`bg`を付けて行ってください（付けないと、取得の間SSPの画面が止まります）。

## osuwari \[SSP 2.9.33\]

ukiya氏の`Osuwari.dll`の互換です。ゴーストのウインドウを、前面のウインドウ・指定したウインドウ・画面の矩形に追尾させます（[`\![set,alignmenttodesktop,osuwari,…]`](../../list/sakura-script/surface/bang-set-alignmenttodesktop.note.md)と同じ処理で、オプションの意味もそちらに書いてあります）。引数は原作と同じ位置引数です。

- `START`: `Argument1`から順に、制御対象のHWND / 追尾対象（`ACTIVE` `FIX` `@タイトル` `#ハンドル`） / 原点（`TL` `TR` `BL` `BR`） / xのずれ / yのずれ / 更新間隔（ミリ秒。0は100） / (省略可)オプション（`XMOVE` `YMOVE` `NOCLIP` `BACK`をスペース区切り。`BACK`は対象のウインドウのすぐ奥に座ります。原作にはありません） / (省略可)座れないときの指定（`DESKTOP` `WORKAREA`と、`CENTER` `LEFT` `RIGHT` `TOP` `BOTTOM`をスペース区切り） / (省略可)見切れマージン（`左_上_右_下`）。
  - 7つめの引数以降を省略すると、前回の`START`の値を引き継ぎます。原作と同じ動作です。`\![set,alignmenttodesktop,osuwari,…]`のほうは、省略したオプションを毎回既定値にします（引き継ぎません）。
  - 制御対象のHWNDは、`OnHWND`イベント（`hwnd`）で通知される、**そのゴーストのキャラクターのウインドウ**だけを指定できます。他のウインドウは動かしません（見つからなければ500）。
- `STOP`: SAORIが設定したお座りを止め、アラインをゴースト・シェルの既定（`descript.txt`）へ戻します。`descript.txt`の既定がosuwariなら、osuwariに座り直します。`\![set,alignmenttodesktop,osuwari,…]`で設定したものは止めません。SAORIのアンロード（SHIORIの再読み込みを含む）でも止まります。
- 成功は204、引数が足りない・解釈できないときは400、制御対象のHWNDが見つからないときは500（`source window is not exist`）です。
- 原作との違いは次のとおりです。
  - ウインドウの矩形は、見た目の枠で測ります。
  - 基準とする画面は、対象のウインドウがあるモニタです（見切れは全モニタを合わせた領域で判定します）。
  - `DESKTOP`を指定したときに`side`が常に`TOP`になる原作の不具合はありません。
  - 最小化・非表示のウインドウには座りません。
  - シェルの`descript.txt`に`seriko.alignmenttodesktop,free`を書く必要はありません。
- 名前を変えたDLL（`osuwari0.dll`など）は互換の対象になりません。本物のDLLが読まれます。

## dsaudio \[SSP 2.9.40\]

miyama氏の`dsaudio.dll`（1.5.1）の互換です。ゴーストの`\![sound]`と同じ再生の仕組みで音を鳴らします。引数は原作と同じ位置引数で、`Argument0`にコマンド名、`Argument1`に値を渡します。

- `hwnd`: 受け付けるだけです。イベントは、そのゴーストへ届きます。
- `load`: `Argument1`のファイルを読み込みます。`Result`は、ファイルがあれば`S_OK`、無ければ`E_FAIL`です（再生できるかどうかまでは確かめません）。`Value0`に曲名、`Value1`にアーティスト名、`Value2`にアルバム名が返ります（ID3・ASF・Vorbis commentなどのタグから読みます。タグが無い項目は空です）。相対パスの基準は、Direct SSTPではゴーストの`master`フォルダです（原作はDLLのある場所です）。鳴っている曲は止まりません。
- `play`: `load`した曲を鳴らします。演奏中の曲への`play`は何もしません。一時停止中の曲への`play`は、一時停止した位置から再開します。`load`していなければ204です。
- `pause`: 読み込んだ曲を、フェードアウトしてから一時停止します。
- `stop`: 読み込んだ曲を、フェードアウトしてから止めて、先頭に戻します。止めたときは`OnDSAPlayFinish`は起きません。
- `loop`: `Argument1`に`enable` / `disable`を指定します（既定は`disable`）。有効にすると、曲の終わりに先頭へ戻って続けます。
- `volume`: `Argument1`に0～10000（既定は10000）を指定します。`Argument1`を省略すると、今の値を`Result`で返します。原作と同じ曲線で音量が決まります（5000でおよそ-29dB）。
- `mvolume`: 原作はWindowsのマスター音量を操作しますが、SSPはOSの設定に触れないので、値を覚えて返すだけです（音量は変わりません）。
- `seek`: `Argument1`に0（先頭）～10000（末尾）を指定して、今の曲の再生位置を動かします。
- `xfade`: 曲を切り替えるときのクロスフェードの速さを、`Argument1`に`slow` / `normal` / `fast`で指定します。指定しないときの速さは、`fast`より少し速い設定です（原作のreadmeは「既定は`normal`」と書いていますが、原作の実際の既定も、下の表の「既定」の行のとおりです）。
- `sing` / `singoffset` / `singghost` / `singghost_all` / `ghostlist`: 歌詞に関するコマンドです。実装していません。204を返します。

### クロスフェード（`xfade`）

クロスフェードは**ループのためのものではありません**。`play`を発行したとき、別の曲が演奏中であれば、鳴っていた曲を消しながら新しい曲を上げます。

| 場面 | 新しい曲 | 鳴っていた曲 |
|---|---|---|
| `play`（別の曲が演奏中） | `xfade`の速さで上げる | `xfade`の速さで下げて、消えたら止める（先頭に戻す） |
| `play`（鳴っている曲が無い。一時停止からの再開も同じ） | 約0.1秒で上げる | - |
| `pause` / `stop` | - | 約0.7秒以内で下げて、消えたら一時停止 / 停止 |
| ループで先頭に戻るとき | 約0.1秒で上げる（クロスフェードはしない） | - |

新しい曲は、音量の半分の位置から上げ始めます。`xfade`で変わる時間は次のとおりです。

| 設定 | 鳴っていた曲が消えるまで | 新しい曲が上がりきるまで |
|---|---|---|
| `slow` | 約13秒 | 約7秒 |
| `normal` | 約5秒 | 約2.5秒 |
| `fast` | 約3秒 | 約1.4秒 |
| 既定 | 約2秒 | 約1秒 |

- 時間は、音量が最大のときの目安です。小さい音量から下げ始めたときは、そのぶん短くなります。
- `xfade`の指定は、次の`play`から効きます。
- `load`は鳴っている曲を止めません。曲の切り替えは`play`で起きます。

### イベント

SAORIを呼んだゴーストに、次のイベントが届きます。

- `OnDSAPlayFinish`: 曲が最後まで演奏された（`loop`が無効のとき）。`stop`で止めたときは起きません。<br />Reference0: `load`で指定したファイル名（指定のまま。相対パスは相対のままです）
- `OnDSAPlayLoop`: ループで曲の先頭に戻った。<br />Reference0: `load`で指定したファイル名

### 原作との違い

- 相対パスの基準が、DLLのある場所ではなく、Direct SSTPではゴーストの`master`フォルダになります。
- 未知のコマンドは、原作が200を返しますが、SSPは400を返します。
- 歌詞に関するコマンドは実装していません。`mvolume`は値を覚えるだけです。
- 曲の識別がファイルのパスなので、鳴っている曲と同じファイルを`load`してから`play`しても、演奏中なら何もしません。

### 使用例

原稿に記述例はありません。

### 関連項目

- [spec/saori-ex/internal_system/internal_system.ListModulesCompat.md](spec/saori-ex/internal_system/internal_system.ListModulesCompat.md)
- [spec/saori-ex/internal_system/internal_system.ListFunctions.md](spec/saori-ex/internal_system/internal_system.ListFunctions.md)
- [list/sakura-script/surface/bang-set-alignmenttodesktop.note.md](list/sakura-script/surface/bang-set-alignmenttodesktop.note.md)

- 目次: spec/saori-ex/index.md

---

## ListModules

<!-- source: spec/saori-ex/internal_system/internal_system.ListModules.md -->
**カテゴリ:** internal_system

**分類:** 規格

**対応:** SSP 2.9.14

### 書式

`ListModules`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

内蔵モジュールの名前の一覧を返す（`internal_system`自身も含む）。<br />
返るのは名前が`internal_`で始まるモジュールだけである。[互換モジュール](../compat.md)は出ない。その名前は[ListModulesCompat](internal_system.ListModulesCompat.md)で調べる。

- **引数**: なし

### 使用例

```
Argument0: ListModules

→ Result: internal_crypto,internal_random,internal_time,internal_data,internal_text,internal_jwt,internal_system,internal_file
→ Value0: internal_crypto
→ Value1: internal_random
…
```

### 関連項目

- [spec/saori-ex/compat.md](spec/saori-ex/compat.md)
- [spec/saori-ex/internal_system/internal_system.ListModulesCompat.md](spec/saori-ex/internal_system/internal_system.ListModulesCompat.md)

- 目次: spec/saori-ex/internal_system/index.md

---

## ListModulesCompat

<!-- source: spec/saori-ex/internal_system/internal_system.ListModulesCompat.md -->
**カテゴリ:** internal_system

**分類:** 規格

**対応:** SSP 2.9.40

### 書式

`ListModulesCompat`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

[互換モジュール](../compat.md)の名前の一覧を返す。名前は、DLL名から`.dll`を除いたもの（`string`など）で、Direct SSTPの`Module`にそのまま渡せる。<br />
[ListModules](internal_system.ListModules.md)が返すのは名前が`internal_`で始まるモジュールだけなので、互換モジュールの名前は、この関数で調べる。2つの一覧に同じ名前は出ない。<br />
ゴーストが`dsaudio`のようにDLLのloadを差し替えない互換モジュールも含む。

- **引数**: なし

互換モジュールの関数（命令）の名前は、[ListFunctions](internal_system.ListFunctions.md)で調べられる。[Describe](internal_system.Describe.md)は、互換モジュールには使えない。

### 使用例

```
Argument0: ListModulesCompat

→ Result: houchi,clipcopy,textcopy,saori_ip,saori_cpuid,mciaudio,mciaudior,dsaudio,cpuusage,httpc,string,hanayu,osuwari
→ Value0: houchi
→ Value1: clipcopy
…
```

### 関連項目

- [spec/saori-ex/compat.md](spec/saori-ex/compat.md)
- [spec/saori-ex/internal_system/internal_system.ListModules.md](spec/saori-ex/internal_system/internal_system.ListModules.md)
- [spec/saori-ex/internal_system/internal_system.ListFunctions.md](spec/saori-ex/internal_system/internal_system.ListFunctions.md)
- [spec/saori-ex/internal_system/internal_system.Describe.md](spec/saori-ex/internal_system/internal_system.Describe.md)

- 目次: spec/saori-ex/internal_system/index.md

---

## ListFunctions

<!-- source: spec/saori-ex/internal_system/internal_system.ListFunctions.md -->
**カテゴリ:** internal_system

**分類:** 規格

**対応:** SSP 2.9.14

### 書式

`ListFunctions`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

指定したモジュールの関数名の一覧を返す。

- 内蔵モジュール（`internal_`で始まる名前）は、関数名を正規の綴り（大文字小文字）で返す。
- \[SSP 2.9.40\] [互換モジュール](../compat.md)は、`Argument0`に渡せる命令名を返す（`string`なら`match`、`replace`、`trim`など）。綴りは小文字で、受け付ける命令の有無を調べるためのものである。引数の数や意味は返さず、[Describe](internal_system.Describe.md)も使えない。<br />
  `Argument0`が命令名でない互換モジュール（`houchi` `clipcopy` `textcopy` `saori_cpuid` `httpc`）は、返す名前がないので、結果が空の204になる。
- 登録のない名前は400（`unknown module`）。

SSP 2.9.39以前は、互換モジュールの名前を渡すと400（`unknown module`）だった。

- **Argument1**: モジュール名（大文字小文字は区別しない）。内蔵モジュールは[ListModules](internal_system.ListModules.md)、互換モジュールは[ListModulesCompat](internal_system.ListModulesCompat.md)で調べられる。

### 使用例

```
Argument0: ListFunctions
Argument1: internal_jwt

→ Result: Sign,Verify
→ Value0: Sign
→ Value1: Verify
```

```
Argument0: ListFunctions
Argument1: osuwari

→ Result: start,stop
→ Value0: start
→ Value1: stop
```

### 関連項目

- [spec/saori-ex/compat.md](spec/saori-ex/compat.md)
- [spec/saori-ex/internal_system/internal_system.Describe.md](spec/saori-ex/internal_system/internal_system.Describe.md)
- [spec/saori-ex/internal_system/internal_system.ListModules.md](spec/saori-ex/internal_system/internal_system.ListModules.md)
- [spec/saori-ex/internal_system/internal_system.ListModulesCompat.md](spec/saori-ex/internal_system/internal_system.ListModulesCompat.md)

- 目次: spec/saori-ex/internal_system/index.md

---

## FMO/Mutex

<!-- source: spec/fmo-mutex/chapter0.md -->
**分類:** 規格

### 書式

`FMO/Mutex`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

参考：[メモリオブジェクト](http://usada.sakura.vg/contents/objects.html)（外部サイト）

現在のところ本仕様はWindowsの仕様に大きく依存しており、他OSでの実装を想定していません。<br />
共有メモリ・Mutex自体は他OSにも存在するため、別途仕様を規定することが望ましいと思われます。<br />
もし仕様が決定した場合は別途掲載を考えておりますので、[Ukadoc Project](https://github.com/ponapalt/ukadoc)までご連絡ください。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: spec/fmo-mutex/index.md

---

## Mutex

<!-- source: spec/fmo-mutex/mutex.md -->
**分類:** 規格

### 書式

`Mutex`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

ベースウェアが起動中であることを示すため、SSPは"ssp"、MateriaとCROWは"sakura"という名前のMutexを保持しています。<br />
この名前つきMutexの存在を確認することで、起動中かどうかをローコストに判定できます。<br />
Mutex自体の状態は決められておらず、シグナル状態か否かの確認は不要です。

## 存在確認のみのコード例(C++)

```
HANDLE hmutex = OpenMutex(MUTEX_ALL_ACCESS,FALSE,"ssp");
if ( hmutex ) {
  // いる
  CloseHandle(hmutex);
}
else {
  //いない
}
```

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: spec/fmo-mutex/index.md

---

## FMO (File Mapping Object)

<!-- source: spec/fmo-mutex/fmo.md -->
**分類:** 規格

### 書式

`FMO (File Mapping Object)`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

すべてのベースウェアは起動中に名前つきファイルマッピングオブジェクト(FMO)を保持しています。<br />
このプロセス間共有メモリを読み取ることで、起動中のゴーストを比較的低コストで取得できます。<br />
書き込み中の不完全な情報の読み取りを避けるため、排他制御は[FMO用Mutex](fmo-mutex.md)で行っています。あわせて確認してください。

- **FMOの名前と文字コード**: Sakura : OS依存、日本語OS上はShift JIS<br />
  SakuraUnicode : UTF-8固定 \[SSP 2.5.26以降～\]
- **FMOのサイズ**: 最初の4バイト(0～3バイト目)は確保されているFMOのサイズを示します。<br />
  これは書き込まれている情報の長さではなく、あくまでもFMO自体の確保サイズを示す固定値です。<br />
  値は現在のところリトルエンディアンで0x00010000、つまり64KB固定になります。<br />
  他プログラムとの互換性確保のため、現在のところサイズ変更は考慮されていません。
- **データ本体**: 4バイト目以降はFMOのデータ本体になります。これは以下のフォーマットになります。<br />
  (32バイトの識別ID).(キー名)\[`\1`\]値\[`\r\n`\]<br />
  \[`\1`\]はバイト値1、\[`\r\n`\]はCR+LF(改行)になります。<br />
  このフォーマットを複数行繰り返す形になります。
- **データ終端**: データ終端はC言語文字列と同じバイト値0になります。<br />
  ゆえに、データ本体で使用可能な最大サイズは65531バイト(65536 - 4 - 1)になります。<br />
  FMOに書き込む必要がある場合、サイズの限界を超えそうな場合は、不完全な情報の書き込みにならないよう留意してください。<br />
  サイズを超えそうな場合は1組分のデータを丸々書き込まないようにするのが望ましく、それが無理な場合でも1行の途中で終わらないようにしてください。

## データ本体の例

```
ssp_fmo_header_00004468_000f0dea.path[\1]D:\ssp\
ssp_fmo_header_00004468_000f0dea.hwnd[\1]986602
ssp_fmo_header_00004468_000f0dea.name[\1]ラーシェ
ssp_fmo_header_00004468_000f0dea.keroname[\1]ティセ
ssp_fmo_header_00004468_000f0dea.sakura.surface[\1]0
ssp_fmo_header_00004468_000f0dea.kero.surface[\1]10
ssp_fmo_header_00004468_000f0dea.kerohwnd[\1]1052114
ssp_fmo_header_00004468_000f0dea.hwndlist[\1]986602,1052114
ssp_fmo_header_00004468_000f0dea.ghostpath[\1]D:\ssp\ghost\DE10_3001\
ssp_fmo_header_00004468_00120da6.path[\1]D:\ssp\
ssp_fmo_header_00004468_00120da6.hwnd[\1]1183142
ssp_fmo_header_00004468_00120da6.name[\1]Emily
ssp_fmo_header_00004468_00120da6.keroname[\1]Teddy
ssp_fmo_header_00004468_00120da6.sakura.surface[\1]20
ssp_fmo_header_00004468_00120da6.kero.surface[\1]10
ssp_fmo_header_00004468_00120da6.kerohwnd[\1]1117626
ssp_fmo_header_00004468_00120da6.hwndlist[\1]1183142,1117626,921002,2035340,658950
ssp_fmo_header_00004468_00120da6.ghostpath[\1]D:\ssp\ghost\emily4\
```

- **32バイトの識別ID**: ゴースト1組分を示すユニークな識別IDです。少なくともFMO内では他と重複しない文字列を選ぶ必要があります。<br />
  何かユニークな情報を組み合わせてMD5ハッシュを取ったり、HWND(ウインドウハンドル)を組み合わせたりしている場合が多いです。<br />
  Materiaでの規格上は長さは規定されていませんが、互換性のため32バイト固定長とすべきです。

- **キー名・値**: 情報の種類を示すキーと情報本体です。以下の通りです。

  - **path**: 起動しているベースウェアのルートフォルダのフルパス。
  - **hwnd**: メインとなるウインドウのウインドウハンドル。10進表記。
  - **name**: descript.txtのsakura.nameと同じもの。
  - **keroname**: descript.txtのkero.nameと同じもの。
  - **sakura.surface**: `\0`側で現在表示しているサーフィスID。10進表記。
  - **kero.surface**: `\1`側で現在表示しているサーフィスID。10進表記。
  - **kerohwnd**: `\1`側ウインドウのウインドウハンドル。10進表記。\[SSPのみ\]
  - **hwndlist**: 現在使用しているウインドウハンドルをすべてカンマ区切りで列挙。10進表記。\[SSPのみ\]
  - **ghostpath**: 起動中ゴーストのフルパス。\[SSPのみ\]
  - **fullname**: 起動中ゴーストのdescript.txtのnameエントリ。\[SSP 2.5.58～\]
  - **modulestate**: 起動中のゴーストに読み込まれているモジュール群の状態を示すカンマ区切りの文字列。\[SSP 2.5.79～\]<br />
    shiori:running SHIORIがロードされている(ロードされていない場合は文字列自体が存在しない)<br />
    makoto-ghost:running ゴースト側のMAKOTOがロードされている<br />
    makoto-shell:running シェル側のMAKOTOがロードされている<br />
    compatible:running 互換モードに切り替わりscript.txtなどがロードされている<br />
    SSPと各種モジュール群の間の通信に異常がある場合は、runningの代わりにcriticalが入る<br />
    例： ssp_fmo_header_00004468_00120da6.modulestate\[`\1`\]shiori:running,makoto-ghost:running\\r\\n

### 使用例

原稿に記述例はありません。

### 関連項目

- [spec/fmo-mutex/fmo-mutex.md](spec/fmo-mutex/fmo-mutex.md)

- 目次: spec/fmo-mutex/index.md

---

## FMO用Mutex

<!-- source: spec/fmo-mutex/fmo-mutex.md -->
**分類:** 規格

### 書式

`FMO用Mutex`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

FMO自体に排他制御の仕組みはないため、書き込み・読み取りの衝突を避けるために、別途Mutexを保持しています。<br />
FMO名+"FMO"という名前になり、例えば以下のようになります。<br />
FMO = Sakura : Mutex = SakuraFMO<br />
FMO = SakuraUnicode : Mutex = SakuraUnicodeFMO<br />
こちらはシグナル状態・非シグナル状態の判定が重要になります。<br />
読み書きを行う際は、必ずWaitForSingleObjectや同等の待機関数を使い所有権を取得し、終わったらReleaseMutexで所有権を開放してください。

旧いベースウェア等でFMO用Mutexに対応していない場合があるので、Mutexの取得に失敗してもエラーにはしないでください。<br />
ただしこの場合は、不完全な書き込み中のFMOを取得する可能性を考慮して、できるだけ安全に処理できるコードを書くよう留意してください。

## FMOを読み書きするコード例(C++)

```
//ベースウェア等の保持すべきアプリは代わりにCreateMutexを使う
HANDLE hMutex = OpenMutex(MUTEX_ALL_ACCESS,FALSE,"SakuraFMO");

//FMO用Mutexに対応していないベースウェアもあるので、見つからなかったら単にスキップ
bool isWaitSuccess = true;

if ( hMutex ) {

    //INFINITEで待機すると永遠に待ち続けてGUIが止まるので適宜工夫すること
    DWORD result = WaitForSingleObject(hMutex,INFINITE);
    
    if ( result != WAIT_OBJECT_0 ) {
        isWaitSuccess = false;
    }
}

if ( isWaitSuccess ) {

    //保持すべきアプリは代わりにCreateMutexを使う
    HANDLE hFMO = OpenFileMapping(FILE_MAP_ALL_ACCESS,FALSE,"Sakura");

    if ( hFMO ) {

        char *pDataStart = static_cast<char*>(MapViewOfFile(hFMO,FILE_MAP_ALL_ACCESS,0,0,0));

        if ( pDataStart ) {

            //頭の4バイトはFMO最大サイズ。
            //文字列終端（C言語文字列のゼロ終端）とは異なるので注意。
            unsigned long length = *reinterpret_cast<unsigned long*>(pDataStart);

            char *pData = pDataStart;
            pData += 4;

            //****************************************
            //ここでpDataとlengthをつかってなにかやる
            //****************************************

            //MapViewOfFileの解除
            UnmapViewOfFile(pDataStart);
        }
            
        //FMOハンドルを開放
        //ベースウェア等の保持すべきアプリは開放せず持ち続けること
        CloseHandle(hFMO);
    }
}

if ( hMutex ) {
    if ( isWaitSuccess ) {
    
        //WaitForSingleObjectでMutexが非シグナル状態になるので、シグナル状態に戻す(Release)
        ReleaseMutex(hMutex);
    }

    //最後にMutexのハンドルも要らないので開放
    //ベースウェア等の保持すべきアプリは開放せず持ち続けること
    CloseHandle(hMutex);
}
```

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: spec/fmo-mutex/index.md

---

## Web関連

<!-- source: spec/web/chapter0.md -->
**分類:** 規格

### 書式

`Web関連`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

(執筆中)

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: spec/web/index.md

---

## x-ukagaka-link スキーム

<!-- source: spec/web/x-ukagaka-link.md -->
**分類:** 規格

### 書式

`x-ukagaka-link スキーム`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

\[現在SSP限定\] ワンクリックでWebサイト上からなにかしらを実行するために、x-ukagaka-link というURLスキームを用意しています。<br />
必ず文字コードはUTF-8で、URLエンコードされた文字列である必要があります。<br />
書き方は以下の通りです。

- **x-ukagaka-link:type=event&ghost=(ゴースト名)&info=(追加情報)**: URLを開くと[OnXUkagakaLinkOpen](../../list/shiori-event/url-drop/OnXUkagakaLinkOpen.md)イベントが発生する。<br />
  (ゴースト名)はdescript.txtのnameかsakura.nameと同じもの、(追加情報)内は任意の文字列。<br />
  \[2.9.41\] SSPが起動していない状態でこのリンクから起動した場合は、(ゴースト名)のゴーストを起動し、起動後にそのゴーストへイベントを通知する。`--ghost` オプションが同時に指定されているときは、そちらを優先する。該当するゴーストがなければ、通常の起動ゴーストが起動し、イベントは通知されない。<br />
  すでにSSPが起動している場合は、起動中のゴーストにだけ通知する。指定したゴーストが起動していなくても、追加で起動することはない。<br />
  サンプル：[x-ukagaka-link:type=event&ghost=Emily&info=sweet-potato-feeding](x-ukagaka-link:type=event&ghost=Emily&info=sweet-potato-feeding)
- **x-ukagaka-link:type=install&url=(エンコード済URL)**: URLを開くと、指定したURLにあるNARファイルをインストールする。<br />
  (エンコード済URL)はURLエンコードされたNARの置き場所。<br />
  サンプル：[x-ukagaka-link:type=install&url=http%3A%2F%2Fssp.shillest.net%2Fghost%2Fbonsyou.nar](x-ukagaka-link:type=install&url=http%3A%2F%2Fssp.shillest.net%2Fghost%2Fbonsyou.nar)
- **x-ukagaka-link:type=homeurl&url=(エンコード済URL)**: \[2.5.76\] URLを開くと、指定したURLを更新先URLとして認識し、ネットワーク更新と同じ方法でファイル群を取得した後、それをインストールする。<br />
  (エンコード済URL)はURLエンコードされたNARの置き場所。<br />
  サンプル：[x-ukagaka-link:type=homeurl&url=http%3A%2F%2Fms.shillest.net%2Fghost%2Fghost%2Fmobilemaster%2F](x-ukagaka-link:type=homeurl&url=http%3A%2F%2Fms.shillest.net%2Fghost%2Fmobilemaster%2F)

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event/url-drop/OnXUkagakaLinkOpen.md](list/shiori-event/url-drop/OnXUkagakaLinkOpen.md)

- 目次: spec/web/index.md

---

## application/x-nar MIMEタイプ

<!-- source: spec/web/application-x-nar.md -->
**分類:** 規格

### 書式

`application/x-nar MIMEタイプ`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

\[現在SSP限定\] NARファイル用に、application/x-nar というMIMEタイプを推奨しています。<br />
ただし、application/zip等も受け入れ可能です。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: spec/web/index.md

---

## 概要

<!-- source: spec/update-file/overview.md -->
**分類:** 規格

### 書式

`概要`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

ゴースト更新システム（ネットワーク更新）で使用される更新定義ファイルの仕様である。<br />
更新定義ファイルにはゴーストを構成するファイルの一覧とそのハッシュ値が記録されており、ベースウェアはこれをサーバから取得してローカルのファイルと比較し、差分更新を行う。

現在有効な形式は以下の2種類である。旧形式のupdates.dau (Version 1) は廃止済みのため省略する。

- **updates2.dau (Version 2)**: バイト値1区切りのバイナリ寄りの形式。
- **updates.txt (Version 3)**: バイト値1区切りだが行プレフィックスを持つテキスト形式。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: spec/update-file/index.md

---

## updates2.dau (Version 2)

<!-- source: spec/update-file/updates2dau.md -->
**分類:** 規格

### 書式

`updates2.dau (Version 2)`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

バイト値1をフィールド区切りとし、各行をCRLFで終端する形式である。

- **文字コード**: デフォルトはOSデフォルトのcharset。先頭エントリの末尾に `charset=文字コード名` フィールドを付加することで指定できる。

- **行フォーマット**: 各行は以下の形式である。

  ```
  ファイルパス\x01MD5ハッシュ\x01拡張フィールド1\x01拡張フィールド2\x01...
  ```

  `\x01` はバイト値1を示す。改行はCRLF。

### 使用例

```
ghost/master/descript.txt\x01a1b2c3d4e5f6a1b2c3d4e5f6a1b2c3d4\x01size=1234\x01date=2024-01-15T12:34:56\x01charset=Shift_JIS\x01
ghost/master/shiori.dll\x01f6e5d4c3b2a1f6e5d4c3b2a1f6e5d4c3\x01size=65536\x01date=2024-01-15T12:34:56\x01
shell/master/surface0.png\x01deadbeefdeadbeefdeadbeefdeadbeef\x01size=32768\x01date=2024-01-15T12:34:56\x01
```

※ `\x01` は実際にはバイト値1である。`charset=` は先頭エントリの末尾にのみ付加される。

### 関連項目

- 目次: spec/update-file/index.md

---

## updates.txt (Version 3)

<!-- source: spec/update-file/updatestxt.md -->
**分類:** 規格

### 書式

`updates.txt (Version 3)`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

updates2.dauと同じバイト値1区切りだが、各行に行種別プレフィックスを持つテキスト形式である。

- **行種別**: 各行は行頭のプレフィックスにより種別が決まる。`file,` でも `charset,` でもない行は無視される。

  - **charset,文字コード名**: 以降の行の文字コードを指定する。ファイル先頭付近に記述する。
  - **file,データ群...**: `file,` プレフィックスの後の内容はupdates2.dauと同一フォーマットである。

### 使用例

```
charset,Shift_JIS
file,ghost/master/descript.txt\x01a1b2c3d4e5f6a1b2c3d4e5f6a1b2c3d4\x01size=1234\x01date=2024-01-15T12:34:56\x01
file,ghost/master/shiori.dll\x01f6e5d4c3b2a1f6e5d4c3b2a1f6e5d4c3\x01size=65536\x01date=2024-01-15T12:34:56\x01
file,shell/master/surface0.png\x01deadbeefdeadbeefdeadbeefdeadbeef\x01size=32768\x01date=2024-01-15T12:34:56\x01
```

※ `\x01` は実際にはバイト値1である。

### 関連項目

- 目次: spec/update-file/index.md

---

## フィールド詳細

<!-- source: spec/update-file/fields.md -->
**分類:** 規格

### 書式

`フィールド詳細`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

updates2.dauおよびupdates.txtの `file,` 行で共通のフィールド定義である。

- **必須フィールド**:

  - **ファイルパス (位置\[0\])**: 更新対象ファイルの相対パス。スラッシュ (`/`) 区切り。
  - **MD5ハッシュ (位置\[1\])**: ファイル内容のMD5ハッシュ。32文字の16進数文字列。

- **拡張フィールド (位置\[2\]以降)**: `key=value` 形式で記述する。すべて省略可能。

  - **size=数値**: ファイルサイズ（バイト単位）。
  - **date=文字列**: ISO 8601形式の日時文字列。例: `2024-01-15T12:34:56`
  - **charset=文字列**: 文字コード名。updates2.dauの先頭エントリの末尾にのみ付加される。文字コード判定のみに使われ、定義ファイルとしての読み込み時は無視される。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: spec/update-file/index.md

---

## パスの扱い

<!-- source: spec/update-file/path-handling.md -->
**分類:** 規格

### 書式

`パスの扱い`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

- **URLエンコード**: 全エントリがパーセントエンコード済みの場合はデコードして使用する。そうでない場合はURL側のみエンコードされる。

- **セキュリティチェック**: 以下の条件に該当するエントリは無効として扱われる。

  - MD5がない。
  - 末尾が `/` または `\`（ディレクトリエントリ）。
  - `..\` や `../` を含む（ディレクトリトラバーサル防止）。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: spec/update-file/index.md

---

## 生成処理

<!-- source: spec/update-file/generation.md -->
**分類:** 規格

### 書式

`生成処理`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

SSPの「更新ファイル作成」機能などにより、ゴーストのファイル一覧からupdates2.dau / updates.txtを生成できる。

- **ファイル走査**: ディレクトリを再帰的に走査する。以下のファイルは除外される。

  - 隠しファイル (`FILE_ATTRIBUTE_HIDDEN`)
  - [developer_options.txt](../../descript/install/developer_options.txt/index.md) の `noupdate` で指定されたファイル
  - .gitignore形式のフィルタファイルで除外されたファイル

- **ghost\\masterへのコピー**: ディレクトリ直下に `ghost\master` フォルダが存在する場合、生成した更新ファイルをそこにもコピーする。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: spec/update-file/index.md

---

## DLL共通仕様

<!-- source: spec/dll.md -->
**分類:** 規格

### 書式

`DLL共通仕様`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

## DLL共通仕様

本仕様は、SHIORI、SAORI、その他の伺かシステムで使用されるDLLモジュールの共通インターフェースを定義するものである。

## メモリ管理

引数／戻り値の受け渡しは全て Windows の Global Memory を使用して行う。具体的には以下の手順で処理を行う：

- ベースウェアは GlobalAlloc() に GMEM_FIXED フラグを指定してメモリを確保し、データを書き込む
- モジュールは受け取った HGLOBAL を (char\*) にキャストして直接データにアクセスする
- モジュールは len パラメータを参照してデータ長を取得し、必要なデータを読み込む
- モジュールは GlobalFree() でメモリを解放する
- 処理結果を返す場合、モジュールは新たに GlobalAlloc() で GMEM_FIXED 指定のメモリを確保する
- モジュールは確保したメモリに結果を書き込み、len に新しいデータ長を設定する
- ベースウェアは返却されたメモリハンドルを使用後に GlobalFree() で解放する

注意点：

- GMEM_FIXED フラグ使用時は GlobalLock()/GlobalUnlock() が不要である
- HGLOBAL を (char\*) にキャストすることで直接メモリアクセスが可能である
- 渡されたメモリはNULL終端が保証されていないため、必ずlenパラメータを参照してアクセス範囲を制限する
- 戻り値用のメモリは、ベースウェアの実装に依存せず堅牢な動作を保証するため、lenより1バイト多く確保してゼロ終端することが望ましい

## request関数

```
extern "C" __declspec(dllexport) HGLOBAL __cdecl request(HGLOBAL h, long *len);
```

全てのリクエストは request という唯一の関数で行われる。request関数は伺かモジュールの主要なインターフェースであり、ベースウェアからの全ての要求を処理する。

リクエストデータの形式はHTTPやSSTPのヘッダ形式を参考に設計されており、以下の規則に従う：

- 全ての行はCR+LF（0x0D, 0x0A）で区切られる
- 1行目にはコマンド名とプロトコルバージョンを記載する
- 2行目以降は「ヘッダ名: 値」の形式で任意の数のヘッダが続く
- ヘッダ部の終端はCR+LFを2つ連続して配置（空行の追加）することで示す
- 文字エンコーディングはヘッダで指定された方式（一般的にはUTF-8かデフォルトのOEM codepage）に従う

## ライフサイクル関数

DLLロード時およびアンロード時に以下の関数がコールされる。

### loadu関数

```
extern "C" __declspec(dllexport) BOOL __cdecl loadu(HGLOBAL h, long len);
```

モジュールの初期化を行う関数。<br />
第1引数のグローバルメモリにはモジュールのディレクトリパスが*UTF-8エンコーディング*で格納される。

SSP 2.6.92 (2025/1/16) より実装された。それより前はloadのみの実装である。

処理内容の例：

- 渡されたパスをカレントディレクトリとして、必要なデータファイルを読み込む
- モジュールの動作に必要なリソースを初期化する
- 必要に応じてログファイルやデータベースの初期化を行う

注意点：

- 文字列データが不要な場合でも、渡されたグローバルメモリは必ず解放する
- 初期化に成功した場合は TRUE を、失敗した場合は FALSE を返却する
- 本関数はベースウェアによって優先的に使用される

#### load関数

```
extern "C" __declspec(dllexport) BOOL __cdecl load(HGLOBAL h, long len);
```

loadu関数の従来版。<br />
第1引数のモジュールディレクトリパスがデフォルトのOEM codepage（日本語環境ではCP932）でエンコードされている以外は、loadu関数と同じ仕様。

注意点：

- loadu関数が実装されていない場合のフォールバック先として使用される
- 互換性確保のため、loadとloaduの両方を実装し、loaduで初期化済の時にloadも呼ばれた場合は無視するのが望ましい
- Unicode対応のためには、受け取ったパスを適切にワイド文字列に変換する必要がある

#### unload関数

```
extern "C" __declspec(dllexport) BOOL __cdecl unload();
```

モジュールの終了処理を行う関数。モジュールのアンロード時にベースウェアから呼び出される。

実装すべき処理：

- CreateFile 等で開いたファイルハンドルを解放する
- CreateMutex 等で作成した同期オブジェクトを解放する
- CreateThread 等で作成したスレッドの終了を待機し、後処理を行う
- その他、モジュールが確保した全てのシステムリソースを解放する

戻り値は現在は使用されていないが、将来の拡張性を考慮して TRUE を返却することが望ましい。

## マルチインスタンス用関数（任意）

`load` / `request` / `unload` は、1 つの DLL につき 1 つのインスタンスしか持てない。1 つのプロセスで同じ DLL から複数のインスタンスを作りたいベースウェアのために、インスタンスを id で区別する次の関数を、**任意で**実装できる。実装しなくてもモジュールとして成立し、これらを呼ばないベースウェアでも従来どおり動く。

```
extern "C" __declspec(dllexport) long __cdecl multi_loadu(HGLOBAL h, long len);
extern "C" __declspec(dllexport) long __cdecl multi_load(HGLOBAL h, long len);
extern "C" __declspec(dllexport) BOOL __cdecl multi_unload(long id);
extern "C" __declspec(dllexport) HGLOBAL __cdecl multi_request(long id, HGLOBAL h, long *len);
```

- **multi_loadu / multi_load**: `loadu` / `load` と同じ引数で、新しいインスタンスを作る。モジュールのディレクトリパスの文字コードも `loadu`（UTF-8）と `load`（デフォルトの OEM codepage）のとおり。戻り値はそのインスタンスを指す id（1 以上の整数）で、失敗したときは `-1` を返すことが望ましい。ベースウェアは 0 以下の戻り値を失敗として扱う。メモリの解放も `loadu` / `load` と同じく、モジュールが行う
- **multi_unload**: id で指したインスタンスを終了する。戻り値は成功で TRUE、存在しない id では FALSE
- **multi_request**: id で指したインスタンスへ `request` と同じ形式のリクエストを渡す。存在しない id では NULL を返す

注意点：

- id の 0 は従来の `load` / `request` / `unload` が扱うインスタンスに割り当てられている。`multi_load*` が 0 を返してはならない
- 従来の関数とマルチインスタンス用の関数は、同じ DLL に両方実装できる。両者のインスタンスは別のものとして扱う
- YAYA の `multi_load*` は辞書の読み込みに失敗しても id を返す（`load` が常に TRUE を返すのと同じで、失敗の確認には `CI_check_failed` を使う）
- SSP はこれらの関数を使用しない（SSP 以外のベースウェア向けの仕様である）

## YAYA 固有の関数

次の関数は YAYA（`yaya.dll`）が独自に実装している。デバッグ用のチェックツールとの連携に使うもので、SHIORI の仕様には含まれない。他のモジュールが実装する必要はなく、ベースウェアも呼ばなくてよい。

!!! note "注"
    仕様は YAYA の都合で変わることがある。`multi_` 付きの関数は前節のマルチインスタンス用関数と同様に、id で指したインスタンスに対して動く。

### CI_check_failed関数

```
extern "C" __declspec(dllexport) BOOL __cdecl CI_check_failed(void);
extern "C" __declspec(dllexport) BOOL __cdecl multi_CI_check_failed(long id);
```

辞書の読み込みに失敗して、動作を抑止している状態、または緊急モードになっているときに TRUE を返す。存在しない id（`multi_` 版）や、`load` 前は FALSE を返す。

### Set_loghandler関数

```
extern "C" __declspec(dllexport) void __cdecl Set_loghandler(void (*loghandler)(const wchar_t *str, int mode, int id));
extern "C" __declspec(dllexport) void __cdecl multi_Set_loghandler(long id, void (*loghandler)(const wchar_t *str, int mode, int id));
```

YAYA のログを受け取るコールバック関数を登録する。登録するとログの出力が有効になる。`multi_` 版は `multi_load*` で作ったあとのインスタンスにだけ登録でき、存在しない id では何もしない。

コールバックの引数は次のとおり。

- **str**: ログの文字列（UTF-16）。`mode` が制御用の値のときは空文字列
- **mode**: ログの種別または制御の値
- **id**: ログのメッセージ番号（インスタンスの id ではない）

`mode` の値は次のとおり。

- **0**: 情報
- **1**: 致命的なエラー
- **2**: エラー
- **3**: 警告
- **4**: 注記
- **6**: ログの終了
- **16 / 17 / 32**: 以降のログのマルチバイト文字の文字コードの通知。16 が Shift_JIS、17 が UTF-8、32 が OS のデフォルト。ログの最初に 1 回呼ばれる

コールバックは `load` / `request` / `unload` を呼んだスレッドで呼ばれる。

### logsend関数

```
extern "C" __declspec(dllexport) BOOL __cdecl logsend(long hwnd);
```

Windows の DLL 版だけが持つ。ログを `WM_COPYDATA` で受け取るウィンドウのハンドル（HWND）を渡す。常に TRUE を返す。`Set_loghandler` でコールバックを登録しているときは、そちらが優先される。

`WM_COPYDATA` の `dwData` には `Set_loghandler` の `mode` と同じ値、`lpData` にはログの文字列（UTF-16、NUL 終端）が入る。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: spec/index.md

---

## HEADLINE/2.0

<!-- source: spec/headline.md -->
**分類:** 規格

### 書式

`HEADLINE/2.0`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

最終変更：2013-08-07

参考：[HEADLINE/1.1](http://usada.sakura.vg/contents/headlinesenser.html)（外部サイト）

## 前書

HEADLINE/2.0は、旧来仕様（1.1）の改訂版です。現在SSPのみ実装。

主な変更は文字コード指定の追加です。

## ヘッドラインの実体

設定ファイル「descript.txt」とexecute 関数をエクスポートするdllファイルの2つが必要です。

## DLL

[DLLのページ](dll.md)を参照してください。

## request - response 1: version取得

### request例

```
GET Version HEADLINE/2.0
Charset: UTF-8
Sender: SSP
```

### requestヘッダ詳細

- **Charset**: 文字コード
- **Sender**: イベント送信元

### response例

```
HEADLINE/2.0 200 OK
Charset: UTF-8
Value: HeadlineModule 1.1
```

### responseヘッダ詳細

- **Charset**: \[省略可\]文字コード。省略した場合は呼び出し側指定のもの。
- **Value**: \[省略可\]バージョン文字列

## request - response 2: ヘッドライン取得

### request例

```
GET Headline HEADLINE/2.0
Charset: UTF-8
Sender: SSP
Option: url
Path: C:\SSP\temp\ad9326dc37cb86a9.html
```

### requestヘッダ詳細

- **Charset**: 文字コード
- **Sender**: イベント送信元
- **Option**: \[省略可\]応答で解析可能なオプション。カンマ区切りで列挙。<br />
  現在urlのみ。responseのHeadlineヘッダの項参照。
- **Path**: ヘッドライン解析対象ファイルパス（フルパス）。

### response例

```
HEADLINE/2.0 200 OK
Charset: UTF-8
Headline: ほげほげ1
Headline: ほげほげ2
Headline: ほげほげ3
Headline: ほげほげ4
Headline: ほげほげ5
```

### responseヘッダ詳細

- **Charset**: \[省略可\]文字コード。省略した場合は呼び出し側指定のもの。
- **RequestCharset**: \[省略可\]次の呼び出し時に希望する文字コード。省略した場合はCharset。
- **Headline**: ヘッドラインの内容。<br />
  呼び出し時にOption: urlというふうに、Optionヘッダにurlが入っていた場合、URL拡張に対応しています。<br />
  その場合は、バイト値1区切りで、 内容\[1\]URL という形式で応答すると、ゴーストにURLも通知され、ゴースト側が対応していれば項目をクリックするとその詳細にジャンプ、等ができるかもしれません。<br />
  尚、返却するのはさくらスクリプトの断片ではなく、タグは使えません。単なるプレーンテキストを返却します。

## descript.txt

[Headline設定のページ](../descript/headline/index.md)を参照してください。

## SHIORI Event

いずれも詳細は[SHIORI Eventのページ](../list/shiori-event/index.md)を参照してください。

- **[OnHeadlinesenseBegin](../list/shiori-event/headline-rss/OnHeadlinesenseBegin.md)**: ヘッドラインセンス開始時。
- **[OnHeadlinesense.OnFind](../list/shiori-event/headline-rss/OnHeadlinesense.OnFind.md)**: 読みあげる内容があった時。
- **[OnHeadlinesenseComplete](../list/shiori-event/headline-rss/OnHeadlinesenseComplete.md)**: ヘッドラインセンス正常終了時。
- **[OnHeadlinesenseFailure](../list/shiori-event/headline-rss/OnHeadlinesenseFailure.md)**: ヘッドラインセンス失敗時。

## 補足

GET Headlineは2回呼ばれます。1回目は古いファイルに対して、2回目は新しいファイルに対してです。ただし古-\>新の順番は実装によっては順番が逆になる可能性がありますので、順番に依存するような処理は組んではいけません。

デバッグ中など、常に表示したい場合（no updateにならない）は、descript.txtにalwaysdisplay,1と書いてみてください（デバッグ終了後に必ず消す事）。

### 使用例

原稿に記述例はありません。

### 関連項目

- [spec/dll.md](spec/dll.md)
- [list/shiori-event/headline-rss/OnHeadlinesenseBegin.md](list/shiori-event/headline-rss/OnHeadlinesenseBegin.md)
- [list/shiori-event/headline-rss/OnHeadlinesense.OnFind.md](list/shiori-event/headline-rss/OnHeadlinesense.OnFind.md)
- [list/shiori-event/headline-rss/OnHeadlinesenseComplete.md](list/shiori-event/headline-rss/OnHeadlinesenseComplete.md)
- [list/shiori-event/headline-rss/OnHeadlinesenseFailure.md](list/shiori-event/headline-rss/OnHeadlinesenseFailure.md)

- 目次: spec/index.md

---

## PLUGIN/2.0

<!-- source: spec/plugin.md -->
**分類:** 規格

### 書式

`PLUGIN/2.0`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

最終変更：2013-08-10

参考：[PLUGIN/1.0](http://usada.sakura.vg/contents/plugin.html)（外部サイト）

## 前書

PLUGIN/2.0は、旧来仕様（1.0）の改訂版です。SSPで実装。

整備中の規格であり、大幅な変更の可能性があります。

## バージョンの設計思想と影響評価

### 設計思想

手軽に本体やゴーストとやりとりできるよう改修し、SAORI群としてゴーストごとに分散してしまったもののうち「便利機能」にあたる部分を統合し、利用者側の利便性を改善する。

プラグイン開発者から実行環境へ負担を移すほうが良いでしょう……多分。

### 処理系

処理系にいろいろ負担を移すことを前提としていますので、覚悟してください（苦笑

### プラグイン作者

新たにコール用にrequestエクスポートを定義するので、PLUGIN/1.0との衝突は考慮する必要はありません。

スクリプトやイベント等のゴーストへの通知が非常に楽になる。

### ゴースト作者

特定のプラグインにたとえ対応していなくてもデフォルトスクリプト仕様（後述）があるので致命的な事にならない。

どうしてもデフォルトスクリプトで雰囲気を壊されたくない場合は対応しましょう……

### バージョンの影響評価

ゴーストごとにちりぢりになった機能群をまとめて扱えるので便利かつ楽。

## 実体

設定ファイル「descript.txt」とdllファイルの2つが必要です。

## DLL

[DLLのページ](dll.md)を参照してください。

*※YAYA/KAWARI as PLUGIN利用者・モジュール作者は読み飛ばして大丈夫です。*

## request規定

典型的なリクエスト例は以下の通り。※改行コード＝CR+LF

```
GET PLUGIN/2.0
ID: OnGhostChange
Charset: UTF-8
Reference0: 54
```

```
NOTIFY PLUGIN/2.0
ID: OnMenuExec
Charset: UTF-8
Sender: 晶子
Reference0: 17982
```

空行で終了。他のDLL仕様といっしょで、ゼロ終端とは限らないので注意してください。

PLUGIN/2.0のフォーマットは基本的にSHIORI/3.0仕様に準じています。<br />
イベント識別子のIDヘッダと、任意の数(8以降あり)の追加情報であるReferenceヘッダから構成されます。<br />
Referenceの内容はIDによって変わります。

Reference等の内容に改行等を含めたい場合、また含めなければならないと規定したい場合は、%8f%73のように、回避したい文字のみURLエンコードして渡すよう規定することを \*強く推奨\* します（仕様ではありませんが）

Senderの内容は、後述するゴースト側からの呼び出し仕様によって呼び出された場合、ゴースト名となります。<br />
本体側からコールされた場合はSenderヘッダ自体が消滅するか空文字列が代入されます。<br />
SHIORIのように「本体の名前（SSPとかCROWとか）」が入るわけではないので注意してください。

通知されるリクエストの種類（ID）については、[PLUGIN Eventのページ](../list/plugin-event/index.md)を参照してください。

## response規定

レスポンスの例は以下の通り。※改行コード＝CR+LF

```
PLUGIN/2.0 200 OK
Charset: Shift_JIS
Target: 54
Event: OnResourceLow
EventOption: notify
Reference0: 19
Reference1: 31
Reference2: 65
Script: すくりぷと～
ScriptOption: nobreak,notranslate
```

※複数起動対応の処理系のみ※ 現在起動中のゴーストでTargetに該当するゴーストがいたらそれで処理されます。<br />
"\_\_SYSTEM_ALL_GHOST\_\_"が指定されている場合は、「起動中の全ゴースト」に通知されます。

該当しない場合、何も指定しない場合は処理系に応じて適当なゴースト「1体」で処理されます。<br />
また、後述のゴースト側からの呼び出し仕様で呼ばれた場合は、Targetヘッダで明示的に指定がされない限り、呼んだゴーストに返ります。

※対応していない処理系ではそもそも1体しかありませんのでそのゴーストが毎度呼び出されます。

### Event/Reference

EventヘッダとReferenceヘッダはゴースト側に送るイベントです。<br />
これにゴーストが反応しない場合、デフォルトスクリプトであるScriptヘッダが再生されます。

### ScriptOption

ScriptOptionは、Scriptヘッダ内容にのみ適用されるオプション指定です。

- **notranslate**: ゴーストのトランスレートを介さない
- **nobreak**: 現在喋っているトークを中断せず最後まで喋った後で指定したスクリプトを実行する

### EventOption

EventOptionは、Eventヘッダ内容にのみ適用されるオプション指定です。

- **notify**: 指定したイベントをゴーストにnotifyで通知する

Event,EventOption,Reference,Target,Script,ScriptOptionはすべて省略可能です。<br />
例えばイベントだけ送りたい、デフォルトスクリプトは不要な場合はScript/ScriptOptionヘッダを省略してください。<br />
※スクリプトだけ送りたい場合はその逆です。

## プラグインID

[Plugin設定のIDの項](../descript/plugin/descript-txt/id.md)を参照してください。

## descript.txt

[Plugin設定のページ](../descript/plugin/index.md)を参照してください。

## ゴースト側拡張

### スクリプト拡張

```
\![raiseplugin,プラグイン名またはID,イベント,Reference0...]
\![notifyplugin,プラグイン名またはID,イベント,Reference0...]
```

指定したプラグインに指定したイベントを送信します。 プラグイン側でTarget指定がない限り(system_any)、プラグインからのレスポンスはraisepluginしたゴーストに優先的に割り振られますので、SAORIもどき的な使い方も可能です。

送信コマンドは、[`\![raiseplugin]`](../list/sakura-script/event/bang-raiseplugin-ID-r0-r1-r2.md)の場合はGET、[`\![notifyplugin]`](../list/sakura-script/event/bang-notifyplugin-ID-r0-r1-r2.md)の場合はNOTIFYとなります。

### SHIORIイベント拡張

[installedpluginの項目](../list/shiori-event/notify/installedplugin.md)を参照してください。

### 使用例

原稿に記述例はありません。

### 関連項目

- [spec/dll.md](spec/dll.md)
- [descript/plugin/descript-txt/id.md](descript/plugin/descript-txt/id.md)
- [list/sakura-script/event/bang-raiseplugin-ID-r0-r1-r2.md](list/sakura-script/event/bang-raiseplugin-ID-r0-r1-r2.md)
- [list/sakura-script/event/bang-notifyplugin-ID-r0-r1-r2.md](list/sakura-script/event/bang-notifyplugin-ID-r0-r1-r2.md)
- [list/shiori-event/notify/installedplugin.md](list/shiori-event/notify/installedplugin.md)

- 目次: spec/index.md

---

## SSTP over HTTP

<!-- source: spec/sstp/http.md -->
**分類:** 規格

### 書式

`SSTP over HTTP`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

SSTP over HTTPは、SSP 2.6.32で実装された、HTTPリクエストメッセージボディにSSTPリクエストをそのまま突っ込み、HTTPレスポンスボディにSSTPレスポンスがそのまま返ってくるきわめて単純な仕組みです。<br />
ElectronなどJavaScriptを使ってアプリを作った時に、より簡単にSSTP通信をやりとりするために使うのを想定しています。<br />
localhost:9801(または別途指定されたSSTPポート) に対して、 /api/sstp/v1 に Content-Type: text/plainでHTTP/1.1でPOSTしてください。<br />
レスポンスもそのまま、HTTP/1.1 200 OKのContent-Type: text/plainで返ってきます。<br />
SSTPがエラーでもHTTPは200 OKな点に注意してください。<br />
なお、Content-Lengthヘッダは必須で、無ければエラーになります。<br />
HTTPのkeep-aliveに対応しています。HTTP/1.1では既定で接続が維持され、Connection: close で切断されます(HTTP/1.0は Connection: keep-alive の明示時のみ維持)。Transfer-Encoding(chunked等)付きのリクエストでは維持されません。このとき接続の維持はHTTP側の指定だけで決まり、メッセージボディ中のSSTPのConnectionヘッダは無視されます \[SSP 2.9.03\]。

[お試し](http://localhost:9801/api/sstp/v1)

[既存のjsライブラリ](https://github.com/ukatech/jsstp-lib/blob/master/docs/README_JP.md)は、jsでSSTP over HTTPを行うために使用できます。

注意：Originヘッダがlocalhostを指していない場合は、強制的にリモートアドレスからのSSTPリクエストとして扱われ、SakuraScriptタグや実行できるSSTPメソッドに強い制約がかかり、かつSecurityLevelヘッダも無視されます。<br />
この制約は、HTTPのOriginがlocalhost、かつSSTPのSecurityLevelがlocalの場合のみ緩和されます。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: spec/sstp/index.md

---

