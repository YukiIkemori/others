# ブエノスアイレスの宿選び｜調査メモ

英語版着手前の編集資料。2026-12-12 UTC。記事・翻訳・予約操作・外部連絡・公開なし。宿がサイトで部屋を案内していること、行政登録、指定日の空室と料金をそれぞれ分けて記録する。

## 制作上の照合

- [LatamVela main](https://github.com/YukiIkemori/latamvela/tree/64ebef8633b4342c9ff1a9419fabfdbc6c79f70f) を GitHub と環境の `git ls-remote origin refs/heads/main` で照合。環境の作業ツリーは旧版 5230b58。指定4文書と英語4ガイドのファイルごとの Git blob は main とすべて一致。参照終了時もmainは同一。Git は変更していない。
- AGENTS.md、CLAUDE.md、docs/english-edition-rules.md §§1–5, 7a, 9, 14、docs/expansion-2026-12.md、docs/editions/argentina.md、site/stay-picks.json、引継書 latamvela-remaining-handover.md §2-2 を照合。比較対象は [AsiaVelaの調査一覧](https://github.com/YukiIkemori/mononippon/blob/main/asiavela/docs/research/next-2026-11/README.md) と [共通事実の収集手順](https://github.com/YukiIkemori/mononippon/blob/main/asiavela/docs/runbooks/sea-rail-briefs/research.md)。
- 将来の宿ガイドの目安は1,900〜2,600語、6〜8節、FAQ 5〜6。各地区は個室で budget / mid / upper の3軒、正式名・番地・選定理由・日付のある価格か根拠付き概算が必要。Stay22 専用。本文の名称と宿データを一致させる。追加地区は国別未掲載なので候補止まり。掲載前に国別との整合を決める。
- 既存記事の数値は照合対象に限定。以下の「確定」は原典が明記した範囲、「暫定」は編集判断・時限資料・照合待ち、「未確認」は証拠不足、「閲覧不可」は本文・見積もりに到達できなかったもの。日付なしは発表・有効期間ともに表示を確認できない場合。変動情報は執筆時に読み直し、出典の checkedOn と節の asOf を分ける。


## 調査の結論と既存ガイドの役割

**サン・テルモとパレルモの2択を先に示し、目的が違う3地区を追加する設計。** 既存6軒のうちCircusを含むサン・テルモ2軒は設備を含めて要再照合。地下鉄の利用に慣れていても大きい荷物での階段・石畳が難しい場合は、到着日に駅まで歩くことを前提に宿を選ばない。日付別見積もりとOSM代表点の再確認が必要なため、原稿化・掲載の承認には使わない。

|既存英語ガイド（mainの登録あり）|この調査で照合したこと・役割|
|---|---|
|[Buenos Aires](https://latamvela.com/en/argentina/buenos-aires/)|旧市街重視ならSan Telmo、庭園・遅い夕食ならPalermo、3泊を基本に4泊目の選択。現在の宿枠とsite/stay-picks.jsonはこの2地区。観光日の組み立て先。|
|[Where to stay in Argentina](https://latamvela.com/en/argentina/where-to-stay-argentina/)|当市は2地区・6軒のみ。旧表記Cristoforo Colombo／Hotel Clasicoと現地販売名・アクセントの差を後述。全国の料金レンジは市の相場として流用しない。|
|[Transport in Argentina](https://latamvela.com/en/argentina/transport-argentina/)|空港バス3方向の表示額は再照合一致。国の未登録SUBE額の引用には要注意（M09–11）。長距離バス乗場を空港バスのターミナルと混同しない。|
|[Argentina trip cost](https://latamvela.com/en/argentina/argentina-trip-cost/)|2名でSan Telmo 4泊、Mendoza 4泊、帰路にSan Telmo 1泊。前半の宿泊見積もりを復路へ流用したモデル。3軒の候補はS1〜3で一致。|
|[10日間](https://latamvela.com/en/argentina/argentina-10-days/)・[7日間](https://latamvela.com/en/argentina/argentina-7-days/)・[お金](https://latamvela.com/en/argentina/money-argentina/)・[安全](https://latamvela.com/en/argentina/health-and-safety-argentina/)|本数の調整、通貨・決済、治安情報は各ガイドへ。現行registryで公開確認したものに限定。|

検索語の**仮説**（検索量・順位・実測クエリなし）は `where to stay in Buenos Aires first time`、`San Telmo vs Palermo late arrival`、`Recoleta or Retiro with luggage`、`Buenos Aires hotels between AEP and EZE`、`Argentina hotel VAT foreign card Buenos Aires city tax`。

## 5地区の使い分け

以下は原典を組み合わせた編集判断。歩行は宿の玄関ごとに異なり、目安の分数は宿・運行者が明示した区間に限る。空港のPellegriniはPellegrini 971のバスターミナル。地下鉄B線Carlos Pellegrini駅ともRetiro長距離バスターミナルとも別の場所として扱う。

|地区・選ぶ人|空港から宿への候補|駅・観光地との移動|避けたい条件・部屋の選び方|
|---|---|---|---|
|S San Telmo｜骨董市・市場と歴史地区を歩く人|EZEもAEPもA01–04の後は車で番地まで。特にS3は両空港送迎なし。日曜に広場際なら車両進入点を確認。|地下鉄C線でRetiro・Diagonal Norteから南下。Chacabuco 752側はIndependencia、1000番台はSan Juanが徒歩の起点候補。駅から東に向かい、広場からDefensaを北上して市場へ。M12・D01–02・S3c・B02。|石畳で重い車輪付き荷物、日曜10〜17時の人出と音を避けたい場合は広場正面を外す。D08の注意。|
|P Palermo｜夕食、店巡り、公園を分けて楽しむ人|AEPはP2aの直行車またはP3の手配車が候補。EZEは直行か市内バス終点から車。P3発はAEP 15〜20分、EZE 50分の宿目安で、逆向きや渋滞日の保証なし。|中心部9 de JulioからD線。公園・La Rural側と、飲食店を目的にするHollywood・Soho側を一つの駅前と見なさない。P3はPlaza Italia案内、Plaza Serranoへ徒歩経路1,600m。M13・P3d–e。|夜の音が苦手ならCortázar広場のバー正面や通り側の客室を外す。公園と飲食街の往復を短い徒歩と決めない。早朝便にはP3の持ち出し朝食。D03。|
|R Recoleta｜墓地・美術館、就寝時の音を重視|両空港から重い荷物なら宿の番地へ車。AEP直行とPellegrini経由を比較。R1bの空港時間は起点や交通条件が弱く見積もりに足さない。|D線PueyrredónからH線Santa Feへ乗換。Las Herasから墓地方面、Facultad de Derechoから美術館側。R1は2駅に徒歩圏、R2は墓地400mの宿案内。D04・M14。|大通りの横断や乗換を減らしたいなら訪問先側に寄せる。遮音重視はR2の中央客室。R3は番地相違。地区一律の静けさ・無段差を保証しない。|
|C San Nicolás（Obelisco・Corrientes）｜観劇、地下鉄乗換を減らす短期滞在|EZE・AEPとも空港バス後、C3は同じCarlos Pellegrini通りを551へ。C1・2はCorrientesの各番地へ。C3には宿の送迎あり。|RetiroからC線Diagonal Norte。B線Uruguay・Carlos Pellegrini、D線9 de Julio・Tribunalesを目的別に使う。C1からTeatro Colón徒歩約10分。M12–13・D05・C1b。|終演後の帰りでB線延長をD・C線にも適用しない。大通り向きの部屋は音に敏感なら内側を希望。手荷物のある夜は徒歩分数を頼りにしない。|
|N Retiro（Plaza San Martín側）｜日中の鉄道・空港バス接続を重視|EZE・AEPともA01–04。N1はPellegrini 1185。N2はSanta Fe側へ、N3はAlem側へ車で指定。N3のホテルシャトルなし。|日中はC線General San Martínから広場・N2側、Retiro駅はC/E線・鉄道・Torre Monumental側。広場には斜面がある。N2a・N3a・D06–07。|夜に駅から歩く予定なら選ばない。大荷物は広場を抜けず玄関まで車。面した通り・停車口、室内の音と段差は個別確認。D08・D10。|

**季節と徒歩の判断（D09）**　夏の昼〜午後早くに荷物を引く場面は、先に預けてから見学する設計。冬は夕食後の冷え、秋春は雨を考慮し、石畳と広場の斜面を通る距離を減らす。これらは選定上の助言。室内騒音の実測、歩道の段差・傾斜率、車いすの連続経路、宿別の玄関段数は未確認。

## 宿15軒の照合表

国別と差のある新規候補には現段階で予約リンクをつけない。各行は候補であり、営業保証・実売順位を示さない。S・Pは国別の全6軒を同じ枠で維持。R・C・Nの9軒は追加検討用で、価格帯は市登録上の分類・部屋・付帯設備から置いた比較用の仮説。特にRとNの中位枠は実売での並べ直しが必要。番地はいずれも Buenos Aires, Argentina。市の[2026年11月版ENTUR登録簿](https://turismo.buenosaires.gob.ar/sites/turismo/files/Alojamientos-Registrados-ENTUR.pdf?noviembre-2026=)でS1以外の14件に対応する記載を照合。単なる REG DE PREST を星の数へ置き換えない。

|候補と仮枠|実名・住所|想定読者と注意|照合ID|
|---|---|---|---|
|S1 低|Circus Hostel & Hotel · Chacabuco 1020（旧稿の照会先）|相部屋を除外。個室料金と営業が取れるまで保留|S1a–b|
|S2 中|Hotel Patios de San Telmo · Chacabuco 752|旧市街の散策重視。階段回避・プール必須なら保留|S2a–b|
|S3 上|Anselmo Buenos Aires, Curio Collection by Hilton · Anselmo Aieta 1069|日曜の骨董市を玄関前から回りたい人。無料送迎は期待しない|S3a–c|
|P1 低|Hotel Cristoforo Colombo · Fray Justo Santa María de Oro 2747|朝食付き2名室、緑地側を検討。登録名に差|P1a–b|
|P2 中|Hotel Clásico · Costa Rica 5480|別ベッド希望ならDeluxe。市街側の音を気にする場合は部屋の向きに注意|P2a–b|
|P3 上|Palo Santo Hotel · Bonpland 2275|早朝便、国内旅行を挟む分泊、預け荷物がある人|P3a–e|
|R1 低|Ayacucho Palace Hotel · Ayacucho 1408|ソファ付きダブル。朝遅い退出を希望する人には不向き|R1a–b|
|R2 中|Arc Recoleta Boutique Hotel & Spa · Peña 2155|通りの音を避けたい人は中央のSuperiorを照会|R2a–c|
|R3 上|Loi Suites Recoleta Hotel · Vicente López 1955（市は1947）|朝食と館内設備を一緒に使う2名。降車口を要照合|R3a–b|
|C1 低|ibis Buenos Aires Obelisco · Av. Corrientes 1344|劇場目的。浴室扉の幅を条件にする人は該当室の確約を要す|C1a–b|
|C2 中|Novotel Buenos Aires · Av. Corrientes 1334|同じ通りでプールも比較する人。夏も稼働日は別確認|C2a|
|C3 上|Marriott Buenos Aires Downtown · Carlos Pellegrini 551|両空港の移動を宿側で調整したい人。予約要件に差|C3a–b|
|N1 低|Embajador · Carlos Pellegrini 1185|空港バスと同じ通り沿いを優先する人。室種が未確認|N1a–b|
|N2 中|Palacio Paz Hotel · Av. Santa Fe 760|広場の眺めならBalcony。Studioの眺望は保証しない|N2a|
|N3 上|Park Tower, a Luxury Collection Hotel, Buenos Aires · Av. Leandro N. Alem 1193|日中に鉄道を使う人。夜間徒歩と無料の宿送迎を前提にしない|N3a–b|


## 料金の取り方と現時点の限界

比較条件案は既存のCircus照会に合わせ、現地2027-01-30（土）入室〜02-03（水）退出の4泊、国外居住の大人2人・子供なし・個室1室、ダブルかツイン、一般料金・会員割引なし。通貨はサイト表示通貨のまま。返金可否と取消期限、前払い、朝食、IVA・DUUの含否、1室泊と4泊総額を別欄にする。分泊の戻りは別見積もり。以下はこの比較条件が成立したかの記録であり、全宿で日付を送信できたという意味ではない。

**同一条件で金額を取得できた公式見積もりは15軒中なし。** 全15軒とも空室、表示通貨と実額、個別の税込総額、返金・前払い条件は未確認。朝食の一般条件のみ下記。受付画面の初期値、販促割引、無応答を販売額にしない。満室を示す明示結果も得ていない。

|ID・対象|希望の室種と一般の朝食表示|照会できた範囲・結果（2026-12-12 UTC）|区分|
|---|---|---|---|
|Q01 S1|個室ダブル、食事条件再確認|[従来のWuBook日付指定URL](https://wubook.net/wbkd/wbk/?lcode=1726599458&dfrom=30/01/2027&nights=4&lang=en) は結果に到達せず。人数はURLからも確定不能|閲覧不可|
|Q02 S2|2名個室、朝食不明|S2bの宿公式客室ページで待機表示|閲覧不可|
|Q03 S3|2名個室、通常朝食有料|[Hilton客室](https://www.hilton.com/en/hotels/buebaqq-anselmo-buenos-aires/rooms/)は選択枠のみ。S3bとQ16を区別|未確認|
|Q04 P1|Habitación Doble、P1aに朝食記載|[宿からの見積もり先](https://store.disponibl.es/cristoforocolombo)を開けず|閲覧不可|
|Q05 P2|Doble または Doble o Twin Deluxe、朝食不明|P2bは客室説明とReservarの表示まで|未確認|
|Q06 P3|Premium、P3aは朝食込み|[直販](https://reservas.palosantohotel.com/en)を開けず|閲覧不可|
|Q07 R1|Habitación Doble、朝食不明|R1aの予約導線で同じページに戻る。現地払いの通貨と見積通貨は別|未確認|
|Q08 R2|Superior、通常の朝食不明|[予約導線](https://motor.winpax.com.ar/search.php?currency_code=USD&date_from_discover=&date_to=&hotel_id=297&lang=es)の結果を開けず。URLのUSDは実額の証拠にならない|閲覧不可|
|Q09 R3|Studio Junior、R3aにビュッフェ朝食|[直販](https://loisuites.com.ar/booking-recoleta.html?room_id=27)は枠のみ|未確認|
|Q10 C1|Standard、通常の朝食不明|C1aの画面は初期値が1名で2名料金を取得できず|未確認|
|Q11 C2|2名個室、通常の朝食不明|C2aの概要まで。日付別料金なし|未確認|
|Q12 C3|2名個室、朝食不明|C3bの室種選択まで。送迎・駐車料金は除外|未確認|
|Q13 N1|2名個室、朝食不明|[宿の個別ページ](https://525hotel.com/embajador.html)を開けず、N1bはグループ一覧|閲覧不可|
|Q14 N2|StudioとBalconyを別々に、朝食不明|[Cloudbeds](https://us2.cloudbeds.com/reservation/sgz87E)はPalacio Paz Boutique Hotelの施設情報まで|未確認|
|Q15 N3|2名個室、朝食不明|[Marriott客室](https://www.marriott.com/en-us/hotels/buepl-park-tower-a-luxury-collection-hotel-buenos-aires/rooms/)の選択枠まで|未確認|

### 比較に混ぜない参考記録

- Q16（暫定）[AnselmoのHilton販促規約](https://www.hilton.com/en/hotels/buebaqq-anselmo-buenos-aires/offers/the-hilton-sale-cala-2000001740/) の “up to 25% off BAR” は非会員について2026-11-18〜12-22予約、参加施設・空き次第の上限。対象滞在完了期間は2026-11-14〜2027-10-31。会員は最大30%。宿により3〜7日前までの予約と最低1〜3泊の条件あり。取消条件 “14-day cancellation from the time of booking” は予約起算で、期間外は初泊100%との記載。朝食は参加状況次第。照会日にこの宿で販売中の個別プランとは断定しない。
- Q17（暫定、市場比較には不採用）[Club of Rome会議案内](https://clubofrome.vfairs.com/es/) のPatiosは “Tarifa promedio: USD 80–120/noche”。対象日・人数・部屋・税・朝食・返金・算定期間を欠く会議側紹介。宿の提示額ではない。
- Q18／Q19（暫定、一般価格に不採用）[ANADEP掲載の団体向け資料](https://www.anadep.org.br/wtksite/cms/conteudo/51374/Opciones_de_hospedaje.pdf#page=1) はibis “Habitación doble/single USD 45 + impuestos”、Novotel “Habitación doble/single USD 90 + impuestos”。ビュッフェ朝食・Wi-Fi込み、特定団体を通じる法人扱い。対象日・人数別単価・取消条件・現在の有効性は不明。ホテル側の一般価格には使わない。資料発表日は不詳。
- Q20（暫定、展示会向けのため不採用）[Expo AICACYPの公式案内](https://expoairelibre.com.ar/visitantes.php) はEmbajadorのイベント来場者に “u$s 110.- más Iva en Habitación Single/Doble”。USD 110にIVAが別。対象泊・料金単位・返金・朝食・DUUは確定できず。Q16〜20の確認日は全て2026-12-12、資料発表日は不詳。


## 税・請求の原典台帳

| ID | 区分 | 裏付けと条件 | 公式原典と短い原文 | 発表・適用 | 確認日 UTC |
|---|---|---|---|---|---|
| T01 | 確定 | 対象は国外に常居所があり、観光客として移民法上の滞在期限を超えない人。旅券の国籍だけで決めない。 | [本文](https://www.argentina.gob.ar/normativa/nacional/resoluci%C3%B3n-566-2016-270043/texto) “residencia habitual en el país” | 2016-12-30官報掲載、2017-01-02施行（第1・21条） | 2026-12-12 |
| T02 | 確定 | 国内のIVA登録事業者の室料と料金内朝食。直接契約または認可旅行会社経由。別売の飲食・送迎等は別計上し対象外。 | [本文](https://www.argentina.gob.ar/normativa/nacional/resoluci%C3%B3n-566-2016-270043/texto) “desayuno, cuando éste se encuentre incluido” | 同第2条 | 2026-12-12 |
| T03 | 確定 | 国外発行の国際クレジット・デビットカード、または海外金融機関からの外貨送金。受益者特定が必要。現金を対象に含めない。 | [本文](https://www.argentina.gob.ar/normativa/nacional/resoluci%C3%B3n-566-2016-270043/texto) “emitida en el exterior” | 同第2・5条 | 2026-12-12 |
| T04 | 確定 | 全員を特定し国外居住を確認。利用時は外国旅券、代替の外国身分証の場合は該当する入国管理証明も提示。 | [本文](https://www.argentina.gob.ar/normativa/nacional/resoluci%C3%B3n-566-2016-270043/texto) “pasaporte extranjero” | 同第5条 | 2026-12-12 |
| T05 | 確定 | 宿の請求書の一泊の料金が基準。超過分、取消料、不泊料を含めない。 | [本文](https://www.argentina.gob.ar/normativa/nacional/resoluci%C3%B3n-566-2016-270043/texto) “cancelación o la no utilización” | 同第3条 | 2026-12-12 |
| T06 | 確定 | 対象取引のT種証憑。宿側の登録状況と対象プランでの処理を確認。 | [本文](https://www.arca.gob.ar/viajeros/ayuda/reintegro-por-alojamiento.asp) “comprobantes clase “T”” | Webサービス方式の義務化 2017-09-01 | 2026-12-12 |
| T07 | 確定 | 市のDerecho de Uso Urbanoは別。国外居住の観光客が12歳から、1人1泊あたり。 | [市法PDF](https://static.buenosaires.gob.ar/sites/default/files/2026-03/Ley%206928-AGC.pdf#page=40) “a partir de los doce (12) años” | 市法6928 別表第48条、2026年度 | 2026-12-12 |
| T08 | 確定 | ホテル3・4・5つ星、ブティック、アパートホテル、短期賃貸、クルーズは各1.5単位。1単位はUSD 1相当。リスト外の宿や登録区分不明の宿は保留。 | [市法PDF](https://static.buenosaires.gob.ar/sites/default/files/2026-03/Ley%206928-AGC.pdf#page=40) “Hoteles Boutique … 1 y ½ … un (1) dólar estadounidense” | 同条、2027年度は未確認 | 2026-12-12 |
| T09 | 確定 | 滞在終了日の直前の営業日終値、Banco Nación公式売値で換算。 | [市法PDF](https://static.buenosaires.gob.ar/sites/default/files/2026-03/Ley%206928-AGC.pdf#page=40) “tipo de cambio oficial vendedor” | 同条 | 2026-12-12 |
| T10 | 確定 | IVA標準税率は21%。税抜額に掛かる率。税込表示額の21%を引く計算はしない。 | [本文](https://www.argentina.gob.ar/normativa/nacional/decreto-280-1997-42701/actualizacion) “veintiuno por ciento (21%)” | Decreto 280/1997、更新法文第28条 | 2026-12-12 |
| T11 | 確定 | 市法6928は2025-11-27議決、12-17公布、12-19官報第7269号掲載。別表金額の適用開始を確認。 | [官報PDF](https://documentosboletinoficial.buenosaires.gob.ar/publico/ck_PL-LEY-LCABA-LCBA-6928-25-7269.pdf#page=1) “a partir del 1º de enero de 2026” | 2026-01-01施行 | 2026-12-12 |
| T12 | 確定 | 市議会の2027年料金法案3081-J-2026は7021として議決。12月9日記録は通知待ち。公布後の別表・発効日・DUU金額の裏付けにはならない。 | [本文](https://parlamentaria.legislatura.gob.ar/pages/expediente.aspx?id=142693) “LEY ARANCELARIA PARA EL AÑO 2027 … 7021 … DEFINITIVA … 3/12/2026” | 議決2026-12-03、記録2026-12-09 | 2026-12-12 |
| T13 | 確定 | ARCA現行法令欄も共同決議3971/566の有効を表示。 | [本文](https://biblioteca.afip.gob.ar/search/query/norma.aspx?p=t%3ARAG%7Cn%3A3971%7Co%3A3%7Ca%3A2016%7Cf%3A28%2F12%2F2016) “Estado de la Norma: Vigente” | 2016年共同決議、改正履歴あり | 2026-12-12 |


**会計時に区別すること。** 条件に合う宿・決済で宿泊明細の対象分とT種証憑を照合し、別料金の朝食や送迎、DUUをまとめて21%引きにしない。すでに税抜表示ならさらに引かない。税抜の対象額をXとすればIVAは0.21X、対象分だけの税込額がYなら税抜換算はY÷1.21。市の2026年ルールで対象宿に大人2人が4泊した場合は2×4×1.5＝12単位（USD 12相当、換算はT09）。2027年1月の見積もりに足す値は未確定。市登録がREG DE PRESTとだけある宿で、DUU対象外と判断しない。

## 空港と市内移動の原典台帳

| ID | 区分 | 裏付けと条件 | 公式原典と短い原文 | 発表・適用 | 確認日 UTC |
|---|---|---|---|---|---|
| A01 | 確定 | AEP → Terminal Pellegrini。片道1人、所要表示30分、定価ARS 9,000／ウェブ販促7,500。 | [本文](https://tiendaleon.com/) “30min … $9000 … $7500/Persona” | 日付なし | 2026-12-12 |
| A02 | 確定 | EZE → 同ターミナル。片道1人、所要表示1時間、定価ARS 20,000／ウェブ販促16,500。 | [本文](https://tiendaleon.com/) “1h … $20000 … $16500/Persona” | 日付なし | 2026-12-12 |
| A03 | 確定 | EZE → AEP。片道1人、所要表示1時間20分、定価ARS 22,000／ウェブ販促17,000。 | [本文](https://tiendaleon.com/) “1h 20min … $22000 … $17000/Persona” | 日付なし | 2026-12-12 |
| A04 | 確定 | 市内の乗降点はPellegrini 971。ホテル前までの料金ではない。 | [本文](https://tiendaleon.com/preguntas-frecuentes/) “Terminal Pellegrini 971” | 日付なし | 2026-12-12 |
| A05 | 確定 | 1人につき23kgのスーツケース1個と機内持込または手荷物1個。それ以外は事前相談。 | [本文](https://tiendaleon.com/preguntas-frecuentes/) “1 valija de 23 kgs y un carry-on o bolso de mano por persona.” | 日付なし | 2026-12-12 |
| A06 | 確定 | バスは3歳から有料。 | [本文](https://tiendaleon.com/preguntas-frecuentes/) “A partir de los 3 años.” | 日付なし | 2026-12-12 |
| A07 | 確定 | Pellegrini発の逆方向も両空港それぞれA01・A02と同じ表示。AEP→EZEもA03と同条件。 | [本文](https://tiendaleon.com/) “Terminal Pellegrini » Aeroparque … Terminal Pellegrini » Aeropuerto Ezeiza” | 日付なし | 2026-12-12 |
| A08 | 確定 | Tienda Leónサイト表示はARS。時刻変更の可能性があり、選択便出発15分前に集合。所要は推定。 | [規約PDF](https://tiendaleon.com/wp-content/uploads/2025/09/tyc.pdf) “pesos argentinos … 15 minutos antes … estimado” | 規約§5.1–2、5.5.2。版日なし | 2026-12-12 |
| A09 | 確定 | 3歳未満は成人同伴、無料かつ座席・荷物枠なし。 | [規約PDF](https://tiendaleon.com/wp-content/uploads/2025/09/tyc.pdf) “no tendrá derecho a asiento ni equipaje” | 規約§5.4、版日なし | 2026-12-12 |
| A10 | 確定 | 同社は貸切車remísを24時間対応と案内。バスの深夜便を意味しない。 | [本文](https://tiendaleon.com/) “remis privado disponible las 24 horas” | 日付なし | 2026-12-12 |
| A11 | 未確認 | EZE→Pellegriniの路線別ページは時刻表の本文なし。始発・最終・間隔と日付別販促適用は不明。 | [本文](https://tiendaleon.com/buses/aeropuerto-ezeiza-terminal-pellegrini/) “Aeropuerto Ezeiza » Terminal Pellegrini” | 日付なし | 2026-12-12 |
| A12 | 未確認 | AEPの営業所ページに時刻表本文なし。ターミナル内の正確な乗り場、始発・最終・間隔は未確認。 | [本文](https://tiendaleon.com/sucursales/terminal-aeroparque/) “Terminal Aeroparque” | 日付なし | 2026-12-12 |
| A13 | 確定 | 観光局ではEZEは長距離国際線中心で一部国内線等も、AEPは市内Palermoで主に国内・近隣国便。発着空港は便ごとに照合。 | [本文](https://turismo.buenosaires.gob.ar/es/node/66895) “Most long-haul international flights … Palermo neighbourhood … mainly domestic flights” | 日付なし | 2026-12-12 |
| A14 | 確定 | 国の案内はEZEから中心部22km、タクシー・remís等。AEPはAv. Rafael Obligado。 | [本文](https://www.argentina.gob.ar/node/215590) “Av. Rafael Obligado … a 22 km … taxis, remises” | 日付なし | 2026-12-12 |
| A15 | 暫定 | 市の観光案内はEZEから中心部32km、旧ターミナル名も掲載。国との起点差不明。現行便はA01–04を優先。 | [本文](https://turismo.buenosaires.gob.ar/es/node/66895) “32km … Puerto Madero” | 日付なし | 2026-12-12 |
| A16 | 確定 | カナダ当局はEZEでタクシー利用時に到着エリアの公式乗場を指定。 | [本文](https://travel.gc.ca/destinations/argentina) “official taxi stand in the arrivals area” | 2026-12-08ページ更新 | 2026-12-12 |
| A17 | 暫定 | 国の8番系統資料の経路C・空港間準急便運賃区界にAEP、Antártida Argentina y Carlos Perette、Av. de Mayo y Chacabuco、EZE。乗降制限あり。全区間での乗車可否は不明。 | [国のPDF](https://www.argentina.gob.ar/sites/default/files/t001_a_049_1/T008.pdf#page=14) “RECORRIDO C … SERV. SEMIRRÁPIDO … Aeroparque … CON RESTRICCIÓN DE TRÁFICO … Aeropuerto Ezeiza” | PDF p.14、現行日程不詳 | 2026-12-12 |
| A18 | 閲覧不可 | AEPの公共交通欄は外枠のみ。8番系統の方向・停車場所・荷物運用を確定できず。 | [本文](https://www.aeropuertosargentina.com/es/AEP/servicios/como-llego/transporte-publico) “Transporte público” | 日付なし | 2026-12-12 |
| A19 | 閲覧不可 | EZEの交通案内も外枠のみ。深夜も乗れるという推定は不可。 | [本文](https://aeropuertosargentina.com/es/EZE/servicios/como-llego) “¿Cómo llego?” | 日付なし | 2026-12-12 |
| M01 | 確定 | 地下鉄は平日5:30、土曜6:00、日曜・祝日8:00始発。各駅の通過時刻は別。 | [本文](https://emova.com.ar/index.php/horarios-del-servicio/) “5:30 hs. … 6:00 hs. … 8:00 hs.” | 日付なし | 2026-12-12 |
| M02 | 確定 | C線Retiro発最終は平日23:33／土23:54／日祝22:34。D線Catedral発は同順で23:32／翌0:01／22:31。公式表に±5分の注記。 | [本文](https://emova.com.ar/index.php/horarios-del-servicio/) “23:33 … 23:54 … 22:34 … 23:32 … 00:01 … 22:31” | 日付なし | 2026-12-12 |
| M03 | 確定 | B線は国の祝日を除く金・土に1:30まで特別運転。Uruguay・Carlos Pellegriniは両表示で対象だがPueyrredónは片方のみ。全駅対象としない。 | [本文](https://emova.com.ar/index.php/horarios-del-servicio/) “1:30 am … Uruguay, Carlos Pellegrini … feriados nacionales” | 日付なし | 2026-12-12 |
| M04 | 確定 | Subteの持込は最大50×50×80cmで改札機を通る条件。23kgのバス枠とは別。 | [利用者ガイドPDF](https://emova.com.ar/wp-content/uploads/2026/04/Guia-del-usuario-2026-a.pdf) “50 x 50 x 80 cm … a través del molinete” | Emova 2026-a §9 | 2026-12-12 |
| M05 | 確定 | エレベーターは移動制約のある人専用。階段が難しければ先に行先と合う設備を調べる。 | [利用者ガイドPDF](https://emova.com.ar/wp-content/uploads/2026/04/Guia-del-usuario-2026-a.pdf) “uso exclusivo para personas con movilidad reducida” | Emova 2026-a §2 | 2026-12-12 |
| M06 | 確定 | Emovaが階段・昇降設備の稼働状況を案内。静的路線図だけで当日の利用可否は決まらない。 | [本文](https://emova.com.ar/index.php/accesibilidad/) “estado actual de las escaleras y ascensores” | 日付なし | 2026-12-12 |
| M07 | 確定 | 地下鉄ではSUBE、デビット・クレジット、NFC等。該当の改札表示を確認。 | [利用者ガイドPDF](https://emova.com.ar/wp-content/uploads/2026/04/Guia-del-usuario-2026-a.pdf) “tarjetas de crédito o débito” | Emova 2026-a §3 | 2026-12-12 |
| M08 | 確定 | 国のSUBE案内では海外発行のタッチ式Visa・Mastercardにも対応。バスのRED SUBE乗継割引とは分ける。 | [本文](https://www.argentina.gob.ar/sube/terminos-y-condiciones-sitio-oficial-sube/apertura-de-sube-nuevos-medios-de-pago) “Visa y Mastercard sin contacto emitidas en otros países” | 日付なし | 2026-12-12 |
| M09 | 確定 | 月1〜20回のSubte通常ARS 1,966、無記名SUBEはARS 2,541.10。Emovaの表示。割引集計は同一決済手段。 | [本文](https://emova.com.ar/index.php/cuadro-tarifario/) “mismo medio de pago … $1.966,00 … $2.541,10” | 日付なし | 2026-12-12 |
| M10 | 確定 | 市SBASE決議265/26別表IIは月1〜20回にM09の同額を掲載。ARS・IVA込み。官報掲載後第5営業日の後からと記載。 | [市官報別表](https://documentosboletinoficial.buenosaires.gob.ar/publico/PE-RESDIC-MJGGC-SBASE-265-26-ANX.pdf#page=1) “Luego del 5to. día hábil … 1 al 20 viajes … $ 1.966,00 … $ 2.541,10” | 2026年表、掲載日と暦日換算は未確定 | 2026-12-12 |
| M11 | 暫定 | 国の表は同じ月1〜20回の登録済ARS 1,966、未登録ARS 2,536.14。後者は市・事業者と矛盾。 | [本文](https://www.argentina.gob.ar/redsube/tarifas-de-transporte-publico-amba) “1 a 20 … $ 1.966,00 … $ 2.536,14” | 日付なし | 2026-12-12 |
| M12 | 確定 | Emova公式路線図を画像で確認。C線San Juan・Independencia・Diagonal Norte・General San Martín・Retiro、E線もIndependencia・Retiroに停車。 | [路線図PDF](https://emova.com.ar/wp-content/uploads/2025/03/mapa-turistico-con-puntos-de-interes-Digital.pdf#page=1) “Constitución … San Juan … Independencia … Retiro” | 2025-03配下、図面p.1。工事・運休別 | 2026-12-12 |
| M13 | 確定 | 中央乗換はC線Diagonal Norte／B線Carlos Pellegrini／D線9 de Julio。D線でPlaza Italia、Palermo、Ministro Carranza方面。 | [路線図PDF](https://emova.com.ar/wp-content/uploads/2025/03/mapa-turistico-con-puntos-de-interes-Digital.pdf#page=1) “Diagonal Norte … Carlos Pellegrini … 9 de Julio … Palermo” | 同図p.1 | 2026-12-12 |
| M14 | 確定 | D線PueyrredónでH線Santa Feへ。H線Las HerasまたはFacultad de Derechoで下車。 | [路線図PDF](https://emova.com.ar/wp-content/uploads/2025/03/mapa-turistico-con-puntos-de-interes-Digital.pdf#page=1) “Pueyrredón … Santa Fe … Las Heras … Facultad de Derecho” | 同図p.1 | 2026-12-12 |


**乗換の組み方。** A01〜03は乗車区間だけ。2名でEZE発なら販促表示で2×16,500＝ARS 33,000、AEP発なら2×7,500＝ARS 15,000。最終区間の車代と待ち時間は別。AEP・EZEを乗り継ぐときは、到着手続、荷物受取、乗場への移動、出発待ち、集合、道路の遅れ、次便の締切を切り分ける。空港間80分を接続可能時間に置き換えない。日付別の最終便や早朝便が取れなければ、専用車と深夜到着受付の組み合わせを優先。公共バスは[市観光局](https://turismo.buenosaires.gob.ar/es/node/66895)にも “little space for luggage” と記載（A20、確定、日付なし、2026-12-12確認）。8番の運賃表は時刻表として使わない。

**地下鉄での判断。** 帰りが遅い日にはM02の終点発を途中駅の最終と見なさない。B線のDorrego駅はサン・テルモのPlaza Dorregoではない。M04は荷物の寸法、A05は荷物の重量と個数。両方に適合するかを見る。

## 宿の原典台帳

| ID | 区分 | 裏付けと条件 | 公式原典と短い原文 | 発表・適用 | 確認日 UTC |
|---|---|---|---|---|---|
| S1a | 閲覧不可 | Circus Hostel & Hotel。公式トップ・[Buenos Airesの施設ページ](https://hostelcircus.com/buenos-aires/)は待機画面。住所、営業、個室、プールを今回再確認できず。 | [本文](https://hostelcircus.com/) “One moment, please...” | 日付なし | 2026-12-12 |
| S1b | 未確認 | 市の2026年11月登録一覧で Circus と Chacabuco 1020 の一致を抽出できず。別登録名、抽出漏れもあり得る。閉業判断には使えない。 | [市登録簿](https://turismo.buenosaires.gob.ar/sites/turismo/files/Alojamientos-Registrados-ENTUR.pdf?noviembre-2026=) “Alojamientos turísticos registrados” | 2026-11 | 2026-12-12 |
| S2a | 確定 | Patios de San Telmo、San Telmo。REG DE PREST。星数や現在のプール条件までは示さない。 | [市登録簿](https://turismo.buenosaires.gob.ar/sites/turismo/files/Alojamientos-Registrados-ENTUR.pdf?noviembre-2026=) “Patios de San Telmo … Chacabuco 752” | 2026-11 | 2026-12-12 |
| S2b | 閲覧不可 | 宿の[所在地ページ](https://patiosdesantelmo.com.ar/ubicacion/)と客室詳細は待機画面。設備・受付・段差・在庫は未確認。 | [本文](https://patiosdesantelmo.com.ar/habitaciones/) “One moment, please...” | 日付なし | 2026-12-12 |
| S3a | 確定 | Anselmo Buenos Aires, Curio Collection by Hilton。チェックイン15時、アウト正午。ベビーベッドあり、コネクティング確約なし。 | [本文](https://www.hilton.com/en/hotels/buebaqq-anselmo-buenos-aires/hotel-info/) “Anselmo Aieta 1069 … Check-in 3 pm →Check-out 12 pm” | 日付なし | 2026-12-12 |
| S3b | 確定 | 朝食は通常有料のコンチネンタル。取消規定は料金・日程による。AEP・EZEともホテルシャトルなし。 | [本文](https://www.hilton.com/en/hotels/buebaqq-anselmo-buenos-aires/hotel-info/) “Available for a fee … Type: continental … Not available” | 日付なし | 2026-12-12 |
| S3c | 確定 | 石畳の旧市街でPlaza Dorregoが玄関前。宿の料金欄も非居住者へのIVA条件を明示。 | [本文](https://www.hilton.com/en/hotels/buebaqq-anselmo-buenos-aires/) “cobblestone streets … Plaza Dorrego is just beyond our doorstep … VAT (21%)” | 日付なし | 2026-12-12 |
| P1a | 暫定 | Hotel Cristoforo Colombo。2名用ダブルに朝食の記載。プール、ジム、冷房を案内。施設の運営主体と利用時期を要確認。 | [本文](https://hotelcristoforocolombo.net/) “Fray Justo Sm De Oro 2747 … Habitación Doble … Desayuno Includo” |  | 2026-12-12 |
| P1b | 暫定 | 市登録はTorre Cristoforo Colombo Suites、Palermo、APART 1*。Fray Justo Santamaría と de Oro 2747 が改ページ。販売名と契約主体の一致は暫定。 | [市登録簿](https://turismo.buenosaires.gob.ar/sites/turismo/files/Alojamientos-Registrados-ENTUR.pdf?noviembre-2026=) “Torre Cristoforo Colombo Suites … 2747” | 2026-11 | 2026-12-12 |
| P2a | 確定 | Hotel Clásico。AEPから車はCostanera Rafael Obligado→Sarmiento→Santa Fe→Fitz Roy→Costa Rica。 | [本文](https://www.hotelclasico.com/contacto-y-mapa.html) “Costa Rica 5480 … Av. Sarmiento y Av. Santa Fe hasta Fitz Roy” | 日付なし | 2026-12-12 |
| P2b | 確定 | Dobleは市街向きバルコニー、空調あり。Doble o Twin Deluxeはダブルまたはシングル2台。 | [本文](https://www.hotelclasico.com/habitaciones.html) “balcón, vistas a la ciudad … una cama doble o dos camas individuales” | 日付なし | 2026-12-12 |
| P3a | 確定 | Palo Santo Hotel。24時間受付、15時入室・正午退出。全料金にビュッフェ朝食。早朝持ち出しは事前依頼。 | [本文](https://www.palosantohotel.com/en/hotel) “24/7 … All our rates include buffet breakfast … takeaway breakfast … Bonpland 2275” | 日付なし | 2026-12-12 |
| P3b | 確定 | 到着前後に預けられ、2滞在の間はスペース限定で1人1個。空港専用車を手配可。無料送迎とは明記なし。 | [本文](https://www.palosantohotel.com/en/hotel) “one suitcase per person between two stays … private transfers” | 日付なし | 2026-12-12 |
| P3c | 確定 | Premiumの寝具選択。 | [本文](https://www.palosantohotel.com/en/premium-rooms) “King or 2 Single” | 日付なし | 2026-12-12 |
| P3d | 確定 | 宿発タクシーの概算はAEPへ15〜20分、EZEへ50分。空港発や他の宿へは外挿しない。 | [本文](https://www.palosantohotel.com/es/palermo) “Aeroparque Jorge Newbery (AEP) … 15 a 20 min … 50 min” | 日付なし | 2026-12-12 |
| P3e | 確定 | 宿が挙げるD線はPlaza Italia。Plaza Serranoまでは徒歩経路の距離1,600m。駅までの街区数は保留。 | [本文](https://www.palosantohotel.com/es/palermo) “Plaza Serrano … 1.600 m … Plaza Italia, línea D” | 日付なし | 2026-12-12 |
| R1a | 確定 | Ayacucho Palace Hotel。ダブルにソファ、冷房、24時間対応。14時入室・10時退出。 | [本文](https://www.ayacuchohotel.com.ar/) “Ayacucho 1408 … Zona de estar con sofás … 24 horas” | 日付なし | 2026-12-12 |
| R1b | 暫定 | 宿の案内でLas Herasへ徒歩10分、Pueyrredónへ11分。宿発の空港目安はAEP 15分、EZE 45分、手段と混雑条件は不詳。 | [本文](https://www.ayacuchohotel.com.ar/) “Las Heras (10 min caminando) … Pueyrredón: 11 min … 15 min … 45 min” | 日付なし | 2026-12-12 |
| R2a | 確定 | Arc Recoleta Boutique Hotel & Spa。15時入室・11時退出。墓地まで宿は400m・徒歩3分と表示。距離に比して速いので時間の転記を避ける。 | [本文](https://www.archoteles.com.ar/informacion-util.html) “Peña 2155 … Cementerio Recoleta: 400 mts // 3 minutos a pie.” | 日付なし | 2026-12-12 |
| R2b | 確定 | Superiorは建物中央、キング1台、32㎡、遮音複層ガラス。バルコニー付きは別仕様。 | [本文](https://www.archoteles.com.ar/habitaciones.html) “centro del edificio … doble vidrio de aislación acústica” | 日付なし | 2026-12-12 |
| R2c | 確定 | Noche Románticaは事前予約の1泊限定、屋上屋外プールは夏季。通常の4泊プランに朝食等を転用しない。 | [本文](https://www.archoteles.com.ar/promociones.html) “en temporada de verano … Venta exclusiva por una noche” | 日付なし | 2026-12-12 |
| R3a | 確定 | Loi Suites Recoleta Hotel。宿が示す番地は1955。Studio Juniorは最大2名・クイーンまたはツイン、朝食、プール・ジムの記載。 | [本文](https://www.loisuites.com.ar/recoleta.html) “Studio Junior … Max 2 … Desayuno Buffet … Acceso a la piscina y gimnasio … Vicente López 1955” | 日付なし | 2026-12-12 |
| R3b | 確定 | 市の5つ星登録の番地は1947。宿公式と異なるため乗降口と宿リンクは再確認。 | [市登録簿](https://turismo.buenosaires.gob.ar/sites/turismo/files/Alojamientos-Registrados-ENTUR.pdf?noviembre-2026=) “Lopez, Vicente 1947” | 2026-11 | 2026-12-12 |
| C1a | 確定 | ibis Buenos Aires Obelisco。Standardダブル最大2人、浴室扉幅81cmの記載。全動線の無段差は未確認。 | [本文](https://all.accor.com/hotel/6502/index.es.shtml) “Av Corrientes 1344 … Habitacion Standard con 1 cama doble … 81 cm” | 日付なし | 2026-12-12 |
| C1b | 確定 | 宿からTeatro Colónへの徒歩は宿の案内で約10分。 | [本文](https://all.accor.com/hotel/6502/index.es.shtml) “10 minutos caminando … Teatro Colón” | 日付なし | 2026-12-12 |
| C2a | 確定 | Novotel Buenos Aires。屋外プールとフィットネス設備。利用季節・日別の稼働は未確認。 | [本文](https://all.accor.com/hotel/6503/index.en.shtml) “Av. Corrientes 1334 … an outdoor pool and a spacious fitness centre” | 日付なし | 2026-12-12 |
| C3a | 確定 | Marriott Buenos Aires Downtown。D線案内、エレベーターあり。AEPのシャトルはリクエスト制、EZEは予約制。 | [本文](https://www.marriott.com/en-us/hotels/buemb-marriott-buenos-aires-downtown/overview/) “Carlos Pellegrini 551 … Reservation Required … On Request … Property has elevators” | 日付なし | 2026-12-12 |
| C3b | 確定 | バリアフリー対応室は室種ごとに数が限られ、予約段階で選択。 | [本文](https://www.marriott.com/en-us/hotels/buemb-marriott-buenos-aires-downtown/rooms/) “Select an accessible room during the booking process.” | 日付なし | 2026-12-12 |
| N1a | 確定 | Embajador、Retiroの3つ星登録。 | [市登録簿](https://turismo.buenosaires.gob.ar/sites/turismo/files/Alojamientos-Registrados-ENTUR.pdf?noviembre-2026=) “Pellegrini, Carlos 1185” | 2026-11 | 2026-12-12 |
| N1b | 確定 | 525 HotelがEmbajadorを52室として紹介。2名個室の部屋タイプと設備は未確認。 | [本文](https://525hotel.com/nuestros-hoteles.html) “El hotel ofrece 52 confortables habitaciones” | 日付なし | 2026-12-12 |
| N2a | 確定 | Palacio Paz Hotel。Studio 18㎡、Balcony 24㎡はPlaza San Martín向き。 | [本文](https://www.palaciopazhotel.com/habitaciones/) “Balcony … 24 Mt2 … vista a la Plaza San Martin … Av. Santa Fe 760” | 日付なし | 2026-12-12 |
| N3a | 確定 | Park Tower, a Luxury Collection Hotel, Buenos Aires。バスターミナル・鉄道Retiro駅、地下鉄C/Eを案内。 | [本文](https://www.marriott.com/en-us/hotels/buepl-park-tower-a-luxury-collection-hotel-buenos-aires/overview/) “Avenida Leandro N. Alem 1193 … Retiro Train Station” | 日付なし | 2026-12-12 |
| N3b | 確定 | ホテルの空港シャトルは両空港ともなし。プールはSheraton側。 | [本文](https://www.marriott.com/en-us/hotels/buepl-park-tower-a-luxury-collection-hotel-buenos-aires/overview/) “Swimming Pool at Sheraton Buenos Aires Hotel … This hotel does not provide shuttle service” | 日付なし | 2026-12-12 |
| B01 | 確定 | 予備候補のみ。Puerto Limón Hostel、Chacabuco 1080、San Telmo。Standardはダブル・専用浴室。相部屋ではないことを確認。料金画面は同じ客室案内へ戻り、2名料金、朝食、税、返金、通貨は不明。 | [本文](https://www.puertolimonhostel.com/habitaciones.html) “Standard room … Double bed and en-suite bathroom … Chacabuco 1080” | 日付なし | 2026-12-12 |
| B02 | 暫定 | 同館はSan Juan駅200m、Plaza Dorrego 250mと案内。道路距離か直線か不明で、他館の歩行時間に流用しない。 | [本文](https://www.puertolimonhostel.com/es/contacto.html) “Estación de Subte San Juan … 200 mts … Plaza Dorrego … 250 mts” | 日付なし | 2026-12-12 |
| B03 | 暫定 | 比較から除外。Athos HotelはSan Telmoを名乗る。現地通貨の室料1日あたり税込・朝食付きの掲示例にARS 80,000、85,000。室種画像・人数、日付、取消・DUUの内訳は不明。2名見積もりに不可。 | [本文](https://www.athoshotel.com.ar/en/) “Av.San Juan 1171 San Telmo … per room per day tax included … $80000 … $85000 … Breakfast included” | 日付なし | 2026-12-12 |
| B04 | 確定 | 同宿を市はConstituciónに登録。今回のSan Telmo候補の不足には充当しない。 | [市登録簿](https://turismo.buenosaires.gob.ar/sites/turismo/files/Alojamientos-Registrados-ENTUR.pdf?noviembre-2026=) “Athos Hotel … Constitución” | 2026-11 | 2026-12-12 |


## 地区・季節・夜間の原典台帳

| ID | 区分 | 裏付けと条件 | 公式原典と短い原文 | 発表・適用 | 確認日 UTC |
|---|---|---|---|---|---|
| D01 | 確定 | 市の徒歩コースはDefensa通りからPlaza Dorrego（Humberto 1º 400）、Mercado de San Telmo（Bolívar 970）へ。 | [本文](https://buenosaires.gob.ar/gcaba_historico/san-telmo-0) “Humberto 1º 400 … Bolívar 970” | 市の旧案内、日付なし。場所のみ | 2026-12-12 |
| D02 | 確定 | Plaza Dorrego周辺の市は通年日曜10〜17時。Humberto 1ºのBolívar〜Don Anselmo Aietaにも出店。 | [本文](https://buenosaires.gob.ar/cultura/museos/buenos-aires-museo/ferias-permanentes-de-san-pedro-telmo) “Todo el año. Domingos de 10 a 17 hs.” | 日付なし | 2026-12-12 |
| D03 | 確定 | Palermo SohoのPlaza Julio Cortázar周辺にバー・飲食店、音楽や演劇の企画あり。 | [本文](https://turismo.buenosaires.gob.ar/es/otros-establecimientos/plaza-julio-cort%C3%A1zar) “numerosos bares … espectáculos musicales o de teatro” | 日付なし | 2026-12-12 |
| D04 | 確定 | 市の散策案内。Recoleta墓地 Junín 1760、国立美術館 Av. del Libertador 1473、法学部 Av. Presidente Figueroa Alcorta 2263。 | [本文](https://buenosaires.gob.ar/relaciones-federales-y-vinculacion-interjurisdiccional/conociendo-ba-autoguiado/barrio-de-recoleta) “Junín 1760 … Av. del Libertador 1473 … Av. Presidente Figueroa Alcorta 2263” | 日付なし | 2026-12-12 |
| D05 | 確定 | San NicolásにObelisco、Teatro ColónとCorrientes通り。 | [本文](https://turismo.buenosaires.gob.ar/es/atractivo/san-nicol%C3%A1s) “el Obelisco, el Teatro Colón y la Calle Corrientes” | 日付なし | 2026-12-12 |
| D06 | 確定 | Plaza San MartínとTorre MonumentalのあるPlaza Fuerza AéreaなどがRetiro駅に連なる。 | [本文](https://buenosaires.gob.ar/espacio-publico/paisaje-urbano/eje-retiro) “Plaza San Martín … Torre Monumental … aledañas a la Estación Retiro” | 日付なし | 2026-12-12 |
| D07 | 確定 | Plaza San Martínは自然の斜面を残す。勾配や連続する無段差経路は不詳。 | [本文](https://www.argentina.gob.ar/plaza-san-martin) “barrancas naturales” | 日付なし | 2026-12-12 |
| D08 | 確定 | 仏外務省はRetiro・Constitución駅付近を夜は強く非推奨、日中も特に警戒。San TelmoとFlorida通りのスリにも注意。 | [本文](https://www.diplomatie.gouv.fr/fr/information-par-pays/argentine/conseils-aux-voyageurs-securite) “San Telmo … voleurs à la tire … La nuit … de Retiro … fortement déconseillée” | 該当節2026-03-04、ページ2026-09-15 | 2026-12-12 |
| D09 | 確定 | 市の案内で夏は蒸し暑く正午〜午後早くに暑さが増す。冬は夜に冷え、秋春は比較的雨が多い。 | [本文](https://turismo.buenosaires.gob.ar/es/article/clima) “En verano el calor es húmedo … otoño y la primavera” | 日付なし | 2026-12-12 |
| D10 | 確定 | Retiroバスターミナル周辺への注意と、夜の人けのない場所での徒歩回避。 | [本文](https://travel.gc.ca/destinations/argentina) “the Retiro bus station area … Avoid walking in unpopulated areas at night” | 2026-12-08ページ更新 | 2026-12-12 |


## エリアマップの照合記録

LatamVela §7a に合わせ **OSMで今回再確認した座標はなし**。作業環境の `tools/city_geo.py find` はNominatimへの接続でプロキシ403。WebでもOSMの該当relation本文が得られなかった。回避は行わず、次の3件は[先行調査の転記元](https://github.com/YukiIkemori/others/blob/8e35b55f22b643c477038e8ed0b91fb183e9cb8a/research/south-america/argentina/where-to-stay.md)にある2026-11-29の照合記録と同じ値を照会用に隔離。原典の代替にしない。順序は **[経度, 緯度]**。数値は地区の代表点で、宿入口や下記の見どころ・駅の位置ではない。原典未読のため今回の引用なし。発表日不明。2026-12-12 UTCに確認を試みた。

|ID・区分|地区|OSM原典・旧記録の値（描画保留）|別に取得するランドマーク／駅|
|---|---|---|---|
|G01 閲覧不可|San Telmo|[relation/2223069](https://www.openstreetmap.org/relation/2223069) · [-58.3737500, -34.6214013]|Plaza Dorrego、Mercado de San Telmo／San Juan C|
|G02 閲覧不可|Palermo|[relation/2222226](https://www.openstreetmap.org/relation/2222226) · [-58.4245236, -34.5803362]|Plaza Julio Cortázar、La Rural／Plaza Italia D|
|G03 閲覧不可|Recoleta|[relation/2224056](https://www.openstreetmap.org/relation/2224056) · [-58.3915700, -34.5873580]|Cementerio de la Recoleta／Las Heras H|
|G04 未確認|San Nicolás|[照会先](https://www.openstreetmap.org/search?query=San%20Nicol%C3%A1s%2C%20Comuna%201%2C%20Buenos%20Aires%2C%20Argentina) · ID・数値なし|Obelisco、Teatro Colón／Carlos Pellegrini B|
|G05 未確認|Retiro|[照会先](https://www.openstreetmap.org/search?query=Retiro%2C%20Comuna%201%2C%20Buenos%20Aires%2C%20Argentina) · ID・数値なし|Plaza San Martín、Torre Monumental／General San Martín C、Retiro C・E|

次回は各駅・広場ごとに同名の別都市やバス停を排除し、OSMのnodeないしway・relationの中心とIDを確保する。原本を取れるまで比較表のみ。地図の水域を取得する `fetch-api` はこの版では `tools/city_geo.py` にある。点を確定後に `tools/area_map_build.py`。クレジットは [Map data © OpenStreetMap contributors](https://www.openstreetmap.org/copyright)。

## 不一致、執筆前の再確認と検収

1. **宿の現況。** S1の2026-11-29照会記録は国別・費用稿に、1月30日から4泊の個室ダブルARS 62,410／泊、食事なし、IVA別と残る。今回は再現できずQ01に隔離。他5軒の旧比較サイト平均額は使わない。S2の星数・屋上設備は登録欄だけでは確定しない。S1の代替候補B01は市の同地区登録と宿の専用浴室を照合したが、未掲載のため勝手に入れ替えない。
2. **名称・住所。** P1は旧国別の4つ星と市のAPART 1星の違い、販売名・市登録名・公式性、P2は旧表記Hotel Clasicoと公式Hotel Clásico、S3は市登録のDon Anselmo AietaとHiltonのAnselmo Aietaを照合。R3の1947／1955、C3の旧名称Buenos Aires Marriottと現見出しMarriott Buenos Aires Downtown、N2の販売名に入るBoutiqueの有無を予約先・地図設定前に確かめる。P3について旧稿のMinistro Carranza徒歩10分は今回の宿案内のPlaza Italiaと同一条件でない。最寄駅は断定しない。
3. **料金・税。** 2名1室4泊の一般販売プランでQ01〜15の欠落を埋め、宿間の価格差を確かめる。照会できない場合は額・相場・差額とも推定しない。分泊の最終1泊は別日で照会。外国人へのIVA適用は決済・書類・請求主体を確認。2027年DUUは市法7021の官報と別表が必要。
4. **交通・地図。** EZEの22km／32kmは計測地点が不明のため採用を見送る。旧Puerto Madero着の記述より運行元のPellegrini 971を優先。無記名SUBEは市別表と事業者のARS 2,541.10を優先し、国のARS 2,536.14や旧都市稿の丸め値は使わない。出発日に決議の適用日、工事、B線延長駅、各空港バスの時刻・券種・乗場、宿への最後の区間、G01〜05を再確認。
5. **独立検収（2026-12-12）。** 別担当が初回台帳のT01〜T09・A01〜A06とPalo Santo、Patios de San Telmo、Park Towerの3住所を一次資料で抜取照合。税・交通15件の数値と条件、住所3件は一致。市法根拠を別表第48条へ訂正し、[市官報別表の該当ページ](https://documentosboletinoficial.buenosaires.gob.ar/publico/PL-LEY-LCABA-LCBA-6928-25-ANX.pdf#page=30)を併記。別担当はこの版を閲覧、調査担当は市の統合版PDFを閲覧できた。相互に開けない版あり。7021議決とSheraton側プールの指摘も反映した。全宿の実売・客室・OSM・全リンクを独立検収したものではない。
6. **閲覧制限。** 環境のreadpageは外部接続時に本文を取得できず、読み取れた公式Web本文とPDFを出典にした。特にA17、M12〜M14はPDF図面も目視した。各行記載分のほか、市観光局の[DUU解説](https://turismo.buenosaires.gob.ar/es/article/derecho-de-uso-urbano)、[Plaza Dorrego](https://turismo.buenosaires.gob.ar/es/otros-establecimientos/plaza-dorrego)、[Recoleta](https://turismo.buenosaires.gob.ar/es/article/barrios-anfitriones-5-recoleta)、[Retiro展望](https://turismo.buenosaires.gob.ar/es/atractivo/plaza-san-mart%C3%ADn-vista-panor%C3%A1mica)、[市の駅データ](https://data.buenosaires.gob.ar/dataset/juqdkmgo-199/resource/juqdkmgo-1994-resource)は原文を取得できず、法令・市文化局・国の文化財案内・Emovaで補った。検索断片や既存稿を実地の裏付けにしない。
