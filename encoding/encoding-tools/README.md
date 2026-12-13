# 文字コード リファレンス再生成ツール

このツールは、一次情報（WHATWG Encoding Standard の索引、Unicode Consortium の対応表、RFC 20、RFC 3629）から、人間用リファレンス（`../encoding-reference/`）と Muse 用スキル（`../encoding-skill/`）の両成果物を1回の実行で全部再生成する統合ツールです。対応表は一次情報から機械的に生成します。手で書き換えません。

出典と正本は方式ごとに次のとおりです。

- ASCII: RFC 20 https://www.rfc-editor.org/rfc/rfc20.txt の表と本文
- Shift_JIS: WHATWG Encoding Standard https://encoding.spec.whatwg.org/ の Shift_JIS 復号器（12.3.1 節）と索引 jis0208（`indexes.json`）
- EUC-JP: WHATWG Encoding Standard の EUC-JP 復号器（12.1.1 節）と索引 jis0208・jis0212
- UTF-8: RFC 3629 https://www.rfc-editor.org/rfc/rfc3629.txt の第3節の表と第4節の ABNF
- 表間の違いの比較に使う表: Unicode Consortium の対応表 https://www.unicode.org/Public/MAPPINGS/ 配下の CP932.TXT、SHIFTJIS.TXT、JIS0201.TXT、JIS0208.TXT、JIS0212.TXT

権利関係の詳細は `../LICENSES.md` を参照してください。

## 必要なもの

- Python 3.9 以上（標準ライブラリのみで、追加のインストールは不要です。`--fetch` を使う場合だけネットワーク接続が必要です）

## 使い方

入力は `--source-dir` で指定します（一次情報のファイルを置いたフォルダです）。出力先は `--out-html` と `--out-skill` で指定します（省略時はこのツールの親フォルダにある `encoding-reference/` と `encoding-skill/` です）。作業ディレクトリはこの一式の置き場 (`encoding/`) を前提にした例を示します。

### 例1: 一次情報を取得しながら再生成する（推奨）

```sh
python3 encoding-tools/build_encoding.py --source-dir ../encoding-src --fetch
```

不足している一次情報ファイルは、正本 URL から取得して `--source-dir` のフォルダへ置きます。取得済みのファイルは再取得しません。

### 例2: 取得済みの一次情報から再生成する

```sh
python3 encoding-tools/build_encoding.py --source-dir ../encoding-src \
  --out-html ../encoding-reference --out-skill ../encoding-skill
```

## オプション

- `--source-dir DIR`: 一次情報のファイルを置いたフォルダ（必須です）。必要なファイルは下記の「入力ファイル一覧」のとおりです。
- `--fetch`: 不足する入力ファイルを正本 URL から取得します。
- `--out-html DIR`: HTML リファレンスの出力先フォルダ。
- `--out-skill DIR`: スキルの出力先フォルダ。
- `--date YYYY-MM-DD`: 生成日（成果物に表示されます）。省略時は実行日です。
- `--stats-out PATH`: 統計（項目数、分類別件数、検証結果など）を JSON で書き出します。省略時は標準出力に表示するだけです。
- `--force`: 出力先フォルダに生成物以外のファイルがある場合でも、生成物の上書きを続けます。省略時は想定外のファイルがあると止まります（誤って別のフォルダを出力先に指定した事故を防ぐためです）。再生成時は、出力先に前回の生成物だけがある状態で実行してください。

## 入力ファイル一覧

| ファイル | 資料 | 役割 |
|---|---|---|
| `indexes.json` | WHATWG Encoding Standard の索引ファイル | 索引 jis0208（11280件）と jis0212（8836件）の配列。Shift_JIS と EUC-JP の対応表の正本データです |
| `encoding-spec.html` | WHATWG Encoding Standard の本文 | 復号器の節（`shift_jis-decoder`、`euc-jp-decoder`、`utf-8-decoder`）が存在することの確認に使います。規則の項目が引用する節です |
| `CP932.TXT` | Unicode 配布のベンダー対応表（Windows CP932） | Shift_JIS との比較（表間の違い）に使います |
| `SHIFTJIS.TXT` | Unicode 配布の旧 Shift_JIS 対応表 | Shift_JIS との比較（表間の違い）に使います |
| `JIS0201.TXT` | Unicode 配布の JIS X 0201 対応表 | ASCII との比較、および EUC-JP 再構成表の半角カタカナと 1バイト範囲に使います |
| `JIS0208.TXT` | Unicode 配布の JIS X 0208 対応表 | EUC-JP 再構成表（2バイト範囲）に使います |
| `JIS0212.TXT` | Unicode 配布の JIS X 0212 対応表 | EUC-JP 再構成表（3バイト範囲）に使います |
| `rfc20.txt` | RFC 20 | ASCII の正本。表を機械的に解析します |
| `rfc3629.txt` | RFC 3629 | UTF-8 の正本。第3節の表と第4節の ABNF を機械的に解析します |

正本 URL は次のとおりです。`--fetch` はこの一覧の URL から取得します。

