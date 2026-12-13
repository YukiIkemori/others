# アルゼンチン｜ブエノスアイレス・イグアス・パタゴニア周遊の編集用調査パック

**調査基準 2026-12-12 UTC**　LatamVela英語版向けの判断資料。記事原稿・予約情報ではない。時刻は現地時刻。旅行日指定なし。標準の想定は南半球の夏（12～2月）、外国在住の一般料金の成人2人、個室1室、レンタカーなし、ブエノスアイレス往復。BA＝Buenos Aires。AR・BR＝アルゼンチン側・ブラジル側。金額は現地通貨で、ドル記号だけのAR国内掲示はARSとして扱う。

## 1　予約を左右する問い

1. 10日で何を削るか。BAで国内線の間に一晩置くと、滝と氷河に丸一日ずつ残るか。
2. 見たいのは氷河の正面、Fitz Roy、海峡のどれか。限られた日数で二つ選ぶなら空路を増やす価値があるか。
3. 予約画面の「Buenos Aires」はどの空港か。滝の町から南へ直行できると仮定せず、帰国便の前夜を守れるか。
4. 滝のどの歩道が使えるか。公園全体・各回廊・列車・両岸を混同していないか。越境に値する条件は何か。
5. 南部と北部で同じ公園の券は使えるか。1日券、2日目割引、複数日券のどれを、どの入口で使うか。
6. どこで食べて眠るか。何泊が各予約に必要か。2人で分ける費用・人数倍する費用・未見積もりを分けられるか。

### 読み合わせた基準

