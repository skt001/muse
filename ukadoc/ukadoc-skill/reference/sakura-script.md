# さくらスクリプト

出典: UKADOC project「UKADOC」 https://ukatech.shillest.net/ukadoc-spec/ (各ページの Markdown 原稿)。ライセンスは CC BY 4.0 https://creativecommons.org/licenses/by/4.0/deed.ja です。原著作者は UKADOC project です。

原稿範囲: `list/sakura-script/`（382 項目）。項目は原稿の目次順です。各項目の末尾に原稿パスを示すコメントがあります。

## さくらスクリプトのエスケープ

<!-- source: list/sakura-script/notes_escape.md -->
**分類:** さくらスクリプト

### 書式

`さくらスクリプトのエスケープ`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

- 「\\」をさくらスクリプトの開始記号でなく単に表示したい場合は「\\\\」とする
- 同様に環境変数埋め込みタグの「%」は「\\%」と書く
- スクウェアブラケット内に引数を持つタグ（`\q[ラベル名,ID]`など）内でのみ、「\]」は「\\\]」と書ける。
- スクウェアブラケット内に複数の引数を持つタグの第２引数以降で、「,」を引数の内容としたい場合、その引数全体を""で囲うことで全体を一つの引数として扱える。<br />
  例：`\![raise,OnTest,"100,2"]`
- 同様に「"」を引数の内容としたい場合、その引数全体を""で囲った上で"を二重にする。<br />
  例：`\![call,ghost,"the ""MobileMaster"""]`

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/sakura-script/index.md

---

## さくらスクリプトの寿命

<!-- source: list/sakura-script/notes_lifespan.md -->
**分類:** さくらスクリプト

### 書式

`さくらスクリプトの寿命`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

- 基本的に、スクリプト終了(`\e`の実行時)まで。次のスクリプト実行時には解除されている
- 例外となるものは、各さくらスクリプトの説明に付記

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/sakura-script/index.md

---

## \0もしくは\h

<!-- source: list/sakura-script/scope/0-h.md -->
**カテゴリ:** スコープコマンド

**分類:** さくらスクリプト

**対応:** Materia / SSP / CROW / Ninix

### 書式

`\0もしくは\h`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

本体側のスコープに移る。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/sakura-script/scope/index.md

---

## \1もしくは\u

<!-- source: list/sakura-script/scope/1-u.md -->
**カテゴリ:** スコープコマンド

**分類:** さくらスクリプト

**対応:** Materia / SSP / CROW / Ninix

### 書式

`\1もしくは\u`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

相方側のスコープに移る。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/sakura-script/scope/index.md

---

## \pID番号

<!-- source: list/sakura-script/scope/pID.md -->
**カテゴリ:** スコープコマンド

**分類:** さくらスクリプト

**対応:** SSP / CROW / Ninix

### 書式

`\pID番号`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

ID番号のスコープを表示する。<br />
この場合0～9のみ使用可能。

### 使用例

```sakurascript
\0本体側が喋る。\1相方側が喋る。\p23人めが喋る。\p34人めが喋る。デフォルトのスコープは本体側になっている。
```

### 関連項目

- 目次: list/sakura-script/scope/index.md

---

## \p[ID番号]

<!-- source: list/sakura-script/scope/p-ID.md -->
**カテゴリ:** スコープコマンド

**分類:** さくらスクリプト

**対応:** SSP / CROW / Ninix

### 書式

`\p[ID番号]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `ID番号`

各要素の意味は「説明」を参照してください。

### 説明

ID番号のスコープを表示する。

### 使用例

```sakurascript
\0本体側が喋る。\1相方側が喋る。\p[2]3人めが喋る。\p[3]4人めが喋る。デフォルトのスコープは本体側になっている。
```

### 関連項目

- 目次: list/sakura-script/scope/index.md

---

## \sID番号

<!-- source: list/sakura-script/surface/sID.md -->
**カテゴリ:** サーフェスコマンド

**分類:** さくらスクリプト

**対応:** Materia / SSP / CROW

### 書式

`\sID番号`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

現スコープ側のサーフェスをID番号のサーフェスに変更する。<br />
この場合0～9のみ使用可能。

### 使用例

```sakurascript
\s1本体側にサーフェス1番を表示。
```

### 関連項目

- 目次: list/sakura-script/surface/index.md

---

## \s[ID番号]

<!-- source: list/sakura-script/surface/s-ID.md -->
**カテゴリ:** サーフェスコマンド

**分類:** さくらスクリプト

**対応:** Materia / SSP / CROW / Ninix

### 書式

`\s[ID番号]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `ID番号`

各要素の意味は「説明」を参照してください。

### 説明

現スコープ側のサーフェスをID番号のサーフェスに変更する。<br />
`\s[-1]`で非表示サーフェス。<br />
surfaces.txtのsurface.aliasまたはnameで定義された文字列をIDの代わりに使用できる。

### 使用例

```sakurascript
\s[100]本体側にサーフェス100番を表示。
```

### 関連項目

- 目次: list/sakura-script/surface/index.md

---

## \i[ID番号]

<!-- source: list/sakura-script/surface/i-ID.md -->
**カテゴリ:** サーフェスコマンド

**分類:** さくらスクリプト

**対応:** Materia / SSP / CROW / Ninix

### 書式

`\i[ID番号]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `ID番号`

各要素の意味は「説明」を参照してください。

### 説明

現スコープ側にID番号のサーフェスアニメーションを表示する。<br />
surfaces.txtのanimation\*.nameで定義された文字列をIDの代わりに使用できる。

### 使用例

```sakurascript
\s[0]本体側にサーフェス0番を表示。\i[1]サーフェス0番に設定された、アニメーション1番を表示。
```

### 関連項目

- 目次: list/sakura-script/surface/index.md

---

## \i[ID,wait]

<!-- source: list/sakura-script/surface/i-ID-wait.md -->
**カテゴリ:** サーフェスコマンド

**分類:** さくらスクリプト

**対応:** SSP

### 書式

`\i[ID,wait]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `ID`
- `wait`

各要素の意味は「説明」を参照してください。

### 説明

ID番号のサーフェスアニメーションを待ちながら表示する。<br />
surfaces.txtのanimation\*.nameで定義された文字列をIDの代わりに使用できる。

### 使用例

```sakurascript
\1\s[10]相方側にサーフェス10番を表示。\i[2,wait]この文章はサーフェス10番内のアニメーション2番を表示し終わってから表示。
```

### 関連項目

- 目次: list/sakura-script/surface/index.md

---

## \![anim,clear,ID]

<!-- source: list/sakura-script/surface/bang-anim-clear-ID.md -->
**カテゴリ:** サーフェスコマンド

**分類:** さくらスクリプト

**対応:** SSP

### 書式

`\![anim,clear,ID]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `anim`
- `clear`
- `ID`

各要素の意味は「説明」を参照してください。

### 説明

ID番号のサーフェスアニメーションの再生を終了する。

### 使用例

```sakurascript
\s[0]\i[100]長いアニメーションを再生中。\![anim,clear,100]ここで、まだ再生中でも強制終了させる。
```

### 関連項目

- 目次: list/sakura-script/surface/index.md

---

## \![anim,pause,ID]

<!-- source: list/sakura-script/surface/bang-anim-pause-ID.md -->
**カテゴリ:** サーフェスコマンド

**分類:** さくらスクリプト

**対応:** SSP

### 書式

`\![anim,pause,ID]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `anim`
- `pause`
- `ID`

各要素の意味は「説明」を参照してください。

### 説明

ID番号のサーフェスアニメーションを一時停止する。

サーフェス変更(`\s[ID]`実行)まで有効。

### 使用例

```sakurascript
\s[0]\i[200]長いアニメーションを再生中。\![anim,pouse,200]ここで、一時停止。
```

### 関連項目

- 目次: list/sakura-script/surface/index.md

---

## \![anim,resume,ID]

<!-- source: list/sakura-script/surface/bang-anim-resume-ID.md -->
**カテゴリ:** サーフェスコマンド

**分類:** さくらスクリプト

**対応:** SSP

### 書式

`\![anim,resume,ID]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `anim`
- `resume`
- `ID`

各要素の意味は「説明」を参照してください。

### 説明

上記の一時停止を解除する。

### 使用例

```sakurascript
\s[0]\i[200]長いアニメーションを再生中。\![anim,pouse,200]ここで、一時停止。\![anim,resume,200]ここで、再び再生開始。
```

### 関連項目

- 目次: list/sakura-script/surface/index.md

---

## \![anim,offset,ID,x座標,y座標]

<!-- source: list/sakura-script/surface/bang-anim-offset-ID-x-y.md -->
**カテゴリ:** サーフェスコマンド

**分類:** さくらスクリプト

**対応:** SSP

### 書式

`\![anim,offset,ID,x座標,y座標]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `anim`
- `offset`
- `ID`
- `x座標`
- `y座標`

各要素の意味は「説明」を参照してください。

### 説明

ID番号のサーフェスアニメーションの位置を指定した座標分ずらす。<br />
着せ替えもずらすことが出来る。

サーフェス変更(`\s[ID]`実行)まで有効。

### 使用例

```sakurascript
\s[0]\i[300]長いアニメーションを再生中。\![anim,offset,300,40,50]ここで、アニメーションを右に40pixel下に50pixelずらす。
```

### 関連項目

- 目次: list/sakura-script/surface/index.md

---

## \![anim,add,overlay,ID]

<!-- source: list/sakura-script/surface/bang-anim-add-overlay-ID.md -->
**カテゴリ:** サーフェスコマンド

**分類:** さくらスクリプト

**対応:** CROW

### 書式

`\![anim,add,overlay,ID]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `anim`
- `add`
- `overlay`
- `ID`

各要素の意味は「説明」を参照してください。

### 説明

ID番号のサーフェスを現サーフェスに重ねる。

- **`\![anim,add,overlay,ID]`**: ID番号のサーフェスを現サーフェスに重ねる。
- **`\![anim,add,overlayfast,ID]`**: ID番号のサーフェスを現サーフェスにoverlayfastで重ねる。
- **`\![anim,add,base,ID]`**: 現ベースサーフェスをID番号のサーフェスに変更する。
- **`\![anim,add,move,x,y]`**: 現サーフェスをXY座標に移動して表示。
- **`\![anim,add,overlay,ID,x,y]`**: ID番号のサーフェスを現サーフェスにXY座標に移動して重ねる。
- **`\![anim,add,overlay,ID,x,y,表示時間,ID,x,y,表示時間,ID,x,y,表示時間...]`**: 重ねたサーフェスをアニメーションする。(時間はms)
- **`\![anim,add,overlay,ID,x,y,表示時間,ID,x,y,表示時間,ID,x,y,表示時間,アニメーションタイミング]`**: アニメーションタイミングにはrunonce、alwaysが指定できる。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/sakura-script/surface/index.md

---

## \![anim,stop,ID]

<!-- source: list/sakura-script/surface/bang-anim-stop-ID.md -->
**カテゴリ:** サーフェスコマンド

**分類:** さくらスクリプト

**対応:** CROW / SSP

### 書式

`\![anim,stop,ID]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `anim`
- `stop`
- `ID`

各要素の意味は「説明」を参照してください。

### 説明

ID番号のサーフェスアニメーションの再生を終了する(clearと同じ)。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/sakura-script/surface/index.md

---

## \![anim,add,text,x,y,横幅,縦幅,文字列,表示時間,r,g,b,文字サイズ,文字名]

<!-- source: list/sakura-script/surface/bang-anim-add-text-x-y-r-g-b.md -->
**カテゴリ:** サーフェスコマンド

**分類:** さくらスクリプト

**対応:** CROW

### 書式

`\![anim,add,text,x,y,横幅,縦幅,文字列,表示時間,r,g,b,文字サイズ,文字名]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `anim`
- `add`
- `text`
- `x`
- `y`
- `横幅`
- `縦幅`
- `文字列`
- `表示時間`
- `r`
- `g`
- `b`
- `文字サイズ`
- `文字名`

各要素の意味は「説明」を参照してください。

### 説明

サーフェス上にテキストを表示する。<br />
文字列までは必須。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/sakura-script/surface/index.md

---

## \__w[animation,ID]

<!-- source: list/sakura-script/surface/__w-animation-ID.md -->
**カテゴリ:** サーフェスコマンド

**分類:** さくらスクリプト

**対応:** SSP

### 書式

`\__w[animation,ID]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `animation`
- `ID`

各要素の意味は「説明」を参照してください。

### 説明

ID番号のアニメーションが完了するまで待機。

### 使用例

```sakurascript
\1\s[10]相方側をサーフェス10番に変更。\i[400]アニメーション400番とこの文章を同時に表示開始。\__w[animation,400]この文章はアニメーション400番の表示が終わるまで待ってから表示。
```

### 関連項目

- 目次: list/sakura-script/surface/index.md

---

## \![bind,カテゴリ名,パーツ名,数値]

<!-- source: list/sakura-script/surface/bang-bind.md -->
**カテゴリ:** サーフェスコマンド

**分類:** さくらスクリプト

**対応:** SSP / Ninix

### 書式

`\![bind,カテゴリ名,パーツ名,数値]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `bind`
- `カテゴリ名`
- `パーツ名`
- `数値`

各要素の意味は「説明」を参照してください。

### 説明

着せ替えパーツを着衣、脱衣する。<br />
数値部分は1で着衣、0で脱衣。<br />
パーツ名を空欄にするとカテゴリ単位の動作になる。<br />
数値欄を空欄または省略するとメニュー操作時のようにON/OFFの繰り返しとなる。<br />
スクリプト実行後、SHIORIイベントOnDressupChangedが通知され、その後にSHIORIイベントOnNotifyDressupInfoが通知される。

### 使用例

```sakurascript
\![bind,head,ribbon,1]本体側の着せ替えとして設定された、headカテゴリのribbonを装着。\1\![bind,arm,,0]相方側の着せ替えとして設定された、armカテゴリのパーツを全て解除。
```

### 関連項目

- 目次: list/sakura-script/surface/index.md

---

## \![bind-noevent,カテゴリ名,パーツ名,数値]

<!-- source: list/sakura-script/surface/bang-bind-noevent.md -->
**カテゴリ:** サーフェスコマンド

**分類:** さくらスクリプト

**対応:** SSP 2.8.23

### 書式

`\![bind-noevent,カテゴリ名,パーツ名,数値]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `bind-noevent`
- `カテゴリ名`
- `パーツ名`
- `数値`

各要素の意味は「説明」を参照してください。

### 説明

`\![bind]`と同様に着せ替えパーツを操作するが、イベントを発生させない。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/sakura-script/surface/index.md

---

## \![lock,repaint]

<!-- source: list/sakura-script/surface/bang-lock-repaint.md -->
**カテゴリ:** サーフェスコマンド

**分類:** さくらスクリプト

**対応:** Materia / SSP / Ninix

### 書式

`\![lock,repaint]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `lock`
- `repaint`

各要素の意味は「説明」を参照してください。

### 説明

`\![unlock,repaint]`が呼ばれるまで再描画を停止する。<br />
この停止処理はスクリプト終端で自動的に解除される。<br />
ただし、`\![lock,repaint,manual]`と指定すると、明示的にunlockするまで停止される\[2.5.16\]

### 使用例

```sakurascript
\s[0]\i[500]サーフェス0番のアニメーション500番を再生開始。\![lock,repaint]ここで、アニメーションの描画を停止。
```

### 関連項目

- 目次: list/sakura-script/surface/index.md

---

## \![unlock,repaint]

<!-- source: list/sakura-script/surface/bang-unlock-repaint.md -->
**カテゴリ:** サーフェスコマンド

**分類:** さくらスクリプト

**対応:** Materia / SSP / Ninix

### 書式

`\![unlock,repaint]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `unlock`
- `repaint`

各要素の意味は「説明」を参照してください。

### 説明

上記を解除する。

### 使用例

```sakurascript
\s[0]\i[500]サーフェス0番のアニメーション500番を再生開始。\![lock,repaint]ここで、アニメーションの描画を停止。\![unlock,repaint]ここで、停止中の描画を再開。アニメーションの再生自体は実行されているので、停止中に描画された分は表示されない。
```

### 関連項目

- 目次: list/sakura-script/surface/index.md

---

## \![set,alignmentondesktop,bottomまたはtop]

<!-- source: list/sakura-script/surface/bang-set-alignmentondesktop-bottom-top.md -->
**カテゴリ:** サーフェスコマンド

**分類:** さくらスクリプト

**対応:** Materia / SSP / CROW

### 書式

`\![set,alignmentondesktop,bottomまたはtop]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `set`
- `alignmentondesktop`
- `bottomまたはtop`

各要素の意味は「説明」を参照してください。

### 説明

現スコープ側サーフェスをデスクトップの指定方向の端に吸着。bottomでデスクトップ下部、topでデスクトップ上部。

ゴースト終了まで有効。

※SSPはalignment*to*desktopのほうも参照すること。

### 使用例

```sakurascript
\![set,alignmentondesktop,bottom]本体側がデスクトップ下部(タスクバーの上)にくっつく。
```

### 関連項目

- 目次: list/sakura-script/surface/index.md

---

## \![set,alignmenttodesktop,free]

<!-- source: list/sakura-script/surface/bang-set-alignmenttodesktop-free.md -->
**カテゴリ:** サーフェスコマンド

**分類:** さくらスクリプト

**対応:** SSP / CROW / Ninix

### 書式

`\![set,alignmenttodesktop,free]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `set`
- `alignmenttodesktop`
- `free`

各要素の意味は「説明」を参照してください。

### 説明

サーフェスを自由移動可能にする。

ゴースト終了まで有効。

### 使用例

```sakurascript
\![set,alignmenttodesktop,free]本体側がマウスドラッグで位置を自由に移動出来るようになる。
```

### 関連項目

- 目次: list/sakura-script/surface/index.md

---

## \![set,alignmenttodesktop,方向]

<!-- source: list/sakura-script/surface/bang-set-alignmenttodesktop.md -->
**カテゴリ:** サーフェスコマンド

**分類:** さくらスクリプト

**対応:** SSP / Ninix

### 書式

`\![set,alignmenttodesktop,方向]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `set`
- `alignmenttodesktop`
- `方向`

各要素の意味は「説明」を参照してください。

### 説明

現スコープ側サーフェスをデスクトップの指定した方向に吸着。方向は以下の方法が指定可能。

- **top**: 上部に吸着。
- **bottom**: 下部に吸着。
- **left**: 左部に吸着。
- **right**: 右部に吸着。
- **free**: 吸着なし。
- **osuwari,オプション,…**: \[SSP 2.9.33\] 他のウインドウ（前面のウインドウ・指定したウインドウ）や画面の矩形に追尾する（お座り）。オプションは`--名前=値`の形で、`--target=` `--origin=` `--target-origin=` `--x=` `--y=` `--interval=` `--xmove` `--ymove` `--noclip` `--area=` `--side=` `--margin=` `--zorder=`がある。すべて省略できる。詳しくは[`\![set,alignmenttodesktop,osuwari]`について](bang-set-alignmenttodesktop.note.md)。
- **default**: ゴーストのデフォルト設定に戻す。

上または下に吸着した場合、上下方向へのドラッグ移動ができなくなる。<br />
左または右に吸着した場合、左右方向へのドラッグ移動ができなくなる。

ゴースト終了まで有効。

※上記はalignment*on*desktopと書いても有効。

### 使用例

```sakurascript
\1\![set,alignmenttodesktop,top]相方側がデスクトップ上部にくっつく。\![set,alignmenttodesktop,default]相方側の吸着が標準設定に戻る。
```

```sakurascript
\0\![set,alignmenttodesktop,osuwari,--target=active,--target-origin=center.top,--xmove,--area=workarea,--side=bottom]前面のウインドウの上端の中央に腰かける（横にだけ動かせる）。座れないときは、ワークエリアの下端に座る。\![set,alignmenttodesktop,default]
```

### 関連項目

- [list/sakura-script/surface/bang-set-alignmenttodesktop.note.md](list/sakura-script/surface/bang-set-alignmenttodesktop.note.md)

- 目次: list/sakura-script/surface/index.md

---

## \![set,scaling,倍率]

<!-- source: list/sakura-script/surface/bang-set-scaling.md -->
**カテゴリ:** サーフェスコマンド

**分類:** さくらスクリプト

**対応:** SSP / CROW

### 書式

`\![set,scaling,倍率]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `set`
- `scaling`
- `倍率`

各要素の意味は「説明」を参照してください。

### 説明

サーフェスの倍率を変更する。

サーフェスの倍率を変更する。単位%。<br />
ユーザの設定する倍率を100％とした倍率。<br />
負数の指定が可能で、-100でその軸方向に反転する。

ゴースト終了まで有効。

### 使用例

```sakurascript
\![set,scaling,50]本体側のサーフェスの大きさが、50%になる。
```

### 関連項目

- 目次: list/sakura-script/surface/index.md

---

## \![set,scaling,横倍率,縦倍率]

<!-- source: list/sakura-script/surface/bang-set-scaling-2.md -->
**カテゴリ:** サーフェスコマンド

**分類:** さくらスクリプト

**対応:** SSP

### 書式

`\![set,scaling,横倍率,縦倍率]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `set`
- `scaling`
- `横倍率`
- `縦倍率`

各要素の意味は「説明」を参照してください。

### 説明

サーフェスの倍率を縦比・横比別それぞれに変更する。単位%。<br />
ユーザの設定する倍率を100％とした倍率。<br />
負数の指定が可能で、-100でその軸方向に反転する。

ゴースト終了まで有効。

### 使用例

```sakurascript
\![set,scaling,50,100]本体側のサーフェスの大きさが、横50%縦100%になる。
```

### 関連項目

- 目次: list/sakura-script/surface/index.md

---

## \![set,scaling,横倍率,縦倍率,オプション]

<!-- source: list/sakura-script/surface/bang-set-scaling-3.md -->
**カテゴリ:** サーフェスコマンド

**分類:** さくらスクリプト

**対応:** CROW / SSP 2.7.31

### 書式

`\![set,scaling,横倍率,縦倍率,オプション]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `set`
- `scaling`
- `横倍率`
- `縦倍率`
- `オプション`

各要素の意味は「説明」を参照してください。

### 説明

サーフェスの倍率を精密に変更する。倍率の単位は%。<br />
オプションにより、アニメーション時間の指定や、完了までの待機が可能である。

- --time=ミリ秒……アニメーション時間（ミリ秒）。省略時・負値は0（即時適用）。位置パラメータとしても指定可（後方互換）。
- --wait……アニメーション完了までスクリプト実行を待機する。省略時は非同期（即座に次の処理へ進む）。SSP 2.7.52以降。

### 使用例

```sakurascript
\![set,scaling,200,200,--time=2000]2秒かけて200%へ変化する（非同期）。
```

```sakurascript
\![set,scaling,200,200,--time=3000,--wait]3秒かけて200%へ変化する（完了まで待機）。
```

```sakurascript
\![set,scaling,100,100,--time=1000,--wait]1秒かけて等倍に戻す（完了まで待機）。
```

### 関連項目

- 目次: list/sakura-script/surface/index.md

---

## \![set,alpha,数値,オプション]

<!-- source: list/sakura-script/surface/bang-set-alpha.md -->
**カテゴリ:** サーフェスコマンド

**分類:** さくらスクリプト

**対応:** SSP

### 書式

`\![set,alpha,数値,オプション]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `set`
- `alpha`
- `数値`
- `オプション`

各要素の意味は「説明」を参照してください。

### 説明

現スコープ側サーフェスを0～100で透過度を変更する。0で完全透明、100で不透明。100超は100にクランプされる。負値は値変更なしの再描画のみ。<br />
オプションにより、アニメーション時間の指定や、完了までの待機が可能である。<br />
ゴースト終了まで有効。

- --time=ミリ秒……アニメーション時間（ミリ秒）。省略時・負値は0（即時適用）。位置パラメータとしても指定可（後方互換）。
- --wait……アニメーション完了までスクリプト実行を待機する。省略時は非同期（即座に次の処理へ進む）。SSP 2.7.52以降。

### 使用例

```sakurascript
\0\![set,alpha,0]本体側が透明になり見えなくなる。\1\![set,alpha,50]相方側がだいたい半透明になる。
```

```sakurascript
\![set,alpha,50,--time=1000]1秒かけて透過度50へ変化する（非同期）。
```

```sakurascript
\![set,alpha,50,--time=2000,--wait]2秒かけて透過度50へ変化する（完了まで待機）。
```

```sakurascript
\![set,alpha,100,--time=1000,--wait]1秒かけて不透明に戻す（完了まで待機）。
```

### 関連項目

- 目次: list/sakura-script/surface/index.md

---

## \![effect,プラグイン名,速度倍率,パラメータ]

<!-- source: list/sakura-script/surface/bang-effect.md -->
**カテゴリ:** サーフェスコマンド

**分類:** さくらスクリプト

**対応:** CROW

### 書式

`\![effect,プラグイン名,速度倍率,パラメータ]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `effect`
- `プラグイン名`
- `速度倍率`
- `パラメータ`

各要素の意味は「説明」を参照してください。

### 説明

サーフェスをプラグインにより変化させる。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/sakura-script/surface/index.md

---

## \![effect2,追加サーフェスID,プラグイン名,速度倍率,パラメータ]

<!-- source: list/sakura-script/surface/bang-effect2-ID.md -->
**カテゴリ:** サーフェスコマンド

**分類:** さくらスクリプト

**対応:** CROW

### 書式

`\![effect2,追加サーフェスID,プラグイン名,速度倍率,パラメータ]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `effect2`
- `追加サーフェスID`
- `プラグイン名`
- `速度倍率`
- `パラメータ`

各要素の意味は「説明」を参照してください。

### 説明

追加したサーフェスをプラグインにより変化させる。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/sakura-script/surface/index.md

---

## \![filter,プラグイン名,起動時間,パラメータ]

<!-- source: list/sakura-script/surface/bang-filter.md -->
**カテゴリ:** サーフェスコマンド

**分類:** さくらスクリプト

**対応:** CROW

### 書式

`\![filter,プラグイン名,起動時間,パラメータ]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `filter`
- `プラグイン名`
- `起動時間`
- `パラメータ`

各要素の意味は「説明」を参照してください。

### 説明

サーフェスを変化があるたびにプラグインにより変化させる。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/sakura-script/surface/index.md

---

## \![filter]

<!-- source: list/sakura-script/surface/bang-filter-2.md -->
**カテゴリ:** サーフェスコマンド

**分類:** さくらスクリプト

**対応:** CROW

### 書式

`\![filter]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `filter`

各要素の意味は「説明」を参照してください。

### 説明

上記を解除する。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/sakura-script/surface/index.md

---

## \4

<!-- source: list/sakura-script/surface/4.md -->
**カテゴリ:** サーフェスコマンド

**分類:** さくらスクリプト

**対応:** Materia / SSP / CROW / Ninix

### 書式

`\4`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

現スコープのキャラクターが本体側または相方側のキャラクターから離れる方向に一定距離移動。

### 使用例

```sakurascript
移動を実行。\4この文章は、本体側が別スコープと一定距離離れてから表示される。
```

### 関連項目

- 目次: list/sakura-script/surface/index.md

---

## \5

<!-- source: list/sakura-script/surface/5.md -->
**カテゴリ:** サーフェスコマンド

**分類:** さくらスクリプト

**対応:** Materia / SSP / CROW / Ninix

### 書式

`\5`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

現スコープのキャラクタが接触する距離まで移動。<br />
移動する必要がない場合は移動しない。

### 使用例

```sakurascript
\1相方側にスコープを設定。\5この文章は相方側が別スコープと隣り合う位置まで移動してから表示される。
```

### 関連項目

- 目次: list/sakura-script/surface/index.md

---

## \![move]

<!-- source: list/sakura-script/surface/bang-move.md -->
**カテゴリ:** サーフェスコマンド

**分類:** さくらスクリプト

**対応:** SSP / CROW

### 書式

`\![move]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `move`

各要素の意味は「説明」を参照してください。

### 説明

指定座標まで移動。[※下記参照](bang-moveasync.note.md)

`--event=`（`--async=`も同じ意味）でIDを付けると、移動の終わり（完了・中断）・位置・残りの移動量・経過時間を[OnMoveComplete](../../shiori-event/surface/OnMoveComplete.md)で受け取れる。\[2.9.45\]

### 使用例

```sakurascript
\![move,--X=80,--Y=-400,--time=2500,--base=screen,--base-offset=left.bottom,--move-offset=left.top]本体側が、画面の左下(screen,left.bottom)から数えて、右方向に80pixel上方向に400pixelの座標に、サーフェスの左上ピクセルを合わせた位置(left.top)へ、2.5秒かけて移動する。
```

### 関連項目

- [list/sakura-script/surface/bang-moveasync.note.md](list/sakura-script/surface/bang-moveasync.note.md)
- [list/shiori-event/surface/OnMoveComplete.md](list/shiori-event/surface/OnMoveComplete.md)

- 目次: list/sakura-script/surface/index.md

---

## \![moveasync]

<!-- source: list/sakura-script/surface/bang-moveasync.md -->
**カテゴリ:** サーフェスコマンド

**分類:** さくらスクリプト

**対応:** SSP

### 書式

`\![moveasync]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `moveasync`

各要素の意味は「説明」を参照してください。

### 説明

指定座標まで非同期移動。[※下記参照](bang-moveasync.note.md)

`\![moveasync]`は、動作途中に`\![moveasync,cancel]`で停止することができる。停止した位置と残りの移動量は、`--event=`で指定すれば[OnMoveComplete](../../shiori-event/surface/OnMoveComplete.md)で受け取れる。\[2.9.45\]

### 使用例

```sakurascript
\1\![moveasync,--X=-175,--Y=200,--time=5000,--base=screen,--base-offset=right.top,--move-offset=right.bottom]相方側が、現在表示されているモニタの右上(screen,right.top)から数えて、左方向に175pixel下方向に400pixelの座標に、サーフェスの右下ピクセルを合わせた位置(right.bottom)へ、5秒で移動しようとする。
```

```sakurascript
\1\![moveasync,--X=-175,--Y=200,--time=5000,--base=screen,--base-offset=right.top,--move-offset=right.bottom]相方側が移動開始。\![moveasync,cancel]ここで移動キャンセル。移動中に、別のイベントが発生しその中でキャンセルのさくらスクリプトが実行された場合も、移動をキャンセルできる。ダブルクリックすると移動を中断する、という演出などに使える。
```

### 関連項目

- [list/sakura-script/surface/bang-moveasync.note.md](list/sakura-script/surface/bang-moveasync.note.md)
- [list/shiori-event/surface/OnMoveComplete.md](list/shiori-event/surface/OnMoveComplete.md)

- 目次: list/sakura-script/surface/index.md

---

## \![set,position,x,y,スコープID]

<!-- source: list/sakura-script/surface/bang-set-position-x-y-ID.md -->
**カテゴリ:** サーフェスコマンド

**分類:** さくらスクリプト

**対応:** CROW

### 書式

`\![set,position,x,y,スコープID]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `set`
- `position`
- `x`
- `y`
- `スコープID`

各要素の意味は「説明」を参照してください。

### 説明

指定スコープをXY座標に固定する。(ドラッグ等を不可能にする)

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/sakura-script/surface/index.md

---

## \![reset,position]

<!-- source: list/sakura-script/surface/bang-reset-position.md -->
**カテゴリ:** サーフェスコマンド

**分類:** さくらスクリプト

**対応:** CROW

### 書式

`\![reset,position]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `reset`
- `position`

各要素の意味は「説明」を参照してください。

### 説明

上記を解除する。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/sakura-script/surface/index.md

---

## \![set,zorder,スコープID,スコープID,...]

<!-- source: list/sakura-script/surface/bang-set-zorder-ID-ID.md -->
**カテゴリ:** サーフェスコマンド

**分類:** さくらスクリプト

**対応:** SSP 2.3.77/2.7.34(s,b記法)/2.9.35(front,back記法)

### 書式

`\![set,zorder,スコープID,スコープID,...]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `set`
- `zorder`
- `スコープID`
- `スコープID`
- `...`

各要素の意味は「説明」を参照してください。

### 説明

指定スコープのウインドウを左側から順に手前側に配置する。<br />
例：`\![set,zorder,1,0]`と指定すると、必ず`\1`が`\0`ウインドウより手前に表示される。

バルーンもあわせたZ順制御をしたい場合は、以下の例に従うこと。<br />
例：`\![set,zorder,balloon1,surface1,balloon0,surface0]`<br />
例(省略記法)：!\[set,zorder,b1,s1,b0,s0\]<br />
これを指定すると、`\1`のバルーン - `\1`の立ち絵 - `\0`のバルーン - `\0`の立ち絵、の順に厳密に制御される。

それぞれスコープIDの違うタグを複数回実行すると、複数のグループが作れる。<br />
例：`\![set,zorder,1,0]` `\![set,zorder,3,2]` と実行すると、`\1`が`\0`より前、`\p[3]`が`\p[2]`より前に表示される。<br />
バルーンもあわせた記法の場合も同じ。

指定できるスコープIDの数に制限はないが、大量に指定するとちょっと重くなるので、2～3個程度が望ましい。<br />
すでにペアにしたスコープIDを含むタグを実行するとエラーとなる。組み合わせを変える場合は`\![reset]`タグを使ってからやり直すこと。

特定のキャラクターだけを最前面・最背面に置きたい場合は、スコープIDの前に`front`または`back`を付ける。キャラクターが多いゴーストで、全員を列挙せずに済む。<br />
例：`\![set,zorder,front,0]`と指定すると、`\0`が他のすべてのキャラクターより手前に表示される。<br />
例：`\![set,zorder,back,3]`と指定すると、`\p[3]`が他のすべてのキャラクターより奥に表示される。<br />
複数のスコープIDを書いた場合は、書いた順に手前から並ぶ。`front`と`back`は続けて書ける。<br />
例：`\![set,zorder,front,1,0,back,3,2]`と指定すると、手前から`\1`、`\0`、(それ以外のキャラクター)、`\p[3]`、`\p[2]`の順になる。

`front`または`back`を指定すると、それ以外のキャラクターは、スコープIDが小さいものほど手前になる順に並ぶ。<br />
`front`と`back`は、それぞれ複数回に分けて実行してもよい。実行した順に、それぞれの末尾へ追加される。すでに指定したスコープIDをもう一度指定し直すと、その位置へ移る。前面と背面の両方に指定することはできず、後から指定したほうになる。<br />
バルーンはスコープIDだけを並べる記法と同じく、いちばん手前のキャラクターより手前に並ぶ。<br />
`front`・`back`は、スコープIDだけを並べる記法やs,b記法と併用できない。後から実行したほうの記法に切り替わり、前の指定は捨てられる。

ゴースト終了まで有効。

### 使用例

```sakurascript
\![set,zorder,1,0]相方側が、必ず本体側の手前に表示される。
```

### 関連項目

- 目次: list/sakura-script/surface/index.md

---

## \![reset,zorder]

<!-- source: list/sakura-script/surface/bang-reset-zorder.md -->
**カテゴリ:** サーフェスコマンド

**分類:** さくらスクリプト

**対応:** SSP 2.3.77

### 書式

`\![reset,zorder]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `reset`
- `zorder`

各要素の意味は「説明」を参照してください。

### 説明

上記指定を解除し、descriptであらかじめ指定された分にリセットする。

### 使用例

```sakurascript
\![reset,zorder]ウインドウの表示を解除する。ユーザが最後に操作したものが最も手前に表示される。
```

### 関連項目

- 目次: list/sakura-script/surface/index.md

---

## \![set,sticky-window,スコープID,スコープID,...]

<!-- source: list/sakura-script/surface/bang-set-sticky-window-ID-ID.md -->
**カテゴリ:** サーフェスコマンド

**分類:** さくらスクリプト

**対応:** SSP 2.3.77

### 書式

`\![set,sticky-window,スコープID,スコープID,...]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `set`
- `sticky-window`
- `スコープID`
- `スコープID`
- `...`

各要素の意味は「説明」を参照してください。

### 説明

指定スコープのウインドウをドラッグ中やmoveタグを実行中にセットで動くようにする。<br />
例えば1,0と指定すると、マウスのドラッグ移動などを実行した時、`\0`(相方側)と`\1`(本体側)ウインドウがセットで移動するようになる。

それぞれスコープIDの違うタグを複数回実行すると、複数のグループが作れる。<br />
例：`\![set,sticky-window,1,0]` `\![set,sticky-window,3,2]` と実行すると、`\1`と`\0`がセット、`\p[3]`と`\p[2]`がセットになる。

指定できるスコープIDの数に制限はないが、大量に指定すると**ずいぶん**重くなるので、2～3個程度が望ましい。<br />
すでにペアにしたスコープIDを含むタグを実行するとエラーとなる。組み合わせを変える場合は`\![reset]`タグを使ってからやり直すこと。

`\![set,alignmenttodesktop]`などでウインドウ位置に制限がある場合は、その制限が優先され、X,Yのうち自由に動かせるものだけが追従する。<br />
`\![move]`タグでグループ化したウインドウ内の1つを動かした場合でも、他のウインドウも追従する。<br />
ただし、moveタグの --option=ignore-sticky-window で単独移動可能になる。

ゴースト終了まで有効。

### 使用例

```sakurascript
\![set,sticky-window,1,0]相方側が、本体側とセットで動く。
```

```sakurascript
\![set,sticky-window,0,1,2]本体側と相方側と3人目がセットで動く。
```

```sakurascript
\1\![move,40,100,0,0,left.top,left.top]相方側の左上を、本体側の左上に合わせた後、右へ40pixel下へ100pixel移動させる。\![set,sticky-window,1,0]その状態で、相方側と本体側をセットで動くようにする。
```

### 関連項目

- 目次: list/sakura-script/surface/index.md

---

## \![reset,sticky-window]

<!-- source: list/sakura-script/surface/bang-reset-sticky-window.md -->
**カテゴリ:** サーフェスコマンド

**分類:** さくらスクリプト

**対応:** SSP 2.3.77

### 書式

`\![reset,sticky-window]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `reset`
- `sticky-window`

各要素の意味は「説明」を参照してください。

### 説明

上記指定を解除し、descriptであらかじめ指定された分にリセットする。

### 使用例

```sakurascript
\![reset,sticky-window]セットで動く設定を解除する。これ以降、ドラッグ移動時など個別に移動するようになる。
```

### 関連項目

- 目次: list/sakura-script/surface/index.md

---

## \![execute,resetwindowpos]

<!-- source: list/sakura-script/surface/bang-execute-resetwindowpos.md -->
**カテゴリ:** サーフェスコマンド

**分類:** さくらスクリプト

**対応:** SSP 2.7 RC1

### 書式

`\![execute,resetwindowpos]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `execute`
- `resetwindowpos`

各要素の意味は「説明」を参照してください。

### 説明

各ウインドウの位置を初期位置に戻す。メニューの「シェル位置初期化」と同じ働きをする。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/sakura-script/surface/index.md

---

## \bID番号

<!-- source: list/sakura-script/balloon-text/bID.md -->
**カテゴリ:** バルーン、テキストコマンド

**分類:** さくらスクリプト

**対応:** Materia / SSP / CROW / Ninix

### 書式

`\bID番号`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

現スコープ側のバルーンをID番号のバルーンに変更する。<br />
この場合0～9のみ使用可能。<br />
奇数はキャラクターの右側に表示するためのバルーンのために予約されているため、使えるIDは0または偶数のみ。

### 使用例

```sakurascript
\b2本体側のトークをバルーン2番に表示する。バルーンによって実装状況は異なり、バルーン2番が存在しない場合もある。SSP同梱バルーン「SSPデフォルト+」では、本体側バルーン2番は表示文字数の多い大きなバルーンとなるが、サイズの決まりはないため、これを使う際は推奨バルーンを指定する・専用バルーンを同梱するなどが必要。
```

### 関連項目

- 目次: list/sakura-script/balloon-text/index.md

---

## \b[ID番号]

<!-- source: list/sakura-script/balloon-text/b-ID.md -->
**カテゴリ:** バルーン、テキストコマンド

**分類:** さくらスクリプト

**対応:** Materia / SSP / CROW / Ninix

### 書式

`\b[ID番号]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `ID番号`

各要素の意味は「説明」を参照してください。

### 説明

現スコープ側のバルーンをID番号のバルーンに変更する。<br />
奇数はキャラクターの右側に表示するためのバルーンのために予約されているため、使えるIDは0または偶数のみ。<br />
`\b[-1]`でバルーンを非表示。

SSP 2.6.34より、 `\b[ID1,--fallback=ID2,--fallback=ID3]` のように記述すると、ID1がないときはID2、それもないときはID3、という挙動になる。

### 使用例

```sakurascript
\b[2]本体側のトークをバルーン2番に表示する。バルーンによって実装状況は異なり、バルーン2番が存在しない場合もある。SSP同梱バルーン「SSPデフォルト+」では、本体側バルーン2番は表示文字数の多い大きなバルーンとなるが、サイズの決まりはないため、これを使う際は推奨バルーンを指定する・専用バルーンを同梱するなどが必要。
```

### 関連項目

- 目次: list/sakura-script/balloon-text/index.md

---

## \_b[ファイルパス,x,y]

<!-- source: list/sakura-script/balloon-text/_b-x-y.md -->
**カテゴリ:** バルーン、テキストコマンド

**分類:** さくらスクリプト

**対応:** Materia / SSP / CROW / Ninix

### 書式

`\_b[ファイルパス,x,y]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `ファイルパス`
- `x`
- `y`

各要素の意味は「説明」を参照してください。

### 説明

画像をバルーンのXY座標に貼り付ける。画像は文字の下に表示される。<br />
左上ピクセルの色が透過色となる。<br />
\[実行したゴーストのフォルダ\]/ghost/masterが基準のフォルダとなる。<br />
※SSPのみファイル名の代わりにbase64エンコードやexe/dllのリソースを画像として指定可能、[※下記参照](note-1.md#補足)。<br />
※SSPのみ画像URLを指定可能。<br />
※SSPのみプラグインフォルダ内のファイルも探索する。

### 使用例

```sakurascript
\_b[image\test.png,50,100]本体側バルーンに、[実行したゴーストのフォルダ]/ghost/master/imageフォルダにあるtest.pngを左上のpixelを透過色として、バルーン内座標X:50,Y:100に表示する。
```

### 関連項目

- [list/sakura-script/balloon-text/note-1.md](list/sakura-script/balloon-text/note-1.md)

- 目次: list/sakura-script/balloon-text/index.md

---

## \_b[ファイルパス,x,y,opaque]

<!-- source: list/sakura-script/balloon-text/_b-x-y-opaque.md -->
**カテゴリ:** バルーン、テキストコマンド

**分類:** さくらスクリプト

**対応:** SSP

### 書式

`\_b[ファイルパス,x,y,opaque]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `ファイルパス`
- `x`
- `y`
- `opaque`

各要素の意味は「説明」を参照してください。

### 説明

画像をバルーンのXY座標に貼り付ける。画像は文字の下に表示される。<br />
左上の色を透過しないで表示する。<br />
\[実行したゴーストのフォルダ\]/ghost/masterが基準のフォルダとなる。<br />
※ファイル名の代わりにbase64エンコードやexe/dllのリソースを画像として指定可能、[※下記参照](note-1.md#補足)。

### 使用例

```sakurascript
\_b[..\..\shell\master\surface0.png,0,15,opaque]本体側バルーンに、[実行したゴーストのフォルダ]/shell\masterフォルダにあるsurface0.pngを、バルーン内座標X:0,Y:15に、透過せずに表示する。
```

### 関連項目

- [list/sakura-script/balloon-text/note-1.md](list/sakura-script/balloon-text/note-1.md)

- 目次: list/sakura-script/balloon-text/index.md

---

## \_b\ファイルパス,x,y,[オプション,オプション...\]

<!-- source: list/sakura-script/balloon-text/_b-x-y-2.md -->
**カテゴリ:** バルーン、テキストコマンド

**分類:** さくらスクリプト

**対応:** SSP

### 書式

`\_b\ファイルパス,x,y,[オプション,オプション...\]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `オプション`
- `オプション...\`

各要素の意味は「説明」を参照してください。

### 説明

画像をバルーンのXY座標に貼り付ける。<br />
\[実行したゴーストのフォルダ\]/ghost/masterが基準のフォルダとなる。<br />
※ファイル名の代わりにbase64エンコードやexe/dllのリソースを画像として指定可能、[※下記参照](note-1.md#補足)。

指定できるオプションについては[※下記参照](note-1.md#_bファイルパスについて)。

### 使用例

```sakurascript
\_b[test.png,10,20,--option=use_self_alpha,--clipping=100 30 150 90,--option=foreground]本体側バルーンに、[実行したゴーストのフォルダ]/ghost/masterフォルダにあるtest.pngを、バルーン内座標X:10,Y:20に、ファイルの透過情報付きpngとして、画像の横100～150pixel縦30～90pixelの範囲を、バルーンの文字の上に表示する。
```

### 関連項目

- [list/sakura-script/balloon-text/note-1.md](list/sakura-script/balloon-text/note-1.md)

- 目次: list/sakura-script/balloon-text/index.md

---

## \_b[ファイルパス,inline]

<!-- source: list/sakura-script/balloon-text/_b-inline.md -->
**カテゴリ:** バルーン、テキストコマンド

**分類:** さくらスクリプト

**対応:** SSP / Ninix

### 書式

`\_b[ファイルパス,inline]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `ファイルパス`
- `inline`

各要素の意味は「説明」を参照してください。

### 説明

バルーンのテキスト行内に1文字分扱いとして画像を貼り付ける。<br />
\[実行したゴーストのフォルダ\]/ghost/masterが基準のフォルダとなる。<br />
※ファイル名の代わりにbase64エンコードやexe/dllのリソースを画像として指定可能、[※下記参照](note-1.md#補足)。

### 使用例

```sakurascript
本体側バルーンに、[実行したゴーストのフォルダ]/ghost/masterフォルダにあるtest.png\_b[test.png,inline]を、現在のバルーン内の文字表示位置に、左上のドットを透過色として、表示する。
```

### 関連項目

- [list/sakura-script/balloon-text/note-1.md](list/sakura-script/balloon-text/note-1.md)

- 目次: list/sakura-script/balloon-text/index.md

---

## \_b[ファイルパス,inline,opaque]

<!-- source: list/sakura-script/balloon-text/_b-inline-opaque.md -->
**カテゴリ:** バルーン、テキストコマンド

**分類:** さくらスクリプト

**対応:** SSP

### 書式

`\_b[ファイルパス,inline,opaque]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `ファイルパス`
- `inline`
- `opaque`

各要素の意味は「説明」を参照してください。

### 説明

バルーンのテキスト行内に1文字分扱いとして画像を貼り付ける。<br />
左上の色を透過しないで表示する。<br />
\[実行したゴーストのフォルダ\]/ghost/masterが基準のフォルダとなる。<br />
※ファイル名の代わりにbase64エンコードやexe/dllのリソースを画像として指定可能、[※下記参照](note-1.md#補足)。

### 使用例

```sakurascript
本体側バルーンに、\_b["data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAABAAAAAOCAIAAACpTQvdAAAAl0lEQVR42oVSCQ7AIAiDl6MvZyCMQ122JQSh5agiM0P/JmL4dGQxCIEjruSd6QRBE7D86nRCibMTTvScQPTazsEBfgaECUoQHAyfzXytLbMtTutQOdZhQ2uHc4dNlssOTrBWr40q2tNsXTq186myikUCsJYuU1bV81g2TJUs7bm8WC8fmKtKXC4O/1XaCVeVYmL6eIsRfwDNfLdu1l4zPAAAAABJRU5ErkJggg==",inline,opaque]文字と同じ扱いとして、base64エンコード(文字列化)した画像データを、透過せずに表示する。
```

### 関連項目

- [list/sakura-script/balloon-text/note-1.md](list/sakura-script/balloon-text/note-1.md)

- 目次: list/sakura-script/balloon-text/index.md

---

## \_b\ファイルパス,inline,[オプション,オプション...\]

<!-- source: list/sakura-script/balloon-text/_b-inline-2.md -->
**カテゴリ:** バルーン、テキストコマンド

**分類:** さくらスクリプト

**対応:** SSP

### 書式

`\_b\ファイルパス,inline,[オプション,オプション...\]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `オプション`
- `オプション...\`

各要素の意味は「説明」を参照してください。

### 説明

バルーンのテキスト行内に1文字分扱いとして画像を貼り付ける。<br />
\[実行したゴーストのフォルダ\]/ghost/masterが基準のフォルダとなる。<br />
※ファイル名の代わりにbase64エンコードやexe/dllのリソースを画像として指定可能、[※下記参照](note-1.md#補足)。

指定できるオプションについては[※下記参照](note-1.md#_bファイルパスについて)。

### 使用例

```sakurascript
本体側バルーンに、[実行したゴーストのフォルダ]/ghost/masterフォルダにあるtest.png\_b[test.png,inline,--option=use_self_alpha,--clipping=100 30 150 90]を、文字扱い、ファイルの透過情報付きpngとして、画像の横100～150pixel縦30～90pixelの範囲を表示する。
```

### 関連項目

- [list/sakura-script/balloon-text/note-1.md](list/sakura-script/balloon-text/note-1.md)

- 目次: list/sakura-script/balloon-text/index.md

---

## \n

<!-- source: list/sakura-script/balloon-text/n.md -->
**カテゴリ:** バルーン、テキストコマンド

**分類:** さくらスクリプト

**対応:** Materia / SSP / CROW / Ninix

### 書式

`\n`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

バルーン内の文字を改行。

### 使用例

```sakurascript
文章が\n改行されて表示される。
```

### 関連項目

- 目次: list/sakura-script/balloon-text/index.md

---

## \n[half]

<!-- source: list/sakura-script/balloon-text/n-half.md -->
**カテゴリ:** バルーン、テキストコマンド

**分類:** さくらスクリプト

**対応:** Materia / SSP / CROW / Ninix

### 書式

`\n[half]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `half`

各要素の意味は「説明」を参照してください。

### 説明

通常の半分の高さで改行。

### 使用例

```sakurascript
文章が\n[half]半行改行されて表示される。\n\n[half]1行半の改行をすることで段落のような表現が出来る。
```

### 関連項目

- 目次: list/sakura-script/balloon-text/index.md

---

## \n[パーセント]

<!-- source: list/sakura-script/balloon-text/n-2.md -->
**カテゴリ:** バルーン、テキストコマンド

**分類:** さくらスクリプト

**対応:** SSP / CROW

### 書式

`\n[パーセント]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `パーセント`

各要素の意味は「説明」を参照してください。

### 説明

通常のパーセント分改行する。負の値を指定すると戻る　※SSP 2.3.97より。

### 使用例

```sakurascript
文章が\n[150]1行半改行されて表示される。
```

```sakurascript
文章が\n[-250]2行半分戻る。
```

### 関連項目

- 目次: list/sakura-script/balloon-text/index.md

---

## \_n

<!-- source: list/sakura-script/balloon-text/_n.md -->
**カテゴリ:** バルーン、テキストコマンド

**分類:** さくらスクリプト

**対応:** Materia / SSP

### 書式

`\_n`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

次の`\_n`がくるまで自動改行されない。

### 使用例

```sakurascript
\_nここに書かれた文章は改行されない。バルーンの表示領域を超えた場合は、表示されない。\_n
```

### 関連項目

- 目次: list/sakura-script/balloon-text/index.md

---

## \c

<!-- source: list/sakura-script/balloon-text/c.md -->
**カテゴリ:** バルーン、テキストコマンド

**分類:** さくらスクリプト

**対応:** Materia / SSP / CROW / Ninix

### 書式

`\c`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

現スコープ側のバルーン内の文字をクリア。

### 使用例

```sakurascript
\1相方側に文章表示。\0本体側に文章表示。現スコープのバルーン内の表示を全て消す。\cその後、左上(初期位置)から表示する。
```

### 関連項目

- 目次: list/sakura-script/balloon-text/index.md

---

## \c[char,数値]

<!-- source: list/sakura-script/balloon-text/c-char.md -->
**カテゴリ:** バルーン、テキストコマンド

**分類:** さくらスクリプト

**対応:** SSP

### 書式

`\c[char,数値]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `char`
- `数値`

各要素の意味は「説明」を参照してください。

### 説明

現スコープ側のカーソル位置から指定文字数をクリア。クリアされる文字は、バルーン表示位置に関係なく、スクリプト内の出現順が参照される。`\_b[ファイルパス,inline]`で貼り付けた画像は1文字扱いとなりクリアされる。

### 使用例

```sakurascript
トークを3文字削除\c[char,3]削除終了。
```

### 関連項目

- 目次: list/sakura-script/balloon-text/index.md

---

## \c[char,数値,開始位置]

<!-- source: list/sakura-script/balloon-text/c-char-2.md -->
**カテゴリ:** バルーン、テキストコマンド

**分類:** さくらスクリプト

**対応:** SSP

### 書式

`\c[char,数値,開始位置]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `char`
- `数値`
- `開始位置`

各要素の意味は「説明」を参照してください。

### 説明

現スコープ側の指定位置から指定文字数をクリア。開始位置は0オリジン(1文字目なら0、2文字目なら1)。クリアされる文字の判定は`\c[char,数値]`と同じ。

### 使用例

```sakurascript
トークの5文字目から、3文字削除\c[char,3,4]削除終了。
```

### 関連項目

- 目次: list/sakura-script/balloon-text/index.md

---

## \c[line,数値]

<!-- source: list/sakura-script/balloon-text/c-line.md -->
**カテゴリ:** バルーン、テキストコマンド

**分類:** さくらスクリプト

**対応:** SSP

### 書式

`\c[line,数値]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `line`
- `数値`

各要素の意味は「説明」を参照してください。

### 説明

現スコープ側の、バルーンのカーソル位置から指定行数をクリア。<br />
トークを`\_l[x,y]`,`\n`,`\n[half]`,`\n[パーセント]`で分割したものが「行」の扱い。ただし、`\n\n`など、`\_l[x,y]`以外で分割された内容のないものは行とみなされない。<br />
`\c[char,数値]`と同様に、スクリプト内の出現順が参照される。

### 使用例

```sakurascript
トークを1行削除。\nこの行が削除される。\c[line,1]削除終了。\nこの行は削除される。\n\n\n\n\n\c[line,1]削除終了。\nこの行は削除されない。\_l[0,0]\c[line,1]削除終了。
```

### 関連項目

- 目次: list/sakura-script/balloon-text/index.md

---

## \c[line,数値,開始位置]

<!-- source: list/sakura-script/balloon-text/c-line-2.md -->
**カテゴリ:** バルーン、テキストコマンド

**分類:** さくらスクリプト

**対応:** SSP

### 書式

`\c[line,数値,開始位置]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `line`
- `数値`
- `開始位置`

各要素の意味は「説明」を参照してください。

### 説明

現スコープ側の開始位置(行数)から、指定行数をクリア。開始位置は0オリジン(1行目なら0、2行目なら1)。クリアされる行の判定は`\c[line,数値]`と同じ。

### 使用例

```sakurascript
トークを3行目から、\n1行削除。\nこの部分が\_l[,]削除される。\c[line,1,2]削除終了。
```

### 関連項目

- 目次: list/sakura-script/balloon-text/index.md

---

## \_l[x,y]

<!-- source: list/sakura-script/balloon-text/_l-x-y.md -->
**カテゴリ:** バルーン、テキストコマンド

**分類:** さくらスクリプト

**対応:** Materia / SSP / CROW / Ninix

### 書式

`\_l[x,y]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `x`
- `y`

各要素の意味は「説明」を参照してください。

### 説明

現スコープ側のカーソル位置をXYの座標に移動する。X,Yについては、以下の定義方法が可能である。<br />
`\_l`実行直後には、トラブル防止のため行揃えが左揃えにリセットされる点に注意。必要に応じて再度指定しなおすこと。

- **数値**: バルーンの文字描画開始点（[origin](../../../descript/balloon/descript-txt/origin.x.md)の位置。横書きでは文字描画範囲の左上）からのピクセル単位座標
- **(省略)**: 移動しない。X,Y両方ともに省略すると無効果。
- **centerx / centery**: Xにcenterx、Yにcenteryと書くと、バルーン画像の中央（幅／高さの半分）に移動する。これだけは文字描画開始点ではなくバルーン画像そのものが基準。
- **XXem**: 後ろにemとつけると、文字高さを基準とした座標指定となる。1em＝タグを書いた時点での文字高さ。小数点指定可能。
- **XXlh**: 後ろにlhとつけると、行高さを基準とした座標指定となる。1lh＝1em＋行間 小数点指定可能。
- **XX%**: 後ろに%とつけると、文字高さを基準とした座標指定となる。100%＝タグを書いた時点での文字高さ。小数点指定可能。
- **@XX**: 現在の文字描画位置からの相対座標となる。Xがマイナス値だと左、Yがマイナス値だと上。emや%指定との共存可能。

[縦書きバルーン](../../../descript/balloon/descript-txt/vertical.md)でも座標軸はバルーン画像そのままで、Xは右方向・Yは下方向が正。<br />
ただし文字描画開始点が文字描画範囲の*右上*になり、そこから左へ向かって列が進むため、次の列へ移るにはXにマイナス値を指定することになる。Yは字送り方向（上から下）なので横書きと同じ感覚で使える。<br />
例えば`\_l[@-1lh,0]`で「1列ぶん左の列の先頭へ」（横書きの`\_l[0,@1lh]`にあたる）、`\_l[,@1em]`で「字送りを1文字ぶん進める」となる。

### 使用例

```sakurascript
\_l[30,5em]「座標X=30pixel、座標Y=5文字分高さ」に表示。\_l[@-1650%,100]「座標X=最後の文字から文字高さ1650%分左、座標Y=100pixel」に表示。\_l[,@-100]「座標X=変更なし、座標Y=最後の文字から100pixel上」に表示。
```

### 関連項目

- [descript/balloon/descript-txt/origin.x.md](descript/balloon/descript-txt/origin.x.md)
- [descript/balloon/descript-txt/vertical.md](descript/balloon/descript-txt/vertical.md)

- 目次: list/sakura-script/balloon-text/index.md

---

## \C

<!-- source: list/sakura-script/balloon-text/C-2.md -->
**カテゴリ:** バルーン、テキストコマンド

**分類:** さくらスクリプト

**対応:** SSP / Ninix

### 書式

`\C`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

先頭に記述すると直前に表示したバルーンのテキストに追記をする。スコープは0番(`\0`)に戻る。

### 使用例

```sakurascript
\Cこの文章は前回のトークの後ろに追記される。スコープも前回の最後の状態が反映されるので注意。
```

### 関連項目

- 目次: list/sakura-script/balloon-text/index.md

---

## \![set,autoscroll,disable]

<!-- source: list/sakura-script/balloon-text/bang-set-autoscroll-disable.md -->
**カテゴリ:** バルーン、テキストコマンド

**分類:** さくらスクリプト

**対応:** Materia / SSP / Ninix

### 書式

`\![set,autoscroll,disable]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `set`
- `autoscroll`
- `disable`

各要素の意味は「説明」を参照してください。

### 説明

バルーンの自動スクロールを停止する。手動でのスクロールは可能。

### 使用例

```sakurascript
\![set,autoscroll,disable]スクロールロック。\n[5000]ロック中はこの文字は見えない。
```

### 関連項目

- 目次: list/sakura-script/balloon-text/index.md

---

## \![set,autoscroll,enable]

<!-- source: list/sakura-script/balloon-text/bang-set-autoscroll-enable.md -->
**カテゴリ:** バルーン、テキストコマンド

**分類:** さくらスクリプト

**対応:** Materia / SSP / Ninix

### 書式

`\![set,autoscroll,enable]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `set`
- `autoscroll`
- `enable`

各要素の意味は「説明」を参照してください。

### 説明

上記を解除する。

### 使用例

```sakurascript
\![set,autoscroll,disable]スクロールロック。\n[5000]ロック中はこの文字は見えない。\![set,autoscroll,enable]スクロール解除。
```

### 関連項目

- 目次: list/sakura-script/balloon-text/index.md

---

## \![set,balloonoffset,x,y]

<!-- source: list/sakura-script/balloon-text/bang-set-balloonoffset-x-y.md -->
**カテゴリ:** バルーン、テキストコマンド

**分類:** さくらスクリプト

**対応:** SSP / Ninix

### 書式

`\![set,balloonoffset,x,y]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `set`
- `balloonoffset`
- `x`
- `y`

各要素の意味は「説明」を参照してください。

### 説明

バルーンのオフセット値をXY座標に変更。この値にユーザーがバルーンドラッグ移動で決定した座標が加算され、バルーン表示座標が決まる。<br />
通常に数値を指定すればdescript.txtのデフォルトのoffset値は無視されるが、頭に@をつけるとdescript.txtやsurfaces.txt内のオフセット値からの相対座標指定となる。

### 使用例

```sakurascript
\![set,balloonoffset,100,-50]バルーン位置の基準点をX:100,Y:-50に移動。
```

```sakurascript
\![set,balloonoffset,@100,@-50]バルーン位置の基準点をdescript.txtやsurfaces.txtの指定プラスX:100,Y:-50(相対座標)に移動。
```

### 関連項目

- 目次: list/sakura-script/balloon-text/index.md

---

## \![set,balloonalign,ID]

<!-- source: list/sakura-script/balloon-text/bang-set-balloonalign-ID.md -->
**カテゴリ:** バルーン、テキストコマンド

**分類:** さくらスクリプト

**対応:** SSP

### 書式

`\![set,balloonalign,ID]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `set`
- `balloonalign`
- `ID`

各要素の意味は「説明」を参照してください。

### 説明

バルーンを下記IDの表示方向へ切り替える。IDは以下の方法が定義可能である。<br />
下記の位置を基準に、[シェルのdescript.txtのballoon.offsetx及びballoon.offsetyの値](../../../descript/shell/descript-txt/sakura.balloon.offsetx.md)、[surfaces.txtのballoon.offsetx及びballoon.offsetyの値](../../../descript/shell-surfaces/surface-brace/sakura.balloon.offsetx.md)が反映される。初期値none。

ゴースト終了まで有効。

- **left**: シェルの左上座標に、バルーンの右上座標が接する。
- **center**: シェルの中央上座標に、バルーンの中央下座標が接する。
- **top**: centerと同じ。
- **right**: シェルの右上座標に、バルーンの左上座標が接する。
- **bottom**: シェルの中央下座標に、バルーンの中央上座標が接する。
- **none**: 座標によってleftとrightが入れ替わる。シェルのドラッグ移動後、バルーンが見切れる場合、スイッチする。
- **上記以外**: noneと同じ。

方向ごとに違うオフセット値を使わせることもできる。 left/rightではoffsetxl/offsetxr、center・topではoffsetxc、bottomではoffsetxb(無ければoffsetxc)が優先される。 詳しくは[sakura.balloon.offsetx](../../../descript/shell/descript-txt/sakura.balloon.offsetx.md)を参照。

### 使用例

```sakurascript
\0\![set,balloonalign,top]本体側バルーンを、シェルの頭上に表示。\1\![set,balloonalign,right]相方側バルーンを、シェルの右側に表示。
```

### 関連項目

- [descript/shell/descript-txt/sakura.balloon.offsetx.md](descript/shell/descript-txt/sakura.balloon.offsetx.md)
- [descript/shell-surfaces/surface-brace/sakura.balloon.offsetx.md](descript/shell-surfaces/surface-brace/sakura.balloon.offsetx.md)

- 目次: list/sakura-script/balloon-text/index.md

---

## \![set,balloonmarker,マーカー表示文字列]

<!-- source: list/sakura-script/balloon-text/bang-set-balloonmarker.md -->
**カテゴリ:** バルーン、テキストコマンド

**分類:** さくらスクリプト

**対応:** SSP 2.6.67

### 書式

`\![set,balloonmarker,マーカー表示文字列]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `set`
- `balloonmarker`
- `マーカー表示文字列`

各要素の意味は「説明」を参照してください。

### 説明

SSTP受信時に表示するマーカー文字列を表示する。<br />
表示先は現在のスコープが所属するバルーン。<br />
表示文字列は省略可。消去する場合は引数を省略するか空欄にする。

ゴースト終了か、SSTP受信など本来この部分を使う機能が発動するまで有効。

消去は「このタグで指定した文字列を取り消す」という意味で、マーカーそのものを隠すものではない。SSTPで受信したスクリプトの再生中に消去すると、既定の送信元表示（from 送信元）に戻る。<br />
また、SSTPやSHIORIのMarkerヘッダでマーカー文字列が指定されている場合はそちらが優先され、このタグの指定は表示されない。<br />
画像として出力する際にマーカーを除きたい場合は、[`\![execute,dumpballoon]`](../misc/bang-execute-dumpballoon-ID-prefix-ID.md)の--hide=balloonmarkerを使う。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/sakura-script/misc/bang-execute-dumpballoon-ID-prefix-ID.md](list/sakura-script/misc/bang-execute-dumpballoon-ID-prefix-ID.md)

- 目次: list/sakura-script/balloon-text/index.md

---

## \![set,balloonnum,ファイル名,現在の数,最大数]

<!-- source: list/sakura-script/balloon-text/bang-set-balloonnum.md -->
**カテゴリ:** バルーン、テキストコマンド

**分類:** さくらスクリプト

**対応:** SSP

### 書式

`\![set,balloonnum,ファイル名,現在の数,最大数]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `set`
- `balloonnum`
- `ファイル名`
- `現在の数`
- `最大数`

各要素の意味は「説明」を参照してください。

### 説明

ファイル受信時に表示されるデータ書式を表示する。<br />
表示先は現在のスコープが所属するバルーン。<br />
各引数は省略可。消去する場合は全引数を省略するか空欄にする。<br />
2.6.67より`\1`側バルーン以降にも出せるようになった。

ゴースト終了か、ネットワーク更新など本来この部分を使う機能が発動するまで有効。

### 使用例

```sakurascript
\![set,balloonnum,テスト表示,1,5]ファイル受信時の表示テスト。\![set,balloonnum,,,]表示内容削除。
```

### 関連項目

- 目次: list/sakura-script/balloon-text/index.md

---

## \![set,balloontimeout,時間]

<!-- source: list/sakura-script/balloon-text/bang-set-balloontimeout.md -->
**カテゴリ:** バルーン、テキストコマンド

**分類:** さくらスクリプト

**対応:** SSP

### 書式

`\![set,balloontimeout,時間]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `set`
- `balloontimeout`
- `時間`

各要素の意味は「説明」を参照してください。

### 説明

バルーン表示のタイムアウトの時間を指定する。単位はミリ秒。<br />
タイムアウトの時間はスクリプトの表示が終わってからカウントされる。0または負数でタイムアウトなし。<br />
そのスクリプト中のみ有効。

時間指定を省略：デフォルト値に戻す<br />
時間指定が0か-1：タイムアウトしない

### 使用例

```sakurascript
\![set,balloontimeout,3000]このトークは、喋り終わってから3秒でバルーンが閉じる。
```

### 関連項目

- 目次: list/sakura-script/balloon-text/index.md

---

## \![set,balloonwait,倍率]

<!-- source: list/sakura-script/balloon-text/bang-set-balloonwait.md -->
**カテゴリ:** バルーン、テキストコマンド

**分類:** さくらスクリプト

**対応:** SSP

### 書式

`\![set,balloonwait,倍率]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `set`
- `balloonwait`
- `倍率`

各要素の意味は「説明」を参照してください。

### 説明

バルーン表示の文字列が流れる表示の速度（文字ごとのウエイト）の倍率を指定する。<br />
数値のみ：0～100を指定可能。1で等倍。小数点指定可。例：1.5指定で5割増の遅さ。<br />
後ろに％：0～10000を指定可能。100で等倍。0以上の整数のみ。<br />
後ろにms：0～10000を指定可能。1文字あたりの待機時間をミリ秒単位で絶対値指定。

指定を省略するか指定が1：デフォルト値に戻す<br />
指定が0：常時即時表示

スクリプト実行終了後に100%指定相当にリセットされる。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/sakura-script/balloon-text/index.md

---

## \![*]

<!-- source: list/sakura-script/balloon-text/bang-star.md -->
**カテゴリ:** バルーン、テキストコマンド

**分類:** さくらスクリプト

**対応:** Materia / SSP / Ninix

### 書式

`\![*]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `*`

各要素の意味は「説明」を参照してください。

### 説明

マーカーを表示する。マーカーはバルーンによって設定されている。

### 使用例

```sakurascript
\![*]マーカーをつける。
```

### 関連項目

- 目次: list/sakura-script/balloon-text/index.md

---

## \![enter,onlinemode]

<!-- source: list/sakura-script/balloon-text/bang-enter-onlinemode.md -->
**カテゴリ:** バルーン、テキストコマンド

**分類:** さくらスクリプト

**対応:** SSP

### 書式

`\![enter,onlinemode]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `enter`
- `onlinemode`

各要素の意味は「説明」を参照してください。

### 説明

オンラインマーカーを強制的に表示する。相方側に表示内容があり、本体側バルーンに表示内容がない場合でも、本体側バルーンが表示される。

ゴースト終了まで有効。

### 使用例

```sakurascript
\0\![enter,onlinemode]本体側のバルーンにオンラインマーカーが表示される。
```

### 関連項目

- 目次: list/sakura-script/balloon-text/index.md

---

## \![leave,onlinemode]

<!-- source: list/sakura-script/balloon-text/bang-leave-onlinemode.md -->
**カテゴリ:** バルーン、テキストコマンド

**分類:** さくらスクリプト

**対応:** SSP

### 書式

`\![leave,onlinemode]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `leave`
- `onlinemode`

各要素の意味は「説明」を参照してください。

### 説明

オンラインマーカーを強制的に非表示にする。

### 使用例

```sakurascript
\0\![enter,onlinemode]この文章の表示中は、本体側のバルーンにオンラインマーカーが表示される。\![leave,onlinemode]ここで消える。
```

### 関連項目

- 目次: list/sakura-script/balloon-text/index.md

---

## \![enter,nouserbreakmode]

<!-- source: list/sakura-script/balloon-text/bang-enter-nouserbreakmode.md -->
**カテゴリ:** バルーン、テキストコマンド

**分類:** さくらスクリプト

**対応:** SSP

### 書式

`\![enter,nouserbreakmode]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `enter`
- `nouserbreakmode`

各要素の意味は「説明」を参照してください。

### 説明

スクリプト実行中断(操作はSSPの設定次第。通常、バルーンダブルクリック)の無効化モード開始。<br />
通常のSSTPでは使用不可(Auth.SSTP(= Owned SSTP)は可)。

### 使用例

```sakurascript
\![enter,nouserbreakmode]この文章中は、スクリプトブレークできない。
```

### 関連項目

- 目次: list/sakura-script/balloon-text/index.md

---

## \![leave,nouserbreakmode]

<!-- source: list/sakura-script/balloon-text/bang-leave-nouserbreakmode.md -->
**カテゴリ:** バルーン、テキストコマンド

**分類:** さくらスクリプト

**対応:** SSP

### 書式

`\![leave,nouserbreakmode]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `leave`
- `nouserbreakmode`

各要素の意味は「説明」を参照してください。

### 説明

上記を解除する。

### 使用例

```sakurascript
\![enter,nouserbreakmode]この文章中は、スクリプトブレークできない。\![leave,nouserbreakmode]ここからブレーク出来るようになる。
```

### 関連項目

- 目次: list/sakura-script/balloon-text/index.md

---

## \![lock,balloonrepaint]

<!-- source: list/sakura-script/balloon-text/bang-lock-balloonrepaint.md -->
**カテゴリ:** バルーン、テキストコマンド

**分類:** さくらスクリプト

**対応:** SSP

### 書式

`\![lock,balloonrepaint]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `lock`
- `balloonrepaint`

各要素の意味は「説明」を参照してください。

### 説明

`\![unlock,balloonrepaint]`が呼ばれるか、スクリプト終端までバルーンの再描画を停止する。<br />
この停止処理はスクリプト終端で自動的に解除される。<br />
ただし、`\![lock,balloonrepaint,manual]`と指定すると、明示的にunlockするまで停止される\[2.5.16\]

### 使用例

```sakurascript
\![lock,balloonrepaint]この文章はスクリプト実行が終わるまで表示されない。
```

### 関連項目

- 目次: list/sakura-script/balloon-text/index.md

---

## \![unlock,balloonrepaint]

<!-- source: list/sakura-script/balloon-text/bang-unlock-balloonrepaint.md -->
**カテゴリ:** バルーン、テキストコマンド

**分類:** さくらスクリプト

**対応:** SSP

### 書式

`\![unlock,balloonrepaint]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `unlock`
- `balloonrepaint`

各要素の意味は「説明」を参照してください。

### 説明

上記を解除する。

### 使用例

```sakurascript
\![lock,balloonrepaint]この文章の描画はされない。\![unlock,balloonrepaint]ここで描画が再開され、前の文章も描画される。
```

### 関連項目

- 目次: list/sakura-script/balloon-text/index.md

---

## \![lock,balloonmove]

<!-- source: list/sakura-script/balloon-text/bang-lock-balloonmove.md -->
**カテゴリ:** バルーン、テキストコマンド

**分類:** さくらスクリプト

**対応:** SSP 2.4.96

### 書式

`\![lock,balloonmove]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `lock`
- `balloonmove`

各要素の意味は「説明」を参照してください。

### 説明

`\![unlock,balloonmove]`が呼ばれるまで、バルーンのユーザーによるドラッグ移動を抑制する。<br />
descript.txt上で[sakura.balloon.dontmove](../../../descript/shell/descript-txt/sakura.balloon.dontmove_.md)のように恒久的に指定可能。<br />
ユーザーの操作を阻害するので、濫用しないこと。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/shell/descript-txt/sakura.balloon.dontmove_.md](descript/shell/descript-txt/sakura.balloon.dontmove_.md)

- 目次: list/sakura-script/balloon-text/index.md

---

## \![unlock,balloonmove]

<!-- source: list/sakura-script/balloon-text/bang-unlock-balloonmove.md -->
**カテゴリ:** バルーン、テキストコマンド

**分類:** さくらスクリプト

**対応:** SSP 2.4.96

### 書式

`\![unlock,balloonmove]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `unlock`
- `balloonmove`

各要素の意味は「説明」を参照してください。

### 説明

上記を解除する。descript.txtですでに指定されている場合は解除できない。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/sakura-script/balloon-text/index.md

---

## \_!

<!-- source: list/sakura-script/balloon-text/_-bang.md -->
**カテゴリ:** バルーン、テキストコマンド

**分類:** さくらスクリプト

**対応:** Materia / SSP

### 書式

`\_!`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

\[旧仕様\]次の`\_!`までタグを実行せずにそのまま表示する。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/sakura-script/balloon-text/index.md

---

## \_?

<!-- source: list/sakura-script/balloon-text/_-q.md -->
**カテゴリ:** バルーン、テキストコマンド

**分類:** さくらスクリプト

**対応:** SSP

### 書式

`\_?`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

次の`\_?`までタグを実行せずにそのまま表示する。

### 使用例

```sakurascript
\_?\1この文章はさくらスクリプトが実行されず\nそのまま表示される。\_?
```

### 関連項目

- 目次: list/sakura-script/balloon-text/index.md

---

## \__v[オプション]

<!-- source: list/sakura-script/balloon-text/__v.md -->
**カテゴリ:** バルーン、テキストコマンド

**分類:** さくらスクリプト

**対応:** SSP 2.4

### 書式

`\__v[オプション]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `オプション`

各要素の意味は「説明」を参照してください。

### 説明

次の`\__v`までの文字列に対して、音声合成機能の発声内容を調整する。<br />
`\__v[disable]`：音声合成無効<br />
`\__v[alternate,文字列]`：読み方の違う単語に対して、正しい発声文字列を指定する。文字列は誤認識されないようひらがなが望ましい。

\[SSPのみ\]この効果はバックログ(発言履歴)への記録にも及ぶ。<br />
`\__v[disable]`の区間は音声合成だけでなくバックログへの記録も行われなくなる。<br />
`\__v[alternate,文字列]`の区間は、音声合成の可否に関わらず、通常のテキストの代わりに指定した文字列がバックログへ記録される。

### 使用例

```sakurascript
\1\__v[disable]この文章は音声合成機能でしゃべらない。\__v
```

### 関連項目

- 目次: list/sakura-script/balloon-text/index.md

---

## \![execute,resetballoonpos]

<!-- source: list/sakura-script/balloon-text/bang-execute-resetballoonpos.md -->
**カテゴリ:** バルーン、テキストコマンド

**分類:** さくらスクリプト

**対応:** SSP 2.7.41

### 書式

`\![execute,resetballoonpos]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `execute`
- `resetballoonpos`

各要素の意味は「説明」を参照してください。

### 説明

各バルーンの位置を初期位置に戻す。メニューの「バルーン位置初期化」と同じ働きをする。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/sakura-script/balloon-text/index.md

---

## 補足

<!-- source: list/sakura-script/balloon-text/note-1.md -->
**分類:** さくらスクリプト

### 書式

`補足`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

## `\_b[ファイルパス,...]`について

パスは絶対パスの他、栞本体からの相対パスでも可。

※SSPのみ可、ファイル名等のパスには環境変数も使える。

- **base64を使用する場合**: 例:"data:image/png;base64,iV～II"
- **exe/dllのリソースを使用する場合**: 例:D:\\hogehoge.exe,20
- **exe/dllのリソースを使用する場合(リソースID指定)**: 例:D:\\hogehoge.exe,-10

## `\_b[ファイルパス,...]`のオプション

`\_b[ファイルパス,x,y,オプション,オプション...]` と `\_b[ファイルパス,inline,オプション,オプション...]` で共通して指定できるオプション。

- **--option=opaque**: 左上の色を透過しないで表示する。
- **--option=use_self_alpha**: アルファチャンネル付きのPNGを透過して表示する。
- **--clipping=左 上 右 下**: 画像の一部分を矩形に切り抜いて表示する。<br />
  切り抜く範囲は左上右下と数値で指定。
- **--scaling=横 縦**: 画像を指定サイズに拡大縮小して表示する。<br />
  数値は末尾に%を付けると（--clippingで切り抜いた後の）元画像に対する百分率、無指定または末尾にpxを付けるとピクセル数として扱われる。<br />
  数値を負数にすると、絶対値のサイズで左右または上下を反転して表示する。<br />
  横・縦の片方に0を指定すると、0でない方のサイズに合わせて、元画像の縦横比を保ったまま拡大縮小する。（元画像が300x200のとき、150 0は150x100と同じ結果になる）\[SSP 2.8.82～\]<br />
  指定できるサイズは1～4096pxの範囲に制限される。<br />
  \[SSP 2.8.73～\]
- **--scaling=サイズ 基準辺**: 元画像の縦横比を保ったまま、基準辺が指定サイズになるよう拡大縮小して表示する。サイズはピクセル数のみで、%は使用できない。<br />
  基準辺にはlong（長辺）またはshort（短辺）を指定する。<br />
  基準辺の末尾にmaxを付けると縮小のみ（指定サイズより小さい画像は拡大しない）、minを付けると拡大のみ（指定サイズより大きい画像は縮小しない）となる。<br />
  long・shortを省略してmaxまたはminだけを書いた場合は、longを指定したものとして扱われる。<br />
  サイズを負数にすると、絶対値のサイズで左右上下とも反転して表示する。<br />
  指定できるサイズは1～4096pxの範囲に制限される。<br />
  例：--scaling=300 long は、元画像が400x300なら300x225になる。<br />
  例：--scaling=300 longmax は、長辺が300pxを超える場合のみ300pxまで縮小する。<br />
  \[SSP 2.8.82～\]
- **--option=fixed**: スクロールした時に画像を動かさない。<br />
  x,y指定の場合のみ有効。inline指定時は行内に配置されるため効果はない。
- **--option=background**: 画像よりもバルーンの透明度を優先して合成表示される。\[未指定時の標準仕様\]<br />
  x,y指定の場合は文字の下に画像が表示される。このオプションで、文字の背景として画像を使用することができる。
- **--option=foreground**: バルーンよりも画像の透明度を優先して合成表示される。\[SSP 2.6.54～\]<br />
  x,y指定の場合は画像が文字より前面に表示される。
- **--source=値**: 複数の描画候補を持つ画像またはファイルから、実際に描画に用いる対象を指定する。<br />
  マルチページTIFFの場合は0オリジンのページ番号、DLL/EXE内アイコンの場合は0オリジンのリソース番号、<br />
  PSDなどの場合はレイヤー名を指定する。<br />
  レイヤーグループの中にあるレイヤーを指定する場合は、::で区切ってグループ名を書く(グループのネスト対応)。<br />
  \[SSP 2.8.41～\]

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/sakura-script/balloon-text/index.md

---

## \f[align,寄せる側]

<!-- source: list/sakura-script/font/f-align.md -->
**カテゴリ:** 文字変更コマンド

**分類:** さくらスクリプト

**対応:** SSP 2.5.31

### 書式

`\f[align,寄せる側]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `align`
- `寄せる側`

各要素の意味は「説明」を参照してください。

### 説明

文字列の右寄せ(`\f[align,right]`)・中央揃え(`\f[align,center]`)・左寄せ(`\f[align,left]`)を設定する。<br />
この設定は、次の`\n`や`\_l`などの「意図的な改行」が来るまで影響する。<br />
また、文字等の追加の途中でこのコマンドを実行すると、すでに追加された同じ行に属する文字列も移動される。<br />
`\_l`タグが来た場合は左寄せに戻る。<br />
また、`\_l`タグで移動後に`\f[align]`タグで中央揃えを設定した場合、`\_l`タグのX座標分インデント処理されたと仮定して中央揃え処理される。<br />
縦書きモードの場合は、left＝上寄せ、right＝下寄せ、center＝縦中央寄せとなる。

### 使用例

```sakurascript
\f[align,center]これは中央揃え。\n\f[align,right]これは右揃え。\n\f[align,left]左揃えのつもりが\w9\w9\f[align,right]右揃えに。
```

### 関連項目

- 目次: list/sakura-script/font/index.md

---

## \f[valign,寄せる側]

<!-- source: list/sakura-script/font/f-valign.md -->
**カテゴリ:** 文字変更コマンド

**分類:** さくらスクリプト

**対応:** SSP 2.6.19

### 書式

`\f[valign,寄せる側]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `valign`
- `寄せる側`

各要素の意味は「説明」を参照してください。

### 説明

文字列の下揃え(`\f[valign,bottom]`)・縦中央揃え(`\f[valign,center]`)・上揃え(`\f[valign,top]`)を設定する。<br />
文字等の追加の途中でこのコマンドを実行すると、すでに追加された同じ行に属する文字列も移動される。<br />
alignと異なり、`\n`や`\_l`ではリセットされない。<br />
縦書きモードの場合は、top＝左寄せ、bottom＝右寄せ、center＝横中央寄せとなる。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/sakura-script/font/index.md

---

## \f[name,フォント名]

<!-- source: list/sakura-script/font/f-name.md -->
**カテゴリ:** 文字変更コマンド

**分類:** さくらスクリプト

**対応:** SSP

### 書式

`\f[name,フォント名]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `name`
- `フォント名`

各要素の意味は「説明」を参照してください。

### 説明

テキストフォントを指定したフォント名に変更する。<br />
defaultを指定した場合、または指定したフォント候補が全てない場合は、バルーン設定の標準(SSP設定でバルーンフォント上書きしている場合はそちら)に戻る。<br />
disableを指定した場合、無効表示と同じフォントに設定される。<br />
フォント名には、\[実行したゴーストのフォルダ\]/ghost/master以下や現在のバルーンのフォルダに置いたフォントファイルも指定可能。<br />
カンマ区切りでフォント名を複数指定可で、書いた順＝優先度順で自動的にインストールされている中から選択する(SSPのみ)。<br />

### 使用例

```sakurascript
\f[name,メイリオ,meiryo.ttf]メイリオがインストール済みならメイリオ、そうでなければmeiryo.ttf、それもなければデフォルトフォントで表示される。
```

### 関連項目

- 目次: list/sakura-script/font/index.md

---

## \f[height,数値]

<!-- source: list/sakura-script/font/f-height.md -->
**カテゴリ:** 文字変更コマンド

**分類:** さくらスクリプト

**対応:** SSP / Ninix

### 書式

`\f[height,数値]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `height`
- `数値`

各要素の意味は「説明」を参照してください。

### 説明

これテキストを指定した文字サイズに変更する。<br />
+や-による相対的な変更が可能。<br />
スタイルシートのサイズ指定も可能。<br />
defaultを指定するとバルーン設定の標準に戻る。

### 使用例

```sakurascript
\f[height,15]15pixelで表示。\f[height,+3]3pixel大きくする。\f[height,200%]デフォルトサイズの200%で表示。\f[height,default]元のサイズに戻す。
```

### 関連項目

- 目次: list/sakura-script/font/index.md

---

## \f[color,色指定]

<!-- source: list/sakura-script/font/f-color.md -->
**カテゴリ:** 文字変更コマンド

**分類:** さくらスクリプト

**対応:** SSP / Ninix

### 書式

`\f[color,色指定]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `color`
- `色指定`

各要素の意味は「説明」を参照してください。

### 説明

文字色を変更。<br />
指定方法については[※下記参照](../choice-marker/note-1.md#形状指定の方法)。

### 使用例

```sakurascript
\f[color,red]赤色で表示。\f[color,100,150,200]色指定で表示。\f[color,default]バルーンのデフォルト色に戻す。
```

### 関連項目

- [list/sakura-script/choice-marker/note-1.md](list/sakura-script/choice-marker/note-1.md)

- 目次: list/sakura-script/font/index.md

---

## \f[shadowcolor,色指定]

<!-- source: list/sakura-script/font/f-shadowcolor.md -->
**カテゴリ:** 文字変更コマンド

**分類:** さくらスクリプト

**対応:** SSP

### 書式

`\f[shadowcolor,色指定]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `shadowcolor`
- `色指定`

各要素の意味は「説明」を参照してください。

### 説明

文字の陰落ち色を変更。<br />
指定方法については[※下記参照](../choice-marker/note-1.md#形状指定の方法)。

### 使用例

```sakurascript
\f[shadowcolor,#ffff00]文字の影の色を黄色で表示。\f[shadowcolor,default]バルーンのデフォルト色に戻す。
```

### 関連項目

- [list/sakura-script/choice-marker/note-1.md](list/sakura-script/choice-marker/note-1.md)

- 目次: list/sakura-script/font/index.md

---

## \f[shadowcolor,none]

<!-- source: list/sakura-script/font/f-shadowcolor-none.md -->
**カテゴリ:** 文字変更コマンド

**分類:** さくらスクリプト

**対応:** SSP

### 書式

`\f[shadowcolor,none]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `shadowcolor`
- `none`

各要素の意味は「説明」を参照してください。

### 説明

文字の陰落ち色を無効化。

### 使用例

```sakurascript
\f[shadowcolor,none]文字の影自体をなくして表示。\f[shadowcolor,default]バルーンのデフォルトに戻す。
```

### 関連項目

- 目次: list/sakura-script/font/index.md

---

## \f[shadowstyle,形態指定]

<!-- source: list/sakura-script/font/f-shadowstyle.md -->
**カテゴリ:** 文字変更コマンド

**分類:** さくらスクリプト

**対応:** SSP 2.5.27

### 書式

`\f[shadowstyle,形態指定]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `shadowstyle`
- `形態指定`

各要素の意味は「説明」を参照してください。

### 説明

文字の陰落ち表現の形態を変更する。offsetで右下にずれた表示、outlineで縁取りした表示になる。

### 使用例

```sakurascript
\f[shadowcolor,#ffff00]\f[shadowstyle,outline]文字の周囲を黄色で縁取りして表示。\f[shadowstyle,default]\f[shadowcolor,default]バルーンのデフォルトに戻す。
```

### 関連項目

- 目次: list/sakura-script/font/index.md

---

## \f[outline,パラメータ]

<!-- source: list/sakura-script/font/f-outline.md -->
**カテゴリ:** 文字変更コマンド

**分類:** さくらスクリプト

**対応:** SSP

### 書式

`\f[outline,パラメータ]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `outline`
- `パラメータ`

各要素の意味は「説明」を参照してください。

### 説明

パラメータにtrueまたは1を指定すると白抜き。<br />
パラメータにfalseまたは0を指定すると無効。<br />
defaultを指定するとバルーン設定の標準に戻る。<br />
disableを指定すると無効表示と同じ設定になる。

### 使用例

```sakurascript
\f[height,30]\f[outline,1]白抜きにする。\f[outline,default]バルーンのデフォルト設定にもどす。
```

### 関連項目

- 目次: list/sakura-script/font/index.md

---

## \f[anchor.font.color,色指定]

<!-- source: list/sakura-script/font/f-anchor.font.color.md -->
**カテゴリ:** 文字変更コマンド

**分類:** さくらスクリプト

**対応:** SSP

### 書式

`\f[anchor.font.color,色指定]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `anchor.font.color`
- `色指定`

各要素の意味は「説明」を参照してください。

### 説明

アンカー文字色を変更。<br />
指定方法については[※下記参照](../choice-marker/note-1.md#形状指定の方法)。

### 使用例

```sakurascript
\_a[OnTest]色変え前のアンカー\_a\n\f[anchor.font.color,50%,90%,20%]\_a[OnTest2]色変え後のアンカー\_a
```

### 関連項目

- [list/sakura-script/choice-marker/note-1.md](list/sakura-script/choice-marker/note-1.md)

- 目次: list/sakura-script/font/index.md

---

## \f[bold,パラメータ]

<!-- source: list/sakura-script/font/f-bold.md -->
**カテゴリ:** 文字変更コマンド

**分類:** さくらスクリプト

**対応:** SSP / Ninix

### 書式

`\f[bold,パラメータ]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `bold`
- `パラメータ`

各要素の意味は「説明」を参照してください。

### 説明

パラメータにtrueまたは1を指定すると太字。<br />
パラメータにfalseまたは0を指定すると無効。<br />
defaultを指定するとバルーン設定の標準に戻る。<br />
disableを指定すると無効表示と同じ設定になる。<br />
フォントが対応していない場合、太字にならない。

### 使用例

```sakurascript
\f[bold,1]太字にする。\f[bold,default]バルーンのデフォルト設定にもどす。
```

### 関連項目

- 目次: list/sakura-script/font/index.md

---

## \f[italic,パラメータ]

<!-- source: list/sakura-script/font/f-italic.md -->
**カテゴリ:** 文字変更コマンド

**分類:** さくらスクリプト

**対応:** SSP / Ninix

### 書式

`\f[italic,パラメータ]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `italic`
- `パラメータ`

各要素の意味は「説明」を参照してください。

### 説明

パラメータにtrueまたは1を指定するとイタリック(斜体) Sample。<br />
パラメータにfalseまたは0を指定すると無効。<br />
defaultを指定するとバルーン設定の標準に戻る。<br />
disableを指定すると無効表示と同じ設定になる。<br />
フォントが対応していない場合、斜体にならない。

### 使用例

```sakurascript
\f[italic,1]This is italic.\f[italic,default]バルーンのデフォルト設定にもどす。
```

### 関連項目

- 目次: list/sakura-script/font/index.md

---

## \f[strike,パラメータ]

<!-- source: list/sakura-script/font/f-strike.md -->
**カテゴリ:** 文字変更コマンド

**分類:** さくらスクリプト

**対応:** SSP / Ninix

### 書式

`\f[strike,パラメータ]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `strike`
- `パラメータ`

各要素の意味は「説明」を参照してください。

### 説明

パラメータにtrueまたは1を指定すると打ち消し線 サンプル。<br />
パラメータにfalseまたは0を指定すると無効。<br />
defaultを指定するとバルーン設定の標準に戻る。<br />
disableを指定すると無効表示と同じ設定になる。

### 使用例

```sakurascript
\f[strike,1]文字に打ち消し線を引く。\f[strike,default]バルーンのデフォルト設定にもどす。
```

### 関連項目

- 目次: list/sakura-script/font/index.md

---

## \f[underline,パラメータ]

<!-- source: list/sakura-script/font/f-underline.md -->
**カテゴリ:** 文字変更コマンド

**分類:** さくらスクリプト

**対応:** SSP / Ninix

### 書式

`\f[underline,パラメータ]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `underline`
- `パラメータ`

各要素の意味は「説明」を参照してください。

### 説明

パラメータにtrueまたは1を指定すると下線を引きます。<br />
パラメータにfalseまたは0を指定すると無効。<br />
defaultを指定するとバルーン設定の標準に戻る。<br />
disableを指定すると無効表示と同じ設定になる。

### 使用例

```sakurascript
\f[underline,1]文字に下部線を引く。\f[underline,default]バルーンのデフォルト設定にもどす。
```

### 関連項目

- 目次: list/sakura-script/font/index.md

---

## \f[sub,パラメータ]

<!-- source: list/sakura-script/font/f-sub.md -->
**カテゴリ:** 文字変更コマンド

**分類:** さくらスクリプト

**対応:** SSP / Ninix

### 書式

`\f[sub,パラメータ]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `sub`
- `パラメータ`

各要素の意味は「説明」を参照してください。

### 説明

パラメータにtrueまたは1を指定すると下付き文字 <sub>サンプル</sub>。<br />
パラメータにfalseまたは0を指定すると無効。<br />
defaultを指定するとバルーン設定の標準に戻る。<br />
disableを指定すると無効表示と同じ設定になる。

### 使用例

```sakurascript
文字を\f[sub,1]下付き文字にする。\f[sub,default]バルーンのデフォルト設定にもどす。
```

### 関連項目

- 目次: list/sakura-script/font/index.md

---

## \f[sup,パラメータ]

<!-- source: list/sakura-script/font/f-sup.md -->
**カテゴリ:** 文字変更コマンド

**分類:** さくらスクリプト

**対応:** SSP / Ninix

### 書式

`\f[sup,パラメータ]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `sup`
- `パラメータ`

各要素の意味は「説明」を参照してください。

### 説明

パラメータにtrueまたは1を指定すると上付き文字 <sup>サンプル</sup>。<br />
パラメータにfalseまたは0を指定すると無効。<br />
defaultを指定するとバルーン設定の標準に戻る。<br />
disableを指定すると無効表示と同じ設定になる。

### 使用例

```sakurascript
文字を\f[sup,1]上付き文字にする。\f[sup,default]バルーンのデフォルト設定にもどす。
```

### 関連項目

- 目次: list/sakura-script/font/index.md

---

## \f[default]

<!-- source: list/sakura-script/font/f-default.md -->
**カテゴリ:** 文字変更コマンド

**分類:** さくらスクリプト

**対応:** SSP / Ninix

### 書式

`\f[default]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `default`

各要素の意味は「説明」を参照してください。

### 説明

全てのバルーン属性をデフォルトに戻す。

### 使用例

```sakurascript
\f[shadowcolor,#6699cc]色々な\f[bold,1]装飾を\f[underline,1]した\f[height,20]文字を\f[default]全てバルーンのデフォルト設定に戻す。
```

### 関連項目

- 目次: list/sakura-script/font/index.md

---

## \f[disable]

<!-- source: list/sakura-script/font/f-disable.md -->
**カテゴリ:** 文字変更コマンド

**分類:** さくらスクリプト

**対応:** SSP 2.5.51 / Ninix

### 書式

`\f[disable]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `disable`

各要素の意味は「説明」を参照してください。

### 説明

全てのバルーン属性を無効なテキスト表示に戻す。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/sakura-script/font/index.md

---

## \w時間

<!-- source: list/sakura-script/wait/w.md -->
**カテゴリ:** ウエイトコマンド

**分類:** さくらスクリプト

**対応:** Materia / SSP / CROW / Ninix

### 書式

`\w時間`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

時間x50ms分の時間ウェイト。設定できるのは1-9。`\w10`は、50msウェイト後に文字「0」がバルーンに表示される。

### 使用例

```sakurascript
0.45秒のウェイトをかける。\w9\nその後、1秒のウェイトをかける。\w9\w9\w2ウェイト終了。
```

### 関連項目

- 目次: list/sakura-script/wait/index.md

---

## \_w[時間]

<!-- source: list/sakura-script/wait/_w.md -->
**カテゴリ:** ウエイトコマンド

**分類:** さくらスクリプト

**対応:** SSP / CROW / Ninix

### 書式

`\_w[時間]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `時間`

各要素の意味は「説明」を参照してください。

### 説明

精密ウエイト。\[時間\]ms。

### 使用例

```sakurascript
1.234秒のウェイトをかける。\_w[1234]ウェイト終了。
```

### 関連項目

- 目次: list/sakura-script/wait/index.md

---

## \__w[時間]

<!-- source: list/sakura-script/wait/__w.md -->
**カテゴリ:** ウエイトコマンド

**分類:** さくらスクリプト

**対応:** SSP

### 書式

`\__w[時間]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `時間`

各要素の意味は「説明」を参照してください。

### 説明

再生開始、または`\x`から指定ミリ秒数が経つまで待機。<br />
`\__w[clear]`で時間リセット。

### 使用例

```sakurascript
１\_w[1000]２\__w[2500]３。最初に1000msウェイトし、その後、累計2500msウェイトする(この場合、[2500-1000-2文字分の表示時間]で約1500ms)。文字表示にかかった時間(SSPユーザー設定で可変)も加味されるため、スクリプト開始時からの精密なウェイトをかけることができる。クリアかクリック待ちが実行された時点で0からカウントしなおす。\__w[clear]\__w[500]ここで0.5秒のウェイトがかかる。
```

### 関連項目

- 目次: list/sakura-script/wait/index.md

---

## \x

<!-- source: list/sakura-script/wait/x.md -->
**カテゴリ:** ウエイトコマンド

**分類:** さくらスクリプト

**対応:** Materia / SSP / CROW / Ninix

### 書式

`\x`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

バルーンをクリック待ちにする。<br />
クリック後、スコープはリセットされ`\0`となり、`\f`(文字装飾)系のさくらスクリプトの効果も解除される。`\e`で解除されるさくらスクリプトは継続。

### 使用例

```sakurascript
\1ここで相方が\f[bold,1]トークする。\xクリック後、スコープはデフォルトの本体側に戻り、フォント変更のさくらスクリプトは解除される。
```

### 関連項目

- 目次: list/sakura-script/wait/index.md

---

## \x[noclear]

<!-- source: list/sakura-script/wait/x-noclear.md -->
**カテゴリ:** ウエイトコマンド

**分類:** さくらスクリプト

**対応:** SSP

### 書式

`\x[noclear]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `noclear`

各要素の意味は「説明」を参照してください。

### 説明

バルーンを一時クリック待ちにする。<br />
クリック後、バルーンの内容とスコープは保持される。<br />
`\x`と違い、`\f`(文字装飾)系のさくらスクリプトの効果は残る。

### 使用例

```sakurascript
\1ここで相方が\f[bold,1]トークする。\x[noclear]クリック後、スコープも文字装飾系のさくらスクリプトは有効。
```

### 関連項目

- 目次: list/sakura-script/wait/index.md

---

## \t

<!-- source: list/sakura-script/wait/t.md -->
**カテゴリ:** ウエイトコマンド

**分類:** さくらスクリプト

**対応:** Materia / SSP / CROW / Ninix

### 書式

`\t`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

タイムクリティカルセクション。<br />
スクリプトブレーク(例:選択肢を選ぶ、バルーンダブルクリックによる中断)か`\e`までの間、マウス系などのイベント通知を行わない。<br />
`\t`を再度記述しても解除されないので注意。<br />
どうしても途中で解除したい場合は、`\![raise,イベント名]`を用いて一旦スクリプトを終了させ、別のイベントを発生させる。

### 使用例

```sakurascript
この文章表示中はマウス反応を受け付ける。\tこれ以降スクリプト再生終了まで受け付けない。
```

### 関連項目

- 目次: list/sakura-script/wait/index.md

---

## \_q

<!-- source: list/sakura-script/wait/_q.md -->
**カテゴリ:** ウエイトコマンド

**分類:** さくらスクリプト

**対応:** Materia / SSP / CROW / Ninix

### 書式

`\_q`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

クイックセクション。<br />
次の`\_q`か`\e`までメッセージがノーウェイトで表示される。<br />
ただし、ウェイトのかかるさくらスクリプト全般は実行され、瞬間表示中もウェイトがかかる。

### 使用例

```sakurascript
\_q文字を瞬間表示する。里々等、自動でウェイトが挿入される場合は注意。\_q
```

### 関連項目

- 目次: list/sakura-script/wait/index.md

---

## \![quicksection,true]

<!-- source: list/sakura-script/wait/bang-quicksection-true.md -->
**カテゴリ:** ウエイトコマンド

**分類:** さくらスクリプト

**対応:** SSP / Ninix

### 書式

`\![quicksection,true]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `quicksection`
- `true`

各要素の意味は「説明」を参照してください。

### 説明

クイックセクションを開始する。`\![quicksection,1]`でも可。<br />
`\_q`とほぼ互換で、スイッチ式でなく開始を指定出来るのが違い。

### 使用例

```sakurascript
\![quicksection,1]文字を瞬間表示する。これもウェイトタグは実行される。
```

### 関連項目

- 目次: list/sakura-script/wait/index.md

---

## \![quicksection,false]

<!-- source: list/sakura-script/wait/bang-quicksection-false.md -->
**カテゴリ:** ウエイトコマンド

**分類:** さくらスクリプト

**対応:** SSP / Ninix

### 書式

`\![quicksection,false]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `quicksection`
- `false`

各要素の意味は「説明」を参照してください。

### 説明

クイックセクションを終了する。`\![quicksection,0]`でも可。<br />
`\_q`とほぼ互換で、スイッチ式でなく終了を指定出来るのが違い。

### 使用例

```sakurascript
\![quicksection,1]文字を瞬間表示する。これもウェイトタグは実行される。\![quicksection,0]また、クイックセクションのさくらスクリプトは\![quicksection,1]混ぜて使っても有効。\_q
```

### 関連項目

- 目次: list/sakura-script/wait/index.md

---

## \_s

<!-- source: list/sakura-script/wait/_s.md -->
**カテゴリ:** ウエイトコマンド

**分類:** さくらスクリプト

**対応:** Materia / SSP / CROW / Ninix

### 書式

`\_s`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

シンクロナイズセクション。<br />
次の`\_s`か`\e`までメッセージを両バルーンに表示する。

### 使用例

```sakurascript
\_s本体側と相方側が同時に喋る。\_s
```

### 関連項目

- 目次: list/sakura-script/wait/index.md

---

## \_s[ID1,ID2,ID3...]

<!-- source: list/sakura-script/wait/_s-ID1-ID2-ID3.md -->
**カテゴリ:** ウエイトコマンド

**分類:** さくらスクリプト

**対応:** SSP

### 書式

`\_s[ID1,ID2,ID3...]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `ID1`
- `ID2`
- `ID3...`

各要素の意味は「説明」を参照してください。

### 説明

IDのスコープをシンクロナイズセクションする。

### 使用例

```sakurascript
\_s[0,2,3]本体側と3人目のキャラと4人目のキャラが同時に喋る。\_s
```

### 関連項目

- 目次: list/sakura-script/wait/index.md

---

## \![wait,syncobject,同期オブジェクト名,オプション]

<!-- source: list/sakura-script/wait/bang-wait-syncobject.md -->
**カテゴリ:** ウエイトコマンド

**分類:** さくらスクリプト

**対応:** SSP

### 書式

`\![wait,syncobject,同期オブジェクト名,オプション]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `wait`
- `syncobject`
- `同期オブジェクト名`
- `オプション`

各要素の意味は「説明」を参照してください。

### 説明

指定した名前つき同期オブジェクト(Windows上の場合はMutex,Semaphore,Event,WaitableTimer(2.8.28から))がシグナル状態になるまで待機する。<br />
Mutexは待機後解放、Semaphoreは待機後1解放、Event及びWaitableTimerは取得後特に何も操作しない。

以下のオプションを指定できる。

- 数値 もしくは --timeout=数値……タイムアウト時間。省略または0で(スクリプトブレークされるまで)無限待機、1以上を指定すると指定ミリ秒間待機。
- --reset=0 or 1……待機直後にmutexとsemaphoreをreleaseするかどうか。1でリリースする（デフォルト）、0でリリースしない。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/sakura-script/wait/index.md

---

## \![set,syncobject,同期オブジェクト名]

<!-- source: list/sakura-script/wait/bang-set-syncobject.md -->
**カテゴリ:** ウエイトコマンド

**分類:** さくらスクリプト

**対応:** SSP 2.8.28

### 書式

`\![set,syncobject,同期オブジェクト名]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `set`
- `syncobject`
- `同期オブジェクト名`

各要素の意味は「説明」を参照してください。

### 説明

指定した名前つき同期オブジェクトをシグナル状態にする(活性化)。<br />
SemaphoreはReleaseSemaphoreで1加算、EventはSetEvent、WaitableTimerは即座にシグナル状態にする。<br />
所有していないMutexのsetは意味をなさないため無視される。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/sakura-script/wait/index.md

---

## \![reset,syncobject,同期オブジェクト名]

<!-- source: list/sakura-script/wait/bang-reset-syncobject.md -->
**カテゴリ:** ウエイトコマンド

**分類:** さくらスクリプト

**対応:** SSP 2.8.28

### 書式

`\![reset,syncobject,同期オブジェクト名]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `reset`
- `syncobject`
- `同期オブジェクト名`

各要素の意味は「説明」を参照してください。

### 説明

指定した名前つき同期オブジェクトを非シグナル状態にする(非活性化)。<br />
EventはResetEvent、WaitableTimerはCancelWaitableTimerで非シグナル状態にする。<br />
Semaphore及びMutexに対するresetは意味をなさないため無視される。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/sakura-script/wait/index.md

---

## \q[タイトル,ID]

<!-- source: list/sakura-script/choice/q-ID.md -->
**カテゴリ:** 選択肢コマンド

**分類:** さくらスクリプト

**対応:** Materia / SSP / CROW / Ninix

### 書式

`\q[タイトル,ID]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `タイトル`
- `ID`

各要素の意味は「説明」を参照してください。

### 説明

選択肢を表示。<br />
選択後、SHIORIイベント[OnChoiceSelect](../../shiori-event/choice/OnChoiceSelect.md)が開始される(SSPのみそれに先立って[OnChoiceSelectEx](../../shiori-event/choice/OnChoiceSelectEx.md)が開始される)。<br />
IDはReference0に格納される。<br />
テキストの自動改行を求める場合は`\__q[]`タグを使うこと。

### 使用例

```sakurascript
さくらスクリプトは好き？\q[好き,Like]\q[嫌い,Hate]。選択時に発生するOnChoiceSelectのReference0に、選んだものによって「like」か「hate」が格納されている。
```

### 関連項目

- [list/shiori-event/choice/OnChoiceSelect.md](list/shiori-event/choice/OnChoiceSelect.md)
- [list/shiori-event/choice/OnChoiceSelectEx.md](list/shiori-event/choice/OnChoiceSelectEx.md)

- 目次: list/sakura-script/choice/index.md

---

## \q[タイトル,OnID,r0,r1,...]

<!-- source: list/sakura-script/choice/q-OnID-r0-r1.md -->
**カテゴリ:** 選択肢コマンド

**分類:** さくらスクリプト

**対応:** Materia / SSP / CROW / Ninix

### 書式

`\q[タイトル,OnID,r0,r1,...]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `タイトル`
- `OnID`
- `r0`
- `r1`
- `...`

各要素の意味は「説明」を参照してください。

### 説明

選択肢を表示。<br />
上記のようにIDが"On"で始まっている場合は、選択後、SHIORIイベントOnID(書いた通りのイベント)が開始される。<br />
それパラメータはr0,r1,...の順番にReference0以降に格納される。

### 使用例

```sakurascript
好きな季節は？\q[春,OnLikeSeason,花見,桜]\q[夏,OnLikeSeason,花火,ひまわり]\q[秋,OnLikeSeason,月見,菊]\q[冬,OnLikeSeason,年越し,山茶花]。選択時に、OnLikeSeasonイベントが発生し、例えば「春」を選択したならReference0に「花見」、Reference1に「桜」が格納されている。
```

### 関連項目

- 目次: list/sakura-script/choice/index.md

---

## \q[タイトル,ID1,ID2,ID3...]

<!-- source: list/sakura-script/choice/q-ID1-ID2-ID3.md -->
**カテゴリ:** 選択肢コマンド

**分類:** さくらスクリプト

**対応:** CROW

### 書式

`\q[タイトル,ID1,ID2,ID3...]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `タイトル`
- `ID1`
- `ID2`
- `ID3...`

各要素の意味は「説明」を参照してください。

### 説明

選択肢を表示。<br />
選択後、SHIORIイベント[OnChoiceSelect](../../shiori-event/choice/OnChoiceSelect.md)が開始される。<br />
ID\*はReference\*に格納される。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event/choice/OnChoiceSelect.md](list/shiori-event/choice/OnChoiceSelect.md)

- 目次: list/sakura-script/choice/index.md

---

## \q\[タイトル,ID,r*2*,r*3*...\]

<!-- source: list/sakura-script/choice/q-ID-r2-r3.md -->
**カテゴリ:** 選択肢コマンド

**分類:** さくらスクリプト

**対応:** SSP

### 書式

`\q\[タイトル,ID,r*2*,r*3*...\]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `タイトル`
- `ID`
- `r*2*`
- `r*3*...\`

各要素の意味は「説明」を参照してください。

### 説明

選択肢を表示。<br />
選択後、SHIORIイベント[OnChoiceSelect*Ex*](../../shiori-event/choice/OnChoiceSelectEx.md)が開始される。<br />
r\*はOnChoiceSelectExのReference\*に格納される。<br />
OnChoiceSelectExに続いてOnChoiceSelectも発生するが、Reference1以降に何も入らずこの書き方では無意味。

### 使用例

```sakurascript
好きな季節は？\q[春,LikeSeason,花見,桜]\q[夏,LikeSeason,花火,ひまわり]\q[秋,LikeSeason,月見,菊]\q[冬,LikeSeason,年越し,山茶花]。選択時に、OnChoiceSelectExイベントが発生し、例えば「秋」を選択したなら、Reference0に「秋」、Reference1に「LikeSeason」、Reference2に「月見」、Reference3に「菊」が格納されている。
```

### 関連項目

- [list/shiori-event/choice/OnChoiceSelectEx.md](list/shiori-event/choice/OnChoiceSelectEx.md)

- 目次: list/sakura-script/choice/index.md

---

## \q[タイトル,script:実行内容]

<!-- source: list/sakura-script/choice/q-script.md -->
**カテゴリ:** 選択肢コマンド

**分類:** さくらスクリプト

**対応:** SSP

### 書式

`\q[タイトル,script:実行内容]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `タイトル`
- `script:実行内容`

各要素の意味は「説明」を参照してください。

### 説明

選択肢を表示。<br />
選択後、script:以下の内容をさくらスクリプトとして実行する。

### 使用例

```sakurascript
\q[バルーンを閉じる,script:\e]\n入れ子も可能。\n\q[その１,"script:\q[その２,script:その３はない]"]
```

### 関連項目

- 目次: list/sakura-script/choice/index.md

---

## \q[ID][タイトル]または\q*[ID][タイトル]

<!-- source: list/sakura-script/choice/q-ID-q-star-ID.md -->
**カテゴリ:** 選択肢コマンド

**分類:** さくらスクリプト

**対応:** Materia / SSP

### 書式

`\q[ID][タイトル]または\q*[ID][タイトル]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `ID`

各要素の意味は「説明」を参照してください。

### 説明

\[旧仕様\]選択肢を表示。\*は通し番号<br />
選択後、ID番号のSHIORIイベントが開始される。<br />
上記のものとは違い選択肢は改行される。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/sakura-script/choice/index.md

---

## \z

<!-- source: list/sakura-script/choice/z.md -->
**カテゴリ:** 選択肢コマンド

**分類:** さくらスクリプト

**対応:** Materia / SSP

### 書式

`\z`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

\[旧仕様\]選択肢を含むスクリプトにおける[`\e`](../event/e.md)。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/sakura-script/event/e.md](list/sakura-script/event/e.md)

- 目次: list/sakura-script/choice/index.md

---

## \__q[ID,...]

<!-- source: list/sakura-script/choice/__q-ID.md -->
**カテゴリ:** 選択肢コマンド

**分類:** さくらスクリプト

**対応:** SSP / Ninix

### 書式

`\__q[ID,...]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `ID`
- `...`

各要素の意味は「説明」を参照してください。

### 説明

`\__q`がくるまでの範囲を選択肢とする。<br />
ID仕様は、Onやscript:で始まるものが特別扱いされる点や、ID引数の扱いまで含めて`\q`と同じ。<br />
実行後に発生するSHIORI Eventも同様。<br />
`\q[]`タグと異なり、自動改行も行われる。

### 使用例

```sakurascript
\__q[OnTest,testreference]間にさくらスクリプトも挟める。\n改行、\_l[50,50]カーソル移動も可能で、画像を貼れば画像が選択肢になる。\__qこの例の場合、IDが「On」から始まっているため、選択時にOnTestイベントが発生し、reference0には「testreference」が格納されている。
```

### 関連項目

- 目次: list/sakura-script/choice/index.md

---

## \*

<!-- source: list/sakura-script/choice/star.md -->
**カテゴリ:** 選択肢コマンド

**分類:** さくらスクリプト

**対応:** Materia / SSP / CROW

### 書式

`\*`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

これが記述されたスクリプトでは、選択肢はタイムアウトされない。<br />
そのスクリプト中のみ有効。選択肢より後ろに書いても有効。

### 使用例

```sakurascript
\q[タイムアウトしない選択肢,NotTimeout]\*。選択時は通常通り、OnChoiceSelectExイベント(トークがなければOnChoiceSelectイベント)が発生する。
```

### 関連項目

- 目次: list/sakura-script/choice/index.md

---

## \![set,choicetimeout,時間]

<!-- source: list/sakura-script/choice/bang-set-choicetimeout.md -->
**カテゴリ:** 選択肢コマンド

**分類:** さくらスクリプト

**対応:** Materia / SSP / CROW

### 書式

`\![set,choicetimeout,時間]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `set`
- `choicetimeout`
- `時間`

各要素の意味は「説明」を参照してください。

### 説明

選択肢のタイムアウトの時間を指定する。単位はミリ秒。<br />
時間のカウントはトークの表示が全て終わってから開始される。<br />
そのスクリプト中のみ有効。選択肢より後ろに書いても有効。<br />
選択肢がタイムアウトした場合、[OnChoiceTimeout](../../shiori-event/choice/OnChoiceTimeout.md)イベントが発生する。

時間指定を省略：デフォルト値に戻す<br />
時間指定が0か-1：タイムアウトしない

### 使用例

```sakurascript
\q[早押し,FastPush]\![set,choicetimeout,500]
```

### 関連項目

- [list/shiori-event/choice/OnChoiceTimeout.md](list/shiori-event/choice/OnChoiceTimeout.md)

- 目次: list/sakura-script/choice/index.md

---

## \_a[ID]

<!-- source: list/sakura-script/choice/_a-ID.md -->
**カテゴリ:** 選択肢コマンド

**分類:** さくらスクリプト

**対応:** Materia / SSP / CROW / Ninix

### 書式

`\_a[ID]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `ID`

各要素の意味は「説明」を参照してください。

### 説明

`\_a`がくるまでの範囲をアンカーとする。選択肢タイムアウトしないが、通常トーク同様バルーンタイムアウトする。<br />
ジャンパをクリックするとSHIORIイベント[OnAnchorSelect](../../shiori-event/choice/OnAnchorSelect.md)が開始される(SSPのみ先立って[OnAnchorSelectEx](../../shiori-event/choice/OnAnchorSelectEx.md)が開始される)。<br />
IDはReference0に格納される。

### 使用例

```sakurascript
\_a[Hint]アンカー\_aをクリックするとOnAnchorSelectExイベント(トークがなければOnAnchorSelectイベント)が発生する。reference0には「Hint」が格納されている。
```

### 関連項目

- [list/shiori-event/choice/OnAnchorSelect.md](list/shiori-event/choice/OnAnchorSelect.md)
- [list/shiori-event/choice/OnAnchorSelectEx.md](list/shiori-event/choice/OnAnchorSelectEx.md)

- 目次: list/sakura-script/choice/index.md

---

## \_a[OnID,r0,r1...]

<!-- source: list/sakura-script/choice/_a-OnID-r0-r1.md -->
**カテゴリ:** 選択肢コマンド

**分類:** さくらスクリプト

**対応:** SSP / Ninix

### 書式

`\_a[OnID,r0,r1...]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `OnID`
- `r0`
- `r1...`

各要素の意味は「説明」を参照してください。

### 説明

`\_a`がくるまでの範囲をアンカーとする。選択肢タイムアウトしないが、通常トーク同様バルーンタイムアウトする。<br />
上記のようにIDが"On"で始まっている場合は、クリックするとSHIORIイベントOnID(書いた通りのイベント)が開始される。<br />
IDに続く引数が順番にReference0以降に格納される。

### 使用例

```sakurascript
\_a[OnHint,0]ヒント\_aが欲しいならクリックしよう。\_a[OnHint,1]ほらほら早く\_a。この2つのアンカーは、クリックするとSHIORIイベントOnHintが通知されるが、クリックしたものによってReference0の値が「0」か「1」に変わる。
```

### 関連項目

- 目次: list/sakura-script/choice/index.md

---

## \_a[ID,r2,r3...]

<!-- source: list/sakura-script/choice/_a-ID-r2-r3.md -->
**カテゴリ:** 選択肢コマンド

**分類:** さくらスクリプト

**対応:** SSP

### 書式

`\_a[ID,r2,r3...]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `ID`
- `r2`
- `r3...`

各要素の意味は「説明」を参照してください。

### 説明

`\_a`がくるまでの範囲をアンカーとする。選択肢タイムアウトしないが、通常トーク同様バルーンタイムアウトする。<br />
ジャンパをクリックするとSHIORIイベント[OnAnchorSelect*Ex*](../../shiori-event/choice/OnAnchorSelectEx.md)が開始される。<br />
ジャンパとなったテキストがReference0に、IDはReference1に、続く引数はReference2以降に格納される。<br />
OnAnchorSelectExに続けてOnAnchorSelectも発生するが、Reference1以降に何も入らずこの書き方では無意味。

### 使用例

```sakurascript
\_a[CharactorName,対象テディ,年齢不詳]テディ\_aはいいやつだったのに。\_a[CharactorName,対象エミリ,0x10歳]エミリ\_aのとっておきのおやつを食べたばかりに……。アンカークリック時、OnAnchorSelectExイベントが発生する。「テディ」をクリックした場合、reference0に「テディ」、reference1に「CharactorName」、reference2に「対象テディ」、reference3に「年齢不詳」が格納されている。
```

### 関連項目

- [list/shiori-event/choice/OnAnchorSelectEx.md](list/shiori-event/choice/OnAnchorSelectEx.md)

- 目次: list/sakura-script/choice/index.md

---

## \f[cursorstyle,形状]

<!-- source: list/sakura-script/choice-marker/f-cursorstyle.md -->
**カテゴリ:** 選択肢マーカー変更コマンド

**分類:** さくらスクリプト

**対応:** SSP

### 書式

`\f[cursorstyle,形状]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `cursorstyle`
- `形状`

各要素の意味は「説明」を参照してください。

### 説明

選択中マーカーの形状を変更。<br />
指定方法については[※下記参照](note-1.md#補足)。

### 使用例

```sakurascript
\f[cursorstyle,underline]\q[選択肢,OnTest]選択中の選択肢の表示を下線に変更する。
```

### 関連項目

- [list/sakura-script/choice-marker/note-1.md](list/sakura-script/choice-marker/note-1.md)

- 目次: list/sakura-script/choice-marker/index.md

---

## \f[cursorcolor,色指定]もしくは\f[cursorbrushcolor,色指定]

<!-- source: list/sakura-script/choice-marker/f-cursorcolor-f-cursorbrushcolor.md -->
**カテゴリ:** 選択肢マーカー変更コマンド

**分類:** さくらスクリプト

**対応:** SSP

### 書式

`\f[cursorcolor,色指定]もしくは\f[cursorbrushcolor,色指定]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `cursorcolor`
- `色指定`

各要素の意味は「説明」を参照してください。

### 説明

選択中マーカーの矩形内の色を変更。`\f[cursormethod,描画方法]`の効果を受けて色が決まる点に注意。<br />
指定方法については[※下記参照](note-1.md#形状指定の方法)。

### 使用例

```sakurascript
\f[cursorbrushcolor,red]\q[選択肢,OnTest]選択中の選択肢の形状がsquareの場合、背景色が赤色になる。
```

### 関連項目

- [list/sakura-script/choice-marker/note-1.md](list/sakura-script/choice-marker/note-1.md)

- 目次: list/sakura-script/choice-marker/index.md

---

## \f[cursorpencolor,色指定]

<!-- source: list/sakura-script/choice-marker/f-cursorpencolor.md -->
**カテゴリ:** 選択肢マーカー変更コマンド

**分類:** さくらスクリプト

**対応:** SSP

### 書式

`\f[cursorpencolor,色指定]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `cursorpencolor`
- `色指定`

各要素の意味は「説明」を参照してください。

### 説明

選択中マーカーの矩形枠および下線の色を変更。<br />
指定方法については[※下記参照](note-1.md#形状指定の方法)。

### 使用例

```sakurascript
\f[cursorpencolor,0,255,0]\q[選択肢,OnTest]選択中の選択肢の形状がsquareかunderlineの場合、枠線の色が緑色になる。
```

### 関連項目

- [list/sakura-script/choice-marker/note-1.md](list/sakura-script/choice-marker/note-1.md)

- 目次: list/sakura-script/choice-marker/index.md

---

## \f[cursorfontcolor,色指定]

<!-- source: list/sakura-script/choice-marker/f-cursorfontcolor.md -->
**カテゴリ:** 選択肢マーカー変更コマンド

**分類:** さくらスクリプト

**対応:** SSP

### 書式

`\f[cursorfontcolor,色指定]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `cursorfontcolor`
- `色指定`

各要素の意味は「説明」を参照してください。

### 説明

選択中マーカーの文字色をRGB(0～255)で変更。<br />
指定方法については[※下記参照](note-1.md#形状指定の方法)。

### 使用例

```sakurascript
\f[cursorfontcolor,default.anchor]\q[選択肢,OnTest]選択中の選択肢の文字色をアンカーと同じ色に変更する。
```

### 関連項目

- [list/sakura-script/choice-marker/note-1.md](list/sakura-script/choice-marker/note-1.md)

- 目次: list/sakura-script/choice-marker/index.md

---

## \f[cursormethod,描画方法]

<!-- source: list/sakura-script/choice-marker/f-cursormethod.md -->
**カテゴリ:** 選択肢マーカー変更コマンド

**分類:** さくらスクリプト

**対応:** SSP

### 書式

`\f[cursormethod,描画方法]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `cursormethod`
- `描画方法`

各要素の意味は「説明」を参照してください。

### 説明

選択中マーカー描画方法を変更。形状がsquareまたはsquare+underlineの場合のみ有効。<br />
Win32APIのSetROP2関数で使用できる全オペレータが指定可能。<br />
defaultでバルーン設定の標準に戻る。<br />
参考：[SetROP2関数(外部サイト)](https://learn.microsoft.com/ja-jp/windows/win32/api/wingdi/nf-wingdi-setrop2)<br />
※指定は「R2\_」を含まず小文字のモード名。例：notmaskpen

### 使用例

```sakurascript
\f[cursormethod,copypen]\f[cursorbrushcolor,red]\q[選択肢,OnTest]選択中の選択肢の、枠内の描画方法を変更する。copypenの場合、cursorbrushcolorの色がそのまま描画される。
```

### 関連項目

- 目次: list/sakura-script/choice-marker/index.md

---

## \f[cursornotselectstyle,形状]

<!-- source: list/sakura-script/choice-marker/f-cursornotselectstyle.md -->
**カテゴリ:** 選択肢マーカー変更コマンド

**分類:** さくらスクリプト

**対応:** SSP

### 書式

`\f[cursornotselectstyle,形状]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `cursornotselectstyle`
- `形状`

各要素の意味は「説明」を参照してください。

### 説明

非選択中マーカーの形状を変更。<br />
指定方法については[※下記参照](note-1.md#補足)。

### 使用例

```sakurascript
\f[cursornotselectstyle,underline]\q[選択肢,OnTest]非選択中の選択肢の表示を下線に変更する。
```

### 関連項目

- [list/sakura-script/choice-marker/note-1.md](list/sakura-script/choice-marker/note-1.md)

- 目次: list/sakura-script/choice-marker/index.md

---

## \f[cursornotselectcolor,色指定]もしくは\f[cursornotselectbrushcolor,色指定]

<!-- source: list/sakura-script/choice-marker/f-cursornotselectcolor-f-cursornotselectbrushcolor.md -->
**カテゴリ:** 選択肢マーカー変更コマンド

**分類:** さくらスクリプト

**対応:** SSP

### 書式

`\f[cursornotselectcolor,色指定]もしくは\f[cursornotselectbrushcolor,色指定]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `cursornotselectcolor`
- `色指定`

各要素の意味は「説明」を参照してください。

### 説明

非選択中マーカーの矩形内の色を変更。`\f[cursornotselectmethod,描画方法]`の効果を受けて色が決まる点に注意。<br />
指定方法については[※下記参照](note-1.md#形状指定の方法)。

### 使用例

```sakurascript
\f[cursornotselectbrushcolor,red]\q[選択肢,OnTest]非選択中の選択肢の形状がsquareの場合、背景色が赤色になる。
```

### 関連項目

- [list/sakura-script/choice-marker/note-1.md](list/sakura-script/choice-marker/note-1.md)

- 目次: list/sakura-script/choice-marker/index.md

---

## \f[cursornotselectpencolor,色指定]

<!-- source: list/sakura-script/choice-marker/f-cursornotselectpencolor.md -->
**カテゴリ:** 選択肢マーカー変更コマンド

**分類:** さくらスクリプト

**対応:** SSP

### 書式

`\f[cursornotselectpencolor,色指定]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `cursornotselectpencolor`
- `色指定`

各要素の意味は「説明」を参照してください。

### 説明

非選択中マーカーの矩形枠および下線の色を変更。<br />
指定方法については[※下記参照](note-1.md#形状指定の方法)。

### 使用例

```sakurascript
\f[cursornotselectpencolor,0,255,0]\q[選択肢,OnTest]非選択中の選択肢の形状がsquareかunderlineの場合、枠線の色が緑色になる。
```

### 関連項目

- [list/sakura-script/choice-marker/note-1.md](list/sakura-script/choice-marker/note-1.md)

- 目次: list/sakura-script/choice-marker/index.md

---

## \f[cursornotselectfontcolor,色指定]

<!-- source: list/sakura-script/choice-marker/f-cursornotselectfontcolor.md -->
**カテゴリ:** 選択肢マーカー変更コマンド

**分類:** さくらスクリプト

**対応:** SSP

### 書式

`\f[cursornotselectfontcolor,色指定]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `cursornotselectfontcolor`
- `色指定`

各要素の意味は「説明」を参照してください。

### 説明

非選択中マーカーの文字色を変更。<br />
指定方法については[※下記参照](note-1.md#形状指定の方法)。

### 使用例

```sakurascript
\f[cursornotselectfontcolor,default.anchor]\q[選択肢,OnTest]非選択中の選択肢の文字色をアンカーと同じ色に変更する。
```

### 関連項目

- [list/sakura-script/choice-marker/note-1.md](list/sakura-script/choice-marker/note-1.md)

- 目次: list/sakura-script/choice-marker/index.md

---

## \f[cursornotselectmethod,描画方法]

<!-- source: list/sakura-script/choice-marker/f-cursornotselectmethod.md -->
**カテゴリ:** 選択肢マーカー変更コマンド

**分類:** さくらスクリプト

**対応:** SSP

### 書式

`\f[cursornotselectmethod,描画方法]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `cursornotselectmethod`
- `描画方法`

各要素の意味は「説明」を参照してください。

### 説明

非選択中マーカー描画方法を変更。形状がsquareまたはsquare+underlineの場合のみ有効。<br />
Win32APIのSetROP2関数で使用できる全オペレータが指定可能。<br />
defaultでバルーン設定の標準に戻る。<br />
参考：[SetROP2関数(外部サイト)](https://learn.microsoft.com/ja-jp/windows/win32/api/wingdi/nf-wingdi-setrop2)<br />
※指定は「R2\_」を含まず小文字のモード名。

### 使用例

```sakurascript
\f[cursornotselectmethod,copypen]\f[cursornotselectbrushcolor,red]\q[選択肢,OnTest]非選択中の選択肢の、枠内の描画方法を変更する。copypenの場合、cursornotselectbrushcolorの色がそのまま描画される。
```

### 関連項目

- 目次: list/sakura-script/choice-marker/index.md

---

## \f[anchorstyle,形状]

<!-- source: list/sakura-script/choice-marker/f-anchorstyle.md -->
**カテゴリ:** 選択肢マーカー変更コマンド

**分類:** さくらスクリプト

**対応:** SSP

### 書式

`\f[anchorstyle,形状]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `anchorstyle`
- `形状`

各要素の意味は「説明」を参照してください。

### 説明

選択中アンカーの形状を変更。<br />
指定方法については[※下記参照](note-1.md#形状指定の方法)。

### 使用例

```sakurascript
\f[anchorstyle,square]\_a[OnTest]アンカー\_a選択中のアンカーの表示を枠(矩形)に変更する。
```

### 関連項目

- [list/sakura-script/choice-marker/note-1.md](list/sakura-script/choice-marker/note-1.md)

- 目次: list/sakura-script/choice-marker/index.md

---

## \f[anchorcolor,色指定]もしくは\f[anchorbrushcolor,色指定]

<!-- source: list/sakura-script/choice-marker/f-anchorcolor-f-anchorbrushcolor.md -->
**カテゴリ:** 選択肢マーカー変更コマンド

**分類:** さくらスクリプト

**対応:** SSP

### 書式

`\f[anchorcolor,色指定]もしくは\f[anchorbrushcolor,色指定]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `anchorcolor`
- `色指定`

各要素の意味は「説明」を参照してください。

### 説明

選択中アンカーの矩形内の色を変更。`\f[anchormethod,描画方法]`の効果を受けて色が決まる点に注意。<br />
指定方法については[※下記参照](note-1.md#形状指定の方法)。

### 使用例

```sakurascript
\f[anchorbrushcolor,red]\_a[OnTest]アンカー\_a選択中のアンカーの形状がsquareの場合、背景色が赤色になる。
```

### 関連項目

- [list/sakura-script/choice-marker/note-1.md](list/sakura-script/choice-marker/note-1.md)

- 目次: list/sakura-script/choice-marker/index.md

---

## \f[anchorpencolor,色指定]

<!-- source: list/sakura-script/choice-marker/f-anchorpencolor.md -->
**カテゴリ:** 選択肢マーカー変更コマンド

**分類:** さくらスクリプト

**対応:** SSP

### 書式

`\f[anchorpencolor,色指定]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `anchorpencolor`
- `色指定`

各要素の意味は「説明」を参照してください。

### 説明

選択中アンカーの矩形枠および下線の色を変更。<br />
指定方法については[※下記参照](note-1.md#形状指定の方法)。

### 使用例

```sakurascript
\f[anchorpencolor,0,255,0]\_a[OnTest]アンカー\_a選択中のアンカーの形状がsquareかunderlineの場合、枠線の色が緑色になる。
```

### 関連項目

- [list/sakura-script/choice-marker/note-1.md](list/sakura-script/choice-marker/note-1.md)

- 目次: list/sakura-script/choice-marker/index.md

---

## \f[anchorfontcolor,色指定]

<!-- source: list/sakura-script/choice-marker/f-anchorfontcolor.md -->
**カテゴリ:** 選択肢マーカー変更コマンド

**分類:** さくらスクリプト

**対応:** SSP

### 書式

`\f[anchorfontcolor,色指定]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `anchorfontcolor`
- `色指定`

各要素の意味は「説明」を参照してください。

### 説明

選択中アンカーの文字色を変更。<br />
指定方法については[※下記参照](note-1.md#形状指定の方法)。

### 使用例

```sakurascript
\f[anchorfontcolor,default.cursor]\_a[OnTest]アンカー\_a選択中のアンカーの文字色を選択中選択肢と同じ色に変更する。
```

### 関連項目

- [list/sakura-script/choice-marker/note-1.md](list/sakura-script/choice-marker/note-1.md)

- 目次: list/sakura-script/choice-marker/index.md

---

## \f[anchormethod,描画方法]

<!-- source: list/sakura-script/choice-marker/f-anchormethod.md -->
**カテゴリ:** 選択肢マーカー変更コマンド

**分類:** さくらスクリプト

**対応:** SSP

### 書式

`\f[anchormethod,描画方法]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `anchormethod`
- `描画方法`

各要素の意味は「説明」を参照してください。

### 説明

選択中アンカーの描画方法を変更。形状がsquareまたはsquare+underlineの場合のみ有効。<br />
Win32APIのSetROP2関数で使用できる全オペレータが指定可能。<br />
defaultでバルーン設定の標準に戻る。<br />
参考：[SetROP2関数(外部サイト)](https://learn.microsoft.com/ja-jp/windows/win32/api/wingdi/nf-wingdi-setrop2)<br />
※指定は「R2\_」を含まず小文字のモード名。

### 使用例

```sakurascript
\f[anchormethod,copypen]\f[anchorbrushcolor,red]\_a[OnTest]アンカー\_a選択中のアンカーの、枠内の描画方法を変更する。copypenの場合、anchorbrushcolorの色がそのまま描画される。
```

### 関連項目

- 目次: list/sakura-script/choice-marker/index.md

---

## \f[anchornotselectstyle,形状]

<!-- source: list/sakura-script/choice-marker/f-anchornotselectstyle.md -->
**カテゴリ:** 選択肢マーカー変更コマンド

**分類:** さくらスクリプト

**対応:** SSP

### 書式

`\f[anchornotselectstyle,形状]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `anchornotselectstyle`
- `形状`

各要素の意味は「説明」を参照してください。

### 説明

非選択中アンカーの形状を変更。<br />
指定方法については[※下記参照](note-1.md#補足)。

### 使用例

```sakurascript
\f[anchornotselectstyle,square]\_a[OnTest]アンカー\_a非選択のアンカーの表示を枠(矩形)に変更する。
```

### 関連項目

- [list/sakura-script/choice-marker/note-1.md](list/sakura-script/choice-marker/note-1.md)

- 目次: list/sakura-script/choice-marker/index.md

---

## \f[anchornotselectcolor,色指定]もしくは\f[anchornotselectbrushcolor,色指定]

<!-- source: list/sakura-script/choice-marker/f-anchornotselectcolor-f-anchornotselectbrushcolor.md -->
**カテゴリ:** 選択肢マーカー変更コマンド

**分類:** さくらスクリプト

**対応:** SSP

### 書式

`\f[anchornotselectcolor,色指定]もしくは\f[anchornotselectbrushcolor,色指定]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `anchornotselectcolor`
- `色指定`

各要素の意味は「説明」を参照してください。

### 説明

非選択中アンカーの矩形内の色を変更。`\f[anchornotselectmethod,描画方法]`の効果を受けて色が決まる点に注意。<br />
指定方法については[※下記参照](note-1.md#形状指定の方法)。

### 使用例

```sakurascript
\f[anchornotselectbrushcolor,red]\_a[OnTest]アンカー\_a非選択のアンカーの形状がsquareの場合、背景色が赤色になる。
```

### 関連項目

- [list/sakura-script/choice-marker/note-1.md](list/sakura-script/choice-marker/note-1.md)

- 目次: list/sakura-script/choice-marker/index.md

---

## \f[anchornotselectpencolor,色指定]

<!-- source: list/sakura-script/choice-marker/f-anchornotselectpencolor.md -->
**カテゴリ:** 選択肢マーカー変更コマンド

**分類:** さくらスクリプト

**対応:** SSP

### 書式

`\f[anchornotselectpencolor,色指定]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `anchornotselectpencolor`
- `色指定`

各要素の意味は「説明」を参照してください。

### 説明

非選択中アンカーの矩形枠および下線の色を変更。<br />
指定方法については[※下記参照](note-1.md#形状指定の方法)。

### 使用例

```sakurascript
\f[anchornotselectpencolor,0,255,0]\_a[OnTest]アンカー\_a非選択のアンカーの形状がsquareかunderlineの場合、枠線の色が緑色になる。
```

### 関連項目

- [list/sakura-script/choice-marker/note-1.md](list/sakura-script/choice-marker/note-1.md)

- 目次: list/sakura-script/choice-marker/index.md

---

## \f[anchornotselectfontcolor,色指定]

<!-- source: list/sakura-script/choice-marker/f-anchornotselectfontcolor.md -->
**カテゴリ:** 選択肢マーカー変更コマンド

**分類:** さくらスクリプト

**対応:** SSP

### 書式

`\f[anchornotselectfontcolor,色指定]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `anchornotselectfontcolor`
- `色指定`

各要素の意味は「説明」を参照してください。

### 説明

非選択中アンカーの文字色を変更。<br />
指定方法については[※下記参照](note-1.md#形状指定の方法)。

### 使用例

```sakurascript
\f[anchornotselectfontcolor,default.cursor]\_a[OnTest]アンカー\_a非選択のアンカーの文字色を選択中選択肢と同じ色に変更する。
```

### 関連項目

- [list/sakura-script/choice-marker/note-1.md](list/sakura-script/choice-marker/note-1.md)

- 目次: list/sakura-script/choice-marker/index.md

---

## \f[anchornotselectmethod,描画方法]

<!-- source: list/sakura-script/choice-marker/f-anchornotselectmethod.md -->
**カテゴリ:** 選択肢マーカー変更コマンド

**分類:** さくらスクリプト

**対応:** SSP

### 書式

`\f[anchornotselectmethod,描画方法]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `anchornotselectmethod`
- `描画方法`

各要素の意味は「説明」を参照してください。

### 説明

非選択中アンカーの描画方法を変更。形状がsquareまたはsquare+underlineの場合のみ有効。<br />
Win32APIのSetROP2関数で使用できる全オペレータが指定可能。<br />
defaultでバルーン設定の標準に戻る。<br />
参考：[SetROP2関数(外部サイト)](https://learn.microsoft.com/ja-jp/windows/win32/api/wingdi/nf-wingdi-setrop2)<br />
※指定は「R2\_」を含まず小文字のモード名。

### 使用例

```sakurascript
\f[anchornotselectmethod,copypen]\f[anchornotselectbrushcolor,red]\_a[OnTest]アンカー\_a非選択のアンカーの、枠内の描画方法を変更する。copypenの場合、anchornotselectbrushcolorの色がそのまま描画される。
```

### 関連項目

- 目次: list/sakura-script/choice-marker/index.md

---

## \f[anchorvisitedstyle,形状]

<!-- source: list/sakura-script/choice-marker/f-anchorvisitedstyle.md -->
**カテゴリ:** 選択肢マーカー変更コマンド

**分類:** さくらスクリプト

**対応:** SSP

### 書式

`\f[anchorvisitedstyle,形状]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `anchorvisitedstyle`
- `形状`

各要素の意味は「説明」を参照してください。

### 説明

訪問済みアンカーの形状を変更。<br />
指定方法については[※下記参照](note-1.md#補足)。

### 使用例

```sakurascript
\f[anchorvisitedstyle,square]\_a[OnTest]アンカー\_a訪問済みのアンカーの表示を枠(矩形)に変更する。
```

### 関連項目

- [list/sakura-script/choice-marker/note-1.md](list/sakura-script/choice-marker/note-1.md)

- 目次: list/sakura-script/choice-marker/index.md

---

## \f[anchorvisitedcolor,色指定]もしくは\f[anchorvisitedbrushcolor,色指定]

<!-- source: list/sakura-script/choice-marker/f-anchorvisitedcolor-f-anchorvisitedbrushcolor.md -->
**カテゴリ:** 選択肢マーカー変更コマンド

**分類:** さくらスクリプト

**対応:** SSP

### 書式

`\f[anchorvisitedcolor,色指定]もしくは\f[anchorvisitedbrushcolor,色指定]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `anchorvisitedcolor`
- `色指定`

各要素の意味は「説明」を参照してください。

### 説明

訪問済みアンカーの矩形内の色を変更。`\f[anchorvisitedmethod,描画方法]`の効果を受けて色が決まる点に注意。<br />
指定方法については[※下記参照](note-1.md#形状指定の方法)。

### 使用例

```sakurascript
\f[anchorvisitedbrushcolor,red]\_a[OnTest]アンカー\_a訪問済みのアンカーの形状がsquareの場合、背景色が赤色になる。
```

### 関連項目

- [list/sakura-script/choice-marker/note-1.md](list/sakura-script/choice-marker/note-1.md)

- 目次: list/sakura-script/choice-marker/index.md

---

## \f[anchorvisitedpencolor,色指定]

<!-- source: list/sakura-script/choice-marker/f-anchorvisitedpencolor.md -->
**カテゴリ:** 選択肢マーカー変更コマンド

**分類:** さくらスクリプト

**対応:** SSP

### 書式

`\f[anchorvisitedpencolor,色指定]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `anchorvisitedpencolor`
- `色指定`

各要素の意味は「説明」を参照してください。

### 説明

訪問済みアンカーの矩形枠および下線の色を変更。<br />
指定方法については[※下記参照](note-1.md#形状指定の方法)。

### 使用例

```sakurascript
\f[anchorvisitedpencolor,0,255,0]\_a[OnTest]アンカー\_a訪問済みのアンカーの形状がsquareかunderlineの場合、枠線の色が緑色になる。
```

### 関連項目

- [list/sakura-script/choice-marker/note-1.md](list/sakura-script/choice-marker/note-1.md)

- 目次: list/sakura-script/choice-marker/index.md

---

## \f[anchorvisitedfontcolor,色指定]

<!-- source: list/sakura-script/choice-marker/f-anchorvisitedfontcolor.md -->
**カテゴリ:** 選択肢マーカー変更コマンド

**分類:** さくらスクリプト

**対応:** SSP

### 書式

`\f[anchorvisitedfontcolor,色指定]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `anchorvisitedfontcolor`
- `色指定`

各要素の意味は「説明」を参照してください。

### 説明

訪問済みアンカーの文字色を変更。<br />
指定方法については[※下記参照](note-1.md#形状指定の方法)。

### 使用例

```sakurascript
\f[anchorvisitedfontcolor,default.cursor]\_a[OnTest]アンカー\_a訪問済みのアンカーの文字色を選択中選択肢と同じ色に変更する。
```

### 関連項目

- [list/sakura-script/choice-marker/note-1.md](list/sakura-script/choice-marker/note-1.md)

- 目次: list/sakura-script/choice-marker/index.md

---

## \f[anchorvisitedmethod,描画方法]

<!-- source: list/sakura-script/choice-marker/f-anchorvisitedmethod.md -->
**カテゴリ:** 選択肢マーカー変更コマンド

**分類:** さくらスクリプト

**対応:** SSP

### 書式

`\f[anchorvisitedmethod,描画方法]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `anchorvisitedmethod`
- `描画方法`

各要素の意味は「説明」を参照してください。

### 説明

訪問済みアンカーの描画方法を変更。形状がsquareまたはsquare+underlineの場合のみ有効。<br />
Win32APIのSetROP2関数で使用できる全オペレータが指定可能。<br />
defaultでバルーン設定の標準に戻る。<br />
参考：[SetROP2関数(外部サイト)](https://learn.microsoft.com/ja-jp/windows/win32/api/wingdi/nf-wingdi-setrop2)<br />
※指定は「R2\_」を含まず小文字のモード名。

### 使用例

```sakurascript
\f[anchorvisitedmethod,copypen]\f[anchorvisitedbrushcolor,red]\_a[OnTest]アンカー\_a訪問済みのアンカーの、枠内の描画方法を変更する。copypenの場合、anchorvisitedbrushcolorの色がそのまま描画される。
```

### 関連項目

- 目次: list/sakura-script/choice-marker/index.md

---

## 補足

<!-- source: list/sakura-script/choice-marker/note-1.md -->
**分類:** さくらスクリプト

### 書式

`補足`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

## 形状指定の方法

- **square**: 矩形を表示。
- **underline**: 下線を表示。
- **square+underline**: 矩形と下線を表示。
- **none**: 表示しない。
- **default**: バルーン設定の標準に戻る。

## 文字色指定の方法

基本はHTML・CSSの色の表現と似ています。<br />
\[2.8.93\] 以下のいずれにも当てはまらない値（数値でないR,G,B、16進数でない文字を含むカラーコードなど）は無視される。以前は黒として扱われることがあった。

- **R,G,B**: 赤・緑・青の三原色の明度をそれぞれ0～255の10進数値で表現し、カンマで区切る。<br />
  0,0,0で黒、255,255,255で白。
- **R%,G%,B%**: 赤・緑・青の三原色の明度をそれぞれ0～100%の百分率で表現し、カンマで区切る。<br />
  0%,0%,0%で黒、100%,100%,100%で白。
- **16進数カラーコード**: #07fのように、赤・緑・青の三原色の明度を「#」に続けて*16進数で*表現し、つなげる。<br />
  赤・緑・青それぞれ2桁ずつの計6桁か、1桁ずつの計3桁で表現できる。<br />
  16進数のアルファベット表現は大文字・小文字いずれでも可。<br />
  #000000または#000で黒、#ffffffまたは#fffで白。
- **定義済みキーワード**: red、white、blackというような色名を表すキーワード(全て小文字)で指定可能。<br />
  いわゆるX11 colorとW3C colorで定義が異なる色(green,gray等)については、W3C colorの定義。<br />
  色見本：[CSS Color Module Level 3 Extended color keywords](http://www.w3.org/TR/css3-color/#svg-color)(外部リンク)
- **default**: 色指定部分にdefaultと記述すると、指定した文字をその文字のデフォルト色に戻す。<br />
  デフォルト色は、バルーンのdescript.txtに定義されたものなど(未定義時黒)。
- **disable**: 色指定部分にdisableと記述すると、無効表示用の色に設定できる。
- **default.anchor**: 色指定部分にdefault.anchorと指定すると、指定した文字の色を選択時のアンカーのデフォルト文字色に変更。<br />
  \[2.5.76 - 通常文字列に使用可能になった\]
- **default.anchornotselect**: 色指定部分にdefault.anchornotselectと指定すると、指定した文字の色を非選択時のアンカーのデフォルト文字色に変更。<br />
  \[2.5.76 - 通常文字列に使用可能になった\]
- **default.anchorvisited**: 色指定部分にdefault.anchorvisitedと指定すると、指定した文字の色を訪問済みのアンカーのデフォルト文字色に変更。<br />
  \[2.5.76 - 通常文字列に使用可能になった\]
- **default.cursor**: *※選択肢・アンカーの文字の色に対してのみ指定可能*。<br />
  色指定部分にdefault.cursorと指定すると、指定した文字の色を選択時の選択肢のデフォルト文字色に変更。
- **default.cursornotselect**: *※選択肢・アンカーの文字の色に対してのみ指定可能*。<br />
  色指定部分にdefault.anchorと指定すると、指定した文字の色を非選択時の選択肢のデフォルト文字色に変更。
- **default.plain**: *※選択肢・アンカーの文字の色に対してのみ指定可能*。<br />
  色指定部分にdefault.plainと指定すると、指定した文字の色を普通のテキストのデフォルト文字色に変更。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/sakura-script/choice-marker/index.md

---

## \e

<!-- source: list/sakura-script/event/e.md -->
**カテゴリ:** イベントコマンド

**分類:** さくらスクリプト

**対応:** Materia / SSP / CROW / Ninix

### 書式

`\e`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

イベント、メッセージを終了する。<br />
この後に書かれたスクリプトは実行・表示されない。<br />
いくつかのさくらスクリプトの効果が終了する。

### 使用例

```sakurascript
この文章は表示される。\eここから表示されない。
```

### 関連項目

- 目次: list/sakura-script/event/index.md

---

## \-

<!-- source: list/sakura-script/event/entry.md -->
**カテゴリ:** イベントコマンド

**分類:** さくらスクリプト

**対応:** Materia / SSP / CROW / Ninix

### 書式

`\-`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

本体を終了する。<br />
SSPで複数ゴーストが起動している場合、実行したゴーストのみ終了する。

### 使用例

```sakurascript
このスクリプトの再生後、ゴーストが終了する。\-
```

### 関連項目

- 目次: list/sakura-script/event/index.md

---

## \a

<!-- source: list/sakura-script/event/a.md -->
**カテゴリ:** イベントコマンド

**分類:** さくらスクリプト

**対応:** SSP / Ninix

### 書式

`\a`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

\[旧仕様\]ランダムトークをしゃべる。<br />
スクリプトを全て本体で管理していた時代の名残で、現行仕様では[OnAITalkイベント](../../shiori-event/other/OnAITalk.md)を発生させるだけのタグ。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event/other/OnAITalk.md](list/shiori-event/other/OnAITalk.md)

- 目次: list/sakura-script/event/index.md

---

## \![updatebymyself(,オプション,オプション...)]

<!-- source: list/sakura-script/event/bang-updatebymyself.md -->
**カテゴリ:** イベントコマンド

**分類:** さくらスクリプト

**対応:** Materia / SSP / CROW / Ninix

### 書式

`\![updatebymyself(,オプション,オプション...)]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `updatebymyself(`
- `オプション`
- `オプション...)`

各要素の意味は「説明」を参照してください。

### 説明

ネットワーク更新チェックイベントを開始する。<br />
右クリックメニューやゴーストエクスプローラからユーザが行うことも出来る。<br />
オプション指定はSSPのみ。[更新オプション指定](note-1.md#補足)を参照。

### 使用例

```sakurascript
ネットワーク更新を開始。\![updatebymyself]
```

### 関連項目

- [list/sakura-script/event/note-1.md](list/sakura-script/event/note-1.md)

- 目次: list/sakura-script/event/index.md

---

## \![update,platform]

<!-- source: list/sakura-script/event/bang-update-platform.md -->
**カテゴリ:** イベントコマンド

**分類:** さくらスクリプト

**対応:** SSP / CROW

### 書式

`\![update,platform]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `update`
- `platform`

各要素の意味は「説明」を参照してください。

### 説明

本体ネットワーク更新イベントを開始する。<br />
更新があった場合、ゴーストは一旦終了([OnBasewareUpdating](../../shiori-event/boot-close-change/OnBasewareUpdating.md)、トークがなければ[OnClose](../../shiori-event/boot-close-change/OnClose.md))して再度起動する([OnBasewareUpdated](../../shiori-event/boot-close-change/OnBasewareUpdated.md)、トークがなければ[OnBoot](../../shiori-event/boot-close-change/OnBoot.md))。<br />
更新が無い場合は、ポップアップが表示されるだけでSHIORIイベントは何も発生しない。

### 使用例

```sakurascript
ベースウェアの更新を実行。\![update,platform]
```

### 関連項目

- [list/shiori-event/boot-close-change/OnBasewareUpdating.md](list/shiori-event/boot-close-change/OnBasewareUpdating.md)
- [list/shiori-event/boot-close-change/OnClose.md](list/shiori-event/boot-close-change/OnClose.md)
- [list/shiori-event/boot-close-change/OnBasewareUpdated.md](list/shiori-event/boot-close-change/OnBasewareUpdated.md)
- [list/shiori-event/boot-close-change/OnBoot.md](list/shiori-event/boot-close-change/OnBoot.md)

- 目次: list/sakura-script/event/index.md

---

## \![update,更新対象(,オプション,オプション...)]

<!-- source: list/sakura-script/event/bang-update.md -->
**カテゴリ:** イベントコマンド

**分類:** さくらスクリプト

**対応:** SSP

### 書式

`\![update,更新対象(,オプション,オプション...)]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `update`
- `更新対象(`
- `オプション`
- `オプション...)`

各要素の意味は「説明」を参照してください。

### 説明

更新対象のネットワーク更新イベントを開始する。<br />
ghost、shell、balloonが指定可能で、同時に更新する場合それぞれを「+」で区切って指定できる。<br />
更新対象をallとすると、`\![updatebymyself]`と同義。<br />
`\![update,ghost+shell+balloon]`とした場合、`\![updatebymyself]`とは異なりSSP本体設定によらず強制的に更新が実行される。<br />
ghost以外の更新時、更新があればSHIORIイベント[OnUpdateOtherReady](../../shiori-event/network-update/OnUpdateOtherReady.md)などOnUpdateがOnUpdateOtherに変わったイベンド群が通知され、すべて更新が終わった後に結果の総括として[OnUpdateResult](../../shiori-event/network-update/OnUpdateResult.md)が発生する。<br />
オプション指定はSSPのみ。[更新オプション指定](note-1.md#補足)を参照。

### 使用例

```sakurascript
シェルの更新を実行。\![update,shell]
```

### 関連項目

- [list/shiori-event/network-update/OnUpdateOtherReady.md](list/shiori-event/network-update/OnUpdateOtherReady.md)
- [list/shiori-event/network-update/OnUpdateResult.md](list/shiori-event/network-update/OnUpdateResult.md)
- [list/sakura-script/event/note-1.md](list/sakura-script/event/note-1.md)

- 目次: list/sakura-script/event/index.md

---

## \![updateother,更新対象/オプション群,...]

<!-- source: list/sakura-script/event/bang-updateother.md -->
**カテゴリ:** イベントコマンド

**分類:** さくらスクリプト

**対応:** SSP

### 書式

`\![updateother,更新対象/オプション群,...]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `updateother`
- `更新対象/オプション群`
- `...`

各要素の意味は「説明」を参照してください。

### 説明

任意の名前の更新対象のネットワーク更新イベントを開始する。起動中でないものも指定できる。<br />
以下の指定をいくつでも追加できる。<br />
--balloon=バルーン名<br />
--shell=シェル名<br />
--plugin=プラグイン名<br />
--headline=ヘッドライン名<br />
--language=言語リソース名<br />
更新があればSHIORIイベント[OnUpdateOtherReady](../../shiori-event/network-update/OnUpdateOtherReady.md)などOnUpdateがOnUpdateOtherに変わったイベンド群が通知され、すべて更新が終わった後に結果の総括として[OnUpdateResultEx](../../shiori-event/network-update/OnUpdateResultEx.md)が発生する。<br />
--option=で指定できるオプション指定はSSPのみ。[更新オプション指定](note-1.md#補足)を参照。

### 使用例

```sakurascript
プラグイン「共有変数プラグイン」「うかてん」の更新を実行。\![updateother,--plugin=共有変数プラグイン,--plugin=うかてん]
```

### 関連項目

- [list/shiori-event/network-update/OnUpdateOtherReady.md](list/shiori-event/network-update/OnUpdateOtherReady.md)
- [list/shiori-event/network-update/OnUpdateResultEx.md](list/shiori-event/network-update/OnUpdateResultEx.md)
- [list/sakura-script/event/note-1.md](list/sakura-script/event/note-1.md)

- 目次: list/sakura-script/event/index.md

---

## 補足

<!-- source: list/sakura-script/event/note-1.md -->
**分類:** さくらスクリプト

### 書式

`補足`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

## 更新オプション指定

- **checkonly**: 普通の更新イベントの代わりに、SHIORIイベント[OnUpdateCheckComplete](../../shiori-event/network-update/OnUpdateCheckComplete.md)、失敗した場合は[OnUpdateCheckFailure](../../shiori-event/network-update/OnUpdateCheckFailure.md)が通知され、更新の有無を判定でき次第処理を中断する。<br />
  すべて更新が終わった後に、結果の総括として、updateotherの時は[OnUpdateCheckResultEx](../../shiori-event/network-update/OnUpdateCheckResultEx.md)、そのほかは[OnUpdateCheckResult](../../shiori-event/network-update/OnUpdateCheckResult.md)が発生する。
- **testonly**: 本番と同じように更新ファイルのダウンロードを行うが、実際のファイルの置き換えは行わない。<br />
  SSPでは開発用パレットから実行できる"Update Full Check"と同じ挙動。
- **recovery \[SSP 2.5.26～\]**: 修復モードで更新を実行する。SSPでは設定-ゴースト(1)-修復モードへの切り替えキー有効、で設定したキーを押しながら更新した際と同じ挙動。<br />
  ローカル側にある更新定義ファイルを全部無視し、ネットワーク上からダウンロードしてきた更新定義のみを採用した上で、ローカル側の全ファイルのハッシュ値と比較し、異なるものをダウンロードする。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event/network-update/OnUpdateCheckComplete.md](list/shiori-event/network-update/OnUpdateCheckComplete.md)
- [list/shiori-event/network-update/OnUpdateCheckFailure.md](list/shiori-event/network-update/OnUpdateCheckFailure.md)
- [list/shiori-event/network-update/OnUpdateCheckResultEx.md](list/shiori-event/network-update/OnUpdateCheckResultEx.md)
- [list/shiori-event/network-update/OnUpdateCheckResult.md](list/shiori-event/network-update/OnUpdateCheckResult.md)

- 目次: list/sakura-script/event/index.md

---

## \6

<!-- source: list/sakura-script/event/6.md -->
**カテゴリ:** イベントコマンド

**分類:** さくらスクリプト

**対応:** Materia / SSP / CROW

### 書式

`\6`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

時計合わせイベントで実際に時間修正を行う。<br />
時刻サーバに繋がった時通知されるSHIORIイベント[OnSNTPCompare](../../shiori-event/sntp/OnSNTPCompare.md)で行うのが一般的。

### 使用例

```sakurascript
時間をサーバと合わせる。\6
```

### 関連項目

- [list/shiori-event/sntp/OnSNTPCompare.md](list/shiori-event/sntp/OnSNTPCompare.md)

- 目次: list/sakura-script/event/index.md

---

## \7

<!-- source: list/sakura-script/event/7.md -->
**カテゴリ:** イベントコマンド

**分類:** さくらスクリプト

**対応:** Materia / SSP

### 書式

`\7`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

時計合わせイベントを開始する。<br />
SHIORIイベント[OnSNTPBegin](../../shiori-event/sntp/OnSNTPBegin.md)が通知され、時刻サーバから時刻が取得できるとSHIORIイベント[OnSNTPCompare](../../shiori-event/sntp/OnSNTPCompare.md)が通知される。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event/sntp/OnSNTPBegin.md](list/shiori-event/sntp/OnSNTPBegin.md)
- [list/shiori-event/sntp/OnSNTPCompare.md](list/shiori-event/sntp/OnSNTPCompare.md)

- 目次: list/sakura-script/event/index.md

---

## \![executesntp]

<!-- source: list/sakura-script/event/bang-executesntp.md -->
**カテゴリ:** イベントコマンド

**分類:** さくらスクリプト

**対応:** Materia / SSP / CROW

### 書式

`\![executesntp]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `executesntp`

各要素の意味は「説明」を参照してください。

### 説明

`\7`と同じ。

### 使用例

```sakurascript
時刻サーバに問い合わせを行う。\![executesntp]
```

### 関連項目

- 目次: list/sakura-script/event/index.md

---

## \![execute,headline,ヘッドライン名]

<!-- source: list/sakura-script/event/bang-execute-headline.md -->
**カテゴリ:** イベントコマンド

**分類:** さくらスクリプト

**対応:** SSP

### 書式

`\![execute,headline,ヘッドライン名]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `execute`
- `headline`
- `ヘッドライン名`

各要素の意味は「説明」を参照してください。

### 説明

ヘッドラインセンスイベントを開始する。<br />
ヘッドライン名をrandomにするとランダムに選択。<br />
lastinstalledにすると最後にインストールされたヘッドラインを開始。

### 使用例

```sakurascript
ヘッドラインをどれか1つランダムに実行。\![execute,headline,random]
```

### 関連項目

- 目次: list/sakura-script/event/index.md

---

## \![execute,calendarplugin,カレンダープラグイン名]

<!-- source: list/sakura-script/event/bang-execute-calendarplugin.md -->
**カテゴリ:** イベントコマンド

**分類:** さくらスクリプト

**対応:** SSP 2.8.93

### 書式

`\![execute,calendarplugin,カレンダープラグイン名]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `execute`
- `calendarplugin`
- `カレンダープラグイン名`

各要素の意味は「説明」を参照してください。

### 説明

カレンダープラグイン(スケジュールセンサ)の予定取得を開始する。カレンダーのメニューからプラグインを選んだ場合と同じ。<br />
カレンダーを表示していない場合も実行される。<br />
カレンダープラグイン名をrandomにするとランダムに選択。<br />
lastinstalledにすると最後にインストールされたカレンダープラグインを実行。ただしSSPを一度終了した場合は無効。<br />
該当するカレンダープラグインがなかった場合は無視される。<br />
カレンダープラグイン名は[installedcalendarpluginname](../../shiori-event/notify/installedcalendarpluginname.md)で通知される。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event/notify/installedcalendarpluginname.md](list/shiori-event/notify/installedcalendarpluginname.md)

- 目次: list/sakura-script/event/index.md

---

## \![biff(,アカウント名)]

<!-- source: list/sakura-script/event/bang-biff.md -->
**カテゴリ:** イベントコマンド

**分類:** さくらスクリプト

**対応:** Materia / SSP (名前指定2.5) / CROW

### 書式

`\![biff(,アカウント名)]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `biff(`
- `アカウント名)`

各要素の意味は「説明」を参照してください。

### 説明

メールチェックイベントを開始する。<br />
`\![biff,アカウント名]`とすると、特定のアカウント名のメールチェックを実行できる。<br />
アカウント名は[configuredbiffname](../../shiori-event/notify/configuredbiffname.md)で通知される。

### 使用例

```sakurascript
メールチェックイベントを開始。\![biff]
```

### 関連項目

- [list/shiori-event/notify/configuredbiffname.md](list/shiori-event/notify/configuredbiffname.md)

- 目次: list/sakura-script/event/index.md

---

## \![vanishbymyself]

<!-- source: list/sakura-script/event/bang-vanishbymyself.md -->
**カテゴリ:** イベントコマンド

**分類:** さくらスクリプト

**対応:** Materia / SSP / Ninix

### 書式

`\![vanishbymyself]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `vanishbymyself`

各要素の意味は「説明」を参照してください。

### 説明

消滅指示無しで自ゴーストをアンインストールする。<br />
実行時、確認ダイアログなども出ず即実行されるため注意。<br />
削除が行われるかどうかはユーザ側のSSP設定次第。

SSPでは以下のオプションを指定可能<br />
`\![vanishbymyself,ゴースト名]` 削除後のゴースト切り替え先を指定（見つからなければSSP側で適宜自動選択）<br />
`\![vanishbymyself,--option=query]` 2.5.82 : 削除問い合わせダイアログを表示する。メニューから実行した時と同じ。

### 使用例

```
自分自身を削除。Send Boxからのサンプル入力での実行時は要注意。\![vanishbymyself]
```

### 関連項目

- 目次: list/sakura-script/event/index.md

---

## \+

<!-- source: list/sakura-script/event/plus.md -->
**カテゴリ:** イベントコマンド

**分類:** さくらスクリプト

**対応:** Materia / SSP / Ninix

### 書式

`\+`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

ランダムに他のゴーストに切り替わる。<br />
このスクリプトによる切り替えではSHIORIイベント[OnGhostChanging](../../shiori-event/boot-close-change/OnGhostChanging.md)は通知されない。

### 使用例

```sakurascript
ランダムチェンジ。\+
```

### 関連項目

- [list/shiori-event/boot-close-change/OnGhostChanging.md](list/shiori-event/boot-close-change/OnGhostChanging.md)

- 目次: list/sakura-script/event/index.md

---

## \_+

<!-- source: list/sakura-script/event/_-plus.md -->
**カテゴリ:** イベントコマンド

**分類:** さくらスクリプト

**対応:** Materia / SSP / Ninix

### 書式

`\_+`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

次の順番のゴーストに切り替わる(シーケンシャルチェンジ)。ゴーストエクスプローラで下側にいるゴーストに切り替わる。<br />
リストの一番下だった場合、リストの一番上のゴーストに切り替わる。<br />
このスクリプトによる切り替えではSHIORIイベント[OnGhostChanging](../../shiori-event/boot-close-change/OnGhostChanging.md)は通知されない。

### 使用例

```sakurascript
リストの次のゴーストへチェンジ。\_+
```

### 関連項目

- [list/shiori-event/boot-close-change/OnGhostChanging.md](list/shiori-event/boot-close-change/OnGhostChanging.md)

- 目次: list/sakura-script/event/index.md

---

## \![change,ghost,ゴースト名(,--option=raise-event)]

<!-- source: list/sakura-script/event/bang-change-ghost-option-eq-raise-event.md -->
**カテゴリ:** イベントコマンド

**分類:** さくらスクリプト

**対応:** Materia / SSP / CROW / Ninix

### 書式

`\![change,ghost,ゴースト名(,--option=raise-event)]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `change`
- `ghost`
- `ゴースト名(`
- `--option=raise-event)`

各要素の意味は「説明」を参照してください。

### 説明

そのゴーストへの切り替えを行う。<br />
ゴースト名をrandomにするとランダムチェンジ(`\+`と同様)。<br />
sequentialにするとシーケンシャルチェンジ(`\_+`と同様)。<br />
実行後、該当ゴーストがいなかった場合は無視される。

ゴースト名をlastinstalledにすると最後にインストールしたゴーストに切り替え。ただしSSPを一度終了した場合は無効。<br />
ゴースト名をrandomにするとランダムに切り替え。

\[SSP 2.9.35\] ゴースト名の代わりに、ゴーストの[UUID](../../propertysystem/property-system/general-property/uuid.md)も指定できる(名前が同じゴーストを取り違えない)。

SSP 2.4.74以降で、ゴースト名の後に--option=raise-eventとすると、メニューから切り替え操作をした場合と同じく[OnGhostChanging](../../shiori-event/boot-close-change/OnGhostChanging.md)が通知される。<br />
この場合、バルーンブレーク（通常ダブルクリック）による中止操作も可能な点に注意。<br />
指定しない場合は通知されない。

### 使用例

```sakurascript
Emily/Phase4.5に交代。\![change,ghost,Emily/Phase4.5]
```

### 関連項目

- [list/propertysystem/property-system/general-property/uuid.md](list/propertysystem/property-system/general-property/uuid.md)
- [list/shiori-event/boot-close-change/OnGhostChanging.md](list/shiori-event/boot-close-change/OnGhostChanging.md)

- 目次: list/sakura-script/event/index.md

---

## \![change,shell,シェル名(,--option=raise-event)]

<!-- source: list/sakura-script/event/bang-change-shell-option-eq-raise-event.md -->
**カテゴリ:** イベントコマンド

**分類:** さくらスクリプト

**対応:** SSP / CROW / Ninix

### 書式

`\![change,shell,シェル名(,--option=raise-event)]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `change`
- `shell`
- `シェル名(`
- `--option=raise-event)`

各要素の意味は「説明」を参照してください。

### 説明

そのシェルへの切り替えを行う。<br />
該当シェルがなかった場合は無視される。<br />
変更後SHIORIイベント[OnShellChanged](../../shiori-event/boot-close-change/OnShellChanged.md)が通知される。

シェル名をlastinstalledにすると最後にインストールしたゴーストに切り替え。ただしSSPを一度終了した場合は無効。<br />
シェル名をrandomにするとランダムに切り替え。

\[SSP 2.9.35\] シェル名の代わりに、シェルの[UUID](../../propertysystem/property-system/general-property/uuid.md)も指定できる。

SSP 2.4.74以降で、シェル名の後に--option=raise-eventとすると、メニューから切り替え操作をした場合と同じく[OnShellChanging](../../shiori-event/boot-close-change/OnShellChanging.md)が通知される。<br />
この場合、バルーンブレーク（通常ダブルクリック）による中止操作も可能な点に注意。<br />
指定しない場合は通知されない。

### 使用例

```sakurascript
masterシェルに切り替え。\![change,shell,master]
```

### 関連項目

- [list/shiori-event/boot-close-change/OnShellChanged.md](list/shiori-event/boot-close-change/OnShellChanged.md)
- [list/propertysystem/property-system/general-property/uuid.md](list/propertysystem/property-system/general-property/uuid.md)
- [list/shiori-event/boot-close-change/OnShellChanging.md](list/shiori-event/boot-close-change/OnShellChanging.md)

- 目次: list/sakura-script/event/index.md

---

## \![change,balloon,バルーン名]

<!-- source: list/sakura-script/event/bang-change-balloon.md -->
**カテゴリ:** イベントコマンド

**分類:** さくらスクリプト

**対応:** SSP / Ninix

### 書式

`\![change,balloon,バルーン名]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `change`
- `balloon`
- `バルーン名`

各要素の意味は「説明」を参照してください。

### 説明

そのバルーンへの切り替えを行う。<br />
該当バルーンがなかった場合は無視される。<br />
変更後SHIORIイベント[OnBalloonChange](../../shiori-event/boot-close-change/OnBalloonChange.md)が通知される。

バルーン名をlastinstalledにすると最後にインストールしたバルーンに切り替え。ただしSSPを一度終了した場合は無効。<br />
バルーン名をrandomにするとランダムに切り替え。

\[SSP 2.9.35\] バルーン名の代わりに、バルーンの[UUID](../../propertysystem/property-system/general-property/uuid.md)も指定できる。

### 使用例

```sakurascript
SSPデフォルト+にバルーン変更。\![change,balloon,SSPデフォルト+]
```

### 関連項目

- [list/shiori-event/boot-close-change/OnBalloonChange.md](list/shiori-event/boot-close-change/OnBalloonChange.md)
- [list/propertysystem/property-system/general-property/uuid.md](list/propertysystem/property-system/general-property/uuid.md)

- 目次: list/sakura-script/event/index.md

---

## \![change,calendarskin,カレンダースキン名]

<!-- source: list/sakura-script/event/bang-change-calendarskin.md -->
**カテゴリ:** イベントコマンド

**分類:** さくらスクリプト

**対応:** SSP 2.8.93

### 書式

`\![change,calendarskin,カレンダースキン名]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `change`
- `calendarskin`
- `カレンダースキン名`

各要素の意味は「説明」を参照してください。

### 説明

カレンダーのスキンを切り替える。カレンダーのメニューからスキンを選んだ場合と同じ。<br />
該当するカレンダースキンがなかった場合は無視される。<br />
カレンダーを一度も開いていない場合は設定だけが変更され、次にカレンダーを開いたときに反映される。

カレンダースキン名をlastinstalledにすると最後にインストールしたカレンダースキンに切り替え。ただしSSPを一度終了した場合は無効。<br />
カレンダースキン名をrandomにするとランダムに切り替え。<br />
カレンダースキン名は[installedcalendarskinname](../../shiori-event/notify/installedcalendarskinname.md)で通知される。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event/notify/installedcalendarskinname.md](list/shiori-event/notify/installedcalendarskinname.md)

- 目次: list/sakura-script/event/index.md

---

## \![call,ghost,ゴースト名(,--option=raise-event)]

<!-- source: list/sakura-script/event/bang-call-ghost-option-eq-raise-event.md -->
**カテゴリ:** イベントコマンド

**分類:** さくらスクリプト

**対応:** SSP / Ninix

### 書式

`\![call,ghost,ゴースト名(,--option=raise-event)]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `call`
- `ghost`
- `ゴースト名(`
- `--option=raise-event)`

各要素の意味は「説明」を参照してください。

### 説明

ゴースト名で指定されたゴーストを呼び出す。<br />
ゴースト名をlastinstalledにすると最後にインストールしたゴーストを呼び出し。<br />
ゴースト名をrandomにするとランダムに呼び出し。<br />
\[SSP 2.9.35\] ゴースト名の代わりに、ゴーストの[UUID](../../propertysystem/property-system/general-property/uuid.md)も指定できる(名前が同じゴーストを取り違えない)。

SSP 2.4.74以降で、ゴースト名の後に--option=raise-eventとすると、メニューから切り替え操作をした場合と同じく[OnGhostCalling](../../shiori-event/boot-close-change/OnGhostCalling.md)が通知される。<br />
指定しない場合は通知されない。

### 使用例

```sakurascript
Emily/Phase4.5を呼び出す。\![call,ghost,Emily/Phase4.5]
```

### 関連項目

- [list/propertysystem/property-system/general-property/uuid.md](list/propertysystem/property-system/general-property/uuid.md)
- [list/shiori-event/boot-close-change/OnGhostCalling.md](list/shiori-event/boot-close-change/OnGhostCalling.md)

- 目次: list/sakura-script/event/index.md

---

## \v

<!-- source: list/sakura-script/event/v.md -->
**カテゴリ:** イベントコマンド

**分類:** さくらスクリプト

**対応:** Materia / SSP / Ninix

### 書式

`\v`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

手前に表示する。このスクリプト以降、常に最前面に表示されるようになる。<br />
ただしスコープごとの重なり(本体側と相方側どちらが上にくるか)はユーザの操作次第。

ゴースト終了まで有効。

### 使用例

```sakurascript
\vこのスクリプト以降、最前面に表示されるようになる。
```

### 関連項目

- 目次: list/sakura-script/event/index.md

---

## \![set,windowstate,stayontop]

<!-- source: list/sakura-script/event/bang-set-windowstate-stayontop.md -->
**カテゴリ:** イベントコマンド

**分類:** さくらスクリプト

**対応:** Materia / SSP / CROW / Ninix

### 書式

`\![set,windowstate,stayontop]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `set`
- `windowstate`
- `stayontop`

各要素の意味は「説明」を参照してください。

### 説明

手前に表示する。このスクリプト以降、常に最前面に表示されるようになる。

ゴースト終了まで有効。

### 使用例

```sakurascript
\![set,windowstate,stayontop]このスクリプト以降、最前面に表示されるようになる。
```

### 関連項目

- 目次: list/sakura-script/event/index.md

---

## \![set,windowstate,!stayontop]

<!-- source: list/sakura-script/event/bang-set-windowstate-bang-stayontop.md -->
**カテゴリ:** イベントコマンド

**分類:** さくらスクリプト

**対応:** Materia / SSP / CROW / Ninix

### 書式

`\![set,windowstate,!stayontop]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `set`
- `windowstate`
- `!stayontop`

各要素の意味は「説明」を参照してください。

### 説明

手前に表示しない。このスクリプト以降、他のウィンドウと同様に重なりが処理される。

ゴースト終了まで有効。

### 使用例

```sakurascript
\![set,windowstate,!stayontop]このスクリプト以降、アクティブなウインドウが手前に表示されるようになる。
```

### 関連項目

- 目次: list/sakura-script/event/index.md

---

## \![set,windowstate,minimize]

<!-- source: list/sakura-script/event/bang-set-windowstate-minimize.md -->
**カテゴリ:** イベントコマンド

**分類:** さくらスクリプト

**対応:** Materia / SSP

### 書式

`\![set,windowstate,minimize]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `set`
- `windowstate`
- `minimize`

各要素の意味は「説明」を参照してください。

### 説明

最小化する。

### 使用例

```sakurascript
最小化。\![set,windowstate,minimize]
```

### 関連項目

- 目次: list/sakura-script/event/index.md

---

## \![save,wallpaper]

<!-- source: list/sakura-script/event/bang-save-wallpaper.md -->
**カテゴリ:** イベントコマンド

**分類:** さくらスクリプト

**対応:** SSP 2.8.11

### 書式

`\![save,wallpaper]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `save`
- `wallpaper`

各要素の意味は「説明」を参照してください。

### 説明

現在の壁紙をいったん保存し、restoreで復帰できるようにする。<br />
\[2.8.93\] ウインドウモード中は、OSの壁紙ではなくウインドウモードの背景（背景の種類・画像・配置・色）を保存する。通常モードで保存した内容とは別に保持される。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/sakura-script/event/index.md

---

## \![restore,wallpaper]

<!-- source: list/sakura-script/event/bang-restore-wallpaper.md -->
**カテゴリ:** イベントコマンド

**分類:** さくらスクリプト

**対応:** SSP 2.8.11

### 書式

`\![restore,wallpaper]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `restore`
- `wallpaper`

各要素の意味は「説明」を参照してください。

### 説明

save,wallpaperで保存された壁紙を復帰する。<br />
\[2.8.93\] ウインドウモード中は、ウインドウモード中にsave,wallpaperで保存した背景をウインドウモードの背景へ復帰する（OSの壁紙は変更しない）。ウインドウモードで保存したことがなければ何もしない。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/sakura-script/event/index.md

---

## \![set,wallpaper,ファイル名,オプション]

<!-- source: list/sakura-script/event/bang-set-wallpaper.md -->
**カテゴリ:** イベントコマンド

**分類:** さくらスクリプト

**対応:** SSP / Ninix

### 書式

`\![set,wallpaper,ファイル名,オプション]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `set`
- `wallpaper`
- `ファイル名`
- `オプション`

各要素の意味は「説明」を参照してください。

### 説明

指定したファイルを壁紙にする。<br />
ファイル名には、絶対パスの他、相対パスが使用可能。相対パスは\[実行したゴーストのフォルダ\]/ghost/master、\[実行したゴーストのフォルダ\]、SSPのフォルダの順に探す。<br />
先頭が!の場合はSSPのフォルダから、\\または/の場合はSSPのあるドライブのルートからの相対パスとみなす。<br />
ファイル名を指定しないか空にすると壁紙設定が解除される(壁紙のない、背景色だけの状態になる)。<br />
オプションは以下の通り。

- **center**: 中央表示（省略時デフォルト）
- **tile**: 並べて表示する（タイリング）
- **stretch**: 画像の縦横比を無視して、モニタいっぱいに拡大する。
- **stretch-x**: 画像の横幅をモニタ幅いっぱいに合わせるようにして、縦横比を考慮して拡大する。Windows 7以降のみ。
- **stretch-y**: 画像の高さをモニタ高さいっぱいに合わせるようにして、縦横比を考慮して拡大する。Windows 7以降のみ。
- **fit**: 画像の縦横比を保ったまま、画像全体がモニタに収まるように拡大縮小する。余白には背景色が表示される。
- **fill**: 画像の縦横比を保ったまま、モニタ全体を覆うように拡大縮小する。はみ出した部分は表示されない。
- **span**: マルチモニタ環境において、全モニタに渡るように拡大する。Windows 10以降のみ。

\[2.8.93\] 以下の形式でも指定できる。--で始まる引数は順不同で、上記のファイル名・オプションによる指定と混在してもよい（--で始まらない引数は、現れた順にファイル名・オプションとみなす）。

- **--file=ファイル名**: 壁紙にするファイル。上記のファイル名と同じ。
- **--position=配置**: 画像の配置。上記のオプションと同じ値を指定する。省略時はcenter。
- **--color=色指定**: 背景色（画像の余白や、画像を指定しない場合の単色背景に使われる色）。[文字色指定の方法](../choice-marker/note-1.md#形状指定の方法)のうち、R,G,B・R%,G%,B%・16進数カラーコード・定義済みキーワードが使用可能。<br />
  R,G,Bのようにカンマを含む書式は、"--color=255,128,0"のように引数全体をダブルクォートで囲むこと。<br />
  色として解釈できない値を指定した場合、このタグは何もしない。

\[2.8.93\] ファイル名と--colorの有無によって、以下のように動作する。

- **ファイル名のみ**: 画像を壁紙にする。背景色は変更しない。
- **ファイル名と--color**: 画像を壁紙にし、背景色も変更する。
- **--colorのみ**: 画像なしの、指定色の単色背景にする。
- **どちらもなし**: 壁紙設定を解除する（壁紙を外し、背景色だけの状態にする。背景色は変更しない）。

\[2.8.93\] ウインドウモードで動作中は、OSの壁紙を変更せず、そのゴーストが表示されているウインドウモードのウインドウの背景を変更する（全ゴーストで1つのウインドウを共有している場合は、全ゴーストの背景が変わる）。<br />
背景の設定は「背景 - 画像」扱いになり、SSP終了後も保持される。<br />
配置はspanのみfillと同じ扱いになる。--colorを省略した場合、背景色は画像の主な色になる。<br />
ファイル名も--colorも指定しない場合は、背景を「背景 - デスクトップ」（OSの壁紙を再現する設定）に戻す。<br />
画像ファイルのドラッグ＆ドロップによる壁紙変更も、同様にウインドウモードの背景を変更する。

### 使用例

```sakurascript
Emily/Phase4.5のサムネイルを壁紙にする。\![set,wallpaper,ghost/emily4/thumbnail.png]
```

```sakurascript
画像全体が収まるように表示し、余白を紺色にする。\![set,wallpaper,--file=ghost/emily4/thumbnail.png,--position=fit,--color=navy]
```

```sakurascript
画像なしの単色背景にする。\![set,wallpaper,"--color=32,64,96"]
```

### 関連項目

- [list/sakura-script/choice-marker/note-1.md](list/sakura-script/choice-marker/note-1.md)

- 目次: list/sakura-script/event/index.md

---

## \![set,tasktrayicon,ファイル名.ico,テキスト(,--duration=待機時間(,--runcount=繰り返し回数)(,--interval=再生間隔))]

<!-- source: list/sakura-script/event/bang-set-tasktrayicon-.ico-duration-eq-runcount-eq.md -->
**カテゴリ:** イベントコマンド

**分類:** さくらスクリプト

**対応:** SSP

### 書式

`\![set,tasktrayicon,ファイル名.ico,テキスト(,--duration=待機時間(,--runcount=繰り返し回数)(,--interval=再生間隔))]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `set`
- `tasktrayicon`
- `ファイル名.ico`
- `テキスト(`
- `--duration=待機時間(`
- `--runcount=繰り返し回数)(`
- `--interval=再生間隔))`

各要素の意味は「説明」を参照してください。

### 説明

指定したアイコンファイルを通知領域（タスクトレイ）のアイコンに適用する。<br />
ファイル名には、\[実行したゴーストのフォルダ\]から、または\[実行したゴーストのフォルダ\]/ghost/masterからの相対パスが使用可能。<br />
テキストはアイコンにマウスを重ねたときの表示、省略可。デフォルトでは「SSP/Emily/Phase4.5」など、SSP/\[起動中のゴースト名\]。<br />
--duration=待機時間(ms)を指定すると、アイコンをアニメーションさせることができる。この時、ファイル名.icoを指定すると、ファイル名00.ico・ファイル名01.ico…のように後ろの数字順に複数読み込んで、指定した待機時間（ミリ秒）ごとにアニメーション表示する。 \[SSP 2.5.58～\]<br />
さらに --runcount を指定するとアニメーションの繰り返し回数を設定できる。指定がない場合は無限に繰り返す。 \[SSP 2.5.59～\]

## アニメーション画像の指定

ファイル名には .ico のほか、アニメーション画像（ANI・GIF・APNG・WebP）や静止画（PNGなど）も指定できる。連番の.icoを用意しなくても、画像1枚でアニメーションさせられる。 \[SSP 2.9.40～\]

- アニメーション画像はファイルに入っている各コマの待ち時間とループ回数のとおりに動く。--duration は不要。
- --duration=待機時間(ms)を指定すると、全コマの待ち時間をその値に上書きする（下限は50ミリ秒）。
- コマ画像は通知領域のアイコンの大きさに縮小して使う（表示倍率100%で16px角、150%で24px角、200%で32px角。表示倍率が変わると、新しい大きさで作り直す）。正方形でない画像は比率を保ったまま中央に収める。
- .ico（連番を含む）は従来どおり、--duration を指定したときだけアニメーションする。
- この指定はSSPのみで使える。他のベースウェアは .ico しか読めない。

## 再生のしかた

--interval=再生間隔 で、アニメーションが動くタイミングを指定できる（SSPのみ）。語は surfaces.txt の[アニメーションインターバル](../../../descript/shell-surfaces/surface-brace/h-animationinterval/introduction_animationinterval.md)と同じ。 \[SSP 2.9.40～\]

| 再生間隔 | 動き |
| --- | --- |
| always | 止まらず無限に繰り返す。ファイルが持つループ回数は無視する。 |
| runonce | 1回再生して止まる。 |
| runcount,N | N回再生して止まる。--runcount=N と同じ。 |
| never | 再生しない。1コマ目で止まっている。 |
| rarely | 毎秒4分の1の確率で1回再生する。 |
| sometimes | 毎秒2分の1の確率で1回再生する。 |
| random,N | 毎秒N分の1の確率で1回再生する。Nを省略すると2。 |
| periodic,N | 再生が終わってからN秒ごとに1回再生する。Nを省略すると1。 |

- どれも再生が終わったら最後のコマで止まる（surfaces.txtのアニメーションと同じ）。random・periodic・rarely・sometimes は最初は1コマ目で止まっていて、再生のたびに1コマ目から始まる。再生のあと先頭の絵に戻したいときは、最後のコマを先頭と同じ絵にしておく。
- --interval を指定しないときは、--runcount があればそれに従い、なければファイルが持つループ回数に従う（ANI は無限。GIF は NETSCAPE 拡張が無ければ1回で止まる）。連番の.icoは無限。
- --interval と --runcount の両方を指定したら --interval が優先される。ただし random・periodic・rarely・sometimes では、1回の再生あたりの繰り返し回数として --runcount が使われる（指定がなければ1回）。
- `--interval=random,5` のようにカンマで区切って書ける（`--interval=random:5` とも書ける）。
- 指定した --duration・--runcount・--interval はゴーストの最小化・復帰のあとも保たれる。アイコンを既定に戻すときは、ファイル名を空にして `\![set,tasktrayicon,]` と実行する（テキストは戻らない）。テキストも含めて戻すときは、下の `--reset` を使う。

## 指定をすべて取り消す（--reset）

`\![set,tasktrayicon,--reset]` のように、ファイル名の代わりに --reset を書くと、このタグで指定したものをすべて取り消して、descript.txt の指定に戻す。 \[SSP 2.9.40～\]

- ファイル名・テキスト・--duration・--runcount・--interval が取り消される。
- アイコンは descript.txt の[icon](../../../descript/ghost/descript-txt/icon.md)（最小化中は[icon.minimize](../../../descript/ghost/descript-txt/icon.minimize.md)）に、テキストは既定の「SSP/\[起動中のゴースト名\]」（最小化中は「SSP\[Minimize\]/\[起動中のゴースト名\]」）に戻る。
- --reset のあとに書いた引数は無視される。
- ファイル名を空にした `\![set,tasktrayicon,]` はアイコンだけを戻し、このタグで指定したテキストはそのまま残る。

descript.txtの[icon](../../../descript/ghost/descript-txt/icon.md)・[icon.minimize](../../../descript/ghost/descript-txt/icon.minimize.md)で指定したアイコンも同じようにアニメーションさせられる（再生のしかたは[icon.interval](../../../descript/ghost/descript-txt/icon.interval.md)・[icon.minimize.interval](../../../descript/ghost/descript-txt/icon.minimize.interval.md)で指定する）。

### 使用例

```sakurascript
\![set,tasktrayicon,normal.ico,ゴースト/通常モード]アイコンを[実行したゴーストのフォルダ]/ghost/masterにあるnormal.icoにし、マウスオン時のメッセージを「ゴースト/通常モード」に変更する。
```

```sakurascript
\![set,tasktrayicon,alert.gif,通知あり,--interval=periodic,10]アイコンを alert.gif のアニメーションにし、再生が終わるたびに10秒待ってからもう一度再生する。
```

```sakurascript
\![set,tasktrayicon,--reset]このタグで指定したアイコンとテキストをすべて取り消して、descript.txtの指定に戻す。
```

### 関連項目

- [descript/shell-surfaces/surface-brace/h-animationinterval/introduction_animationinterval.md](descript/shell-surfaces/surface-brace/h-animationinterval/introduction_animationinterval.md)
- [descript/ghost/descript-txt/icon.md](descript/ghost/descript-txt/icon.md)
- [descript/ghost/descript-txt/icon.minimize.md](descript/ghost/descript-txt/icon.minimize.md)
- [descript/ghost/descript-txt/icon.interval.md](descript/ghost/descript-txt/icon.interval.md)
- [descript/ghost/descript-txt/icon.minimize.interval.md](descript/ghost/descript-txt/icon.minimize.interval.md)

- 目次: list/sakura-script/event/index.md

---

## \![set,trayballoon,オプション,オプション,オプション...]

<!-- source: list/sakura-script/event/bang-set-trayballoon.md -->
**カテゴリ:** イベントコマンド

**分類:** さくらスクリプト

**対応:** SSP

### 書式

`\![set,trayballoon,オプション,オプション,オプション...]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `set`
- `trayballoon`
- `オプション`
- `オプション`
- `オプション...`

各要素の意味は「説明」を参照してください。

### 説明

トレイアイコンからバルーンを表示する。<br />
バルーンをクリックして消した時にOnTrayBalloonClickが発生。<br />
タイムアウトした時や閉じるボタンで閉じた時にOnTrayBalloonTimeoutが発生。<br />
指定できるオプションは以下。

Windows 10以降で、ファイルの関連付けの設定が「ショートカットのみ」以上の場合(キオスクモード・読み取り専用モードを除く。設定の変更は次回起動から反映)は、バルーンの代わりにトースト通知で表示し、通知センターに残るようになる。この場合トレイアイコン側には表示しない。条件を満たさない場合や表示に失敗した場合は従来どおりバルーンで表示する。<br />
トースト通知では、クリックした時にOnTrayBalloonClick、閉じるボタンで閉じた時や時間切れで通知センターに移った時にOnTrayBalloonTimeoutが発生する。通知センターに移った後にクリックしてもイベントは発生しない。\[2.9.14\]

- **--text=テキスト**: バルーンに表示する文字列、複数指定で複数行に。(必須)
- **--title=タイトル**: バルーンのタイトル。
- **--icon=アイコン設定名**: バルーンに表示されるアイコンの設定。<br />
  トースト通知では、アイコンは本文の左に表示される。\[2.9.14\]
- **info**: 情報アイコン
- **error**: エラーアイコン
- **warning**: 警告アイコン
- **none**: なし
- **--timeout=秒数**: バルーンの表示時間(単位＝秒)。10～30秒の間でのみ指定可。Windows 7以降では無視される。トースト通知でも無視される。\[2.9.14\]

### 使用例

```sakurascript
\![set,trayballoon,--text=何らかのエラーにより、処理が失敗しました,--title=エラーが発生しました,--icon=error]
```

### 関連項目

- 目次: list/sakura-script/event/index.md

---

## \![set,otherghosttalk,true|false|before|after]

<!-- source: list/sakura-script/event/bang-set-otherghosttalk-true-false-before-after.md -->
**カテゴリ:** イベントコマンド

**分類:** さくらスクリプト

**対応:** SSP / Ninix

### 書式

`\![set,otherghosttalk,true|false|before|after]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `set`
- `otherghosttalk`
- `true|false|before|after`

各要素の意味は「説明」を参照してください。

### 説明

[OnOtherGhostTalk](../../shiori-event/other/OnOtherGhostTalk.md)を通知するかどうかを設定。初期値false。<br />
false以外を設定すると、同時起動している他ゴーストが喋った時OnOtherGhostTalkが通知されるようになる。<br />
beforeを指定すると喋る前、afterを指定すると喋った後に通知。trueはafterと同じ。

ゴースト終了まで有効。

### 使用例

```sakurascript
							\![set,otherghosttalk,true]これ以降、同時に起動しているゴーストが何か喋り終わるたびに、OnOtherGhostTalkが通知されるようになる。
```

### 関連項目

- [list/shiori-event/other/OnOtherGhostTalk.md](list/shiori-event/other/OnOtherGhostTalk.md)

- 目次: list/sakura-script/event/index.md

---

## \![set,othersurfacechange,trueかfalse]

<!-- source: list/sakura-script/event/bang-set-othersurfacechange-true-false.md -->
**カテゴリ:** イベントコマンド

**分類:** さくらスクリプト

**対応:** SSP / Ninix

### 書式

`\![set,othersurfacechange,trueかfalse]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `set`
- `othersurfacechange`
- `trueかfalse`

各要素の意味は「説明」を参照してください。

### 説明

[OnOtherSurfaceChange](../../shiori-event/surface/OnOtherSurfaceChange.md)を通知するかどうかを設定。初期値false。<br />
trueで有効になり、同時起動している他ゴーストのサーフェスが変わるとOnOtherSurfaceChangeが通知されるようになる。

### 使用例

```sakurascript
							\![set,othersurfacechange,true]これ以降、同時に起動しているゴーストのサーフェスが変わるたびに、OnOtherSurfaceChangeが通知されるようになる。
```

### 関連項目

- [list/shiori-event/surface/OnOtherSurfaceChange.md](list/shiori-event/surface/OnOtherSurfaceChange.md)

- 目次: list/sakura-script/event/index.md

---

## \![raise,イベント名,r0,r1,r2...]

<!-- source: list/sakura-script/event/bang-raise-r0-r1-r2.md -->
**カテゴリ:** イベントコマンド

**分類:** さくらスクリプト

**対応:** Materia / SSP / CROW / Ninix

### 書式

`\![raise,イベント名,r0,r1,r2...]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `raise`
- `イベント名`
- `r0`
- `r1`
- `r2...`

各要素の意味は「説明」を参照してください。

### 説明

イベントを実行する。<br />
第3引数以降はReference0以降に順番に格納される。

### 使用例

```sakurascript
このトークの末端にあるraiseが再生された時、SHIORIイベント「OnRaiseTest」がSSPから通知される。Reference0には「test」が入っている。\![raise,OnRaiseTest,test]
```

### 関連項目

- 目次: list/sakura-script/event/index.md

---

## \![embed,イベント名,r0,r1,r2...]

<!-- source: list/sakura-script/event/bang-embed-r0-r1-r2.md -->
**カテゴリ:** イベントコマンド

**分類:** さくらスクリプト

**対応:** SSP / Ninix

### 書式

`\![embed,イベント名,r0,r1,r2...]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `embed`
- `イベント名`
- `r0`
- `r1`
- `r2...`

各要素の意味は「説明」を参照してください。

### 説明

イベントの実行結果を現在実行中のスクリプトのこのタグ内に**「埋め込む」**特殊タグ。<br />
オプション部分の使い方は`\![raise]`と同じで、第3引数以降はReference0以降に順番に格納される。

実行中に`\![embed]`タグに遭遇すると、指定したイベント呼び出しが行われ、結果(Result)が返された場合には、`\![embed]`タグ全体がその結果文字列に置き換えられ、置き換えられた文字列の1文字目からスクリプト実行を続行する。<br />
(※里々の実行中SAORI呼び出し"sync"の仕組みをより広範囲・汎用的に提供するための機能)

置き換えたあとも、実行済みの部分はスクリプトに残る。`\![embed]`を繰り返して長く動かすスクリプトでは、[`\![embedrestart]`](bang-embedrestart-r0-r1-r2.md)を使うと、スクリプトが膨らまない。 \[SSP 2.9.43～\]

当初プロパティシステムと合わせて使用し、プロパティシステム呼び出し自体は結果を返さず、直後に埋め込んだ`\![embed]`タグで結果に応じて動的に処理を変えるのを「1回のスクリプト実行内で」行う機構として実装されたが、特にそのような縛りはなく、スクリプト実行に同期させて同時に何か処理したい場合すべてに使える仕様である。

### 使用例

```sakurascript
このトークの最後に、SHIORIイベント「OnEmbedTest」の実行結果が表示される。raiseと違いスクリプトが1つなので、スクリプト終了で効果が切れるさくらスクリプト(フォント変更など)が持続する。\![embed,OnEmbedTest]
```

```sakurascript
里々のテンプレートでこのスクリプトを実行した場合は、この文の後にランダムトークがくっつく。\![embed,OnTalk]
```

### 関連項目

- [list/sakura-script/event/bang-embedrestart-r0-r1-r2.md](list/sakura-script/event/bang-embedrestart-r0-r1-r2.md)

- 目次: list/sakura-script/event/index.md

---

## \![embedrestart,イベント名,r0,r1,r2...]

<!-- source: list/sakura-script/event/bang-embedrestart-r0-r1-r2.md -->
**カテゴリ:** イベントコマンド

**分類:** さくらスクリプト

**対応:** SSP 2.9.43

### 書式

`\![embedrestart,イベント名,r0,r1,r2...]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `embedrestart`
- `イベント名`
- `r0`
- `r1`
- `r2...`

各要素の意味は「説明」を参照してください。

### 説明

[`\![embed]`](bang-embed-r0-r1-r2.md)と同じくイベントを呼び出すが、結果をこのタグの位置に埋め込むのではなく、**結果だけを新しいスクリプトにして、その1文字目から実行し直す**特殊タグ。<br />
オプション部分の使い方は`\![raise]`と同じで、第3引数以降はReference0以降に順番に格納される。

結果(Result)が返された場合、それまでのスクリプトは、このタグより前(実行済みの部分)も後ろ(まだ実行していない部分)も捨てられる。結果が返されなかった場合は、`\![embed]`と同じく何もせず、このタグの次から実行を続ける。

スクリプトは1つのまま続くので、スコープ・フォント変更などスクリプト終了で切れる効果や、`\__w[ミリ秒]`の基準時刻(スクリプトの開始か、直前の`\__w[clear]`)は引き継がれる。`\__w`で一定の間隔を刻むときは、`\![embed]`のときと同じく、基準時刻からの累積で書く。

`\![embed]`は実行済みの部分を残したまま結果をつなぐので、`\![embed]`を繰り返して長く動かすスクリプト(アニメーションのループなど)は、繰り返すほど長くなり、メモリを使い続ける。`\![embedrestart]`なら、残るのは最後に返した結果だけになる。

これに対応していないSSPでは、普通の`\![embed]`として動く。

### 使用例

```sakurascript
\0\s[0]\![embedrestart,OnLoopFrame]
```

OnLoopFrameが、1コマ分の処理のあとに自分自身を呼ぶスクリプトを返すと、スクリプトが膨らまないループになる。次の例は、50ミリ秒ごとにコマを進めるループで、Reference0(コマ番号)が20のときにOnLoopFrameが返すもの。`\__w`は、次のコマ(21コマ目)の時刻を、スクリプトの開始からの累積で書く。

```sakurascript
\i[100]\__w[1050]\![embedrestart,OnLoopFrame,21]
```

### 関連項目

- [list/sakura-script/event/bang-embed-r0-r1-r2.md](list/sakura-script/event/bang-embed-r0-r1-r2.md)

- 目次: list/sakura-script/event/index.md

---

## \![timerraise,時間,繰り返すか否か,イベント名,r0,r1,r2...]

<!-- source: list/sakura-script/event/bang-timerraise-r0-r1-r2.md -->
**カテゴリ:** イベントコマンド

**分類:** さくらスクリプト

**対応:** SSP

### 書式

`\![timerraise,時間,繰り返すか否か,イベント名,r0,r1,r2...]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `timerraise`
- `時間`
- `繰り返すか否か`
- `イベント名`
- `r0`
- `r1`
- `r2...`

各要素の意味は「説明」を参照してください。

### 説明

「時間」に待ち時間(ミリ秒)を指定してイベントを実行する。<br />
「繰り返すか否か」は0で指定時間ごとに繰り返しイベントが発生し、1以上で一回のみイベントが発生。<br />
第5引数以降はreference。<br />
別名のイベントはそれぞれに実行可能だが、同名のイベントに対して繰り返し実行した場合は上書きされる。<br />
同じイベント名で時間が0のさくらスクリプトを実行するとキャンセルできる。<br />
タイマーはネットワーク更新後も引き継がれる。

「繰り返すか否か」が0の場合、指定したイベント発生まで有効。「繰り返すか否か」が1以上の場合、ゴースト終了まで有効。

### 使用例

```sakurascript
\![timerraise,5000,1,OnTimerraiseTest,test]5秒後(5000ミリ秒)後に、OnTimerraiseTestが発生する。さくらスクリプトが実行された瞬間から時間をカウントする。\![timerraise,0,1,OnTimerraiseTest]ここで先ほどのタイマー予約をキャンセル。
```

### 関連項目

- 目次: list/sakura-script/event/index.md

---

## \![raiseother,ゴースト名,イベント名,r0,r1,r2...]

<!-- source: list/sakura-script/event/bang-raiseother-r0-r1-r2.md -->
**カテゴリ:** イベントコマンド

**分類:** さくらスクリプト

**対応:** SSP / Ninix

### 書式

`\![raiseother,ゴースト名,イベント名,r0,r1,r2...]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `raiseother`
- `ゴースト名`
- `イベント名`
- `r0`
- `r1`
- `r2...`

各要素の意味は「説明」を参照してください。

### 説明

起動している他のゴーストへイベントを通知する。<br />
第4引数以降はreference。<br />
ゴースト名を「\_\_SYSTEM_ALL_GHOST\_\_」とすると起動している全てのゴーストに通知。<br />
ゴースト名は直接指定のみ、バイト値1区切りで複数指定可。<br />
\[SSP 2.9.35\] ゴースト名の代わりに、起動しているゴーストの[UUID](../../propertysystem/property-system/general-property/uuid.md)も指定できる。同じUUIDのゴーストが複数起動している場合は、表示中のゴースト、なければ起動中のゴーストの並びの先頭のものに通知する。

### 使用例

```sakurascript
\![raiseother,Emily/Phase4.5,OnRoastedPotate,sweet potato]Emily/Phase4.5が同時起動していれば、Emily/Phase4.5にOnRoastedPotateを通知。Reference0には「sweet potato」が入っている。
```

### 関連項目

- [list/propertysystem/property-system/general-property/uuid.md](list/propertysystem/property-system/general-property/uuid.md)

- 目次: list/sakura-script/event/index.md

---

## \![timerraiseother,時間,繰り返すか否か,ゴースト名,イベント名,r0,r1,r2...]

<!-- source: list/sakura-script/event/bang-timerraiseother-r0-r1-r2.md -->
**カテゴリ:** イベントコマンド

**分類:** さくらスクリプト

**対応:** SSP

### 書式

`\![timerraiseother,時間,繰り返すか否か,ゴースト名,イベント名,r0,r1,r2...]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `timerraiseother`
- `時間`
- `繰り返すか否か`
- `ゴースト名`
- `イベント名`
- `r0`
- `r1`
- `r2...`

各要素の意味は「説明」を参照してください。

### 説明

待ち時間(ミリ秒)を指定して起動している他のゴーストへイベントを通知する。<br />
「繰り返すか否か」は0で指定時間ごとに繰り返しイベントが発生し、1以上で一回のみイベントが発生。<br />
第6引数以降はreference。<br />
別名のイベントはそれぞれに実行可能だが、同名のイベントに対して繰り返し実行した場合は上書きされる。<br />
同じイベント名で時間が0のさくらスクリプトを実行するとキャンセルできる。<br />
ゴースト名を\_\_SYSTEM_ALL_GHOST\_\_とすると起動している全てのゴーストに通知。<br />
ゴースト名はバイト値1区切りで複数指定可。<br />
\[SSP 2.9.35\] ゴースト名の代わりに、起動しているゴーストの[UUID](../../propertysystem/property-system/general-property/uuid.md)も指定できる([raiseother](bang-raiseother-r0-r1-r2.md)と同じ)。宛先は、タイマーを設定したときではなく、イベントを通知するたびに決められる。

### 使用例

```sakurascript
\![timerraiseother,30000,0,Emily/Phase4.5,OnRoastedPotate,sweet potato]Emily/Phase4.5が同時起動していれば、Emily/Phase4.5に30秒(30000ミリ秒)おきに繰り返しOnRoastedPotateを通知。Reference0には「sweet potato」が入っている。\![timerraiseother,0,1,Emily/Phase4.5,OnRoastedPotate]ここで繰り返し通知をキャンセル。
```

### 関連項目

- [list/propertysystem/property-system/general-property/uuid.md](list/propertysystem/property-system/general-property/uuid.md)
- [list/sakura-script/event/bang-raiseother-r0-r1-r2.md](list/sakura-script/event/bang-raiseother-r0-r1-r2.md)

- 目次: list/sakura-script/event/index.md

---

## \![raiseplugin,プラグインのIDまたは名前,イベント名,r0,r1,r2...]

<!-- source: list/sakura-script/event/bang-raiseplugin-ID-r0-r1-r2.md -->
**カテゴリ:** イベントコマンド

**分類:** さくらスクリプト

**対応:** SSP

### 書式

`\![raiseplugin,プラグインのIDまたは名前,イベント名,r0,r1,r2...]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `raiseplugin`
- `プラグインのIDまたは名前`
- `イベント名`
- `r0`
- `r1`
- `r2...`

各要素の意味は「説明」を参照してください。

### 説明

プラグインに指定したイベントを送信する。<br />
プラグイン名をrandomにするとランダムに選択。<br />
\[SSP 2.9.35\] プラグインの[UUID](../../propertysystem/property-system/general-property/uuid.md)も指定できる。IDまたは名前に一致しなかったときに照合する。<br />
lastinstalledにすると最後にインストールされたプラグインを開始。

### 使用例

```sakurascript
\![raiseplugin,スタンプ帳,OnStampAdd,[実行したゴーストのフォルダ]/ghost/master/stamp.png,マイスタンプ,スタンプを押したよ。よろしくね。]プラグイン「スタンプ帳」に、[実行したゴーストのフォルダ]/ghost/master/stamp.pngの画像とメッセージを登録する。
```

### 関連項目

- [list/propertysystem/property-system/general-property/uuid.md](list/propertysystem/property-system/general-property/uuid.md)

- 目次: list/sakura-script/event/index.md

---

## \![timerraiseplugin,時間,繰り返すか否か,プラグインのIDまたは名前,イベント名,r0,r1,r2...]

<!-- source: list/sakura-script/event/bang-timerraiseplugin-ID-r0-r1-r2.md -->
**カテゴリ:** イベントコマンド

**分類:** さくらスクリプト

**対応:** SSP

### 書式

`\![timerraiseplugin,時間,繰り返すか否か,プラグインのIDまたは名前,イベント名,r0,r1,r2...]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `timerraiseplugin`
- `時間`
- `繰り返すか否か`
- `プラグインのIDまたは名前`
- `イベント名`
- `r0`
- `r1`
- `r2...`

各要素の意味は「説明」を参照してください。

### 説明

待ち時間(ミリ秒)を指定してプラグインに指定したイベントを送信する。<br />
「繰り返すか否か」は0で指定時間ごとに繰り返しイベントが発生し、1以上で一回のみイベントが発生。<br />
別名のイベントはそれぞれに実行可能だが、同名のイベントに対して繰り返し実行した場合は上書きされる。<br />
同じイベント名で時間が0のさくらスクリプトを実行するとキャンセルできる。<br />
\[SSP 2.9.35\] プラグインの[UUID](../../propertysystem/property-system/general-property/uuid.md)も指定できる([raiseplugin](bang-raiseplugin-ID-r0-r1-r2.md)と同じ)。宛先は、タイマーを設定したときではなく、イベントを送信するたびに決められる。

### 使用例

```sakurascript
\![timerraiseplugin,60000,0,実体化,OnMenuExec]プラグイン「実体化」を60秒(60000ミリ秒)おきに繰り返し実行。\![timerraiseplugin,0,0,実体化,OnMenuExec]ここで繰り返し実行をキャンセル。
```

### 関連項目

- [list/propertysystem/property-system/general-property/uuid.md](list/propertysystem/property-system/general-property/uuid.md)
- [list/sakura-script/event/bang-raiseplugin-ID-r0-r1-r2.md](list/sakura-script/event/bang-raiseplugin-ID-r0-r1-r2.md)

- 目次: list/sakura-script/event/index.md

---

## \![notify,イベント名,r0,r1,r2...]

<!-- source: list/sakura-script/event/bang-notify-r0-r1-r2.md -->
**カテゴリ:** イベントコマンド

**分類:** さくらスクリプト

**対応:** SSP

### 書式

`\![notify,イベント名,r0,r1,r2...]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `notify`
- `イベント名`
- `r0`
- `r1`
- `r2...`

各要素の意味は「説明」を参照してください。

### 説明

raiseと同じで、違いはこの通知イベントで何か値を返してもSSPに反映されないということのみ。

### 使用例

```sakurascript
\![notify,OnNotifyTest,test]OnNotifyTestが通知され、Reference0に「test」が入っている。OnNotifyTestでトークを書いてもSSPに反映されない。
```

### 関連項目

- 目次: list/sakura-script/event/index.md

---

## \![timernotify,時間,繰り返すか否か,イベント名,r0,r1,r2...]

<!-- source: list/sakura-script/event/bang-timernotify-r0-r1-r2.md -->
**カテゴリ:** イベントコマンド

**分類:** さくらスクリプト

**対応:** SSP

### 書式

`\![timernotify,時間,繰り返すか否か,イベント名,r0,r1,r2...]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `timernotify`
- `時間`
- `繰り返すか否か`
- `イベント名`
- `r0`
- `r1`
- `r2...`

各要素の意味は「説明」を参照してください。

### 説明

timerraiseと同じで、違いはこの通知イベントで何か値を返してもSSPに反映されないということのみ。

### 使用例

```sakurascript
\![notify,OnNotifyTest,test]OnNotifyTestが通知され、Reference0に「test」が入っている。OnNotifyTestでトークを書いてもSSPに反映されない。
```

### 関連項目

- 目次: list/sakura-script/event/index.md

---

## \![notifyother,ゴースト名,イベント名,r0,r1,r2...]

<!-- source: list/sakura-script/event/bang-notifyother-r0-r1-r2.md -->
**カテゴリ:** イベントコマンド

**分類:** さくらスクリプト

**対応:** SSP

### 書式

`\![notifyother,ゴースト名,イベント名,r0,r1,r2...]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `notifyother`
- `ゴースト名`
- `イベント名`
- `r0`
- `r1`
- `r2...`

各要素の意味は「説明」を参照してください。

### 説明

raiseotherと同じで、違いはこの通知イベントで何か値を返してもSSPに反映されないということのみ。ゴースト名の代わりにUUIDも指定できる点も同じ。

### 使用例

```sakurascript
\![notifyother,Emily/Phase4.5,OnRoastedPotate,sweet potato]Emily/Phase4.5が同時起動していれば、Emily/Phase4.5にOnRoastedPotateを通知。Reference0には「sweet potato」が入っている。もしこの通知イベントでEmily/Phase4.5が何かトークをしても、バルーンには何も表示されない。
```

### 関連項目

- 目次: list/sakura-script/event/index.md

---

## \![timernotifyother,時間,繰り返すか否か,ゴースト名,イベント名,r0,r1,r2...]

<!-- source: list/sakura-script/event/bang-timernotifyother-r0-r1-r2.md -->
**カテゴリ:** イベントコマンド

**分類:** さくらスクリプト

**対応:** SSP

### 書式

`\![timernotifyother,時間,繰り返すか否か,ゴースト名,イベント名,r0,r1,r2...]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `timernotifyother`
- `時間`
- `繰り返すか否か`
- `ゴースト名`
- `イベント名`
- `r0`
- `r1`
- `r2...`

各要素の意味は「説明」を参照してください。

### 説明

timerraiseotherと同じで、違いはこの通知イベントで何か値を返してもSSPに反映されないということのみ。ゴースト名の代わりにUUIDも指定できる点も同じ。

### 使用例

```sakurascript
\![notifyother,Emily/Phase4.5,OnRoastedPotate,sweet potato]Emily/Phase4.5が同時起動していれば、Emily/Phase4.5にOnRoastedPotateを通知。Reference0には「sweet potato」が入っている。もしこの通知イベントでEmily/Phase4.5が何かトークをしても、バルーンには何も表示されない。
```

### 関連項目

- 目次: list/sakura-script/event/index.md

---

## \![notifyplugin,プラグインのIDまたは名前,イベント名,r0,r1,r2...]

<!-- source: list/sakura-script/event/bang-notifyplugin-ID-r0-r1-r2.md -->
**カテゴリ:** イベントコマンド

**分類:** さくらスクリプト

**対応:** SSP

### 書式

`\![notifyplugin,プラグインのIDまたは名前,イベント名,r0,r1,r2...]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `notifyplugin`
- `プラグインのIDまたは名前`
- `イベント名`
- `r0`
- `r1`
- `r2...`

各要素の意味は「説明」を参照してください。

### 説明

raisepluginと同じで、違いはこの通知イベントで何か値を返してもSSPに反映されないということのみ。UUIDも指定できる点も同じ。

### 使用例

```sakurascript
\![notifyplugin,スタンプ帳,OnStampAdd,[実行したゴーストのフォルダ]/ghost/master/stamp.png,マイスタンプ,スタンプを押したよ。よろしくね。]プラグイン「スタンプ帳」の登録イベントをnotifyで呼び出す。プラグイン実行で処理は行われるが、ゴースト側への返答は無視される。
```

### 関連項目

- 目次: list/sakura-script/event/index.md

---

## \![timernotifyplugin,時間,繰り返すか否か,プラグインのIDまたは名前,イベント名,r0,r1,r2...]

<!-- source: list/sakura-script/event/bang-timernotifyplugin-ID-r0-r1-r2.md -->
**カテゴリ:** イベントコマンド

**分類:** さくらスクリプト

**対応:** SSP

### 書式

`\![timernotifyplugin,時間,繰り返すか否か,プラグインのIDまたは名前,イベント名,r0,r1,r2...]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `timernotifyplugin`
- `時間`
- `繰り返すか否か`
- `プラグインのIDまたは名前`
- `イベント名`
- `r0`
- `r1`
- `r2...`

各要素の意味は「説明」を参照してください。

### 説明

timerraisepluginと同じで、違いはこの通知イベントで何か値を返してもSSPに反映されないということのみ。UUIDも指定できる点も同じ。

### 使用例

```sakurascript
\![notifyplugin,スタンプ帳,OnStampAdd,[実行したゴーストのフォルダ]/ghost/master/stamp.png,マイスタンプ,スタンプを押したよ。よろしくね。]プラグイン「スタンプ帳」の登録イベントをnotifyで呼び出す。プラグイン実行で処理は行われるが、ゴースト側への返答は無視される。
```

### 関連項目

- 目次: list/sakura-script/event/index.md

---

## \8[ファイル名]

<!-- source: list/sakura-script/sound/8.md -->
**カテゴリ:** サウンドコマンド

**分類:** さくらスクリプト

**対応:** Materia / SSP

### 書式

`\8[ファイル名]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `ファイル名`

各要素の意味は「説明」を参照してください。

### 説明

自ゴーストフォルダにあるwaveを再生する。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/sakura-script/sound/index.md

---

## \_v[ファイル名]

<!-- source: list/sakura-script/sound/_v.md -->
**カテゴリ:** サウンドコマンド

**分類:** さくらスクリプト

**対応:** Materia / SSP / CROW / Ninix

### 書式

`\_v[ファイル名]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `ファイル名`

各要素の意味は「説明」を参照してください。

### 説明

wave、mp3、wmaをベースウェアが再生する。\[実行したゴーストのフォルダ\]/ghost/masterから相対パス、または絶対パスで指定可。<br />
ファイルが存在しない場合は無視される。

### 使用例

```sakurascript
\_v[se/test.wav]。[実行したゴーストのフォルダ]/ghost/master/seフォルダにあるtest.wavを再生する。
```

### 関連項目

- 目次: list/sakura-script/sound/index.md

---

## \_V

<!-- source: list/sakura-script/sound/_V-2.md -->
**カテゴリ:** サウンドコマンド

**分類:** さくらスクリプト

**対応:** Materia / SSP / CROW / Ninix

### 書式

`\_V`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

`\_v`のファイル再生が終了するのを待つ。<br />
既に終了しているか存在しない場合は無視される。

### 使用例

```sakurascript
\_v[test.wav][実行したゴーストのフォルダ]/ghost/masterフォルダにあるtest.wavを再生する。\_V再生が終了するまで待ってからこの文章を表示する。
```

### 関連項目

- 目次: list/sakura-script/sound/index.md

---

## \!\sound,play,ファイル名,[オプション...\]

<!-- source: list/sakura-script/sound/bang-sound-play.md -->
**カテゴリ:** サウンドコマンド

**分類:** さくらスクリプト

**対応:** SSP (オプションは2.4～) / Ninix

### 書式

`\!\sound,play,ファイル名,[オプション...\]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `オプション...\`

各要素の意味は「説明」を参照してください。

### 説明

`\_v`と同じ機能。ただし[オプション](bang-sound-option.note.md)を指定可能。

### 使用例

```sakurascript
\![sound,play,test.mp4,--sound-only=true,--window=true][実行したゴーストのフォルダ]/ghost/masterフォルダにあるtest.mp4動画を再生する。ただしシークバー強制表示、音声のみ。
```

### 関連項目

- [list/sakura-script/sound/bang-sound-option.note.md](list/sakura-script/sound/bang-sound-option.note.md)

- 目次: list/sakura-script/sound/index.md

---

## \!\sound,load,ファイル名,[オプション...\]

<!-- source: list/sakura-script/sound/bang-sound-load.md -->
**カテゴリ:** サウンドコマンド

**分類:** さくらスクリプト

**対応:** SSP 2.4

### 書式

`\!\sound,load,ファイル名,[オプション...\]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `オプション...\`

各要素の意味は「説明」を参照してください。

### 説明

再生前にあらかじめ読み込んで、play指定時にすぐに再生開始できるようにする。記述方法はplayと同じ。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/sakura-script/sound/bang-sound-option.note.md](list/sakura-script/sound/bang-sound-option.note.md)

- 目次: list/sakura-script/sound/index.md

---

## \![sound,cdplay,トラックNo.]

<!-- source: list/sakura-script/sound/bang-sound-cdplay-No.md -->
**カテゴリ:** サウンドコマンド

**分類:** さくらスクリプト

**対応:** SSP / Ninix

### 書式

`\![sound,cdplay,トラックNo.]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `sound`
- `cdplay`
- `トラックNo.`

各要素の意味は「説明」を参照してください。

### 説明

音楽CDをSSPが再生する。音楽CDがセットされていない場合は無視される。<br />
再生中でも、`\_V`は無視される。再生中に`\![sound,cdplay,トラックNo.]`で別トラックを指定しても無視される。`\![sound,stop]`で一旦停止してから次のトラックを指定すること。

### 使用例

```sakurascript
\![sound,play,test.wav][実行したゴーストのフォルダ]/ghost/masterフォルダにあるtest.wavを再生する。
```

### 関連項目

- 目次: list/sakura-script/sound/index.md

---

## \![sound,loop,ファイル名]

<!-- source: list/sakura-script/sound/bang-sound-loop.md -->
**カテゴリ:** サウンドコマンド

**分類:** さくらスクリプト

**対応:** SSP / Ninix

### 書式

`\![sound,loop,ファイル名]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `sound`
- `loop`
- `ファイル名`

各要素の意味は「説明」を参照してください。

### 説明

ループ再生する。`\_V`の対象にならない。<br />
再生を止める場合は`\![sound,stop]`を実行する。

### 使用例

```sakurascript
\![sound,loop,test.wav][実行したゴーストのフォルダ]/ghost/masterフォルダにあるtest.wavを再生する。\![sound,stop]ループ再生を停止する。
```

### 関連項目

- 目次: list/sakura-script/sound/index.md

---

## \![sound,wait]

<!-- source: list/sakura-script/sound/bang-sound-wait.md -->
**カテゴリ:** サウンドコマンド

**分類:** さくらスクリプト

**対応:** SSP / Ninix

### 書式

`\![sound,wait]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `sound`
- `wait`

各要素の意味は「説明」を参照してください。

### 説明

`\_V`と同じ機能。

### 使用例

```sakurascript
\![sound,play,test.wav][実行したゴーストのフォルダ]/ghost/masterフォルダにあるtest.wavを再生する。\![sound,wait]再生が終了するまで待ってからこの文章を表示する。
```

### 関連項目

- 目次: list/sakura-script/sound/index.md

---

## \![sound,pause,ファイル名]

<!-- source: list/sakura-script/sound/bang-sound-pause.md -->
**カテゴリ:** サウンドコマンド

**分類:** さくらスクリプト

**対応:** SSP / Ninix

### 書式

`\![sound,pause,ファイル名]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `sound`
- `pause`
- `ファイル名`

各要素の意味は「説明」を参照してください。

### 説明

再生を一時停止する。ファイル名を省略した場合、全再生中のサウンドを一時停止する。

### 使用例

```sakurascript
\![sound,loop,test.wav][実行したゴーストのフォルダ]/ghost/masterフォルダにあるtest.wavを再生する。\![sound,pause]再生を一時停止してこの文章を表示する。
```

### 関連項目

- 目次: list/sakura-script/sound/index.md

---

## \![sound,resume,ファイル名]

<!-- source: list/sakura-script/sound/bang-sound-resume.md -->
**カテゴリ:** サウンドコマンド

**分類:** さくらスクリプト

**対応:** SSP / Ninix

### 書式

`\![sound,resume,ファイル名]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `sound`
- `resume`
- `ファイル名`

各要素の意味は「説明」を参照してください。

### 説明

一時停止を解除する。ファイル名を省略した場合、全再生中のサウンドを一時停止解除する。

### 使用例

```sakurascript
\![sound,loop,test.wav][実行したゴーストのフォルダ]/ghost/masterフォルダにあるtest.wavを再生する。\![sound,pause]再生を一時停止してこの文章を表示する。\![sound,resume]中断した箇所から再生を開始する。
```

### 関連項目

- 目次: list/sakura-script/sound/index.md

---

## \![sound,stop,ファイル名]

<!-- source: list/sakura-script/sound/bang-sound-stop.md -->
**カテゴリ:** サウンドコマンド

**分類:** さくらスクリプト

**対応:** SSP

### 書式

`\![sound,stop,ファイル名]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `sound`
- `stop`
- `ファイル名`

各要素の意味は「説明」を参照してください。

### 説明

再生を完全に停止する。pauseと異なり音声データを解放し完全に再生停止する。このコマンドで停止しないと、別の音声データを再生できない場合がある。<br />
ファイル名を省略した場合、全再生中のサウンドを停止する。

### 使用例

```sakurascript
\![sound,loop,test.wav][実行したゴーストのフォルダ]/ghost/masterフォルダにあるtest.wavを再生する。\![sound,stop]再生を完全に停止する。
```

### 関連項目

- 目次: list/sakura-script/sound/index.md

---

## \!\sound,option,ファイル名,[オプション...\]

<!-- source: list/sakura-script/sound/bang-sound-option.md -->
**カテゴリ:** サウンドコマンド

**分類:** さくらスクリプト

**対応:** SSP 2.4

### 書式

`\!\sound,option,ファイル名,[オプション...\]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `オプション...\`

各要素の意味は「説明」を参照してください。

### 説明

再生中に[オプション](bang-sound-option.note.md)を変更する。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/sakura-script/sound/bang-sound-option.note.md](list/sakura-script/sound/bang-sound-option.note.md)

- 目次: list/sakura-script/sound/index.md

---

## キーアサインについて

<!-- source: list/sakura-script/gamepad/notes_gamepad_keyassign.md -->
**分類:** さくらスクリプト

### 書式

`キーアサインについて`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

キーボードのキーをゲームパッドのボタン・軸に割り当て、押下・解放を[ゲームパッドイベント](../../shiori-event/gamepad/index.md)として受け取る仕組み。<br />
[OnKeyPress](../../shiori-event/other/OnKeyPress.md) は押した瞬間にしか通知せず、離したことが分からず、押しっぱなしのオートリピートが混ざる。キーアサインなら、押下（`OnGamepadButtonDown`）と解放（`OnGamepadButtonUp`）が必ず対で届き、押しっぱなしでは繰り返されず、複数のキーの同時押しも状態として取れる。実機のゲームパッドと同じハンドラで、キーボードでのリアルタイムな操作を書ける。<br />
\[2.9.45\] 導入。

## 仮想ゲームパッド

割り当てたキーの操作は、パッドインデックス `4` の**仮想ゲームパッド**の操作として届く（実機は0～3）。各イベントの末尾のReferenceに、入力元として `keyboard` が入る（実機は `xinput`）。

- `OnGamepadConnected` / `OnGamepadDisconnected`: Reference0 = `4`、Reference1 = `keyboard`
- `OnGamepadButtonDown` / `OnGamepadButtonUp`: Reference0 = `4`、Reference1 = [ボタン名](../../shiori-event/gamepad/caption_gamepad_button.md)、Reference2 = `keyboard`
- `OnGamepadAxisMove`: Reference0 = `4`、Reference1 = [軸名](../../shiori-event/gamepad/caption_gamepad_axis.md)、Reference2 = 生値、Reference3 = 正規化値、Reference4 = `keyboard`

`OnGamepadConnected` は、そのゴーストで最初のキーを割り当てたときに発生する。`OnGamepadDisconnected` は、最後の割り当てを外したとき（[`\![gamepad,keyunassign]`](bang-gamepad-keyunassign.md) か [`\![gamepad,keyclear]`](bang-gamepad-keyclear.md)）に発生する。どちらも、タグの実行中ではなく、実行したあとに少し遅れて発生する。

## 使い方

ゴーストが割り当てを登録する。**割り当てを登録したゴーストにだけ**、キーのイベントが届く。登録していないゴーストは、従来どおり何も変わらない（`OnKeyPress` もそのまま届く）。<br />
登録は、[OnInitialize](../../shiori-event/boot-close-change/OnInitialize.md)（SHIORIのロードのたび、リロード時にも発生する）の応答で行うのがよい。`OnInitialize` は NOTIFY なので `Value` は再生されないが、`\![gamepad,keyassign]` などは NOTIFY でも実行できるタグなので、[ValueNotifyヘッダ](../../../spec/shiori3/response.md)で返せば実行される。`OnBoot` など、通常のイベントの応答のスクリプトに書いてもよいが、SHIORIのリロードでは `OnBoot` が発生しないので、リロードのあとも登録し直すなら `OnInitialize` で登録する。

```sakurascript
\![gamepad,keyassign,w,LeftStickY+]\![gamepad,keyassign,s,LeftStickY-]\![gamepad,keyassign,a,LeftStickX-]\![gamepad,keyassign,d,LeftStickX+]\![gamepad,keyassign,space,A]
```

YAYAでは、`OnInitialize` の中で変数 `res_valuenotify` に代入すると、ValueNotifyヘッダとして返る（他のSHIORIでの出し方は、各SHIORIの仕様を参照）。

```
OnInitialize
{
	res_valuenotify = "\![gamepad,keyassign,w,LeftStickY+]\![gamepad,keyassign,space,A]"
}
```

- 割り当てはゴースト（SHIORI）の起動ごとの状態で、保存されない。SHIORI のアンロード（ゴーストの終了・切り替え、SHIORIのリロード）で全て消えるので、起動のたびに、リロードのたびに登録し直す。
- シェルやバルーンの切り替え、`\![reload,shell]` では消えない。
- 外部から送られたスクリプト（認可されていないSSTPなど）の `\![gamepad,...]` は無視される。
- ゴーストの読み込みの途中（`OnInitialize` など）で登録した `OnGamepadConnected` は、ゴーストが使えるようになってから、少し待って届く（最大5秒ほど）。
- 設定画面など、利用者がキーを選ぶ画面は、ゴースト自身が用意する。SSPは割り当てを変更しない。

## 届く範囲

- 入力源は、SSPで起動中のいずれかのゴーストが前面にある（フォーカスを持っている）ときに、ゴーストの窓へ届いたキー入力だけ。他のアプリを使っているときのキーは届かない（SSPがキーボードを常時監視することはない）。
- キーを割り当てたゴーストは、**そのキーを押した窓がどのゴーストのものでも**、それぞれ自分の割り当てに従ってイベントを受け取る（キー入力を受けた窓のゴーストに限らない）。複数のゴーストが同じキーを割り当てていれば、全てに届く。
- 実機のゲームパッドのイベントはこれまでどおり全ゴーストに届く。

### フォーカスが必要な理由

実機のゲームパッドは、SSPが前面になくても届く。キーボードのキーアサインは、前面にあるSSPのゴーストの窓にキー入力が届いたときだけ働き、他のアプリを使っているときは働かない。これは意図した設計で、ゴーストの設定でも、利用者の設定でも変えられない。

!!! note "設計の考え方"
    - キーボードは、ゲームパッドと違って、あらゆるアプリが共有する入力機器である。他のアプリで打っているキーをSSPが拾えるようにすると、それはキーロガーと同じで、パスワードやメッセージの入力を、SSPのゴーストが見られる状態になる。
    - ゴーストは第三者が作るプログラムで、通信もできる。キーの割り当てをゴーストのタグで決められる仕組みで、フォーカスなしの入力を許すと、英字キーを全て割り当てるだけで、入力内容を外へ持ち出せてしまう。ゴーストの宣言だけでは安全にできない。
    - 拾えたとしても、キーは前面のアプリにも届く。`W` `A` `S` `D` を背景で拾っても、前面のアプリにその文字が打ち込まれるので、文字キーでの背景操作は実用にならない。
    - このため、SSPはキーボードの監視（OSのフックやキー状態の常時の読み取り）を行わず、SSPの窓に届いたキー入力だけを使う。ゴーストの窓のどれかにフォーカスがあれば、キーを割り当てたゴーストには、どのゴーストの窓で押したキーでも届く。

    背景でも操作したい場合は、実機のゲームパッドを使う。

## 押下と解放

- 押している間にオートリピートで押下が繰り返されることはない。
- 複数のキーを同じボタンに割り当てたときは、どれか1つでも押されていれば押下中で、全て離したときに解放になる。軸も、同じ側のキーが複数あれば同様に扱う。
- 押下中に、キーの解放がSSPに届かなくなる場面では、SSPが解放として扱い、`OnGamepadButtonUp` / `OnGamepadAxisMove`（ゼロ復帰）を発生させる。次の場合がある。
  - SSPが非アクティブになった（他のアプリへ切り替えた）。
  - SSPの別の窓（設定画面など、キー入力を受けない窓）へフォーカスが移り、押していたキーをそこで離した。
  - 押下中のキーの割り当てを外した。
  - ゴーストがキャッシュに入った（割り当ては残る）。
- ただし SHIORI のアンロードのときは、解放のイベントも `OnGamepadDisconnected` も発生させずに破棄する。

## 軸

- スティックは `-` 側のキーと `+` 側のキーを別々に割り当てる。値は `-32767` / `0` / `32767`（正規化値は `-1.0` / `0.0` / `1.0`）の3値で、なだらかには変化しない。両方の側のキーを同時に押しているときは `0`。
- トリガーは、押している間が `255`（正規化値 `1.0`）、離すと `0`。
- 値が変わったときだけ `OnGamepadAxisMove` が発生する（ゼロ復帰を含む）。斜めの入力の正規化（`W`+`D` で長さが1.41倍になる）はしないので、必要ならゴースト側で行う。

## OnKeyPressとの関係

- **自分が割り当てたキーは、そのゴーストへ `OnKeyPress` が届かなくなる。** 二重に反応しないための仕様で、割り当てを外せば元に戻る。
- 割り当てたキーはSSPの他のキー操作より優先される。`Enter` や矢印キーを割り当てると、そのゴーストでは、バルーンの選択肢のキー操作（`Enter`・`Ctrl`+矢印）に働かなくなる。`Shift` を割り当てると、領域選択モードの `Shift` が働かなくなる。
- スピードアップキー（設定の `Talk.SpeedUpKey`。既定は `Ctrl`）と重なるキーを割り当てているあいだは、そのゴーストのスクリプトの早送りが効かない。`control` を割り当てると `Ctrl` が左右どちらも対象になり、`control-left` だけを割り当てたときも、スピードアップキーが左右の区別なしの `Ctrl` なら止まる。

## 割り当てできないキー

次のキーは割り当てられない（指定したタグは無視される。`keyassign` はエラーログに警告が記録される）。

- `alt`・`alt-left`・`alt-right`（システムメニューと干渉する）
- `f10`・`f11`（`f11` は全画面の切り替えに使われる）
- `printscreen`
- Windowsキー・アプリケーションキー（メニューキー）など、[キー名一覧](../../shiori-event/other/caption_keyname.md)に名前の無いキー

`escape` は割り当てられるが、全画面表示中は全画面の解除に使われ、割り当てには届かない。

## 注意

- **日本語入力（IME）がオンのあいだは、文字キーの入力は、ゲームパッドのイベントにならない。** IMEが文字キーを先に受け取り、アプリには仮想キーコード229（`VK_PROCESSKEY`）としてしか届かないため、`W` `A` `S` `D` などの文字キーは割り当てても働かない（`OnKeyPress` も同じ）。ゲームのように文字キーで操作させたいゴーストは、利用者にIMEをオフにして操作してもらうよう、案内するとよい。ファンクションキー、矢印キー、`Space`、`Shift` などの文字を打たないキーは、IMEがオンでも届く場合がある。
- キーの同時押しが何個まで正しく取れるかは、キーボードの仕様による（機種によっては、特定の組み合わせで取りこぼす）。
- Windowsの「固定キー機能」（`Shift` を5回押す）などのアクセシビリティの案内がキー操作中に出ると、前面の窓が替わり、押していたキーが解放として扱われる。
- 実機のゲームパッドと両対応にするときは、Reference0（実機は0～3、仮想は4）か、末尾のReference（`xinput` か `keyboard`）で入力元を区別できる。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event/other/OnKeyPress.md](list/shiori-event/other/OnKeyPress.md)
- [list/shiori-event/gamepad/caption_gamepad_button.md](list/shiori-event/gamepad/caption_gamepad_button.md)
- [list/shiori-event/gamepad/caption_gamepad_axis.md](list/shiori-event/gamepad/caption_gamepad_axis.md)
- [list/sakura-script/gamepad/bang-gamepad-keyunassign.md](list/sakura-script/gamepad/bang-gamepad-keyunassign.md)
- [list/sakura-script/gamepad/bang-gamepad-keyclear.md](list/sakura-script/gamepad/bang-gamepad-keyclear.md)
- [list/shiori-event/boot-close-change/OnInitialize.md](list/shiori-event/boot-close-change/OnInitialize.md)
- [spec/shiori3/response.md](spec/shiori3/response.md)
- [list/shiori-event/other/caption_keyname.md](list/shiori-event/other/caption_keyname.md)

- 目次: list/sakura-script/gamepad/index.md

---

## \![gamepad,keyassign,キー名,割り当て先]

<!-- source: list/sakura-script/gamepad/bang-gamepad-keyassign.md -->
**カテゴリ:** ゲームパッドコマンド

**分類:** さくらスクリプト

**対応:** SSP 2.9.45

### 書式

`\![gamepad,keyassign,キー名,割り当て先]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `gamepad`
- `keyassign`
- `キー名`
- `割り当て先`

各要素の意味は「説明」を参照してください。

### 説明

キーボードのキーを、仮想ゲームパッド（パッドインデックス4）のボタンか軸に割り当てる。割り当てたキーの押下・解放が `OnGamepadButtonDown` / `OnGamepadButtonUp` / `OnGamepadAxisMove` として、このゴーストにだけ届く。仕組みの全体は[キーアサインについて](notes_gamepad_keyassign.md)。<br />
対象になるのは、SSPで起動中のいずれかのゴーストが前面にある（フォーカスを持っている）ときに、ゴーストの窓へ届いたキー入力だけ。割り当てたキーは、そのゴーストへの `OnKeyPress` が届かなくなる。<br />
同じキーをもう一度指定すると、割り当て先を置き換える（押下中なら、古い割り当て先を解放して、新しい割り当て先の押下にする）。<br />
ゴースト（SHIORI）の起動ごとの状態で、保存されない。SHIORIのアンロードで消えるので、[OnInitialize](../../shiori-event/boot-close-change/OnInitialize.md) の応答（NOTIFY なので[ValueNotifyヘッダ](../../../spec/shiori3/response.md)）などで毎回登録する。NOTIFYでも実行できるタグ。認可されていないSSTP（外部から送られたスクリプト）では実行されない。<br />
指定が正しくないとき（未知のキー名・割り当て先、割り当てできないキー、側の指定が合わない軸）は、何もせず、エラーログに警告を記録する。

- **キー名**: キーの名前。[キー名一覧](../../shiori-event/other/caption_keyname.md)の名前（`w` `space` `return` `f5` `shift-left` など。大文字小文字は区別しない）、または `vk:` に続けた10進の仮想キーコード（`vk:96` はテンキーの `0`）。
  - 数字行とテンキーの `0`～`9`、主キーとテンキーの `-` `.` `/` のように、同じ名前のキーが2つあるときは、**両方**に割り当てる。片方だけにしたいときは `vk:` で指定する。
  - `shift` / `control` は左右どちらのキーにも反応する。`shift-left` / `shift-right` / `control-left` / `control-right` は、その側だけ。両方を割り当てたときは、左右を指定した割り当てが優先される。
  - 割り当てできないキーは[キーアサインについて](notes_gamepad_keyassign.md#割り当てできないキー)。
- **割り当て先**: 次のいずれか。大文字小文字は区別しない。
  - [ボタン名](../../shiori-event/gamepad/caption_gamepad_button.md): `A` `B` `X` `Y` `LB` `RB` `LSB` `RSB` `Start` `Back` `DPadUp` `DPadDown` `DPadLeft` `DPadRight`。押している間が押下中。
  - スティックの軸と側: `LeftStickX-` `LeftStickX+` `LeftStickY-` `LeftStickY+` `RightStickX-` `RightStickX+` `RightStickY-` `RightStickY+`。末尾の `+` / `-` はそのキーを押したときに軸が動く向き（`-` 側と `+` 側のキーを別々に割り当てる）。側を省略するとエラー。
  - トリガーの軸: `LeftTrigger` `RightTrigger`（押している間が最大値。`+` は付けても付けなくてもよく、`-` はエラー）。

### 使用例

```sakurascript
\![gamepad,keyassign,w,LeftStickY+]\![gamepad,keyassign,s,LeftStickY-]\![gamepad,keyassign,a,LeftStickX-]\![gamepad,keyassign,d,LeftStickX+]\![gamepad,keyassign,space,A]\![gamepad,keyassign,shift-left,B]
```

`W` `A` `S` `D` を左スティックに、`Space` を `A` ボタンに、左 `Shift` を `B` ボタンに割り当てる。矢印キーも同じ向きに割り当てたいときは、`up` `down` `left` `right` を同じ割り当て先で足す（同じ割り当て先に複数のキーを割り当てられる）。

```sakurascript
\![gamepad,keyassign,vk:96,X]
```

テンキーの `0` だけを `X` ボタンに割り当てる（数字行の `0` は割り当てない）。

### 関連項目

- [list/sakura-script/gamepad/notes_gamepad_keyassign.md](list/sakura-script/gamepad/notes_gamepad_keyassign.md)
- [list/shiori-event/boot-close-change/OnInitialize.md](list/shiori-event/boot-close-change/OnInitialize.md)
- [spec/shiori3/response.md](spec/shiori3/response.md)
- [list/shiori-event/other/caption_keyname.md](list/shiori-event/other/caption_keyname.md)
- [list/shiori-event/gamepad/caption_gamepad_button.md](list/shiori-event/gamepad/caption_gamepad_button.md)

- 目次: list/sakura-script/gamepad/index.md

---

## \![gamepad,keyunassign,キー名]

<!-- source: list/sakura-script/gamepad/bang-gamepad-keyunassign.md -->
**カテゴリ:** ゲームパッドコマンド

**分類:** さくらスクリプト

**対応:** SSP 2.9.45

### 書式

`\![gamepad,keyunassign,キー名]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `gamepad`
- `keyunassign`
- `キー名`

各要素の意味は「説明」を参照してください。

### 説明

[`\![gamepad,keyassign]`](bang-gamepad-keyassign.md) で割り当てたキーを外す。そのキーを押している最中なら、その割り当て先の解放（ボタンなら `OnGamepadButtonUp`、軸ならゼロ復帰の `OnGamepadAxisMove`）が発生する。最後の割り当てを外したときは、`OnGamepadDisconnected` も発生する。<br />
割り当てていないキー、割り当てできないキー、未知のキー名は、何もしない。

- **キー名**: [`\![gamepad,keyassign]`](bang-gamepad-keyassign.md) と同じ書式。同じ名前のキーが2つあるときは（数字行とテンキーの `0` など）、両方を外す。

### 使用例

```sakurascript
\![gamepad,keyunassign,space]
```

### 関連項目

- [list/sakura-script/gamepad/bang-gamepad-keyassign.md](list/sakura-script/gamepad/bang-gamepad-keyassign.md)

- 目次: list/sakura-script/gamepad/index.md

---

## \![gamepad,keyclear]

<!-- source: list/sakura-script/gamepad/bang-gamepad-keyclear.md -->
**カテゴリ:** ゲームパッドコマンド

**分類:** さくらスクリプト

**対応:** SSP 2.9.45

### 書式

`\![gamepad,keyclear]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `gamepad`
- `keyclear`

各要素の意味は「説明」を参照してください。

### 説明

このゴーストが [`\![gamepad,keyassign]`](bang-gamepad-keyassign.md) で割り当てたキーを全て外す。押している最中のものは、解放（ボタンなら `OnGamepadButtonUp`、軸ならゼロ復帰の `OnGamepadAxisMove`）が発生し、そのあとに `OnGamepadDisconnected` が発生する。割り当てが無いときは何もしない。

### 使用例

```sakurascript
\![gamepad,keyclear]
```

### 関連項目

- [list/sakura-script/gamepad/bang-gamepad-keyassign.md](list/sakura-script/gamepad/bang-gamepad-keyassign.md)

- 目次: list/sakura-script/gamepad/index.md

---

## \j[ID]

<!-- source: list/sakura-script/open/j-ID.md -->
**カテゴリ:** オープンコマンド

**分類:** さくらスクリプト

**対応:** Materia / SSP / CROW / Ninix

### 書式

`\j[ID]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `ID`

各要素の意味は「説明」を参照してください。

### 説明

IDにジャンプする。<br />
http://～でURLジャンプする。<br />
file:///～でOSに関連付けられた拡張子でファイルを実行する。ファイル名には、絶対パスの他、\[実行したゴーストのフォルダ\]/ghost/masterからの相対パスが使用可能。<br />
※SSPのみ mailto:～でその宛先の新規メールを作成する

### 使用例

```sakurascript
\j[http://ssp.shillest.net/]ばぐとら研究所をブラウザを立ち上げて表示する。
```

```sakurascript
\j[file:///descript.txt][実行したゴーストのフォルダ]/ghost/masterフォルダにあるdescript.txtを開く。
```

### 関連項目

- 目次: list/sakura-script/open/index.md

---

## \![open,browser,パラメータ]

<!-- source: list/sakura-script/open/bang-open-browser.md -->
**カテゴリ:** オープンコマンド

**分類:** さくらスクリプト

**対応:** Materia / SSP / CROW / Ninix

### 書式

`\![open,browser,パラメータ]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `open`
- `browser`
- `パラメータ`

各要素の意味は「説明」を参照してください。

### 説明

本体で設定されたブラウザを開く。<br />
オーナードローメニューの本体設定より、「外部アプリ -\> ブラウザの設定」で指定されたもの。

### 使用例

```sakurascript
\![open,browser,http://ssp.shillest.net/]ばぐとら研究所をSSP本体設定で指定されたブラウザを立ち上げて表示する。
```

### 関連項目

- 目次: list/sakura-script/open/index.md

---

## \![open,mailer,パラメータ]

<!-- source: list/sakura-script/open/bang-open-mailer.md -->
**カテゴリ:** オープンコマンド

**分類:** さくらスクリプト

**対応:** Materia / SSP

### 書式

`\![open,mailer,パラメータ]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `open`
- `mailer`
- `パラメータ`

各要素の意味は「説明」を参照してください。

### 説明

本体で設定されたメーラーを開く。<br />
オーナードローメニューの本体設定より、「外部アプリ -\> メーラの設定」で指定されたもの。

### 使用例

```sakurascript
\![open,mailer,test@example.com]送信先アドレスにtest@example.comが入ったメーラーを開く。
```

### 関連項目

- 目次: list/sakura-script/open/index.md

---

## \![open,addressbar]

<!-- source: list/sakura-script/open/bang-open-addressbar.md -->
**カテゴリ:** オープンコマンド

**分類:** さくらスクリプト

**対応:** SSP

### 書式

`\![open,addressbar]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `open`
- `addressbar`

各要素の意味は「説明」を参照してください。

### 説明

アドレスバーを開く。URLをドラッグ＆ドロップするのと同じ操作ができる。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/sakura-script/open/index.md

---

## \![open,editor,ファイル,表示行]

<!-- source: list/sakura-script/open/bang-open-editor.md -->
**カテゴリ:** オープンコマンド

**分類:** さくらスクリプト

**対応:** SSP 2.5.16

### 書式

`\![open,editor,ファイル,表示行]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `open`
- `editor`
- `ファイル`
- `表示行`

各要素の意味は「説明」を参照してください。

### 説明

本体で設定されたエディタで指定ファイルを編集する。<br />
オーナードローメニューの本体設定より、「外部アプリ -\> エディタの設定」で指定されたもの。<br />
「表示行」で開いた時に指定した行にカーソルをあらかじめ移動する。

エディタの指定がない場合は、エクスプローラ上で右クリックして「編集」を選んだ場合と同じ挙動となる。この時は「表示行」は無視される。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/sakura-script/open/index.md

---

## \![open,explorer,ファイル]

<!-- source: list/sakura-script/open/bang-open-explorer.md -->
**カテゴリ:** オープンコマンド

**分類:** さくらスクリプト

**対応:** SSP 2.5.12

### 書式

`\![open,explorer,ファイル]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `open`
- `explorer`
- `ファイル`

各要素の意味は「説明」を参照してください。

### 説明

本体で設定されたファイラーを指定ファイルつきで開く。<br />
オーナードローメニューの本体設定より、「外部アプリ -\> ファイラーの設定」で指定されたもの。

ファイラーの指定がない場合は、指定されたものがフォルダの場合はそれを開き、ファイルの場合はエクスプローラ上で指定ファイルを選択した状態になる。

`\![open,explorer,種類(ghost/shell/balloon/headline/plugin),名前]` と指定すると、開くフォルダを種類と名前で指定できる。<br />
例：`\![open,explorer,ghost,Emily/Phase4]`

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/sakura-script/open/index.md

---

## \__t

<!-- source: list/sakura-script/open/__t.md -->
**カテゴリ:** オープンコマンド

**分類:** さくらスクリプト

**対応:** Materia / SSP

### 書式

`\__t`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

\[旧仕様\]TeachBoxを開く。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/sakura-script/open/index.md

---

## \![open,teachbox]

<!-- source: list/sakura-script/open/bang-open-teachbox.md -->
**カテゴリ:** オープンコマンド

**分類:** さくらスクリプト

**対応:** Materia / SSP / CROW / Ninix

### 書式

`\![open,teachbox]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `open`
- `teachbox`

各要素の意味は「説明」を参照してください。

### 説明

TeachBoxを開く。実行と同時に[OnTeachStart](../../shiori-event/inputbox/OnTeachStart.md)が通知され、TeachBoxのOKボタンを押すと[OnTeach](../../shiori-event/inputbox/OnTeach.md)、閉じると[OnTeachInputCancel](../../shiori-event/inputbox/OnTeachInputCancel.md)が通知される。

### 使用例

```sakurascript
\![open,teachbox]TeachBoxを開く。
```

### 関連項目

- [list/shiori-event/inputbox/OnTeachStart.md](list/shiori-event/inputbox/OnTeachStart.md)
- [list/shiori-event/inputbox/OnTeach.md](list/shiori-event/inputbox/OnTeach.md)
- [list/shiori-event/inputbox/OnTeachInputCancel.md](list/shiori-event/inputbox/OnTeachInputCancel.md)

- 目次: list/sakura-script/open/index.md

---

## \![close,teachbox]

<!-- source: list/sakura-script/open/bang-close-teachbox.md -->
**カテゴリ:** オープンコマンド

**分類:** さくらスクリプト

**対応:** SSP

### 書式

`\![close,teachbox]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `close`
- `teachbox`

各要素の意味は「説明」を参照してください。

### 説明

TeachBoxを閉じる。<br />
[OnTeachInputCancel](../../shiori-event/inputbox/OnTeachInputCancel.md)を発生させないので注意。

### 使用例

```sakurascript
\![close,teachbox]TeachBoxを閉じる。開いてない場合は無視される。
```

### 関連項目

- [list/shiori-event/inputbox/OnTeachInputCancel.md](list/shiori-event/inputbox/OnTeachInputCancel.md)

- 目次: list/sakura-script/open/index.md

---

## \__c

<!-- source: list/sakura-script/open/__c.md -->
**カテゴリ:** オープンコマンド

**分類:** さくらスクリプト

**対応:** Materia / SSP

### 書式

`\__c`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

\[旧仕様\]CommunicateBoxを開く。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/sakura-script/open/index.md

---

## \![open,communicatebox]

<!-- source: list/sakura-script/open/bang-open-communicatebox.md -->
**カテゴリ:** オープンコマンド

**分類:** さくらスクリプト

**対応:** Materia / SSP / CROW / Ninix

### 書式

`\![open,communicatebox]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `open`
- `communicatebox`

各要素の意味は「説明」を参照してください。

### 説明

CommunicateBoxを開く。<br />
入力決定後は[OnCommunicate](../../shiori-event/inputbox/OnCommunicate.md)が発生する。閉じると[OnCommunicateInputCancel](../../shiori-event/inputbox/OnCommunicateInputCancel.md)が発生する。<br />
SSPのみ、続けてデフォルトのテキストを指定できる(`\![open,communicatebox,テキスト]`の形)。<br />
SSPのみ、--option=○○の形で[※オプション](bang-close-textareabox-ID.note.md)指定可能。省略可。

### 使用例

```sakurascript
\![open,communicatebox,テスト]CommunicateBoxを開く。最初から「テスト」の文字が入っている。
```

```sakurascript
\![open,communicatebox,--text=テスト]上記と同じ(オプション指定の書き方)
```

### 関連項目

- [list/shiori-event/inputbox/OnCommunicate.md](list/shiori-event/inputbox/OnCommunicate.md)
- [list/shiori-event/inputbox/OnCommunicateInputCancel.md](list/shiori-event/inputbox/OnCommunicateInputCancel.md)
- [list/sakura-script/open/bang-close-textareabox-ID.note.md](list/sakura-script/open/bang-close-textareabox-ID.note.md)

- 目次: list/sakura-script/open/index.md

---

## \![close,communicatebox]

<!-- source: list/sakura-script/open/bang-close-communicatebox.md -->
**カテゴリ:** オープンコマンド

**分類:** さくらスクリプト

**対応:** SSP

### 書式

`\![close,communicatebox]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `close`
- `communicatebox`

各要素の意味は「説明」を参照してください。

### 説明

CommunicateBoxを閉じる。<br />
[OnCommunicateInputCancel](../../shiori-event/inputbox/OnCommunicateInputCancel.md)を発生させないので注意。

### 使用例

```sakurascript
\![close,communicatebox]CommunicateBoxを閉じる。開いてない場合は無視される。
```

### 関連項目

- [list/shiori-event/inputbox/OnCommunicateInputCancel.md](list/shiori-event/inputbox/OnCommunicateInputCancel.md)

- 目次: list/sakura-script/open/index.md

---

## \![open,inputbox,ID,表示時間,テキスト,オプション,...]

<!-- source: list/sakura-script/open/bang-open-inputbox-ID.md -->
**カテゴリ:** オープンコマンド

**分類:** さくらスクリプト

**対応:** Materia / SSP / CROW / Ninix

### 書式

`\![open,inputbox,ID,表示時間,テキスト,オプション,...]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `open`
- `inputbox`
- `ID`
- `表示時間`
- `テキスト`
- `オプション`
- `...`

各要素の意味は「説明」を参照してください。

### 説明

InputBoxを開く。<br />
決定時(OKボタンを押す)にSHIORIイベント、[OnUserInput](../../shiori-event/inputbox/OnUserInput.md)が発生する。<br />
表示時間を過ぎた(タイムアウトした)場合と、閉じるボタンを押して閉じた場合は、[OnUserInputCancel](../../shiori-event/inputbox/OnUserInputCancel.md)が発生する。<br />
OnUserInputCancelに応答がない場合、かつ表示時間からタイムアウトした場合は、互換性確保のため、"timeout"を入力テキストとしたOnUserInputが発生する。<br />
なお入力中は他の一切の操作を受け付けない制御がされていたが、SSPではそうならない。

<br />
IDは決定時に発生するOnUserInputに格納されるが、IDが「On」で始まる場合、ID名のイベントが発生する。[※ID](bang-close-textareabox-ID.note-2.md)参照。<br />
表示時間はミリ秒で指定。省略するか、0以下の数を指定すると、表示時間無制限。<br />
テキストはbox展開直後にあらかじめ表示するテキスト(CROW不可)、省略可。<br />
SSPのみ、--option=○○の形で[※オプション](bang-close-textareabox-ID.note.md)指定可能。省略可。

### 使用例

```sakurascript
\![open,inputbox,インプットテスト,10000,テスト入力]「テスト入力」と初期入力されたInputBoxを開く。OKボタンを押すか、10秒経過で自動的に閉じる。
```

```sakurascript
\![open,inputbox,インプットテスト,--timeout=10000,--text=テスト入力] 上記と同じ(新オプション指定)
```

```sakurascript
\![open,inputbox,OnNameInput,--placeholder=あなたの名前] 空欄に「あなたの名前」と薄く表示されたInputBoxを開く。[2.9.10]
```

### 関連項目

- [list/shiori-event/inputbox/OnUserInput.md](list/shiori-event/inputbox/OnUserInput.md)
- [list/shiori-event/inputbox/OnUserInputCancel.md](list/shiori-event/inputbox/OnUserInputCancel.md)
- [list/sakura-script/open/bang-close-textareabox-ID.note-2.md](list/sakura-script/open/bang-close-textareabox-ID.note-2.md)
- [list/sakura-script/open/bang-close-textareabox-ID.note.md](list/sakura-script/open/bang-close-textareabox-ID.note.md)

- 目次: list/sakura-script/open/index.md

---

## \![open,passwordinput,ID,表示時間,テキスト,オプション]

<!-- source: list/sakura-script/open/bang-open-passwordinput-ID.md -->
**カテゴリ:** オープンコマンド

**分類:** さくらスクリプト

**対応:** SSP / Ninix

### 書式

`\![open,passwordinput,ID,表示時間,テキスト,オプション]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `open`
- `passwordinput`
- `ID`
- `表示時間`
- `テキスト`
- `オプション`

各要素の意味は「説明」を参照してください。

### 説明

文字を隠すInputBoxを開く。その他の動作は[inputbox](bang-open-inputbox-ID.md)と同じ。

### 使用例

```sakurascript
\![open,passwordinput,パスワードテスト,-1,--option==noclose]入力が●で伏せ字になるInputBoxを開く。OKボタンを押しても、時間経過でも自動的に閉じない。閉じるボタンを押すと閉じる。
```

```sakurascript
\![open,passwordinput,パスワードテスト,--timeout=-1,--option==noclose] 上記と同じ(新オプション指定)
```

### 関連項目

- [list/sakura-script/open/bang-open-inputbox-ID.md](list/sakura-script/open/bang-open-inputbox-ID.md)

- 目次: list/sakura-script/open/index.md

---

## \![open,dateinput,ID,表示時間,年,月,日,オプション]

<!-- source: list/sakura-script/open/bang-open-dateinput-ID.md -->
**カテゴリ:** オープンコマンド

**分類:** さくらスクリプト

**対応:** SSP

### 書式

`\![open,dateinput,ID,表示時間,年,月,日,オプション]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `open`
- `dateinput`
- `ID`
- `表示時間`
- `年`
- `月`
- `日`
- `オプション`

各要素の意味は「説明」を参照してください。

### 説明

年月日入力InputBoxを開く。<br />
表示時間はミリ秒で指定。<br />
年,月,日は初期値。<br />
入力決定時にSHIORIイベント[OnUserInput](../../shiori-event/inputbox/OnUserInput.md)が発生し、Reference1にカンマ区切りで「年,月,日」と入る。<br />
表示時間を過ぎた(タイムアウトした)場合と、閉じるボタンを押して閉じた場合は、[OnUserInputCancel](../../shiori-event/inputbox/OnUserInputCancel.md)が発生する。<br />
--option=○○の形で[※オプション](bang-close-textareabox-ID.note.md)指定可能。<br />
その他の動作は[inputbox](bang-open-inputbox-ID.md)と同じ。

### 使用例

```sakurascript
\![open,dateinput,日付入力テスト,30000,2012,12,23]初期値が2012年12月23日の年月日入力InputBoxを開く。30秒でタイムアウトする。
```

```sakurascript
\![open,dateinput,日付入力テスト,--timeout=30000,--text="2012,12,23"] 上記と同じ(新オプション指定)
```

### 関連項目

- [list/shiori-event/inputbox/OnUserInput.md](list/shiori-event/inputbox/OnUserInput.md)
- [list/shiori-event/inputbox/OnUserInputCancel.md](list/shiori-event/inputbox/OnUserInputCancel.md)
- [list/sakura-script/open/bang-close-textareabox-ID.note.md](list/sakura-script/open/bang-close-textareabox-ID.note.md)
- [list/sakura-script/open/bang-open-inputbox-ID.md](list/sakura-script/open/bang-open-inputbox-ID.md)

- 目次: list/sakura-script/open/index.md

---

## \![open,sliderinput,ID,表示時間,現在値,最小,最大,オプション]

<!-- source: list/sakura-script/open/bang-open-sliderinput-ID.md -->
**カテゴリ:** オープンコマンド

**分類:** さくらスクリプト

**対応:** SSP

### 書式

`\![open,sliderinput,ID,表示時間,現在値,最小,最大,オプション]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `open`
- `sliderinput`
- `ID`
- `表示時間`
- `現在値`
- `最小`
- `最大`
- `オプション`

各要素の意味は「説明」を参照してください。

### 説明

スライダー調節型のInputBoxを開く。<br />
入力決定時にSHIORIイベント[OnUserInput](../../shiori-event/inputbox/OnUserInput.md)が発生し、Reference1に入力値が入る。<br />
--option=○○の形で[※オプション](bang-close-textareabox-ID.note.md)指定可能。<br />
その他の動作は[inputbox](bang-open-inputbox-ID.md)と同じ。<br />
許容最小値は-2147483648、最大値は2147483647です。

### 使用例

```sakurascript
\![open,sliderinput,スライダーテスト,30000,50,0,100]初期値が50、最小値が0、最大が100のスライダー型InputBoxを開く。30秒でタイムアウトする。
```

```sakurascript
\![open,sliderinput,スライダーテスト,--timeout=30000,--text="50,0,100"] 上記と同じ(新オプション指定)
```

### 関連項目

- [list/shiori-event/inputbox/OnUserInput.md](list/shiori-event/inputbox/OnUserInput.md)
- [list/sakura-script/open/bang-close-textareabox-ID.note.md](list/sakura-script/open/bang-close-textareabox-ID.note.md)
- [list/sakura-script/open/bang-open-inputbox-ID.md](list/sakura-script/open/bang-open-inputbox-ID.md)

- 目次: list/sakura-script/open/index.md

---

## \![open,timeinput,ID,表示時間,時,分,秒,オプション]

<!-- source: list/sakura-script/open/bang-open-timeinput-ID.md -->
**カテゴリ:** オープンコマンド

**分類:** さくらスクリプト

**対応:** SSP

### 書式

`\![open,timeinput,ID,表示時間,時,分,秒,オプション]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `open`
- `timeinput`
- `ID`
- `表示時間`
- `時`
- `分`
- `秒`
- `オプション`

各要素の意味は「説明」を参照してください。

### 説明

時間入力InputBoxを開く。<br />
時,分,秒は初期値。24時間表記。<br />
入力値はOnUserInputのReference1にカンマ区切りで「時,分,秒」と入る。<br />
--option=○○の形で[※オプション](bang-close-textareabox-ID.note.md)指定可能。

<br />
その他の動作は[inputbox](bang-open-inputbox-ID.md)と同じ。

### 使用例

```sakurascript
\![open,timeinput,時間入力テスト,30000,23,45,12]初期値が23時45分12秒の時間入力InputBoxを開く。30秒でタイムアウトする。
```

```sakurascript
\![open,timeinput,時間入力テスト,--timeout=30000,--text="23,45,12"] 上記と同じ(新オプション指定)
```

### 関連項目

- [list/sakura-script/open/bang-close-textareabox-ID.note.md](list/sakura-script/open/bang-close-textareabox-ID.note.md)
- [list/sakura-script/open/bang-open-inputbox-ID.md](list/sakura-script/open/bang-open-inputbox-ID.md)

- 目次: list/sakura-script/open/index.md

---

## \![open,ipinput,ID,表示時間,IP1桁目,IP2桁目,IP3桁目,IP4桁目,オプション]

<!-- source: list/sakura-script/open/bang-open-ipinput-ID-IP1-IP2-IP3-IP4.md -->
**カテゴリ:** オープンコマンド

**分類:** さくらスクリプト

**対応:** SSP

### 書式

`\![open,ipinput,ID,表示時間,IP1桁目,IP2桁目,IP3桁目,IP4桁目,オプション]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `open`
- `ipinput`
- `ID`
- `表示時間`
- `IP1桁目`
- `IP2桁目`
- `IP3桁目`
- `IP4桁目`
- `オプション`

各要素の意味は「説明」を参照してください。

### 説明

IPアドレス入力InputBoxを開く。<br />
Windows上では入力ボックスの制限のため、IPv4アドレスのみ受け入れ可能。<br />
--option=○○の形で[※オプション](bang-close-textareabox-ID.note.md)指定可能。

<br />
その他の動作は[inputbox](bang-open-inputbox-ID.md)と同じ。

### 使用例

```sakurascript
\![open,ipinput,IP入力テスト,30000,192,168,0,1]
```

```sakurascript
\![open,ipinput,IP入力テスト,--timeout=30000,--text="192,168,0,1"]
```

### 関連項目

- [list/sakura-script/open/bang-close-textareabox-ID.note.md](list/sakura-script/open/bang-close-textareabox-ID.note.md)
- [list/sakura-script/open/bang-open-inputbox-ID.md](list/sakura-script/open/bang-open-inputbox-ID.md)

- 目次: list/sakura-script/open/index.md

---

## \![close,inputbox,ID]

<!-- source: list/sakura-script/open/bang-close-inputbox-ID.md -->
**カテゴリ:** オープンコマンド

**分類:** さくらスクリプト

**対応:** SSP / Ninix

### 書式

`\![close,inputbox,ID]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `close`
- `inputbox`
- `ID`

各要素の意味は「説明」を参照してください。

### 説明

IDで指定されたInputBox(日付、時間、スライダー、入力非表示ボックスも含む)を閉じる。全部閉じたい場合は、\_\_SYSTEM_ALL_INPUT\_\_を指定する。

### 使用例

```sakurascript
\![close,inputbox,時間入力テスト]IDが「時間入力テスト」のInputBoxを閉じる。\![close,inputbox,__SYSTEM_ALL_INPUT__]その後、全てのInputBoxを閉じる。
```

### 関連項目

- 目次: list/sakura-script/open/index.md

---

## \![open,textareabox,ID,表示時間,テキスト,オプション,...]

<!-- source: list/sakura-script/open/bang-open-textareabox-ID.md -->
**カテゴリ:** オープンコマンド

**分類:** さくらスクリプト

**対応:** SSP 2.9.10

### 書式

`\![open,textareabox,ID,表示時間,テキスト,オプション,...]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `open`
- `textareabox`
- `ID`
- `表示時間`
- `テキスト`
- `オプション`
- `...`

各要素の意味は「説明」を参照してください。

### 説明

複数行の入力ボックス(textareabox)を開く。<br />
決定時(OKボタンを押すか、Ctrl+Enter)にSHIORIイベント[OnTextAreaInput](../../shiori-event/inputbox/OnTextAreaInput.md)が発生する。Enterキーは改行になる。<br />
表示時間を過ぎた(タイムアウトした)場合と、閉じるボタンを押して閉じた場合は、[OnTextAreaInputCancel](../../shiori-event/inputbox/OnTextAreaInputCancel.md)が発生する。

<br />
入力内容の改行は、バイト値1の文字(`\1`)で区切って渡される。テキスト(初期表示する内容)も同じく`\1`で改行を表す。<br />
IDの扱い(「On」で始まる場合はID名のイベントが発生する)は[InputBoxのID](bang-close-textareabox-ID.note-2.md)と同じ。<br />
表示時間・テキストの指定と[※オプション](bang-close-textareabox-ID.note.md)は[inputbox](bang-open-inputbox-ID.md)と同じ。ただし次の点が異なる。<br />
・--limit=は改行を1文字として数える。<br />
・--placeholder=(空欄のときに薄く表示する案内文)も`\1`で改行を表す。<br />
・入力補完([inputbox.autocomplete](../../shiori-event/inputbox/inputbox.autocomplete.md))は使えない。<br />
・--balloon=を省略した場合はballoonc5を使う。balloonc5が無いバルーンでは、話しているキャラクターの現在のバルーン画像を背景にし、validrectの範囲を入力欄にする(文字の書体・大きさ・色もバルーン本文のもの)。縦書きのバルーンでも入力欄は横書きになる。

### 使用例

```sakurascript
\![open,textareabox,感想,--timeout=300000] 複数行の入力ボックスを開く。5分でタイムアウトする。
```

```sakurascript
\![open,textareabox,OnDiaryInput,--limit=400] 決定時にOnDiaryInputが発生する。改行込みで400文字まで。
```

```sakurascript
\![open,textareabox,OnDiaryInput,--placeholder=今日の出来事(Ctrl+Enterで決定)] 空欄に案内文を薄く表示する。
```

### 関連項目

- [list/shiori-event/inputbox/OnTextAreaInput.md](list/shiori-event/inputbox/OnTextAreaInput.md)
- [list/shiori-event/inputbox/OnTextAreaInputCancel.md](list/shiori-event/inputbox/OnTextAreaInputCancel.md)
- [list/sakura-script/open/bang-close-textareabox-ID.note-2.md](list/sakura-script/open/bang-close-textareabox-ID.note-2.md)
- [list/sakura-script/open/bang-close-textareabox-ID.note.md](list/sakura-script/open/bang-close-textareabox-ID.note.md)
- [list/sakura-script/open/bang-open-inputbox-ID.md](list/sakura-script/open/bang-open-inputbox-ID.md)
- [list/shiori-event/inputbox/inputbox.autocomplete.md](list/shiori-event/inputbox/inputbox.autocomplete.md)

- 目次: list/sakura-script/open/index.md

---

## \![close,textareabox,ID]

<!-- source: list/sakura-script/open/bang-close-textareabox-ID.md -->
**カテゴリ:** オープンコマンド

**分類:** さくらスクリプト

**対応:** SSP 2.9.10

### 書式

`\![close,textareabox,ID]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `close`
- `textareabox`
- `ID`

各要素の意味は「説明」を参照してください。

### 説明

IDで指定された複数行入力ボックス(textareabox)を閉じる。全部閉じたい場合は、\_\_SYSTEM_ALL_INPUT\_\_を指定する。<br />
`\![close,inputbox,...]`ではtextareaboxは閉じない。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/sakura-script/open/index.md

---

## \![open,configurationdialog,ダイアログID]

<!-- source: list/sakura-script/open/bang-open-configurationdialog-ID.md -->
**カテゴリ:** オープンコマンド

**分類:** さくらスクリプト

**対応:** Materia / SSP / CROW / Ninix

### 書式

`\![open,configurationdialog,ダイアログID]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `open`
- `configurationdialog`
- `ダイアログID`

各要素の意味は「説明」を参照してください。

### 説明

設定ダイアログ(オーナードローメニューの「本体設定」)を開く。<br />
ダイアログIDで初期表示する画面を指定できる(省略時は前回開いた画面)。<br />
SHIORI Event ※[OnConfigurationDialogHelp](../../shiori-event/dialogbox/OnConfigurationDialogHelp.md)のReference0参照。

### 使用例

```sakurascript
\![open,configurationdialog,talk]SSP本体設定ダイアログの喋り/バルーンのタブを開く。
```

### 関連項目

- [list/shiori-event/dialogbox/OnConfigurationDialogHelp.md](list/shiori-event/dialogbox/OnConfigurationDialogHelp.md)

- 目次: list/sakura-script/open/index.md

---

## \![open,ghostexplorer]

<!-- source: list/sakura-script/open/bang-open-ghostexplorer.md -->
**カテゴリ:** オープンコマンド

**分類:** さくらスクリプト

**対応:** Materia / SSP / CROW

### 書式

`\![open,ghostexplorer]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `open`
- `ghostexplorer`

各要素の意味は「説明」を参照してください。

### 説明

ゴーストエクスプローラを開く。<br />
オーナードローメニューから開くことも可能。<br />
以下～エクスプローラは、ゴーストエクスプローラの種類(T)から変更することで手動で変更も出来る。

### 使用例

```sakurascript
\![open,ghostexplorer]ゴーストエクスプローラを開く。
```

### 関連項目

- 目次: list/sakura-script/open/index.md

---

## \![open,shellexplorer]

<!-- source: list/sakura-script/open/bang-open-shellexplorer.md -->
**カテゴリ:** オープンコマンド

**分類:** さくらスクリプト

**対応:** Materia / SSP / CROW

### 書式

`\![open,shellexplorer]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `open`
- `shellexplorer`

各要素の意味は「説明」を参照してください。

### 説明

シェルエクスプローラを開く。表示されるのは現在起動中のゴーストのシェルのみ。

### 使用例

```sakurascript
\![open,shellexplorer]シェルエクスプローラを開く。
```

### 関連項目

- 目次: list/sakura-script/open/index.md

---

## \![open,balloonexplorer]

<!-- source: list/sakura-script/open/bang-open-balloonexplorer.md -->
**カテゴリ:** オープンコマンド

**分類:** さくらスクリプト

**対応:** Materia / SSP / CROW

### 書式

`\![open,balloonexplorer]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `open`
- `balloonexplorer`

各要素の意味は「説明」を参照してください。

### 説明

バルーンエクスプローラを開く。

### 使用例

```sakurascript
\![open,balloonexplorer]バルーンエクスプローラを開く。
```

### 関連項目

- 目次: list/sakura-script/open/index.md

---

## \![open,headlinesensorexplorer]

<!-- source: list/sakura-script/open/bang-open-headlinesensorexplorer.md -->
**カテゴリ:** オープンコマンド

**分類:** さくらスクリプト

**対応:** Materia / SSP / CROW

### 書式

`\![open,headlinesensorexplorer]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `open`
- `headlinesensorexplorer`

各要素の意味は「説明」を参照してください。

### 説明

ヘッドライセンスエクスプローラを開く。

### 使用例

```sakurascript
\![open,headlinesensorexplorer]ヘッドラインエクスプローラを開く。
```

### 関連項目

- 目次: list/sakura-script/open/index.md

---

## \![open,pluginexplorer]

<!-- source: list/sakura-script/open/bang-open-pluginexplorer.md -->
**カテゴリ:** オープンコマンド

**分類:** さくらスクリプト

**対応:** SSP

### 書式

`\![open,pluginexplorer]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `open`
- `pluginexplorer`

各要素の意味は「説明」を参照してください。

### 説明

プラグインエクスプローラを開く。

### 使用例

```sakurascript
\![open,pluginexplorer]プラグインエクスプローラを開く。
```

### 関連項目

- 目次: list/sakura-script/open/index.md

---

## \![open,calendarskinexplorer]

<!-- source: list/sakura-script/open/bang-open-calendarskinexplorer.md -->
**カテゴリ:** オープンコマンド

**分類:** さくらスクリプト

**対応:** SSP

### 書式

`\![open,calendarskinexplorer]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `open`
- `calendarskinexplorer`

各要素の意味は「説明」を参照してください。

### 説明

カレンダースキンエクスプローラを開く。

### 使用例

```sakurascript
\![open,calendarskinexplorer]カレンダースキンエクスプローラを開く。
```

### 関連項目

- 目次: list/sakura-script/open/index.md

---

## \![open,calendarpluginexplorer]

<!-- source: list/sakura-script/open/bang-open-calendarpluginexplorer.md -->
**カテゴリ:** オープンコマンド

**分類:** さくらスクリプト

**対応:** SSP

### 書式

`\![open,calendarpluginexplorer]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `open`
- `calendarpluginexplorer`

各要素の意味は「説明」を参照してください。

### 説明

カレンダープラグイン(スケジュールセンサ)エクスプローラを開く。

### 使用例

```sakurascript
\![open,calendarpluginexplorer]カレンダープラグインエクスプローラを開く。
```

### 関連項目

- 目次: list/sakura-script/open/index.md

---

## \![open,rateofusegraph]

<!-- source: list/sakura-script/open/bang-open-rateofusegraph.md -->
**カテゴリ:** オープンコマンド

**分類:** さくらスクリプト

**対応:** Materia / SSP / CROW

### 書式

`\![open,rateofusegraph]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `open`
- `rateofusegraph`

各要素の意味は「説明」を参照してください。

### 説明

ゴースト使用率を表示する。

### 使用例

```sakurascript
\![open,rateofusegraph]ゴースト使用率を表示する。
```

### 関連項目

- 目次: list/sakura-script/open/index.md

---

## \![open,rateofusegraphballoon]

<!-- source: list/sakura-script/open/bang-open-rateofusegraphballoon.md -->
**カテゴリ:** オープンコマンド

**分類:** さくらスクリプト

**対応:** Materia / SSP 2.3.77

### 書式

`\![open,rateofusegraphballoon]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `open`
- `rateofusegraphballoon`

各要素の意味は「説明」を参照してください。

### 説明

バルーン使用率を表示する。未対応環境ではrateofusegraphを実行したのと同じになる。

### 使用例

```sakurascript
\![open,rateofusegraphballoon]バルーン使用率を表示する。
```

### 関連項目

- 目次: list/sakura-script/open/index.md

---

## \![open,rateofusegraphtotal]

<!-- source: list/sakura-script/open/bang-open-rateofusegraphtotal.md -->
**カテゴリ:** オープンコマンド

**分類:** さくらスクリプト

**対応:** Materia

### 書式

`\![open,rateofusegraphtotal]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `open`
- `rateofusegraphtotal`

各要素の意味は「説明」を参照してください。

### 説明

ゴースト使用率(合算)を表示する。現時点でMateria以外未対応(rateofusegraphを実行したのと同じになる)

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/sakura-script/open/index.md

---

## \![open,calendar]

<!-- source: list/sakura-script/open/bang-open-calendar.md -->
**カテゴリ:** オープンコマンド

**分類:** さくらスクリプト

**対応:** SSP

### 書式

`\![open,calendar]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `open`
- `calendar`

各要素の意味は「説明」を参照してください。

### 説明

カレンダーを開く。

### 使用例

```sakurascript
\![open,calendar]カレンダーを開く。
```

### 関連項目

- 目次: list/sakura-script/open/index.md

---

## \![open,help,ダイアログID]

<!-- source: list/sakura-script/open/bang-open-help-ID.md -->
**カテゴリ:** オープンコマンド

**分類:** さくらスクリプト

**対応:** SSP

### 書式

`\![open,help,ダイアログID]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `open`
- `help`
- `ダイアログID`

各要素の意味は「説明」を参照してください。

### 説明

SSPヘルプを開く。<br />
ダイアログIDに設定ダイアログのID名(※[OnConfigurationDialogHelpのReference0参照](../../shiori-event/dialogbox/OnConfigurationDialogHelp.md))で、その設定ダイアログについてのヘルプを展開。省略時はインデックスページを開く。

### 使用例

```sakurascript
\![open,help,talk]ブラウザで、https://ukatech.shillest.net/ukadoc-ssp/の喋り/バルーンのページを開く。
```

### 関連項目

- [list/shiori-event/dialogbox/OnConfigurationDialogHelp.md](list/shiori-event/dialogbox/OnConfigurationDialogHelp.md)

- 目次: list/sakura-script/open/index.md

---

## \![open,messenger]

<!-- source: list/sakura-script/open/bang-open-messenger.md -->
**カテゴリ:** オープンコマンド

**分類:** さくらスクリプト

**対応:** SSP

### 書式

`\![open,messenger]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `open`
- `messenger`

各要素の意味は「説明」を参照してください。

### 説明

インスタントメッセンジャーを開く。<br />
オーナードローメニューからは、「機能(F) -\> SSPメッセンジャ(M)」で実行できる。

### 使用例

```sakurascript
\![open,messenger]インスタントメッセンジャーを開く。
```

### 関連項目

- 目次: list/sakura-script/open/index.md

---

## \![open,readme]

<!-- source: list/sakura-script/open/bang-open-readme.md -->
**カテゴリ:** オープンコマンド

**分類:** さくらスクリプト

**対応:** SSP / Ninix

### 書式

`\![open,readme]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `open`
- `readme`

各要素の意味は「説明」を参照してください。

### 説明

readme.txtを開く。<br />
何も指定しな場合、起動中ゴーストの、\[実行したゴーストのフォルダ\]/ghost/master/descript.txtのreadmeに指定してあるファイルが開く。<br />
`\![open,readme,種類(ghost/shell/balloon/headline/plugin/calendar.skin/calendar.plugin),名前]` と指定すると、指定したreadmeが開く。例：`\![open,readme,ghost,Emily/Phase4]`<br />
calendar.skinはカレンダースキン、calendar.pluginはカレンダープラグイン（スケジュールセンサ）。「calendar skin」「calendar plugin」のスペース区切り表記も受け付ける。

### 使用例

```sakurascript
\![open,readme]readme.txtを開く。
```

### 関連項目

- 目次: list/sakura-script/open/index.md

---

## \![open,terms]

<!-- source: list/sakura-script/open/bang-open-terms.md -->
**カテゴリ:** オープンコマンド

**分類:** さくらスクリプト

**対応:** SSP 2.5.33

### 書式

`\![open,terms]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `open`
- `terms`

各要素の意味は「説明」を参照してください。

### 説明

起動中ゴーストの、\[実行したゴーストのフォルダ\]/terms.txtを使用し、利用条件ダイアログを表示する。<br />
terms.txtがない場合は効果がない（エラー音のみ）<br />
ユーザーの操作をダイアログで強制的に中断するので、濫用すべきではない。

### 使用例

```sakurascript
\![open,terms]terms.txtを開く。
```

### 関連項目

- 目次: list/sakura-script/open/index.md

---

## \![open,file,ファイル名]

<!-- source: list/sakura-script/open/bang-open-file.md -->
**カテゴリ:** オープンコマンド

**分類:** さくらスクリプト

**対応:** SSP

### 書式

`\![open,file,ファイル名]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `open`
- `file`
- `ファイル名`

各要素の意味は「説明」を参照してください。

### 説明

ファイルを実行する。\[実行したゴーストのフォルダ\]/ghost/master/からの相対パスか、絶対パスで指定。<br />
windowsの環境変数(%SYSTEMROOT%,%SYSTEM%,%TEMP%等)を使う事ができる。<br />
ファイル名に実行ファイルを指定した場合、自動でパス探索する。

### 使用例

```sakurascript
\![open,file,shell/master/surface0.png]shell/masterフォルダのsurface0.pngが開かれる。
```

```sakurascript
\![open,file,%ComSpec%]コマンドプロンプトが実行される。
```

```sakurascript
\![open,file,TortoiseProc.exe]TortoiseSVNがインストールされていれば、パスを自動で検索して実行する。
```

### 関連項目

- 目次: list/sakura-script/open/index.md

---

## \![open,dialog,open,パラメータ]

<!-- source: list/sakura-script/open/bang-open-dialog-open.md -->
**カテゴリ:** オープンコマンド

**分類:** さくらスクリプト

**対応:** SSP

### 書式

`\![open,dialog,open,パラメータ]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `open`
- `dialog`
- `open`
- `パラメータ`

各要素の意味は「説明」を参照してください。

### 説明

ファイルを開くのダイアログを開く。このダイアログでファイルを選択しても、実際にファイルが開かれるわけではない。<br />
決定時、SHIORIイベント[OnSystemDialog](../../shiori-event/dialogbox/OnSystemDialog.md)が発生し、reference0に「open」、Reference2にファイルパスが格納されているため、ここで実際の処理を各ゴースト作者が作成し実行させる。<br />
閉じるとSHIORIイベント[OnSystemDialogCancel](../../shiori-event/dialogbox/OnSystemDialogCancel.md)が発生する。<br />
[パラメータ指定は後述](bang-open-dialog-color.note.md)をカンマ区切りで複数指定。

### 使用例

```sakurascript
\![open,dialog,open,--title=オープンダイアログ表示テスト,--dir=C:/SSP/ghost/emily4/ghost/master,--filter=辞書ファイル|dic*.txt;*.dic;*.aym;*.kis|全てのファイル|*.*,--id=テストダイアログ]SSPがCドライブ直下に、SSPという名前のフォルダで存在する場合、Emily/Phase4.5の[実行したゴーストのフォルダ]/ghost/masterを初期位置とし、dic～.txtと～.dicと～.aymと～.kisのファイルのみ表示する。
```

### 関連項目

- [list/shiori-event/dialogbox/OnSystemDialog.md](list/shiori-event/dialogbox/OnSystemDialog.md)
- [list/shiori-event/dialogbox/OnSystemDialogCancel.md](list/shiori-event/dialogbox/OnSystemDialogCancel.md)
- [list/sakura-script/open/bang-open-dialog-color.note.md](list/sakura-script/open/bang-open-dialog-color.note.md)

- 目次: list/sakura-script/open/index.md

---

## \![open,dialog,save,パラメータ]

<!-- source: list/sakura-script/open/bang-open-dialog-save.md -->
**カテゴリ:** オープンコマンド

**分類:** さくらスクリプト

**対応:** SSP

### 書式

`\![open,dialog,save,パラメータ]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `open`
- `dialog`
- `save`
- `パラメータ`

各要素の意味は「説明」を参照してください。

### 説明

ファイルの保存のダイアログを開く。このダイアログで保存を行っても、実際に何かが保存されるわけではない。<br />
決定時、SHIORIイベント[OnSystemDialog](../../shiori-event/dialogbox/OnSystemDialog.md)が発生し、reference0に「save」、Reference2にファイルパスが格納されているため、ここで実際の処理を各ゴースト作者が作成し実行させる。<br />
閉じるとSHIORIイベント[OnSystemDialogCancel](../../shiori-event/dialogbox/OnSystemDialogCancel.md)が発生する。<br />
[パラメータ指定は後述](bang-open-dialog-color.note.md)をカンマ区切りで複数指定。

### 使用例

```sakurascript
\![open,dialog,save,--title=セーブダイアログ表示テスト,--dir=__system_mydocument__,--filter=テキストファイル|*.txt;*.dic,--ext=txt,--name=test,--id=テスト保存ダイアログ]マイドキュメントを初期位置として、.txtと.dicのファイルのみを表示し、初期ファイル名「test.txt」の保存ダイアログを開く。
```

### 関連項目

- [list/shiori-event/dialogbox/OnSystemDialog.md](list/shiori-event/dialogbox/OnSystemDialog.md)
- [list/shiori-event/dialogbox/OnSystemDialogCancel.md](list/shiori-event/dialogbox/OnSystemDialogCancel.md)
- [list/sakura-script/open/bang-open-dialog-color.note.md](list/sakura-script/open/bang-open-dialog-color.note.md)

- 目次: list/sakura-script/open/index.md

---

## \![open,dialog,folder,パラメータ]

<!-- source: list/sakura-script/open/bang-open-dialog-folder.md -->
**カテゴリ:** オープンコマンド

**分類:** さくらスクリプト

**対応:** SSP

### 書式

`\![open,dialog,folder,パラメータ]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `open`
- `dialog`
- `folder`
- `パラメータ`

各要素の意味は「説明」を参照してください。

### 説明

フォルダ選択のダイアログを開く。このダイアログで選択しても、実際に何かが行われるわけではない。<br />
決定時、SHIORIイベント[OnSystemDialog](../../shiori-event/dialogbox/OnSystemDialog.md)が発生し、reference0に「folder」、Reference2にフォルダパスが格納されているため、ここで実際の処理を各ゴースト作者が作成し実行させる。<br />
閉じるとSHIORIイベント[OnSystemDialogCancel](../../shiori-event/dialogbox/OnSystemDialogCancel.md)が発生する。<br />
[パラメータ指定は後述](bang-open-dialog-color.note.md)をカンマ区切りで複数指定。

### 使用例

```sakurascript
\![open,dialog,folder,--title=フォルダ選択ダイアログ表示テスト,--id=OnTestFolderDialog]ダイアログで前回開いた場所を初期位置として、フォルダ選択ダイアログを開く。保存ボタンを押すと、指定したID名が「OnTestFolderDialog」でOnで始まっているため、同名のSHIORIイベントOnTestFolderDialogが通知される。
```

### 関連項目

- [list/shiori-event/dialogbox/OnSystemDialog.md](list/shiori-event/dialogbox/OnSystemDialog.md)
- [list/shiori-event/dialogbox/OnSystemDialogCancel.md](list/shiori-event/dialogbox/OnSystemDialogCancel.md)
- [list/sakura-script/open/bang-open-dialog-color.note.md](list/sakura-script/open/bang-open-dialog-color.note.md)

- 目次: list/sakura-script/open/index.md

---

## \![open,dialog,color,パラメータ]

<!-- source: list/sakura-script/open/bang-open-dialog-color.md -->
**カテゴリ:** オープンコマンド

**分類:** さくらスクリプト

**対応:** SSP

### 書式

`\![open,dialog,color,パラメータ]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `open`
- `dialog`
- `color`
- `パラメータ`

各要素の意味は「説明」を参照してください。

### 説明

カラーパレットのダイアログを開く。このダイアログで色を指定しても、実際に何かが行われるわけではない。<br />
決定時、SHIORIイベント[OnSystemDialog](../../shiori-event/dialogbox/OnSystemDialog.md)が発生し、reference0に「color」、Reference2に「R,G,B」形式で選択した色が格納されているため、ここで実際の処理を各ゴースト作者が作成し実行させる。<br />
閉じるとSHIORIイベント[OnSystemDialogCancel](../../shiori-event/dialogbox/OnSystemDialogCancel.md)が発生する。<br />
パラメータは以下をカンマ区切りで指定可能。

- **--color=R G B**: RGBをそれぞれ0～255で指定
- **--id=イベントID**: OnSystemDialog/OnSystemDialogCancelに送るID<br />
  イベントIDをOn～にするとそのIDのイベントが発生する。Referenceの内容はOnSystemDialogと同じ。<br />
  Reference0は固定で「color」が入っている。

### 使用例

```sakurascript
\![open,dialog,color,--color=255 0 0,--id=テストカラーダイアログ]初期表示色が赤のカラーパレットダイアログを表示。
```

### 関連項目

- [list/shiori-event/dialogbox/OnSystemDialog.md](list/shiori-event/dialogbox/OnSystemDialog.md)
- [list/shiori-event/dialogbox/OnSystemDialogCancel.md](list/shiori-event/dialogbox/OnSystemDialogCancel.md)

- 目次: list/sakura-script/open/index.md

---

## \![close,dialog,ID]

<!-- source: list/sakura-script/open/bang-close-dialog-ID.md -->
**カテゴリ:** オープンコマンド

**分類:** さくらスクリプト

**対応:** SSP

### 書式

`\![close,dialog,ID]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `close`
- `dialog`
- `ID`

各要素の意味は「説明」を参照してください。

### 説明

指定したイベントIDのダイアログを閉じる。全部の場合は\_\_SYSTEM_ALL_DIALOG\_\_を指定。

### 使用例

```sakurascript
\![close,dialog,テストカラーダイアログ]現在表示されているダイアログのうち、idが「テストカラーダイアログ」のものを閉じる。ダイアログが閉じられた場合、OnSystemDialogCancelが通知される。
```

### 関連項目

- 目次: list/sakura-script/open/index.md

---

## \![open,surfacetest]

<!-- source: list/sakura-script/open/bang-open-surfacetest.md -->
**カテゴリ:** オープンコマンド

**分類:** さくらスクリプト

**対応:** SSP

### 書式

`\![open,surfacetest]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `open`
- `surfacetest`

各要素の意味は「説明」を参照してください。

### 説明

サーフェステストダイアログを開く。本体設定で「開発者用機能」がONになっていない場合は無視される。

### 使用例

```sakurascript
\![open,surfacetest]サーフェステストダイアログを開く。
```

### 関連項目

- 目次: list/sakura-script/open/index.md

---

## \![open,aigraph]

<!-- source: list/sakura-script/open/bang-open-aigraph.md -->
**カテゴリ:** オープンコマンド

**分類:** さくらスクリプト

**対応:** SSP

### 書式

`\![open,aigraph]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `open`
- `aigraph`

各要素の意味は「説明」を参照してください。

### 説明

AIグラフを開く。実行したゴーストがSHIORIリソース[getaistate](../../shiori-resource/ghost/getaistate.md)に反応しない場合、何も起こらない。

### 使用例

```sakurascript
\![open,aigraph]AIグラフを開く。
```

### 関連項目

- [list/shiori-resource/ghost/getaistate.md](list/shiori-resource/ghost/getaistate.md)

- 目次: list/sakura-script/open/index.md

---

## \![open,developer]

<!-- source: list/sakura-script/open/bang-open-developer.md -->
**カテゴリ:** オープンコマンド

**分類:** さくらスクリプト

**対応:** SSP 2.5.78

### 書式

`\![open,developer]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `open`
- `developer`

各要素の意味は「説明」を参照してください。

### 説明

開発用パレットを開く。開発者用モードがOFFの場合は何も起こらない。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/sakura-script/open/index.md

---

## \![open,shiorirequest]

<!-- source: list/sakura-script/open/bang-open-shiorirequest.md -->
**カテゴリ:** オープンコマンド

**分類:** さくらスクリプト

**対応:** SSP 2.5.78

### 書式

`\![open,shiorirequest]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `open`
- `shiorirequest`

各要素の意味は「説明」を参照してください。

### 説明

SHIORI Request 送信パレットを開く。開発者用モードがOFFの場合は何も起こらない。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/sakura-script/open/index.md

---

## \![open,errorlog]

<!-- source: list/sakura-script/open/bang-open-errorlog.md -->
**カテゴリ:** オープンコマンド

**分類:** さくらスクリプト

**対応:** SSP

### 書式

`\![open,errorlog]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `open`
- `errorlog`

各要素の意味は「説明」を参照してください。

### 説明

エラーログウィンドウを開く。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/sakura-script/open/index.md

---

## \![open,dressupexplorer]

<!-- source: list/sakura-script/open/bang-open-dressupexplorer.md -->
**カテゴリ:** オープンコマンド

**分類:** さくらスクリプト

**対応:** SSP 2.7.00 RC3

### 書式

`\![open,dressupexplorer]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `open`
- `dressupexplorer`

各要素の意味は「説明」を参照してください。

### 説明

着せ替えエクスプローラを開く。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/sakura-script/open/index.md

---

## \![open,pictureviewer,(ファイル名)]

<!-- source: list/sakura-script/open/bang-open-pictureviewer.md -->
**カテゴリ:** オープンコマンド

**分類:** さくらスクリプト

**対応:** SSP 2.8.33

### 書式

`\![open,pictureviewer,(ファイル名)]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `open`
- `pictureviewer`
- `(ファイル名)`

各要素の意味は「説明」を参照してください。

### 説明

画像ビューアを開く。(ファイル名)を指定すると、そのファイルを自動的に表示する(オプション)

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/sakura-script/open/index.md

---

## \![open,archiveviewer,(ファイル名)]

<!-- source: list/sakura-script/open/bang-open-archiveviewer.md -->
**カテゴリ:** オープンコマンド

**分類:** さくらスクリプト

**対応:** SSP 2.8.66

### 書式

`\![open,archiveviewer,(ファイル名)]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `open`
- `archiveviewer`
- `(ファイル名)`

各要素の意味は「説明」を参照してください。

### 説明

アーカイブビューアを開く。(ファイル名)を指定すると、そのファイルを自動的に表示する(オプション)

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/sakura-script/open/index.md

---

## \![open,backlogviewer]

<!-- source: list/sakura-script/open/bang-open-backlogviewer.md -->
**カテゴリ:** オープンコマンド

**分類:** さくらスクリプト

**対応:** SSP 2.8.52

### 書式

`\![open,backlogviewer]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `open`
- `backlogviewer`

各要素の意味は「説明」を参照してください。

### 説明

バックログ(発言履歴)ウィンドウを開く。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/sakura-script/open/index.md

---

## \![set,property,プロパティ名,値]

<!-- source: list/sakura-script/property-system-operation/bang-set-property.md -->
**カテゴリ:** プロパティシステム操作コマンド

**分類:** さくらスクリプト

**対応:** SSP / CROW

### 書式

`\![set,property,プロパティ名,値]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `set`
- `property`
- `プロパティ名`
- `値`

各要素の意味は「説明」を参照してください。

### 説明

プロパティシステムへの値の入力。<br />
※プロパティシステムの詳細は[プロパティシステム](../../propertysystem/index.md)のページ参照。

### 使用例

```sakurascript
\![set,property,currentghost.shelllist(master).menu,hidden]オーナードローメニューのシェル(S)から、masterシェルを非表示にし手動で変更出来ないようにする。\![set,property,currentghost.shelllist(master).menu,]masterシェルを再度オーナードローメニューに表示する。
```

### 関連項目

- 目次: list/sakura-script/property-system-operation/index.md

---

## \![get,property,イベント名,プロパティ名,プロパティ名,...]

<!-- source: list/sakura-script/property-system-operation/bang-get-property.md -->
**カテゴリ:** プロパティシステム操作コマンド

**分類:** さくらスクリプト

**対応:** SSP / CROW

### 書式

`\![get,property,イベント名,プロパティ名,プロパティ名,...]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `get`
- `property`
- `イベント名`
- `プロパティ名`
- `プロパティ名`
- `...`

各要素の意味は「説明」を参照してください。

### 説明

プロパティシステムの値の取得。<br />
イベント名で指定したイベントが発生し、そのreference0以降にひとつずつプロパティシステムの値が入る。<br />
※プロパティシステムの詳細は[プロパティシステム](../../propertysystem/index.md)のページ参照。

### 使用例

```sakurascript
このスクリプトの再生後、SHIORIイベント「SSPからバルーン情報取得」が通知される。Reference0に現在使用中のバルーンの、本体側の表示可能な幅(ピクセル数)、Reference1にその高さが入っている。\![get,property,SSPからバルーン情報取得,currentghost.balloon.scope(0).validwidth.initial,currentghost.balloon.scope(0).validheight.initial]
```

### 関連項目

- 目次: list/sakura-script/property-system-operation/index.md

---

## \![execute,http-get,URL]

<!-- source: list/sakura-script/misc/bang-execute-http-get-URL.md -->
**カテゴリ:** 未分類コマンド

**分類:** さくらスクリプト

**対応:** Materia / SSP / Ninix

### 書式

`\![execute,http-get,URL]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `execute`
- `http-get`
- `URL`

各要素の意味は「説明」を参照してください。

### 説明

http get リクエストを行い、レスポンスをファイルに格納する。<br />
ファイルは\[実行したゴーストのフォルダ\]/ghost/master/varフォルダに格納される。

### 使用例

```sakurascript
\![execute,http-get,http://ssp.shillest.net/ukadoc/manual/list_sakura_script.html]ukadocのさくらスクリプトリスト(このページ)を取得し、varフォルダにlist_sakura_script.htmlを保存する。
```

### 関連項目

- 目次: list/sakura-script/misc/index.md

---

## \![execute,http-get,URL,パラメータ]

<!-- source: list/sakura-script/misc/bang-execute-http-get-URL-2.md -->
**カテゴリ:** 未分類コマンド

**分類:** さくらスクリプト

**対応:** SSP / Ninix

### 書式

`\![execute,http-get,URL,パラメータ]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `execute`
- `http-get`
- `URL`
- `パラメータ`

各要素の意味は「説明」を参照してください。

### 説明

パラメータ付きでhttp get リクエストを行い、レスポンスをファイルに格納する。<br />
ファイルは\[実行したゴーストのフォルダ\]/ghost/master/varフォルダに格納される。

### 使用例

```sakurascript
\![execute,http-get,http://search.yahoo.co.jp/search,p=SSP 伺か]YAHOOでの「SSP 伺か」の検索結果ページを、そのまま保存する。
```

### 関連項目

- 目次: list/sakura-script/misc/index.md

---

## \![execute,http-post,URL,パラメータ]

<!-- source: list/sakura-script/misc/bang-execute-http-post-URL.md -->
**カテゴリ:** 未分類コマンド

**分類:** さくらスクリプト

**対応:** SSP / Ninix

### 書式

`\![execute,http-post,URL,パラメータ]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `execute`
- `http-post`
- `URL`
- `パラメータ`

各要素の意味は「説明」を参照してください。

### 説明

パラメータ付きでhttp post リクエストを行い、レスポンスをファイルに格納する。<br />
ファイルは\[実行したゴーストのフォルダ\]/ghost/master/varフォルダに格納される。

### 使用例

```sakurascript
\![execute,http-post,http://jbbs.shitaraba.net/bbs/read.cgi/computer/44300/1432574039/,BBS=44300&KEY=1432574039&DIR=computer&MESSAGE=テストメッセージ]ゴースト回覧板３ｒｄの、テストスレに「テストメッセージ」と本文に入れて送信する。※したらば掲示板がスパム対策を強化したため現在書き込み不可。
```

### 関連項目

- 目次: list/sakura-script/misc/index.md

---

## \![execute,http-get,URL,オプション,オプション,オプション...]

<!-- source: list/sakura-script/misc/bang-execute-http-get-URL-3.md -->
**カテゴリ:** 未分類コマンド

**分類:** さくらスクリプト

**対応:** SSP / Ninix

### 書式

`\![execute,http-get,URL,オプション,オプション,オプション...]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `execute`
- `http-get`
- `URL`
- `オプション`
- `オプション`
- `オプション...`

各要素の意味は「説明」を参照してください。

### 説明

[※オプション](bang-execute-http-options-URL.note.md)付きでhttp get リクエストを行い、レスポンスをファイルに格納する。<br />
ファイルは\[実行したゴーストのフォルダ\]/ghost/master/varフォルダに格納される。

### 使用例

```sakurascript
\![execute,http-get,http://search.yahoo.co.jp/search,--async=伺か検索,--file=検索結果ファイル.txt,--nodescript,--param=p=SSP 伺か,--timeout=5]YAHOOでの「SSP 伺か」の検索結果ページを、[実行したゴーストのフォルダ]/ghost/master/var/検索結果ファイル.txtに保存する。実行時、オンラインマーカーやダウンロード状況を出さない。5秒応答がなければタイムアウトする。
```

### 関連項目

- [list/sakura-script/misc/bang-execute-http-options-URL.note.md](list/sakura-script/misc/bang-execute-http-options-URL.note.md)

- 目次: list/sakura-script/misc/index.md

---

## \![execute,http-post,URL,オプション,オプション,オプション...]

<!-- source: list/sakura-script/misc/bang-execute-http-post-URL-2.md -->
**カテゴリ:** 未分類コマンド

**分類:** さくらスクリプト

**対応:** SSP / Ninix

### 書式

`\![execute,http-post,URL,オプション,オプション,オプション...]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `execute`
- `http-post`
- `URL`
- `オプション`
- `オプション`
- `オプション...`

各要素の意味は「説明」を参照してください。

### 説明

[※オプション](bang-execute-http-options-URL.note.md)付きでhttp post リクエストを行い、レスポンスをファイルに格納する。<br />
ファイルは\[実行したゴーストのフォルダ\]/ghost/master/varフォルダに格納される。

### 使用例

```sakurascript
\![execute,http-post,http://jbbs.shitaraba.net/bbs/read.cgi/computer/44300/1432574039/,--async=書き込みテスト,--param=BBS=44300&KEY=1432574039&DIR=computer&MESSAGE=テストメッセージ]ゴースト回覧板３ｒｄの、テストスレに「テストメッセージ」と本文に入れて送信する。5秒応答がなければタイムアウトする。※したらば掲示板がスパム対策を強化したため現在書き込み不可。
```

### 関連項目

- [list/sakura-script/misc/bang-execute-http-options-URL.note.md](list/sakura-script/misc/bang-execute-http-options-URL.note.md)

- 目次: list/sakura-script/misc/index.md

---

## \![execute,http-head,URL,オプション,オプション,オプション...]

<!-- source: list/sakura-script/misc/bang-execute-http-head-URL.md -->
**カテゴリ:** 未分類コマンド

**分類:** さくらスクリプト

**対応:** SSP 2.6.40 / Ninix

### 書式

`\![execute,http-head,URL,オプション,オプション,オプション...]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `execute`
- `http-head`
- `URL`
- `オプション`
- `オプション`
- `オプション...`

各要素の意味は「説明」を参照してください。

### 説明

[※オプション](bang-execute-http-options-URL.note.md)付きでhttp head リクエストを行う。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/sakura-script/misc/bang-execute-http-options-URL.note.md](list/sakura-script/misc/bang-execute-http-options-URL.note.md)

- 目次: list/sakura-script/misc/index.md

---

## \![execute,http-put,URL,オプション,オプション,オプション...]

<!-- source: list/sakura-script/misc/bang-execute-http-put-URL.md -->
**カテゴリ:** 未分類コマンド

**分類:** さくらスクリプト

**対応:** SSP 2.6.40 / Ninix

### 書式

`\![execute,http-put,URL,オプション,オプション,オプション...]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `execute`
- `http-put`
- `URL`
- `オプション`
- `オプション`
- `オプション...`

各要素の意味は「説明」を参照してください。

### 説明

[※オプション](bang-execute-http-options-URL.note.md)付きでhttp put リクエストを行う。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/sakura-script/misc/bang-execute-http-options-URL.note.md](list/sakura-script/misc/bang-execute-http-options-URL.note.md)

- 目次: list/sakura-script/misc/index.md

---

## \![execute,http-delete,URL,オプション,オプション,オプション...]

<!-- source: list/sakura-script/misc/bang-execute-http-delete-URL.md -->
**カテゴリ:** 未分類コマンド

**分類:** さくらスクリプト

**対応:** SSP 2.6.40 / Ninix

### 書式

`\![execute,http-delete,URL,オプション,オプション,オプション...]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `execute`
- `http-delete`
- `URL`
- `オプション`
- `オプション`
- `オプション...`

各要素の意味は「説明」を参照してください。

### 説明

[※オプション](bang-execute-http-options-URL.note.md)付きでhttp delete リクエストを行う。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/sakura-script/misc/bang-execute-http-options-URL.note.md](list/sakura-script/misc/bang-execute-http-options-URL.note.md)

- 目次: list/sakura-script/misc/index.md

---

## \![execute,http-patch,URL,オプション,オプション,オプション...]

<!-- source: list/sakura-script/misc/bang-execute-http-patch-URL.md -->
**カテゴリ:** 未分類コマンド

**分類:** さくらスクリプト

**対応:** SSP 2.7.34

### 書式

`\![execute,http-patch,URL,オプション,オプション,オプション...]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `execute`
- `http-patch`
- `URL`
- `オプション`
- `オプション`
- `オプション...`

各要素の意味は「説明」を参照してください。

### 説明

[※オプション](bang-execute-http-options-URL.note.md)付きでhttp patch リクエストを行う。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/sakura-script/misc/bang-execute-http-options-URL.note.md](list/sakura-script/misc/bang-execute-http-options-URL.note.md)

- 目次: list/sakura-script/misc/index.md

---

## \![execute,http-options,URL,オプション,オプション,オプション...]

<!-- source: list/sakura-script/misc/bang-execute-http-options-URL.md -->
**カテゴリ:** 未分類コマンド

**分類:** さくらスクリプト

**対応:** SSP 2.7.34

### 書式

`\![execute,http-options,URL,オプション,オプション,オプション...]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `execute`
- `http-options`
- `URL`
- `オプション`
- `オプション`
- `オプション...`

各要素の意味は「説明」を参照してください。

### 説明

[※オプション](bang-execute-http-options-URL.note.md)付きでhttp options リクエストを行う。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/sakura-script/misc/bang-execute-http-options-URL.note.md](list/sakura-script/misc/bang-execute-http-options-URL.note.md)

- 目次: list/sakura-script/misc/index.md

---

## \![execute,rss-get,URL,オプション,オプション,オプション...]

<!-- source: list/sakura-script/misc/bang-execute-rss-get-URL.md -->
**カテゴリ:** 未分類コマンド

**分類:** さくらスクリプト

**対応:** SSP 絞り込み 2.8.92～

### 書式

`\![execute,rss-get,URL,オプション,オプション,オプション...]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `execute`
- `rss-get`
- `URL`
- `オプション`
- `オプション`
- `オプション...`

各要素の意味は「説明」を参照してください。

### 説明

[※オプション](bang-execute-http-options-URL.note.md)付きでhttp get リクエストを行い、レスポンスをRSS/Atomフィードとして解析したのち、解析結果をイベントとして通知する。<br />
パラメータ群の指定はhttp-postと同じ。

取得した項目は[OnExecuteRSSComplete](../../shiori-event/other-communication/OnExecuteRSSComplete.md)、失敗時は[OnExecuteRSSFailure](../../shiori-event/other-communication/OnExecuteRSSFailure.md)で通知される。

\[2.8.92\] どの項目をいくつ返すかは[RSS絞り込みオプション](bang-execute-rss-post-URL.note.md)（--from・--to・--limit）で指定できる。無指定の場合は全項目を返す。

### 使用例

```sakurascript
\![execute,rss-get,https://example.com/feed.xml,--async=OnMyFeed,--limit=5]最新の5件をOnMyFeedで受け取る。
```

```sakurascript
\![execute,rss-get,https://example.com/feed.xml,--async=OnMyFeed,--from=20261201,--to=20261207]2026年12月1日から7日までの項目だけを受け取る。
```

### 関連項目

- [list/sakura-script/misc/bang-execute-http-options-URL.note.md](list/sakura-script/misc/bang-execute-http-options-URL.note.md)
- [list/shiori-event/other-communication/OnExecuteRSSComplete.md](list/shiori-event/other-communication/OnExecuteRSSComplete.md)
- [list/shiori-event/other-communication/OnExecuteRSSFailure.md](list/shiori-event/other-communication/OnExecuteRSSFailure.md)
- [list/sakura-script/misc/bang-execute-rss-post-URL.note.md](list/sakura-script/misc/bang-execute-rss-post-URL.note.md)

- 目次: list/sakura-script/misc/index.md

---

## \![execute,rss-post,URL,オプション,オプション,オプション...]

<!-- source: list/sakura-script/misc/bang-execute-rss-post-URL.md -->
**カテゴリ:** 未分類コマンド

**分類:** さくらスクリプト

**対応:** SSP

### 書式

`\![execute,rss-post,URL,オプション,オプション,オプション...]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `execute`
- `rss-post`
- `URL`
- `オプション`
- `オプション`
- `オプション...`

各要素の意味は「説明」を参照してください。

### 説明

[※オプション](bang-execute-http-options-URL.note.md)付きでhttp post リクエストを行い、レスポンスをRSS/Atomフィードとして解析したのち、解析結果をイベントとして通知する。<br />
解析・通知・[絞り込み](bang-execute-rss-post-URL.note.md)の仕様は[rss-get](bang-execute-rss-get-URL.md)と同じ。パラメータ群の指定はhttp-postと同じ。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/sakura-script/misc/bang-execute-http-options-URL.note.md](list/sakura-script/misc/bang-execute-http-options-URL.note.md)
- [list/sakura-script/misc/bang-execute-rss-post-URL.note.md](list/sakura-script/misc/bang-execute-rss-post-URL.note.md)
- [list/sakura-script/misc/bang-execute-rss-get-URL.md](list/sakura-script/misc/bang-execute-rss-get-URL.md)

- 目次: list/sakura-script/misc/index.md

---

## \![execute,ical-get,URL,オプション,オプション,オプション...]

<!-- source: list/sakura-script/misc/bang-execute-ical-get-URL.md -->
**カテゴリ:** 未分類コマンド

**分類:** さくらスクリプト

**対応:** SSP 2.8.90

### 書式

`\![execute,ical-get,URL,オプション,オプション,オプション...]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `execute`
- `ical-get`
- `URL`
- `オプション`
- `オプション`
- `オプション...`

各要素の意味は「説明」を参照してください。

### 説明

[※オプション](bang-execute-http-options-URL.note.md)付きでhttp get リクエストを行い、レスポンスをiCalendar(RFC 5545)のカレンダーとして解析したのち、解析結果をイベントとして通知する。<br />
パラメータ群の指定はhttp-postと同じ。

取得したイベントは[OnExecuteICalComplete](../../shiori-event/other-communication/OnExecuteICalComplete.md)、失敗時は[OnExecuteICalFailure](../../shiori-event/other-communication/OnExecuteICalFailure.md)で通知される。

どのイベントをいくつ返すかは[iCal絞り込みオプション](bang-execute-ical-post-URL.note.md)（--from・--to・--expand・--limit）で指定する。無指定の場合はファイルに書かれたVEVENTを先頭から全件返す。

解析対象はVCALENDAR直下のX-WR-CALNAME・X-WR-TIMEZONE・CALSCALEと、VEVENT（およびその中のVALARM）。SUMMARYを持たないVEVENTは無効とみなして除外される。<br />
なお、--nofileを指定しても解析用の一時ファイルは作成される（指定は無視される）。

### 使用例

```sakurascript
\![execute,ical-get,https://example.com/calendar.ics,--async=OnMyCalendar,--expand=7]今日から7日ぶんの予定を「発生」単位で展開し、OnMyCalendarで受け取る。
```

```sakurascript
\![execute,ical-get,https://example.com/calendar.ics,--async=OnMyCalendar,--from=20261201,--to=20261231,--limit=50]2026年12月に発生する予定を最大50件、VEVENT単位で受け取る。
```

### 関連項目

- [list/sakura-script/misc/bang-execute-http-options-URL.note.md](list/sakura-script/misc/bang-execute-http-options-URL.note.md)
- [list/shiori-event/other-communication/OnExecuteICalComplete.md](list/shiori-event/other-communication/OnExecuteICalComplete.md)
- [list/shiori-event/other-communication/OnExecuteICalFailure.md](list/shiori-event/other-communication/OnExecuteICalFailure.md)
- [list/sakura-script/misc/bang-execute-ical-post-URL.note.md](list/sakura-script/misc/bang-execute-ical-post-URL.note.md)

- 目次: list/sakura-script/misc/index.md

---

## \![execute,ical-post,URL,オプション,オプション,オプション...]

<!-- source: list/sakura-script/misc/bang-execute-ical-post-URL.md -->
**カテゴリ:** 未分類コマンド

**分類:** さくらスクリプト

**対応:** SSP 2.8.90

### 書式

`\![execute,ical-post,URL,オプション,オプション,オプション...]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `execute`
- `ical-post`
- `URL`
- `オプション`
- `オプション`
- `オプション...`

各要素の意味は「説明」を参照してください。

### 説明

[※オプション](bang-execute-http-options-URL.note.md)付きでhttp post リクエストを行い、レスポンスをiCalendar(RFC 5545)のカレンダーとして解析したのち、解析結果をイベントとして通知する。<br />
解析・通知の仕様は[ical-get](bang-execute-ical-get-URL.md)と同じ。パラメータ群の指定はhttp-postと同じ。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/sakura-script/misc/bang-execute-http-options-URL.note.md](list/sakura-script/misc/bang-execute-http-options-URL.note.md)
- [list/sakura-script/misc/bang-execute-ical-get-URL.md](list/sakura-script/misc/bang-execute-ical-get-URL.md)

- 目次: list/sakura-script/misc/index.md

---

## \![execute,schedule-add,オプション,オプション,オプション...]

<!-- source: list/sakura-script/misc/bang-execute-schedule-add.md -->
**カテゴリ:** 未分類コマンド

**分類:** さくらスクリプト

**対応:** SSP 2.8.91

### 書式

`\![execute,schedule-add,オプション,オプション,オプション...]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `execute`
- `schedule-add`
- `オプション`
- `オプション`
- `オプション...`

各要素の意味は「説明」を参照してください。

### 説明

ゴースト用の予定表に予定を1件登録する。登録した予定はSSPのカレンダーに表示され、ユーザーの予定と同じく今日の予定や[OnSchedule5MinutesToGo](../../shiori-event/calendar/OnSchedule5MinutesToGo.md)の対象になる。<br />
ゴースト用の予定表は、ユーザーの予定・スケジュールセンサとは別のファイル（data/schedule/ghost/schedule.ics）に保存され、すべてのゴーストで共有される。他のゴーストが登録した予定も上書き・削除できる。<br />
ユーザーはカレンダー上で閲覧できるが編集はできない。カレンダーのメニュー「すべて削除」→「ゴーストが登録した予定」で一括削除できる。<br />
結果は[OnExecuteScheduleComplete](../../shiori-event/other-communication/OnExecuteScheduleComplete.md)、失敗時は[OnExecuteScheduleFailure](../../shiori-event/other-communication/OnExecuteScheduleFailure.md)で通知される。SSTPなど外部から送られたスクリプトでは実行できない。

オプション（--summary と --start は必須）<br />
--summary=タイトル : 予定のタイトル(SUMMARY)。<br />
--start=日時 : 開始日時。yyyymmdd なら終日予定、yyyymmddThhmm または yyyymmddThhmmss なら時刻付き（ローカル時刻）。区切りの - と : は無視される。<br />
--end=日時 : 終了日時。書式は --start と同じ。省略時は開始日の1日だけの予定になる。<br />
--uid=UID : 予定の識別子。空白を含まない半角英数記号のみ。同じUIDの予定があれば置き換える。省略時はSSPが割り当て、OnExecuteScheduleCompleteで返す。<br />
--description=説明 : DESCRIPTION。<br />
--location=場所 : LOCATION。<br />
--url=URL : URL。<br />
--categories=分類 : CATEGORIES。複数ある場合はカンマ区切り（iCalのCATEGORIESの値としてそのまま保存される）。<br />
--status=状態 : STATUS（CONFIRMED / TENTATIVE / CANCELLED）。<br />
--type=種類 : 予定の種類。[OnSchedule5MinutesToGo](../../shiori-event/calendar/OnSchedule5MinutesToGo.md)等のReference0に入る。<br />
--rrule=規則 : 繰り返し規則（RRULEの値部分。例 FREQ=WEEKLY;BYDAY=MO）。<br />
--exdate=日付 : 繰り返しから除外する日（yyyymmdd）。複数ある場合はカンマ区切り。<br />
--notify=分 : 何分前に通知するか。省略時はSSPの設定に従う。<br />
--script=スクリプト : 予定に添えるさくらスクリプト。通知時・予定を読むときに実行される。<br />
--event=イベントID : Onから始まるIDを指定すると、結果のイベント名がそのIDになる（失敗時はIDの後ろにFailureをつけた名前）。<br />
カンマを含む値（--rrule・--exdate・--categories など）を指定する場合は、引数全体を " " で囲むこと。

### 使用例

```sakurascript
\![execute,schedule-add,--uid=myghost-meeting,--summary=打ち合わせ,--start=20261001T1000,--end=20261001T1100,"--rrule=FREQ=WEEKLY;BYDAY=TH",--notify=10,--event=OnMyScheduleAdded]2026年10月1日から毎週木曜10時の予定を登録し、10分前に通知させる。
```

```sakurascript
\![execute,schedule-add,--summary=記念日,--start=20261224,--rrule=FREQ=YEARLY]毎年12月24日の終日予定を登録する。
```

### 関連項目

- [list/shiori-event/calendar/OnSchedule5MinutesToGo.md](list/shiori-event/calendar/OnSchedule5MinutesToGo.md)
- [list/shiori-event/other-communication/OnExecuteScheduleComplete.md](list/shiori-event/other-communication/OnExecuteScheduleComplete.md)
- [list/shiori-event/other-communication/OnExecuteScheduleFailure.md](list/shiori-event/other-communication/OnExecuteScheduleFailure.md)

- 目次: list/sakura-script/misc/index.md

---

## \![execute,schedule-delete,UID,オプション...]

<!-- source: list/sakura-script/misc/bang-execute-schedule-delete-UID.md -->
**カテゴリ:** 未分類コマンド

**分類:** さくらスクリプト

**対応:** SSP 2.8.91

### 書式

`\![execute,schedule-delete,UID,オプション...]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `execute`
- `schedule-delete`
- `UID`
- `オプション...`

各要素の意味は「説明」を参照してください。

### 説明

ゴースト用の予定表から、指定したUIDの予定を削除する。ユーザーの予定・スケジュールセンサの予定は削除できない。<br />
結果は[OnExecuteScheduleComplete](../../shiori-event/other-communication/OnExecuteScheduleComplete.md)、失敗時（該当する予定が無い場合を含む）は[OnExecuteScheduleFailure](../../shiori-event/other-communication/OnExecuteScheduleFailure.md)で通知される。SSTPなど外部から送られたスクリプトでは実行できない。<br />
オプションは --event=イベントID のみ。[schedule-add](bang-execute-schedule-add.md)と同じ。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event/other-communication/OnExecuteScheduleComplete.md](list/shiori-event/other-communication/OnExecuteScheduleComplete.md)
- [list/shiori-event/other-communication/OnExecuteScheduleFailure.md](list/shiori-event/other-communication/OnExecuteScheduleFailure.md)
- [list/sakura-script/misc/bang-execute-schedule-add.md](list/sakura-script/misc/bang-execute-schedule-add.md)

- 目次: list/sakura-script/misc/index.md

---

## \![execute,schedule-get,オプション,オプション,オプション...]

<!-- source: list/sakura-script/misc/bang-execute-schedule-get.md -->
**カテゴリ:** 未分類コマンド

**分類:** さくらスクリプト

**対応:** SSP 2.8.91

### 書式

`\![execute,schedule-get,オプション,オプション,オプション...]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `execute`
- `schedule-get`
- `オプション`
- `オプション`
- `オプション...`

各要素の意味は「説明」を参照してください。

### 説明

ゴースト用の予定表に登録されている予定を読み出し、[OnExecuteScheduleGetComplete](../../shiori-event/other-communication/OnExecuteScheduleGetComplete.md)で通知する。Referenceの形式は[OnExecuteICalComplete](../../shiori-event/other-communication/OnExecuteICalComplete.md)と同じ。<br />
対象はゴースト用の予定表だけで、ユーザーの予定・スケジュールセンサの予定は含まれない。<br />
どの予定をいくつ返すかは[iCal絞り込みオプション](bang-execute-ical-post-URL.note.md)（--from・--to・--expand・--limit）で指定する。ほかに --event=イベントID が使える。

### 使用例

```sakurascript
\![execute,schedule-get,--expand=7,--event=OnMySchedule]今日から7日ぶんのゴースト用の予定を「発生」単位で展開し、OnMyScheduleで受け取る。
```

### 関連項目

- [list/shiori-event/other-communication/OnExecuteScheduleGetComplete.md](list/shiori-event/other-communication/OnExecuteScheduleGetComplete.md)
- [list/shiori-event/other-communication/OnExecuteICalComplete.md](list/shiori-event/other-communication/OnExecuteICalComplete.md)
- [list/sakura-script/misc/bang-execute-ical-post-URL.note.md](list/sakura-script/misc/bang-execute-ical-post-URL.note.md)

- 目次: list/sakura-script/misc/index.md

---

## \![execute,websocket,URL,オプション,オプション,オプション...]

<!-- source: list/sakura-script/misc/bang-execute-websocket-URL.md -->
**カテゴリ:** 未分類コマンド

**分類:** さくらスクリプト

**対応:** SSP 2.8.05

### 書式

`\![execute,websocket,URL,オプション,オプション,オプション...]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `execute`
- `websocket`
- `URL`
- `オプション`
- `オプション`
- `オプション...`

各要素の意味は「説明」を参照してください。

### 説明

[※オプション](bang-execute-http-options-URL.note.md)付きでWebSocket接続を確立する。接続・受信・切断の各タイミングでSHIORIイベントが発行される。パラメータ群の指定はrss-getと同じ。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/sakura-script/misc/bang-execute-http-options-URL.note.md](list/sakura-script/misc/bang-execute-http-options-URL.note.md)

- 目次: list/sakura-script/misc/index.md

---

## \![send,websocket,URL,data1,data2,...]

<!-- source: list/sakura-script/misc/bang-send-websocket-URL-data1-data2.md -->
**カテゴリ:** 未分類コマンド

**分類:** さくらスクリプト

**対応:** SSP 2.8.05

### 書式

`\![send,websocket,URL,data1,data2,...]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `send`
- `websocket`
- `URL`
- `data1`
- `data2`
- `...`

各要素の意味は「説明」を参照してください。

### 説明

接続済みのWebSocketセッションに対して、テキストフレームとして送信する。URLで対象のセッションを特定する。dataを2つ以上指定すると、それらをCRLFで結合したテキストが送られる。セッションが存在しない場合（接続前・切断後）はタグは無視される。

- URL……接続時に使ったURLと同じ文字列。
- data1,data2,……送信するUTF-8テキスト。2つ以上指定するとCRLFで結合される。

### 使用例

```sakurascript
\![send,websocket,ws://example.com/chat,Hello!,World]ws://example.com/chat に "Hello!\r\nWorld" をテキストフレームとして送信する。
```

### 関連項目

- 目次: list/sakura-script/misc/index.md

---

## \![send,websocket-binary,URL,base64data]

<!-- source: list/sakura-script/misc/bang-send-websocket-binary-URL-base64data.md -->
**カテゴリ:** 未分類コマンド

**分類:** さくらスクリプト

**対応:** SSP 2.8.05

### 書式

`\![send,websocket-binary,URL,base64data]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `send`
- `websocket-binary`
- `URL`
- `base64data`

各要素の意味は「説明」を参照してください。

### 説明

接続済みのWebSocketセッションに対して、バイナリフレームとして送信する。URLで対象のセッションを特定する。セッションが存在しない場合はタグは無視される。

- URL……接続時に使ったURLと同じ文字列。
- base64data……Base64エンコードされたバイナリデータ。

### 使用例

```sakurascript
\![send,websocket-binary,ws://example.com/stream,SGVsbG8=]ws://example.com/stream に Base64デコードしたバイナリデータをバイナリフレームとして送信する。
```

### 関連項目

- 目次: list/sakura-script/misc/index.md

---

## \![close,websocket,URL]

<!-- source: list/sakura-script/misc/bang-close-websocket-URL.md -->
**カテゴリ:** 未分類コマンド

**分類:** さくらスクリプト

**対応:** SSP 2.8.05

### 書式

`\![close,websocket,URL]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `close`
- `websocket`
- `URL`

各要素の意味は「説明」を参照してください。

### 説明

RFC 6455に従いCloseフレームを送信して正常に切断する。サーバー側のCloseフレーム応答を待ってから接続を閉じる。切断後に[OnExecuteWebSocketClose](../../shiori-event/other-communication/OnExecuteWebSocketClose.md) (Reference2="1000") が発生する。

- URL……接続時に使ったURLと同じ文字列。
- status_code……省略時は1000（正常終了）。1001=going away、1008=policy violation等 (RFC 6455 §7.4.1)。

### 使用例

```sakurascript
\![close,websocket,ws://example.com/chat]ws://example.com/chat を正常に切断する。
```

```sakurascript
\![close,websocket,ws://example.com/chat,1001]ステータスコード1001 (going away) で切断する。
```

### 関連項目

- [list/shiori-event/other-communication/OnExecuteWebSocketClose.md](list/shiori-event/other-communication/OnExecuteWebSocketClose.md)

- 目次: list/sakura-script/misc/index.md

---

## \![cancel,websocket,URL]

<!-- source: list/sakura-script/misc/bang-cancel-websocket-URL.md -->
**カテゴリ:** 未分類コマンド

**分類:** さくらスクリプト

**対応:** SSP 2.8.05

### 書式

`\![cancel,websocket,URL]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `cancel`
- `websocket`
- `URL`

各要素の意味は「説明」を参照してください。

### 説明

Closeフレームを送らずに接続を強制中断する。自動再接続のバックオフ待機中でも即座に中断する。切断後に[OnExecuteWebSocketClose](../../shiori-event/other-communication/OnExecuteWebSocketClose.md) (Reference2="userbreak") が発生する。正常に会話を終わらせる場合は`\![close,websocket,...]`を使用すること。

- URL……接続時に使ったURLと同じ文字列。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event/other-communication/OnExecuteWebSocketClose.md](list/shiori-event/other-communication/OnExecuteWebSocketClose.md)

- 目次: list/sakura-script/misc/index.md

---

## \![cancel,http,URL]

<!-- source: list/sakura-script/misc/bang-cancel-http-URL.md -->
**カテゴリ:** 未分類コマンド

**分類:** さくらスクリプト

**対応:** SSP 2.8.04

### 書式

`\![cancel,http,URL]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `cancel`
- `http`
- `URL`

各要素の意味は「説明」を参照してください。

### 説明

進行中のHTTPリクエストをキャンセルする。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/sakura-script/misc/index.md

---

## \![cancel,ical,URL]

<!-- source: list/sakura-script/misc/bang-cancel-ical-URL.md -->
**カテゴリ:** 未分類コマンド

**分類:** さくらスクリプト

**対応:** SSP 2.8.90

### 書式

`\![cancel,ical,URL]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `cancel`
- `ical`
- `URL`

各要素の意味は「説明」を参照してください。

### 説明

進行中の[ical-get/ical-post](bang-execute-ical-get-URL.md)リクエストをキャンセルする。

- URL……取得開始時に使ったURLと同じ文字列。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/sakura-script/misc/bang-execute-ical-get-URL.md](list/sakura-script/misc/bang-execute-ical-get-URL.md)

- 目次: list/sakura-script/misc/index.md

---

## \![execute,extractarchive,ファイル名,ディレクトリ名,オプション...]

<!-- source: list/sakura-script/misc/bang-execute-extractarchive.md -->
**カテゴリ:** 未分類コマンド

**分類:** さくらスクリプト

**対応:** SSP オプション指定は2.7.23以降

### 書式

`\![execute,extractarchive,ファイル名,ディレクトリ名,オプション...]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `execute`
- `extractarchive`
- `ファイル名`
- `ディレクトリ名`
- `オプション...`

各要素の意味は「説明」を参照してください。

### 説明

ZIPファイルの解凍をする。指定はフルパスで行うことを推奨する。相対パス指定の場合はghost/master/以下の相対パスと解釈される。<br />
オプションは以下の通り。

- --event=イベント識別子……イベント識別子を指定すると、Sakura Scriptの続きを実行しながら解凍を続け、終わり次第イベントが起きる。識別子がOnではじまる場合はその識別子のイベントが発生し、それ以外の場合はOnExtractArchiveCompleteまたはOnExtractArchiveFailureが発生する。省略時は処理が完了するまでスクリプトの実行は停止する。
- --password=パスワード……指定したパスワードを使用してパスワード問い合わせなしで展開する。

動作後のイベントに関する仕様は[OnExtractArchiveComplete](../../shiori-event/other/OnExtractArchiveComplete.md)・[OnExtractArchiveFailure](../../shiori-event/other/OnExtractArchiveFailure.md)を参照。<br />
セキュリティ上の観点から、解凍先は、SSP管理下のフォルダ(ghostフォルダ、balloonフォルダなど「フォルダ」設定で指定した場所)以下への展開に制限される。<br />
また、この制限は適宜強化される可能性があるため、ゴースト自身のデータが置かれているフォルダ以下に限定するのが無難。

### 使用例

```sakurascript
\![execute,extractarchive,C:/SSP/ghost/test.zip,C:/SSP/ghost/emily4]Cドライブ直下にSSPがインストールされている場合、test.zipをemily4フォルダに解凍する。処理が完了するまでスクリプトの実行は停止する。
```

```sakurascript
\![execute,extractarchive,C:/SSP/ghost/test.zip,C:/SSP/ghost/emily4,--event=OnExtractComplete]非同期で解凍を実行し、完了時にOnExtractCompleteイベントが発生する。
```

### 関連項目

- [list/shiori-event/other/OnExtractArchiveComplete.md](list/shiori-event/other/OnExtractArchiveComplete.md)
- [list/shiori-event/other/OnExtractArchiveFailure.md](list/shiori-event/other/OnExtractArchiveFailure.md)

- 目次: list/sakura-script/misc/index.md

---

## \![execute,compressarchive,ファイル名,ディレクトリ名,オプション...]

<!-- source: list/sakura-script/misc/bang-execute-compressarchive.md -->
**カテゴリ:** 未分類コマンド

**分類:** さくらスクリプト

**対応:** SSP オプション指定は2.7.23以降

### 書式

`\![execute,compressarchive,ファイル名,ディレクトリ名,オプション...]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `execute`
- `compressarchive`
- `ファイル名`
- `ディレクトリ名`
- `オプション...`

各要素の意味は「説明」を参照してください。

### 説明

ZIPファイルの圧縮をする。指定はフルパスで行うことを推奨する。相対パス指定の場合はghost/master/以下の相対パスと解釈される。<br />
オプションは以下の通り。

- --event=イベント識別子……イベント識別子を指定すると、Sakura Scriptの続きを実行しながら圧縮を続け、終わり次第イベントが起きる。識別子がOnではじまる場合はその識別子のイベントが発生し、それ以外の場合はOnCompressArchiveCompleteまたはOnCompressArchiveFailureが発生する。省略時は処理が完了するまでスクリプトの実行は停止する。
- --password=パスワード……指定したパスワードを使用してAES暗号化ZIPを有効にする。

動作後のイベントに関する仕様は[OnCompressArchiveComplete](../../shiori-event/other/OnCompressArchiveComplete.md)・[OnCompressArchiveFailure](../../shiori-event/other/OnCompressArchiveFailure.md)を参照。<br />
ディレクトリ名にはフォルダを指定する。\[SSP 2.9.33\] フォルダでない（ファイルのパスなど）ときは、圧縮せずに失敗する（`--event=`を付けていれば、失敗のイベント（OnCompressArchiveFailure、または識別子に`Failure`を付けたもの）の`Reference1`が`invalid parameter`になる）。<br />
セキュリティ上の観点から、圧縮先は、SSP管理下のフォルダ(ghostフォルダ、balloonフォルダなど「フォルダ」設定で指定した場所)以下への展開に制限される。<br />
また、この制限は適宜強化される可能性があるため、ゴースト自身のデータが置かれているフォルダ以下に限定するのが無難。

### 使用例

```sakurascript
\![execute,compressarchive,C:/SSP/ghost/test.zip,C:/SSP/ghost/emily4]Cドライブ直下にSSPがインストールされている場合、Emily/Phase4.5のフォルダをtest.zipに圧縮してghostフォルダに置く。処理が完了するまでスクリプトの実行は停止する。
```

```sakurascript
\![execute,compressarchive,C:/SSP/ghost/test.zip,C:/SSP/ghost/emily4,--event=OnCompressComplete]非同期で圧縮を実行し、完了時にOnCompressCompleteイベントが発生する。
```

### 関連項目

- [list/shiori-event/other/OnCompressArchiveComplete.md](list/shiori-event/other/OnCompressArchiveComplete.md)
- [list/shiori-event/other/OnCompressArchiveFailure.md](list/shiori-event/other/OnCompressArchiveFailure.md)

- 目次: list/sakura-script/misc/index.md

---

## \![execute,dumpsurface,ディレクトリ,スコープID,サーフェスリスト,prefix,イベントID,ゼロ位置切り出し,アニメーションID]

<!-- source: list/sakura-script/misc/bang-execute-dumpsurface-ID-prefix-ID-ID.md -->
**カテゴリ:** 未分類コマンド

**分類:** さくらスクリプト

**対応:** SSP \[2.5.98\]

### 書式

`\![execute,dumpsurface,ディレクトリ,スコープID,サーフェスリスト,prefix,イベントID,ゼロ位置切り出し,アニメーションID]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `execute`
- `dumpsurface`
- `ディレクトリ`
- `スコープID`
- `サーフェスリスト`
- `prefix`
- `イベントID`
- `ゼロ位置切り出し`
- `アニメーションID`

各要素の意味は「説明」を参照してください。

### 説明

合成済みのサーフェス画像を指定したディレクトリに出力する。<br />
イベントIDを指定しない場合は、処理が完了するまでスクリプトの実行は停止する。<br />
スコープID : `\s`タグに指定するものと同じIDを指定する。この指定で、着せ替え状態などのスコープに依存する処理が変わる。<br />
サーフェスリスト : [surface ID指定](../../../descript/shell-surfaces/surface-brace/caption_surfacebraceid.md)と同じ書式、または以下を指定する。<br />
\_\_system_surface_all\_\_ : シェルとして有効なサーフェスをすべて出力する<br />
\_\_system_surface_defined\_\_ : surfaces.txt内で定義されたサーフェスのみすべて出力する<br />
参考 SakuraScriptの大かっこパラメータ内でカンマを指定したい場合は " " で囲むと良い。<br />
prefix : (省略可) 出力したいファイルの頭につける文字列。省略した場合はsurface。<br />
イベントID : (省略可) これを指定するとSakuraScriptの続きを実行しながら出力を続け、終わり次第指定したイベントを発生させる。Reference0には出力に成功したファイル数が入る。<br />
ゼロ位置切り出し : 1を指定すると、アニメーション定義に関わらず必ず0,0からダンプし、負の座標部分を無視する。<br />
アニメーションID : (省略可) 指定すると、各サーフェスの通常の画像(prefix+サーフェス番号.png)に続けて、そのアニメーションを`\i[ID]`と同様に再生し、パターンが進むたびの画像を prefix+サーフェス番号\_0000.png から0始まり4桁の連番で出力する。指定できるIDは1つだけ。詳細は起動オプション --dump-animation と同じ。イベントのReference0には連番の画像も含めたファイル数が入る。\[2.9.05\]<br />
セキュリティ上の観点から、出力先は、SSP管理下のフォルダ(ghostフォルダ、balloonフォルダなど「フォルダ」設定で指定した場所)以下への展開に制限される。<br />
また、この制限は適宜強化される可能性があるため、ゴースト自身のデータが置かれているフォルダ以下に限定するのが無難。<br />
出力先が制限範囲外の場合は何も出力せず、エラーログに記録される。

\[2.9.08\] 以下の形式でも指定できる。--で始まる引数は順不同で、上記の各引数による指定と混在してもよい（--で始まらない引数は、現れた順にディレクトリ・スコープID・サーフェスリスト・prefix・イベントID・ゼロ位置切り出し・アニメーションIDとみなす）。<br />
ディレクトリ以外は省略でき、スコープIDの省略時は0になる。

- **--dir=ディレクトリ**: 出力先のディレクトリ。
- **--scope=スコープID**: スコープID。
- **--surface=サーフェスリスト**: サーフェスリスト。カンマを含む場合は"--surface=0,10"のように引数全体をダブルクォートで囲むこと。
- **--prefix=prefix**: 出力ファイル名の頭につける文字列。
- **--event=イベントID**: イベントID。--async=でも同じ。
- **--fromzero=真偽値**: ゼロ位置切り出し。
- **--animation=アニメーションID**: アニメーションID。

### 使用例

```sakurascript
\0のサーフェス0～9をdumpフォルダに出力する。\![execute,dumpsurface,--dir=dump,--scope=0,"--surface=0-9"]
```

### 関連項目

- [descript/shell-surfaces/surface-brace/caption_surfacebraceid.md](descript/shell-surfaces/surface-brace/caption_surfacebraceid.md)

- 目次: list/sakura-script/misc/index.md

---

## \![execute,dumpballoon,ディレクトリ,スコープID,prefix,イベントID]

<!-- source: list/sakura-script/misc/bang-execute-dumpballoon-ID-prefix-ID.md -->
**カテゴリ:** 未分類コマンド

**分類:** さくらスクリプト

**対応:** SSP 2.9.02

### 書式

`\![execute,dumpballoon,ディレクトリ,スコープID,prefix,イベントID]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `execute`
- `dumpballoon`
- `ディレクトリ`
- `スコープID`
- `prefix`
- `イベントID`

各要素の意味は「説明」を参照してください。

### 説明

指定したスコープのバルーンの、現在の描画内容を画像として指定したディレクトリに出力する。<br />
サーフェスと異なり状態を指定して描き直すことはできず、その時点でバルーンに描かれている内容がそのまま出力される。拡大縮小や半透明(フェード含む)は適用前の等倍の画像になる。<br />
バルーンが非表示でも、描画内容が残っていれば出力される。<br />
出力ファイル名は prefix+スコープID+.png となる(例 : balloon0.png)。<br />
スコープID : `\s`タグに指定するものと同じIDを指定する。<br />
prefix : (省略可) 出力したいファイルの頭につける文字列。省略した場合はballoon。<br />
イベントID : (省略可) 出力が終わり次第指定したイベントを発生させる。Reference0には出力に成功したファイル数(0または1)が入る。<br />
出力先の制限は`\![execute,dumpsurface]`と同じ。制限範囲外の場合は何も出力せず、エラーログに記録される。

\[2.9.08\] 以下の形式でも指定できる。--で始まる引数は順不同で、上記の各引数による指定と混在してもよい（--で始まらない引数は、現れた順にディレクトリ・スコープID・prefix・イベントIDとみなす）。<br />
ディレクトリ以外は省略でき、スコープIDの省略時は0になる。

- **--dir=ディレクトリ**: 出力先のディレクトリ。
- **--scope=スコープID**: スコープID。
- **--prefix=prefix**: 出力ファイル名の頭につける文字列。
- **--event=イベントID**: イベントID。--async=でも同じ。
- **--hide=項目**: 指定した項目を描かずに描き直したものを出力する。表示中のバルーンには影響しない。複数指定する場合は"--hide=balloonmarker,balloonnum"のようにカンマで区切り、引数全体をダブルクォートで囲むこと。<br />
  balloonmarker : SSTPマーカー（`\![set,balloonmarker]`の表示や、SSTPで受信したスクリプトの送信元表示）<br />
  balloonnum : `\![set,balloonnum]`の表示<br />
  この指定がある場合は、その時点の描画内容ではなく、その時点の状態から描き直した内容が出力される（`\![lock,balloonrepaint]`中でも描き直す）。

### 使用例

```sakurascript
SSTPマーカーとballoonnumを除いて、\0のバルーンをdumpフォルダに出力する。\![execute,dumpballoon,--dir=dump,--scope=0,"--hide=balloonmarker,balloonnum"]
```

### 関連項目

- 目次: list/sakura-script/misc/index.md

---

## \![execute,install,path,ファイル名]

<!-- source: list/sakura-script/misc/bang-execute-install-path.md -->
**カテゴリ:** 未分類コマンド

**分類:** さくらスクリプト

**対応:** SSP

### 書式

`\![execute,install,path,ファイル名]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `execute`
- `install`
- `path`
- `ファイル名`

各要素の意味は「説明」を参照してください。

### 説明

指定したnarファイルをインストールする。指定はフルパスで行うこと(相対パス指定不可)。

### 使用例

```sakurascript
\![execute,install,path,C:/SSP/emily4.nar]C:/SSPにあるemily4.narをインストールする。
```

### 関連項目

- 目次: list/sakura-script/misc/index.md

---

## \![execute,install,url,URL,種別]

<!-- source: list/sakura-script/misc/bang-execute-install-url-URL.md -->
**カテゴリ:** 未分類コマンド

**分類:** さくらスクリプト

**対応:** SSP

### 書式

`\![execute,install,url,URL,種別]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `execute`
- `install`
- `url`
- `URL`
- `種別`

各要素の意味は「説明」を参照してください。

### 説明

指定したURLのファイルをダウンロードし、種別に応じたインストール／登録処理を行う。<br />
ファイルのダウンロードを一時ファイル用フォルダ内に自動的に行い、適宜インストール処理を行う。<br />
このタグで実行されたダウンロード処理については、OnURLQueryは発生しない。

種別は省略可能。省略した場合はContent-Typeとファイルの中身から自動判別される。

- nar……narファイルとしてインストールする
- feed……[ヘッドラインセンサ](../../../descript/install/install-txt/type.md)(RSSFeed)として登録する
- homeurl……そのURLをhomeurlとみなしてネットワーク更新を実行する
- ical……iCal(.ics)を購読する[スケジュールセンサ](../../../descript/install/install-txt/type.md)として登録する。カレンダー用フォルダ内にdescript.txtが自動生成され、以後カレンダーの表示や[OnScheduleTodayNotify](../../shiori-event/calendar/OnScheduleTodayNotify.md)の対象になる
- ssf……SSFファイルとして取得し、トークを再生する

### 使用例

```sakurascript
\![execute,install,url,http://ssp.shillest.net/ghost/emily4.nar,nar]Emily/Phase4.5のnarをダウンロードしてきてインストールする。
```

### 関連項目

- [descript/install/install-txt/type.md](descript/install/install-txt/type.md)
- [list/shiori-event/calendar/OnScheduleTodayNotify.md](list/shiori-event/calendar/OnScheduleTodayNotify.md)

- 目次: list/sakura-script/misc/index.md

---

## \![execute,dropdefault,file,ファイルパス,ファイルパス...] \![execute,dropdefault,url,URL,種別]

<!-- source: list/sakura-script/misc/bang-execute-dropdefault-file-.-bang-execute-dropdefault-url-URL.md -->
**カテゴリ:** 未分類コマンド

**分類:** さくらスクリプト

**対応:** SSP 2.9.10

### 書式

`\![execute,dropdefault,file,ファイルパス,ファイルパス...] \![execute,dropdefault,url,URL,種別]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `execute`
- `dropdefault`
- `file`
- `ファイルパス`
- `ファイルパス...`

各要素の意味は「説明」を参照してください。

### 説明

ドラッグ＆ドロップのイベントにゴーストが応答したことで行われなかった、本体の既定の処理を行う。<br />
ドロップを受けて何か喋ったうえで、続きは本体に任せたい場合に使う。イベントに応答したスクリプトの中だけでなく、選択肢を選んだ後など、後から実行してもよい。

- file……[OnFileDrop2](../../shiori-event/file-drop/OnFileDrop2.md)(OnFileDropEx・OnFileDropなどを含む)に応答しなかった場合と同じ処理を行う。画像は画像ビューアー、音声・動画はメディアプレーヤー、書庫はアーカイブビューアーで開く。いずれでも開けないファイルには何もしない(関連付けられたアプリケーションでは開かない)。<br />
  ファイルパスには、OnFileDrop2のReference0(byte値1区切り)をそのまま渡してもよいし、カンマで区切って複数並べてもよい。パスにカンマが含まれる場合は " " で囲むこと。相対パスはゴーストのフォルダ(ghost/master)基準。<br />
  ディレクトリには、ゴーストが応答しなかった場合の処理が元々無いため、先頭がディレクトリの場合は何もしない。<br />
  narやSSFのインストール、壁紙の変更([OnWallpaperChange](../../shiori-event/file-drop/OnWallpaperChange.md))はOnFileDrop2より前に処理されるため、このタグでは行わない。
- url……[OnURLQuery](../../shiori-event/url-drop/OnURLQuery.md)に応答しなかった場合と同じ処理を行う。種別にはOnURLQueryのReference3をそのまま渡す。<br />
  種別がunknownの場合は何もしない。種別を省略した場合はContent-Typeとファイルの中身から判別し直す(判別のための通信がもう一度発生する)。<br />
  [`\![execute,install,url]`](bang-execute-install-url-URL.md)と同じ処理だが、その後に発生するOnURLDroppingなどのイベントのスコープ番号は、このタグを実行したスコープになる。

このタグで開いた画像ビューアーなどについても、[OnPictureViewerOpen](../../shiori-event/file-drop/OnPictureViewerOpen.md)・[OnMediaPlayerOpen](../../shiori-event/file-drop/OnMediaPlayerOpen.md)・[OnArchiveViewerOpen](../../shiori-event/file-drop/OnArchiveViewerOpen.md)は発生する。Reference1(スコープ番号)は、このタグを実行したスコープになる。

### 使用例

```sakurascript
\0画像を見せてくれるの？\![execute,dropdefault,file,"C:/Users/user/Pictures/photo.png"]OnFileDrop2に応答して喋ったうえで、ドロップされた画像を画像ビューアーで開く。実際にはOnFileDrop2のReference0をそのまま渡す。
```

```sakurascript
\0ダウンロードするね。\![execute,dropdefault,url,http://ssp.shillest.net/ghost/emily4.nar,nar]OnURLQueryに応答して喋ったうえで、本来の処理(この場合はnarのダウンロードとインストール)を続ける。実際にはOnURLQueryのReference0とReference3をそのまま渡す。
```

### 関連項目

- [list/shiori-event/file-drop/OnFileDrop2.md](list/shiori-event/file-drop/OnFileDrop2.md)
- [list/shiori-event/file-drop/OnWallpaperChange.md](list/shiori-event/file-drop/OnWallpaperChange.md)
- [list/shiori-event/url-drop/OnURLQuery.md](list/shiori-event/url-drop/OnURLQuery.md)
- [list/sakura-script/misc/bang-execute-install-url-URL.md](list/sakura-script/misc/bang-execute-install-url-URL.md)
- [list/shiori-event/file-drop/OnPictureViewerOpen.md](list/shiori-event/file-drop/OnPictureViewerOpen.md)
- [list/shiori-event/file-drop/OnMediaPlayerOpen.md](list/shiori-event/file-drop/OnMediaPlayerOpen.md)
- [list/shiori-event/file-drop/OnArchiveViewerOpen.md](list/shiori-event/file-drop/OnArchiveViewerOpen.md)

- 目次: list/sakura-script/misc/index.md

---

## \![execute,ping,パラメータ1,パラメータ2,...]

<!-- source: list/sakura-script/misc/bang-execute-ping-1-2.md -->
**カテゴリ:** 未分類コマンド

**分類:** さくらスクリプト

**対応:** SSP

### 書式

`\![execute,ping,パラメータ1,パラメータ2,...]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `execute`
- `ping`
- `パラメータ1`
- `パラメータ2`
- `...`

各要素の意味は「説明」を参照してください。

### 説明

指定したホストにpingを打つ。IPv6対応。<br />
パラメータは以下の通り。

- --host=ホスト名またはIP
- --ttl=TTL……(パケット生存期間(何回ルーティングできるか) 標準255
- --count=送信回数……標準3
- --size=送信サイズ……(--data有効の時は--size無効) 標準32
- --timeout=タイムアウト(ms)……標準5000
- --df=(true|false)……パケット分割不能true 分割可false 標準false
- --data=文字列……ICMP Echoのデータフィールドに埋め込む文字列(UTF-8に変換される)
- --event=イベントまたは識別子……Onではじまる文字列を指定すると(後述のイベントの替わりに)そのイベントが起きる

動作中・動作後のイベントに関する仕様は[OnPingProgress](../../shiori-event/other-communication/OnPingProgress.md)・[OnPingComplete](../../shiori-event/other-communication/OnPingComplete.md)を参照。

### 使用例

```sakurascript
\![execute,ping,--host=ssp.shillest.net,--event=pingテスト]ばぐとら研究所にデフォルト設定でpingを打つ。
```

### 関連項目

- [list/shiori-event/other-communication/OnPingProgress.md](list/shiori-event/other-communication/OnPingProgress.md)
- [list/shiori-event/other-communication/OnPingComplete.md](list/shiori-event/other-communication/OnPingComplete.md)

- 目次: list/sakura-script/misc/index.md

---

## \![execute,nslookup,パラメータ1,パラメータ2,...]

<!-- source: list/sakura-script/misc/bang-execute-nslookup-1-2.md -->
**カテゴリ:** 未分類コマンド

**分類:** さくらスクリプト

**対応:** SSP

### 書式

`\![execute,nslookup,パラメータ1,パラメータ2,...]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `execute`
- `nslookup`
- `パラメータ1`
- `パラメータ2`
- `...`

各要素の意味は「説明」を参照してください。

### 説明

ホスト名を指定するとIP、IPを指定するとホスト名を調べる。IPv6対応。<br />
パラメータは以下の通り。

- --host=ホスト名またはIP
- --event=イベントまたは識別子……Onではじまる文字列を指定すると(後述のイベントの替わりに)そのイベントが起きる
- --type=レコードの型 \[2.9.48\]……DNSに問い合わせて、指定した型のレコードを調べる。指定できるのは`A`・`AAAA`・`NS`・`CNAME`・`SOA`・`PTR`・`MX`・`TXT`・`SRV`・`SVCB`・`HTTPS`・`CAA`で、大文字小文字は区別しない。番号(`65`や`TYPE65`)でもよい。それ以外の型(`TLSA`や`DNSKEY`など)は失敗する。省略したときは、IPを指定すれば`PTR`(逆引き)、ホスト名を指定すれば`A`になる。
- --server=DNSサーバー \[2.9.48\]……問い合わせるDNSサーバー。IPv4のアドレスかホスト名で、IPv6のサーバーは指定できない。省略するとWindowsに設定されたサーバーに問い合わせる。
- --tcp \[2.9.48\]……TCPだけで問い合わせる。値はない。
- --norecurse \[2.9.48\]……再帰的な問い合わせを求めない。値はない。結果はサーバーによって変わる。

--type・--server・--tcp・--norecurseのどれかを指定したときだけ、DNSに直接問い合わせる。どれも指定しなければ、これまでどおりWindowsの名前解決(hostsファイルなども使う)で、IPかホスト名を1つだけ調べる。<br />
DNSに直接問い合わせたときは、見つかったレコードがすべて通知される。書き方はdigコマンドに近いが、名前の末尾のドットは付かない(例: MXは`10 mx.example.com`、CAAは`0 issue "example.net"`、HTTPSは`1 . alpn="h3,h2"`)。応答しないサーバーに問い合わせると、失敗の通知まで10秒ほどかかる。

動作中・動作後のイベントに関する仕様は[OnNSLookupComplete](../../shiori-event/other-communication/OnNSLookupComplete.md)・[OnNSLookupFailure](../../shiori-event/other-communication/OnNSLookupFailure.md)を参照。

### 使用例

```sakurascript
\![execute,nslookup,--host=ssp.shillest.net,--event=nslookupテスト]ばぐとら研究所のホスト名指定でIPを調べる。調べた内容は成功時に通知されるOnNSLookupCompleteのReference3に入っている。
```

```sakurascript
\![execute,nslookup,--host=gmail.com,--type=MX]gmail.comのMXレコードを調べる。Reference3に最初の1つ、Reference4以降にすべてのレコードが入る。
```

### 関連項目

- [list/shiori-event/other-communication/OnNSLookupComplete.md](list/shiori-event/other-communication/OnNSLookupComplete.md)
- [list/shiori-event/other-communication/OnNSLookupFailure.md](list/shiori-event/other-communication/OnNSLookupFailure.md)

- 目次: list/sakura-script/misc/index.md

---

## \![execute,filewatch,パス,オプション...]

<!-- source: list/sakura-script/misc/bang-execute-filewatch.md -->
**カテゴリ:** 未分類コマンド

**分類:** さくらスクリプト

**対応:** SSP 2.8.91

### 書式

`\![execute,filewatch,パス,オプション...]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `execute`
- `filewatch`
- `パス`
- `オプション...`

各要素の意味は「説明」を参照してください。

### 説明

指定したファイルまたはディレクトリの監視を始め、変化があるたびに[OnExecuteFileWatchChange](../../shiori-event/other-communication/OnExecuteFileWatchChange.md)で通知する。監視を始められなかった場合や、監視中に監視先のディレクトリが無くなった場合は[OnExecuteFileWatchFailure](../../shiori-event/other-communication/OnExecuteFileWatchFailure.md)で通知され、その監視は終わる。SSTPなど外部から送られたスクリプトでは実行できない。<br />
パラメータは以下の通り。

- パス……監視するファイルまたはディレクトリ。相対パス指定の場合はghost/master/以下の相対パスと解釈される。
- --async=イベントまたは識別子……Onではじまる文字列を指定すると(後述のイベントの替わりに)そのイベントが起きる
- --debounce=ミリ秒……変化の通知が止んでからこの時間だけ待ち、その間に次の変化が無ければ通知する。変化が続く間は待ち続けるので、書き込み途中の連続した変化は1回の通知にまとまる。ただし変化が止まなくても、最初の変化から指定時間の3倍が経てば通知する。省略時は500。0を指定すると待たずに通知する。

ファイルを指定した場合は、更新・作成・削除を通知する。まだ存在しないファイルも指定でき、作成されると通知される。ただし、そのファイルを置くディレクトリは存在している必要がある。<br />
ディレクトリを指定した場合は、直下でファイルやディレクトリの作成・削除・名前変更・更新があったことだけを通知する。どのファイルが変わったかは通知されず、サブディレクトリの中の変化も通知されない。ディレクトリとして監視するには、実行時にそのディレクトリが存在している必要がある（存在しないパスはファイルとして監視される）。<br />
同じパスをもう一度指定すると、以前の指定は置き換えられる。監視はゴーストの終了時にすべて解除される。

### 使用例

```sakurascript
\![execute,filewatch,config.json,--async=OnConfigChanged]ghost/master/config.jsonが変化するたびに、OnConfigChangedイベントが起きる。
```

### 関連項目

- [list/shiori-event/other-communication/OnExecuteFileWatchChange.md](list/shiori-event/other-communication/OnExecuteFileWatchChange.md)
- [list/shiori-event/other-communication/OnExecuteFileWatchFailure.md](list/shiori-event/other-communication/OnExecuteFileWatchFailure.md)

- 目次: list/sakura-script/misc/index.md

---

## \![cancel,filewatch,パス]

<!-- source: list/sakura-script/misc/bang-cancel-filewatch.md -->
**カテゴリ:** 未分類コマンド

**分類:** さくらスクリプト

**対応:** SSP 2.8.91

### 書式

`\![cancel,filewatch,パス]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `cancel`
- `filewatch`
- `パス`

各要素の意味は「説明」を参照してください。

### 説明

[`\![execute,filewatch]`](bang-execute-filewatch.md)で始めた監視を解除する。パスは監視を始めたときと同じ場所を指すように指定する。該当する監視が無い場合は無視される。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/sakura-script/misc/bang-execute-filewatch.md](list/sakura-script/misc/bang-execute-filewatch.md)

- 目次: list/sakura-script/misc/index.md

---

## \![execute,createnar,出力先ファイル]

<!-- source: list/sakura-script/misc/bang-execute-createnar.md -->
**カテゴリ:** 未分類コマンド

**分類:** さくらスクリプト

**対応:** SSP 2.5.08

### 書式

`\![execute,createnar,出力先ファイル]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `execute`
- `createnar`
- `出力先ファイル`

各要素の意味は「説明」を参照してください。

### 説明

スクリプトを実行したゴースト自身のNARを作る。<br />
出力先ファイル : 省略可。ゴーストのghost/masterフォルダからの相対パス、または絶対パスで指定する。\[2.8.98\]<br />
指定した場合は出力先の確認を行わずそのファイルに作り、既に同名のファイルがある場合は上書きする。出力先がゴーストのフォルダ内の場合、そのファイル自身はNARに含まれない。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/sakura-script/misc/index.md

---

## \![execute,createupdatedata,出力先ファイル]

<!-- source: list/sakura-script/misc/bang-execute-createupdatedata.md -->
**カテゴリ:** 未分類コマンド

**分類:** さくらスクリプト

**対応:** SSP 2.5.08

### 書式

`\![execute,createupdatedata,出力先ファイル]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `execute`
- `createupdatedata`
- `出力先ファイル`

各要素の意味は「説明」を参照してください。

### 説明

スクリプトを実行したゴースト自身の更新定義ファイル(updates2.dau/updates.txt)を作る。<br />
出力先ファイル : 省略可。ゴーストのghost/masterフォルダからの相対パス、または絶対パスで指定する。\[2.8.98\]<br />
指定した場合はそのファイルに1つだけ作り、既に同名のファイルがある場合は上書きする。ファイル名が.dauで終わる場合はupdates2.dauと同じ形式、それ以外の場合はupdates.txtの形式で出力する。<br />
このとき通常の出力先(ゴーストのルートとghost/master)のupdates2.dau/updates.txtは作成・削除とも行わない。出力先がゴーストのフォルダ内の場合、そのファイル自身は更新定義に含まれない。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/sakura-script/misc/index.md

---

## \![execute,emptyrecyclebin]

<!-- source: list/sakura-script/misc/bang-execute-emptyrecyclebin.md -->
**カテゴリ:** 未分類コマンド

**分類:** さくらスクリプト

**対応:** SSP 2.6.04

### 書式

`\![execute,emptyrecyclebin]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `execute`
- `emptyrecyclebin`

各要素の意味は「説明」を参照してください。

### 説明

ゴミ箱を空にする。実行後すぐには空にならず、削除処理が完了した時点で[OnRecycleBinEmpty](../../shiori-event/os-state/OnRecycleBinEmpty.md)が通知される。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event/os-state/OnRecycleBinEmpty.md](list/shiori-event/os-state/OnRecycleBinEmpty.md)

- 目次: list/sakura-script/misc/index.md

---

## \![enter,passivemode]

<!-- source: list/sakura-script/misc/bang-enter-passivemode.md -->
**カテゴリ:** 未分類コマンド

**分類:** さくらスクリプト

**対応:** Materia / SSP / CROW / Ninix

### 書式

`\![enter,passivemode]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `enter`
- `passivemode`

各要素の意味は「説明」を参照してください。

### 説明

[※PassiveMode](bang-leave-passivemode.note.md)を開始する。

ゴースト終了まで有効。

### 使用例

```sakurascript
さくらスクリプトの再生後、パッシブモードになる。\![enter,passivemode]ここから、最小化も終了も出来ない。
```

### 関連項目

- [list/sakura-script/misc/bang-leave-passivemode.note.md](list/sakura-script/misc/bang-leave-passivemode.note.md)

- 目次: list/sakura-script/misc/index.md

---

## \![leave,passivemode]

<!-- source: list/sakura-script/misc/bang-leave-passivemode.md -->
**カテゴリ:** 未分類コマンド

**分類:** さくらスクリプト

**対応:** Materia / SSP / CROW / Ninix

### 書式

`\![leave,passivemode]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `leave`
- `passivemode`

各要素の意味は「説明」を参照してください。

### 説明

上記を解除する。

### 使用例

```sakurascript
\![leave,passivemode]パッシブモード解除。
```

### 関連項目

- 目次: list/sakura-script/misc/index.md

---

## \![enter,inductionmode]

<!-- source: list/sakura-script/misc/bang-enter-inductionmode.md -->
**カテゴリ:** 未分類コマンド

**分類:** さくらスクリプト

**対応:** Materia / SSP

### 書式

`\![enter,inductionmode]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `enter`
- `inductionmode`

各要素の意味は「説明」を参照してください。

### 説明

[※InductionMode](bang-leave-inductionmode.note.md)を開始する。

ゴースト終了まで有効。

### 使用例

```sakurascript
\![enter,inductionmode]インダクションモード開始。
```

### 関連項目

- [list/sakura-script/misc/bang-leave-inductionmode.note.md](list/sakura-script/misc/bang-leave-inductionmode.note.md)

- 目次: list/sakura-script/misc/index.md

---

## \![leave,inductionmode]

<!-- source: list/sakura-script/misc/bang-leave-inductionmode.md -->
**カテゴリ:** 未分類コマンド

**分類:** さくらスクリプト

**対応:** Materia / SSP

### 書式

`\![leave,inductionmode]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `leave`
- `inductionmode`

各要素の意味は「説明」を参照してください。

### 説明

上記を解除する。

### 使用例

```sakurascript
\![leave,inductionmode]インダクションモード解除。
```

### 関連項目

- 目次: list/sakura-script/misc/index.md

---

## \![enter,selectmode,モード(rect),左,上,右,下]\![enter,selectmode,モード(rect),当たり判定名]\![enter,selectmode,モード(rect)]

<!-- source: list/sakura-script/misc/bang-enter-selectmode-rect-bang-enter-selectmode-rect-bang-enter-selectmode-rect.md -->
**カテゴリ:** 未分類コマンド

**分類:** さくらスクリプト

**対応:** SSP

### 書式

`\![enter,selectmode,モード(rect),左,上,右,下]\![enter,selectmode,モード(rect),当たり判定名]\![enter,selectmode,モード(rect)]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `enter`
- `selectmode`
- `モード(rect)`
- `左`
- `上`
- `右`
- `下`

各要素の意味は「説明」を参照してください。

### 説明

選択モードを開始する。実行すると透明部分も表示され、マウスをドラッグすると領域を指定することができる。<br />
実行後、[OnSelectModeBegin](../../shiori-event/select-region-mode/OnSelectModeBegin.md)が実行される。その他OnSelectModeMouseUp、OnSelectModeMouseDown、OnSelectModeCancel、OnSelectModeCompleteも参照。<br />
現在のところ、矩形選択モードを示す "rect" のみを指定可能。また、無指定の場合はrectを指定したのと同じ扱いになる。<br />
モード以降に選択の初期位置を指定可能。座標か、同じ大きさに設定したい当たり判定名を入れる。<br />
このモード中、サーフェスは再描画されない。さくらスクリプト(`\s[ID]`)や着せ替えを行っても描画は変化しないが、反映はされており、`\![leave,selectmode]`時に描画される。

ゴースト終了まで有効。

### 使用例

```sakurascript
\![enter,selectmode,rect,head]セレクトモードを開始する。判定名headの範囲が初期選択されている。
```

### 関連項目

- [list/shiori-event/select-region-mode/OnSelectModeBegin.md](list/shiori-event/select-region-mode/OnSelectModeBegin.md)

- 目次: list/sakura-script/misc/index.md

---

## \![leave,selectmode]

<!-- source: list/sakura-script/misc/bang-leave-selectmode.md -->
**カテゴリ:** 未分類コマンド

**分類:** さくらスクリプト

**対応:** SSP

### 書式

`\![leave,selectmode]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `leave`
- `selectmode`

各要素の意味は「説明」を参照してください。

### 説明

上記を解除する。実行後[OnSelectModeComplete](../../shiori-event/select-region-mode/OnSelectModeComplete.md)が実行される。<br />
当たり判定領域が無効(未選択)などの場合は[OnSelectModeCancel](../../shiori-event/select-region-mode/OnSelectModeCancel.md)になる。

### 使用例

```sakurascript
\![leave,selectmode]セレクトモードを解除する。
```

### 関連項目

- [list/shiori-event/select-region-mode/OnSelectModeComplete.md](list/shiori-event/select-region-mode/OnSelectModeComplete.md)
- [list/shiori-event/select-region-mode/OnSelectModeCancel.md](list/shiori-event/select-region-mode/OnSelectModeCancel.md)

- 目次: list/sakura-script/misc/index.md

---

## \![enter,collisionmode]\![enter,collisionmode,rect]

<!-- source: list/sakura-script/misc/bang-enter-collisionmode-bang-enter-collisionmode-rect.md -->
**カテゴリ:** 未分類コマンド

**分類:** さくらスクリプト

**対応:** SSP / Ninix

### 書式

`\![enter,collisionmode]\![enter,collisionmode,rect]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `enter`
- `collisionmode`

各要素の意味は「説明」を参照してください。

### 説明

開発用パレットの「当たり判定を表示」と同じことをする。3つめにrectと指定すると、当たり判定名を表示せず領域の枠のみ表示する。

ゴースト終了まで有効。

### 使用例

```sakurascript
\![enter,collisionmode]コリジョンモードを開始する。
```

### 関連項目

- 目次: list/sakura-script/misc/index.md

---

## \![leave,collisionmode]

<!-- source: list/sakura-script/misc/bang-leave-collisionmode.md -->
**カテゴリ:** 未分類コマンド

**分類:** さくらスクリプト

**対応:** SSP / Ninix

### 書式

`\![leave,collisionmode]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `leave`
- `collisionmode`

各要素の意味は「説明」を参照してください。

### 説明

上記を解除する。

### 使用例

```sakurascript
\![enter,collisionmode]コリジョンモードを開始する。\![leave,collisionmode]ここで解除する。
```

### 関連項目

- 目次: list/sakura-script/misc/index.md

---

## \![reloadsurface]

<!-- source: list/sakura-script/misc/bang-reloadsurface.md -->
**カテゴリ:** 未分類コマンド

**分類:** さくらスクリプト

**対応:** Materia / SSP

### 書式

`\![reloadsurface]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `reloadsurface`

各要素の意味は「説明」を参照してください。

### 説明

\[旧仕様\]サーフェスをリロードする。SSPでは`\![reload,shell]`と同じ。

### 使用例

```sakurascript
\![reloadsurface]シェルをリロードする。
```

### 関連項目

- 目次: list/sakura-script/misc/index.md

---

## \![reload,descript]

<!-- source: list/sakura-script/misc/bang-reload-descript.md -->
**カテゴリ:** 未分類コマンド

**分類:** さくらスクリプト

**対応:** SSP

### 書式

`\![reload,descript]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `reload`
- `descript`

各要素の意味は「説明」を参照してください。

### 説明

全descript.txtをリロードする。

### 使用例

```sakurascript
\![reload,descript]全descript.txtをリロードする。
```

### 関連項目

- 目次: list/sakura-script/misc/index.md

---

## \![reload,descript,パラメータ]

<!-- source: list/sakura-script/misc/bang-reload-descript-2.md -->
**カテゴリ:** 未分類コマンド

**分類:** さくらスクリプト

**対応:** SSP

### 書式

`\![reload,descript,パラメータ]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `reload`
- `descript`
- `パラメータ`

各要素の意味は「説明」を参照してください。

### 説明

指定したdescript.txtをリロードする。<br />
半角スペース区切りで複数指定可能。<br />
ghost shell balloon headline plugin language calendar.skin calendar.plugin

calendar.skinはカレンダースキン、calendar.pluginはスケジュールセンサ（[install.txtのtype](../../../descript/install/install-txt/type.md)と同じ区分）。<br />
install.txtと同じ「calendar skin」「calendar plugin」表記も受け付けるが、パラメータの区切りが半角スペースなので、ドット表記の方を推奨。

### 使用例

```sakurascript
\![reload,descript,shell balloon]シェルとバルーンのdescript.txtをリロードする。
```

### 関連項目

- [descript/install/install-txt/type.md](descript/install/install-txt/type.md)

- 目次: list/sakura-script/misc/index.md

---

## \![reload,shiori]

<!-- source: list/sakura-script/misc/bang-reload-shiori.md -->
**カテゴリ:** 未分類コマンド

**分類:** さくらスクリプト

**対応:** SSP

### 書式

`\![reload,shiori]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `reload`
- `shiori`

各要素の意味は「説明」を参照してください。

### 説明

shiori.dllをリロードする。

### 使用例

```sakurascript
\![reload,shiori]shioriをリロードする。結果として辞書ファイルを全て読みなおす。起動中に書き換えた辞書ファイルの内容を適用する場合などに用いる。
```

### 関連項目

- 目次: list/sakura-script/misc/index.md

---

## \![reload,makoto]

<!-- source: list/sakura-script/misc/bang-reload-makoto.md -->
**カテゴリ:** 未分類コマンド

**分類:** さくらスクリプト

**対応:** SSP

### 書式

`\![reload,makoto]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `reload`
- `makoto`

各要素の意味は「説明」を参照してください。

### 説明

makoto.dllをリロードする。

### 使用例

```sakurascript
\![reload,makoto]makotoをリロードする。
```

### 関連項目

- 目次: list/sakura-script/misc/index.md

---

## \![reload,shell]

<!-- source: list/sakura-script/misc/bang-reload-shell.md -->
**カテゴリ:** 未分類コマンド

**分類:** さくらスクリプト

**対応:** SSP

### 書式

`\![reload,shell]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `reload`
- `shell`

各要素の意味は「説明」を参照してください。

### 説明

シェルをリロードする。

### 使用例

```sakurascript
\![reload,shell]シェルをリロードする。
```

### 関連項目

- 目次: list/sakura-script/misc/index.md

---

## \![reload,balloon]

<!-- source: list/sakura-script/misc/bang-reload-balloon.md -->
**カテゴリ:** 未分類コマンド

**分類:** さくらスクリプト

**対応:** SSP

### 書式

`\![reload,balloon]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `reload`
- `balloon`

各要素の意味は「説明」を参照してください。

### 説明

バルーンをリロードする。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/sakura-script/misc/index.md

---

## \![reload,ghost]

<!-- source: list/sakura-script/misc/bang-reload-ghost.md -->
**カテゴリ:** 未分類コマンド

**分類:** さくらスクリプト

**対応:** SSP

### 書式

`\![reload,ghost]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `reload`
- `ghost`

各要素の意味は「説明」を参照してください。

### 説明

ゴースト全体をリロードする。

### 使用例

```sakurascript
\![reload,ghost]リロードする。自分自身へのゴースト切り替えと、SHIORIイベントが発生しないことを除けばほぼ同じ。
```

### 関連項目

- 目次: list/sakura-script/misc/index.md

---

## \![reload,aigraph]

<!-- source: list/sakura-script/misc/bang-reload-aigraph.md -->
**カテゴリ:** 未分類コマンド

**分類:** さくらスクリプト

**対応:** SSP 2.6.89

### 書式

`\![reload,aigraph]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `reload`
- `aigraph`

各要素の意味は「説明」を参照してください。

### 説明

AIグラフが表示されていた場合に限り、AIグラフをリロードする。getaistate SHIORIリクエストも再度行われる。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/sakura-script/misc/index.md

---

## \![unload,shiori]

<!-- source: list/sakura-script/misc/bang-unload-shiori.md -->
**カテゴリ:** 未分類コマンド

**分類:** さくらスクリプト

**対応:** SSP 2.5.58

### 書式

`\![unload,shiori]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `unload`
- `shiori`

各要素の意味は「説明」を参照してください。

### 説明

shiori.dllをアンロード（読み込み解除）し、そのままを維持する。<br />
unload後は適切なタイミングでloadを実行すること。unloadしたままでは何も反応できなくなる。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/sakura-script/misc/index.md

---

## \![unload,makoto]

<!-- source: list/sakura-script/misc/bang-unload-makoto.md -->
**カテゴリ:** 未分類コマンド

**分類:** さくらスクリプト

**対応:** SSP 2.5.58

### 書式

`\![unload,makoto]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `unload`
- `makoto`

各要素の意味は「説明」を参照してください。

### 説明

makoto.dllをアンロード（読み込み解除）し、そのままを維持する。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/sakura-script/misc/index.md

---

## \![load,shiori]

<!-- source: list/sakura-script/misc/bang-load-shiori.md -->
**カテゴリ:** 未分類コマンド

**分類:** さくらスクリプト

**対応:** SSP 2.5.58

### 書式

`\![load,shiori]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `load`
- `shiori`

各要素の意味は「説明」を参照してください。

### 説明

unload実行後にshiori.dllを読み込む。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/sakura-script/misc/index.md

---

## \![load,makoto]

<!-- source: list/sakura-script/misc/bang-load-makoto.md -->
**カテゴリ:** 未分類コマンド

**分類:** さくらスクリプト

**対応:** SSP 2.5.58

### 書式

`\![load,makoto]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `load`
- `makoto`

各要素の意味は「説明」を参照してください。

### 説明

unload実行後にmakoto.dllを読み込む。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/sakura-script/misc/index.md

---

## \![set,shioridebugmode,(true/false)]

<!-- source: list/sakura-script/misc/bang-set-shioridebugmode-true-false.md -->
**カテゴリ:** 未分類コマンド

**分類:** さくらスクリプト

**対応:** SSP 2.5.78

### 書式

`\![set,shioridebugmode,(true/false)]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `set`
- `shioridebugmode`
- `(true/false)`

各要素の意味は「説明」を参照してください。

### 説明

開発者用パレットのSHIORIデバッグモードをON/OFFする。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/sakura-script/misc/index.md

---

## \![create,shortcut]

<!-- source: list/sakura-script/misc/bang-create-shortcut.md -->
**カテゴリ:** 未分類コマンド

**分類:** さくらスクリプト

**対応:** SSP 2.5.86

### 書式

`\![create,shortcut]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `create`
- `shortcut`

各要素の意味は「説明」を参照してください。

### 説明

起動中のゴーストの起動用ショートカットをデスクトップに作成する。<br />
`\![create,shortcut,startup]` とすると代わりにスタートアップフォルダに作成する。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/sakura-script/misc/index.md

---

## \![timemachine,set,値]

<!-- source: list/sakura-script/misc/bang-timemachine-set-value.md -->
**カテゴリ:** 未分類コマンド

**分類:** さくらスクリプト

**対応:** SSP 2.9.39

### 書式

`\![timemachine,set,値]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `timemachine`
- `set`
- `値`

各要素の意味は「説明」を参照してください。

### 説明

「現在時刻の仮想的変更」（タイムマシン）の差分を、指定した値にする。ゴーストから見える現在時刻（`system.year` などのプロパティ、[OnSecondChange](../../shiori-event/time/OnSecondChange.md) などの時刻のイベント、カレンダーの予定など）がずれる。日付や時刻に依存するゴーストの試験用。<br />
SSPを `--allow-timemachine-control` 付きで起動したときだけ有効。付けていないときは何もせず、エラーログに警告を記録する（ゴーストのスクリプトから、全体の時計を動かされないため）。認可されていないSSTP（外部からのSSTP）からは実行できない。<br />
差分はその起動中だけのもので、設定には保存されない。いまの差分に足すのではなく、差分をこの値にする（同じ指示を何度実行しても結果は同じ）。

- **値**: 差分の指定。次のいずれか。値が省略されたとき、解釈できないときは、エラーログに警告を記録して何もしない。
  - `+秒` / `-秒`: 差分そのもの（秒数）。符号は必須。例: `+86400`（1日先）、`-3600`（1時間前）
  - `0`: 差分を0にする（実際の時刻のまま）
  - ISO8601形式の日時: その日時になるように、実際の時刻との差を求めて差分にする。ゾーンの指定がなければローカル時刻とみなす。時計は止まらず、その日時から進み続ける。例: `2026-12-31T23:59:50`

差分の大きさは約200年まで。秒未満は切り捨てる。<br />
時刻を跳ばしたとき、跳んだ先の分や時が跳ぶ前と違えば、次の1秒の処理で[OnMinuteChange](../../shiori-event/time/OnMinuteChange.md) や [OnHourTimeSignal](../../shiori-event/time/OnHourTimeSignal.md) などが発生する（過去へ跳んだときも同じ）。<br />
自動更新などの間隔の計測、ログ、通信など、実際の時刻で動くものは影響を受けない。

!!! note "注"
    起動オプション `--time-shift` でも、起動時の差分を指定できる。現在の差分は、プロパティ `system.os.timeshift` で読める。<br />
    ゴーストのスクリプトを介さず同期で設定したいときは、SSTPのEXECUTEの[SetTimeShift](../../../spec/sstp/method_execute.md)を使う(同じ書式の値、同じ起動オプションが要る)。

### 使用例

```sakurascript
\![timemachine,set,2026-12-31T23:59:50]
```

2026年12月31日の23時59分50秒にして、そこから時計を進める。年またぎのイベントを試すときなどに使う。

```sakurascript
\![timemachine,set,+86400]
```

実際の時刻の1日先にする。

### 関連項目

- [list/shiori-event/time/OnSecondChange.md](list/shiori-event/time/OnSecondChange.md)
- [list/shiori-event/time/OnMinuteChange.md](list/shiori-event/time/OnMinuteChange.md)
- [list/shiori-event/time/OnHourTimeSignal.md](list/shiori-event/time/OnHourTimeSignal.md)
- [spec/sstp/method_execute.md](spec/sstp/method_execute.md)

- 目次: list/sakura-script/misc/index.md

---

## \![timemachine,reset]

<!-- source: list/sakura-script/misc/bang-timemachine-reset.md -->
**カテゴリ:** 未分類コマンド

**分類:** さくらスクリプト

**対応:** SSP 2.9.39

### 書式

`\![timemachine,reset]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `timemachine`
- `reset`

各要素の意味は「説明」を参照してください。

### 説明

「現在時刻の仮想的変更」（タイムマシン）の差分を0に戻し、実際の時刻に戻す。[`\![timemachine,set,0]`](bang-timemachine-set-value.md) と同じ。<br />
SSPを `--allow-timemachine-control` 付きで起動したときだけ有効。付けていないときは何もせず、エラーログに警告を記録する。認可されていないSSTP（外部からのSSTP）からは実行できない。

### 使用例

```sakurascript
\![timemachine,reset]
```

### 関連項目

- [list/sakura-script/misc/bang-timemachine-set-value.md](list/sakura-script/misc/bang-timemachine-set-value.md)

- 目次: list/sakura-script/misc/index.md

---

## \_u[0x0000]

<!-- source: list/sakura-script/misc/_u-0x0000.md -->
**カテゴリ:** 未分類コマンド

**分類:** さくらスクリプト

**対応:** Materia / SSP / CROW / Ninix

### 書式

`\_u[0x0000]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `0x0000`

各要素の意味は「説明」を参照してください。

### 説明

UCS-2 コード埋め込み。

### 使用例

```sakurascript
\_u[0x22EE]縦三点リーダを表示。\_u[8942]最初のさくらスクリプトの10進数表記。10進数の場合は0xをつけない。
```

### 関連項目

- 目次: list/sakura-script/misc/index.md

---

## \_m[0x00]

<!-- source: list/sakura-script/misc/_m-0x00.md -->
**カテゴリ:** 未分類コマンド

**分類:** さくらスクリプト

**対応:** Materia / SSP / CROW / Ninix

### 書式

`\_m[0x00]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `0x00`

各要素の意味は「説明」を参照してください。

### 説明

ASCII コード埋め込み。

### 使用例

```sakurascript
\_m[0x41]半角大文字Aを表示。
```

### 関連項目

- 目次: list/sakura-script/misc/index.md

---

## \&[ID]

<!-- source: list/sakura-script/misc/amp-ID.md -->
**カテゴリ:** 未分類コマンド

**分類:** さくらスクリプト

**対応:** Materia / SSP / CROW / Ninix

### 書式

`\&[ID]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `ID`

各要素の意味は「説明」を参照してください。

### 説明

識別子による実体参照。

### 使用例

```sakurascript
\&[amp]半角アンパサンドを表示。実体参照の書式、&ID;のID部分を記入する。
```

### 関連項目

- 目次: list/sakura-script/misc/index.md

---

## \m[umsg,wparam,lparam]

<!-- source: list/sakura-script/misc/m-umsg-wparam-lparam.md -->
**カテゴリ:** 未分類コマンド

**分類:** さくらスクリプト

**対応:** Materia / SSP / Ninix

### 書式

`\m[umsg,wparam,lparam]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `umsg`
- `wparam`
- `lparam`

各要素の意味は「説明」を参照してください。

### 説明

SSTP専用。<br />
Wndヘッダにより予めセットされたウインドウハンドルに対し<br />
postmessage(hwnd,umsg,wparam,lparam) を実行する。

### 使用例

```sakurascript
SSTP経由でこのスクリプトを再生すると、再生したゴーストが終了する。\m[WM_CLOSE,0,0]
```

### 関連項目

- 目次: list/sakura-script/misc/index.md

---

## 環境変数の指定方法

<!-- source: list/sakura-script/environment-variable/notes_environmentvariable.md -->
**分類:** さくらスクリプト

### 書式

`環境変数の指定方法`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

SSPがバルーンへ描画する時、環境変数を置き換える。<br />
「単語-」で始まるものは候補が複数あり、ランダムで選択される。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/sakura-script/environment-variable/index.md

---

## 環境変数の記述例

<!-- source: list/sakura-script/environment-variable/environmentvariable.md -->
**カテゴリ:** 環境変数

**分類:** さくらスクリプト

### 書式

`環境変数の記述例`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

原稿に説明文はありません。

### 使用例

```sakurascript
%username、ちょっと聞いてよ。%msが%mpにある%mhで%meを食べてたら%mtを思いついたんだって。
```

### 関連項目

- 目次: list/sakura-script/environment-variable/index.md

---

## %month

<!-- source: list/sakura-script/environment-variable/pct-month.md -->
**カテゴリ:** 環境変数

**分類:** さくらスクリプト

**対応:** Materia / SSP / CROW / Ninix

### 書式

`%month`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

現在月。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/sakura-script/environment-variable/index.md

---

## %day

<!-- source: list/sakura-script/environment-variable/pct-day.md -->
**カテゴリ:** 環境変数

**分類:** さくらスクリプト

**対応:** Materia / SSP / CROW / Ninix

### 書式

`%day`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

現在日。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/sakura-script/environment-variable/index.md

---

## %hour

<!-- source: list/sakura-script/environment-variable/pct-hour.md -->
**カテゴリ:** 環境変数

**分類:** さくらスクリプト

**対応:** Materia / SSP / CROW / Ninix

### 書式

`%hour`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

現在時。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/sakura-script/environment-variable/index.md

---

## %minute

<!-- source: list/sakura-script/environment-variable/pct-minute.md -->
**カテゴリ:** 環境変数

**分類:** さくらスクリプト

**対応:** Materia / SSP / CROW / Ninix

### 書式

`%minute`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

現在分。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/sakura-script/environment-variable/index.md

---

## %second

<!-- source: list/sakura-script/environment-variable/pct-second.md -->
**カテゴリ:** 環境変数

**分類:** さくらスクリプト

**対応:** Materia / SSP / CROW / Ninix

### 書式

`%second`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

現在秒。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/sakura-script/environment-variable/index.md

---

## %username

<!-- source: list/sakura-script/environment-variable/pct-username.md -->
**カテゴリ:** 環境変数

**分類:** さくらスクリプト

**対応:** Materia / SSP / CROW

### 書式

`%username`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

ユーザー名。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/sakura-script/environment-variable/index.md

---

## %selfname

<!-- source: list/sakura-script/environment-variable/pct-selfname.md -->
**カテゴリ:** 環境変数

**分類:** さくらスクリプト

**対応:** Materia / SSP / CROW / Ninix

### 書式

`%selfname`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

本体側の名前。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/sakura-script/environment-variable/index.md

---

## %selfname2

<!-- source: list/sakura-script/environment-variable/pct-selfname2.md -->
**カテゴリ:** 環境変数

**分類:** さくらスクリプト

**対応:** SSP / Ninix

### 書式

`%selfname2`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

本体側の名前その2。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/sakura-script/environment-variable/index.md

---

## %keroname

<!-- source: list/sakura-script/environment-variable/pct-keroname.md -->
**カテゴリ:** 環境変数

**分類:** さくらスクリプト

**対応:** Materia / SSP / CROW / Ninix

### 書式

`%keroname`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

相方側の名前。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/sakura-script/environment-variable/index.md

---

## %screenwidth

<!-- source: list/sakura-script/environment-variable/pct-screenwidth.md -->
**カテゴリ:** 環境変数

**分類:** さくらスクリプト

**対応:** Materia / SSP / CROW / Ninix

### 書式

`%screenwidth`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

ディスプレイスクリーンの幅。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/sakura-script/environment-variable/index.md

---

## %screenheight

<!-- source: list/sakura-script/environment-variable/pct-screenheight.md -->
**カテゴリ:** 環境変数

**分類:** さくらスクリプト

**対応:** Materia / SSP / CROW / Ninix

### 書式

`%screenheight`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

ディスプレイスクリーンの高さ。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/sakura-script/environment-variable/index.md

---

## %exh

<!-- source: list/sakura-script/environment-variable/pct-exh.md -->
**カテゴリ:** 環境変数

**分類:** さくらスクリプト

**対応:** Materia / SSP / CROW / Ninix

### 書式

`%exh`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

OSの連続起動時間。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/sakura-script/environment-variable/index.md

---

## %et

<!-- source: list/sakura-script/environment-variable/pct-et.md -->
**カテゴリ:** 環境変数

**分類:** さくらスクリプト

**対応:** Materia / SSP / CROW / Ninix

### 書式

`%et`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

間違った連続起動時間。(単位を含む)

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/sakura-script/environment-variable/index.md

---

## %wronghour

<!-- source: list/sakura-script/environment-variable/pct-wronghour.md -->
**カテゴリ:** 環境変数

**分類:** さくらスクリプト

**対応:** Materia / SSP / CROW / Ninix

### 書式

`%wronghour`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

正しくない現在時間。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/sakura-script/environment-variable/index.md

---

## %ms

<!-- source: list/sakura-script/environment-variable/pct-ms.md -->
**カテゴリ:** 環境変数

**分類:** さくらスクリプト

**対応:** Materia / SSP / CROW / Ninix

### 書式

`%ms`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

単語-人。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/sakura-script/environment-variable/index.md

---

## %mz

<!-- source: list/sakura-script/environment-variable/pct-mz.md -->
**カテゴリ:** 環境変数

**分類:** さくらスクリプト

**対応:** Materia / SSP / CROW / Ninix

### 書式

`%mz`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

単語-無機物。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/sakura-script/environment-variable/index.md

---

## %ml

<!-- source: list/sakura-script/environment-variable/pct-ml.md -->
**カテゴリ:** 環境変数

**分類:** さくらスクリプト

**対応:** Materia / SSP / CROW / Ninix

### 書式

`%ml`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

単語-集合。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/sakura-script/environment-variable/index.md

---

## %mc

<!-- source: list/sakura-script/environment-variable/pct-mc.md -->
**カテゴリ:** 環境変数

**分類:** さくらスクリプト

**対応:** Materia / SSP / CROW / Ninix

### 書式

`%mc`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

単語-社名。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/sakura-script/environment-variable/index.md

---

## %mh

<!-- source: list/sakura-script/environment-variable/pct-mh.md -->
**カテゴリ:** 環境変数

**分類:** さくらスクリプト

**対応:** Materia / SSP / CROW / Ninix

### 書式

`%mh`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

単語-店名。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/sakura-script/environment-variable/index.md

---

## %mt

<!-- source: list/sakura-script/environment-variable/pct-mt.md -->
**カテゴリ:** 環境変数

**分類:** さくらスクリプト

**対応:** Materia / SSP / CROW / Ninix

### 書式

`%mt`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

単語-技。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/sakura-script/environment-variable/index.md

---

## %me

<!-- source: list/sakura-script/environment-variable/pct-me.md -->
**カテゴリ:** 環境変数

**分類:** さくらスクリプト

**対応:** Materia / SSP / CROW / Ninix

### 書式

`%me`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

単語-食物。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/sakura-script/environment-variable/index.md

---

## %mp

<!-- source: list/sakura-script/environment-variable/pct-mp.md -->
**カテゴリ:** 環境変数

**分類:** さくらスクリプト

**対応:** Materia / SSP / CROW / Ninix

### 書式

`%mp`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

単語-地名。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/sakura-script/environment-variable/index.md

---

## %m?

<!-- source: list/sakura-script/environment-variable/pct-m-q.md -->
**カテゴリ:** 環境変数

**分類:** さくらスクリプト

**対応:** Materia / SSP / CROW / Ninix

### 書式

`%m?`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

単語-非限定。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/sakura-script/environment-variable/index.md

---

## %dms

<!-- source: list/sakura-script/environment-variable/pct-dms.md -->
**カテゴリ:** 環境変数

**分類:** さくらスクリプト

**対応:** Materia / SSP / CROW / Ninix

### 書式

`%dms`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

単語-「～に～する～」。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/sakura-script/environment-variable/index.md

---

## %lastghostname

<!-- source: list/sakura-script/environment-variable/pct-lastghostname.md -->
**カテゴリ:** 環境変数

**分類:** さくらスクリプト

**対応:** Materia / SSP

### 書式

`%lastghostname`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

インストール時用。最後にイベントを行ったゴースト名。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/sakura-script/environment-variable/index.md

---

## %lastobjectname

<!-- source: list/sakura-script/environment-variable/pct-lastobjectname.md -->
**カテゴリ:** 環境変数

**分類:** さくらスクリプト

**対応:** Materia / SSP

### 書式

`%lastobjectname`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

インストール時用。最後にイベントを行ったオブジェクト名。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/sakura-script/environment-variable/index.md

---

## %\*

<!-- source: list/sakura-script/environment-variable/pct-star.md -->
**カテゴリ:** 環境変数

**分類:** さくらスクリプト

**対応:** SSP

### 書式

`%\*`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

`\![*]`と同じ機能。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/sakura-script/environment-variable/index.md

---

## %property\[プロパティ名\]

<!-- source: list/sakura-script/environment-variable/pct-property.md -->
**カテゴリ:** 環境変数

**分類:** さくらスクリプト

**対応:** SSP / CROW

### 書式

`%property\[プロパティ名\]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `プロパティ名\`

各要素の意味は「説明」を参照してください。

### 説明

指定したプロパティシステムの値。<br />
※プロパティシステムの詳細は[プロパティシステム](../../propertysystem/index.md)のページ参照。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/sakura-script/environment-variable/index.md

---

## http/rss/ical/websocket オプション

<!-- source: list/sakura-script/misc/bang-execute-http-options-URL.note.md -->
**分類:** さくらスクリプト

### 書式

`http/rss/ical/websocket オプション`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

- **--accept=Acceptリクエストヘッダの中身 \[2.7.34\]**: 受け取れるContent-Type形式を指定するAcceptヘッダを指定する。
- **--accept-language=Accept-Languageリクエストヘッダの中身 \[2.7.34\]**: 国際化関連の挙動を制御するためのAccept-Languageヘッダを指定する。
- **--async=識別ID**: 処理を待たずにSakuraScriptの続きを実行し、処理が完了してからイベントを通知する。<br />
  HTTPの場合は[OnExecuteHTTPComplete](../../shiori-event/other-communication/OnExecuteHTTPComplete.md)または[OnExecuteHTTPFailure](../../shiori-event/other-communication/OnExecuteHTTPFailure.md)。<br />
  RSSの場合は[OnExecuteRSSComplete](../../shiori-event/other-communication/OnExecuteRSSComplete.md)か[OnExecuteRSSFailure](../../shiori-event/other-communication/OnExecuteRSSFailure.md)。<br />
  iCalの場合は[OnExecuteICalComplete](../../shiori-event/other-communication/OnExecuteICalComplete.md)か[OnExecuteICalFailure](../../shiori-event/other-communication/OnExecuteICalFailure.md)。 \[2.8.90\]<br />
  WebSocketの場合は接続・受信・切断の各タイミングで[OnExecuteWebSocketOpen](../../shiori-event/other-communication/OnExecuteWebSocketOpen.md)/[Receive](../../shiori-event/other-communication/OnExecuteWebSocketReceive.md)/[Reconnect](../../shiori-event/other-communication/OnExecuteWebSocketReconnect.md)/[Close](../../shiori-event/other-communication/OnExecuteWebSocketClose.md)/[Failure](../../shiori-event/other-communication/OnExecuteWebSocketFailure.md)が発生する（常にAsync動作のため--syncは適用不可）。<br />
  Onから始まらないIDを指定した場合は、上記イベント名通りのイベントが発生する。<br />
  Onから始まるIDを指定した場合、HTTP/RSS/iCalは\[指定したID\]（成功）/\[指定したID\]Failure（失敗）が発生する。WebSocketは\[指定したID\]Open/\[指定したID\]（受信）/\[指定したID\]Reconnect/\[指定したID\]Close/\[指定したID\]Failureが発生する。<br />
  例:--async=OnExampleのとき HTTP/RSS/iCal→OnExample/OnExampleFailure、WebSocket→OnExampleOpen/OnExample/OnExampleReconnect/OnExampleClose/OnExampleFailure<br />
  ただし、SSLInfo系イベント([OnExecuteHTTPSSLInfo](../../shiori-event/other-communication/OnExecuteHTTPSSLInfo.md)/[OnExecuteRSS_SSLInfo](../../shiori-event/other-communication/OnExecuteRSS_SSLInfo.md)/[OnExecuteICal_SSLInfo](../../shiori-event/other-communication/OnExecuteICal_SSLInfo.md)/[OnExecuteWebSocket_SSLInfo](../../shiori-event/other-communication/OnExecuteWebSocket_SSLInfo.md))はこの対象外で、Onから始まるIDを指定しても常に上記のイベント名で通知される。<br />
  SakuraScriptの処理を一旦中断したい場合は、代わりに--syncと書く（WebSocketには適用不可）。
- **--authorization=Authorizationリクエストヘッダの中身 \[2.6.37\]**: OAuthなどAuthorizationヘッダが必須の場合にあらかじめ設定する。
- **--cookie=クッキーデータ**: Cookieのデータ、必要に応じてOnExecuteHTTPCompleteのReference5の値をそのまま指定する。
- **--content-type=(multipart/form-data | application/x-www-form-urlencoded | そのほか任意指定)**: http-post限定。param指定のパラメータをどのような形式で送るか指定する。<br />
  何も指定しなければapplication/x-www-form-urlencoded。<br />
  指定形式によってはparamの書き方に制約があるので注意。<br />
  \[2.6.37\] より、Content-Typeリクエストヘッダに直接この情報を反映するようになった。
- **--expand または --expand=日数 \[2.8.90\]**: ical-get/ical-post限定。[※iCal絞り込みオプション](bang-execute-ical-post-URL.note.md)を参照。<br />
  RRULEによる繰り返しを展開し、「発生」1回ごとに1件返す。日数を書いた場合は--to省略時の期間長（既定30日）になる。
- **--file=ファイル名**: 取得するデータの保存名を指定。\[実行したゴーストのフォルダ\]/ghost/master/var/ファイル名に保存される。
- **--from=yyyymmdd \[2.8.90\]**: ical-get/ical-post・rss-get/rss-post \[2.8.92\] 限定。[※iCal絞り込みオプション](bang-execute-ical-post-URL.note.md)・[※RSS絞り込みオプション](bang-execute-rss-post-URL.note.md)を参照。<br />
  返すイベントの期間の開始日。省略時は当日。<br />
  \[2.8.92\] rss-get/rss-postでは返す項目の更新日時の下限（その日の0時から）。省略時は下限なし。
- **--header=SomeHeader: リクエストヘッダの中身 \[2.6.40\]**: 任意の名前のリクエストヘッダを設定する。名前と中身を区切るコロンは必須。<br />
  SSPが用意したヘッダ情報を上書きするため、指定に矛盾がないよう利用時に注意すること。
- **--http3 \[2.9.47\]**: HTTP/3(QUIC)で接続する。値はなく、既定ではHTTP/3は使わない(HTTP/1.1か、サーバーが選べばHTTP/2になる)。互換のための明示指定であり、ゴーストの更新のような、あまり頻繁でない通信に向く。QUICで接続するのは、DNSのHTTPSレコード(RFC 9460)のalpnにh3があるホストだけである(Windows 11以降)。レコードがない・h3の告知がない・問い合わせに失敗した・IPアドレスで指定した・Windows 10以前のときは、QUICを試さずにHTTP/2かHTTP/1.1で通信する。QUICで接続できなかったときも、リクエストを送る前ならHTTP/2かHTTP/1.1で続ける。<br />
- **--http3-only \[2.9.47\]**: DNSのHTTPSレコードを確認せず、HTTP/3(QUIC)だけで接続する。値はない。HTTPSレコードを持たないサーバーや、IPアドレスで指定したサーバー、Windows 10でもHTTP/3を使える。QUICで接続できなかったときは、HTTP/2やHTTP/1.1へは切り替えず失敗する。プロキシを使う設定、`http://`、WebSocketのようにQUICにできない接続も失敗する。`--http3`と併記したときは、こちらが優先される。<br />
  UDPが通らない・QUICの握手が成立しないなどでQUICの接続を張れなかったときは、リクエストを送る前に限り、TCP(HTTP/2かHTTP/1.1)で取得を続ける。そのサーバー(ホストとポート)には、以後SSPを終了するまでHTTP/3を試さない。リクエストを送ったあとの失敗では切り替えず、通常の再試行になる。<br />
  SOCKSやプロキシの設定中、WebSocket、http(TLSなし)では無視され、HTTP/3は使われない。QUICのためUDPを使うので、ファイアウォールでUDPを遮断していると、最初の接続に数秒の待ちが入ってからTCPに切り替わる。
- **--info \[2.9.47\]**: 取得ごとに、転送の情報(ステータスコード、リダイレクト、所要時間、受信サイズなど。cURLの`-w`の変数と同じ名前)を通知する。値はなく、HTTPは[OnExecuteHTTPInfo](../../shiori-event/other-communication/OnExecuteHTTPInfo.md)、RSSは[OnExecuteRSS_Info](../../shiori-event/other-communication/OnExecuteRSS_Info.md)、iCalは[OnExecuteICal_Info](../../shiori-event/other-communication/OnExecuteICal_Info.md)、WebSocketは[OnExecuteWebSocket_Info](../../shiori-event/other-communication/OnExecuteWebSocket_Info.md)で通知される。指定しなければ通知されない。<br />
  成功と失敗のどちらでも通知され、SSLInfo系イベントの直後、CompleteやFailureの前に発生する。--async・--syncでOnから始まるIDを指定しても、イベント名は変わらない。
- **--insecure \[2.7.34\]**: TLS証明書の検証をスキップする。
- **--ipv4 \[2.9.51\]**: 名前解決で得たIPv4のアドレスだけで接続する(cURLの`-4`と同じ)。値はない。IPv4のアドレスが無いときは、IPv6へは切り替えず失敗する。SSPの設定(IPv4/IPv6の優先)より優先される。`--ipv6`と併記したときは、後に書いた方が効く。<br />
  HTTP/3(`--http3`・`--http3-only`)の接続にも効く。プロキシを使う設定では、プロキシへの接続に効く(HTTPプロキシでは、接続先の名前はプロキシが解決する)。どちらで接続したかは、[OnExecuteHTTPInfo](../../shiori-event/other-communication/OnExecuteHTTPInfo.md)の`remote_ip`で分かる(`--info`を付けたとき)。
- **--ipv6 \[2.9.51\]**: 名前解決で得たIPv6のアドレスだけで接続する(cURLの`-6`と同じ)。値はない。IPv6のアドレスが無いときは、IPv4へは切り替えず失敗する。ほかは`--ipv4`と同じ。
- **--keep-error-body \[2.9.47\]**: エラー応答(4xxや5xxなど、ステータスが200・202・203以外の応答)の本文も、正常時と同じ経路で取り込む。--fileを指定していればそのファイルへ、--nofileを指定していればメモリへ(Reference3)入る。--sync・--asyncのどちらでも同じである。<br />
  指定しなければ、エラー応答の本文は保存せずに読み捨てる。\[2.9.47\] より、--asyncでも保存しなくなった(それ以前の--asyncは、常にエラー応答の本文を保存していた)。エラー応答の本文を使っているゴーストは、このオプションを付けること。<br />
  --fileと一緒に指定すると、エラー応答の本文が、そのファイルの以前の内容を置き換える。本文だけを見たいときは--nofileを使うとよい。<br />
  転送(3xx)、認証(401)、本文のない応答(HEAD、204、304)の扱いは変わらない。[OnExecuteHTTPFailure](../../shiori-event/other-communication/OnExecuteHTTPFailure.md)のReference4(ステータス番号)とReference6(応答ヘッダ)は、指定の有無にかかわらず入る。WebSocketには適用されない。
- **--limit=件数 \[2.8.90\]**: ical-get/ical-post・rss-get/rss-post \[2.8.92\] 限定。[※iCal絞り込みオプション](bang-execute-ical-post-URL.note.md)・[※RSS絞り込みオプション](bang-execute-rss-post-URL.note.md)を参照。<br />
  返すイベントの最大件数。省略時は200件、0を指定すると無制限。<br />
  --limitだけを書いた場合は、開始日を当日とする期間モードになる。--from・--to・--expand・--limitをどれも書かなかった場合は件数の上限も無い（全件返す）。<br />
  \[2.8.92\] rss-get/rss-postでは、書いた場合だけ新しい順にその件数で打ち切る。省略時・0は無制限で、--limitだけを書いても期間は絞り込まれない。
- **--log=ファイル名**: サーバとの通信内容をすべてログに記録する。主に開発時のデバッグ用。
- **--nodescript**: オンライン表示とダウンロード状況を表示しない。
- **--nofile=パラメータ(文字コード) \[2.5.77\]**: 一時ファイルを作成せずメモリ上に取得したデータを展開し、イベントのReference3に格納する。<br />
  パラメータ指定は取得したデータを解釈すべき文字コード。指定しない場合はUTF-8とみなす。<br />
  Referenceには改行を含められないので、改行コードはバイト値1に変換される。<br />
  取得可能なサイズは128KBまで。<br />
  \[2.8.90\] rss-get/rss-post・ical-get/ical-postでは解析用のファイルが必要なため、この指定は無視される。
- **--no-cache \[2.7.34\]**: Cache-Control: no-cacheを指定し、キャッシュ利用を抑制する。
- **--param=パラメータ**: get/post/putのパラメータを指定する。複数回の指定が可能。<br />
  multipart/form-dataの時：<br />
  　--param=フィールド名=データ の形式を必要な数だけ繰り返す。<br />
  　例： --param=message_body=データ<br />
  application/x-www-form-urlencodedの時：<br />
  　--param=フィールド名=データ の形式を必要な数だけ繰り返した時は、すべて&でつないでサーバに送る。<br />
  　それ以外の時はすべてを改行文字(CRLF)でつないでサーバに送る(過去互換処理)。<br />
  他のcontent-type指定の時：<br />
  　複数定義するとすべてを改行文字(CRLF)でつないでサーバに送る。
- **--param-charset=文字コード**: 文字コードを指定。Shift_JIS、EUC-JP、UTF-8など、デフォルトではUTF-8。
- **--param-input-file=ファイル名 \[2.6.40\]**: --paramオプションで指定し切れない大容量データを送信したい場合に、送信データの格納されたファイルを指定する。<br />
  指定したのが絶対パス指定でない場合、\[実行したゴーストのフォルダ\]/ghost/master/ からの相対指定として解釈される。<br />
  --paramを同時には指定しないこと。<br />
  中身は基本的に関知しないので、文字コードやエンコード等は使う側で責任を持って処理すること。<br />
  ただし、multipart/form-dataの時のみ、1行目を読み取ってフィールド間区切りとして解釈する。<br />
  指定するファイルパスはSSP管轄下(SSP.exeと同じ場所以下か、ゴースト等を列挙するよう指定したフォルダ以下)に限られる。
- **--progress-notify \[2.6.44\]**: ダウンロード処理中に[OnExecuteHTTPProgress](../../shiori-event/other-communication/OnExecuteHTTPProgress.md)イベント(ical-get/ical-postの場合は[OnExecuteICalProgress](../../shiori-event/other-communication/OnExecuteICalProgress.md) \[2.8.90\])、またはイベントIDがOnではじまる場合は後ろにProgressをつけたイベントを通知する。<br />
  Onから始まるIDを指定した場合、上記の代わりにSHIORI Event \[指定したID\]Progress が発生する。<br />
  例:--async=OnExampleのとき OnExampleProgress<br />
  ダウンロード処理中に、逐一イベント通知処理が行われるため、ダウンロード速度の低下が発生する。<br />
  また、ファイルに出力する場合は、イベント通知時に一旦ファイルを閉じ、レスポンスを受けた後で再度ファイルを開く操作が加わるので、さらにダウンロード速度が遅くなる点に注意。
- **--streaming または --streaming=種類 \[2.8.14\]**: HTTPリクエストのストリーミング処理を指定する。 --streaming=sse でServer-Sent Events、 --streaming=text で改行区切りストリーミング(NDJSONなど)<br />
  種類指定なしで--streamingとした場合は、サーバからのレスポンスのContent-Typeに応じて適切にストリーミング処理を行う。<br />
  受信したデータは[OnExecuteHTTPStreaming](../../shiori-event/other-communication/OnExecuteHTTPStreaming.md)イベント、またはイベントIDがOnではじまる場合はOnHogehogeStreamingのように後ろにStreamingをつけたイベントを通知する。
- **--sync=識別ID \[2.6.44\]**: SakuraScriptの実行を一旦止めて処理待ちする点を除き、--async指定と同じ挙動となる。
- **--timeout=秒数**: レスポンスを待つ時間(※ダウンロードに要する時間ではない)を指定する。最大300秒。<br />
  指定秒数までにレスポンスがなかった場合、SHIORIイベント「OnExecuteHTTPFailure」が通知され、Reference4に「timeout」が入っている。
- **--to=yyyymmdd \[2.8.90\]**: ical-get/ical-post・rss-get/rss-post \[2.8.92\] 限定。[※iCal絞り込みオプション](bang-execute-ical-post-URL.note.md)・[※RSS絞り込みオプション](bang-execute-rss-post-URL.note.md)を参照。<br />
  返すイベントの期間の終了日（この日を含む）。<br />
  \[2.8.92\] rss-get/rss-postでは返す項目の更新日時の上限（その日の終わりまで）。省略時は上限なし。
- **--websocket-protocol=Sec-Websocket-Protocol \[2.8.08\]**: WebSocket接続の際に使用する、Sec-Websocket-Protocolヘッダを指定する。指定しなければこのヘッダ自体が送られない。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event/other-communication/OnExecuteHTTPComplete.md](list/shiori-event/other-communication/OnExecuteHTTPComplete.md)
- [list/shiori-event/other-communication/OnExecuteHTTPFailure.md](list/shiori-event/other-communication/OnExecuteHTTPFailure.md)
- [list/shiori-event/other-communication/OnExecuteRSSComplete.md](list/shiori-event/other-communication/OnExecuteRSSComplete.md)
- [list/shiori-event/other-communication/OnExecuteRSSFailure.md](list/shiori-event/other-communication/OnExecuteRSSFailure.md)
- [list/shiori-event/other-communication/OnExecuteICalComplete.md](list/shiori-event/other-communication/OnExecuteICalComplete.md)
- [list/shiori-event/other-communication/OnExecuteICalFailure.md](list/shiori-event/other-communication/OnExecuteICalFailure.md)
- [list/shiori-event/other-communication/OnExecuteWebSocketOpen.md](list/shiori-event/other-communication/OnExecuteWebSocketOpen.md)
- [list/shiori-event/other-communication/OnExecuteWebSocketReceive.md](list/shiori-event/other-communication/OnExecuteWebSocketReceive.md)
- [list/shiori-event/other-communication/OnExecuteWebSocketReconnect.md](list/shiori-event/other-communication/OnExecuteWebSocketReconnect.md)
- [list/shiori-event/other-communication/OnExecuteWebSocketClose.md](list/shiori-event/other-communication/OnExecuteWebSocketClose.md)
- [list/shiori-event/other-communication/OnExecuteWebSocketFailure.md](list/shiori-event/other-communication/OnExecuteWebSocketFailure.md)
- [list/shiori-event/other-communication/OnExecuteHTTPSSLInfo.md](list/shiori-event/other-communication/OnExecuteHTTPSSLInfo.md)
- [list/shiori-event/other-communication/OnExecuteRSS_SSLInfo.md](list/shiori-event/other-communication/OnExecuteRSS_SSLInfo.md)
- [list/shiori-event/other-communication/OnExecuteICal_SSLInfo.md](list/shiori-event/other-communication/OnExecuteICal_SSLInfo.md)
- [list/shiori-event/other-communication/OnExecuteWebSocket_SSLInfo.md](list/shiori-event/other-communication/OnExecuteWebSocket_SSLInfo.md)
- [list/sakura-script/misc/bang-execute-ical-post-URL.note.md](list/sakura-script/misc/bang-execute-ical-post-URL.note.md)
- [list/sakura-script/misc/bang-execute-rss-post-URL.note.md](list/sakura-script/misc/bang-execute-rss-post-URL.note.md)
- [list/shiori-event/other-communication/OnExecuteHTTPInfo.md](list/shiori-event/other-communication/OnExecuteHTTPInfo.md)
- [list/shiori-event/other-communication/OnExecuteRSS_Info.md](list/shiori-event/other-communication/OnExecuteRSS_Info.md)
- [list/shiori-event/other-communication/OnExecuteICal_Info.md](list/shiori-event/other-communication/OnExecuteICal_Info.md)
- [list/shiori-event/other-communication/OnExecuteWebSocket_Info.md](list/shiori-event/other-communication/OnExecuteWebSocket_Info.md)
- [list/shiori-event/other-communication/OnExecuteHTTPProgress.md](list/shiori-event/other-communication/OnExecuteHTTPProgress.md)
- [list/shiori-event/other-communication/OnExecuteICalProgress.md](list/shiori-event/other-communication/OnExecuteICalProgress.md)
- [list/shiori-event/other-communication/OnExecuteHTTPStreaming.md](list/shiori-event/other-communication/OnExecuteHTTPStreaming.md)

- 目次: list/sakura-script/misc/index.md

---

## iCal絞り込みオプション \[2.8.90\]

<!-- source: list/sakura-script/misc/bang-execute-ical-post-URL.note.md -->
**分類:** さくらスクリプト

### 書式

`iCal絞り込みオプション \[2.8.90\]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `2.8.90\`

各要素の意味は「説明」を参照してください。

### 説明

[`\![execute,ical-get/ical-post]`](bang-execute-ical-get-URL.md)で、取得したカレンダーからどのイベントを返すかを指定するオプション。<br />
\[2.8.92\] rss-get/rss-postでも同名のオプションが使えるが、省略時の扱いが違う（[RSS絞り込みオプション](bang-execute-rss-post-URL.note.md)を参照）。他のリクエストでは無視される。

--from・--to・--expand・--limitのいずれかを書くと「期間モード」になり、期間内に発生する予定だけが返る。--limitだけを書いた場合は、当日からの期間モードになる。<br />
どれも書かなかった場合はファイルに書かれたVEVENTを先頭から順に全件そのまま返す（期間による絞り込みも、件数の上限も無い）。

- **期間の決め方**: 開始日は--fromの日付、省略時は当日。<br />
  終了日は--toの日付（その日を含む）。--to省略時は、--expand=日数があればその日数ぶん、--expandに日数を書かなければ30日ぶん、--expand自体が無ければ1830日ぶん。<br />
  期間の長さは最大1830日に収められる（それより長いときは1830日で打ち切る）。--toが--fromより前の場合は期間が空になり、予定は返らない。
- **--expandあり（発生単位）**: RRULEによる繰り返しを1回ずつ展開し、「発生」1回につきReference1件を返す。日付の昇順に並ぶ。<br />
  同じ予定が期間内に何度も発生する場合、その回数ぶんReferenceが並ぶ。
- **--expandなし（VEVENT単位）**: 期間内に1回でも発生する予定を、VEVENTごとに1件だけ返す。期間内で最初に発生する日の昇順に並ぶ（同じ日なら開始日時の順）。<br />
  このとき各Referenceの「発生日」には、期間内で最初に発生する日が入る。
- **件数の上限**: --limitで指定した件数に達した時点で打ち切る。期間モードでの省略時は200件、--limit=0で無制限。<br />
  期間モードでない場合（オプションを何も書かなかった場合）は上限が無い。
- **発生日の判定**: RRULE（FREQ・INTERVAL・COUNT・UNTIL・BYDAY・BYMONTHDAY・BYMONTH）とEXDATEを解釈して判定する。<br />
  DTSTARTからDTEND（DTENDの代わりにDURATIONで長さを書いた予定はその終わり）までが複数日にわたる予定は、その全ての日を「発生日」とみなす。<br />
  EXDATEに挙げられた日は、繰り返しの有無に関わらず発生しないものとして扱われる。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/sakura-script/misc/bang-execute-ical-get-URL.md](list/sakura-script/misc/bang-execute-ical-get-URL.md)
- [list/sakura-script/misc/bang-execute-rss-post-URL.note.md](list/sakura-script/misc/bang-execute-rss-post-URL.note.md)

- 目次: list/sakura-script/misc/index.md

---

## RSS絞り込みオプション \[2.8.92\]

<!-- source: list/sakura-script/misc/bang-execute-rss-post-URL.note.md -->
**分類:** さくらスクリプト

### 書式

`RSS絞り込みオプション \[2.8.92\]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `2.8.92\`

各要素の意味は「説明」を参照してください。

### 説明

[`\![execute,rss-get/rss-post]`](bang-execute-rss-get-URL.md)で、取得したフィードからどの項目を返すかを指定するオプション。<br />
書式は[iCal絞り込みオプション](bang-execute-ical-post-URL.note.md)と同じだが、省略時の扱いが違う。--expandは無視される。

どれも書かなかった場合は全項目を返す。

- **期間（--from・--to）**: --from=yyyymmddはその日の0時0分0秒以降、--to=yyyymmddはその日の終わりまで（その日を含む）の更新日時を持つ項目を返す。日付は実行環境のローカル日付で判定する。<br />
  省略した側は制限なし（iCalのように当日からにはならない）。存在しない日付を書いた場合は省略と同じ扱い。--toが--fromより前の場合は項目が返らない。<br />
  --from・--toのどちらかを書いた場合、更新日時を持たない（または解釈できない）項目は返らない。
- **件数の上限（--limit）**: 書いた場合だけ、その件数に達した時点で打ち切る。--limit=0は無制限。<br />
  iCalと違って既定の上限（200件）は無く、--limitだけを書いても期間は絞り込まれない。<br />
  項目は更新日時の新しい順に並ぶので、--limit=5なら最新の5件になる（どの項目も更新日時を持たないフィードではフィードに書かれた順の先頭5件）。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/sakura-script/misc/bang-execute-rss-get-URL.md](list/sakura-script/misc/bang-execute-rss-get-URL.md)
- [list/sakura-script/misc/bang-execute-ical-post-URL.note.md](list/sakura-script/misc/bang-execute-ical-post-URL.note.md)

- 目次: list/sakura-script/misc/index.md

---

## InductionMode

<!-- source: list/sakura-script/misc/bang-leave-inductionmode.note.md -->
**分類:** さくらスクリプト

### 書式

`InductionMode`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

パッシブモードから以下の制限を解除したもの。

- タイムアウト発生。
- 最小化可能。
- 終了可能。
- (Materiaのみ：)コミュニケートボックス可能。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/sakura-script/misc/index.md

---

## PassiveMode

<!-- source: list/sakura-script/misc/bang-leave-passivemode.note.md -->
**分類:** さくらスクリプト

### 書式

`PassiveMode`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

パッシブモードの時、以下の制限が発生する。<br />
ユーザの操作の制限で、さくらスクリプトで実行した場合は可能。

- オーナードローメニューの選択可能な項目が制限される。
- メールチェックしない。
- ヘッドラインセンスしない。
- オートチェンジしない。
- スクリプトブレークしない。
- 選択肢がタイムアウトしない。
- 吹き出しが時間経過で消えない。
- ファイルが DnD されても無視。
- narダブルクリックのインストールも無視（SSPではインストールはされるがゴーストにイベントが来ない）。
- OnSurfaceRestoreが来ない。
- cantalk は常に false。(OnSecondChange および OnMinuteChange 自体は来る)
- ゴーストを切り替えられない。
- (Materiaのみ：)コミュニケートボックスは閉じられ、また開かない。
- 最小化できない。
- 終了できない。
- ネットワーク更新できない。
- アンインストールできない。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/sakura-script/misc/index.md

---

## InputBoxのID

<!-- source: list/sakura-script/open/bang-close-textareabox-ID.note-2.md -->
**分類:** さくらスクリプト

### 書式

`InputBoxのID`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

決定時、[OnUserInput](../../shiori-event/inputbox/OnUserInput.md)が発生するが、IDに「On」から始まる文字列を指定した場合、代わりにID名のイベントが発生する。<br />
OnUserInputではReference0に指定したID、Reference1に入力内容が入るが、ID名のイベントの場合、Reference0に入力内容が入る。<br />

例<br />
`\![open,inputbox,インプットテスト,10000,テスト入力]`で入力を決定した場合。

- 「OnUserInput」が発生
- Reference0は「インプットテスト」
- Reference1は入力内容
- Reference2は入力内容補足(sliderinputのみ、最小,最大。ほかは空欄)
- Reference3以降は--reference=で指定した追加情報

`\!`\[open,inputbox,*On*インプットテスト,10000,テスト入力\]で入力を決定した場合。

- 「Onインプットテスト」が発生
- Reference0は入力内容
- Reference1は入力内容補足(sliderinputのみ、最小,最大。ほかは空欄)
- Reference2以降は--reference=で指定した追加情報

IDにかかわらず、閉じるボタンを押した時とタイムアウト時は[OnUserInputCancel](../../shiori-event/inputbox/OnUserInputCancel.md)が発生する。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event/inputbox/OnUserInput.md](list/shiori-event/inputbox/OnUserInput.md)
- [list/shiori-event/inputbox/OnUserInputCancel.md](list/shiori-event/inputbox/OnUserInputCancel.md)

- 目次: list/sakura-script/open/index.md

---

## InputBoxオプション

<!-- source: list/sakura-script/open/bang-close-textareabox-ID.note.md -->
**分類:** さくらスクリプト

### 書式

`InputBoxオプション`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

○○の形で指定。すべて指定がなくても動く。

- **--option=(noclose|noclear)**: noclose:入力後、inputboxを閉じないで表示し続ける。<br />
  noclear:入力後、入力内容を初期化せずにそのまま表示し続ける。<br />
  nocloseと同時に指定する(例：`\![inputbox,入力内容,,,--option=noclose,--option=noclear]`)。<br />
  noclearは文字を入力しないinputbox(sliderinput,dateinput,timeinput,ipinput)では意味を持たない。
- **--text=デフォルト表示**: 最初から表示すべき文字列。<br />
  sliderinputでは初期値,最小,最大/dateinputでは年,月,日/timeinputでは時,分,秒
- **--placeholder=案内文 \[2.9.10\]**: 入力欄が空のときだけ薄く表示し、何を入力すればよいかを示す文字列(HTMLのplaceholderに相当)。文字を入力すると消え、空に戻すと再び表示される。<br />
  --text=と違い入力内容には含まれず、--limit=の文字数にも数えない。<br />
  文字色はバルーンの[communicatebox.placeholder.color](../../../descript/balloon/descript-txt/communicatebox.placeholder.color.r.md)で指定できる。指定が無ければ入力欄の文字色を背景色へ寄せ、さらに彩度を落とした色になる。<br />
  inputbox・passwordinput・textareaboxで有効(passwordinputでも伏せ字にせずそのまま表示する)。textareaboxでは`\1`で改行を表す。
- **--timeout=タイムアウトミリ秒**: 入力ボックスを自動的に閉じるまでの時間。ゼロ以下を指定すると閉じない。
- **--balloon=ID**: balloonc?.png/txtの?のところに入るIDを指定すると、そのIDに対応した画像を利用する。<br />
  指定がない場合は入力ボックスごとに標準で決まっているIDになる。 (SSP 2.6.23)
- **--limit=文字入力制限長さ**: 入力ボックスに入れられる文字数を制限する。
- **--reference=追加情報**: OnUserInputのReference3、またはOnではじまる指定イベントのReference2以降に指定した追加情報を追加する。

### 使用例

原稿に記述例はありません。

### 関連項目

- [descript/balloon/descript-txt/communicatebox.placeholder.color.r.md](descript/balloon/descript-txt/communicatebox.placeholder.color.r.md)

- 目次: list/sakura-script/open/index.md

---

## ファイルを開く / ファイルを保存 / フォルダ選択 / カラーパレット選択 パラメータ

<!-- source: list/sakura-script/open/bang-open-dialog-color.note.md -->
**分類:** さくらスクリプト

### 書式

`ファイルを開く / ファイルを保存 / フォルダ選択 / カラーパレット選択 パラメータ`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

- **--title=テキスト**: ダイアログのタイトルバーに表示されるテキスト<br />
  省略した場合、openダイアログなら「Open File」、saveダイアログなら「Save File」、folderダイアログなら空欄、colorダイアログなら「色の設定」。

- **--dir=パス**: 初期表示フォルダ、絶対パスで指定<br />
  省略した場合は前回ダイアログで開いたフォルダ

  <br />
  パス部分に以下で、windowsの特殊なフォルダの指定が可能<br />
  \_\_system_mydocument\_\_<br />
  \_\_system_mypictures\_\_<br />
  \_\_system_myvideo\_\_<br />
  \_\_system_mymusic\_\_<br />
  \_\_system_desktop\_\_

- **--filter=フィルタ**: BMP|\*.bmp|その他|\*.png;\*.gif のように記述<br />
  openダイアログとsaveダイアログのみ有効。

- **--ext=拡張子**: 保存時の標準拡張子<br />
  saveダイアログのみ有効。

- **--name=ファイル名**: 保存時の標準ファイル名<br />
  saveダイアログのみ有効。

- **--id=イベントID**: OnSystemDialog/OnSystemDialogCancelに送るID<br />
  イベントIDをOn～にするとそのIDのイベントが発生する。Referenceの内容はOnSystemDialogと同じ。<br />
  Reference0はダイアログの種類によって「open」「save」「folder」のいずれかが入っている。

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/sakura-script/open/index.md

---

## sound の --spectrum= で通知される帯域とレベル \[2.9.18\]

<!-- source: list/sakura-script/sound/bang-sound-option.note-2.md -->
**分類:** さくらスクリプト

### 書式

`sound の --spectrum= で通知される帯域とレベル \[2.9.18\]`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `2.9.18\`

各要素の意味は「説明」を参照してください。

### 説明

- **帯域の分け方**: 音楽機材のグラフィックイコライザやスペクトラムアナライザで定番の、ISO標準数の中心周波数による分け方を使う。人間の耳は周波数を「何Hz上がったか」ではなく「何倍になったか」で音程として捉えるため、帯域も等倍率(対数)で並べてある。<br />
  10帯域はオクターブ(2倍)ごと(32,64,125,…,16kHz。一般的なミュージックプレーヤーのイコライザ表示と同じ)、15帯域は2/3オクターブごと、31帯域は1/3オクターブごと(20Hz～20kHz)、5帯域は2オクターブ(4倍)ごと。<br />
  隣り合う中心周波数の幾何平均(掛けて平方根)を帯域の境目とし、一番下と一番上の帯域は外側へ同じ倍率で延ばしている。このため、1つの帯域が受け持つ範囲は下の表のとおり、帯域どうしの間に隙間も重なりもない。

- **周波数は出力形式によらず固定**: この表はサウンドファイルの形式（サンプルレート、ビット深度、チャンネル数、mp3・wav・flacなどの種類）にかかわらず同じ。内部の解析は、サンプルレートに合わせて約85ミリ秒ぶんの窓（44.1kHz・48kHzでは4096点）で行い、周波数の分解能は約11Hzになる。<br />
  ただしサンプルレートの半分（ナイキスト周波数）より上は音が存在しないため、そこへ範囲の半分以上がかかる帯域は常に0になる(例：サンプルレート22.05kHzのファイルでは約11kHzより上の帯域が0)。

- **レベルの値(0～100)**: 帯域に含まれる音のエネルギーを合計し、振幅1.0を満点とする正弦波の振幅に換算してdBで表し、-60dBを0、0dB(フルスケールの正弦波)を100とした値。帯域の幅によらず、振幅の同じ正弦波ならどの帯域でも同じ値になる(例：振幅0.5＝-6dBの正弦波は約90)。ステレオなどの複数チャンネルは平均した1本の音として解析する。<br />
  値は上がるときは即座に反映され、下がるときは100から0まで500ミリ秒の速さで落ちる。全体のレベル(Reference2)も同じ尺度で、帯域に分ける前の音全体のレベル(--spectrum-bands=0でも同じ値になる)。<br />
  低音側の帯域(おおむね100Hz以下)は、帯域の幅が周波数の分解能(約11Hz)に近いため、すぐ隣の帯域の音の影響を受けて、正弦波を入れても本来の値より少し小さく出たり、隣の帯域にもはみ出して出ることがある。

- **5帯域(中心周波数と範囲：Hz)**:

  | 番号 | 0 | 1 | 2 | 3 | 4 |
  | --- | --- | --- | --- | --- | --- |
  | 中心 | 63 | 250 | 1000 | 4000 | 16000 |
  | 範囲 | 32～125 | 125～500 | 500～2000 | 2000～8000 | 8000～32000 |

- **10帯域(既定)**:

  | 番号 | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
  | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
  | 中心 | 32 | 64 | 125 | 250 | 500 | 1000 | 2000 | 4000 | 8000 | 16000 |
  | 範囲 | 23～45 | 45～89 | 89～177 | 177～354 | 354～707 | 707～1414 | 1414～2828 | 2828～5657 | 5657～11314 | 11314～22627 |

- **15帯域**:

  | 番号 | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 |
  | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
  | 中心 | 25 | 40 | 63 | 100 | 160 | 250 | 400 | 630 | 1000 | 1600 | 2500 | 4000 | 6300 | 10000 | 16000 |
  | 範囲 | 20～32 | 32～50 | 50～79 | 79～126 | 126～200 | 200～316 | 316～502 | 502～794 | 794～1265 | 1265～2000 | 2000～3162 | 3162～5020 | 5020～7937 | 7937～12649 | 12649～20239 |

- **31帯域**:

  | 番号 | 中心 | 範囲 | 番号 | 中心 | 範囲 | 番号 | 中心 | 範囲 |
  | --- | --- | --- | --- | --- | --- | --- | --- | --- |
  | 0 | 20 | 18～22 | 11 | 250 | 224～281 | 22 | 3150 | 2806～3550 |
  | 1 | 25 | 22～28 | 12 | 315 | 281～355 | 23 | 4000 | 3550～4472 |
  | 2 | 31.5 | 28～36 | 13 | 400 | 355～447 | 24 | 5000 | 4472～5612 |
  | 3 | 40 | 36～45 | 14 | 500 | 447～561 | 25 | 6300 | 5612～7099 |
  | 4 | 50 | 45～56 | 15 | 630 | 561～710 | 26 | 8000 | 7099～8944 |
  | 5 | 63 | 56～71 | 16 | 800 | 710～894 | 27 | 10000 | 8944～11180 |
  | 6 | 80 | 71～89 | 17 | 1000 | 894～1118 | 28 | 12500 | 11180～14142 |
  | 7 | 100 | 89～112 | 18 | 1250 | 1118～1414 | 29 | 16000 | 14142～17889 |
  | 8 | 125 | 112～141 | 19 | 1600 | 1414～1789 | 30 | 20000 | 17889～22361 |
  | 9 | 160 | 141～179 | 20 | 2000 | 1789～2236 |  |  |  |
  | 10 | 200 | 179～224 | 21 | 2500 | 2236～2806 |  |  |  |

### 使用例

原稿に記述例はありません。

### 関連項目

- 目次: list/sakura-script/sound/index.md

---

## sound play/load/option のオプション

<!-- source: list/sakura-script/sound/bang-sound-option.note.md -->
**分類:** さくらスクリプト

### 書式

`sound play/load/option のオプション`

### 引数・Reference

原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。

### 説明

- **--volume=0～100**: 再生音量を変える。Maxが100。ただしOS全体の音量を操作するわけではない。
- **--balance=-100～0～100**: 左右バランス。-100が左一杯、100が右一杯。
- **--rate=1～100～10000**: 再生速度。100が通常速度。<br />
  実際に指定可能な範囲はサウンドドライバ等の実装に依存し、400程度以上(435以上)はエラーになる場合が多い。
- **--seektime=時刻 \[2.8.70/72\]**: 再生開始位置を指定する。playの場合は指定位置までシークしてから再生を開始する。optionの場合は、再生中ならその位置へジャンプして再生を継続し、一時停止中ならその位置へ内部的にシークして待機する(音は鳴り出さない)。<br />
  loadの場合は指定位置へシークした状態で待機し、その位置は次のplayまで保持される。ただし既にload済みのファイルに再度loadを指定しても位置は変わらない。その場合はoptionを使うこと。<br />
  時刻の書式は2種類あり、「:」を含まない場合はミリ秒単位の整数、「:」を含む場合は\[\[時:\]分:\]秒\[.ミリ秒\]として解釈する。「90500」「1:30.5」「0:01:30.5」はいずれも1分30.5秒を指す。<br />
  小数点以下は3桁(ミリ秒)までで、4桁目以降は切り捨てられる。解釈できない書式や負の値を指定した場合は0(先頭)として扱う。<br />
  ファイル形式によってはシークできない場合があり、その場合は無視されて先頭から再生される。特にwavは非圧縮のPCM/IEEE floatのみ対応で、ADPCM等の圧縮waveはシークできない。<br />
  頭に@をつけると現在再生中の位置から相対位置指定となる。この時は負の値も指定できる。
- **--window=false/true (=OFF/ON)**: シークバーつきのウインドウを表示するかどうか。trueの場合は音声のみでも強制表示する。指定しなければ音声のみならなし、動画ならあり。
- **--sound-only=false/true (=OFF/ON)**: load時限定：動画ファイルの音声のみ再生が可能。指定しなければfalseと同じ。
- **--spectrum=間隔 \[2.9.18\]**: 再生中の音のスペクトラム(帯域ごとの音量レベル)を、指定した間隔(ミリ秒)ごとに[OnSoundSpectrum](../../shiori-event/other/OnSoundSpectrum.md)イベントで通知する。指定できる範囲は20～1000で、1～19は20に、1001以上は1000に収められる。\[2.9.33\] Windows 10 (1803)以降では、間隔は精密に刻まれて指定どおりに届く(処理が遅れても周期はずれない。ゴーストの処理が間に合わないときは、通知は溜まらずに間引かれる)。2.9.32以前、およびそれより古いOSでは、実際の間隔がOSのタイマーの刻み(通常は約15.6ミリ秒単位)に左右され、短い間隔ほど指定どおりにならない(100なら約111ミリ秒おき)。0（負の値も同じ）なら通知を止める。指定しなければ通知しない。<br />
  再生中でもoptionでいつでも開始・停止・間隔の変更ができる。途中から開始した場合、開始直後の短い間は帯域が小さめに出ることがある。
- **--spectrum-bands=0/5/10/15/31 \[2.9.18\]**: --spectrum=で通知する帯域の数。0・5・10・15・31のどれかを指定する(それ以外の数を指定した場合は一番近いもの。例：16なら15、20なら15、64なら31)。指定しなければ10。再生中でも変更できる。<br />
  \[2.9.19\] 0にすると帯域ごとの解析を行わず、チャンネルごとの全体の音量レベル([OnSoundSpectrum](../../shiori-event/other/OnSoundSpectrum.md)のReference2・3)と再生位置(Reference6)だけを通知する。音量つきの経過時間通知として使える。MIDI・CDトラックなど波形を取り出せないサウンドでも再生位置は通知される(音量は0)。<br />
  各帯域の周波数は帯域数ごとに固定の表で決まっており、[下表](bang-sound-option.note-2.md)のとおり。
- **--spectrum-hold=ミリ秒 \[2.9.18\]**: --spectrum=で通知するピークホールド値([OnSoundSpectrum](../../shiori-event/other/OnSoundSpectrum.md)のReference3・5)のホールド時間。0～10000で、指定しなければ500。0にするとホールドなし(ピークは現在の値と同じ)。再生中でも変更できる。<br />
  ピークは、現在の値がピークを超えるたびにその値に上がってホールド時間を数え直し、ホールド時間のあいだ動かず、それを過ぎると1秒で100(0までの全幅)の速さで落ちていく。落ちている途中で現在の値に追いつかれたら、そこからまた同じ動きを始める。
- **--spectrum-skipbusy=false/true (=OFF/ON) \[2.9.33\]**: --spectrum=で通知するとき、ゴーストのスクリプトが再生中、または再生待ちのあいだは、通知しない(間引く)。指定しなければfalse。再生中でも変更できる。<br />
  [OnSoundSpectrum](../../shiori-event/other/OnSoundSpectrum.md)が返したスクリプトは、頭に`\C`を付けない限り、再生中や再生待ちのスクリプト(ほかのイベントが返したものを含む)を中断する。通知が頻繁なので、秒ごとのイベントなどが返したスクリプトを、タグを実行する前に潰してしまうことがある。それを避けたいときに指定する。<br />
  間引いた通知は届かない(次の間隔で、空いていればまた出る)。再生・停止のときの、全てのレベルが0の通知は間引かない。<br />
  このオプションでは防げないこととして、ゴーストが通知のスクリプトを再生している最中に起きたOnSecondChangeなどは、通常のイベントと同じく、スクリプトを返せないNOTIFYになる。
- **--eq=ゲイン:ゲイン:… \[2.9.29\]**: グラフィックイコライザ。帯域ごとのゲイン(dB)を、低音側の帯域から順に`:`で区切って並べる。例：`\![sound,play,bgm.wav,--eq=-12:-12:-6:0:0:0:6:12:12:12]`<br />
  並べた個数が帯域の数になり、5・10・15・31のどれかでなければならない。各帯域の周波数は--spectrum-bands=と同じ[固定の表](bang-sound-option.note-2.md)で、スペクトラム表示の帯域とそのまま対応する(10個なら32,64,125,…,16kHz)。ゲインは整数でも小数でもよく、符号をつけられる。-24～24の範囲に収められる（範囲外は端の値になる）。全帯域が0なら、音を加工しない。区切りにカンマは使えない(`\![sound,…]`の引数の区切りになるため)。<br />
  `--eq=`だけ(値が空)にすると全帯域を0dBに戻す。個数が5・10・15・31のどれでもないときや、数として読めない値が含まれるときは、指定全体を無視して今の設定のままにする。<br />
  再生中でも[`\![sound,option,…]`](bang-sound-option.md)でいつでも変更できる。変更は約10ミリ秒かけてなめらかに移るので、プチノイズは出ない。指定はそのサウンドにかかる設定で、再生が終わったあとに同じファイルを再生し直すときは引き継がれない。<br />
  各帯域は、その中心周波数での音量がちょうど指定のゲインになるように作ってある(隣の帯域との重なりは補正される)。帯域と帯域のあいだは、ゲインを大きく上げ下げするほど少しずれる(±12dBで1dB前後)。ずれは、多くの境目で指定より0dB寄りになる(上げたときは少し低く、下げたときは少し浅くなる)。サンプルレートの半分(ナイキスト周波数)に近すぎる帯域は効かない。<br />
  イコライザは、--volumeや--balanceより前、[OnSoundSpectrum](../../shiori-event/other/OnSoundSpectrum.md)の解析より前に掛かる。そのためOnSoundSpectrumの値にもイコライザが反映される。MIDI・CDトラックなど、波形を取り出せないサウンドでは効かない。
- **--eq-preamp=ゲイン \[2.9.29\]**: イコライザ全体のゲイン(dB)。-24～24の範囲に収められ（範囲外は端の値になる）、指定しなければ0。帯域を上げて音が割れる(大きすぎて頭打ちになる)ときに、全体を下げて音割れを避けるために使う。--eq=とは別に指定でき、--eq=を指定していなくても効く。再生中でも変更できる。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event/other/OnSoundSpectrum.md](list/shiori-event/other/OnSoundSpectrum.md)
- [list/sakura-script/sound/bang-sound-option.note-2.md](list/sakura-script/sound/bang-sound-option.note-2.md)
- [list/sakura-script/sound/bang-sound-option.md](list/sakura-script/sound/bang-sound-option.md)

- 目次: list/sakura-script/sound/index.md

---

## \![move]、\![moveasync]について

<!-- source: list/sakura-script/surface/bang-moveasync.note.md -->
**分類:** さくらスクリプト

### 書式

`\![move]、\![moveasync]について`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `move`

各要素の意味は「説明」を参照してください。

### 説明

新仕様：(SSP 2.3.85以降)

`\![move(async),--X=X座標,--Y=Y座標,--time=移動時間,--base=移動基準,--base-offset=基準とするキャラ基準位置,--move-offset=動かすキャラ基準位置,--option=オプション,--event=ID,--ease=緩急]`

どれも省略可能。また、順番が変わっても良い。指定名の大文字・小文字は無視される(たとえば--x=10と書いてもよい)

旧仕様：

`\![move(async),X座標,Y座標,移動時間,移動基準,基準とするキャラ基準位置,動かすキャラ基準位置]`

移動時間以降は省略可能。

*X座標、Y座標*は目的の座標を指定。<br />
負の値も指定可能。<br />
どちらかを省略するか、"fix"と指定した場合は、その座標を保持する。<br />
省略時は"fix"

*移動時間*はミリ秒単位。<br />
移動時間を省略、もしくは0を指定した場合は瞬時に移動。<br />
省略時0

*基準位置*は、移動の基準(相対座標の原点)とするキャラクターなど。<br />
指定方法は以下。<br />
省略時screen

- **screen**: 現在キャラクターウィンドウがあるモニタの左上を原点とした座標。初期値
- **primaryscreen**: メインモニタ(ID=1)の左上を原点とした座標。
- **ID**: 0,1等で指定したID番スコープ(`\0`,`\1`,`\p[2]`などの数に相当)のキャラクターとの相対座標
- **本体側名/ID**: 本体側名(sakura名,`\0`名)で指定した他のゴーストの、ID番スコープのキャラクターとの相対座標
- **me**: 移動するキャラクター自身との相対座標
- **primaryscreen**: 主モニター左上を原点とした座標
- **global**: システム座標系(windowsの場合primaryscreenと同じ)

*基準とするキャラ基準位置*は、移動基準にキャラクターやscreenを指定した場合に、そのどこを原点とするかを指定する。<br />
X基準.Y基準、という形で指定し、それぞれ<br />
X基準：left,right,base,center<br />
Y基準：top,bottom,base,center<br />
の4つの指定を組み合わせ、right.base、などのように記述する。<br />
なお、baseはsurfaces.txt内のpoint.basepos指定に従う。<br />
省略時left.top

screen指定の場合はbase、global指定の場合はright,bottom,centerが利用できない。

*動かすキャラ基準位置*は、基準とするキャラ基準位置と同じように指定する。

*オプション*は複数回指定できる。指定方法は以下。新仕様の書式のみ指定可能。

- **ignore-sticky-window**: `\![set,sticky-window]`での連携設定を無視して単独で動かす
- **force-overlap-events**: この移動が動いている間だけ、利用者設定（ghost.nomikire・ghost.nokasanari）で止められていても、[OnOverlap](../../shiori-event/overlap/OnOverlap.md)・[OnOffscreen](../../shiori-event/overlap/OnOffscreen.md)・[OnOtherOverlap](../../shiori-event/overlap/OnOtherOverlap.md)・[OnOtherOffscreen](../../shiori-event/overlap/OnOtherOffscreen.md)を、動かしているゴーストに限って発生させる（`#kasanari`・`#mikire`の自動再生とプロパティは設定どおり）。移動が終わると設定どおりに戻る。\[2.9.45\]

*イベントID*（`--event=ID`。`--async=ID`も同じ意味）を付けると、移動が終わったときに[OnMoveComplete](../../shiori-event/surface/OnMoveComplete.md)が発生する。IDが`On`で始まるときは、そのIDをイベント名にする。付けなければ発生しない。`\![move]`（同期）にも付けられ、その場合はイベントの処理が終わってからスクリプトが再開する（応答のスクリプトは再生されない）。\[2.9.45\]

*緩急*（`--ease=`）は、移動に緩急を付ける指定。省略時は`linear`。\[2.9.45\]

- **linear**: 等速。従来の動き
- **in**: 加速（だんだん速く）
- **out**: 減速（だんだん遅く）
- **inout**: 加速して減速

*移動中の見切れ・重なり*：`\![move]`・`\![moveasync]`が動いている間は、見切れ・重なりのイベント（[OnOverlap](../../shiori-event/overlap/OnOverlap.md)など）が約100ミリ秒周期で判定される（動いていないときは約2秒周期）。応答のスクリプトの`\![moveasync,cancel]`で、移動を止められる。止まる位置は、判定の周期ぶんずれる。\[2.9.45\]<br />
同期の`\![move]`で止まっている最中でも、これらのイベントは発生し、応答のスクリプトは通常のイベントと同じに再生される（再生中のスクリプトは中断される）。移動中にスクリプトを続けさせたいときは`\![moveasync]`を使う。

### 使用例

原稿に記述例はありません。

### 関連項目

- [list/shiori-event/overlap/OnOverlap.md](list/shiori-event/overlap/OnOverlap.md)
- [list/shiori-event/overlap/OnOffscreen.md](list/shiori-event/overlap/OnOffscreen.md)
- [list/shiori-event/overlap/OnOtherOverlap.md](list/shiori-event/overlap/OnOtherOverlap.md)
- [list/shiori-event/overlap/OnOtherOffscreen.md](list/shiori-event/overlap/OnOtherOffscreen.md)
- [list/shiori-event/surface/OnMoveComplete.md](list/shiori-event/surface/OnMoveComplete.md)

- 目次: list/sakura-script/surface/index.md

---

## \![set,alignmenttodesktop,osuwari]について

<!-- source: list/sakura-script/surface/bang-set-alignmenttodesktop.note.md -->
**分類:** さくらスクリプト

### 書式

`\![set,alignmenttodesktop,osuwari]について`

### 引数・Reference

書式に現れる要素（原稿の書式表記の順序どおり）:

- `set`
- `alignmenttodesktop`
- `osuwari`

各要素の意味は「説明」を参照してください。

### 説明

`\![set,alignmenttodesktop,osuwari,オプション,…]` \[SSP 2.9.33\]

ゴーストのウインドウを、他のウインドウの隅や縁に「座らせる」「貼り付ける」「ぶら下げる」。ukiya氏のSAORI「Osuwari.dll」と同じ処理をSSPが内蔵したもので、オプションもそれに対応する。シェルの`descript.txt`に`seriko.alignmenttodesktop,free`を書く必要はない（`osuwari`を指定すると、それ自体がアラインの指定になる）。

## 考え方

osuwariは一定の間隔で、次のことを繰り返している。

> ゴーストのウインドウの左上を、画面のどこに置くか。

答えは「どのウインドウの」「どの点に」「ゴーストのウインドウのどの点を」「何ピクセルずらして」合わせるかで決まる。登場するものは次のとおり。

- **ゴーストのウインドウ**: キャラクター（`\0`・`\1`…）ごとのウインドウ。大きさは今表示しているサーフェスの画像と同じで、透明な部分も含む。位置は左上の座標で表す。サーフェスが変わって大きさが変わると、右端・下端・中央の位置も変わる。
- **対象**: ゴーストが座る相手のウインドウ。見た目の枠で測る（影などの見えない枠は含まない）。
- **基準の矩形**: 対象に座れないとき、または座ると画面からはみ出すときに、対象の代わりに座る矩形。対象のあるモニタの全体かワークエリアで、`--area=`と`--side=`で決める。
- **原点**: 「対象の矩形のどの点に、ゴーストのウインドウのどの点を合わせるか」の組。ゴーストのウインドウの側の点を`--origin=`、対象の矩形の側の点を`--target-origin=`で決める。
- **ずれ**: 合わせた位置からのずれ。`--x=`と`--y=`で決める（右・下が正）。

位置はX軸・Y軸それぞれ次の式で求める。

```
ゴーストのウインドウの左上 = 対象の矩形の点 − ゴーストのウインドウの点 + ずれ
```

ゴーストのウインドウの点は`--origin=`、対象の矩形の点は`--target-origin=`が決める。座る相手が対象のときは対象の矩形、座れないときは基準の矩形である。

決めることとオプションの対応は次のとおり。

| 決めること | オプション |
|---|---|
| どのウインドウに座るか | `--target=` |
| ゴーストのウインドウのどの点を合わせるか | `--origin=` |
| 対象の矩形のどの点に合わせるか | `--target-origin=` |
| そこからどれだけずらすか | `--x=` `--y=` |
| 座れないとき・はみ出すとき、どこへ座るか | `--area=` `--side=` `--margin=` `--noclip` |
| ドラッグで動かせる範囲 | `--xmove` `--ymove` |
| 対象より手前か、奥か | `--zorder=` |
| どのくらいの間隔で追うか | `--interval=` |

## 位置の決まり方

`--interval=`の間隔ごとに、次の順で位置を決める。ただし、対象・対象の矩形・ゴーストのウインドウの矩形・サーフェスの基準位置とお座り位置のどれも前回から変わっていなければ、求め直さない。

1. 対象を探す（`--target=`）。
   - `active`: 前面のウインドウ。座れないウインドウ（下記）が前面のときは、直前に座れたウインドウ。まだ座れたウインドウが無ければ、対象なし。
   - `@文字列`: タイトルに文字列を含むウインドウのうち、座れるもの。複数あれば、Zオーダーで手前にあるもの。
   - `#数値`: ウインドウハンドルが数値（10進）のウインドウ。座れなければ、対象なし。
   - `fix`: 常に対象なし。
2. 座る相手の矩形を決める。対象があって座れるときは対象の矩形。対象なしのときは基準の矩形（`--area=`と`--side=`）。
3. `--origin=`（ゴーストのウインドウの点）と`--target-origin=`（相手の矩形の点）で選んだ2つの点を重ねて、ゴーストのウインドウの左上を求める。そこへ`--x=`と`--y=`を足す。
4. `--xmove`・`--ymove`を指定した方向は、ゴーストのウインドウが前回の配置結果から動かされていれば（ドラッグなど）、その位置を相手の内側へ収めて、動かせる範囲の中の比率として覚える。覚えている比率があれば、3で求めた位置の代わりに、相手の矩形の中のその比率の位置を使う（[ドラッグで動かせる範囲](bang-set-alignmenttodesktop.note.md#ドラッグで動かせる範囲)）。
5. ゴーストのウインドウが画面からはみ出していないかを調べる（見切れ判定）。はみ出していれば、2の相手を基準の矩形に替えて、3〜4をもう一度だけやり直す。やり直したあとは調べない。`--target=fix`・`--noclip`・対象なしのときは、調べない。
6. 求めた位置へゴーストのウインドウを動かし、前後関係（`--zorder=`）を整える。

3の2つの点の選び方とずれは5のやり直しでも同じ値を使う。変わるのは、座る相手の矩形だけである。

## オプション

オプションは`--名前=値`の形で、すべて省略できる。省略したオプションは前回の呼び出しで指定した値ではなく、既定値になる。解釈できないオプションは無視する。

| オプション | 既定 | 内容 |
|---|---|---|
| `--target=` | `active` | 追尾する対象。`active`: 前面のウインドウ / `fix`: 画面（ワークエリア）に固定 / `@文字列`: ウインドウタイトルに文字列を含む（大文字小文字は区別しない）ウインドウ / `#数値`: ウインドウハンドルが数値のウインドウ |
| `--origin=` | `osuwari` | ゴーストのウインドウのどの点を、対象に合わせるか（原点）。`左右.上下`の形で書く（下の「原点の書き方」）。`tl` `tr` `bl` `br`のように、隅を2文字で書くこともできる |
| `--target-origin=` | 省略（自動） | \[SSP 2.9.34\] 対象の矩形のどの点に、ゴーストのウインドウの点を合わせるか。書式は`--origin=`と同じだが、`base`と`osuwari`は書けない（下の「対象の矩形の点」）。省略すると、`--origin=`の点と同じ側（`left`は左端、`right`は右端、`center`・`base`・`osuwari`は中央）になる |
| `--x=` `--y=` | `0` | 原点からのずれ（ピクセル）。`--xmove` `--ymove`を指定した方向では、動かすまでの既定になる |
| `--interval=` | `100` | 位置を調べる間隔（ミリ秒）。10未満は10 |
| `--xmove` `--ymove` | なし | その方向のドラッグ移動を許す（対象の矩形の内側まで）。動かした位置は、動かせる範囲の中の比率で覚える（下の「ドラッグで動かせる範囲」）。指定しない方向は、ドラッグしても座る位置へ戻る。`--xmove=false`のようにも書ける |
| `--noclip` | なし | 見切れ判定をしない |
| `--area=` | `workarea` | 座れないとき・見切れのときの基準。`desktop`: 画面全体 / `workarea`: ワークエリア（タスクバーなどを除いた部分） |
| `--side=` | `center` | 座れないとき・見切れのときの、基準に対する「仮想のウインドウ」の置き場所。`center`: 基準そのもの / `top` `left` `right` `bottom`: 基準の上・左・右・下側に厚さ100ピクセルの仮想のウインドウを置く |
| `--margin=` | `0_0_0_0` | 見切れ判定の余裕（ピクセル）。`左_上_右_下`の順で、空白か`_`で区切る。`0_50_0_100`なら、上へ50・下へ100ピクセルはみ出すまでは見切れとしない |
| `--zorder=` | `front` | 対象のウインドウとの前後関係。`front`: 対象の直上（手前）に表示する / `back`: 対象のすぐ奥（直下）に表示する。対象に座っていない間（座れないとき・`--target=fix`）は何もしない |

- `--origin=`と`--area=`の既定はタグと`descript.txt`では`osuwari`と`workarea`。内蔵SAORIの`osuwari`（Osuwari.dll互換）は原作に合わせて`tl`と`desktop`のままである。\[SSP 2.9.34\] 2.9.33では、タグ・`descript.txt`も`tl`と`desktop`が既定だった。
- 対象に座れないとき（`--target=fix`、対象のウインドウが無いとき、前面のウインドウが座れないものであり、しかも直前に座れたウインドウも無いとき）と、見切れ（そのまま座ると画面からはみ出す）のときは、`--area`と`--side`で決まる基準の矩形を「仮想の対象」として座る。`--target=fix`では見切れ判定は行わない。
- ウインドウの矩形は見た目の枠（Windows 10以降の見えない枠を含まない）で測る。基準とする画面は、対象のウインドウがあるモニタ（対象が無いときはゴーストのあるモニタ。ドラッグ中はカーソルのあるモニタ）。見切れは全モニタを合わせた領域で判定する。
- 最小化・非表示のウインドウ、別の仮想デスクトップのウインドウ、ダイアログなど所有されたウインドウ、SSP自身のウインドウ（`--target=active`のとき）には座れない。`--target=active`のときは、さらに明らかに座るべきでないシェルのウインドウ（デスクトップ、Alt+Tab・タスクビュー、スタート・検索・IMEパネルなどシェルが出すUWPのウインドウ、Windows 8のMetroの全画面ウインドウ）にも座れない。前面がそうしたウインドウのときは、直前に座れたウインドウに座り続ける。`@文字列`・`#数値`で自分で指定したウインドウは、この除外の対象にならない。
- 座っている間、ゴーストは対象のウインドウの上に表示される。osuwariがゴーストを最前面（常に他のウインドウより手前に出る状態）にするのは、対象が最前面のウインドウ（タスクバーなど）のときだけで、そうでなければゴーストは最前面にならない。ただし「常に手前に表示」の設定のゴーストは、その設定により、対象によらず最前面のまま。対象が最前面のウインドウのときも、ゴーストは対象の上に表示される（対象が前面に出るたびに、ゴーストも上へ戻る）。
- `--zorder=back`のときは、ゴーストは対象のウインドウのすぐ奥（Zオーダーで直下）に表示される。対象に隠れる位置から顔をのぞかせる、といった使い方ができる。間に他のアプリのウインドウが入っても、次の位置確認（`--interval=`の間隔）のときにすぐ奥へ戻る。対象が最前面のウインドウ（タスクバーなど）のときは、ゴーストも最前面になり、最前面のウインドウどうしの並びの中で、対象の直下に入る。「常に手前に表示」の設定のゴーストが、最前面でないウインドウの奥に座るときは、その設定を優先して最前面のままになる（奥の指定は効かない）。
- タスクバーの直上に座るだけ（ウインドウには追従しない）なら、`--target=fix`で画面に固定し、ワークエリアの下端を使う（例: `--target=fix,--origin=bl,--area=workarea,--side=center`。右端なら`--origin=br`）。ワークエリアはタスクバーなどを除いた部分なので、タスクバーが画面の下にあるときだけ、その直上に座ることになる。タスクバーが画面の上・左右にあるときは、画面の下端（ワークエリアの下端）に座る。タスクバーを自動的に隠す設定のときは、ワークエリアが画面全体になるので、画面の下端に座る。
- 他のアライン（`top` `bottom` `left` `right` `free`）を指定する、シェルを変更する、などでosuwariは止まる。`default`は、ゴーストのデフォルト設定（`descript.txt`。後述）へ戻す。ウインドウモードの間は止まり、通常のモードへ戻ると再開する。
- 座っている間の位置は立ち位置として保存しない。
- sticky windowで連動している窓のうち、親でない側（連動の子）は、親に従うためosuwariを指定しても効かない。親が座ると子は一緒に動く。
- `\0`と`\1`はそれぞれ別に指定できる。ただし、ゴーストのウインドウの前後関係はゴースト単位でひとつなので、複数のキャラクターが座るときは、番号の小さい方の対象で決まる。

## 原点の書き方 \[SSP 2.9.34\]

`--origin=`は、ゴーストのウインドウの上の点を、対象の矩形の上の点へ合わせる。`左右.上下`の形で、`.`の前がX軸、後ろがY軸。それぞれ次の語を書ける（大文字小文字は区別しない）。

| 語 | ゴーストのウインドウの点 | 対象の矩形の点（`--target-origin=`を省略したとき） |
|---|---|---|
| `left`（Xのとき）/ `top`（Yのとき） | 左端 / 上端 | 左端 / 上端 |
| `right`（Xのとき）/ `bottom`（Yのとき） | 右端 / 下端 | 右端 / 下端 |
| `center` | 中央 | 中央 |
| `base` | サーフェスの基準位置（`point.basepos.x`・`point.basepos.y`。既定は足元の中央） | 中央 |
| `osuwari` | サーフェスのお座り位置（`point.osuwaripos.x`・`point.osuwaripos.y`。既定は`base`と同じ） | 中央 |

- `base`と`osuwari`は`.`を付けずに1語だけ書くと、X軸・Y軸の両方になる（`--origin=osuwari`は`osuwari.osuwari`）。それ以外の語を1語だけ書くと、X軸だけの指定で、Y軸は`top`になる。
- `tl`は`left.top`、`tr`は`right.top`、`bl`は`left.bottom`、`br`は`right.bottom`と同じ。
- 解釈できない書き方は無視する（原点は変わらない）。
- 対象の矩形側に`base`と`osuwari`は無いので、`--target-origin=`を省略したときは中央を使う。たとえば既定の`--origin=osuwari`はゴーストのお座り位置が対象の矩形の中央に来る。座る位置は`--x=`と`--y=`でずらすか、`--target-origin=`で対象側の点を替える。
- 例: `--origin=center.bottom`は、ゴーストの中央（X）と下端（Y）を、対象の中央（X）と下端（Y）へ合わせる。`--origin=right.osuwari`は、ゴーストの右端（X）と`point.osuwaripos.y`（Y）を、対象の右端（X）と中央（Y）へ合わせる。

## 対象の矩形の点 \[SSP 2.9.34\]

`--target-origin=`は、ゴーストのウインドウの点を重ねる、対象の矩形の側の点を決める。書式は`--origin=`と同じ（`左右.上下`・`tl` `tr` `bl` `br`・1語）で、書ける語は`left` `right` `top` `bottom` `center`だけである。対象の矩形に`base`と`osuwari`は無いので、書くと解釈できない書き方として無視する。

- 省略すると、`--origin=`の点と同じ側になる。`left`・`top`は左端・上端、`right`・`bottom`は右端・下端、`center`・`base`・`osuwari`は中央である（上の表の右の列）。
- 1語だけ書くと、X軸だけの指定で、Y軸は`top`になる。`--target-origin=center`は`center.top`（対象の上端の中央）である。
- 解釈できない書き方は無視する（対象の矩形の点は変わらない）。
- 座る相手が基準の矩形（座れないとき）のときは、基準の矩形（仮想のウインドウを含む）の点になる。
- 例: `--origin=osuwari --target-origin=center.top`は、サーフェスのお座り位置を、対象の上端の中央へ合わせる。`--origin=center.bottom --target-origin=center.top`は、ゴーストの中央（X）と下端（Y）を、対象の中央（X）と上端（Y）へ合わせる。ゴーストの足元が対象の上端に乗り、ゴーストの高さによらない。
- 内蔵SAORIの`osuwari`（Osuwari.dll互換）には、これに当たる引数が無い。従来どおり、ゴーストの隅と対象の同じ隅を合わせる。

## サーフェスのお座り位置 \[SSP 2.9.34\]

シェルの`surfaces.txt`のsurfaceブレスに、`point.osuwaripos.x`・`point.osuwaripos.y`でお座り位置を指定できる（[point.osuwaripos.x](../../../descript/shell-surfaces/surface-brace/point.osuwaripos.x.md)・[point.osuwaripos.y](../../../descript/shell-surfaces/surface-brace/point.osuwaripos.y.md)）。`--origin=`の`osuwari`が使う点で、書かなければ`point.basepos.x`・`point.basepos.y`（書いていなければその既定）と同じ。

たとえば、幅200・高さ300のサーフェスで、腰の位置にお座り位置を置くなら、次のように書く。

```
surface0
{
point.osuwaripos.x,100
point.osuwaripos.y,250
}
```

この位置はサーフェスの左上から測ったピクセルで、サーフェスの拡大縮小に合わせて拡大縮小される。足元の基準位置（`point.basepos`。書かなければ下端の中央(100,300)）とは別の点で、`--origin=base`は基準位置、`--origin=osuwari`はお座り位置を使う。

## 位置合わせの例

上のサーフェスが左上(400,400)・右下(1000,900)のウインドウに座る例を示す。`--origin=osuwari --target-origin=center.top`は、ゴーストのお座り位置を、対象の上端の中央に重ねる。

![--origin=osuwari --target-origin=center.top で座ったときの、ゴーストのウインドウと対象の位置関係](../../../assets/image/osuwari-origin.svg)

対象の上端の中央(700,400)にお座り位置(100,250)が重なるので、ゴーストの左上は(700−100,400−250)=(600,150)になる。足元の基準位置（既定は下端の中央）は、お座り位置の50ピクセル下の(700,450)で、ウインドウの上端より内側に入る。ゴーストは対象の手前に表示されるので、ウインドウの縁に腰かけた形になる。

- サーフェスごとに`point.osuwaripos`を書いておけば、サーフェスを切り替えたときも、お座り位置が縁に乗るように座り直す。
- `--target-origin=`を省略すると、お座り位置は対象の中央に重なる。縁に座らせたいときは、`--target-origin=center.top`のように対象側の点を指定する。
- お座り位置を使わず、ゴーストの隅や辺で合わせてもよい。`--origin=center.bottom --target-origin=center.top`は、ゴーストの下端の中央を対象の上端の中央に合わせる（足元が乗る）。
- `--target-origin=`を省略すると、対象側の点は常にゴースト側と同じ側になるので、下端を上端に合わせる組み合わせは書けない。その場合は、`--origin=tr --y=-300`のように上端どうしを合わせてずらす。このずれはゴーストの高さに合わせた値なので、高さが変わると足元がずれる。

## 座れないときとはみ出すとき

対象に座れないときと、座るとはみ出すときは、対象の代わりに基準の矩形へ座る。基準の矩形は次の順に作る。

1. `--area=`で、対象のあるモニタの全体（`desktop`）か、ワークエリア（`workarea`）かを選ぶ。対象が無いときは、ゴーストのウインドウのあるモニタ（ドラッグ中はカーソルのあるモニタ）を使う。
2. `--side=`で、1をそのまま使う（`center`）か、その外側に置いた仮想のウインドウを使う（`top` `left` `right` `bottom`）かを選ぶ。仮想のウインドウは基準の辺と同じ長さで、厚さは100ピクセルである。

![--side=が作る仮想のウインドウと、基準の矩形の位置関係](../../../assets/image/osuwari-side.svg)

`bottom`を選ぶと、仮想のウインドウの上端が基準の下端に重なる。そこへ`--origin=osuwari --target-origin=center.top`と合わせれば、お座り位置が基準の下端の中央に乗る（ワークエリアなら、タスクバーの上の縁に腰かける）。`--origin=center.bottom --target-origin=center.top`なら、ゴーストの下端が乗り、足元が基準の下端に立つ。

基準の矩形へ座るときも、`--origin=`と`--target-origin=`と`--x=` `--y=`は、対象に座るときと同じように使われる。

!!! note "注"
    `--origin=osuwari --target-origin=center.top`を`--side=center`（既定）のままにすると、基準の矩形へ落ちたときに、基準（ワークエリア全体）の上端の中央に座る。お座り位置(100,250)が(960,0)に重なるので、ゴーストの左上は(860,-250)になり、ほとんどが画面の外へ出る。基準の矩形へ落ちたあとは見切れ判定をしないので、引き戻されない。画面の下端に座らせたいときは、`--side=bottom`と組み合わせる。

**見切れ判定**は、ゴーストのウインドウ全体（透明な部分を含む）が、全モニタを囲む矩形に収まっているかを見る。

- `--margin=`は、その矩形を外へ広げる量である。`--margin=0_0_100_0`なら、右へ100ピクセルはみ出すまでは見切れとしない。サーフェスの透明な余白が画面の外へ出るだけで見切れになるときに使う。
- `--noclip`は、見切れ判定そのものをしない。対象の位置によっては、ゴーストが画面の外へ出たままになる。
- `--target=fix`のときと、対象なしのときは、見切れ判定をしない（もともと基準の矩形に座っている）。

## ドラッグで動かせる範囲

既定ではゴーストのウインドウをドラッグしても、座る位置から動かせない。`--xmove`は横方向、`--ymove`は縦方向のドラッグを許す。指定しなかった方向は動かしても座る位置へ戻る。

動かせるのは、座る相手の矩形の内側だけである。

- `--xmove`: ゴーストのウインドウの左端が相手の左端以上、右端が相手の右端以下。
- `--ymove`: ゴーストのウインドウの上端が相手の上端以上、下端が相手の下端以下。

座る相手は、対象に座っているときは対象、座っていないとき（`--target=fix`・基準の矩形へ落ちたとき）は基準の矩形（仮想のウインドウを含む）である。たとえば`--target=fix --origin=bl --xmove`はワークエリアの下端に立って、横方向にだけ動かせる。

動かした位置は動かせる範囲の中の比率として、方向ごとに覚える。比率0はゴーストのウインドウの左端（上端）が相手の左端（上端）に重なる位置、比率1は右端（下端）が相手の右端（下端）に重なる位置である。

- 動かすまでは、`--origin=` `--target-origin=` `--x=` `--y=`が決めた位置に座る。これらは座るときの既定である。
- 一度動かすと、その方向は比率が優先され、`--origin=`などは使われない。相手の大きさやゴーストのウインドウの大きさが変わっても、同じ比率の位置に座る。対象を替えたときや、サーフェスを切り替えたときも同じである。
- 比率を更新するのは、ゴーストのウインドウが前回の配置結果から動かされたとき（ドラッグや`\![move]`）だけである。対象が動いたり、大きさが変わったりしただけでは、更新しない。
- 動かせない方向はこれまでどおり、原点・対象側の点・ずれが決める。
- `osuwari`を指定し直すと、覚えた比率は消え、既定に戻る。
- 動かせる範囲は相手の内側だけなので、一度動かすと、相手の外へずらした位置（対象の上端に腰かける位置など）には戻らない。その位置へ戻すには、`osuwari`を指定し直す。
- ゴーストのウインドウが相手より大きいとき（動かせる範囲が0以下）は、比率が決まらない。動かしても比率を覚えず、覚えている比率があれば、相手の左端（上端）にそろえて座る。まだ動かしていなければ、既定の位置のままである。

たとえば、対象が左上(300,400)・右下(1100,1000)で、ゴーストのウインドウが幅200・高さ300、`--origin=tl --xmove`のとき、最初の左上は(300,400)である。

- ドラッグで左端を600へ動かすと（範囲は300から900。その真ん中）、比率は0.5になる。
- 対象の幅が600（左上(300,400)・右下(900,1000)）になると、範囲は300から700になり、左端は500になる。
- 別のウインドウ（左上(1000,100)・右下(1400,800)）が前面になると、範囲は1000から1200になり、左端は1100になる。

## 前後関係

座っている間、ゴーストのウインドウは対象との前後関係を保つ。`--zorder=`で、対象より手前に出るか、すぐ奥に入るかを選ぶ。位置の計算には関係しない。

![--zorder=front と --zorder=back での、ゴーストのウインドウと対象の前後関係](../../../assets/image/osuwari-zorder.svg)

- `front`: ゴーストが対象より下にいるときだけ、対象の直上へ移す。すでに対象より上にいるときは動かさない（別のウインドウが間にあっても同じ。同じウインドウに座る別のゴーストと、並び順を奪い合わないため）。
- `back`: 対象のすぐ奥（直下）を保つ。間に他のアプリの見えるウインドウが入ったら、次の位置確認（`--interval=`の間隔）で直下へ戻す。

最前面のウインドウ（タスクバーなど）が対象のときと、「常に手前に表示」の設定のゴーストについては、「オプション」の補足を参照。

## 数値例

次の条件で、ゴーストのウインドウの左上がどこになるかを示す。

- ゴーストのウインドウ: 幅200・高さ300。サーフェスの基準位置は既定の足元の中央(100,300)。お座り位置は`surfaces.txt`に`point.osuwaripos.x,100`・`point.osuwaripos.y,250`と書いた(100,250)。
- 画面: 1920×1080。ワークエリアは1920×1040（タスクバーが下にあり、高さ40）。
- 対象: 特記のない限り、左上(400,400)・右下(1000,900)。

`--origin=`と`--area=`を省略した指定の値はSSP 2.9.34以降の既定（`osuwari`と`workarea`）で求めたものである。2.9.33は既定が`tl`と`desktop`なので、結果が異なる。

| 指定 | 左上 | 内容 |
|---|---|---|
| `--origin=osuwari`（既定） | (600,400) | お座り位置(100,250)が、対象の中央(700,650)に重なる。 |
| `--origin=osuwari --target-origin=center.top` | (600,150) | お座り位置が、対象の上端の中央(700,400)に重なる。ウインドウの縁に腰かける（上の図）。 |
| `--origin=tr --x=-20 --y=-300` | (780,100) | 右上を対象の右上へ合わせ、左へ20・上へ300。下端(400)が対象の上端に重なり、ウインドウの上端に立つ。 |
| `--origin=bl` | (400,600) | 左下を対象の左下へ合わせる。下端(900)が対象の下端に重なる。 |
| `--origin=center.bottom --target-origin=center.top` | (600,100) | ゴーストの下端中央を、対象の上端中央(700,400)へ合わせる。ゴーストの高さによらず、窓の上端に立つ。 |
| `--target=fix --origin=osuwari --target-origin=center.top --side=bottom` | (860,790) | ワークエリアの下側の仮想ウインドウの上端中央(960,1040)に、お座り位置を重ねる。ワークエリアの下端の縁に腰かける。 |
| `--target=fix --origin=center.bottom --target-origin=center.top --side=bottom` | (860,740) | 同じ点に、ゴーストの下端中央を合わせる。ワークエリアの下端に立つ。 |
| 3行目の指定で、対象が最大化（左上(0,0)・右下(1920,1040)）。`--side=bottom`を加える | (1700,740) | 上端が画面の外(-300)になるので見切れ。ワークエリアの下側の仮想ウインドウへ落ちて、同じ`--origin=` `--x=` `--y=`で座る。下端は1040（ワークエリアの下端）。 |
| 上の行から`--side=bottom`を除く | (1700,-300) | ワークエリアそのものへ落ちる。見切れ判定はしないので、画面の外に座る。 |
| `--target=fix --origin=bl` | (0,740) | ワークエリアの左下に立つ。`--origin=br`なら(1720,740)。 |
| `--target=fix` | (860,270) | お座り位置が、ワークエリアの中央(960,520)に重なる。 |
| 対象が(1500,400)-(2000,900)。`--origin=tr --y=-300 --side=bottom` | (1720,740) | 右端2000が画面の右端1920を超えるので見切れ。ワークエリアの下側の仮想ウインドウへ落ちる。 |
| 上の行に`--margin=0_0_100_0`または`--noclip`を加える | (1800,100) | 右へ100ピクセルのはみ出しを許す（または判定しない）ので、対象に座ったままになる。 |

## descript.txtに書く

ゴースト・シェルの`descript.txt`の`seriko.alignmenttodesktop`（`sakura.`・`kero.`・`char*.`の付いたものも）にも、値として`osuwari`を書ける。値の後ろに、タグと同じ`--`オプションをカンマで区切って並べる（[※表示位置情報](../../../descript/shell/descript-txt/note-1.md#補足)）。

```
sakura.seriko.alignmenttodesktop,osuwari,--target=active,--target-origin=center.top,--xmove,--area=workarea,--side=bottom
```

- 優先順位は他の値と同じ（ゴースト側全体＜ゴースト側スコープ個別＜シェル側全体＜シェル側スコープ個別）。
- ゴーストの起動時・シェルの切り替え時に、その設定で追尾を始める。
- `\![set,alignmenttodesktop,default]`と、内蔵SAORIの`osuwari`の`STOP`は、`descript.txt`の設定へ戻す。`descript.txt`がosuwariなら、osuwariに座り直す。
- 解釈できないオプションは、エラーログに警告を出して無視する。

## 内蔵SAORIとの関係

内蔵SAORIの`osuwari`（Osuwari.dll互換）も同じ処理を行う。ただし、SAORIの`START`は原作に合わせて、7つめ以降の引数を省略すると前回の値を引き継ぐ（[互換モジュール](../../../spec/saori-ex/compat.md)）。

### 使用例

```sakurascript
\0\![set,alignmenttodesktop,osuwari,--target=active,--target-origin=center.top,--xmove,--area=workarea,--side=bottom]前面のウインドウの上端の中央に腰かける（横にだけ動かせる）。座れないときは、ワークエリアの下端に座る。\![set,alignmenttodesktop,default]
```

```sakurascript
\0\![set,alignmenttodesktop,osuwari,--target=active,--origin=tr,--x=-20,--y=-90,--xmove,--area=workarea,--side=bottom]前面のウインドウの右上に座る（横にだけ動かせる）。座れないときはワークエリアの下端に座る。\![set,alignmenttodesktop,default]
```

```sakurascript
\0\![set,alignmenttodesktop,osuwari,--target=fix,--origin=br,--area=workarea,--side=center]ウインドウには追従せず、タスクバーの直上の右端に座る。\![set,alignmenttodesktop,default]
```

```sakurascript
\0\![set,alignmenttodesktop,osuwari,--target=active,--target-origin=center.top,--area=workarea,--side=bottom,--zorder=back]前面のウインドウの上端の中央に、そのウインドウのすぐ奥から腰かける。上半身が窓の上にのぞく。\![set,alignmenttodesktop,default]
```

```sakurascript
\0\![set,alignmenttodesktop,osuwari,--target=active,--origin=center.bottom,--target-origin=center.top,--area=workarea,--side=bottom]前面のウインドウの上端の中央に、足元を乗せて立つ。ウインドウが上に寄っていて座れないときは、ワークエリアの下端に立つ。\![set,alignmenttodesktop,default]
```

### 関連項目

- [descript/shell-surfaces/surface-brace/point.osuwaripos.x.md](descript/shell-surfaces/surface-brace/point.osuwaripos.x.md)
- [descript/shell-surfaces/surface-brace/point.osuwaripos.y.md](descript/shell-surfaces/surface-brace/point.osuwaripos.y.md)
- [descript/shell/descript-txt/note-1.md](descript/shell/descript-txt/note-1.md)
- [spec/saori-ex/compat.md](spec/saori-ex/compat.md)

- 目次: list/sakura-script/surface/index.md

---

