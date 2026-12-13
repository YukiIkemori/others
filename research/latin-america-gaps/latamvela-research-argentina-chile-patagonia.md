# アルゼンチンとチリのパタゴニア越境調査メモ

対象は El Calafate（以下 E、アルゼンチン＝AR）と Puerto Natales（以下 N、チリ＝CL）。2026-12-12 UTC 調査。対象日未指定のため、南半球の夏、外国在住の普通旅券の成人旅行者2人、1室、路線バス、両国で公園に各1日、片道で抜ける旅を仮定。旅程・余裕時間・削る順は編集上の提案。販売可能性、乗継保証、入国許可を意味しない。英語記事化前の日本語資料。



## 編集上の位置と判断

- 読者が先に決めるのは、出発する国と帰路のフライトに乗る国、どちらの公園を外せないか、チリで山中泊をするか、手持ちの旅券で再入国できるか。検索想定は「エル・カラファテからプエルト・ナタレスへ直行できる曜日」「反対方向の朝便」「食べ物を持ち込めるか」「公園券の買い方」。実測した検索需要ではない。
- 推奨範囲は両町間の片道と両側の日帰り観光。国際線発着都市での宿、イグアス、El Chalténを含めない。仮置きはアルゼンチンの行程枠、相手国の拠点は `chile/puerto-natales-and-torres-del-paine`。英語版の将来の地図・宿欄・日割りで泊数を一致させる。地図や原稿は今回の対象外。
- [LatamVela main](https://github.com/YukiIkemori/latamvela/tree/64ebef8633b4342c9ff1a9419fabfdbc6c79f70f) の `64ebef8633b4342c9ff1a9419fabfdbc6c79f70f` をGitHubで読み取り。手元の5230b58とは区別した。`AGENTS.md`、`CLAUDE.md`、`docs/english-edition-rules.md`（特に1～9、14）、`docs/expansion-2026-12.md`、両国の `docs/editions/` と `docs/precheck/<国>/english-claims.json` を参照。引継書 `latamvela-remaining-handover.md` §2-3（Library ID `libfile_fde3_f-d020cbd4be8c8191b3386d5ec043a0bb_03bf9b738d248191b0094c5f8dac2632`）に従い、既存宿からだけ選ぶ。Stay22以外の販売枠は想定しない。
- 参照した[アフリカ版の越境計画](https://github.com/YukiIkemori/africa/blob/5dc8446a3fa1e6e9efa5e72877f0ced256a84de3/docs/multi-country-plan.md)の片道・前後泊の設計と、AsiaVelaの[調査索引](https://github.com/YukiIkemori/mononippon/blob/528797e93958484c011acea06305290c9d062e67/asiavela/docs/research/next-2026-11/README.md)・[事実台帳の指示](https://github.com/YukiIkemori/mononippon/blob/528797e93958484c011acea06305290c9d062e67/asiavela/docs/runbooks/sea-rail-briefs/research.md)は形式の参考。LatamVelaの規則を優先し、原文短片・条件・確認日・未解決点を分けた。

## 日付を先に当てた検算

**7日6泊・両方向ともD4を越境専用日にする。** 旅行日は暦と営業予定を検算するための例。英国・豪州の成人普通旅券、短期観光、AR・CLの居住資格・二重国籍なし、直近21日間にI18～20の対象国への滞在歴なしを仮定。FTEはEl Calafate、PNTはPuerto Natales、PUQはPunta Arenas、SCLはSantiago、AEPとEZEはBuenos Airesの別空港。1月のPNT空港の営業予定はA03、旅券条件はI01～22。バスはBus-Sur、両都市で3泊ずつ。公園内では泊まらない。

|日|AR→CL・2027年1月|CL→AR・2027年1月|
|---|---|---|
|D1|17日(日) FTE→宿、越境券と氷河送迎を再点検。E泊|16日(土) PNT→宿、翌朝の公園行きバスを再点検。N泊|
|D2|18日(月) 氷河・展望回廊、E泊|17日(日) Pudeto・Salto Grande、N泊|
|D3|19日(火) 天候予備、国境・集合時刻・SAG実通過地確認。E泊|18日(月) 天候予備、TUM・AR入国用の保険証明等を整理。N泊|
|D4|20日(水) 07:00集合、08:00 E発。国境2国の手続、13～14時は目安。N泊|19日(火) 06:30集合、07:30 N発。国境2国の手続、12:30～13:30は目安。E泊|
|D5|21日(木) Pudeto・Salto Grande。N泊|20日(水) 氷河・展望回廊。E泊|
|D6|22日(金) 予備、空港送迎確認。N泊|21日(木) 予備、空港送迎確認。E泊|
|D7|23日(土) PNT発想定、宿泊なし|22日(金) FTE発想定、宿泊なし|

- **曜日を先に固定**。2027年1月16・23日はPNT営業予定内、18～21日は閉鎖予定（A03～07）。空港営業日と搭乗できる日は別。水曜のE発から週末のPNTへ、逆は週末のPNTから火曜の越境へつなぐ。早い公園バスを国際便到着日に置かない。D1とD7は町発着の旅行日、国際線で出国するなら別切りの前夜をさらに付ける。
- **6日5泊**。E2＋N3なら1/18 E着、19氷河、20越境、21公園、22予備、23発。N3＋E2なら1/16 N着、17公園、18予備、19越境、20氷河、21発。どちらも氷河日を取り直す余地なし。これ以上詰めない。
- **同じ国へ戻る9日8泊**。E発は1/17開始、1/20水にN、1/23土にE、1/25発でE3・N3・E2。N発は1/16開始、1/19火にE、1/22金にN、1/24発でN3・E3・N2。両案とも越境2日、2回分の国際バス、戻る国への再入国、E発の乗車料1回。最後の丸1日を欠便に備える。Eが発着地ならFTE送迎は往復条件を照合。別国発着の小計の単純な倍額は不可。
- **Wを選ぶ場合**。町泊公園日を4泊5日の山中行程に置き換える別案。E3＋N1＋山4＋N2で11日10泊、逆はN1＋山4＋N2＋E3で11日10泊。山はCentral 2、Los CuernosまたはFrancés 1、Paine Grande 1。最終日の湖上移動→PudetoのバスはT22～24の確認が前提。D4の曜日やPNT利用日を7日案から流用しない。山中泊の確保、入園、船、バス、天候と最終歩道時間がそろうまでは仮案。

## バスの選び方と乗降

時刻は各都市の現地時刻。SHNの換算とチリ航空当局のMagallanesの通年時刻はともにUTC−3（X01～02）。時差0で検算し、航空券や端末がSantiagoの時刻に切り替わっている場合は現地表示を再確認する。

|Bus-Sur片道|直接便ページでの朝|午後|予約時に確かめること|
|---|---|---|---|
|E→N|通年欄 水・金・日08:00|11～3月 火・木・土16:30|EのTerminal Omnibus、Saint Exupéry 87で乗車。NはTerminal Rodoviario、Av. España 1455を降車の目安として宿へ。番線は券指定|
|N→E|4～8月と11～3月欄 火・木・土07:30|11～3月 火・木・土15:30|Nの同ターミナル発。EはSaint Exupéry 87のターミナルに営業所あり。E到着の正確な降車地は未確認。迎車を確定する前に券面で照合|

B01～12・15～20。年のないページの通年表現、N発9～10月の欄欠落、英語PDFの10月開始と15:30 AM、スペイン語11月表の15:30 HRSを区別。午後便を10月から必ず運行とはしない。2026年低季版（B22）を翌冬に転用しない。曜日・指定日・運賃が一致する会社の販売表示を採る。

**移動日に残す余裕**。国際便は1時間前着。E発08:00なら07:00集合、営業所の07:15開店表示より早い。先に乗車券を用意し、旅券・保険・入国書類は手元へ。荷札と車両を確認。5時間と6時間の記載からD4の到着目安を計算したが、遅延上限はない。午後便はE→Nが21:30～22:30、逆は20:30～21:30の計算。夜間のチェックイン・食事・送迎が難しいなら朝便に寄せる。国際便変更は72時間前までの条件を読み、法令上の入国拒否や自己都合の乗り遅れを運休と混同しない。

**公園からそのままEへ**。B13・14・21は別枠。火木土、Pudeto14:30発→Cerro Castillo15:45頃、N15:30発のバスに16:15頃乗換→E20:30頃。待ちは名目30分。Bus-Sur同士の指定接続で2枚購入、ネット購入者は会社に事前通知、当日もRío Don Guillermo通過を再確認。直行国際便は一般の中途乗降なし。行程中の全荷物の扱いと遅延時の保護を確認できない限りN前泊を残す。逆向きの公園直行には使えない。

## 書類、申告、国境の順序

**比較対象**は成人、単一国籍、短期・非就労観光。英国は一般のBritish citizen旅券、豪州は一般のAustralian citizen旅券。英国政府の説明は英国発の一般渡航向けであり、入国先の当局資料も併読。外交・公用・緊急旅券、難民文書、二重国籍、居住者、未成年、他国旅券の可否はこの2例から判定しない。必要な査証・再入国回数・期限は往復前に個別確認。片親同伴等では公証許可、出生・親権証明の要否も照会する（I21）。

|旅券|ARへ（初回・CLからの再入国）|CLへ（初回・ARからの再入国）|
|---|---|---|
|英国|観光90日まで免除、滞在全期間有効（I01～03）|90日まで免除、予定出国日より後が旅券期限（I06～07）|
|豪州|観光90日まで免除、有効旅券、復路・第三国行きの券と目的説明。最低残存期間の指定なしという領事記載（I04～05）|2025-09-17から免除。表と豪政府は90日まで、メルボルン領事館は90日未満。短期例は両方に入る。90日目は個別照会。旅券期限内の許可（I06、08～10、21～22）|

- ARの最長3か月という資格の一般説明と国別の90日を置換しない。CLの一般枠も実際の許可日数が上限。往復しても新たな90日が与えられる保証はない。CLの資力はI16～17により1人1日USD 46相当。3泊を到着・出発日込み4日で準備する例ならUSD 184、2人USD 368。銀行口座写し等の準備額で、徴収費には入れない。
- **CLの臨時措置**（I18～20）。2026-12-09官報、2027-01-31までの措置は延長・変更・解除を要監視。直前21日以内にコンゴ民主共和国にいたチリ非居住の外国人は原則入国制限。AR経由でも直近の渡航歴を調べる。チリ居住資格のある該当者はコンゴ民主共和国を出て21日に達するまで居所隔離。追跡対象になり得るのは同国と指定9か国（アンゴラ、ブルンジ、中央アフリカ、コンゴ共和国、ルワンダ、南スーダン、タンザニア、ウガンダ、ザンビア）。国籍や居住を問わず最終対象国出国から21日まで。通常観光に人道・通過例外を当てにしない。
- **ARの保険**（I04・11～13）。滞在全期間有効な医療保険の証明を携行し、再入国後の滞在終了まで含むか確認。北京の領事案内は義務、在豪・在スウェーデンの記述は推奨。宣誓提出の実施条件は別で、施行規則・現地運用・書式を今回一律には確定できない。診療費の条件を入国審査の証明手段に置き換えない。

以下は旅行者が終えるべき手続の順で、建物内での窓口順、全員の降車・全荷物の出し方、再乗車の待ち時間は当日の係員と乗務員に従う。車両が出発する前に自分の出入国記録と書類の返却を確認する。

1. **E→Nの前日**。会社に通過予定地を確認し、[SAG公式入口](https://www.ingresoachile.cl/)から本人ごとに前日以降に申告。前日を締切にしない。紙と電子の案内、年齢表現の差はQ01～04、08～10、15。18歳も本人分を用意、同伴児の荷物も申告に入れる。申告済みの控えを保存し、経路変更や接続不良は検査前に係員へ。認証・送信や当日紙が必ず入手できるかは未検証。
2. **AR出国→CL入国**。ARでは旅券と入国時記録、必要な出国税関手続。CLではPDIに旅券・該当査証、宿・資力・次の移動の証明を提示できるようにし、TUM（観光カード）と期限を確認して保管。Aduanas・SAGに必要な申告を示し荷物検査を受ける。個包装のチーズ・蜂蜜・ドライフルーツや植物製土産も該当ならSí。迷えば見せる。車内軽食の残りも点検し、生果物、肉、手作り弁当は越境前に整理し、昼食は到着側で買う。申告しても処分される場合がある。
3. **N→E**。CLではTUMを出国審査に返す。紛失時はPDIで再発行を先に手配。ARでは入国審査、旅券・必要査証・帰路資料・保険等を準備。入国印だけを待たず、[DNMの直近通過記録](https://www.migraciones.gob.ar/transitos/index.php)も保存。ARCAの税関とSENASAの申告・検査へ（I14～15、Q05～06、14）。生鮮果物、野菜、自家製品等は持ち込まない。包装済みでも品目別条件あり。CL向けのSAG控えでは代用不可。AR国内移動にもPatagonia防疫線がある。
4. **高額の現金など**。成人一般でCL入出国はUSD 10,000相当超、AR入国は同額以上。AR出国で外貨等は同額未満、ARS建ての申告は別手続。対象資産、申告書、未成年条件はQ06・07・11～13を分ける。携行品免税枠はこの現金基準とは別。

## 雪・強風・通行止めが出た時

- **同じ国境の新旧名と別の迂回先**。Río Don Guillermo（旧Cancha Carrera、CL側はCerro Castillo近く）は同じ1か所。代替候補はDorotea（Río Turbio側）とLaurita–Casas Viejas（28 de Noviembre側）。X03～09で地域と車種区分、Q01で申告対応を確認。3か所とも同じ便が選択できる保証はない。乗客だけで別の検問へ移らず、運行会社が変更を確定した時に申告地と再集合場所を照合する。
- **時間差を消さない**。X10の4月とX11の6月はチリ側の過去の案内、X12のDoroteaはAR入管窓口の08～17時。チリ側の22時記載を「22時まで越境可」と使わない。最新の両側の入・出別時刻、車種、臨時規制、列の受付終了を照合できないなら出発を延期する。前夜と朝にX13～15、20、25、バス会社と公園を確認し、更新日が古い画面は当日情報として扱わない。
- **路面**。RN40とRP30の分岐付近には舗装区間があるが、2026年8月の州報はRP30に未舗装8km、泥と霜を記録（X16～17）。この8kmは当時の区間表示で、当日バスの確定経路や全線の未舗装距離ではない。着雪・凍結・視界悪化時は無理に出ない。冬の園内道路の装備条件はG08、夏の強風と横風はX23～24。CL公園側Y-156は2028年10月までの工事計画と迂回路あり（X21～22）。国境閉鎖と園内道路の一部閉鎖を別に判断する。
- **E発1/20の運休**。木21日16:30が取れるならEを1泊増やし、Nを2泊にして22日を公園日へ。遅着後の早朝移動、Nの遅いチェックイン、改めて24時間以上前の入園券と帰路バスの確保がそろう場合のみ。金22日の朝便まで延びると23日発の前に丸1日は残らず、出発延期か公園見送り。
- **N発1/19の運休**。15:30が運行し席があればその日のうちに移れる可能性。終日休止で同社の次候補が木21日なら、22日発を維持したまま氷河終日は不可。1/20水の別社B18を前日に照合するか、Nを2泊増、Eを2泊にして22日氷河・23日以降の出発へ（N5＋E2で最短8日7泊）。AR滞在中の医療保険、CL滞在期限、航空券と宿も更新。朝の国際バスを逃したあと同日06:30の別社便には戻れない。
- **両国とも荒天**。D3・D6は再手配の時間であり、前売券の無料日付変更ではない。氷河・園内が休止なら宿と送迎先へ連絡して町で待機。閉鎖区間の徒歩通過、日没後の自走、悪天候時の別登山は提案しない。翌便の有無によって予備1日では足りない。

### 自走か空路に切り替える条件

1. **ARで借りる車**。C01～03。Eで対象車の配車、国境許可、認定運転者、両国での免許・国際運転許可証の要否、契約・車検・登録証、賠償保険、SOAPEX適用、未舗装路と冬用装備の除外を確認。Localizaの条件なら72営業時間以上前に申請し、USD 200は許可料のみ、AR返却。N片道で車を置いて飛ぶ案には使えない。往復で再入国条件と返却日を確保する。
2. **CLで借りる車**。C04～07。N発で許可と書類を受け取り、両国税関で一時出入記録を残し、承認された返却で手続が閉じるか確認。Rueda Sobre La Patagoniaは国際許可CLP 95,000を提示、E側への返却は事前認可と別のCLP 480,000表示あり。金額の重複、保険範囲、税、敷金、給油、車両代は見積り前に加算しない。72営業時間は単なる3暦日と見なさない。4～5時間の運転目安を通関込みの確定時間にしない。直前運休の代替に無許可の車は使えない。
3. **PNTが使えない時のCL国内代替**。PUQ（Punta Arenas）へ飛ぶか、そこから出る。市内Av. Colón 842⇄NのバスにPUQ途中乗降の扱い（A08～09、12～13）。空港からNは乗車のみ、Nから空港は降車のみ。市内発の時刻をPUQ発と読まない。市間3時間15分に加え実便の空港時刻・手荷物・チェックイン締切を確認し、遅い到着や早い出発はPunta Arenasを1泊追加して組み替える。これは国際バスに乗れない時の国境迂回にはならない。
4. **陸路自体を避ける時**。確認できた区間をばらして再検索する。E→FTE→Buenos Aires（EZE優先、AEPなら空港間移動）→SCL→PNTまたはPUQ→N、逆はN→PNT/PUQ→SCL→Buenos Aires→FTE→E（A01～13）。FTEとチリ南部の直行便があるとも、ないとも断定しない。通し発券、空港一致、荷物、国際線入出国を確認し、別切りならBAとSantiagoで各1泊を仮置き、7日例の移動日を3日へ延ばすと9日8泊。空席や天候次第でさらに延びる。両都市に飛ぶ資金か日数を確保できなければ片国に絞る。

## 公園の組み立てと購入順

1. **旅券と交通**。入国・再入国条件、保険、直近の渡航歴を確認し、越境日の運行日、初日の到着と最終出発、PNT営業日、両園訪問日に空きが合う組み合わせを同時に調べる。Wを選ぶ場合はこの時点で山中泊の連続枠を最優先し、Las TorresとVérticeを突合。町泊の主案は国際バスと出入りの便、取消条件のよい宿を同じ日付で押さえる。座席種別、国際便の変更期限と集合を記録。
2. **AR側**。E市内対象宿からの往復ガイドなら9時頃出発、RP11で南部の氷河へ。指定回廊から展望、昼食を挟み17時頃町へ。昼食・船・氷上歩行は見積り別。送迎を決め、日付・名義・一般区分・対象入口を照合して[APN販売サイト](https://ventaweb.apn.gob.ar/)で南部の入園券を手配。現地払いの場合は当日の窓口と決済条件を再確認。G01～08、X23。冬も入域時間設定はあるが、道路・バス・ツアー利用可能性は各別。
3. **CL側**。まずN⇄Pudetoのバスを往復照合、次いで[Pases Parques](https://www.pasesparques.cl/es/torres-del-paine-300/parque-nacional-torres-del-paine-3412)で訪問日の券を少なくとも24時間前までに購入（T01～09）。D2訪問は旅行開始前、D5訪問はD4の早朝出発より前、実務上はD3までを目安にする。直前の天候変更で当日再購入できる前提は不可。E側のAPN券・氷河商品と共通ではない。予約画面で2027料金を確定し、払い戻し不可と宿条件を分ける。
4. **CL日帰りの検算**。Nターミナル07:00発、Laguna Amarga付近09:00／09:10、Pudeto10:00／10:10頃。車内案内で入園手続・乗り直しを確認。14:30復路なら後の到着から4時間20分。30分前に停留所へ戻る自主余裕を取ると残り3時間50分で、バス遅延や歩道口までの移動はさらに差し引く。Salto Grandeのみを主眼に、復路N17:05頃。Cuernosまでの2～4時間と休憩は、19:30復路・21:30頃N着を確保できる時に限定する。日没と歩道の閉鎖時刻が先。歩行後の待機場所と帰路が確認できなければ短い案へ。一般券でGrey区間や船が含まれる扱いにしない（T10～11・15～20）。
5. **季節を変える場合**。9～4月という公園バス欄は冬便の裏付けにならない。5～8月は低季便と認定ガイドを含む現地移動・往復の販売が判明するまで単純に移さない。夏でも荒天で閉鎖され得る。Base TorresやWの日は別設計で、短い展望台の時間を流用しない（T12～14・21～24）。1人旅は歩行同行者や認定ガイドを手配し、同室費を機械的に半額としない。歩行に制限がある場合は車両の乗降と実際の歩道状況を両方確認する。
6. **前夜と当日**。国境、道路、天気、公園、バス、航空会社の発表を再確認。変更可能なうちに迂回・延泊・片国化を決め、券・旅券控え・宿住所・保険・公園地図・申告控えを端末に保存。国境で係員から返却された書類を確認してから再乗車する。

## 宿候補と計算できる範囲

|町と宿|7日例のチェックイン→アウト|確保する条件|
|---|---|---|
|E・Hotel Kosten Aike（H01～02）|順1/17→20、逆1/19→22。いずれも3泊|Gobernador Moyano 1243、標準ダブルを2人1室。FTE相乗り、氷河送迎の対象、07:00集合に合う移動と早い朝食・精算を確認|
|N・Hotel Costaustralis（H03～05）|順1/20→23、逆1/16→19。いずれも3泊|Pedro Montt 262、Doble Standardを2人1室。空港・ターミナル送迎受付があり、06:30集合や夜の戻りも送迎できるか料金と併せて確認|

**会計用の部分小計**。各欄は出典表示を並べた計算例。2027年1月確定運賃やオールイン予算にはしない。1人分を2倍するものだけを下表に置く。

|項目|1人|成人2人|根拠・範囲|
|---|---:|---:|---|
|FTE送迎片道（順は到着、逆は出発）|ARS 17,000|ARS 34,000|A01|
|Glaciar Perito Morenoガイド付き往復|ARS 85,000|ARS 170,000|G04～05、対象宿・シーズン料金|
|Los Glaciares一般入園1日|ARS 50,000|ARS 100,000|G03|
|**AR側の上記計**|**ARS 152,000**|**ARS 304,000**|乗車料別|
|越境バス片道セミカマ|CLP 40,000～|CLP 80,000～|B03～05|
|N⇄Pudeto往復券|CLP 35,000～|CLP 70,000～|T18|
|**CLP建て2件計**|**CLP 75,000～**|**CLP 150,000～**|CL入園別。片道2枚なら計76,000／152,000から|

- E発のみB06かB07。1人単位と窓口で確定した場合の追加額はARS 3,000／2人6,000または4,000／2人8,000。両方足さない。現金を準備し窓口で当日額を照合する。N発の手数料が無料との判断もしない。
- 別見積りは両町の2人1室3泊ずつ（朝食・税・取消条件）、両国の昼夕食と朝食不足分・水・軽食・チップ、両町ターミナル移動、PNTまたはPUQ接続、CL入園、荷物、通信、保険、ガイドや任意の船、延泊・交通変更、国内外の航空券。料金未取得分はゼロで埋めない。税免除も見込まない。現地通貨の換算・合算は未実施。総額掲載はこれらの見積りをそろえてから。


## 出典台帳

確認日はUTC。日付の「記載なし」は該当記載に発行・適用日の明示を見つけられなかったもの。確定は資料の明記範囲のみ。暫定は季節・資料差・日付や条件に留保あり。未確認は根拠不足、閲覧不可は本文を取れなかった経路。「…」は原文の中略。

暫定 48件、確定 90件、未確認 3件、閲覧不可 4件。計145件。

|事実ID|判断に使える事実|一次資料|原文の一部|発表・有効日|方向・対象・単位・留保|確認日|判定|
|---|---|---|---|---|---|---|---|
|B01|E→N 通年欄は水金日08:00。季節欄は火木土16:30|[www.bussur.com](https://www.bussur.com/destinos/)|08:00 hrs.…16:30 hrs.|通年／11～3月、年記載なし|Bus-Sur直行欄。午後便開始月はB04と差|2026-12-12|暫定|
|B02|N→E 火木土07:30。11～3月は同曜日15:30も|[www.bussur.com](https://www.bussur.com/destinos/)|07:30 hrs y 15:30|4～8月と11～3月、年記載なし|9～10月の直接欄欠落。通年表示から補完しない|2026-12-12|暫定|
|B03|両方向約6時間、片道CLP 40,000から|[www.bussur.com](https://www.bussur.com/destinos/)|6h aprox.…$40.000.-|記載なし|1席、通関で変動。時間はB04と差|2026-12-12|暫定|
|B04|両方向約5時間、午後便は10月からの記載|[www.bussur.com](https://www.bussur.com/wp-content/catalogos/HIGH-SEASON.pdf)|5…STARTING…OCTOBER|2026/27繁忙期 p.5–6|英語版15:30 AM表記はp.6と照合。11～3月の曜日で計画|2026-12-12|暫定|
|B05|両方向、セミカマCLP 40,000から、カマ50,000から|[www.bussur.com](https://www.bussur.com/wp-content/catalogos/HIGH-SEASON.pdf)|$40.000 CLP…$50.000 CLP|2026/27繁忙期 p.5|片道1席。ガイド付き往復商品と混ぜない|2026-12-12|確定|
|B06|E発で別払いの市乗車料ARS 3,000、現金かカード|[www.bussur.com](https://www.bussur.com/destinos/)|$3.000.-…efectivo o tarjeta|記載なし|乗客あたりの想定。B07と相違、N発に転用しない|2026-12-12|暫定|
|B07|E発で別払いの市乗車料ARS 4,000、現金のみ|[www.bussur.com](https://www.bussur.com/wp-content/catalogos/HIGH-SEASON.pdf)|$4,000 ARS (cash only)|2026/27繁忙期 p.5|乗客あたりの想定。適用額・決済はターミナル確認|2026-12-12|暫定|
|B08|乗場はEのTerminal Omnibus、NのTerminal de Buses|[www.bussur.com](https://www.bussur.com/destinos/)|Exupéry 87…España #1455|記載なし|Bus-Sur各出発地。販売窓口・宿・空港とは区別|2026-12-12|確定|
|B09|Eから到着後のN乗継地はTerminal Rodoviario|[www.bussur.com](https://www.bussur.com/conexiones/)|Lugar de conexión Bus 1 a bus 2: Terminal Rodoviario Puerto Natales|記載なし|E→N→Punta Arenas案の第1区間。降車番線は未確認|2026-12-12|確定|
|B10|国際線は乗車1時間前集合、変更・オープン化無料は出発72時間前まで|[www.bussur.com](https://www.bussur.com/terms-of-service/)|1 hora de anticipación…72. hrs.|記載なし|Bus-Sur国際便、国内便の15分前と区別。窓口印刷券か規約記載のメール手続|2026-12-12|確定|
|B11|書類不備等で当局が拒否した場合は会社免責の範囲で返金・振替・補償なし|[www.bussur.com](https://www.bussur.com/terms-of-service/)|pasajeros rechazados…condiciones climáticas extremas|記載なし|両方向。天候・入管による到着変動。会社都合運休の条件とは別|2026-12-12|確定|
|B12|Turismo Zaahjは両町ターミナル発着の旧表|[turismozaahj.co.cl](https://turismozaahj.co.cl/bus-regular-el-calafate/)|hasta el 30 de abril 2026|2025-10-01～2026-04-30|別社。窓口番号・曜日・所要は今季便に転用不可|2026-12-12|暫定|
|B13|N→E 午後の乗継案でCerro Castillo通過、国境Río Don Guillermoを明記。例外変更あり|[www.bussur.com](https://www.bussur.com/wp-content/catalogos/CATALOGO.pdf?B=#page=17)|Río don Guillermo…cambio excepcional|2026年11月版 p.17|N15:30→Cerro Castillo16:15→E20:30。朝便や逆向きには転用しない|2026-12-12|暫定|
|B14|国際便の原則は直行、途中停留所なし|[www.bussur.com](https://www.bussur.com/paraderos-autorizados/)|no existen paradas intermedias|記載なし|B13特定乗継を一般の途中下車可としない。国境検査は別|2026-12-12|確定|
|B15|Eの営業所はバスターミナル10番窓口|[www.bussur.com](https://www.bussur.com/oficinas/)|Saint Exupery 87, oficina 10|記載なし|予約・照会用、降車地そのものの記載ではない|2026-12-12|確定|
|B16|水金日のE営業開始07:15の掲示。集合07:00より後|[www.bussur.com](https://www.bussur.com/wp-content/catalogos/CATALOGO.pdf?B=#page=30)|07:15 a 18:30 hrs.|2026年11月版 p.30|E08:00発は発券等を前日までに済ませる提案|2026-12-12|暫定|
|B17|スペイン語版で両方向の曜日と時刻、E乗車料ARS 4,000を再照合|[www.bussur.com](https://www.bussur.com/wp-content/catalogos/CATALOGO.pdf?B=#page=5)|15:30 HRS.…$4.000 ARS|2026年11月版 p.5|B01～07。N→E火木土、E→N朝水金日・午後火木土。11月の表を年中扱いしない|2026-12-12|暫定|
|B18|Austral BusはN06:30→E12:45、毎日、セミカマCLP 40,000掲示|[australbus.com](https://australbus.com/viajes-internacionales/)|Todos los días…06:30 am…12:45 pm…$40.000 CLP|年・季節記載なし|N→Eのみ1席片道と読める。乗場記載O’Higgins 544と地図表示Av. España 1455に差。先に確認|2026-12-12|暫定|
|B19|E着の正確な降車地・番線、両方向朝便の通過地と待機保証は読めず|[www.bussur.com](https://www.bussur.com/destinos/)|—|該当旅行日|E側はターミナルを迎車候補にとどめて乗車券で指定。空港降車は組まない|2026-12-12|未確認|
|B20|国際バス荷物は2個、合わせて30kgまたは180立方デシメートルの記述|[www.bussur.com](https://www.bussur.com/terms-of-service/)|2 bultos…30 kg.…180 decímetros cúbicos|記載なし|1人。超過有料・空間次第、特大・自転車は別条件|2026-12-12|確定|
|B21|特定の公園→E乗継は2区間別購入、ウェブ購入者は会社へ乗継を通知。Pudeto14:30→Cerro Castillo15:45、乗換約30分|[www.bussur.com](https://www.bussur.com/wp-content/catalogos/TDP-CAL.pdf)|separado ambos…incluir la parada…30 min. aprox.|案内PDF、年記載なし|Bus-Sur火木土。B13との組合せ。変更時の保護は未確認、一律の通し券ではない|2026-12-12|暫定|
|B22|低季の旧表はN火木土07:30、E水金日08:00。1区間CLP 34,000の掲示あり|[www.bussur.com](https://www.bussur.com/wp-content/catalogos/TEMPORADA-BAJA.pdf)|TEMPORADA BAJA 2026…07:30 AM.…08:00 AM.…$34.000|2026年低季 p.6|1人の旧季例。同PDF p.5のカマ便等と混ぜない。2027冬は未確認|2026-12-12|暫定|
|X01|ARの公式時はUTC−3|[www.hidro.gov.ar](https://www.hidro.gov.ar/observatorio/LaHora.asp?op=3)|HOA = UTC + (-3)|現行換算式、更新日記載なし|E。併記の2007/08夏時間説明は該当年のみ|2026-12-12|確定|
|X02|Magallanesは通年UTC−3|[aipchile.dgac.gob.cl](https://aipchile.dgac.gob.cl/dasa/aip_chile_con_contenido/ais/AIC%20PDF%20VOL%20II/AIC%202026/AIC%20-%2001%202026%20Dias%20Festivos%20y%20Horarios%20Verano-Invierno%202026.pdf)|All year LMT= UTC – 3 HRS.|DGAC AIC 01/2026 p.2|N。1月例は時差0で仮組み。2027改訂は再読、他州へ外挿不可|2026-12-12|確定|
|X03|CHL052 Río Don Guillermoは旧Cancha Carreraと同じ国境|[www.argentina.gob.ar](https://www.argentina.gob.ar/normativa/nacional/disposici%C3%B3n-1362-2017-273228/actualizacion)|Río Don Guillermo…ex Cancha Carrera|2017-03-23付 Disposición 1362/2017 第7条|AR入出国の名称。別の迂回先に数えない|2026-12-12|確定|
|X04|Río Don GuillermoのAR側地方名とCL側の対応|[www.argentina.gob.ar](https://www.argentina.gob.ar/seguridad/pasosinternacionales/detalle/ruta/63/R%C3%ADo-Don-Guillermo)|Río Turbio…Torres del Paine|当局欄2026-12-11 20:10|両方向。地名は経由都市やバス停の保証ではない|2026-12-12|確定|
|X05|DoroteaはRío Turbio側とNを結ぶ候補|[www.argentina.gob.ar](https://www.argentina.gob.ar/seguridad/pasosinternacionales/detalle/ruta/61/Dorotea)|Río Turbio…Puerto Natales|当局欄2026-12-11 17:59|両方向。通過可否は日ごと|2026-12-12|確定|
|X06|Laurita–Casas Viejasは28 de Noviembre側とN|[www.argentina.gob.ar](https://www.argentina.gob.ar/seguridad/pasosinternacionales/detalle/ruta/62/Laurita-Casas-Viejas)|28 de Noviembre…Puerto Natales|当局欄2026-12-11 20:32|両方向。車での候補|2026-12-12|確定|
|X07|Río Don Guillermoは全車種対象|[www.pasosfronterizos.gob.cl](https://www.pasosfronterizos.gob.cl/complejos-fronterizos/magallanes/paso-rio-don-guillermo/)|Todo tipo de vehículos|記載なし|CL施設区分のみ。開閉・積雪は別|2026-12-12|確定|
|X08|Doroteaも同区分|[www.pasosfronterizos.gob.cl](https://www.pasosfronterizos.gob.cl/complejos-fronterizos/magallanes/paso-dorotea/)|Todo tipo de vehículos|記載なし|CL施設区分のみ|2026-12-12|確定|
|X09|Casas Viejasも同区分。CL側アクセスはRuta 9 Sur|[www.pasosfronterizos.gob.cl](https://www.pasosfronterizos.gob.cl/complejos-fronterizos/magallanes/paso-laurita-casas-viejas/)|Todo tipo de vehículos…Ruta 9 Sur|記載なし|CL施設区分のみ|2026-12-12|確定|
|X10|当時のCL入／出。Dorotea 08～22／08～21:30、Casas Viejas 08～20／08～19:30、Río Don Guillermo 08～20／08～21:30|[www.pasosfronterizos.gob.cl](https://www.pasosfronterizos.gob.cl/noticias/conoce-el-estado-diario-y-horario-de-funcionamiento-de-los-complejos-fronterizos/)|07 de abril de 2026…ingreso a Chile…salida del país|2024-08-19掲載、2026-04-07 12:00最終更新|公式一覧の過去スナップショット。現在の最終通関や便の締切に使わない|2026-12-12|暫定|
|X11|冬季案内はDorotea 08～22、他2か所08～20|[dppultimaesperanza.dpp.gob.cl](https://dppultimaesperanza.dpp.gob.cl/2026/06/11/gobierno-en-terreno-sobre-pasos-fronterizos-permitio-acercar-servicios-e-informacion-a-la-comunidad-de-puerto-natales/)|08:00 a 22:00…08:00 y las 20:00|2026-06-11|CL。出入別の明記なし。X10とも統合しない|2026-12-12|暫定|
|X12|AR移民局掲載はDorotea 08～17、相手国の時間も別確認|[www.argentina.gob.ar](https://www.argentina.gob.ar/migraciones/pasos-internacionales)|Dorotea (Horario de 8 a 17 hs)|記載なし|AR側窓口。X10・11とのずれあり。ほか2か所の同表記載なし|2026-12-12|暫定|
|X13|AR国境の位置・状況検索|[www.argentina.gob.ar](https://www.argentina.gob.ar/seguridad/pasosinternacionales)|ubicación y el estado|随時|名称・Santa Cruzで照会。古い記録なら判断保留|2026-12-12|確定|
|X14|CLの3施設の個別照会入口|[www.pasosfronterizos.gob.cl](https://www.pasosfronterizos.gob.cl/complejos-fronterizos/)|Dorotea…Laurita Casas Viejas…Río Don Guillermo|随時|個別ページに両方向の当日時間なし。両国とも開いたことを別確認|2026-12-12|確定|
|X15|AR国道状況の確認窓口|[www.argentina.gob.ar](https://www.argentina.gob.ar/transporte/vialidad-nacional/estado-de-rutas)|Antes de circular…consultá su estado|随時|RN40など。州道は別|2026-12-12|確定|
|X16|RN40 Cancha Carrera分岐からRP30の8kmは未舗装表記、泥と霜が出た例|[www.agvp.gob.ar](https://www.agvp.gob.ar/PartesDiarios/RioGallegos.htm)|Paso San Guillermo…barro y escarcha…8 kilómetros de calzada de ripio|2026-08-09 08:00|州報はPaso San Guillermo表記。当時の区間限定。現況・全線距離に転用しない|2026-12-12|暫定|
|X17|RN40のCancha Carrera分岐付近に穴と霜、舗装区間あり|[www.agvp.gob.ar](https://www.agvp.gob.ar/PartesDiarios/PartesNacionales.pdf)|Cancha Carrera…baches y escarcha|2026-08-09 08:00 p.2|州報履歴。同名URLの更新に注意|2026-12-12|暫定|
|X18|雪氷路は降雪中・夜間走行を避け、路況と予報を確認|[www.argentina.gob.ar](https://www.argentina.gob.ar/transporte/vialidad-nacional/plan-integral-de-mantenimiento-invernal)|Evitá viajar mientras esté nevando…horario nocturno|冬季、年記載なし|AR全国道局の勧告。全州道の法的な夜間禁止とはしない|2026-12-12|確定|
|X19|Última Esperanzaを含む冬の除雪・塩散布実績|[magallanes.mop.gob.cl](https://magallanes.mop.gob.cl/mop-magallanes-destaca-exitosa-temporada-invernal-2026-con-aumento-en-las-labores-de-conservacion-de-rutas/)|despeje de nieve…Última Esperanza|2026-10-26|CL Magallanes。2027年各日通行を保証しない|2026-12-12|確定|
|X20|Santa Cruz州AGVP道路地図|[transitabilidad.agvp.gob.ar](https://transitabilidad.agvp.gob.ar/mapa.php)|Administración General|随時|RP11、30など。地図で当日の個々の表示を再確認|2026-12-12|確定|
|X21|Y-156工事区間の閉鎖。通常Y-160/Y-166かY-150、最大約30分追加の案内|[magallanes.mop.gob.cl](https://magallanes.mop.gob.cl/mop-garantiza-acceso-permanente-al-parque-nacional-torres-del-paine-mientras-se-ejecutan-obras-en-laguna-amarga/)|1 de septiembre de 2026…hasta octubre de 2028…hasta 30 minutos|MOP 2026-10-26|CL公園アクセスのみ。2027年3～6月、9～12月はSarmiento側Y-150の計画。公園全閉鎖ではない|2026-12-12|暫定|
|X22|公園の工事地図は開始を9/21と表示。部分閉鎖と迂回を図示|[parquetorresdelpaine.cl](https://parquetorresdelpaine.cl/wp-content/uploads/2026/11/boletin-pntp-2026-2027-3-reduced.pdf#page=3)|21 de septiembre 2026|2026/27版 p.3|X21の開始日は9/1。現場と最新MOP優先、バス時刻へ一律加算しない|2026-12-12|暫定|
|X23|来訪推奨9～4月、夏も強風|[www.argentina.gob.ar](https://www.argentina.gob.ar/parquesnacionales/patagonia-austral/parque-nacional-los-glaciares/panoramica)|septiembre a abril…vientos son intensos|記載なし|AR Los Glaciares。バス営業期間ではない|2026-12-12|確定|
|X24|CL公園内は湾曲路、強い横風、推奨上限40km/h|[www.munitorresdelpaine.cl](https://www.munitorresdelpaine.cl/parque-nacional-torres-del-paine/)|fuertes vientos laterales…40 km/h|記載なし|園内運転。法定速度や全行程の平均ではない|2026-12-12|確定|
|X25|CL国境管理当局のWhatsApp案内ページ|[www.pasosfronterizos.gob.cl](https://www.pasosfronterizos.gob.cl/noticias/accede-aqui-al-canal-whatsapp-de-la-unidad-de-pasos-fronterizos/)|canal WhatsApp|2023-12-07掲載|当日告知の参照先。登録・外部連絡は行わず|2026-12-12|確定|
|I01|観光滞在許可の一般枠は最長3か月。旅券有効が原則|[www.argentina.gob.ar](https://www.argentina.gob.ar/migraciones/documentacion-para-ingresar-al-pais-como-turista)|TRES (3) MESES…Pasaporte (vigente)|記載なし|AR入国。無査証国一覧や個別の90日枠とは別|2026-12-12|確定|
|I02|英国籍の観光は90日まで査証不要|[clond.cancilleria.gob.ar](https://clond.cancilleria.gob.ar/en/node/2003)|turistas por hasta 90 días|2025-05-30更新|AR入国。査証申請者向け6か月条件をこの免除枠へ移さない|2026-12-12|確定|
|I03|旅券は滞在全期間有効、観光90日まで査証不要、通常入国印なし|[www.gov.uk](https://www.gov.uk/foreign-travel-advice/argentina/entry-requirements)|proposed duration…up to 90 days…no longer stamp|記載なし|英国発British citizen普通旅券→AR。証明はI15|2026-12-12|確定|
|I04|豪州人観光は90日まで査証不要。旅券の最低残存期間なし、有効であること。保険は推奨文言|[csidn.cancilleria.gob.ar](https://csidn.cancilleria.gob.ar/en/node/77850)|up to 90 days…no minimum remaining validity|2026-08-18更新|豪州普通旅券→AR。経由地・航空会社条件は別。I11と差|2026-12-12|確定|
|I05|有効な旅券、復路または第三国行きの券、旅行目的の説明を準備|[www.smartraveller.gov.au](https://www.smartraveller.gov.au/destinations/americas/argentina)|return or onward ticket…purpose of your trip|2026-12-02更新|豪州→AR。外国人全体へ同じ表現を広げない|2026-12-12|確定|
|I06|英国・豪州とも表の短期欄はNO・90。豪州は免除開始日を注記|[www.consulado.gob.cl](https://www.consulado.gob.cl/consulados/site/docs/20190220/20190220161313/cuadro_de_visas_corregido060326.pdf)|AUSTRALIA [4] NO…REINO UNIDO [15] NO…17 de septiembre de 2025|PDFファイル名060326、豪免除2025-09-17～|CL入国。旅券区分はI07～09と突合、豪は日数表現差|2026-12-12|確定|
|I07|90日まで無査証。旅券の有効期限は予定出国日より後。観光カードを出国時に返す|[www.gov.uk](https://www.gov.uk/foreign-travel-advice/chile/entry-requirements)|after the day you plan to leave…give it to immigration|記載なし|英国発British citizen普通旅券→CL。英チリ二重国籍はチリ旅券の注意あり|2026-12-12|確定|
|I08|チリ在豪領事館の無査証表現は90日未満|[www.chile.gob.cl](https://www.chile.gob.cl/en/melbourne/visas/visas)|menos de 90 días|2025-09-17～|豪州普通旅券→CL。I06・09との差は90日目|2026-12-12|確定|
|I09|豪政府は90日まで無査証。観光カードを保管、出国時に必要|[www.smartraveller.gov.au](https://www.smartraveller.gov.au/destinations/americas/chile)|up to 90 days…requested at departure|2026-12-07更新|豪州→CL。6か月は一般的注意でCL一律義務と読まない|2026-12-12|確定|
|I10|短期滞在は最長90日かつ旅券期限内。資力証明が必要。PDI交付のTUMで日数確認|[serviciomigraciones.cl](https://serviciomigraciones.cl/permanencia-transitoria/)|hasta 90 días…validez del pasaporte…Tarjeta Única Migratoria|2025-10-14更新|CL入国。入国許可日数はその人の記録優先|2026-12-12|確定|
|I11|外国人のAR滞在全期間に有効な医療保険が義務という領事案内|[cbeij.cancilleria.gob.ar](https://cbeij.cancilleria.gob.ar/es/seguro-m%C3%A9dico-obligatorio-para-extranjeros)|seguro médico vigente por la totalidad|DNU 366/2025、2026-02-10更新|AR短期観光・再入国。I04・13の推奨表現と強度差。証書持参|2026-12-12|確定|
|I12|入国目的・保険等の宣誓は実施規則整備後に要求するとの規定|[www.argentina.gob.ar](https://www.argentina.gob.ar/normativa/nacional/ley-25871-92016/actualizacion)|seguro de salud…una vez reglamentada su implementación|移民法25.871第34・123 bis条、2025改正|AR。現場の提出開始・様式は未確定。国立病院の通常診療費条件と区別|2026-12-12|暫定|
|I13|在スウェーデンAR大使館は宣誓未要求・保険推奨と記載|[esuec.cancilleria.gob.ar](https://esuec.cancilleria.gob.ar/en/requirements-entry-and-stay-argentina)|sworn declaration is not being requested|改正2025-05-29、ページ更新日記載なし|外国人非永住者→AR。時点が不鮮明なので不要保証しない|2026-12-12|暫定|
|I14|非MERCOSUR観光客の出国には有効な旅券等と有効な入国の証明。TES・TUM・入国印等を列挙|[www.argentina.gob.ar](https://www.argentina.gob.ar/migraciones/sin-radicacion-turistas-0)|Acreditación de Ingreso vigente|記載なし|AR出国。旧来の印の例とI03は併記。受取書類を保管|2026-12-12|確定|
|I15|使用した書類のデータから直近の入国・出国記録を検索・ダウンロード可|[www.migraciones.gob.ar](https://www.migraciones.gob.ar/transitos/index.php)|comprobante del último tránsito|記載なし|AR。当該入国後に保存。単独で全書類の代替とは扱わない|2026-12-12|確定|
|I16|短期滞在許可保持者の資力基準は1日USD 46、入国時為替でCLP相当|[www.bcn.cl](https://www.bcn.cl/leychile/navegar?i=1188503)|monto mínimo diario…US$46,0|決議3464、2023-02-01公布|CL入国、本人ごと。費用や現金持参額ではない|2026-12-12|確定|
|I17|求められた際の宿予約・資力の証明例に銀行口座写し。招へい状はチリ公証|[chile.travel](https://chile.travel/datos-utiles/requisitos-de-ingreso-y-visa/)|reserva de hotel…copia de la cuenta bancaria|記載なし|CL入国。Rapa Nui専用の出入要件を混ぜない|2026-12-12|確定|
|I18|直前21日以内のコンゴ民主共和国滞在者でチリの公的・一時・永住資格がない者は原則入国制限|[www.diariooficial.interior.gob.cl](https://www.diariooficial.interior.gob.cl/publicaciones/2026/12/09/44619/01/2910934.pdf#page=3)|restricción temporal de ingreso…21 días previos|決議1404、2026-11-24付、12-09官報～2027-01-31|CL入国、国籍だけで判定不可。例外は緊急人道等の事前の書面手続、通過区域内のみの旅行者は免除の可能性|2026-12-12|確定|
|I19|該当居住者は出国後21日に達するまで居所隔離。直近21日同国・指定周辺9か国滞在者に日次追跡の権限|[www.diariooficial.interior.gob.cl](https://www.diariooficial.interior.gob.cl/publicaciones/2026/12/09/44619/01/2910934.pdf#page=3)|cuarentena en domicilio particular…seguimiento diario|同決議2～4・7項、2027-01-31まで、変更あり得る|CL入国、追跡は国籍・居住資格不問。リストは下記参照|2026-12-12|確定|
|I20|チリ領事当局も非居住外国人への制限・9か国関連の監視・期限を掲示|[www.consulado.gob.cl](https://www.consulado.gob.cl/informacion-sobre-visas-para-ingresar-a-chile)|sin residencia…31 de enero de 2027|決議1404、延長変更あり|1月例の前提。入国日直前に更新確認|2026-12-12|確定|
|I21|有効な身分書類が必要。片親同行時の公証許可案内、紛失時のPDI手続|[www.consulado.gob.cl](https://www.consulado.gob.cl/consulados/servicios-para-extranjeros/recomendaciones-de-viaje-para-extranjeros)|válidos y vigentes…Permiso notarial|2018-03-05掲載、現行性再照合|CL入国。豪州旅券の全旅程を覆う有効性はI10と併読。未成年は両国へ個別照会|2026-12-12|暫定|
|I22|旧チリ在豪案内に電子査証必要と残る|[www.chile.gob.cl](https://www.chile.gob.cl/australia/information-about-reciprocity-fee)|9 de mayo de 2020…visa electrónica|2020-05-09の旧案内|豪州→CL。I06～09で更新、現行根拠に使わない|2026-12-12|暫定|
|Q01|SAGデジタル申告対象地にRío Don Guillermo、Dorotea、Casas Viejas|[www.sag.gob.cl](https://www.sag.gob.cl/ambitos-de-accion/controles-fronterizos-con-la-declaracion-jurada-digital)|Río Don Guillermo…Dorotea…Casas Viejas|記載なし|AR→CL。乗るバスの実通過地を先に特定|2026-12-12|確定|
|Q02|入国の前日からデジタル記入可。検査前に提示、無料・印刷不要|[www.sag.gob.cl](https://www.sag.gob.cl/ambitos-de-accion/ingreso-por-controles-con-declaracion-jurada-digital)|hasta un día antes…www.ingresoachile.cl…no es necesario que la imprima|記載なし|CL入国。前日までという締切ではない。成人各人|2026-12-12|確定|
|Q03|チーズ、蜂蜜、乾燥果物、種などを携行するならSí。迷えば申告し検査官へ|[www.sag.gob.cl](https://www.sag.gob.cl/ambitos-de-accion/ingreso-por-controles-con-declaracion-jurada-digital)|queso…miel…frutas…semillas|記載なし|CL入国。手荷物のほか預け荷物・車内も点検|2026-12-12|確定|
|Q04|動植物由来品や工芸品等は量・包装を問わず申告し、検査官が可否を判断。不申告に制裁|[www.sag.gob.cl](https://www.sag.gob.cl/ambitos-de-accion/declaracion-jurada-sag-de-ingreso-chile)|independiente de su cantidad, envase…multas|記載なし|CL入国、紙・デジタル。申告しても持込み許可の保証なし|2026-12-12|確定|
|Q05|生鮮果物・野菜、自家製食品等は不可。加工品は公認管理下の包装・表示・個人量等を照合|[www.argentina.gob.ar](https://www.argentina.gob.ar/senasa/informacion-al-viajero/ingresar-o-regresar-al-pais)|manufactura casera…frutas y hortalizas frescas|記載なし|CL→AR。品目ごとに例外、乳製品等を一括判定しない|2026-12-12|確定|
|Q06|免税枠超過で課税、SENASA対象品、現金等USD 10,000相当以上は税関申告|[www.arca.gob.ar](https://www.arca.gob.ar/viajeros/ayuda/regimen-equipaje.asp)|mercaderías reguladas por SENASA…igual o superior|記載なし|AR入国。デジタル不能時OM-2087/G5またはG6。現金等は別手続確認|2026-12-12|確定|
|Q07|現金・持参人払式譲渡可能証券の合計がUSD 10,000相当超ならAduanasへDPTE|[www.uaf.cl](https://www.uaf.cl/es-cl/sujetos-obligados/sector-publico/declaracion-de-porte-y-transporte-de-efectivo-dpte)|exceda los USD 10.000|法19.913第4条|CL入出国。AR入国の以上と異なる|2026-12-12|確定|
|Q08|紙様式は18歳以上が申告、未成年の荷物は同伴成人の申告に含める|[www.sag.cl](https://www.sag.cl/sites/default/files/dj_2020_ed_imp.pdf)|18 años o más…debe incluirlo(s)|紙様式Version 01、URL上2020|CL入国。電子説明のmayor a 18と境界表現差。18歳も本人分を準備|2026-12-12|暫定|
|Q09|会社は渡航前のSAG・税関共同申告を案内|[www.bussur.com](https://www.bussur.com/wp-content/requisitos/REQUISITOS%20CHI.pdf)|Declaración Jurada conjunta…www.ingresoachile.cl|記載なし p.2|Bus-SurのAR→CL。現金等の追加税関手続を省略しない|2026-12-12|確定|
|Q10|サンドイッチ等は個別条件、肉は加熱・骨なし等。生果物の同扱いは不可|[www.sag.gob.cl](https://www.sag.gob.cl/ambitos-de-accion/productos-de-origen-vegetal)|Si contienen carne debe estar cocida y sin hueso|記載なし|CL入国。弁当の一括可・一括禁止にしない、検査を受ける|2026-12-12|確定|
|Q11|AR入国の現金・持参人払式譲渡可能証券・貨幣化貴金属は合計USD 10,000相当以上でOM 2249-A|[biblioteca.arca.gob.ar](https://biblioteca.arca.gob.ar/search/query/norma.aspx?p=t%3ARAG%7Cn%3A5659%7Co%3A9%7Ca%3A2025%7Cf%3A06%2F03%2F2025)|igual o superior…OM 2249-A|RG5659/2025、官報2025-03-10、翌10営業日目～|成人1人、通貨合算。16歳未満かつ法的に未解放の未成年者のみ半額|2026-12-12|確定|
|Q12|AR出国は外貨現金・外貨持参人払証券・貨幣化貴金属合計が同額未満。ARS建て対象は同額以上で申告|[biblioteca.arca.gob.ar](https://biblioteca.arca.gob.ar/search/query/norma.aspx?p=t%3ARAG%7Cn%3A5659%7Co%3A9%7Ca%3A2025%7Cf%3A06%2F03%2F2025)|inferior a…OM 2250-B|同決議2～5条|成人1人。16歳未満の半額条件はQ11と同じ。外貨等を超過して携行し申告だけでよいと書かない。正規金融機関の規定照会|2026-12-12|確定|
|Q13|国外購入品の陸路入国免税枠USD 300、超過分50%課税と案内|[www.arca.gob.ar](https://www.arca.gob.ar/viajeros/ayuda/franquicia.asp)|USD 300 en equipaje…50% del total excedido|記載なし|AR出国者の再入国、成人1人月単位・繰越なし、家族合算要件あり。初入国者の私物全てに当てない|2026-12-12|確定|
|Q14|Patagonia国内防疫線でも農産品等の検査|[www.argentina.gob.ar](https://www.argentina.gob.ar/senasa/informacion-al-viajero/viajar-dentro-del-pais/barrera-zoofitosanitaria-patagonica)|Puestos de Control Interno|記載なし|AR国内から南下。国際入国のQ05とは別|2026-12-12|確定|
|Q15|SAG公式入口はdj.sag.gob.clへ遷移。入力画面はJavaScript必須|[www.ingresoachile.cl](https://www.ingresoachile.cl/)|Please enable JavaScript|確認日の挙動|CL入国。申告送信やログインは実施せず。Q02による時期を採用|2026-12-12|確定|
|G01|E→Glaciar Perito MorenoはRP11経由80km、南部入口|[www.argentina.gob.ar](https://www.argentina.gob.ar/parquesnacionales/patagonia-austral/parque-nacional-los-glaciares/horarios-como-llegar-0)|por RP 11 hasta el Glaciar Perito Moreno (80 km)|記載なし|AR。氷河まで、入口までの距離ではない|2026-12-12|確定|
|G02|Mitre–Moreno回廊は9/1～4/30の入域8～18時、滞在20時まで。5/1～8/31は9～16時、滞在18時まで|[www.argentina.gob.ar](https://www.argentina.gob.ar/parquesnacionales/patagonia-austral/parque-nacional-los-glaciares/horarios-como-llegar-0)|8 a 18 hs…9 a 16 hs|各季節、年記載なし|AR、北部は別|2026-12-12|確定|
|G03|Los Glaciaresの一般入園料はARS 50,000|[www.argentina.gob.ar](https://www.argentina.gob.ar/parquesnacionales/patagonia-austral/parque-nacional-los-glaciares/tarifas)|$ 50.000|2026-06-01～|外国人一般1人1日、南北同額。CL公園含まず|2026-12-12|確定|
|G04|Turismo Calafateの宿発着ガイド付き往復ARS 85,000|[turismocalafate.com](https://turismocalafate.com/excursiones/glaciar-moreno-con-guia/)|01/10 al 30/04/2027…Adulto AR$ 85.000|10/1～2027-04-30、始年省略|大人1人。入園・昼食・船別。貸家は別集合の場合あり|2026-12-12|暫定|
|G05|毎日相乗り、Eの宿9時頃発、17時頃に町へ戻る|[turismocalafate.com](https://turismocalafate.com/excursiones/glaciar-moreno-con-guia/)|09:00 aprox.…17:00 aprox.…operación diaria|G04と同商品|バス越境日とは分ける|2026-12-12|確定|
|G06|APNオンライン券は記名・譲渡不可、居住地と本人確認、原則変更・払戻し不可。正当な閉鎖でも金銭返還なし|[www.argentina.gob.ar](https://www.argentina.gob.ar/parquesnacionales/terminos-y-condiciones-terms-and-conditions)|nominales e intransferibles…No habrá reintegro monetario|記載なし、規約3・6等|AR。理事会決定による例外あり。身分証持参。カード・メールで購入|2026-12-12|確定|
|G07|APNは現金ARSとLos Glaciaresでのカード支払を案内。日付・入口変更不可|[www.argentina.gob.ar](https://www.argentina.gob.ar/parquesnacionales/preguntas-frecuentes)|efectivo…Los Glaciares…tarjetas de crédito/débito|記載なし|AR。各カード網・現地端末稼働や各入口での扱いは別、南部を選ぶ|2026-12-12|確定|
|G08|回廊は金属格子、足首を支える靴。冬の園内道路ではスパイクタイヤまたは認定リンクチェーン、もしくは両方が必要|[www.argentina.gob.ar](https://www.argentina.gob.ar/parquesnacionales/patagonia-austral/recomendaciones-para-visitar-el-parque-nacional-los-glaciares)|rejillas metálicas…cubiertas con clavos y/o cadenas homologadas|冬季、年記載なし|AR園内限定、全越境道へ適用しない|2026-12-12|確定|
|T01|Torres del Paine入園券のみ、送迎なし。取消・払戻し不可の表示|[www.pasesparques.cl](https://www.pasesparques.cl/es/torres-del-paine-300/parque-nacional-torres-del-paine-3412)|no incluye traslado…no admite cancelaciones ni reembolsos|記載なし|CL。公園入口で券を提示。販売画面で当日条件再確認|2026-12-12|確定|
|T02|W・Macizo Paineの山中泊は指定山小屋やキャンプの予約必須。Las TorresとVérticeで手配|[parquetorresdelpaine.cl](https://parquetorresdelpaine.cl/wp-content/uploads/2026/11/boletin-pntp-2026-2027-3-reduced.pdf)|alojamiento de manera obligatoria|2026/27版 p.2|CL。町泊・公園券で代替不可|2026-12-12|確定|
|T03|2027年分は12月からの販売予定、複数日券の期間は選択日から連続最長10日|[www.pasesparques.cl](https://www.pasesparques.cl/es/torres-del-paine-300/parque-nacional-torres-del-paine-3412)|a partir de diciembre de 2026…10 días corridos|2026-11告知内容、2027年分|CL。全日程発売済みとは判定しない|2026-12-12|暫定|
|T04|公園は入園の少なくとも24時間前までにPases Parquesで購入と案内。日帰りに山小屋予約の一般要件は及ばない|[parquetorresdelpaine.cl](https://parquetorresdelpaine.cl/sistema-de-reservas/)|a lo menos 24 horas antes…por el día|記載なし|CL。販売条件の最新確認を優先し、24時間超前倒しで手配|2026-12-12|確定|
|T05|1日券と2日以上・連続最長10日券の制度|[www.conaf.cl](https://www.conaf.cl/el-1-de-mayo-entra-en-vigencia-nuevo-sistema-tarifario-para-el-parque-nacional-torres-del-paine/)|2 o más días…10 días|2026-04-28発表、05-01開始|CL、旧3日区分は使わない。料金年はT06・07|2026-12-12|確定|
|T06|外国人表末列は1日32,400、複数日48,500との表示。年齢列が不完全、複数日は「> de 2 días」|[parquetorresdelpaine.cl](https://parquetorresdelpaine.cl/tarifas-y-horarios-2026/)|Pase diario…32.400…> de 2 días…48.500|2026年版|CLP想定、1人。通貨・年齢定義・2日丁度をこの表だけで断定不可。T05と差|2026-12-12|暫定|
|T07|2027年1月外国人成人の券面額・残枠を取得できず|[www.pasesparques.cl](https://www.pasesparques.cl/es/torres-del-paine-300/parque-nacional-torres-del-paine-3412)|—|2027年1月|1人、1日・複数日とも。2026額を小計に入れない|2026-12-12|未確認|
|T08|10～4月07～21時、5～9月08～18:30と掲載。気象・安全で変更あり|[www.pasesparques.cl](https://www.pasesparques.cl/es/torres-del-paine-300/parque-nacional-torres-del-paine-3412)|07:00 a 21:00…08:00 a 18:30|季節表、年記載なし|CL販売サイト。個別門・歩道の時間と別|2026-12-12|暫定|
|T09|Laguna Amarga等の門は1～2月07～21時、3月07～20時、4月07～19時、5～8月08:30～18時の表|[parquetorresdelpaine.cl](https://parquetorresdelpaine.cl/wp-content/uploads/2026/11/boletin-pntp-2026-2027-3-reduced.pdf)|ENERO - FEBRERO…07:00|2026/27版 p.5|T08と季節区分・時間差。事務所や一般案内08～19と区別、各門へ直前確認|2026-12-12|暫定|
|T10|夏のSalto Grande最終入場18:00・区域閉鎖18:30、Mirador Cuernosは17:00・18:00。強風・洪水等で閉鎖可|[parquetorresdelpaine.cl](https://parquetorresdelpaine.cl/wp-content/uploads/2026/11/boletin-pntp-2026-2027-3-reduced.pdf#page=7)|vientos extremos…Salto Grande…18:30|2026/27版 p.6–7|CL。バス最終・歩行開始目標とは別。帰路を先に決定|2026-12-12|確定|
|T11|Pudeto側駐車場からSalto Grande往復1.4km、約25分。CuernosはPudeto側から往復6km、2～4時間|[chile.travel](https://chile.travel/blog/5-imperdibles-de-torres-del-paine-mas-alla-del-sendero-base/)|1,4 km…25 minutos…6 km…2 y 4 horas|2026-12-01|CL。バス下車点から歩道口までの移動・休憩・天候分別|2026-12-12|確定|
|T12|W自由入域の季節は9/16～4/30、Macizoは11/1～3/31。荒天時は専門ガイド限定にし得る|[parquetorresdelpaine.cl](https://parquetorresdelpaine.cl/wp-content/uploads/2026/11/boletin-pntp-2026-2027-3-reduced.pdf)|16 de septiembre…guía especializado|2026→27版 p.2|CL。宿・券のほか、T13の対象区間だけ別登録。自由は無料の意味ではない|2026-12-12|確定|
|T13|MacizoのCoirón～Paine GrandeはBPSP事前登録と入園券・宿予約証が必要|[www.conaf.cl](https://www.conaf.cl/parque_nacionales/parque-nacional-torres-del-paine/)|Coirón y Paine Grande…BPSP|決議589/2026、2027-03-31まで|CL。Pudeto日帰りへ転用不可|2026-12-12|確定|
|T14|冬季活動で高難度ルートまたは冬季条件下では認定ガイドを要する|[www.conaf.cl](https://www.conaf.cl/el-1-de-mayo-entra-en-vigencia-nuevo-sistema-tarifario-para-el-parque-nacional-torres-del-paine/)|guía habilitado por CONAF|2026-04-28告知|CL、翌冬の適用詳細・行程単位で再読。全来園者へ一括適用しない|2026-12-12|確定|
|T15|公認歩道を同行者と歩く。公園内・周辺に給油所なし。一般欄はバス7:30、14:30|[www.conaf.cl](https://www.conaf.cl/parque_nacionales/parque-nacional-torres-del-paine/)|camina siempre acompañado…7.30 y 14.30|記載なし|CL。Bus-Sur便はT16～18優先|2026-12-12|確定|
|T16|N→園9～4月。07:00発、Laguna Amarga09:00、Pudeto10:00頃|[www.bussur.com](https://www.bussur.com/destinos/)|Pudeto: 10:00|年記載なし|Bus-Sur通常表。T17と10分差。乗車券の停留所優先|2026-12-12|暫定|
|T17|11月表はNターミナル07:00発、Laguna Amarga09:10、Pudeto10:10。Pudeto14:30／19:30発→N17:05／21:30|[www.bussur.com](https://www.bussur.com/wp-content/catalogos/CATALOGO.pdf?B=#page=15)|09:10…10:10…14:30…19:30|2026年11月版 p.15|Bus-Sur。Laguna Amarga遅便は20:00、Destinosは20:15。時刻再照合|2026-12-12|暫定|
|T18|一般区間N⇄公園、片道CLP 18,000、往復35,000から|[www.bussur.com](https://www.bussur.com/wp-content/catalogos/HIGH-SEASON.pdf)|$18.000 CLP…$35.000 CLP|2026/27繁忙期 p.15|1席、Grey別区分。Pudeto日帰りの往復券が選べる場合|2026-12-12|確定|
|T19|PudetoからSalto GrandeとCuernos、観景地だけなら船代不要|[www.bussur.com](https://www.bussur.com/torres-del-paine/)|no requieren pago de Catamarán|記載なし|CL日帰り。船をPaine Grandeへ使う場合は別|2026-12-12|確定|
|T20|会社のCuernos案は滝を含み6.3km往復、2時間|[www.bussur.com](https://www.bussur.com/wp-content/catalogos/CONDOR.pdf)|2 HRS.…6.3 KMS.|年記載なし|Pudeto。T11と距離・時間表現差。長い想定で帰りを決める|2026-12-12|暫定|
|T21|Base Torres・Wの山道は9/16から認定ガイド義務を解除、気象等を継続監視|[www.conaf.cl](https://www.conaf.cl/conaf-no-exigira-guia-a-partir-del-16-de-septiembre-y-mantiene-medidas-de-seguridad-en-senderos/)|16 de septiembre…guías acreditados|CONAF 2026-09-14発表|2026年の変更。2027冬の開始日や通年免除には使わない|2026-12-12|確定|
|T22|Wの5日例はCentral2泊→Los CuernosかFrancés1泊→Paine Grande1泊。最終日船でPudeto経由Nへ|[chile.travel](https://chile.travel/en/itineraries/torres-del-paine-w-trek-the-definitive-guide/)|first two nights…Los Cuernos or the Francés…Paine Grande…catamaran|2026-01-15更新|CL、山中計4泊。船・バス接続と歩行時間は別確認、全員に同じ宿順を義務付けない|2026-12-12|確定|
|T23|Paine GrandeはVérticeの山小屋・キャンプ予約候補|[www.vertice.travel](https://www.vertice.travel/alojamiento/refugio-camping-paine-grande/)|REFUGIO & CAMPING PAINE GRANDE|記載なし|CL、実施日の空き・1人／区画料金・食事は未採用|2026-12-12|確定|
|T24|Pehoé運航者サイトは動的表示、日付ごとのPaine Grande→Pudeto最終・運賃取得不可|[catamaranpehoe.com](https://catamaranpehoe.com/)|—|2027年1月|1人片道。Wはこの確認を完了して初めて成立|2026-12-12|未確認|
|A01|VESのFTE⇄E宿は片道ARS 17,000、往復30,000、到着ホール4番|[vespatagonia.ar](https://vespatagonia.ar/es-ar)|Tarifas por persona…$17.000…$30.000…Stand N° 4|記載なし|1人。窓口07～19時掲示。実便・対象宿確認。通過案は片道だけ|2026-12-12|確定|
|A02|JetSMARTの設定にAEP、EZE各空港とFTEの往復|[go.jetsmart.com](https://go.jetsmart.com/jetsmartgo-routes-ar-es.pdf)|AEP) ↔ El Calafate…EZE) ↔ El Calafate|路線表 p.1、適用日記載なし|AR国内。搭乗日・荷物・運航と運賃は未確認|2026-12-12|暫定|
|A03|PNTは1月1～10、15～17、22～24、29～31営業予定。それ以外の同月は閉鎖予定|[chile.travel](https://chile.travel/en/blog/natales-airfield-to-have-partial-closures-between-january-and-march-2027/)|Friday 15 to Sunday 17…Friday 22 to Sunday 24|2026-11-13発表、2027-01-01～03-31工事|CL。2・3月は週末中心で日付別。営業日でも就航保証なし|2026-12-12|暫定|
|A04|滑走路工事を部分閉鎖で実施する計画|[aeropuertos.mop.gob.cl](https://aeropuertos.mop.gob.cl/2026/08/14/mop-confirma-plan-de-conservacion-por-turnos-en-el-aerodromo-de-puerto-natales-priorizando-la-seguridad-y-la-vida-de-las-personas/)|entre enero y marzo de 2027|MOP 2026-08-14|CL。最新営業日と便は再確認|2026-12-12|暫定|
|A05|PNTは市中心から15分目安、Santiago直行は季節便。PUQからは陸路|[chile.travel](https://chile.travel/destinos/puerto-natales/)|directos estacionales…15 minutos del centro|記載なし|CL。ホテルの戸口や保安検査までの時間ではない|2026-12-12|確定|
|A06|LATAM SCL→PNTを案内|[www.latamairlines.com](https://www.latamairlines.com/cl/es/destinos/vuelos-desde-santiago-a-puerto-natales)|a Puerto Natales (PNT) desde Santiago|販売日変動|1区間。特定日の便・運賃未確認|2026-12-12|暫定|
|A07|LATAM PNT→SCLを案内|[www.latamairlines.com](https://www.latamairlines.com/cl/es/destinos/vuelos-desde-puerto-natales-a-santiago)|a Santiago (SCL) desde Puerto Natales|販売日変動|1区間。特定日の便・運賃未確認|2026-12-12|暫定|
|A08|LATAM SCL→PUQを案内|[www.latamairlines.com](https://www.latamairlines.com/ec/es/destinos/chile/vuelos-desde-santiago-a-punta-arenas)|a Punta Arenas (PUQ) desde Santiago|販売日変動|1区間。旅程全体の販売未確認|2026-12-12|暫定|
|A09|LATAM PUQ→SCLを案内|[www.latamairlines.com](https://www.latamairlines.com/cl/es/destinos/vuelos-desde-punta-arenas-a-santiago)|a Santiago (SCL) desde Punta Arenas|販売日変動|1区間。旅程全体の販売未確認|2026-12-12|暫定|
|A10|LATAM EZE→SCLを案内|[www.latamairlines.com](https://www.latamairlines.com/ar/es/destinos/chile/vuelos-desde-buenos-aires-a-santiago)|Santiago (SCL) volando desde Buenos Aires (EZE)|販売日変動|越境空路。全区間の接続・運賃未確認|2026-12-12|暫定|
|A11|LATAM SCL→Buenos Airesを案内|[www.latamairlines.com](https://www.latamairlines.com/cl/es/destinos/argentina/vuelos-desde-santiago-a-buenos-aires)|Santiago a Buenos Aires|販売日変動|到着空港は券で照合。AEP・EZEを同一扱いしない|2026-12-12|暫定|
|A12|Punta Arenas市内⇄Nは毎日、約3時間15分、CLP 11,000から、PUQ接続あり|[www.bussur.com](https://www.bussur.com/destinos/)|3h 15m.…$11.000.-|記載なし|1人片道。市発・空港通過時刻や空港運賃と混同しない|2026-12-12|確定|
|A13|N→Punta Arenasでは空港降車のみ、逆で乗車のみ。市内Av. Colón 842、NはEspaña 1455|[www.bussur.com](https://www.bussur.com/paraderos-autorizados/)|sólo bajada…sólo subida|記載なし|Bus-SurのPUQでの扱い。乗場・便別時刻は当該券で照合|2026-12-12|確定|
|C01|AR貸出車の税関書類はOM-2112/A、両国での対人対物賠償保険、認定運転者・返却確認|[www.argentina.gob.ar](https://www.argentina.gob.ar/normativa/nacional/resoluci%C3%B3n-3311-2012-196286/texto)|OM-2112/A…cobertura en ambos países|RG3311、2012-04-17施行|AR→CL、原規則。現行手続を貸出会社と照合|2026-12-12|暫定|
|C02|外国登録車のCL一時入国中は事故傷害の強制保険。保険に関する国際協定等適用車の除外あり|[www.cmfchile.cl](https://www.cmfchile.cl/transparencia/documentos/decreto_151_2013_SOAP_extranjero.pdf)|seguro obligatorio…acuerdos internacionales|政令151、2013-11-06施行|AR→CL。SOAPEX証明の要否を車ごとに照会。第三者賠償とは分ける|2026-12-12|確定|
|C03|Localiza Argentinaの出国許可USD 200一回、開始72営業時間以上前に申請。国内返却必須|[www.localiza.com](https://www.localiza.com/argentina/es-ar/preguntas-frecuentes/cruce-de-fronteras)|200 USD…72 horas hábiles…territorio argentino|記載なし|AR貸出1件、受取日の為替で支払。対象車のみ。免許・本人書類両面、国、往復日。E配車未確認|2026-12-12|暫定|
|C04|CL貸出時、契約と国際保険証書等を携行。原則上限90日、契約や保険期限が短い方を優先|[www.aduana.cl](https://www.aduana.cl/aduana/site/docs/20121029/20121029160528/r_8219_19_10_12_normativa_rent_a_car_19102012_version_final.pdf)|máximo de 90…contrato de arriendo y la póliza|CL税関2012年資料|CL→AR。現行の発行方法・押印・返却実務は要照合|2026-12-12|暫定|
|C05|Rueda Sobre La PatagoniaのN貸出。許可CLP 95,000、72営業時間以上前。免許・旅券写し、公証委任・車両書類・保険・一時出入書式|[ruedasobrelapatagonia.com](https://ruedasobrelapatagonia.com/arriendo-de-autos-para-cruzar-a-argentina/)|$95.000 CLP…72 horas hábiles…Formulario Único|記載なし|CL→AR貸出1件の許可。レンタル代別。原本・運転資格・免責を確認|2026-12-12|暫定|
|C06|同社のE返却は事前調整・国際許可条件でCLP 480,000提示|[ruedasobrelapatagonia.com](https://ruedasobrelapatagonia.com/arriendo-de-autos-para-cruzar-a-argentina/)|$480.000 CLP…por devolución|記載なし|CL貸出→E返却1台。許可料との重複・合算は見積確認、AR発へ転用しない|2026-12-12|暫定|
|C07|同社はNからRío Don Guillermo経由の運転約4～5時間、DoroteaはRío Turbio・RN40へ接続と案内|[ruedasobrelapatagonia.com](https://ruedasobrelapatagonia.com/arriendo-de-autos-para-cruzar-a-argentina/)|4 a 5 horas…Río Turbio|記載なし|N→Eの会社目安。国境待ち・休憩・路面の追加を別扱い|2026-12-12|暫定|
|H01|Hotel Kosten Aike、Gobernador Moyano 1243|[www.kostenaike.com.ar](https://www.kostenaike.com.ar/contact_1.html)|Gdor. Moyano 1243|記載なし|E、既存ARガイド掲載。税・取消・送迎は別確認|2026-12-12|確定|
|H02|同ホテルの標準ダブル、ベッド1～2台|[www.kostenaike.com.ar](https://www.kostenaike.com.ar/rooms_8.html)|Habitación Doble Estándar - 1 o 2 camas|記載なし|E、成人2人1室候補。3泊連続の実額・在庫未確認|2026-12-12|確定|
|H03|Hotel Costaustralis、Pedro Montt 262、ウォーターフロント|[www.hotelcostaustralis.com](https://www.hotelcostaustralis.com/)|Pedro Montt 262…Costanera de Natales|記載なし|N、既存CLガイド掲載。料金再照会|2026-12-12|確定|
|H04|同ホテルに標準ダブル|[www.hotelcostaustralis.com](https://www.hotelcostaustralis.com/habitaciones/)|Doble Standard|記載なし|N、成人2人1室候補。3泊連続の実額・在庫未確認|2026-12-12|確定|
|H05|同ホテルはNの空港・バスターミナル、PUQなどからの送迎を受付|[www.hotelcostaustralis.com](https://www.hotelcostaustralis.com/servicios/servicio-de-traslado-a-puerto-natales)|aeropuerto o terminal de buses…24 horas|記載なし|宿への往復方向はin/outの案内。無料変更取消は到着24時間以上前、片道料金・車単位・早朝対応は未確認|2026-12-12|確定|
|Z01|PNT別送迎会社の本文取得不可|[natalestransfer.com](https://natalestransfer.com/)|—|調査時|片道・1人・1台の価格未採用|2026-12-12|閲覧不可|
|Z02|Hertz Argentina追加料金ページ取得不可|[www.hertz.com.ar](https://www.hertz.com.ar/cargos-adicionales-de-alquiler)|—|調査時|レンタカー料金未採用|2026-12-12|閲覧不可|
|Z03|Magallanes道路PDF直取得不可|[vialidad.mop.gob.cl](https://vialidad.mop.gob.cl/Biblioteca/MAGALLANES.pdf)|—|調査時|X21の工事計画と当日状況を区別|2026-12-12|閲覧不可|
|Z04|PDIの観光カード再発行ページ直接取得不可|[www.pdichile.cl](https://www.pdichile.cl/tr%C3%A1mites-online/duplicado-de-tarjeta-de-turismo)|—|調査時|I07・21に代替。紛失時手続時刻・手数料は不明|2026-12-12|閲覧不可|

## 既存情報との突合・引渡し条件

|確認先|台帳との対応と判断|
|---|---|
|ARの `entry-argentina`、`transport-argentina`、`el-calafate`、`where-to-stay-argentina`|既存の入国用保険 `entry-argentina:559334d99cf1` をI11で再確認。I12・13で宣誓運用を分離。氷河1日ならE2泊の既存目安に予備1泊を追加。宿は `where-to-stay-argentina:681b2cd70a34`。既存の別会社空港運賃をVESの見積りとして使わない|
|CLの `entry-chile`、`transport-chile`、`puerto-natales-and-torres-del-paine`、`where-to-stay-chile`|申告 `entry-chile:44c06275de82`、TUM `entry-chile:775f6640d510`、宿 `where-to-stay-chile:2a08d02b0800`。観光ガイドの `8875ab760607`・`ca86cfb17725` はT16～18で10分差・往復券補足。`1307af15fc78` の2026年額はT05～07で範囲限定。旅券6か月という安全側の既存表現を全員の法定下限にしない。I18～20の臨時措置を別途照合|
|各国の `-trip-cost`、`-7-days`、`-10-days`、`first-trip-`、`health-and-safety-`、`best-time-`|ARのBuenos Aires・Mendoza、CLのSantiago・ValparaísoやSan Pedro中心の既存行程は費用・泊数の移植不可。空港・国境・公園の季節区分はそれぞれ別。チリ北部やCristo Redentorの時刻・閉鎖情報は不使用|
|別調査 `latamvela-research-argentina-classic-route.md`（Library ID `libfile_fde3_f-a9821a417a7c819180557f659245fe39_03bf9b738d248191b0094c5f8dac2632`）|同資料A02→本票A02、A19→A01、A23→Q14、P09→G03、G01～02・04～05→同番号、G07→X23、H03→H01、E01～02・05～07→I01～05・11～13。いずれも一次資料を再読。ARの一般料金・南部名・FTE・宿と保険の扱いを合わせた|

**検収記録**。調査と別の担当が初回27件・追補版145件を点検。追補版のID重複なし、8列、確認日、方向別の1月の曜日と集合、PNT営業予定、両町各3泊、人数別通貨計算、英国・豪州、SAG、AR保険、CL官報、車両と公園等の代表出典を再照合。一般区間の往復券、Pudeto時刻差、逆方向の運休損失、入園券の出発前購入、未成年の半額条件とT13の区間を反映。公園PDFの3ページ目は地図と確認した。最終版のI21は2018年掲載と判明し暫定に変更。全行の実地確認や全リンクの別担当再読ではない。最終組版・日付・計算・IDの検査は作成担当。

**次の検収で残す項目**。旅行日指定後に、両国の当日開閉と国境名、降車番線・再乗車条件、Eの市乗車料・決済、冬と肩季の実売、航空実便と空港接続、PNT工事変更、急な保健措置、AR宣誓規則、2027年のCL券額・日別上限・ガイド条件、山小屋・船、宿の税込額と全費目を再照合。時刻表は検索抜粋ではなく会社本文またはPDFページを開いて使用した。一般公開サイトが動的表示だけのもの、接続制限で本文が取れなかった経路は未確定のまま。公園販売画面の別経路でのHTML取得は接続時HTTP 403。照会送信・個人情報入力・予約は行っていない。