- [LatamVela main](https://github.com/YukiIkemori/latamvela/tree/64ebef8633b4342c9ff1a9419fabfdbc6c79f70f) の `64ebef8633b4342c9ff1a9419fabfdbc6c79f70f` を参照。手元は `5230b58`。リモートを読み取りで照会し、上記コミットの AGENTS.md、CLAUDE.md、docs/english-edition-rules.md、docs/expansion-2026-12.md、docs/editions/argentina.md、AR・BRの公開台帳および参照ガイドを照合した。該当ファイルの内容は手元と一致。
- 引継書 `latamvela-remaining-handover.md` §2-1、§3、[AsiaVelaの索引](https://github.com/YukiIkemori/mononippon/blob/main/asiavela/docs/research/next-2026-11/README.md)・[調査様式](https://github.com/YukiIkemori/mononippon/blob/main/asiavela/docs/runbooks/sea-rail-briefs/research.md)（手元のmain `528797e`）。編集判断はLatamVela優先。既存ガイドは比較材料。実用情報は下の一次資料で別途判定。
- 想定する検索は「アルゼンチン10日間で滝と氷河」「2週間でFitz Royまで」「IguazúからEl Calafateへの移動」「滝の両岸は別日か」「夏以外のハイキング」。検索実績の計測値はない。候補slugは `argentina-iguazu-patagonia`。現行の `argentina-10-days` と `argentina-7-days` はメンドーサ行き。新企画の判断軸は四つの国内線区間と、天候に左右される二つの公園に何日配るか。国境周遊そのものは引継書§2-3の別企画へ。

## 2　日数選択と発着地

**主案は14日13泊、アルゼンチン国内完結。** 南部を「氷河はEl Calafate、山はEl Chaltén」と分け、1回の南部往復にまとめる。10日なら氷河だけ残す。ブラジルは追加条件を満たす読者の別日。以降の日割り・余裕時間・順序は編集上の案で、販売済みの接続や出発時刻を表すものではない。

|案|宿泊順（数字は泊数）|行程の成立条件・弱点|
|---|---|---|
|10日9泊・短縮|BA 2 → Puerto Iguazú 2 → BA 1 → El Calafate 3 → BA 1|全4区間をBA往復で検索。滝はAR側1日、氷河の翌日は予備。登山・越境なし。滝の予備なし|
|12日11泊・両岸|BA 3 → Puerto Iguazú 3 → BA 1 → El Calafate 3 → BA 1|越境に丸1日を確保。BR入国資格・保険・勧告・AR再入国を先に確認。不可ならAR側の第2日か休養|
|14日13泊・主案|BA 3 → Puerto Iguazú 2 → BA 1 → El Calafate 2 → El Chaltén 3 → El Calafate 1 → BA 1|氷河1日＋山2日。山は入替可。氷河の順延には山を1日削る判断が必要|
|15日14泊・両岸＋山|主案のPuerto Iguazúだけ3泊。以後1日ずつ繰下げ|宿泊ごとに3・3・1・2・3・1・1泊。帰国前夜も維持。越境を止めればこの1日が滝の予備|
|11日10泊・海峡|BA 3 → Puerto Iguazú 2 → BA 1 → Ushuaia 3 → BA 1|氷河・山に代えて公園と水路。船欠航の影響あり。FTEとUSH間の便を前提にしない|

### 主案の日割りと代替動線

|日|朝 → 午後 → 夜（各行末が宿泊地）|崩れたときの判断・根拠|
|---|---|---|
|1|EZE着想定 → 入国・荷物 → Tienda LeónでTerminal Pellegrini → 宿まで別移動。San Telmo泊|到着日に国内線を置かない。遅着なら宿の送迎やチェックイン期限を確認。A03、A12、E01～07|
|2|San Telmo → Plaza de MayoでCabildo、カテドラル、Casa Rosadaの外観 → 水～日なら11時以降Museo Casa Rosada → Avenida de Mayoで昼食・散歩。BA泊|月火を含め屋外コース単独で成立。A20～21、F01～02、F08|
|3|昼間にParque Lezama → Defensa沿いにPlaza Dorrego → Humberto IからMercado de San Telmo周辺へ。翌便・送迎を再確認。BA泊|D2と入替可。館内必須としない。長距離到着の遅れはここで吸収。A24、E19|
|4|宿 → Pellegrini → AEP想定 → IGR → 宿送迎 → Puerto Iguazú泊|空港がEZEならA12に交換。到着日に指定券を置かない。A01、A13～17、A26|
|5|宿 → AR園。午前に上回廊、昼休憩、午後早めに下回廊 → 町で夕食。Puerto Iguazú泊|I01～15、F03～04。Gargantaなしでも独立した見学日。下記の動線参照|
|6|宿 → IGR → AEPまたはEZE → 市内。BA泊|FTE便に接続させない。A05、A10～13。欠航ならD7の便・D8の氷河送迎に直ちに連絡|
|7|宿 → BA実発空港 → FTE → 到着ロビーから宿へ。El Calafate泊|A02、A18～19、A23、A25。飛行だけで3時間強が目安。氷河観光・長距離バスは翌日以降|
|8|宿9時頃 → RP11、Río Mitre入口 → Perito Moreno展望回廊、昼食 → 17時頃町へ。El Calafate泊|G01～06。船も氷上歩行も主案外。閉鎖時は町で待機、D9を氷河日にできるならバスをD10へ|
|9|町のターミナル → CAL-TURの8時例、約3時間 → El Chalténターミナル → 宿・案内所・翌日の携行食手配。El Chaltén泊|G09～14。町で過ごしこの日は有料道に入らない。氷河順延時は予定の3泊を2泊に|
|10|天候が許し同行者・体力がそろう日。村からFitz Roy方面 → Poincenot先の急登前に続行判断 → Laguna de los Tres往復。El Chaltén泊|G15～21。8～9時間＋休憩を日照内に確保。午後にバス予約なし。山が見えなければD11と交換|
|11|村からLaguna Torre往復、または案内所で通行を確認してMirador de los Cóndoresの短縮歩行。El Chaltén泊|歩行時間は前者で片道3～4時間。悪天候なら両方見送り。北部1日だけの場合は券を見直す|
|12|町のターミナル → CAL-TUR 08:00または13:30発の例 → El Calafateの町まで戻る。El Calafate泊|G09～13。FTEで途中下車して同日搭乗する前提にしない。道路通行止めなら宿と航空会社に連絡|
|13|宿 → FTE → BA実着空港 → 市内。BA泊|帰国便に備え、選べるなら早い便を優先。最終夜を山側に振り替えない|
|14|宿 → 国際線の実発空港（EZE想定）→ 出国|泊なし。遅延余裕は下記。便が早朝なら前日の到着・宿位置を再設計|

### 短縮・追加の具体例

- **10日**　D1着、D2歴史地区、D3 BA→IGR、D4滝、D5 IGR→BA、D6 BA→FTE、D7氷河、D8予備（Glaciarium等の室内候補G08）、D9 FTE→BA、D10出国。山を入れるためにD8に村を往復するとバスだけで約6時間を見込む。G18を加えると計14～15時間＋待ち・休憩となり、日帰り登山案は採らない。
- **12日**　D1～4は主案通り。D5 AR園、D6 BR園、D7 IGR→BA、D8 BA→FTE、D9氷河、D10予備、D11 FTE→BA、D12出国。D6が月曜ならB02の商品は使えない。予約前にD5と交換、またはD6はAR側に留まる。D6に帰路の飛行機は置かない。
- **11日**　D1～6は主案通り。D7 BA→USH、D8中心部からTierra del Fuego国立公園へ。往路で帰りのバス時刻・停留所を決め、AlakushとLapataia付近に絞る。D9観光桟橋からBeagle ChannelのIsla de los Lobos便、残りは港周辺。D10 USH→BA、D11出国。D8とD9は空きと運航次第で入替（U01～09）。年末年始の午前休航に注意。
- **氷河＋海峡の両方**　FTE→USHの飛行1時間という例は2025年の案内（A27）。希望日に直行が取れない場合も、BA経由で考えられる。10日案のD9までを使用、D10 BA→USH、D11公園、D12船、D13 USH→BA、D14出国。BA2・滝2・BA1・氷河3・BA1・海峡3・BA1＝13泊。国内線は計6区間に増える。バスで南北の公園を結べる主案と比較し、船が必須の読者だけに提示。

## 3　失敗しやすい手配順と一日の組み方

### 航空券と陸上移動

1. **出入国・季節を先決**。E01～22、X02～09と保険約款を旅券別に読む。風・雪・水位で実施できない場合に何を諦めるか決める。山を含めるなら基本サービスがそろう10月～聖週間の内側、特に11月～3月を編集上の候補とする（G07、G14）。9月は南部の推奨期間に入っても北部の冬規則が残る。聖週間後の4月は宿・バス確認が先。5～8月中心なら氷河単独＋余分な一日へ。滝の12～3月の暑さとの兼ね合いはI14。
2. **日付ごとに全4区間を一緒に確認**。国際線の実発着と帰国日前夜を固定。BA→IGR、IGR→BA、BA→FTE、FTE→BAの順で空港コード・便名・乗継の有無・受託手荷物・運航曜日・変更条件を控える。FTE便が合わなければ南部先行も可。14日ならBA 3 → El Calafate 2 → El Chaltén 3 → El Calafate 1 → BA 1 → Puerto Iguazú 2 → BA 1。A04～07は日付が独立した販売例。同じ旅行として足さない。国際線の到着をEZE、国内線をすべてAEPと決めつけない。
3. **別切り・空港変更を見分ける**。同空港でも航空券が別なら、降機・入国／税関・受取・再預け・保安検査・チェックイン締切をそれぞれ見込む。別空港ならバス待ち＋A11の80分＋渋滞も必要。例として国際線到着から国内線まで、到着処理90分＋待ちと市内交通の余裕60分＋バス80分＋次便空港到着推奨120分＝350分。6時間でもこの仮定では10分しか残らない。これは編集用の失敗例で、空港や航空会社が保証する最低時間ではない。通し発券、空港間移動、遅延時の振替対象は販売条件で照会。基本案は前泊。帰国変更が利かない旅行ならBA終盤を2泊に延ばす。
4. **宿とバスを同じ画面の日程で突合**。南部はFTEの着発日・El Chalténの宿・町間バス往復・氷河送迎の順に空きを確認し、取消可能な宿を選択。G10～12は町の出発時刻。空港へ直行する場合は当該便の空港通過・乗車場所・発券条件を事業者が回答した場合だけ使用。17時頃の氷河ツアー終了から18時のバスまで名目1時間で、荷物回収とターミナル移動は別。基本案では連結しない。
5. **送迎と公園枠を組で確認**。滝の送迎を決め希望入園枠を確認してから、滝の30日前発売、BR別券、氷河南北の必要日数と券種に進む。APNオンライン券の変更不可に注意。北部で日数が不透明なら複数日券の節約と未使用リスクを比較。出発前日と当日朝にP14、I08～10、B14～15、航空会社、バス会社を再確認。予約票・地図を端末に保存しておく。

### 滝は二つの入口・二つの会計

- **ARの一日**　自由行動なら町のターミナルからRío Uruguay、または宿発往復I15のどちらか。前夜に帰路の最終を確かめる。以下は自由行動の例で、I15利用時はガイドの当日指示を優先する。朝枠で入園し、回廊の開通掲示を確認。列車なら園内の整理券、歩行なら開通したSendero VerdeからEstación Cataratasへ。上回廊のMbiguáから島を望み90分（X10）→ 昼休憩 → 13時頃にDos Hermanas広場から下回廊へ進み90分（X11）を見込む。計画上は回廊だけで往復計6.6 km、移動・休憩・混雑は別。回廊最終は公式内でも一致せず、最終入園直前からの見学を当てにしない。初回の満足度を閉鎖中のGargantaや別売ボートに依存させない。
- **BRの一日**　先にE10～18、X02～09を確認。ARのIGRとBRのIGUは別空港（X01）。Puerto Iguazúの宿 → AR出国・BR入国を確認 → BR-469のビジターセンター → 日時指定のBR券と各人の写真付証明 → 園内交通 → Trilha das Cataratas → 園内交通で戻る → BR出国・AR再入国 → 同じ宿。B02を選ぶ場合のみ10時か10時半の指定。集合の記述に差があるため宿の迎えと国境で遅れた場合の待機条件を確認。公園の日時変更と送迎取消は別契約。BR側120系統は越境バスとして案内しない。自力の場合は国境手続き中の待機・再乗車・帰路最終を確定できるまで案として保留。
- **代替**　AR園が部分閉鎖なら営業する上・下回廊を中心に。全閉鎖なら12日案のD6のBR日をAR予備に変えられるかを再確認し、既払額の返金は見込まない。BR側の歩道も再度閉じれば残る見所と越境負担を比較。両岸の閉鎖は独立し、査証がない人の即席代替に越境を使わない。

### 読者別に手配を変える条件

- **初回・高齢者・移動に制約がある人**　10日案の氷河と上回廊を優先。下回廊は全線対応ではない。送迎車の乗降・宿の段差・氷河の見晴らし台への個別アクセスを確認。障害者免除の証明と移動可否は別問題。
- **子連れ**　6歳と7歳の扱いは園ごとに照会。氷河ツアーの年齢区分を公園券に適用しない。出生関係・同行しない親の許諾など、国籍・居住国・同行関係ごとに両国と運行会社の要件を確認（B02の商品の同伴条件を国の一律規則にしない）。短期でもE08～09を確認する。
- **一人旅・歩き重視**　宿代を機械的に半額にしない。山は同行者か適切な現地ガイドを調整し、防寒・防水・足首を支える靴、食料と水、引返し条件を準備。登録・冬装備・通行可否は別。荒天時の代案は町での休養で、悪天候に別の山道を強行しない。
- **査証が必要な人・保険条件が厳しい人**　日帰りでもBR入国とAR再入国がそれぞれ必要。AR単次査証なら再入国資格を先に照会。カナダの対パラグアイ国境勧告と米国の公園例外は異なる。渡航国政府・自国の助言・実際の移動経路・保険適用を照合できない場合はAR国内案を使う。

## 4　費用の組み立て

### 公示額から計算できる範囲

以下は**交通・入場・指定の現地商品だけの算術例**。各事業者の現地通貨建ての表示時点を混ぜた試算で、同日取得できる最低総額・旅行総額・2027年の見積書ではない。成人2人、指定日未定、一般料金、主案では国際線はEZEに到着・出発、国内4区間はすべてAEPを仮置き。費用例だけI15の送迎・ガイド付きに固定し、個人行動の路線バス運賃を見積もったことにしない。送迎車は対象宿に対応する場合。個人ごとの項目を2倍し、室単位の宿とは別記。

|費目|計算根拠|1人 ARS|2人 ARS|
|---|---|---:|---:|
|EZE⇄Pellegrini・到着と帰国|A12 × 2|33,000|66,000|
|AEP⇄Pellegrini・国内線前後|A13 × 4|30,000|60,000|
|IGR⇄対象宿|A14往復の下限例|18,000|36,000|
|滝AR・宿発往復ガイド|I15下限例、入園別|46,500|93,000|
|Iguazú一般入園|I05 × 1|60,000|120,000|
|FTE⇄対象宿|A19往復1組、北部から町へ戻る前提|30,000|60,000|
|氷河の宿発往復ガイド|G04～05のシーズン表示、入園別|85,000|170,000|
|10日・12日案の氷河入域|P09 × 1|50,000|100,000|
|**10日案の上記小計**|8費目|**352,500**|**705,000**|
|12日案・越境往復商品追加|B02下限。BR券は下欄|＋52,500|＋105,000|
|**12日案のARS小計**|10日案に越境商品加算|**405,000**|**810,000**|
|14日案・氷河1＋北部2日に変更|P09をP10に交換。差額のみ|＋50,000|＋100,000|
|14日案・町間バス往復|G12 × 2の仮定|＋140,000|＋280,000|
|**14日案のARS小計**|10日案＋上記2差分、越境なし|**542,500**|**1,085,000**|

- 12日案は上のARS小計に**別通貨**でBR一般入口券が必要。B10の2026年料金なら寄付を選ばずBRL 131／人、262／2人。選ぶ場合は134／人、268／2人。BR査証が必要な人はこれと別（X03～05）。15日案は14日案の小計にB02＋B10、追加1室泊・食事等。いずれも為替換算なし。
- **支払いの分岐**　AEPを1回EZEに変える度に、Pellegrini経由の同じ前提なら＋ARS 9,000／人。A14が取れずA15＋16の各下限なら＋10,000／人。D5に路線バスならI15を丸ごと外して往復実額を入れる。B02を使わない時はBR券とは別に越境往復、必要なら市内移動の実額が必要。
- **公園券の分岐**　1人1日ならP09の50,000。北部だけ2日が72時間内なら50,000＋25,000＝75,000。南1日と北2日を別々にこの条件で買う参考値は125,000。3日とも入域する主案ならP08～10の3日券100,000が25,000低い。3日目にも半額が続く前提を置かない。南→北で2日だけなら、初回検札から次の検札までの実時間と入口切替手順を確認できた場合のみ75,000と見込む。AR滝の第2日も条件を満たせば30,000。BR側には引き継げない。
- **1日分の見積もり方**　D8の宿発往復と入域を1日券で見ると85,000＋50,000＝135,000／人、270,000／2人。D5の送迎付きと入園は106,500／人、213,000／2人。ここに当日の食事・飲料・宿・残りの移動を入れて初めて日費になる。主案で複数日券を使う場合はD8の1日券を再加算しない。
- **税**　BA市のDerecho de Uso Urbano（H06～07）は2026年の対象宿・成人2人・BA計5泊ならUSD 15相当。10日案4泊なら12相当。1室泊単位ではない。分割滞在ごとに換算日が変わり得る。2027年の市法・宿の区分と徴収方法は要再確認。IVAはH08～10。仮に対象室料の税抜100に21が載り総額121なら対象税額は21。総額121の21%を差し引かない。現金・国外発行でない決済・朝食以外の別サービスへの自動免税を見込まない。

### 宿名と比較用の過去室料

出所は最新mainの[国別宿ガイド](https://latamvela.com/en/argentina/where-to-stay-argentina/)の該当地区、[旅行費用ガイド](https://latamvela.com/en/argentina/argentina-trip-cost/)のBA欄。H01～05で住所を再読。下記のUSDは**既存編集データの照合値**で、2026-12-02に既存記事が参照したKAYAKの過去2週の平日夜平均。1室1泊と仮定して規模を見るだけで、人数・空室、週末、朝食・税・取消条件、今回の日別料金は未確認。公式の直接料金とは区別し、総額には加えていない。

|地区／ガイドと同じ名称|住所・既存帯|主案の予約単位|過去USD/泊|選定理由と照会点|
|---|---|---|---:|---|
|San Telmo・Hotel Patios de San Telmo|Chacabuco 752、Buenos Aires・中|3泊、1泊、1泊|73|既存7日・10日・費用記事と同じ。3回の到着予定を宿と共有。Pellegriniからの移動は別|
|Puerto Iguazú・Raíces Esturión Hotel|Avenida Tres Fronteras 650、Puerto Iguazú・中|2泊、越境時3泊|84|空港と滝を宿発にそろえる前提。送迎範囲外なら町中心部を優先|
|El Calafate・Hotel Kosten Aike|Gobernador Moyano 1243、El Calafate・中|2泊、戻り1泊|184|氷河送迎と帰路の町泊。大型荷物を別泊中に預けられるかは宿確認|
|El Chaltén・Fitz Roy Hostería de Montaña|Avenida San Martín 520、El Chaltén・中|3泊|128|早朝出発と天候待ちの拠点。朝食・弁当・冬営業を照会|
|Central Ushuaia・Hotel Cap Polonio|Avenida San Martín 746、Ushuaia・中|代替案のみ3泊|104|公園送迎乗場と港への移動を確認。USH空港送迎は別手配|

- **過去室料に泊数を掛けただけの感度確認**　10日＝73×4＋84×2＋184×3＝USD 1,012／室。12日＝73×5＋84×3＋184×3＝1,169。14日＝73×5＋84×2＋184×3＋128×3＝1,469。空室見積もりとして掲載不可。14日案の宿単位は7件で、同じBAの5泊を連泊扱いしない。
- **自力派の代替**　既存のPuerto Iguazú上位帯Hotel Saint George（Avenida Córdoba 148は既存住所のみ、H11）を中心部の比較候補に留める。現行住所・送迎・ターミナル動線確認までは主案に使わない。BAでPalermoを選ぶ場合も同ガイドのHotel Clasico（Costa Rica 5480、既存データのみ）等で個別に再見積もり。
- **Stay22**　将来の `hotelBases` は滞在順、1滞在1施設、実名・通り番地・泊数・`hotel: true` をそろえ、再訪は分割。実名は最初の本文言及と一致、冒頭回答には入れない。宿の節の直後に配置し、生成側の開示付きリンクを使う。今回の作業は候補照合のみ。宿の空き、販売ページでの照合、決済は行っていない。

### 全費用を完成させるための入力欄

- 国内4区間は同一旅行日の税込・荷物別の2人分を取得（A04～08、F09～10）。BUE集約の表示額を足さない。地上はPellegrini⇄各宿を片道6回、Calafateの宿⇄町バスターミナル、El Chalténのターミナル⇄宿、必要な市内移動とターミナル料も確認。宿送迎商品に含まれる区間を再加算しない。
- 14日案の食事を、初日昼着・最終日昼食後出発なら朝13・昼14・夕13＝1人40食、2人80食＋飲料と仮置き。宿の朝食、機内食、ツアー込みを実際の時間で仕分ける。BAはF01～02、滝の町はF03～04、氷河はF05、山はF06が現地照会先。D8の昼食とD10～11の行動食は前夜調達。前菜1皿を終日単価にしない。Glaciariumや船等を選んだ場合は追加見積もり。
- Puerto Iguazú・南部の宿の自治体賦課金、通信手段1人／2人（F07、X12）、医療・救助保険、該当旅券の査証、食事・飲料、宿の実勢額が不足。項目が埋まったら日付付きの換算根拠を記録して現地費用を集計し、規則の10%予備費を1度だけ反映。2人分と1人換算を併記。欧州の同一出発都市からの国際線往復と合算後の金額も後続で取得。**現状では旅行総額を確定できない。**

## 5　既存記事との役割分担と引継ぎ

### 内部リンクの置き場所

下表は公開台帳と照合した候補。記事化するときは国名／slug形式で、該当する判断の最初の箇所に置く。1段落2本まで、同一節で同じ記事は1回。リンク先との相違がある場合は当該資料の日付を優先して編集者へ戻す。

|判断する場所|候補と用途|
|---|---|
|短い旅行の取捨選択|[10日](https://latamvela.com/en/argentina/argentina-10-days/)はBA4＋Mendoza4＋BA1。[7日](https://latamvela.com/en/argentina/argentina-7-days/)はBA3＋Mendoza3。この2本のワインバス用開始曜日や料金を移さない|
|費用・宿|[旅行費用](https://latamvela.com/en/argentina/argentina-trip-cost/)もメンドーサ型。費目構成だけ参照。[宿](https://latamvela.com/en/argentina/where-to-stay-argentina/)の滝2・氷河2・村3泊が出発点。主案の追加氷河1泊は帰路のため|
|季節と移動|[時期](https://latamvela.com/en/argentina/best-time-argentina/)を南北の季節差へ、[交通](https://latamvela.com/en/argentina/transport-argentina/)をBA空港と乗換へ。既存記事の航空所要やBA–IGRの運賃幅は搭乗日の直行便の証明に使わない|
|市内と滝|[BA](https://latamvela.com/en/argentina/buenos-aires/)は追加見学へ、[Puerto Iguazú](https://latamvela.com/en/argentina/puerto-iguazu/)は回廊と列車へ。Teatro Colónの金額を未照合で移さない|
|氷河と山|[El Calafate](https://latamvela.com/en/argentina/el-calafate/)は氷上体験や別船へ、[El Chaltén](https://latamvela.com/en/argentina/el-chalten/)は装備と各道へ。既存の北部窓口情報をP12で留保|
|海峡と越境|[Ushuaia](https://latamvela.com/en/argentina/ushuaia/)は南部を差し替える人へ。[Foz do Iguaçu](https://latamvela.com/en/brazil/foz-do-iguacu/)は追加1日へ。同記事の「3泊で両園＋予備日」は丸一日ずつなら予備日なし。歩道閉鎖の記述はB14を基に後続で再照合|
|出入国|[AR入国](https://latamvela.com/en/argentina/entry-argentina/)、[BR入国](https://latamvela.com/en/brazil/entry-brazil/)は追加日の決定前。旅券・国籍と「居住地」で変わる税・公園券を混ぜない|
|事故・盗難・保険|[健康と安全](https://latamvela.com/en/argentina/health-and-safety-argentina/)、[女性一人旅](https://latamvela.com/en/argentina/solo-female-travel-argentina/)は山行・夜着の判断へ|
|支払いと食事|[お金](https://latamvela.com/en/argentina/money-argentina/)と[食事](https://latamvela.com/en/argentina/food-argentina/)で補足。各町の価格は現地の一次資料を改めて読む|

### 国境勧告の範囲をどう判断するか

カナダ政府のBR側勧告（E16）を地名だけで判断しない。運営者のセンター座標Y01、空港基準点Y02に対し、パラグアイ内のSaltos del Monday（Y03・04）までの球面距離を計算した。地球半径6,371 km、ハーサイン式でセンターから約16.56 km、空港から約15.52 km。これは隣国の内陸地点までの参考距離で、道路距離や国境線そのものまでの測定値ではない。隣国の地点までの距離は国境までの最短距離の上限になるため、両地点は20 km圏にかかるとみられる。国境線の公的ポリゴンはZ31で未取得のため、編集上の保守的な判断としてカナダの助言に従う読者にはAR側を基本とする。BR側の全公園・全市域について一律の判定を出さない。米国の国立公園例外は別に読む（E17）。夜間越境はX02も参照。

### ライター・検収者が戻る順序

1. **出発日・旅券が決まった時点**　国別の査証要否、AR再入国可否、未成年、保険、申告の運用を再読。米・加・豪ならBR電子査証はX03、日帰り免除は仮定しない。EU全域一括の旅券条件、BR電子査証の実請求、ARの新しい共通電子提出期限は未確定。
2. **航空券を選ぶ時点**　国際線と国内4区間の実空港・所要・通し発券・受取と再預け・変更規定を突合。IGR→FTEやFTE→USHの直行便、季節全体の曜日・頻度、欠航時の補償を断言しない。BAで別空港ならバス便待ちと荷物の取り回しを実時刻で引き直す。
3. **宿と送迎の選択時**　七つの宿泊単位、宿の集荷対象、路線バスの実運賃と終便、南部の空港通過時刻、ターミナル利用料、年末・冬の運行、料金の有効期間とキャンセル条件を確認。個別事業者の確認事項を公共規則にしない。
4. **入園券の選択時**　I08・B14・B15と各園の当日告知、I11・F12の時刻差、I16・B12の境界年齢、P12と南北連用の手順を再確認。ARの変更不可と不可抗力時の扱いを切り分ける。公園の一日上限人数や山の個別ガイド義務・定員を確認できていないため「予約不要」「必ず歩ける」としない。
5. **費用の最終化時**　H06～10、F01～10、X12、§4の不足費目を同条件で採り直す。為替・税・手数料の重複を点検し、確認日の古い宿代や表示運賃を今の総額としない。
6. **執筆工程へ移った場合だけ**　itinerariesの目安は3,000～3,800語、9～12節、FAQ 5～6項目。後続の地図はD1～14の泊地順と発着空港・バス・日帰りを一致させる。座標は所定の地図工程で取得し、Y01～03の勧告確認用座標を流用しない。FAQの論点は必要日数、空港変更、Garganta閉鎖、両岸、3日券、冬の山の6点。資料台帳は裏取り用で、本文に全件を転記しない。変動情報は出典の確認日と節の基準日に反映する。

## 6　一次資料台帳

各行のリンクは当該事実の根拠。引用中の…は同一ページ内の省略。発表・施行・期間の記載がない行は公表日・終期の表示を確認できない常設案内または調査時の掲示。「確定」は記載内容と範囲を確認できたもの。「暫定」は条件付き表示・資料間の差・時点例。「未確認」は該当する結論に踏み込めないもの。「閲覧不能」は本文を利用できなかったもの。2027年の予約成立を保証する行はない。

### 空路・地上交通とBA

|ID|判断材料|直接資料|短い原文|発表・適用・単位・制限|確認日|状態|
|---|---|---|---|---|---|---|
|A01|Buenos AiresのAEPとEZEの双方から、Puerto Iguazú（IGR）との往復設定。|[JetSMART GO・路線PDF p.1](https://go.jetsmart.com/jetsmartgo-routes-ar-es.pdf)|Aires (AEP) ↔ Iguazú (IGR)…Aires (EZE) ↔ Iguazú|無日付の対象路線。特定日・頻度・直行保証なし|2026-12-12|確定|
|A02|AEPとEZEの双方からEl Calafate（FTE）との往復設定。|[JetSMART GO・p.1](https://go.jetsmart.com/jetsmartgo-routes-ar-es.pdf)|(AEP) ↔ El Calafate…(EZE) ↔ El Calafate|同PDF。片方向の具体便は搭乗日別|2026-12-12|確定|
|A03|市内側はJorge Newbery、大都市圏側はMinistro Pistarini（Ezeiza）。|[AR政府・市へのアクセス](https://www.argentina.gob.ar/node/215590)|Aeroparque Jorge Newbery…Ministro Pistarini|常設案内。EZEから中心部22 km|2026-12-12|確定|
|A04|BUE→IGR片道でARS 40,532からの掲載例。|[JetSMART・BA発IGR](https://jetsmart.com/ofertas/es-ar/vuelos-desde-buenos-aires-a-puerto-iguazu)|mié 27 ene 2027…40.532|2027-01-27。諸税・搭乗料外、1人想定、空港・人数条件と空席は未検証|2026-12-12|暫定|
|A05|IGR→BUE片道でARS 40,532からの掲載例。|[JetSMART・IGR発](https://jetsmart.com/ofertas/es-ar/vuelos-desde-puerto-iguazu-a-buenos-aires)|mié 17 mar 2027…40.532|2027-03-17。諸税・搭乗料外、1人想定、空席未検証|2026-12-12|暫定|
|A06|BUE→FTE片道でARS 123,700からの掲載例。|[JetSMART・FTE行き](https://jetsmart.com/ofertas/es-ar/vuelos-desde-buenos-aires-a-el-calafate)|jue 18 mar 2027…123.700|2027-03-18。諸税・搭乗料外、1人想定、空席未検証|2026-12-12|暫定|
|A07|FTE→BUE片道でARS 214,300からの掲載例。|[JetSMART・FTE発](https://jetsmart.com/ofertas/es-ar/vuelos-desde-el-calafate-a-buenos-aires)|mar 23 mar 2027…214.300|2027-03-23。諸税・搭乗料外、1人想定、空席未検証|2026-12-12|暫定|
|A08|航空会社掲載額に搭乗料と税は含まれない。|[JetSMART・運賃注記](https://jetsmart.com/ofertas/es-ar/vuelos-desde-buenos-aires-a-el-calafate)|no incluyen tasas de embarque ni impuestos|A04～07の各ページで同じ注記。運賃種別、手荷物・座席は別照合|2026-12-12|確定|
|A09|都市間の販売ページからIGR→FTEの直行運航は確定できない。|[JetSMART・FTE発IGR行き](https://jetsmart.com/ofertas/es-ar/vuelos-desde-el-calafate-a-puerto-iguazu)|El Calafate a Puerto Iguazú|逆方向の商品。曜日・経由便・通し発券も未確定|2026-12-12|未確認|
|A10|アルゼンチンで国内線2時間、国際線3時間前に空港着を推奨。|[JetSMART・空港到着案内](https://jetsmart.com/blog/llegadas-al-aeropuerto)|2 horas para vuelos nacionales y 3 horas para internacionales|2025-07-22の一般案内。乗継最低時間・締切ではない|2026-12-12|確定|
|A11|EZE⇄AEPは各1時間20分、ARS 17,000。|[Tienda León・空港間](https://tiendaleon.com/)|1h 20min…$17000/Persona|各片道1人。両方向表示、通常掲示22,000。待ち時間・遅延別|2026-12-12|確定|
|A12|EZE⇄Terminal Pellegriniは各1時間、ARS 16,500。|[Tienda León・EZE](https://tiendaleon.com/)|1h…$16500/Persona|各片道1人。両方向表示、通常掲示20,000|2026-12-12|確定|
|A13|AEP⇄同ターミナルは各30分、ARS 7,500。|[Tienda León・AEP](https://tiendaleon.com/)|30min…$7500/Persona|各片道1人。両方向表示、通常掲示9,000。乗降地Pellegrini 971|2026-12-12|確定|
|A14|IGR⇄Puerto Iguazúの主な宿への相乗り往復ARS 18,000から。|[Four Tourist Travel・往復](https://www.ftt.tur.ar/producto/ida-y-vuelta/)|Desde: $18.000…ida y vuelta|1人、便連動・空き次第の販促下限。運行日ごとに再照会|2026-12-12|暫定|
|A15|IGR→対象ホテルは片道ARS 14,000から。|[Four Tourist Travel・到着](https://www.ftt.tur.ar/producto/transfer-in/)|Desde: $14.000…Precio por persona|1人、日付・人数・便名が必要。往復商品とは選択|2026-12-12|暫定|
|A16|対象ホテル→IGRも片道ARS 14,000から。|[Four Tourist Travel・出発](https://www.ftt.tur.ar/producto/transfer-out/)|Desde: $14.000…Precio por persona|1人。変更便に連動、迎え時刻要確認|2026-12-12|暫定|
|A17|全宿を回れるわけではなく、ブラジル・パラグアイ側空港には使えない。|[Four Tourist Travel・FAQ](https://www.ftt.tur.ar/faq/)|no nos es posible llegar a todos…ni paraguayo|当社の空港送迎。宿指定可否を先に照合|2026-12-12|確定|
|A18|最寄りはComandante Armando Tola（FTE）。El Calafateから22 km、El Chalténから200 km。|[El Chaltén観光局・空路](https://elchalten.tur.ar/avion/)|(FTE)…22 km…200 km de El Chaltén|空港からの距離。都市間距離と区別|2026-12-12|確定|
|A19|FTE⇄El Calafate宿は相乗り片道各ARS 17,000、往復ARS 30,000。|[VES Patagonia・料金表](https://vespatagonia.ar/es-ar)|$17.000…Ida y vuelta$30.000|1人。到着ロビー4番窓口。時期・宿と遅い便への対応は要照合|2026-12-12|確定|
|A20|Plaza de MayoからCabildo、Casa Rosada、カテドラル周辺を歩ける。|[BA市・歴史地区](https://buenosaires.gob.ar/gcaba_historico/casco-historico-y-puerto-madero)|visitar caminando la Catedral Metropolitana, el Cabildo|外観主体。入館日時の保証なし|2026-12-12|確定|
|A21|Plaza de MayoからAvenida de Mayoへ。途中にLos 36 Billares。|[BA市観光局・大通り](https://turismo.buenosaires.gob.ar/es/article/13-paradas-para-disfrutar-de-la-avenida-de-mayo)|desde Plaza de Mayo…Bar 36 Billares|市の散策案。屋内見学は別|2026-12-12|確定|
|A22|ストで国内・国際線を含む交通が乱れることがある。|[カナダ政府・AR](https://travel.gc.ca/destinations/argentina)|disruptions in transportation…domestic and international flights|2026-12-08更新。特定日の実施予告ではない|2026-12-12|確定|
|A23|南下時に検査あり。動物由来品や果実に持込制限。例としてブルーベリー。|[SENASA・Patagonia](https://www.argentina.gob.ar/senasa/informacion-al-viajero/viajar-dentro-del-pais/barrera-zoofitosanitaria-patagonica)|Puestos de Control Interno…arándano|国内移動も対象。品目別の証明・例外に注意|2026-12-12|確定|
|A24|Parque LezamaからDefensaを進み、Plaza Dorrego、Humberto I経由でMercado de San Telmoへ。|[BA市・San Telmo散策](https://buenosaires.gob.ar/relaciones-federales-y-vinculacion-interjurisdiccional/conociendo-ba-autoguiado/san-telmo)|Parque Lezama…Defensa…Plaza Dorrego…Mercado de San Telmo|屋外散策の順序。市場の全店舗営業は別|2026-12-12|確定|
|A25|BAからEl Calafateへの飛行は3時間強との一般案内。|[Visit Argentina・Fitz Royへの道](https://www.argentina.travel/novedades/patrimonio-geologico-mundial-como-llegar-y-que-hacer-en-el-aconcagua-el-fitz-roy-y-el-campo-de-piedra-pomez)|poco más de tres horas|2026-11-30。空港移動・待ち時間別。実便の所要時間は航空券で確認|2026-12-12|暫定|
|A26|BA→Puerto Iguazú直行の観光局案内あり。|[Visit Argentina・滝への交通](https://argentina.travel/en/news/iguazu-falls-in-spring-perfect-weather-and-the-missionary-jungle-in-full-bloom)|direct flights from Buenos Aires|2025-11-07の一般案内。指定日の便・所要は別確認|2026-12-12|暫定|
|A27|El Calafate発Ushuaia行きの飛行例は1時間。|[Visit Argentina・Ushuaiaへの空路](https://www.argentina.travel/novedades/puntos-turisticos-de-argentina)|El Calafate (1 hora)|2025-01-10の過去の観光案内。今季の直行運航・曜日の証拠にはせず、BA経由で設計|2026-12-12|暫定|

### イグアス・アルゼンチン側（Iguazú）

|ID|判断材料|直接資料|短い原文|発表・適用・単位・制限|確認日|状態|
|---|---|---|---|---|---|---|
|I01|Puerto Iguazúから公園18 km。通常毎日8～18時、入園16時まで。|[国立公園局（APN）・交通](https://www.argentina.gob.ar/parquesnacionales/nea/parque-nacional-iguazu/horarios-como-llegar)|18 km…de 8 a 18 hs…hasta las 16 hs|一般開園。回廊・列車の稼働は別|2026-12-12|確定|
|I02|市のTerminal de ÓmnibusからRío Uruguayが20分おき。|[Iguazú Argentina・FAQ](https://iguazuargentina.com/planifica-tu-visita/faqs/)|Río Uruguay, con servicios cada 20 minutos|通常目安。始発・最終・片道料金・所要・決済は未確認|2026-12-12|確定|
|I03|一般入園の発売は希望日30日前。オンラインまたは現地窓口。|[運営者・FAQ](https://iguazuargentina.com/planifica-tu-visita/faqs/)|boletería…30 días antes|ARS。繁忙日は前売り優先。夜間企画は別枠|2026-12-12|確定|
|I04|原則は指定日時のみで購入後変更不可。不可抗力に限る72時間の有効扱いを記載。|[運営者・FAQ](https://iguazuargentina.com/planifica-tu-visita/faqs/)|día y horario seleccionados…fuerza mayor…72 h|指定日時から。自己都合の振替、返金や第2日割引とは別。適用を個別照会|2026-12-12|確定|
|I05|一般ARS 60,000。国内居住25,000、州内8,000、学生15,000。|[APN・Iguazú料金](https://www.argentina.gob.ar/parquesnacionales/nea/parque-nacional-iguazu/tarifas)|$ 60.000…$ 25.000…$ 8.000…$ 15.000|2026-06-01～、1人1日。適格証明はP02～04|2026-12-12|確定|
|I06|園内列車と上・下回廊等を含む。開通の証明には使えない。|[APN・券の範囲](https://www.argentina.gob.ar/parquesnacionales/nea/parque-nacional-iguazu/tarifas)|Tren ecológico, Circuito Superior, Circuito Inferior|交通・ボートは別に扱う|2026-12-12|確定|
|I07|増水対策でAR側の悪魔の喉笛の歩道を8月に撤去。他の見所は発表時に営業。|[APN・9月発表](https://www.argentina.gob.ar/noticias/parque-nacional-iguazu-abierto-todo-el-ano)|se retiraron las pasarelas…en el mes de agosto|2026-09-17発表。9月17日を閉鎖開始日にしない|2026-12-12|確定|
|I08|対象回廊は河川増水による予防閉鎖表示。|[運営者・Garganta del Diablo](https://iguazuargentina.com/area-cataratas/circuito-garganta/)|ESTADO: CERRADO…aumento del caudal|閲覧時点の表示。通常列車時刻から再開と推測しない。再開日は未確認|2026-12-12|確定|
|I09|開通表示、往復3,700 m・90分、易、車椅子対応率100%。|[運営者・上回廊](https://iguazuargentina.com/area-cataratas/circuito-superior/)|HABILITADO…3700 metros…90 minutos…100%|天候次第。通常8時～、閉鎖16:45|2026-12-12|確定|
|I10|開通表示、往復2,900 m・90分、中、車椅子対応率70%。急階段に迂回路。|[運営者・下回廊](https://iguazuargentina.com/area-cataratas/circuito-inferior/)|HABILITADO…2900 metros…90 minutos…70%…camino alternativo adaptado|天候次第。通常8時～、閉鎖16:45|2026-12-12|確定|
|I11|同じページに回廊最終15:45と16:45が併記。通常開始8:20も個別頁の8:00と差。|[運営者・時刻](https://iguazuargentina.com/planifica-tu-visita/horarios-y-consejos/)|hasta las 15:45 h…8:20 h…Último ingreso…16:45 h|一般入園16時とは別。13時を目安に最後の回廊に入る設計|2026-12-12|暫定|
|I12|Sendero VerdeからEstación Cataratasへ歩く方法は15分。|[運営者・上回廊への道](https://iguazuargentina.com/area-cataratas/circuito-superior/)|Sendero Verde…15 minutos|開通時のみ。列車待ちを避ける選択|2026-12-12|確定|
|I13|通常掲示の始発群は8:20、8:40、9:00、以後30分ごと。繁忙時15分ごと。|[運営者・園内列車](https://iguazuargentina.com/area-cataratas/tren-ecologico-de-la-selva/)|8:20, 8:40, 9:00…cada 30 minutos…cada 15 minutos|運転区間と当日ダイヤ要確認。閉鎖中のGarganta行きは計画外|2026-12-12|暫定|
|I14|通年の目的地で蒸し暑く、特に暑いのは12～3月。|[APN・気候](https://www.argentina.gob.ar/parquesnacionales/nea/parque-nacional-iguazu/panoramica)|subtropical húmedo…diciembre a marzo|気候紹介。特定月の水量・通行可否の予測ではない|2026-12-12|確定|
|I15|ガイド付き宿往復はARS 46,500から。公園券・昼食別、出発約7:45、帰着目安17時。|[Four Tourist Travel・AR園](https://www.ftt.tur.ar/producto/cataratas-argentinas/)|Desde: $46.500…7:45hs aprox.…17:00hs aprox.|1人、宿による。入園枠を事業者と合わせる。路線バスと二重計上しない|2026-12-12|暫定|
|I16|運営者は6歳未満と表記。APNの6歳を含む表記と不一致。|[運営者・免除欄](https://iguazuargentina.com/planifica-tu-visita/tarifas/)|menores de 6 años|6歳ちょうどの課金は要照会|2026-12-12|未確認|
|I17|APNは0～6歳を含む。|[APN・免除欄](https://www.argentina.gob.ar/parquesnacionales/nea/parque-nacional-iguazu/tarifas)|de 0 a 6 años inclusive|2026-06-01～。I16・P04と併読|2026-12-12|確定|
|I18|7時からの開園例は2026年4月3・4日。|[運営者・特別時間](https://iguazuargentina.com/planifica-tu-visita/horarios-y-consejos/)|3 y 4 de abril 2026|過去の指定日。次の繁忙日の適用は未確認|2026-12-12|確定|

### 国立公園共通・Los Glaciaresの券

|ID|判断材料|直接資料|短い原文|発表・適用・単位・制限|確認日|状態|
|---|---|---|---|---|---|---|
|P01|記名式・譲渡不可。有効な旅券等で本人・居住地を確認。|[APNオンライン規約](https://www.argentina.gob.ar/parquesnacionales/terminos-y-condiciones-terms-and-conditions)|nominales e intransferibles…pasaportes vigentes|APNオンライン券。人数・区分の確定前に照合|2026-12-12|確定|
|P02|国内区分はARのDNI、州民はそこに記された住所。学生はARのDNIと国内正規校の発行12か月以内の証明。|[決議157/2026・一般条件3～5](https://www.argentina.gob.ar/normativa/nacional/norma-426277/texto)|DNI…DOCE (12) meses|2026-05-28決議、06-01官報。海外学生証だけで割引を見込まない|2026-12-12|確定|
|P03|退職者枠は国内居住とARのDNI。外国人障害者は居住国当局の有効な同等証明。付添1人は必要性を証明する条件あり。|[同・一般条件6a/d](https://www.argentina.gob.ar/normativa/nacional/norma-426277/texto)|documento equivalente vigente|同決議。外国の同等証明で付添も適用されるか事前照会|2026-12-12|確定|
|P04|年齢条項に「未満」と「含む」が併存。|[同・一般条件6/6b](https://www.argentina.gob.ar/normativa/nacional/norma-426277/texto)|menores a SEIS…inclusive|6歳ちょうどはAPNの各園免除欄と突合し、窓口確定まで計算保留|2026-12-12|未確認|
|P05|原則、変更・返金不可。正当な事由の閉鎖でも金銭返還なし。|[APNオンライン規約3・6](https://www.argentina.gob.ar/parquesnacionales/terminos-y-condiciones-terms-and-conditions)|no se permiten cambios…No habrá reintegro monetario|理事会が特に決定する場合を除く。送迎会社の条件と別|2026-12-12|確定|
|P06|入口指定を求める券は指定入口で初回検札。その券の有効期間内なら別入口も使える。|[APNオンライン規約](https://www.argentina.gob.ar/parquesnacionales/terminos-y-condiciones-terms-and-conditions)|portada señalada…durante su período de vigencia|同日入域と別日の割引取得を区別|2026-12-12|確定|
|P07|同一公園の初回入場から72時間内に使う第2日を50%引き。|[決議157/2026・一般条件2](https://www.argentina.gob.ar/normativa/nacional/norma-426277/texto)|50 %…72 hs.…mismo Parque Nacional|2026-06-01～。Iguazú、Los Glaciares等。Web購入または初券を入口提示。Tierra del Fuegoの割引はWeb購入券のみ|2026-12-12|確定|
|P08|Flexipassは同一公園・入口を問わずWeb購入。購入から6か月内、連日・飛び日可。|[同・特別券1/1.1](https://www.argentina.gob.ar/normativa/nacional/norma-426277/texto)|6 meses…independientemente de la Portada|3日または7日、本人用。各回提示。P06に従い購入時指定を確認|2026-12-12|確定|
|P09|南北とも1日一般ARS 50,000。国内25,000、州民8,000、学生15,000。|[APN・Los Glaciares](https://www.argentina.gob.ar/parquesnacionales/patagonia-austral/parque-nacional-los-glaciares/tarifas)|Zona Sur…Zona Norte…$ 50.000…$ 25.000…$ 8.000…$ 15.000|2026-06-01～。1人、0～6歳を含む記載はP04併読|2026-12-12|確定|
|P10|一般3日券はLos Glaciares、Portada El ChalténともARS 100,000と掲載。|[APN・一覧](https://www.argentina.gob.ar/parquesnacionales/tarifas)|Portada El Chaltén…$ 100.000|2026-06-01～、1人。P08により同一公園で使う。2入口分を別々に足さない|2026-12-12|確定|
|P11|北部も入域料を徴収し、El Chalténから歩道が始まる。|[APN・アクセス](https://www.argentina.gob.ar/parquesnacionales/patagonia-austral/parque-nacional-los-glaciares/horarios-como-llegar-0)|En Zona Norte también se cobra|Calturの無料表現を登山道には適用しない。町で泊まるだけの日は入域と区別|2026-12-12|確定|
|P12|オンライン購入への導線あり。北部で現金不可・QR限定か、南部の窓口決済手段は今回読めた本文から再現できず。|[APN・料金頁](https://www.argentina.gob.ar/parquesnacionales/patagonia-austral/parque-nacional-los-glaciares/tarifas)|Comprá tu ticket de acceso|既存記事の北部Web・QRのみ、南部現金可という限定は要再読。現地決済を当てにしない|2026-12-12|未確認|
|P13|オンラインはメール確認とクレジット／デビットカード。|[APNオンライン規約](https://www.argentina.gob.ar/parquesnacionales/terminos-y-condiciones-terms-and-conditions)|tarjetas de crédito y/o débito|発行元承認が前提。外国発行カード可否・残枠は未確認|2026-12-12|確定|
|P14|気象、道路、ビジターセンターでの歩道情報と各園発信を確認。|[APN・警報確認](https://www.argentina.gob.ar/parquesnacionales/recomendaciones-para-tu-visita/alertas)|estado de los senderos|一般的な確認法。個別日の全開通・無警報を示さない|2026-12-12|確定|

### El Calafate・氷河・El Chaltén

|ID|判断材料|直接資料|短い原文|発表・適用・単位・制限|確認日|状態|
|---|---|---|---|---|---|---|
|G01|El CalafateからRP11でGlaciar Perito Morenoまで80 km。|[APN・南部](https://www.argentina.gob.ar/parquesnacionales/patagonia-austral/parque-nacional-los-glaciares/horarios-como-llegar-0)|Glaciar Perito Moreno (80 km)|入口までの距離とは別。Puerto Bandera方面とも分ける|2026-12-12|確定|
|G02|9/1～4/30は8～18時入域、20時まで滞在。5/1～8/31は9～16時入域、18時まで滞在。|[APN・Mitre–Moreno](https://www.argentina.gob.ar/parquesnacionales/patagonia-austral/parque-nacional-los-glaciares/horarios-como-llegar-0)|8 a 18 hs…hasta las 20…9 a 16 hs…hasta las 18|この回廊のみ。北部の山道へ転用しない|2026-12-12|確定|
|G03|階段を使う展望回廊のほか、移動制約者向けの選択肢あり。|[APN・歩道](https://www.argentina.gob.ar/parquesnacionales/patagonia-austral/parque-nacional-los-glaciares/actividades)|alternativas accesibles|全回廊や送迎車の車椅子対応を保証しない|2026-12-12|確定|
|G04|ガイド付き往復商品の大人ARS 85,000、4～11歳72,000、0～3歳無料。|[Turismo Calafate・料金](https://turismocalafate.com/excursiones/glaciar-moreno-con-guia/)|01/10 al 30/04/2027…Adulto AR$ 85.000…AR$ 72.000…Sin cargo|1人、12歳以上大人。表示「01/10 al 30/04/2027」で始年省略、2027-04-30までの掲示|2026-12-12|暫定|
|G05|市内宿から毎日相乗り、9時頃発・17時頃市内戻り。入園・昼食・船は別。|[同・行程](https://turismocalafate.com/excursiones/glaciar-moreno-con-guia/)|09:00 aprox.…17:00 aprox.…no están incluidos|通常宿。貸家は近隣集合の場合あり。選択日・空き・最少人数再確認|2026-12-12|確定|
|G06|2026/27年掲示はホテル発9時、園16時発、町17時着。任意の船もある。|[Caltur・別商品](https://caltur.com.ar/producto/glaciar-perito-moreno-tour-con-guia/)|9:00 AM…16.00 hs.…17:00 hs.|別事業者。G04の価格を使わない。冬の現物時刻を確認|2026-12-12|確定|
|G07|来訪推奨は9～4月、夏も強風。|[APN・推奨期](https://www.argentina.gob.ar/parquesnacionales/patagonia-austral/parque-nacional-los-glaciares/panoramica)|septiembre a abril…vientos son intensos|氷河地域全般。トレイル冬季条件はG15～16|2026-12-12|確定|
|G08|町の観光案内所前Playón del ACAから正午以降無料送迎の案内。|[Glaciarium・施設](https://www.glaciarium.com/glaciarium)|transfer diario sin cargo…desde las 12hs|館内入場料別。5～9月に12～19時明記。夏の時間・料金再確認|2026-12-12|暫定|
|G09|両町ターミナル間、Calafate発は毎日朝・午後、約3時間。一部便が空港に停車。|[Caltur・路線バス](https://caltur.com.ar/producto/el-chalten-bus-regular/)|3 horas aproximadamente…algunos horarios…en el aeropuerto|空港通過・到着時刻は別。入園情報に同社を使わない|2026-12-12|確定|
|G10|CAL-TURのCalafate発は08:00、11:30、14:00、18:00。|[El Chaltén観光局・時刻表p.1](https://elchalten.tur.ar/wp-content/uploads/2026/12/BUSES-REGULARES-30_11_26.pdf)|08:00, 11:30, 14:00, 18:00|2026-11-30版、町発。通年保証なし|2026-12-12|暫定|
|G11|CAL-TURのEl Chaltén発は08:00、13:30、16:00、18:00。|[同・帰路p.1](https://elchalten.tur.ar/wp-content/uploads/2026/12/BUSES-REGULARES-30_11_26.pdf)|08:00, 13:30,16:00; 18:00|同版。到着時刻と空港停車は便別確認|2026-12-12|暫定|
|G12|両方向各ARS 70,000の表示。Chaltén Travelにも便あり。|[同・料金p.1](https://elchalten.tur.ar/wp-content/uploads/2026/12/BUSES-REGULARES-30_11_26.pdf)|$70.000…CHALTÉN TRAVEL|同版。町間1人片道と読む。年齢区分・空港乗車額・ターミナル料明記なし|2026-12-12|暫定|
|G13|市の本文は町間220 km、1日3便と記載。リンク先にはさらに発車例あり。|[市観光局・バス](https://elchalten.tur.ar/omnibus/)|220 km…tres frecuencias diarias|固定本数は採用しない。時刻表は市の更新リンクを再訪|2026-12-12|暫定|
|G14|主な観光サービスの通常営業は10月～聖週間。冬は吹雪による道路寸断・宿休業に注意。|[市観光局・季節](https://elchalten.tur.ar/consejos/)|Octubre hasta Semana Santa…cortarse por tormentas de nieve|通年訪問可と冬ダイヤ・開業は別|2026-12-12|確定|
|G15|5～9月は歩道利用に登録が必要。登攀と遠隔地トレッキングは季節を問わず登録。|[APN・登録](https://www.argentina.gob.ar/parquesnacionales/patagonia-austral/parque-nacional-los-glaciares/actividades)|registro…obligatorio…de mayo a septiembre|案内所・公式ページからオンライン。冬の対象道と登録先を現地確認|2026-12-12|確定|
|G16|北部の冬季5～9月はポールとアイゼン必須。単独行を避けるよう案内。|[APN・冬装備](https://www.argentina.gob.ar/parquesnacionales/patagonia-austral/recomendaciones-para-visitar-el-parque-nacional-los-glaciares)|Salí siempre acompañado…obligatorio el uso de bastones y crampones|積雪・泥・氷。装備があっても閉鎖時は入らない|2026-12-12|確定|
|G17|冬の園内道路はスパイクタイヤまたは認証リンクチェーン等が必要。|[APN・道路](https://www.argentina.gob.ar/parquesnacionales/patagonia-austral/recomendaciones-para-visitar-el-parque-nacional-los-glaciares)|cubiertas con clavos y/o cadenas homologadas|車利用者。バスの運行保証ではない|2026-12-12|確定|
|G18|Laguna de los Tresは全行程25 km、8～9時間、中上級。|[APN・Fitz Roy](https://www.argentina.gob.ar/parquesnacionales/patagonia-austral/parque-nacional-los-glaciares/actividades)|8 y 9 horas…25 km|日帰り全行程。市地図との値差はG20|2026-12-12|確定|
|G19|Laguna Torreは往復18 km、片道3～4時間。|[APN・Cerro Torre](https://www.argentina.gob.ar/parquesnacionales/patagonia-austral/parque-nacional-los-glaciares/actividades)|3 a 4 horas por tramo…18 km|荒天代替に同じ長距離を強制しない|2026-12-12|確定|
|G20|地図の片道欄でLaguna de los Tresは10 km・4時間、Mirador de los Cóndoresは1 km・30分。|[市観光地図・p.1](https://elchalten.tur.ar/wp-content/uploads/2026/10/MAPA-TURISMO-DIGITAL.pdf)|10 KM…4:00 HS…1 KM…0:30 HS|2026年10月配置の地図画像。起算点差は未確認。長距離はG18で余裕を取る|2026-12-12|確定|
|G21|最終1時間はPoincenot先の登り。|[市観光局・Laguna de los Tres](https://elchalten.tur.ar/laguna-de-los-tres/)|última hora de ascenso|片道4時間という市の案内。引返し時刻は当日決める|2026-12-12|確定|

### ブラジル側の日帰り（Foz do Iguaçu）

|ID|判断材料|直接資料|短い原文|発表・適用・単位・制限|確認日|状態|
|---|---|---|---|---|---|---|
|B01|両市を結ぶPuente Internacional Tancredo Nevesは自家用車24時間の記載。|[AR内務当局・国境](https://www.argentina.gob.ar/interior/centros-de-frontera/iguazu)|Puente Internacional Tancredo Neves…Vehículos particulares: 24 h|公共バスの運行時間・待ち時間・無審査通過の根拠にならない|2026-12-12|確定|
|B02|宿往復・ガイド付き相乗りは火～日、1人ARS 52,500から。|[Four Tourist Travel・BR園](https://www.ftt.tur.ar/producto/cataratas-brasileras/)|Desde: $52.500…Martes a Domingos…2 adultos|0～3歳無料、4～11歳50%表記。未成年は大人2人同伴または不同行の親の許可を要請。公園と食事は別。月曜不可はこの商品|2026-12-12|暫定|
|B03|集合7:30と8:00が併記。10:00か10:30の入園券指定、戻り約16時。|[同・集合と券](https://www.ftt.tur.ar/producto/cataratas-brasileras/)|08:00hs…10:00am o 10:30am…7:30hs…16:00hs|当該商品だけ。宿での集合・帰着の意味と日時枠を照合。遅延時保証不明|2026-12-12|暫定|
|B04|少なくとも48時間前は90%返金、48～24時間前は50%留保、24時間未満は返金なし。|[同・キャンセル](https://www.ftt.tur.ar/producto/cataratas-brasileras/)|48hs.…90%…50%…menos de 24hs.|境界時刻は要確認。バウチャー返却等の条件あり。入園券には適用しない|2026-12-12|確定|
|B05|ビジターセンターはBR-469の18 km地点。|[BR園・アクセス](https://cataratasdoiguacu.com.br/ajuda-e-cuidados/como-chegar/)|BR-469 – Km 18|Foz do Iguaçu。国境・空港と別|2026-12-12|確定|
|B06|通年開園、通常月～金9～16時、土日8:30～16時。最終退出17:30。|[BR園・一般案内](https://cataratasdoiguacu.com.br/ajuda-e-cuidados/informacoes-gerais/)|9h às 16h…8h30 às 16h…17h30|繁忙期・特別企画を除く。閉園と入場の時刻を区別|2026-12-12|確定|
|B07|園内往復交通込み。通常見学約2時間。|[同・園内移動](https://cataratasdoiguacu.com.br/ajuda-e-cuidados/informacoes-gerais/)|transporte interno…duas horas|市街・国境送迎を含まない。現地120系統とAR発を混同しない|2026-12-12|確定|
|B08|Trilha das Cataratasは約1.5 km、全景を見ながら終端の歩道へ。|[BR園・遊歩道](https://cataratasdoiguacu.com.br/)|aproximadamente um quilômetro e meio|平常時の地形紹介。現況は別途|2026-12-12|確定|
|B09|一般券は日・時刻を指定してオンライン購入。各人に写真付証明と本人分の券。|[BR園・購入案内](https://cataratasdoiguacu.com.br/ajuda-e-cuidados/informacoes-sobre-ingresso/)|exclusivamente on-line…documento com foto|購入案内を優先。日時変更は購入サイトで手続き。複数日券の変更回数は転用しない|2026-12-12|確定|
|B10|一般R$131＋任意寄付R$3で表示134。Brasil/Mercosulは118＋任意3で121。|[BR園・2026料金](https://cataratasdoiguacu.com.br/blog/valor-ingressos-para-2026/)|R$ 131,00…R$ 118,00…R$ 3,00…voluntária|2025-12-19発表・適用、2026年普通券1人。寄付を税にしない。2027年未確認|2026-12-12|確定|
|B11|当該割引はブラジル、アルゼンチン、パラグアイ、ウルグアイ、ベネズエラの5国籍を列挙。|[BR園・割引区分](https://cataratasdoiguacu.com.br/ajuda-e-cuidados/informacoes-sobre-ingresso/)|brasileira, argentina, paraguaia, uruguaia e venezuelana|居住地や出発地から自動適用しない。周辺住民券は別資格|2026-12-12|確定|
|B12|6歳まで無料で写真付原本必要。7歳超との表現もあり、7歳ちょうどは要照会。|[BR園・免除](https://cataratasdoiguacu.com.br/ajuda-e-cuidados/descontos-e-gratuidades/)|até 6 anos…documento original com foto…Acima de 7 anos|学生・高齢者一般半額の制度は適用外。7歳の価格は未確認|2026-12-12|暫定|
|B13|展望歩道の一時閉鎖を告知。|[BR園・閉鎖報](https://cataratasdoiguacu.com.br/blog/passarela-esta-fechada-temporariamente/)|26 de novembro de 2026|2026-11-26の過去の状態。B14で更新|2026-12-12|確定|
|B14|同歩道は11月28日6:30に再開との発表。|[BR園・再開報](https://cataratasdoiguacu.com.br/blog/passarela-reaberta/)|28 de novembro de 2026…reaberta para visitação às 6h30|2026-11-28。BR側の履歴のみ。平常開園時刻や旅行当日の開通保証にしない|2026-12-12|確定|
|B15|Caminho das Bananeirasに一時閉鎖の注記。|[BR園・個別道](https://cataratasdoiguacu.com.br/)|CAMINHO DAS BANANEIRAS…temporariamente fechado|無日付の表示。B14や主要歩道全体に広げない|2026-12-12|暫定|
|B16|12/20～1/31に8時開園だった記事は前シーズン。|[BR園・年末記事](https://cataratasdoiguacu.com.br/blog/parque-abre-uma-hora-mais-cedo-no-ano-novo/)|30 de dezembro de 2025…janeiro de 2026|2025-12-30発表。2026年末から2027年始の特例は不明|2026-12-12|確定|
|B17|発表にはオンライン優先という表現もある。|[BR園・料金発表](https://cataratasdoiguacu.com.br/blog/valor-ingressos-para-2026/)|preferencialmente on-line|2025-12-19。B09と併読し、現地窓口に頼らない|2026-12-12|確定|

### 出入国と旅行安全

|ID|判断材料|直接資料|短い原文|発表・適用・単位・制限|確認日|状態|
|---|---|---|---|---|---|---|
|E01|一般観光の許可期間の説明は最長3か月。原則有効な旅券等。|[AR移民局](https://www.argentina.gob.ar/migraciones/documentacion-para-ingresar-al-pais-como-turista)|TRES (3) MESES…Pasaporte (vigente)|滞在資格の一般枠。全旅券の無査証を意味しない。再入国時の期間更新は保証外|2026-12-12|確定|
|E02|英国市民普通旅券で観光90日以内査証不要、予定滞在全期間有効な旅券。ARでは入国印を省略。|[英国FCDO・AR](https://www.gov.uk/foreign-travel-advice/argentina/entry-requirements)|duration of your stay…up to 90 days…no longer stamp|英国発の通常観光。二重国籍等別|2026-12-12|確定|
|E03|米国の通常の観光で90日以内は査証不要。|[米国務省・AR](https://travel.state.gov/en/international-travel/travel-advisories/argentina.html)|No visa is required for visits of 90 days or less|渡航情報2026-07-10発出。公用・外交旅券別|2026-12-12|確定|
|E04|カナダ一般旅券は観光査証不要。滞在中有効な旅券。|[カナダ政府・AR](https://travel.gc.ca/destinations/argentina)|Tourist visa: not required|2026-12-08更新。旧一覧の相互手数料注記は現行額に採用しない|2026-12-12|確定|
|E05|豪州一般旅券、観光90日以内無査証。期間内の出国予定を示す。|[豪州政府・AR](https://www.smartraveller.gov.au/destinations/americas/argentina)|up to 90 days without a visa…return or onward ticket|2026-12-02更新。片道入国で帰路証明を忘れない|2026-12-12|確定|
|E06|外国人は滞在の全期間をカバーする有効な医療保険を用意。|[AR領事部・保険](https://cbeij.cancilleria.gob.ar/es/seguro-m%C3%A9dico-obligatorio-para-extranjeros)|seguro médico vigente por la totalidad del plazo|DNU 366/2025、領事案内2026-02-10更新。証書を携行|2026-12-12|確定|
|E07|宣誓の規定は実施の法規整備が適用条件。|[移民法25.871・34条、123 bis](https://www.argentina.gob.ar/normativa/nacional/ley-25871-92016/actualizacion)|una vez reglamentada su implementación|実施規則、全員共通の提出方法・期日は未確認。保険自体と分ける|2026-12-12|暫定|
|E08|13歳未満で親権者等・許可された第三者の同伴も出迎えもない場合に入国許可書が必要。|[AR移民局・未成年](https://www.argentina.gob.ar/servicio/autorizacion-de-viaje-para-menores-de-edad)|TRECE (13) años…un tercero autorizado|国籍・入国資格を問わない。片親旅行の全条件を網羅しない|2026-12-12|確定|
|E09|AR居住の17歳以下の出国には同行しない親の書面許可。1年以上滞在した非居住児も同扱い。|[英国FCDO・出国](https://www.gov.uk/foreign-travel-advice/argentina/entry-requirements)|resident in Argentina…1 year or more|英国向け案内。短期の外国人家族へ一律適用しない|2026-12-12|確定|
|E10|英国市民普通旅券の観光は90日以内無査証。入国時から旅券残存6か月以上、入国印確認。|[英国FCDO・BR](https://www.gov.uk/foreign-travel-advice/brazil/entry-requirements)|at least 6 months…without a visa for up to 90 days…passport stamped|英国発の通常観光。同日でもAR側の条件と別|2026-12-12|確定|
|E11|米国旅行者は出発前にBR査証取得・承認が必要。|[米国務省・BR](https://travel.state.gov/en/international-travel/travel-advisories/brazil.html)|You need a visa to enter Brazil|渡航情報2026-08-31発出、一般観光。日帰り特例は確認なし|2026-12-12|確定|
|E12|カナダ一般旅券でBR観光査証が必要。|[カナダ政府・BR](https://travel.gc.ca/destinations/brazil)|Tourist visa: required|2026-10-26更新。日帰り特例は確認なし|2026-12-12|確定|
|E13|豪州旅行者は査証必要、空港・国境での発給不可。陸路の入出国印を確認。|[豪州政府・BR](https://www.smartraveller.gov.au/destinations/americas/brazil)|Arrange your visa before arrival…entry and exit stamps|2026-12-03更新。日帰り特例は確認なし|2026-12-12|確定|
|E14|旧免除撤廃令11.515の発効は2025-04-10。|[BR大統領令11.982](https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2024/decreto/d11982.htm)|10 de abril de 2025|2024-04-09改正。11.875を廃止、対象旅券の現状はE11～13で照合|2026-12-12|確定|
|E15|2024年4月開始の記述は旧令に基づく。|[BR観光省・過去案内](https://www.gov.br/turismo/pt-br/assuntos/noticias/exigencia-de-vistos-para-cidadaos-de-australia-canada-e-eua-e-adiada-para-abril-de-2024/)|10 de abril de 2024|2024-01-04発表。ページ改訂日2026-06-25だけで現行としない|2026-12-12|確定|
|E16|BR領のパラグアイ国境から20 km以内の不要不急渡航回避。|[カナダ政府・BR危険情報](https://travel.gc.ca/destinations/brazil)|Avoid non-essential travel…within 20 km of the border with Paraguay|2026-10-26更新。AR国境一般の警告ではない。橋・市内経路も照合|2026-12-12|確定|
|E17|指定国境160 km以内の回避助言の詳細欄でFoz do Iguacu国立公園は例外。|[米国務省・BR地域別](https://travel.state.gov/en/international-travel/travel-advisories/brazil.html)|Foz do Iguacu National Park|2026-08-31発出。市街・橋・全送迎を例外と推定しない|2026-12-12|確定|
|E18|三国国境周辺の通過に注意。|[カナダ政府・AR](https://travel.gc.ca/destinations/argentina)|exercise caution when crossing the tri-border area|2026-12-08更新。BR側のE16をAR園へ延長しない|2026-12-12|確定|
|E19|BAのSan Telmo市場と周辺、Palermo等で特に警戒。|[英国FCDO・AR](https://www.gov.uk/foreign-travel-advice/argentina/safety-and-security)|San Telmo Market…Palermo|貴重品管理と夜着の送迎計画。地域全体の渡航禁止とは異なる|2026-12-12|確定|
|E20|登山等は予定活動、ヘリ救助・医療搬送を保険で確認。|[英国FCDO・AR](https://www.gov.uk/foreign-travel-advice/argentina/safety-and-security)|helicopter rescue and medical evacuation|遠隔地・山行。E06の入国手続きとは別|2026-12-12|確定|
|E21|MisionesとCorrientesへ行く生後9か月以上に黄熱接種を推奨。AR入国要件ではない。|[米CDC・AR](https://wwwnc.cdc.gov/travel/destinations/traveler/none/Argentina)|≥9 months old…Corrientes and Misiones…Vaccine is not required|黄熱欄2025-04-23更新。禁忌、乳幼児、帰路・第三国要件は渡航外来で別確認|2026-12-12|確定|
|E22|日本等の無査証記載があるがカナダ相互手数料等を含む古い一覧で、日付も不明。|[AR大使館・旅券一覧](https://esuec.cancilleria.gob.ar/userfiles/v7/Visa%20requirements%20for%20regular%20passports_0.pdf)|Japan…Reciprocity Fee|旧注記の額は不採用。日本旅券はX06優先、EU一括判定にも使わない|2026-12-12|暫定|

### 南部の別案・Ushuaia

|ID|判断材料|直接資料|短い原文|発表・適用・単位・制限|確認日|状態|
|---|---|---|---|---|---|---|
|U01|AEPとEZEからUshuaia（USH）への設定あり。|[JetSMART GO・路線PDF](https://go.jetsmart.com/jetsmartgo-routes-ar-es.pdf)|(AEP) ↔ Ushuaia…(EZE) ↔ Ushuaia|路線表。FTE直行はこの資料で確定できない|2026-12-12|確定|
|U02|市から約5 kmの空港。市街への公共交通なし、タクシー・remise・送迎を手配。|[Ushuaia市・到着](https://turismoushuaia.com/contenidos/como-llegar/?lang=es_AR)|5 km de la ciudad…no cuenta con transporte público|Malvinas Argentinas。所要・料金未確認|2026-12-12|確定|
|U03|訪問可は通年、適期は10月下旬～4月。|[APN・Tierra del Fuego](https://www.argentina.gob.ar/parquesnacionales/patagonia-austral/parque-nacional-tierra-del-fuego/panoramica)|fines de octubre a abril|道ごとの冬季通行は別|2026-12-12|確定|
|U04|3、10、11月は8～20時、12～2月8～21時、4～9月9～18時。|[APN・入退域](https://www.argentina.gob.ar/parquesnacionales/patagonia-austral/parque-nacional-tierra-del-fuego/horarios-como-llegar)|8:00 a 20:00…8:00 a 21:00…9:00 a 18:00|入退域時間。最終のバスを意味しない|2026-12-12|確定|
|U05|Fadul×Maipú発、園内7停留所でAlakush、Bahía Lapataia等。|[APN・定期送迎](https://www.argentina.gob.ar/parquesnacionales/patagonia-austral/parque-nacional-tierra-del-fuego/horarios-como-llegar)|Fadul y Maipú…7 paradas|日付別発車と帰路最終、冬季本数・全区間運賃は要再確認|2026-12-12|確定|
|U06|一般ARS 40,000。|[APN・入場](https://www.argentina.gob.ar/parquesnacionales/patagonia-austral/parque-nacional-tierra-del-fuego/tarifas)|$ 40.000|2026-06-01～、1人1日。Los Glaciaresと異なる公園|2026-12-12|確定|
|U07|観光桟橋発着の通年商品、約3時間から。表示ARS 123,000で港湾料6,000込み。|[Canoero・Isla de los Lobos](https://www.canoerocatamaranes.com.ar/product/navegacion-isla-de-los-lobos/)|muelle turístico…desde 3 hs…123.000…6.000 incluida|2026年の大人Web表示として扱う。時間欄に複数候補、実際の出航枠は未確認|2026-12-12|暫定|
|U08|有効表示は2026-12-31まで。12歳から大人、4～11歳半額、0～3歳無料。12/25・1/1は午前便なし。|[Canoero・運賃表](https://www.canoerocatamaranes.com.ar/tarifas/)|31/12/2026…4 a 11 años…25/12 y 01/01|1人。港湾料について同ページに加算文もあり、U07で二重加算しない。2027年運賃要確認|2026-12-12|確定|
|U09|天候で全体・部分変更あり。予約推奨は少なくとも24時間前。|[Canoero・FAQ](https://www.canoerocatamaranes.com.ar/preguntas-frecuentes/)|sujeto a condiciones climáticas…24hs de anticipación|運航保証なし。両日で公園と船を入替可能に|2026-12-12|確定|

### 宿・税・食事・手配上の補足

|ID|判断材料|直接資料|短い原文|発表・適用・単位・制限|確認日|状態|
|---|---|---|---|---|---|---|
|H01|BAの住所はChacabuco 752。|[Patios de San Telmo・所在地](https://patiosdesantelmo.com.ar/ubicacion/)|Chacabuco 752 , San Telmo|既存ガイドのHotel Patios de San Telmoと照合。室料別|2026-12-12|確定|
|H02|Puerto Iguazú、Avenida Tres Fronteras 650。|[Raíces Esturión・所在地](https://www.raicesesturion.com/contacto)|Av. Tres Fronteras 650|既存ガイドと照合。ターミナル至近とは書かない|2026-12-12|確定|
|H03|El Calafate、Gobernador Moyano 1243。|[Kosten Aike・連絡先](https://www.kostenaike.com.ar/contact_1.html)|Gdor. Moyano 1243|既存ガイドと照合。宿ピックアップを照会|2026-12-12|確定|
|H04|El Chaltén、Avenida San Martín 520。|[Fitz Roy・公式](https://www.hosteriafitzroy.com.ar/)|Av. San Martín 520, El Chaltén|同名施設を区別。営業季・朝食時刻未確認|2026-12-12|確定|
|H05|Ushuaia、Avenida San Martín 746。|[Hotel Cap Polonio・連絡先](https://hotelcappolonio.com.ar/contacto/)|Av. San Martín 746|代替案のみ。港送迎は別|2026-12-12|確定|
|H06|市の料金法施行は2026-01-01。|[BA市・Ley 6928](https://documentosboletinoficial.buenosaires.gob.ar/publico/ck_PL-LEY-LCABA-LCBA-6928-25-7269.pdf)|enero de 2026|2025-11-27議決。2027年税額には流用しない|2026-12-12|確定|
|H07|AR非居住、12歳以上、対象宿で1人1泊1.5単位。1単位＝USD 1相当、宿泊終了前営業日終値のBanco Nación公式売相場。|[同法附属表48条・PDF p.30](https://documentosboletinoficial.buenosaires.gob.ar/publico/PL-LEY-LCABA-LCBA-6928-25-ANX.pdf)|doce (12) años…por persona…1 y ½…dólar estadounidense|2026年。3～5つ星、ブティック、アパートホテル、短期賃貸、クルーズ。宿の法定区分・請求を照合|2026-12-12|確定|
|H08|標準税率21%。|[AR・IVA法28条](https://www.argentina.gob.ar/normativa/nacional/decreto-280-1997-42701/actualizacion)|veintiuno por ciento (21%)|更新法文。税込総額から21%を直接引かない|2026-12-12|確定|
|H09|通常居所が国外の観光客。登録課税事業者の宿泊と室料込みの朝食が対象。|[ARCA・共同決議3971/2016 第1～2条](https://biblioteca.afip.gob.ar/dcp/REAG01003971_2016_12_28)|sin tener su residencia habitual…alojamiento y desayuno|2016-12-28発出。法定滞在期間内。直接契約または認可旅行会社、受益者特定が必要|2026-12-12|確定|
|H10|国外発行の国際クレジット／デビットカードまたは国外からの外貨送金、旅券等と該当時の入国証明を提示。|[同・決済と本人確認](https://biblioteca.afip.gob.ar/dcp/REAG01003971_2016_12_28)|emitida en el exterior o transferencia de divisas…pasaporte extranjero|予約経路とT種請求書・実際の還付処理を確認。現金払いや別食事、都市賦課金を除外|2026-12-12|確定|
|H11|Puerto Iguazúの候補。州民限定施策を外国人向けに使わない。|[Saint George・宿公式](https://www.hotelsaintgeorge.com/Promociones)|Exclusiva para residentes Misioneros|住所は既存ガイドのみ。現行所在地と料金未確定|2026-12-12|暫定|
|F01|BAでカフェ・コン・レチェとメディアルナ2個のセットARS 7,800。|[Los 36 Billares・メニューp.1](https://www.los36billares.com.ar/L36B_salon_ESP.pdf)|CAFÉ CON LECHE con 2 medialunas…$ 7.800|1セット。メニューの税込側を採用、現金特典は引かない。適用終期不明|2026-12-12|暫定|
|F02|エンパナーダ2個と350 mlの清涼飲料セットARS 9,700。|[同・p.1](https://www.los36billares.com.ar/L36B_salon_ESP.pdf)|2 empanadas…$ 9.700|1セット、野菜味対象外。店内例で全日費には外挿しない|2026-12-12|暫定|
|F03|Puerto Iguazúで肉のエンパナーダ2個は12,500の表示。|[Aqva・12月メニューp.1](https://aqvarestaurant.com/wp-content/uploads/2026/12/MENU-AQVA-DIC-26-GF-1.pdf?v=1796131253)|EMPANADAS DE CARNE (2)…12500|2026-12のファイル。1皿、通貨記号がなくARS想定。税や席料は再確認|2026-12-12|暫定|
|F04|Av. CórdobaとCarlos Thays角。月～日12～23時の通常案内。|[Aqva・営業](https://aqvarestaurant.com/contacto/)|Av. Córdoba esq. Carlos Thays.…12:00 – 23:00|休祝日・臨時休業を除く。滝からの帰着後候補|2026-12-12|確定|
|F05|El CalafateのParrilla & Asadorに2人用子羊。|[Casimiro Biguá・メニューp.3](https://casimirobigua.com/wp-content/uploads/2026/11/Menu-Casimiro-Parrilla.pdf)|Cordero Patagónico para 2|Av. Libertador 993。2026-11配置、価格欄を確認できず|2026-12-12|確定|
|F06|El Chalténの夕食候補、10/1～4/30の案内。|[La Vinería Grill・店舗案内](https://elchalten.com/lavineriagrill/)|desde el 1 de octubre hasta el 30 de abril|年指定なしの店紹介。営業時間18～23:30、価格未取得。冬の予算根拠から外す|2026-12-12|暫定|
|F07|正規窓口で開通。キオスク購入でも公式窓口に旅券等を持参。|[Personal・旅行者向け](https://www.personal.com.ar/prepago/turista)|puntos de venta oficiales…DNI o pasaporte|SIM本体・対象プラン、利用日数と人数別の総額未確認|2026-12-12|確定|
|F08|水～日11～18時、最終17:30、月火休。無料、予約不要。|[Museo Casa Rosada・見学](https://www.argentina.gob.ar/secretariageneral/museo-casa-rosada/horarios-e-informacion)|Miércoles a domingos…17.30 h…libre y gratuita…No se requiere reserva|博物館のみ。大統領府の内部公開とは別|2026-12-12|確定|
|F09|小型バッグは最大10 kg・45×35×25 cm。機内用大型は10 kg・55×35×25 cm、通常預入は23 kg・三辺158 cmまで。|[JetSMART・荷物](https://jetsmart.com/ar/es/opcionales)|45cm x 35cm x 25cm…55cm x 35cm x 25cm…23Kg…158cms|車輪・持ち手等込み。小型品と追加機内荷物を区別|2026-12-12|確定|
|F10|航空券購入時の追加機内荷物ARS 9,990から、預入12,590から。|[同・ARS料金表](https://jetsmart.com/ar/es/opcionales)|$9.990 ARS…$12.590 ARS|1個の掲示下限。旅程・購入時期・在庫・区間別精算と運賃内包は未照合|2026-12-12|暫定|
|F11|無料整理券をPatio de ServiciosまたはEstación Cataratasで受取。|[Iguazú・列車券](https://iguazuargentina.com/area-cataratas/tren-ecologico-de-la-selva/)|boleto gratis…Patio de Servicios…Estación Cataratas|一般入園券に含まれる園内列車。I13とF12併読|2026-12-12|確定|
|F12|始発8:30、間隔30～40分という記述が列車専用頁と不一致。|[Iguazú・FAQ](https://iguazuargentina.com/planifica-tu-visita/faqs/)|8:30 h…30 a 40 minutos|専用頁優先。時刻指定の接続を組まない|2026-12-12|暫定|
|F13|FAQには徒歩1 km、B08の紹介には約1.5 km。園内車両区間は約12 km。|[BR園・一般案内](https://cataratasdoiguacu.com.br/ajuda-e-cuidados/informacoes-gerais/)|12km…1km caminhando|起算点差未解決。計画には2時間目安を採用|2026-12-12|暫定|

### 越境判断・現地行動の追加資料

|ID|判断材料|直接資料|短い原文|発表・適用・単位・制限|確認日|状態|
|---|---|---|---|---|---|---|
|X01|BR側のFoz do IguaçuはIGU。AR側のIGRと1文字違う。|[GOL・空港名](https://www.voegol.com.br/br/voos-de-foz-do-iguacu-para-argentina)|Foz do Iguaçu (IGU)|空港識別用。IGU→FTEの根拠にはしない|2026-12-12|確定|
|X02|滝周辺でBR側の盗難に注意。自力旅行者が現地タクシー等でBR・パラグアイ方面へ夜間越境することを強く戒める。|[フランス外務省・AR安全](https://www.diplomatie.gouv.fr/fr/information-par-pays/argentine/conseils-aux-voyageurs-securite)|ne pas passer la frontière de nuit|2026-09-15頁更新。夜間全面通行禁止という意味ではない|2026-12-12|確定|
|X03|米・加・豪の有効な旅券所持者向け電子査証。2か月前の申請を強く推奨。|[VFS・BR申請窓口](https://brazil.vfsevisa.com/homepage?country=Australia)|United States, Canada and Australia…two months before|旅行前に承認要。書類確認・訂正期間も別途見込む|2026-12-12|確定|
|X04|観光電子査証1申請の表示は$80.90。確認済み申請の提出後に最大10営業日と案内。|[VFS・観光査証](https://brazil.vfsevisa.com/tourist-visa.html)|$80.90…up to 10 business days|USD想定。全税を含む最終請求額は未確認。発給保証や申請開始日からの日数ではない|2026-12-12|暫定|
|X05|政府手数料に対するVFS手数料USD 0.90は税別との記載。|[VFS・規約](https://brazil.vfsevisa.com/terms-and-conditions.html)|USD 0.90 (Exclusive of Tax)|X04に含まれる内訳と実際の課税を要確認。重ねて足さない|2026-12-12|確定|
|X06|日本旅券で観光90日以内は査証不要。|[在日AR大使館・査証](https://ejapo.cancilleria.gob.ar/ja/14-%E3%83%93%E3%82%B6%EF%BC%88%E6%9F%BB%E8%A8%BC%EF%BC%89)|滞在期間が90日以下であればビザは必要ありません|日本在住かどうかで判定しない。公用・就労等別|2026-12-12|確定|
|X07|有効な日本のICAO準拠一般IC旅券。観光で連続90日まで免除、2029-09-29含むまでの延長。|[BR外務省・日伯交換公文](https://anttlegis.antt.gov.br/action/ActionDatalegis.php?acao=abrirTextoAto&cod_menu=7739&cod_modulo=422&link=S&numeroAto=29072026&orgao=SGRE%2FMRE&seqAto=001&tipo=ACD&valorAno=2026)|29 de setembro de 2029 (inclusive)…noventa (90) dias consecutivos…passaportes IC da OACI|2026-07-24付。非ICは事前査証、就労等対象外。停止・終了条項あり|2026-12-12|確定|
|X08|フランス国籍で3か月未満、滞在全期間有効な旅券で無査証。|[フランス外務省・AR入国](https://www.diplomatie.gouv.fr/fr/information-par-pays/argentine/conseils-aux-voyageurs-entree-sejour)|moins de trois mois…dispensés de visa|2026-09-15頁更新。90日と同義に書き換えない|2026-12-12|確定|
|X09|フランス人の短期観光は90日未満の免除表記。180日中最長90日、帰路・出国券と帰国日から6か月以上有効な旅券を案内。|[フランス外務省・BR入国](https://www.diplomatie.gouv.fr/fr/information-par-pays/bresil/conseils-aux-voyageurs-entree-sejour)|inférieur à 90 jours…date de retour…période de 180 jours|2026-09-15頁更新。境界日・他国籍に転用しない。E10の起算日と分離|2026-12-12|確定|
|X10|Salto MbiguáでIsla San Martínを見渡す上回廊。|[AR園・上回廊](https://iguazuargentina.com/area-cataratas/circuito-superior/)|Salto Mbiguá…Isla San Martín|開通時に滝の上から見る候補|2026-12-12|確定|
|X11|Plazoleta Dos Hermanasへ。車椅子利用の場合は分岐を左へとの案内。|[AR園・下回廊](https://iguazuargentina.com/area-cataratas/circuito-inferior/)|en silla de ruedas, ir por el camino izquierdo|通行可能時。急階段を前提にしない|2026-12-12|確定|
|X12|ARS 9,000から特典の案内。|[Personal・チャージ](https://www.personal.com.ar/prepago)|Recargá desde $9.000…2 GB para navegar|チャージ最低額やSIM代を含む旅行者向け総額とは判定しない|2026-12-12|確定|
|X13|北部の問い合わせ先はCeferino Fonzo。|[APN・窓口](https://www.argentina.gob.ar/parquesnacionales/patagonia-austral/parque-nacional-los-glaciares/contacto)|Centro de Informes…Ceferino Fonzo|歩道状況と登録先・入域手続きの再照会用|2026-12-12|確定|
|X14|開通道のみ、道中の売店なし。水・食料・防寒具・ライト等を用意。|[APN・登山装備](https://www.argentina.gob.ar/parquesnacionales/patagonia-austral/recomendaciones-para-visitar-el-parque-nacional-los-glaciares)|no hay proveeduría…llevar agua|町を出る前に準備。Poincenot等への宿泊予約とは別|2026-12-12|確定|
|X15|同社にEl Chalténで入園料なしとの表現が残る。|[Caltur・不一致](https://caltur.com.ar/producto/el-chalten-bus-regular/)|no se cobra ingreso al Parque Nacional|P09～11により有料歩道の料金根拠には不採用|2026-12-12|暫定|

### ブラジル側の位置・サービスの照合

|ID|判断材料|直接資料|短い原文|発表・適用・単位・制限|確認日|状態|
|---|---|---|---|---|---|---|
|Y01|ビジターセンターの座標。|[BR園・位置](https://cataratasdoiguacu.com.br/ajuda-e-cuidados/como-chegar/)|-25.613851132673677, -54.47906324839109|運営者掲示。E16の距離判定用。地図用OSM座標とは分離|2026-12-12|確定|
|Y02|Foz do Iguaçu空港の基準点。|[DECEA・SBFI AD 2.2](https://aisweb.decea.mil.br/eaip/A%2020-2026_2026_10_29/eAIP/AD%202%20SBFI-en-GB.html)|253601S 0542906W|2026-10-29版。位置確認だけに使用|2026-12-12|確定|
|Y03|パラグアイ領Presidente Franco、Saltos del Mondayの座標。|[パラグアイ観光局・Alto Paraná資料ALP3](https://senatur.gov.py/wp-content/uploads/2022/08/pedts_alto_parana.pdf#page=187)|Saltos del Monday…25°33'41.4"S 54°38'01.1"W|既存地理データ。公開先2022-08。現行の開園情報・国境線データではない|2026-12-12|確定|
|Y04|Iguazú川とParaná川が境界をなし、Monday川はパラグアイ領。|[AR宇宙活動委員会・衛星画像解説](https://www.argentina.gob.ar/ciencia/conae/educacion-y-formacion-masiva/materiales-educativos/puerto-iguazu-misiones-orbview-3-ohris-25-de-septiembre-de-2006)|límites internacionales…sobre territorio paraguayo, el río Monday|2006-09-25画像の地理解説。国境手続きの根拠にはしない|2026-12-12|確定|
|Y05|120系統はBR側TTUから。|[BR園・市内バス](https://cataratasdoiguacu.com.br/ajuda-e-cuidados/informacoes-gerais/)|120…Terminal de Transporte Urbano|AR宿からの直通や橋での乗継を裏付けない|2026-12-12|確定|
|Y06|交通と主要展望台のバリアフリー案内あり。|[BR園・移動制約](https://cataratasdoiguacu.com.br/ajuda-e-cuidados/informacoes-gerais/)|transportes…principais mirantes|貸出車椅子はビジターセンターで照会。全行程の段差なし保証ではない|2026-12-12|確定|

### 閲覧不能・代替先の記録

|ID|判断材料|直接資料|短い原文|発表・適用・単位・制限|確認日|状態|
|---|---|---|---|---|---|---|
|Z01|越境の詳細ページ。B01の国境センターで代替。|[www.argentina.gob.ar](https://www.argentina.gob.ar/seguridad/pasosinternacionales/detalle/ruta/2/Iguaz%C3%BA-Foz-de-Iguaz%C3%BA)|—|当該経路の本文利用不可。情報が未公開という意味ではない|2026-12-12|閲覧不能|
|Z02|AR入国案内。E01・E02・E06、X06～08参照。|[esuec.cancilleria.gob.ar](https://esuec.cancilleria.gob.ar/en/requirements-entry-and-stay-argentina)|—|当該経路の本文利用不可。情報が未公開という意味ではない|2026-12-12|閲覧不能|
|Z03|在米BR領事館の電子査証案内は認証画面。E11～14、X03～05に分解。|[www.gov.br](https://www.gov.br/mre/pt-br/consulado-sao-francisco/electronic-visitor-visa-e-visa)|—|当該経路の本文利用不可。情報が未公開という意味ではない|2026-12-12|閲覧不能|
|Z04|BR在外公館の国別一覧は認証画面。個別旅券を確認。|[www.gov.br](https://www.gov.br/mre/pt-br/embaixada-abu-dhabi/abu-dhabi-arquivos/english/consular-services/visa/visa-requirements-by-country/visa-requirements-by-country-list-of-countries)|—|当該経路の本文利用不可。情報が未公開という意味ではない|2026-12-12|閲覧不能|
|Z05|在チューリヒBR領事館の案内は認証画面。国別に確認。|[www.gov.br](https://www.gov.br/mre/pt-br/consulado-zurique/deutsch/visa-english-1/vivis_en)|—|当該経路の本文利用不可。情報が未公開という意味ではない|2026-12-12|閲覧不能|
|Z06|IGR発FTE行き販売ページ。A09の逆方向だけでは直行と判定不可。|[jetsmart.com](https://jetsmart.com/ofertas/es-ar/vuelos-desde-puerto-iguazu-a-el-calafate)|—|当該経路の本文利用不可。情報が未公開という意味ではない|2026-12-12|閲覧不能|
|Z07|APN販売案内候補。料金表P09～10へ。|[www.argentina.gob.ar](https://www.argentina.gob.ar/parquesnacionales/venta-de-entradas)|—|当該経路の本文利用不可。情報が未公開という意味ではない|2026-12-12|閲覧不能|
|Z08|APN旧候補経路。料金表へ。|[www.argentina.gob.ar](https://www.argentina.gob.ar/parquesnacionales/venta-de-tickets)|—|当該経路の本文利用不可。情報が未公開という意味ではない|2026-12-12|閲覧不能|
|Z09|APN販売先候補。規約P01・P13へ。|[www.argentina.gob.ar](https://www.argentina.gob.ar/parquesnacionales/ventaweb)|—|当該経路の本文利用不可。情報が未公開という意味ではない|2026-12-12|閲覧不能|
|Z10|San Telmo市場個別頁。場内営業時間を外しA24に変更。|[ventaweb.apn.gob.ar](https://ventaweb.apn.gob.ar/reserva/inicio?dp=02)|—|当該経路の本文利用不可。情報が未公開という意味ではない|2026-12-12|閲覧不能|
|Z11|北部の旧PDF。G18～21、市の地図、APN現行案内を優先。|[argentina.gob.ar](https://argentina.gob.ar/sites/default/files/2019/06/folleto_senderos_zona_norte_pnlg_ingles_2024.pdf)|—|当該経路の本文利用不可。情報が未公開という意味ではない|2026-12-12|閲覧不能|
|Z12|Teatro Colón見学は認証待ち画面。代わりにF08。既存37,000を新行程で使わない。|[teatrocolon.org.ar](https://teatrocolon.org.ar/visitas-guiadas/)|—|当該経路の本文利用不可。情報が未公開という意味ではない|2026-12-12|閲覧不能|
|Z13|San Telmo市場個別頁。場内の営業時間を外しA20～21へ。|[turismo.buenosaires.gob.ar](https://turismo.buenosaires.gob.ar/es/otros-establecimientos/mercado-san-telmo)|—|当該経路の本文利用不可。情報が未公開という意味ではない|2026-12-12|閲覧不能|
|Z14|Caminito観光頁。追加観光に必須化しない。|[turismo.buenosaires.gob.ar](https://turismo.buenosaires.gob.ar/en/atractivo/caminito)|—|当該経路の本文利用不可。情報が未公開という意味ではない|2026-12-12|閲覧不能|
|Z15|オベリスク散策案。A20～21で代替。|[turismo.buenosaires.gob.ar](https://turismo.buenosaires.gob.ar/en/atractivo/1030am-obelisk-and-heart-city)|—|当該経路の本文利用不可。情報が未公開という意味ではない|2026-12-12|閲覧不能|
|Z16|BA市の宿泊賦課金案内。法律H06～07を使用。|[turismo.buenosaires.gob.ar](https://turismo.buenosaires.gob.ar/es/article/derecho-de-uso-urbano)|—|当該経路の本文利用不可。情報が未公開という意味ではない|2026-12-12|閲覧不能|
|Z17|BA市法令検索の個別経路。法・附属表PDFへ。|[boletinoficial.buenosaires.gob.ar](https://boletinoficial.buenosaires.gob.ar/normativaba/norma/829858)|—|当該経路の本文利用不可。情報が未公開という意味ではない|2026-12-12|閲覧不能|
|Z18|Saint Georgeの公的観光掲載は確認画面。H11の条件以外を採らずH02に。|[visitiguazu.travel](https://visitiguazu.travel/cat-alojamiento/hotel-saint-george/)|—|当該経路の本文利用不可。情報が未公開という意味ではない|2026-12-12|閲覧不能|
|Z19|Saint Georgeの位置候補URL。住所の確認不可。|[www.hotelsaintgeorge.com](https://www.hotelsaintgeorge.com/Ubicacion)|—|当該経路の本文利用不可。情報が未公開という意味ではない|2026-12-12|閲覧不能|
|Z20|同連絡先候補。住所の確認不可。|[www.hotelsaintgeorge.com](https://www.hotelsaintgeorge.com/Contacto)|—|当該経路の本文利用不可。情報が未公開という意味ではない|2026-12-12|閲覧不能|
|Z21|同英語版候補。住所の確認不可。|[www.hotelsaintgeorge.com](https://www.hotelsaintgeorge.com/en/Location)|—|当該経路の本文利用不可。情報が未公開という意味ではない|2026-12-12|閲覧不能|
|Z22|Misiones州旧施設資料。H02を優先。|[misiones.tur.ar](https://misiones.tur.ar/wp-content/uploads/2025/08/ICB_Brochure_INGLES_2025.pdf)|—|当該経路の本文利用不可。情報が未公開という意味ではない|2026-12-12|閲覧不能|
|Z23|Circusの既存予約エンジン例。過去の検索条件も今回と異なり不採用。|[wubook.net](https://wubook.net/wbkd/wbk/?lcode=1726599458&dfrom=30/01/2027&nights=4&lang=en)|—|当該経路の本文利用不可。情報が未公開という意味ではない|2026-12-12|閲覧不能|
|Z24|La Tablitaの献立は認証待ち。F05で料理を確認、価格保留。|[la-tablita.com](https://la-tablita.com/menu-la-tablita/)|—|当該経路の本文利用不可。情報が未公開という意味ではない|2026-12-12|閲覧不能|
|Z25|Aqvaの別ホスト。公式営業案内F04と現行PDFのF03で解決。|[www.aqvarestaurant.com](https://www.aqvarestaurant.com)|—|当該経路の本文利用不可。情報が未公開という意味ではない|2026-12-12|閲覧不能|
|Z26|AqvaのパラメータなしPDF。現行公式メニューからリンクされたF03を読めた。|[aqvarestaurant.com](https://aqvarestaurant.com/wp-content/uploads/2026/12/MENU-AQVA-DIC-26-GF-1.pdf)|—|当該経路の本文利用不可。情報が未公開という意味ではない|2026-12-12|閲覧不能|
|Z27|El FederalのPDF。F01～02に代替。|[www.losnotables.com.ar](https://www.losnotables.com.ar/cartas/carta-el-federal.pdf)|—|当該経路の本文利用不可。情報が未公開という意味ではない|2026-12-12|閲覧不能|
|Z28|Pulpería旧PDF。F01～02に代替。|[media.pulperia.ar](https://media.pulperia.ar/public/2026/05/Menu-Pulpero-Mayo-2026.pdf)|—|当該経路の本文利用不可。情報が未公開という意味ではない|2026-12-12|閲覧不能|
|Z29|BR自治体交通案内。X01の空港表記を採用。|[turismo.capanema.pr.gov.br](https://turismo.capanema.pr.gov.br/p/meios-de-transporte)|—|当該経路の本文利用不可。情報が未公開という意味ではない|2026-12-12|閲覧不能|
|Z30|日本外務省の携帯向けページ。X06に代替。|[www.anzen.mofa.go.jp](https://www.anzen.mofa.go.jp/m/mbimmigration_241.html)|—|当該経路の本文利用不可。情報が未公開という意味ではない|2026-12-12|閲覧不能|
|Z31|パラグアイ国境ポリゴン取得不可。Y01～04で上限距離を概算。|[visor.infona.gov.py](https://visor.infona.gov.py/server/rest/services/sigi_limites/departamentos/FeatureServer/0/query?where=UPPER%28nom_dpto%29%3D%27ALTO+PARANA%27&outFields=nom_dpto&returnGeometry=true&outSR=4326&geometryPrecision=5&f=geojson)|—|当該経路の本文利用不可。情報が未公開という意味ではない|2026-12-12|閲覧不能|
|Z32|San Telmoの個別頁。A24の市公式散策案で代替。|[BA市観光局・個別頁](https://turismo.buenosaires.gob.ar/en/atractivo/san-telmo)|—|本文を取得できず|2026-12-12|閲覧不能|
|Z33|Plaza Dorregoの個別頁。A24の市公式散策案で代替。|[BA市観光局・個別頁](https://turismo.buenosaires.gob.ar/en/otros-establecimientos/plaza-dorrego)|—|本文を取得できず|2026-12-12|閲覧不能|
|Z34|San Telmo Marketの個別頁。A24の市公式散策案で代替。|[BA市観光局・個別頁](https://turismo.buenosaires.gob.ar/en/otros-establecimientos/san-telmo-market)|—|本文を取得できず|2026-12-12|閲覧不能|
|Z35|Defensaの個別頁。A24の市公式散策案で代替。|[BA市観光局・個別頁](https://turismo.buenosaires.gob.ar/es/otros-establecimientos/calle-defensa)|—|本文を取得できず|2026-12-12|閲覧不能|

## 7　確認範囲と保留の扱い

- **台帳の読み方**　208行のうち133行は記載を確認、36行は暫定、4行は主張を確認できず、35行は閲覧に失敗した経路。本文を読めた資料のURLは119件。1ページを複数回引用した場合も、各行の抜粋に対応する主張だけを扱う。未確認の細目は各行の条件欄にも記録した。閲覧不能は施設や制度の不存在を意味しない。
- **取得上の差**　APNの販売画面は入力・読込表示まで。申込みはしていない。運営FAQ・バス表・Casimiro Biguá・AqvaのPDFは、直リンクでの取得が安定しなかったため、各発行者の案内ページにあるリンクから読めたものを使用。地図・PDFでは表の行、列、単位を照合した。検索抜粋だけの金額を採用していない。
- **別担当の再確認**　公園料金・決議、両岸の閉鎖履歴、越境・国籍別要件、氷河の時間、町間ダイヤ、送迎、税の抜き取り。独立担当は最初の148行と泊数・費用を点検し、回廊最終の食い違いを発見。I11を暫定へ変更し、B02の未成年条件とD5のガイド優先を補った。担当の環境ではA10、I02～04、I16、F12は同じURLを再現できず、調査側が読んだ本文を使用。続いて独立担当が航空資料3件を加える前の205行のID・列数・URL欄を再点検し、G20・F01のPDF表、X07の公文、Y01～04の距離計算等を照合。最終208行は作成側で再点検した。全件の根拠を独立に検収したものではない。
- **この先の検収**　最終稿で変動情報を再読し、日付別の運航・年末の特別時間・季節改定・徴収方法・実際の販売条件を確定する。今回の結果は調査資料であり、記事化・予約・購入・公開の承認を示さない。
