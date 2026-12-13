# LatamVela 第3波調査メモ｜チチカカ湖を挟むペルー・ボリビア陸路

**2026-12-12 UTC／日本語の調査記録**　成人の短期観光、一般旅券、プーノ市内からラパス市内まで、または逆向き。目的地コードは PE＝ペルー、BO＝ボリビア。日付指定の購入操作、問い合わせ、予約、記事作成、Git変更は行っていない。

## 最初に判断すること

- **運行可否が先。** 2026-12-12付の独外務省案内はプーノ／クスコからBOへのバスの一部制限に言及（S01）。調査時点で特定の便が実際に走るかは未確認。停止時にデサグアデロへ自動で振り替わる根拠もない。
- **湖を目的にするならKasani経由を2区間に分ける。** 順応済みの成人向けに、起点2泊＋コパカバーナ2泊＋終点2泊、両方向7日6泊を基本案とした。国境は陸路。ティキーナの短い渡船はボリビア国内の区間で、太陽の島への船は別売りの任意行程。ラパスまたはプーノにその日のうちに着くプランは夜着になる（T01～05、T10）。
- **湖を省けるならDesaguadero経由も候補。** 確認できたのはPE発バス商品とBO発専用車手配商品。両側の業務・経由施設・道路・運行の確認が前提（T07・12・13、K02～05）。空路はリマ経由で行程の組み直しが必要（A03～04）。
- 調査判断と日程は台帳後半。事実IDの先頭はT＝公共交通・送迎、K＝国境、V＝旅券・入管、C＝税関・動植物、Y＝黄熱、S＝道路・船、H＝標高、A＝車・航空、L＝宿。

## 調査の範囲と照合基準