- `indexes.json`: https://encoding.spec.whatwg.org/indexes.json
- `encoding-spec.html`: https://encoding.spec.whatwg.org/
- `CP932.TXT`: https://www.unicode.org/Public/MAPPINGS/VENDORS/MICSFT/WINDOWS/CP932.TXT
- `SHIFTJIS.TXT`: https://www.unicode.org/Public/MAPPINGS/OBSOLETE/EASTASIA/JIS/SHIFTJIS.TXT
- `JIS0201.TXT`、`JIS0208.TXT`、`JIS0212.TXT`: https://www.unicode.org/Public/MAPPINGS/OBSOLETE/EASTASIA/JIS/ 配下
- `rfc20.txt`: https://www.rfc-editor.org/rfc/rfc20.txt
- `rfc3629.txt`: https://www.rfc-editor.org/rfc/rfc3629.txt

## 検証

ツールは生成のたびに、できた成果物を機械的に確認し、結果を `PASS` / `FAIL` で表示します。1件でも `FAIL` があれば終了コード 1 で終わります（成果物自体は検査用に書き出されたままになります）。

- 項目ファイル数と項目総数、分類ごとの件数が、入り口ページ・分類ページ・スキル同梱ファイルと一致すること（方式ごと、全体の合計を含む）
- 全項目索引（`all-items.html`）が各項目をちょうど1回ずつ載せていること
- 生成された HTML 内の内部リンクがすべて実在ファイルへ解決できること（スキルと一式の案内文書へのリンクを含む）
- 生成物に、ホームフォルダ配下や一時フォルダ配下を示すローカル環境の絶対パス表記が含まれていないこと
- WHATWG 仕様本文がある場合は、Shift_JIS・EUC-JP・UTF-8 復号器の節が存在すること

## 項目の数え方

項目化の規則は機械的なものです。入力ファイルが変われば、規則に従って項目数が変わります。

- 対応表（ASCII、Shift_JIS、EUC-JP）: バイト列ごとに1項目です。Shift_JIS は WHATWG 復号器（12.3.1 節）の手順で再構成し（1バイト範囲、半角カタカナ、2バイトのポインタ計算、EUDC 範囲、索引 jis0208 の参照）、EUC-JP は復号器（12.1.1 節）の手順で再構成します（1バイト、0x8E の半角カタカナ、2バイトの JIS X 0208、0x8F で始まる3バイトの JIS X 0212）。ASCII は RFC 20 の表の128セルを機械的に解析します。
- 規則: 道具の中に、節番号付きで定義した項目です（各方式の復号器・符号器の範囲と誤り処理、ラベル、UTF-8 の禁止事項など）。
- 範囲表（UTF-8）: RFC 3629 第3節の表の4行を機械的に解析し、1行を1項目とします。
- ABNF（UTF-8）: RFC 3629 第4節の7つの生成を機械的に解析し、1生成を1項目とします。
- 表間の違い（コードポイントの不一致）: 正本と比較表の両方に対応がありコードポイントが食い違うバイト列を、1バイト列につき1項目とします。
- 表間の違い（片側のみの対応）: 一方にのみ対応があるバイト列を、1バイトは連続範囲単位、2バイト以上は（区分、先行バイト）単位にまとめて1項目とします。Shift_JIS と CP932.TXT の比較は、コードポイントの不一致の件数と片側のみの内訳を示す1項目にまとめます。
- 文字の表示: コードポイントから機械的に表示します。制御文字（U+0000–U+001F、U+007F–U+009F）と私用領域（U+E000–U+F8FF）の文字は表示しません。

現在の項目数は、ASCII 132 項目（対応表 128、規則 2、表間の違い 2）、Shift_JIS 9834 項目（対応表 9796、規則 10、表間の違い 28）、EUC-JP 13618 項目（対応表 13594、規則 7、表間の違い 17）、UTF-8 17 項目（範囲表 4、規則 13）で、合計 23601 項目です。再生成のたびに件数は再計算されます。

取り込み範囲の詳細（どの方式のどの範囲を取り込み、どれを除外したか）は `../README.md` の「取り込み範囲と除外範囲」を参照してください。

## 成果物の構成

- 人間用リファレンス: `index.html`（入り口）、方式ごとのサブフォルダ（`ascii/`、`shift_jis/`、`euc-jp/`、`utf-8/`。各フォルダに `index.html`、`all-items.html`、`item/`、`category/`、`assets/`、`README.md`）
- スキル: `SKILL.md`、`skill.yaml`、`reference/`（方式・分類別の Markdown と `INDEX.md`）

## 入力の場所について

このスクリプト内にローカル環境の固定パスは置いていません。入力フォルダと出力先は上記の引数でその都度指定します。`--fetch` が取得する正本 URL はこのスクリプト内の `FETCH_URLS` に置いています。一式の `../README.md` と `../LICENSES.md` はツールでは再生成しません。

## 再生成後に確認すること

一次情報が更新された後に再生成した場合は、`../README.md` の項目数・内訳・取得日と新しい生成結果が一致しているかを確認し、必要なら更新してください。あわせて、WHATWG の復号器の節構成や Unicode 対応表の版が変わっていないか、`../LICENSES.md` の確認日と根拠が新しい版にも当てはまるかを確認してください（`../LICENSES.md` の「確認できなかった点」を参照）。