- [LatamVela main 64ebef86](https://github.com/YukiIkemori/latamvela/tree/64ebef8633b4342c9ff1a9419fabfdbc6c79f70f) をGitHubで解決し、同じSHAの英語版を参照。手元の旧版は採用しない。AGENTS.md、CLAUDE.md、docs/english-edition-rules.md（特に1～9、11・14・15）、docs/expansion-2026-12.md、両国の計画と版管理記録、英語作成スキルの調査部分、引継書§2-3を照合。1か国に置き相手国の滞在地も扱う短期移動＋宿泊の想定。配置案は peru。既存の記事や地図は変更しない。
- 比較設計は[AfricaVela](https://github.com/YukiIkemori/africa/blob/main/docs/multi-country-plan.md)のナイロビ〜アルーシャ型。[AsiaVela調査](https://github.com/YukiIkemori/mononippon/blob/main/asiavela/docs/research/next-2026-11/README.md)・[事実ID方式](https://github.com/YukiIkemori/mononippon/blob/main/asiavela/docs/runbooks/sea-rail-briefs/research.md)を参考にした。英語本文・記事JSON・翻訳は対象外。
- 参照した既存英語版は両国の entry、transport、first-trip、health-and-safety、best-time、trip-cost、10-days、PE の where-to-stay-lima、puno-and-lake-titicaca、BO の where-to-stay-bolivia、copacabana-and-isla-del-sol、la-paz。プーノの既存ガイドは市中心部とChucuitoというエリア指定。経路外のリマのホテルをプーノには移さない。
- 既存のペルー王道・クスコ・リマの調査台帳も参照。王道台帳H07の高所悪化時の下降、H18の国際空港入国時の電子TAMと区別する陸路手続き、L08の宿泊税を国籍だけで決めない点を継承。以下のIDは今回の台帳内のもの。
- **確定**は資料がその事実を明記した範囲に限る。**暫定**は日付未指定の時刻例・料金例・適用に確認が残る条件。**未確認**は根拠不足、**閲覧不可**は本文を取得できず根拠に不使用。各行の「無日付」はページ上で適用開始・終了の明記を拾えないもの。実旅程の運行・窓口開閉・在庫を保証しない。時刻は発着地の現地時計で整理し、国境内の時計基準が曖昧なら換算を固定しない。

## 移動の基礎台帳

|ID|確度・確認日|事実と条件、発表・適用日|出典・短い原文|
|---|---|---|---|
|T01|暫定 2026-12-12|PE→BO、Bolivia Hop片道通しパス。毎日掲載、プーノ08:00→国境11:00→コパカバーナ13:30、再乗車18:00→ティキーナ19:00→ラパス22:30。USD 49〜。無日付。旅行者1名のパス想定、支払画面での単位・座席は未確認。|[Bolivia Hop 往路](https://bushop.com/bolivia/passes/puno-to-copacabana-to-la-paz/) “From $49 USD” “LA PAZ (ARRIVAL) 22:30”|
|T02|暫定 2026-12-12|BO→PE、同社別商品。毎日掲載、ラパス07:00→ティキーナ10:00→コパカバーナ11:30、再乗車17:00→国境17:30→プーノ20:00。片道通しUSD 30〜。1名想定はT01と同条件、無日付。|[Bolivia Hop 復路](https://bushop.com/bolivia/passes/la-paz-to-copacabana-to-puno/) “Price from: … $30” “PUNO (ARRIVE) 20:00”|
|T03|暫定 2026-12-12|T01、T02の英語商品欄ではコパカバーナ発はHotel Gloria（Av. 16 de Julio）。プーノ・ラパスの対象宿、代替集合点、降車指定は予約時に選択。総合表との相違はT08。全宿の玄関送迎やコパカバーナでの降車番地の保証なし。ホストの国境補助あり。途中滞在可、各便12時間前までの変更を両ページに表示。座席再確保・返金条件は別。無日付。|[往路](https://bushop.com/bolivia/passes/puno-to-copacabana-to-la-paz/) “Departure point in Copacabana: Hotel Gloria”／[復路](https://bushop.com/bolivia/passes/la-paz-to-copacabana-to-puno/) “up to 12 hours before departure”|
|T04|暫定 2026-12-12|復路の島ツアーは英語12:30・西語14:00、どちらも4時間で17:00発のバス。往路も14:00＋4時間で18:00。運行会社の同日接続文言を採用しない。船の料金と通し運賃も切り分ける。無日付。|[英](https://bushop.com/bolivia/passes/la-paz-to-copacabana-to-puno/) “Departs 12:30pm”／[西](https://bushop.com/bolivia/es/passes/la-paz-copacabana-puno/) “Salida a las 14:00pm”|
|T05|確定 2026-12-12|Kasani–Yunguyoの陸路国境。BO国内のティキーナ海峡はバスを降りて客船、預け荷物は艀で別移動。コパカバーナ標高は同社の約3,841 m。2026-06-24更新。|[Bolivia Hop 路線解説](https://bushop.com/bolivia/guides/copacabana-bolivia-guide-lake-titicaca-isla-del-sol-travel-tips/) “Kasani-Yunguyo border crossing” “luggage rides separately”|
|T06|暫定 2026-12-12|Puno Tours販売、PE→BO片道1人USD 15〜、ホテル発約06:30→プーノのバスターミナル07:00→Kasani予定10:00→コパカバーナ12:00 BO、Av. 6 AgostoとAv. 16 Julio交差点のバスターミナル。送迎・乗り場使用料込み。窓口20～30分は商品目安。BOが1時間先。表示所要3時間30分と発着時刻差4時間に不整合、注意欄に別国境名も混入。無日付。|[Puno Tours 区間商品](https://punotours.com.pe/es/bus-puno-copacabana/) “12:00PM (Hora Bolivia)” “Av. 6 Agosto con Av. 16 Julio”|
|T07|暫定 2026-12-12|Puno Tours販売、PE→BO、Desaguadero経由片道1人USD 40〜。プーノ宿05:20→ターミナル06:00→国境08:30予定、手続き30～45分目安→ラパス13:00 BO。乗場料・宿からの送り・補助込み、食費・個人の査証費等別。終点は注意欄の主要ターミナルと行程欄の中心街の可能性に差。無日付。|[Puno Tours 直行商品](https://punotours.com.pe/en/bus-puno-la-paz-direct-service-through-desaguadero/) “Bolivia is 1 hour ahead of Peru” “main terminal or downtown area” “Desde:40.00USD”|
|T08|暫定 2026-12-12|両方向のコパカバーナ発。西語総合表には同じ18:00発ラパス行・17:00発プーノ行でWHITE ANCHORの記載。T03英語商品欄と不一致。無日付で新旧を判別不能。宿の玄関で待てばよいとは書かず、乗車券・アプリのピンと係員への再確認を条件にする。|[Bolivia Hop 総合表](https://bushop.com/bolivia/es/horarios/) “PUNTO DE SALIDA DE COPACABANA: WHITE ANCHOR”|
|T09|確定 2026-12-12|PE→BOでプーノの宿から集客、ラパス中心部で降車。BO→PEはラパスの宿から集客しプーノで降車、両市のホテル送迎案内。各2026-05-30。個別番地はT03。|[往路解説](https://bushop.com/bolivia/guides/puno-to-la-paz-by-bus-border-crossing-travel-time-tips/) “central drop-off in La Paz”／[復路解説](https://bushop.com/bolivia/guides/la-paz-to-puno-bolivia-to-peru-transport-guide/) “Hotel and hostel pickup in La Paz and drop-off in Puno”|
|T10|暫定 2026-12-12|ティキーナは現地払いの旅客船代を見込む。BOB現金、1人1回相当、金額未確定。乗客は小型船、向こう岸でバスに再乗車。往復どちらも旅客船と車両用艀を区別。2026-05-30のBO国内区間解説。|[コパカバーナ発](https://bushop.com/bolivia/guides/copacabana-to-la-paz-what-tourists-should-know-before-booking/) “Tiquina passenger boat fee”／[ラパス発](https://bushop.com/bolivia/guides/how-to-travel-from-la-paz-to-copacabana-safely-and-easily/) “boat fare on the spot”|
|T11|暫定 2026-12-12|TransZela社の毎日発表、Inca Suite。プーノ Terminal Terrestre の窓口C-10／Bloque 3掲載。ラパス行06:00・6時間・S/60とS/70、コパカバーナ行07:00・4時間・S/40とS/50。同社の各片道「Precio desde」、1名単価か・乗場料・国境名・降車番地は未確認。無日付。|[TransZela プーノ](https://www.transzela.com.pe/destinos/puno/) “Puno - Copacabana (Bolivia) … S/ 40 y S/ 50”|
|T12|暫定 2026-12-12|TransZela、ラパスTerminal Terrestreからプーノへ毎日15:30、6時間、BOB 180～220。コパカバーナのターミナルAv. 16 de Julio S/Nからプーノ直行は毎日17:30、4時間、BOB 100～150。片道の表示基準はT11と同じ。経由国境を特定できず。無日付。|[ラパス発](https://www.transzela.com.pe/destinos/la-paz/) “La Paz - Puno … 180 a 220 BS”／[コパカバーナ発](https://www.transzela.com.pe/destinos/copacabana/) “Copacabana - Puno (Directo) … 100 a 150 BS”|
|T13|暫定 2026-12-12|BO→PE。Rumbo Exploraのラパス宿→Desaguadero両国入管→プーノ宿の貸切手配商品。1～4名枠ミニバン片道USD 270表示で1名運賃への換算は不可。現地売上税込み、ラパス南部からの迎え・プーノ市外への送り割増、飲物・ガイド等別。13名以上のゼロ表示は見積もり待ち扱い。時刻・現地実運送者・同一車両での越境未確認。無日付。|[Rumbo Explora](https://transportbolivia.com/es/la-paz-2/la-paz-puno-transporte-privado/) “via Desaguadero … US$270.00 … 01 – 04 personas”|
|T14|暫定 2026-12-12|クリスマス・年始は修正ダイヤ、特に12/25・1/1前後。2026-11-11掲載で個別の年末年始運休日は未確定。先の日付の体験談は不使用。|[Bolivia Hop 年末年始](https://bushop.com/bolivia/guides/christmas-and-new-year-in-bolivia-what-travellers-should-know/) “modified holiday schedule”|

## 国境の時計と受付範囲

|ID|確度・確認日|事実と条件、発表・適用日|出典・短い原文|
|---|---|---|---|
|K01|確定 2026-12-12|PE＝GMT−5。BO＝GMT−4、プーノ→コパカバーナは1時間進め、逆は1時間戻す。無日付のPROMPERÚ、2016年行事用の中央銀行資料とT06・T07の時差が一致。BOのGMT−4はPEの現行GMT−5と運行会社の1時間差からも照合。|[PROMPERÚ](https://www.peru.travel/useful-data/climate) “GMT -5h”／[ボリビア中央銀行](https://www.bcb.gob.bo/eeb/sites/default/files/9eeb/brochure%209eeb_A_opt.pdf#page=7) “GMT -4 horas (todo el año)”|
|K02|確定 2026-12-12|BO税関の公表欄。Kasaniは月～金と土日祝とも08:00～22:00 BO。DesaguaderoのPuente Nuevo、Puente Viejo、CEBAFは同09:00～21:00 BO。管理事務所は平日09:00～17:00と別。無日付。個々の入管の最終受付時刻はこの表からは決められない。|[Aduana Nacional](https://www.aduana.gob.bo/horariosAduana) “KASANI … 08:00 22:00 … CEBAF … 9:00 21:00”|
|K03|確定 2026-12-12|PE税関のCEBAF Puno（Desaguadero–Moquegua道路km 3、Lupaca）案内は08:00～20:00 PE。入管・衛生・税関の並置統合管理。BO換算09:00～21:00でK02の同施設と一致。曜日例外・最終受付なし、無日付。町内の橋やKasaniに拡張不可。|[SUNAT 施設別](https://bienvenidoalperu.sunat.gob.pe/es.controles-aduaneros.html) “De 08:00 a 20:00 horas … integrado yuxtapuesto”|
|K04|暫定 2026-12-12|KasaniをBolivia Hopは07:30～18:00 PE＝08:30～19:00 BO、Desaguaderoを07:30～19:30 PE＝08:30～20:30 BOと記載。2026-05-30。後者は窓口区分が粗い。運行会社解説の数値で、行政の受付保証には使わない。|[Bolivia Hop比較](https://bushop.com/bolivia/guides/puno-to-la-paz-by-bus-border-crossing-travel-time-tips/) “07:30–18:00 Peru … 07:30–19:30 Peru”|
|K05|暫定 2026-12-12|Peru HopはKasani毎日08:00～19:30 PE＝09:00～20:30 BO、DesaguaderoのPE側24時間と二国間側08:00～20:00を併記。2026-09-02。K04より新しくても両国入管の裏付けなし。夜通しの通過は計画しない。|[Peru Hop](https://bushop.com/peru/guides/peru-to-bolivia-border-crossing-at-kasani-documents-timing-what-actually-happens/) “08:00 to 19:30 Peru time”|
|K06|確定 2026-12-12|BO税関 Kasani時間延長の決定RA-PE-01-052-26は2026-07-21、回覧214/2026掲載08-25。別紙の期間は取得できず、現在の開閉判定はK02の範囲にとどめる。|[回覧一覧](https://www.aduana.gob.bo/NOR_circulares?page=1) “AMPLIAR EL HORARIO … KASANI”|
|K07|暫定 2026-12-12|KasaniのPE→BO。ペルー側降車・出国審査、徒歩で移動、ボリビア入国審査、荷物確認に備えて再乗車。平日朝20～45分、週末・学校休暇45～90分、祝日等は2時間に及ぶという同社目安。超過あり。2026-09-02、国籍別査証の説明はV03と衝突するため不採用。|[Peru Hop 当日動線](https://bushop.com/peru/guides/peru-to-bolivia-border-crossing-at-kasani-documents-timing-what-actually-happens/) “Peruvian exit office … The walk to Bolivia … Bolivian entry office”|
|K08|暫定 2026-12-12|BO→PEでもKasaniとYunguyoで二つの入管を通ると運行者が明記。2026-05-30。BO出国印とPE入国印を別々に確認。国境での荷物持ち出しは係員と現場指示を優先。|[Bolivia Hop 復路](https://bushop.com/bolivia/guides/la-paz-to-puno-bolivia-to-peru-transport-guide/) “two separate immigration offices”|
|K09|閲覧不可 2026-12-12|PE入管のKasani再開記事（2024-08-04）、Candelaria 2026増員案内は本文取得不可。祭事特別対応や検索抜粋から平常時刻を転記しない。両国入管それぞれの最新Kasani締切は未確認。|[Migraciones 2024](https://www.gob.pe/institucion/migraciones/noticias/998396-puno-migraciones-fortalece-la-seguridad-y-el-control-migratorio-en-frontera-con-bolivia)／[Migraciones 祭事](https://www.gob.pe/institucion/migraciones/noticias/1339710-migraciones-refuerza-atencion-en-puestos-de-control-fronterizo-con-bolivia-por-la-festividad-de-la-virgen-de-la-candelaria-2026)|

**遅延をどう扱うか（判断）**　KasaniでK04・05が重なる時間は08:00～18:00 PE／09:00～19:00 BO。便を選ぶ目安で、受付時間の確定値にはしない。T01の国境11:00はPEならBO正午、BOならPE10:00。T02の国境17:30はBOならPE16:30で早い方の閉時刻まで90分、PEならBO18:30で30分しかない。いずれも時刻の基準・係員の待機・最終受付を照合できることが条件。越境前に日中の余裕を確保できなければ日を替える。通過遅れを取り戻すために閉鎖中の窓口を素通りしない。T07の08:30をBO時刻と解した場合はCEBAF開始前。経由施設と時計を予約時に聞く。K03はあくまで同施設を使うときの根拠。

## 観光入国の比較と書類

|ID|確度・確認日|事実と条件、発表・適用日|出典・短い原文|
|---|---|---|---|
|V01|確定 2026-12-12|英国の一般British citizen旅券。PE観光は査証免除、到着から残存6か月。英FCDOは通常初回入国起算180日中90日までと説明し、別に365日中最長183日の裁量を記載。無日付。既存entry-peruの90*（初回から365日内、同期間の延長1回）とは数え方が違う。延長・再入国を前提にしない。|[英FCDO PE](https://www.gov.uk/foreign-travel-advice/peru/entry-requirements) “90 days in a 180 day period”|
|V02|確定 2026-12-12|同英国旅券。BO観光は査証免除。英FCDOは到着から6か月、空白2頁、年90日、30日印でも更新印不要と説明。無日付。短期旅程に限り採用し、押印と許可期間に疑問があればその場で確認。|[英FCDO BO](https://www.gov.uk/foreign-travel-advice/bolivia/entry-requirements) “at least two blank pages … 30-day stamps”|
|V03|確定 2026-12-12|米国の一般旅券。BO政令5497号第2条II（2025-12-01）は米国をIIIからIへ移す。米国務省の短期観光案内は年90日未満、到着から残存6か月。旧い在英BO大使館のIII表、Peru Hopの米国人到着査証支払例は使用しない。|[BO官報](https://www.gacetaoficialdebolivia.gob.bo/normas/verGratis_gob/280992) “del Grupo III al Grupo I … ESTADOS UNIDOS DE AMÉRICA”／[米国務省BO](https://travel.state.gov/en/international-travel/travel-advisories/bolivia.html) “less than 90 days in a year”／[在英BO旧表](https://bolivianembassy.co.uk/visa-grupos-1-2-3/) “ESTADOS UNIDOS DE AMERICA”|
|V04|確定 2026-12-12|同米国旅券。PE観光90日以下は査証免除、入国から残存6か月、入国印用空白1頁。公用・外交旅券を除外。米国務省PE勧告発出2026-08-20、BOは2026-05-07。各入管規則の施行日とは区別。|[米国務省PE](https://travel.state.gov/en/international-travel/travel-advisories/peru.html?cid=OFFL) “90 days or less … 1 blank visa page”|
|V05|確定 2026-12-12|カナダ普通旅券。PEは同政府仏語版で予定出国日から残存6か月、365日中90日未満の観光査証免除。2026-12-10更新。V01・04や既存PE記事の起算日を機械転用しない。|[加政府PE](https://voyage.gc.ca/destinations/perou) “6 mois après la date prévue de votre départ … moins de 90 jours”|
|V06|暫定 2026-12-12|同カナダ旅券。BOは到着から残存6か月、観光免除は英語「30日まで」／仏語「30日未満」。ともに2026-10-14更新。30日目は留保し、長くなるなら期限前の移民局手続きと累計を確認。|[加政府BO英](https://travel.gc.ca/destinations/bolivia) “up to 30 days”／[同仏](https://voyage.gc.ca/destinations/bolivie) “moins de 30 jours”|
|V07|確定 2026-12-12|日本の一般旅券。PE入国時6か月、連続90日を超えない観光で事前査証不要。BOは観光査証不要、暦年で累計上限90日、再入国でリセット不可。BO残存条件はV08。両国とも許可日数は現場で確認。|[在PE日本大使館 2026-04-28](https://www.pe.emb-japan.go.jp/itpr_ja/11_000001_01974.html) “継続して90日を超えない観光目的”／[在BO日本大使館 2025-08-11](https://www.bo.emb-japan.go.jp/itpr_ja/nyuukoku.html) “1月1日～12月31日の間”|
|V08|確定 2026-12-12|在英BO大使館表のカナダ・日本・英国はI（有効6か月以上）。例外比較にインド旅券はII。Iは観光免除、IIは要査証、IIIは移民局事前照会も必要。無日付、V03改正分を優先。II・IIIにBO領事館が挙げる残存6か月、旅程・招待状・宿、資力、赤背景4×4写真、申請書、手数料証憑、該当地域の黄熱証明を事前確認。Kasaniの当日発給は前提外。|[在英BO大使館](https://bolivianembassy.co.uk/visa-grupos-1-2-3/) “minimum validity of 6 months … INDIA”／[BOイロ領事館](https://consulados.cancilleria.gob.bo/ilo/visas/) “previa consulta a la Dirección General de Migración”|
|V09|暫定 2026-12-12|在英PE領事館保管の表も加・米・日で観光NOと90、英NOを掲載。日付の古い制度が混在し、現行の注番号・通算規則を裏付ける目的では不使用。|[PE領事館表](https://www.consulado.pe/es/londres/tramite/Documents/Visa%20Requierments.pdf#page=1) “Canadá … NO … 90 … Japón … NO … 90”|
|V10|閲覧不可 2026-12-12|entry-peruにあるPE外務省の一般旅券表の当該版は本文再取得不可。英国・加国の起算日や再延長条件を同一扱いにしない。|[PE外務省 既存参照PDF](https://cdn.www.gob.pe/uploads/document/file/10954395/2315744-requerimientos-y-exoneracion-de-visas-para-ciudadanos-extranjeros-que-cuenten-con-pasaportes-ordinarios.pdf?v=1794496901)|
|V11|確定 2026-12-12|BO入国。加政府は入国前にSIGEMIGで全宿泊先登録、未登録時は入国地点での登録と指示、未履行は出国時罰金、復路・第三国行き券と資力の提示可能性を案内。2026-10-14。公式画面は入口のみで送信・動作未検証。|[加政府](https://travel.gc.ca/destinations/bolivia) “lodging information for the entire stay”／[移民局窓口](https://sistemas.migracion.gob.bo/sigemig/) “DIGEMIG”|
|V12|確定 2026-12-12|2021-08-25政令4574号（官報08-26）、宿の報告義務と外国人の住所変更後48時間以内の報告規定。日本大使館は2021-10-01以降の入国者の住所等登録を案内。短期宿替え全件が法令上の住所変更に等しいか未確認。宿任せにせず予定変更を登録先に確認。|[BO官報](https://www.gacetaoficialdebolivia.gob.bo/normas/verGratis_gob/168566) “cambio de domicilio … cuarenta y ocho (48) horas”／[日本大使館](https://www.bo.emb-japan.go.jp/itpr_ja/nyuukoku.html) “滞在先住所等を登録”|
|V13|確定 2026-12-12|BOの有効な滞在資格がない外国人は入国時に医療保険証明を提示、と独外務省。2026-12-03から有効の案内。紙かオフラインで用意し、高所・緊急搬送の補償範囲も個別確認。陸路で入国印を取り、漏れは直ちに移民局へ。|[独外務省BO](https://www.auswaertiges-amt.de/de/service/laender/bolivien-node/boliviensicherheit-213428) “bei Einreise einen Krankenversicherungsschutz vorlegen”|
|V14|確定 2026-12-12|PE陸路入国時はその場で旅券印確認。2023-05-29からの国際空港の押印廃止との違い。BO→プーノ州は夜間・早朝の未押印に特に注意。日本大使館は後日判明時に入国地点へ戻る手続き、英政府はオンライン申請と本人名の券・直前国出国印を例示。行先や資格ごとの処理をMigracionesに照会。|[在PE日本大使館 2025-04-11](https://www.pe.emb-japan.go.jp/itpr_ja/00_001545.html) “その場で入国審査官に押印を求めてください”／[英政府](https://www.gov.uk/foreign-travel-advice/peru/entry-requirements) “a bus ticket in your name”／[PE入管](https://cel.migraciones.gob.pe/ConsultaTAMVirtual/VerificarTAM) “TAM Virtual”|
|V15|確定 2026-12-12|PE→BOの出入国両印を英国・加政府が明記。BO出国印もV14の裏付けとして保存。空路入国のPEデジタル記録は陸路出国前にV14の入管照会で保存。|[英政府](https://www.gov.uk/foreign-travel-advice/bolivia/entry-requirements) “stamped on both sides”／[加政府](https://travel.gc.ca/destinations/bolivia) “upon exiting the country”|
|V16|暫定 2026-12-12|PROMPERÚ（無日付）は米・加・英等の観光査証免除、入国から残存6か月、最長90日・延長不可を案内。加の予定出国起算、英の期間計算、既存記事の延長可と衝突。今回の短期のみ比較し、長期の算式は現行外務省表・担当入管に戻す。|[PROMPERÚ](https://www.peru.travel/useful-data/visa-and-entry-requirements) “90 days, which cannot be extended”|
|V17|確定 2026-12-12|2025-12-02掲載のBO外務省発表で米国のI移行を再確認。段階的実施と明記。署名日をそのまま全窓口の一斉適用日としない。現在の米国務省案内と組でV03を採用。|[BO外務省](https://consulados.cancilleria.gob.bo/base/embajadass_noticias/bolivia-elimina-desde-hoy-restricciones-politicas-de-visado-a-ocho-paises-y-abre-una-nueva-etapa-de-puertas-abiertas-al-mundo/) “Grupo I … Estados Unidos … implementación de la medida será gradual”|

## 税関・動植物検疫・黄熱（両方向で再判定）

|ID|確度・確認日|事実と条件、発表・適用日|出典・短い原文|
|---|---|---|---|
|C01|確定 2026-12-12|BO入出国とも、国籍を問わず成人は各人のForm 250（携帯品・外貨）。規則RD-01-044-25版3、2025-06-27決議、07-03施行、第10・11条。オンライン・統合管理区域等のQR・AN Viajeroで原則デジタル。機器なしやシステム障害時の紙例外あり。前回の入国分を出国用に流用しない。|[BO税関規則](https://www.aduana.gob.bo/sites/default/files/ReglamentoVigente/RD-01-044-25%20%20%3D%20%2027_06_2025%20REGLAMENTO%20DEL%20R%C3%89GIMEN%20DE%20VIAJEROS%20Y%20CONTROL%20DE%20DIVISAS%20V3.pdf) “03/07/2025 … ingrese o salga … formato digital”／[公式入口](https://www.aduana.gob.bo/node/168) “Formulario Digital”|
|C02|確定 2026-12-12|同規則第55条。BO現金（他通貨相当を含む、旅行者単位）は入国USD 10,000～50,000、出国USD 10,000～20,000を金額・出所・使途とともに申告。上限超は認可金融機関等経由。少額でもC01の提出義務が残る。|[BO税関要約](https://www.aduana.gob.bo/sites/default/files/orientacionAduanera/RegimenViajeros.pdf#page=2) “10 mil y 50 mil … 10 mil a 20 mil”／[第55条](https://www.aduana.gob.bo/sites/default/files/ReglamentoVigente/RD-01-044-25%20%20%3D%20%2027_06_2025%20REGLAMENTO%20DEL%20R%C3%89GIMEN%20DE%20VIAJEROS%20Y%20CONTROL%20DE%20DIVISAS%20V3.pdf) “origen y el destino”|
|C03|確定 2026-12-12|PE→BO。携帯の果実・種子・植物・生鮮農産物・動物性品等はSENASAG検査対象（同第45条）。2018年検査手順では許可品にも密封・表示等の条件、禁止品や不適合品は没収・廃棄。個別食品の最新許容リストは未確認。|[第45条](https://www.aduana.gob.bo/sites/default/files/ReglamentoVigente/RD-01-044-25%20%20%3D%20%2027_06_2025%20REGLAMENTO%20DEL%20R%C3%89GIMEN%20DE%20VIAJEROS%20Y%20CONTROL%20DE%20DIVISAS%20V3.pdf) “plantas, frutos comestibles, semillas”／[SENASAG 2018](https://www.senasag.gob.bo/phocadownload/RESOLUCIONES_ADMINISTRATIVAS/INOCUIDAD_ALIMENTARIA/ResAdms2018/RA_07_2018.pdf#page=52) “envases herméticos … DECOMISADOS y DESTRUIDOS”|
|C04|確定 2026-12-12|BO→PE。SUNATは課税・制限品や規定額超の現金等の携帯時にDeclaración Jurada de Equipaje、Bienvenido al Perúのデジタル手続きを案内。農畜産品等には許可が必要なものがある。SENASAは動植物由来品申告を案内。2015年収載の旧FAQの紙配布方法や量は現在の国境での運用保証に使わない。|[SUNAT](https://www.sunat.gob.pe/orientacionaduanera/viajeros/equipaje_reglas.html) “Declaración Jurada de Equipaje digital … Productos agropecuarios”／[SENASA 旅客向けPDF](https://www.senasa.gob.pe/senasa/descargasarchivos/2015/07/Preguntas-frecuentes_DSV1.pdf#page=12) “deben declarar los productos de origen animal o vegetal”|
|C05|確定 2026-12-12|PEは現金＋譲渡可能な金融証書等USD 10,000相当超を申告、USD 30,000超の持込不可、上限超は金融機関経由。出国も同額と米国務省。BO入国側の上限をPE出国側で使えない。無日付の税関案内、通常の成人旅行者。|[SUNAT](https://bienvenidoalperu.sunat.gob.pe/es.ingreso-y-salida-de-dinero-en-efectivo.html) “superior a US$ 10,000 … US$ 30,000”／[米国務省PE](https://travel.state.gov/en/international-travel/travel-advisories/peru.html?cid=OFFL) “Same limits as entry”|
|C06|確定 2026-12-12|BO税関版3第37・53条。国際バス、観光車、徒歩も対象。現金と携帯品の検査はBO入国時は入国審査後、BO出国時は出国審査前。第30条で国際道路旅客運送は許可・登録、預け荷物ごとの番号票あり。2025-07-03施行。|[BO税関規則](https://www.aduana.gob.bo/sites/default/files/ReglamentoVigente/RD-01-044-25%20%20%3D%20%2027_06_2025%20REGLAMENTO%20DEL%20R%C3%89GIMEN%20DE%20VIAJEROS%20Y%20CONTROL%20DE%20DIVISAS%20V3.pdf) “después del control migratorio … previo al control migratorio”|
|Y01|確定 2026-12-12|BO保健省決議0028（2009-01-21付写し）第1項は高リスク地域訪問の外国人に接種証明または当該地域入り10日前の接種を求める。独外務省もBOの該当地域への立入りを条件としている。入境時の全例免除を導けない。|[BO保健省](https://minsalud.gob.bo/component/jdownloads/?Itemid=465&catid=2&id=124%3Aresolucion-ministerial-n-0028&task=download.send#page=1) “zonas de Alto Riesgo … con 10 días de anticipación”／[独外務省BO](https://www.auswaertiges-amt.de/de/service/laender/bolivien-node/boliviensicherheit-213428) “Ausschließlich bei Einreise in bolivianische Gelbfiebergebiete”|
|Y02|暫定 2026-12-12|PE→BO。英国FCDOは伝播リスク国からの入国時、NaTHNaCはそれに該当する1歳以上に黄熱予防接種証明を要求と記す。PEは一部にリスクあり。BOの加政府仏語版も流行国からの到着を条件とする。英案内の施行日記載なし、加政府2026-10-14。|[FCDO BO](https://www.gov.uk/foreign-travel-advice/bolivia/entry-requirements) “country listed as a transmission risk”／[NaTHNaC PE](https://travelhealthpro.org.uk/country/177/peru) “risk of yellow fever transmission in parts of Peru”／[NaTHNaC BO](https://travelhealthpro.org.uk/country/30/bolivia) “aged 1 year or over arriving from countries with risk”／[加政府](https://voyage.gc.ca/destinations/bolivie) “où sévit la fièvre jaune”|
|Y03|暫定 2026-12-12|米CDCのBO欄（2025-04-23）は入国要件を全到着者1歳以上と記載。一方で高所のみ（2,300m超）やラパス市のみの旅行への接種は非推奨。在BO日本大使館は原則提示不要と説明。接種の医学的推奨、入国時の提示、低地旅行を別判定。|[CDC BO](https://wwwnc.cdc.gov/travel/destinations/traveler/none/bolivia) “required for all arriving travelers ≥1 year old”／[日本大使館](https://www.bo.emb-japan.go.jp/itpr_ja/nyuukoku.html) “原則として黄熱病予防接種の国際証明書（イエロカード）の提示は不要”|
|Y04|確定 2026-12-12|BO→PE。CDC PE欄2026-02-12では入国の黄熱接種要件なし。一方プーノ州でも2,300m未満の対象地域を旅する生後9か月以上には推奨。湖岸と低地を区別。|[CDC PE](https://wwwnc.cdc.gov/travel/destinations/traveler/none/peru) “Vaccine is not required”|
|Y05|確定 2026-12-12|初回黄熱接種証明の有効開始は接種10日後、原則生涯有効。2024-07-15レビュー。接種の可否や免除証明の受理は個別相談。|[CDC ICVP](https://wwwnc.cdc.gov/travel/page/icvp) “10 days after the date of primary vaccination”|

**予約への反映**　PEからBOへ渡る場合は、先に立ち寄った国、乗継、低地訪問、年齢、既往・禁忌を示して渡航外来とBO領事当局に照会。手元の有効な国際証明書を携行する。高地のみでも一律に不要とせず、禁忌で証明が用意できない場合は免除の受理が分かるまで払戻不可の予約を保留。BOからPEへ進む人も、旅行開始時点のBOへの入国条件を先に処理する。

## 運行を見合わせる条件、湖と標高

|ID|確度・確認日|事実と条件、発表・適用日|出典・短い原文|
|---|---|---|---|
|S01|確定 2026-12-12|独外務省BO 2026-12-03版とPE 12-02版（両方12-12表示）。11-30にBO運輸組合が無期限ストを呼びかけ、PE側はクスコ／プーノ→BOのバスに一部制限と明記。逆方向・特定便の運休や再開までは確認不可。PE側はプーノ周辺の夜間長距離バスの襲撃にも言及。|[独BO](https://www.auswaertiges-amt.de/de/service/laender/bolivien-node/boliviensicherheit-213428) “unbefristeten Streik”／[独PE](https://www.auswaertiges-amt.de/de/service/laender/peru-node/perusicherheit-211938) “Busverkehr von Cusco/Puno nach Bolivien teilweise eingeschränkt”|
|S02|確定 2026-12-12|BO政令5707号、2026-09-14、第2条は全国の非常事態を当初期間終了から90暦日延長。独外務省の12-17までとの予想は解除日の確約ではない。T01～14の各便が走れるかとは別問題。|[官報](https://www.gacetaoficialdebolivia.gob.bo/normas/verGratis_gob/281349) “Se amplía por noventa (90) días calendario”／[独BO](https://www.auswaertiges-amt.de/de/service/laender/bolivien-node/boliviensicherheit-213428) “voraussichtlich 17. Dezember 2026”|
|S03|確定 2026-12-12|PEでは抗議で道路・鉄道の障害や陸路入管の予告なき停止があり得る。プーノも対象。夜間は宿手配の認可車を使う。SUTRANの地図本体は動的で開通判定不可。英国の国別ページ更新2026-11-26。|[英PE](https://www.gov.uk/foreign-travel-advice/peru/safety-and-security) “suspension of immigration services at land borders”／[SUTRAN地図（現在値未確認）](https://alertasviales.sutran.gob.pe/)|
|S04|確定 2026-12-12|BOでは道路封鎖、燃料不足、雨期11～3月の崩落に注意。英政府はコパカバーナ→ラパスで直通バスを助言。BO国内からABCの道路情報を確認、国外では現地運行会社にも照会。国別ページ更新2026-12-02。|[英BO](https://www.gov.uk/foreign-travel-advice/bolivia/safety-and-security) “try to use a direct bus … landslides”／[ABC道路当局](https://www.abc.gob.bo/herramienta/mapa-de-transitabilidad2025/) “Red Vial Fundamental”|
|S05|確定 2026-12-12|加政府BO 2026-10-14。人がいないように見える封鎖も越えない。国境・湖・エルアルト空港の道路は出発前に確認、常用薬に余裕を持たせる。ラパスは宿から登録無線タクシー手配。|[加政府BO](https://travel.gc.ca/destinations/bolivia) “even if they appear unattended”|
|S06|確定 2026-12-12|チチカカ湖の船は簡素なものがある。全員分の救命胴衣と安全装備を確認し、過積載や危険に見える船は見送る。英国別更新2026-12-02・加2026-10-14。|[英BO](https://www.gov.uk/foreign-travel-advice/bolivia/safety-and-security) “Check life jackets are provided”／[加政府BO](https://travel.gc.ca/destinations/bolivia) “overloaded or unsafe”|
|S07|確定 2026-12-12|PEアンデスは4～10月が少雨で夜は冷え、11～3月多雨（無日付の地域傾向）。BO湖側の運行会社案内は5～10月を乾期、12～3月を雨期とし、午後の荒天欠航・祝日変動に言及。2026-06-24。期間の違いを統合しない。|[PROMPERÚ](https://www.peru.travel/useful-data/climate) “sunny days, cold nights”／[Bolivia Hop](https://bushop.com/bolivia/guides/isla-del-sol-travel-guide-how-to-visit-from-copacabana/) “occasionally cancels the afternoon boat”|
|S08|暫定 2026-12-12|コパカバーナ湖畔の主桟橋からIsla del Sol。地元船の参考例08:30／13:30、南Yumaniまで約1.5時間、北Challapampaまで2～2.5時間。往復券BOB 30～40目安、集落ごとにBOB 5～15。旅客1名想定、現地事業者の料金表・帰りの時刻・通行可否は未確認。2026-06-24の他社紹介で、Bolivia Hopは島の船を運航しない。確定費用から除外。|[島案内](https://bushop.com/bolivia/guides/isla-del-sol-travel-guide-how-to-visit-from-copacabana/) “08:30 and 13:30 … 30 to 40 Bolivianos … does not operate the island boats”|
|S09|暫定 2026-12-12|PE湖側に1日増やす場合のPuno Tours商品。中心部宿07:15、プーノ港07:30→ウロス→タキーレ（上陸後約25分歩行）→プーノ16:00、宿送迎。日付未指定。乗継日は避ける。|[Puno Tours 日帰り](https://punotours.com.pe/es/tour-islas-de-los-uros-y-taquile/) “07:15AM … 04:00PM”|
|H01|確定 2026-12-12|市の目安。プーノ3,827 m、コパカバーナ3,841 m、ラパス3,640 m。湖面はPROMPERÚ 3,810 m、TransZelaの別欄では3,812 m。市と湖面の標高、宿ごとの高さを混同しない。いずれも無日付。|[プーノ](https://www.transzela.com.pe/destinos/puno/) “3,827 m.s.n.m.”／[コパカバーナ](https://www.transzela.com.pe/destinos/copacabana/) “3,841 m.s.n.m.”／[ラパス](https://www.transzela.com.pe/destinos/la-paz/) “3,640 m.s.n.m.”／[PROMPERÚ](https://www.peru.travel/attractions/lake-titicaca) “3,810 meters”|
|H02|確定 2026-12-12|CDC Yellow Book 2025-04-23。低地から一気に高い場所で寝ない。約2,450～2,750mで少なくとも2～3泊という段階順応例。3,000m超で睡眠標高の上げ幅は一晩500m以内、1,000m上がるごとに順応夜を追加。最初の48時間は軽い活動のみ、飲酒を避ける。|[CDC](https://www.cdc.gov/yellow-book/hcp/environmental-hazards-risks/high-altitude-travel-and-altitude-illness.html) “2–3 nights … no greater than 500 m … only mild exercise”|
|H03|確定 2026-12-12|同CDC。高山病症状があればより高い所で寝ない。休養・処置でも悪化すれば下降。安静時の息苦しさ、混乱、まっすぐ歩けないなどは緊急の医療評価と安全な下降・搬送を優先。ボート・バス待ちで様子を見ない。|[CDC](https://www.cdc.gov/yellow-book/hcp/environmental-hazards-risks/high-altitude-travel-and-altitude-illness.html) “Never ascend … Descend … dyspnea at rest … ataxia”|

## 車・空路の代替と宿の根拠

|ID|確度・確認日|事実と条件、発表・適用日|出典・短い原文|
|---|---|---|---|
|A01|確定 2026-12-12|BO税関の自家用観光車。ペルー欄は249/A、本人移民手続き後に身分・所有証書、非所有者はBO領事発給書類、非所有で出国時は公証委任状。SIVETURの期限・署名・印を確認。車の滞在は最長90日、実際の期限優先。有償旅客車への転用不可。無日付。|[BO税関](https://www.aduana.gob.bo/vehiculos-turismo) “Formulario 249/A … Poder Notarial … SIVETUR”|
|A02|確定 2026-12-12|BO→PE、国外居住の観光客が外国登録車で入国。旅券等と移民許可、LPAまたはCIT、事前仮登録（有効10暦日）、登録・所有書類、SOAT。非所有なら有効期間明記の賃貸契約原本等に領事認証またはアポスティーユ。PE登録車の一時出国はLPA／CST等別扱い。無日付。|[SUNAT](https://asistenteaduanero.sunat.gob.pe/vehiculos-para-turismo) “Original del contrato de alquiler … SOAT”|
|A03|暫定 2026-12-12|プーノ中心部宿↔フリアカ空港のPuno Tours専用送迎、両方向手配あり。各方向約1時間、車両3人までUSD 37／6人までUSD 45、湖岸宿は約1時間15分、同USD 40／48。1台の移動目安、往復一括料金にしない。無日付。|[Puno Tours](https://punotours.com.pe/es/traslado-aeropuerto-puno/) “vehículo completo y no son por persona”|
|A04|暫定 2026-12-12|LATAMの個別直行表示例。JUL→LIM 2027-03-16、LIM→LPB 03-17、LIM→JUL 03-19。各区間・各日個別販売の根拠。リマ泊の例を作れるが同一券・荷物通し・返金や逆のLPB→LIM・JUL↔LPB直行の保証はない。|[LATAM JUL→LIM](https://www.latamairlines.com/pe/es/destinos/vuelos-desde-juliaca-a-lima) “Vuelo directo Desde Juliaca Lima”／[LIM→LPB](https://www.latamairlines.com/pe/es/destinos/bolivia/vuelos-desde-lima-a-la-paz) “Lima La Paz El Alto Intl.”／[LIM→JUL](https://www.latamairlines.com/pe/es/destinos/vuelos-desde-lima-a-juliaca) “Desde Lima Juliaca”|
|L01|確定 2026-12-12|既存 where-to-stay-bolivia のHotel Gloria Copacabana（同ガイドの節約帯）。Av. 16 de Julio s/n。Hotel Gloria La Paz（中価格帯）はC. Potosí 909。コパカバーナ個別ページにもラパスの番地が出るため、チェーンの施設別住所を優先。無日付。|[公式施設別連絡先](https://www.hotelgloria.com.bo/contactos.php) “c. Potosí Nro. 909 … Av. 16 de Julio s/n - Copacabana”／[湖畔個別ページ](https://copacabana.hotelgloriatravel.com/) “C. Potosí # 909”|
|L02|暫定 2026-12-12|Hotel Gloria Copacabana、Simple o DobleとMatrimonialは各BOB 470表示、朝食込み。既存ガイド基準で大人2名1室1泊として試算する場合のみ。ホテル個別ページは日付・泊単位・税・取消条件の明記を確認できず。バス集合場所を確かめる拠点。|[コパカバーナ公式](https://copacabana.hotelgloriatravel.com/) “Simple o Doble - Incluye desayuno … Bs. 470”|
|L03|暫定 2026-12-12|Hotel Gloria La Paz、Doble BOB 470表示。夜間暖房、専用バス。既存bolivia-10-daysと同じ宿。L02と同一の単位留保。朝食の包含や22:30以降の受付を保証せず、到着前に確約が必要。|[ラパス公式](https://lapaz.hotelgloriatravel.com/) “Habitación Doble … Bs. 470 … calefacción por la noche”|
|L04|確定 2026-12-12|既存PEガイドのHistoric centreに補う新規実名候補。Hotel Hacienda Puno、Jr. Deustua 297。Plaza de Armasそばで中央部集客地を利用しやすい。Hacienda Plaza de Armas Puno（Jr. Puno 419）と別。価格帯・2名1泊・送迎対象・深夜対応は未確認。無日付。|[ホテル公式](https://www.hhp.com.pe/hotel-hacienda-puno-3/) “en el centro histórico”／[公式住所録](https://www.hhp.com.pe/contact-us/) “Jr Deustua 297 – Puno”|
|L05|未確認 2026-12-12|プーノの追加料金調査。Hostal Acuariusは読み取り時にロゴのみ。検索抜粋の割引料金は採用せず。既存記事での実名確認を満たすのはL01のBO側2軒。|[Hostal Acuarius](https://www.hostalacuariuspuno.com/) “Logo Hostal Acuarius”|

## 両方向の成立条件と日程検算（編集判断）

**高所順応を済ませて起点に着いた成人2名が1室を使う市内間の7日6泊。** 国際線・低地からの段階順応・起点への長距離アクセスは別。T01・02の途中滞在が実際に予約でき、S01～05に支障がなく、K04～08の手続きに間に合う日の案。ラパスも標高3,640 mでプーノより少し低いだけ。どちら向きでも低地からの初日を湖岸の順応夜に読み替えない。H01～03に沿って段階を増やす。初日が海抜近くからの移動ならこの日数をそのまま提示しない。

|日|PE→BOの動き・その晩|BO→PEの動き・その晩|
|---|---|---|
|1|プーノ中心部着、休養・宿からの集合確認。プーノ①|ラパス中心部着、休養。既にBOにいるのでSIGEMIGと入国印を点検。ラパス①|
|2|体調確認、湖畔短時間。BO登録と翌朝の配車・営業を確認。プーノ②|移動負荷を抑え、渡船・集合と道路確認。ラパス②|
|3|08:00 PE発、Kasani越境、13:30 BO着。市街の平坦部だけ。コパカバーナ①|07:00 BO発、10:00ティキーナ、11:30着。国内移動で旅券手続きなし。コパカバーナ①|
|4|南部Yumani往復は任意。帰港便・着岸地・集落通行が読めない日は湖畔で過ごす。コパカバーナ②|同じく島か湖畔。荷物・翌日の国境・プーノ送迎を確認。コパカバーナ②|
|5|18:00 BO発、19:00渡船、22:30ラパス。暗くなるため遅着対応と送迎手配を条件とする。ラパス①|17:00 BO発、17:30国境表示、20:00 PE着。K04～08の余裕が不足なら日付・便変更。プーノ①|
|6|道路・船の遅れを吸収。当初の便が動けば市内軽散策。ラパス②|遅れを吸収。順調なら中心部の軽い散策。プーノ②|
|7|交通を再確認して次の移動へ。宿泊加算なし|次の移動へ。JUL発ならA03の送迎と搭乗手続きを別々に見込む。宿泊加算なし|

- **時差検算**　往路D3の08:00 PEは09:00 BO、実4時間30分。D5は4時間30分。復路D3は4時間30分、D5の17:00 BOは16:00 PE、実4時間。同日通しなら時計上は往路13時間30分、復路14時間（滞在含む）。商品説明の移動時間だけで荷物預け・島・次便を詰めない。両方向とも実際の終点着は夜。T06・07のホテル集合は発車時刻と別。
- **短くする場合**　高所順応済みで、湖を岸から見る目的なら両方向とも起点1＋湖畔1＋終点2＝5日4泊。D2に第一区間、D3に第二区間、D4予備、D5出発。湖畔泊を抜くと通し券の同日移動は掲載上可能でも、独立した島行き・空港・夜行への接続保証は作れない。
- **延ばす場合**　12～3月、島が主目的、または午後便欠航時も再挑戦したいなら湖畔を3泊にし、D5を予備、D6移動、D7終点予備、D8出発＝8日7泊。ウロス＋タキーレも入れるなら、別にプーノを1泊延長しS09を1日確保。両方なら3＋3＋2＝9日8泊。島泊は別計画。船の帰着保証がないまま島からその日の国境便に乗り継がない。
- **日中優先**　T01後半とT02後半の夜着を望まなければ、出発前に昼間の直通車と乗場を確約できるまで保留。既存記事の13:30発・17:30着の紹介は販売仲介ページ由来で、現行運行会社の該当便を確定できなかった。湖を外せるPE発はT07、BO発は朝の配車と両国の許可を確認したT13を検討。T12の15:30ラパス発からDesaguadero通過を推定しない。

## 現地の手順と分岐

1. **起点にいる間**　旅券原本、該当する事前査証、前国の合法入国記録、氏名入りバス券、日付入り出国予定、宿住所・予約、資力、医療保険、黄熱書類、SIGEMIGとForm 250の各控えを別々にオフライン保存。国境補助は入国許可を代行しない。現地時刻での発車・迎え・合流位置、車両変更、荷物番号票を確認。薬・貴重品・書類は手元へ。食品は越境前に整理し、該当品を係員に提示する。
2. **PE→BO**　前のPE入国が空路なら電子TAMの許可期間、陸路なら印を確認。Kasaniではペルー側で出国印・必要なPE税関申告、徒歩で指定通路を経てBO入国審査、許可日数・印を確認。続いてBOのForm 250・現金・携帯品検査と該当するSENASAGの指示、荷物と再集合を確認。窓口待ちが長ければ係員に伝え、手続き途中で乗車しない。
3. **BO→PE**　BOでの宿泊登録・滞在期限、BO税関の出国用Form 250と現金・携帯品検査、BO出国審査・出国印、PE入国審査・日付と認可日数・陸路印、SUNAT申告とSENASA対象品を点検。スタンプ漏れは窓口で解消。PE側の荷物検査レーンの位置は当日掲示を優先。PEの入国印がなければV14、BO側はV13に戻る。Kasaniの徒歩動線をCEBAF構内に当てはめない。
4. **湖と道路のどこが止まったか**　島行きだけ欠航なら対岸便は別途照会し、島を中止。ティキーナ停止ならKasaniが開いてもコパカバーナとラパスの直通行程は崩れる。国境の両側・ティキーナ・都市側の道路・乗務員・燃料のいずれか不明なら宿を延ばす。湖畔に着いてからDesaguaderoへ即移れる保証はない。コパカバーナとプーノ間の定期直行船・架橋代替も根拠なし。
5. **Desaguaderoを選べる場合**　起点におり、コパカバーナ滞在を諦められ、両国の該当旅客窓口、許可済み国際便、全行程の道路、到着地の迎えを確認した時。T07またはT13はT01・02の別売り代替で、自動振替ではない。PE／BOのどちらも起点1泊→D2移動→終点2泊（D3予備）→D4発、計4日3泊。広域スト・入管の業務停止・封鎖が共通するなら待機。歩いて封鎖を越えたり非公式タクシーに乗り換えたりしない。
6. **自家用・貸切・飛行機**　自家用はA01・02で人の入管と車の一時出入国を分ける。貸切は運送許可、現地引継ぎの有無、本人と荷物の受渡点、保険、通関待機料を提示できる商品に限定。レンタカーの越境・片道乗捨て許可は未確認。空路はPE発ならJULへ車、JUL→LIM、リマ泊、LIM→LPBという市内間の組替え例（A03・04）。BO発はLPB→LIMの対象日を航空会社で確定してからLIM→JULを別日候補にする。LPBアクセスやJUL道路が塞がれば空路も退避策にならない。空路は湖畔滞在を置き換え、陸路の押印要件を転記しない。

## 購入順と費用を裏付ける範囲

1. V01～17、Y01～05、H01～03を先に判定。入国・黄熱・順応・既往の安全条件と、S01のストによる影響に対応できる変更日数がなければ経路を縮める。航空券を先に固定しない。
2. 両側の国境業務、選んだ方向の2区間の指定日、ティキーナ、宿の実際の送迎範囲を照合。Bolivia Hopの予約変更が12時間前までの掲載でも、席が取れないときを想定する。到着後の予備日を確保して次の長距離便と各宿を変更可能な条件で仮押さえする順序案。査証申請に予約が必要な人はその要件を先に満たす。
3. 通し券か区間券を一つ選び、泊まる場合は再乗車日を明示。遅着受付・配車と荷物預かり、国境で持つ荷物、実運行会社の欠便・振替・払戻条件を確認。SIGEMIGに全宿を入力し、Form 250は対象の出入国ごとに準備。出発前日・当日朝と国境へ向かう前にS01～05を再照合。滞在を変えたら登録と次の予約も更新。
4. 島は最後。桟橋で天候・許可・上陸先・帰路・船会社・集落別支払いを確認し、復路を確保できなければ乗らない。島の帰りが延びたらバス・宿・登録の変更が最優先。

|大人2名1室での計算例|対象と算式|未確定の費目|
|---|---|---|
|T01またはT02|1人1パスならPE発2×USD 49＝USD 98～、BO発2×USD 30＝USD 60～。別日再乗車する同一片道の表示例。両者を足さない|1名単価・税・割引の最終確認、旅客渡船、規定外送迎。T01の諸費用込み表示とT10の現地払いが並存|
|別商品|T06はプーノ発コパカバーナまで2×USD 15＝USD 30～、T07は湖畔を省く全区間2×USD 40＝USD 80～。T13は1～4名枠USD 270で2倍にしない|T06の後続区間、T13の対象外送迎、乗場料と荷物料。S/はPEN、Bs.はBOB。為替換算・異通貨合算なし|
|L02とL03|1室1泊の仮定でBOB 470×2泊＋BOB 470×2泊＝BOB 1,880。BO側4泊1室分だけの仮計算|PE側2泊・税・朝食・延泊・当日の室種と空き、価格の日付、取消料|
|総額|**未確定**。全行程合計は出せない|上記残額、食事・飲料、現地交通、船と入域料、通信、医療・保険・査証等、代替便と予約変更。未確認費用を無料扱いしない|

## 照合・検収記録

- **版と共有関係**　最終照会もmainは同じSHA。既存entry・transport・puno-and-lake-titicacaのKasani／Desaguadero区別、T06・07の通貨と方向、BO記事のT01を再照合。乗場・島時刻・査証・黄熱に不一致あり（T03～04・08、V03・05～06・16、Y01～04）。T06・07は販売者表示とし、T11・12の運行会社表から経由地を補完しない。両国10-daysとtrip-costは別行程で、BO 10-days のHotel La Cúpulaの相場は一次資料を満たさず転用せず。PE追加記事でのプーノ宿名検索も実施。既存ペルー3台帳と同波2件の途中版を照合し、他国境の査証・検疫条件は流用していない。
- **別担当による抽出点検**　2026-12-12、独立担当がT01～07の時刻・方向・通貨とD3・D5移動の2＋2＋2泊、D4任意・D6予備を確認。BO税関の施設区分、TransZelaの経由国境未指定、Gloria住所、加旅券のPE出国日起算・BO30日境界、黄熱と船・道路安全を照合し、本担当も該当ページを再読して反映。英語記事の正式受入・全件第三者検証は対象外。
- **調査環境**　リポジトリのreadpageによる直接接続はCloud側の接続制限で取得できず、Webで一次ページ本文・PDFを直接開いた箇所のみを採用した。検索結果の抜粋だけの事実は不使用。台帳で資料日付の個別記載がないものは無日付扱い。各表示は確認日時点のもので、別の年の運行保証はない。
- **再確認の優先順**　①S01の運行・封鎖と道路再開、S02の期間更新 ②両国入管のKasani受理時間・CEBAF利用区分・当日の時計 ③T08のピンとT10別払い、島の復路と集落開放 ④旅券別の累計・黄熱・医療保険、V10表 ⑤宿の1室1泊価格と最終受付、車両・航空・送迎の許可と通し条件。カサニの現行入管時刻、毎日の運行、旅行総額は公表済みの確定値として使えない。

