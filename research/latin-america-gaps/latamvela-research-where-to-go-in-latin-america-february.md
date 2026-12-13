# LatamVela 英語版の調査メモ　2027年2月の行き先選び

対象 `where-to-go-in-latin-america-february` ／ 第4波・月別12本の2月分 ／ 一次資料確認日 2026-12-12 UTC

## 判断を変える四つの問い

- **いつ休めるか。** 上旬の一週間をラパ・ヌイ、リオ、バランキージャのどこに振るか。日程が重なるので一都市・一会場を軸にする。2月末だけのメンドーサでは開幕式を見られても本公演には届かない。
- **何が目的か。** 海辺の滞在、暑さの少ない街歩き、山歩き、観覧席を取る祭りを分ける。降水量だけでは、船が出るか、道を歩けるかは判断できない。
- **先に何を確保するか。** 島は登録宿と往復交通、指定日観覧は券種と帰路、山間部は入場枠・運休と代替の日を照合してから、変更できない部分を決める。これは編集判断であり、事業者の締切とは別。
- **どこまで書けるか。** 確定は資料が明示した範囲。年次の規則・過去の販売実績はその範囲に限り確定。暫定は例年・予定・資料間の不一致、未確認は条件不足、閲覧不可は本文が得られない場合。未確認と未発表を区別し、空欄を無料・休業・催事なしに読み替えない。

### 範囲と再現性

[LatamVela main](https://github.com/YukiIkemori/latamvela/tree/64ebef8633b4342c9ff1a9419fabfdbc6c79f70f) は `64ebef8633b4342c9ff1a9419fabfdbc6c79f70f`。origin の refs/heads/main を照会し、手元の旧版 5230b58 ではなく上記の固定SHAから GitHub で対象を取得、各ファイルの blob SHA を照合。[カレンダー](https://github.com/YukiIkemori/latamvela/blob/64ebef8633b4342c9ff1a9419fabfdbc6c79f70f/site/calendar.json)・11か国の英語版 best-time、宿ガイド、registry、版別記録、AGENTS.md、CLAUDE.md、英語規則、拡張方針、country-policy を参照。地域パスは現地規定の latin-america を使う。英語規則§9・§16の planning 扱いを踏まえ、宿情報は編集用の裏取りに限定。記事本文・翻訳・掲載枠は本調査の対象外。

[AsiaVelaの月別調査](https://github.com/YukiIkemori/mononippon/blob/528797e93958484c011acea06305290c9d062e67/asiavela/docs/research/next-2026-11/README.md)、[共通調査手順](https://github.com/YukiIkemori/mononippon/blob/528797e93958484c011acea06305290c9d062e67/asiavela/docs/runbooks/sea-rail-briefs/research.md)、[英語規則 §§1–5](https://github.com/YukiIkemori/mononippon/blob/528797e93958484c011acea06305290c9d062e67/asiavela/docs/english-edition-rules.md) の手法を参照。クラウドの通信制限で readpage.py が本文を返さなかったため、Webで公式ページとPDFを開き、該当箇所を確認。検索抜粋、二次記事、既存記事中の数字は根拠から除外。特記のない日付は現地日付。

## 行き先の優先順位　11か国を同じ条件で見る

記号は編集判断。◎は2月の優位性と現地でできることが揃う。○は目的・日程が合うとき有力。△は代替や再確認が必要。×は記載した目的・期間に限る。国そのものに点数を付けない。WXの月降水量はmm、気温は°Cで、平均・最高・最低の別を各行に示した。

| 国 | 2月に軸にする目的地・理由 | 代替・外す条件 | 行く前に押さえる事項 |
|---|---|---|---|
| コスタリカ | ◎ 海辺で数日ならGuanacasteのTamarindo。太平洋岸の乾季。Liberia市2月の日最高平均34.4、月1.8。空港の平均29.5と別系列（WX08・23・33） | Queposも候補だが25.8。カリブ海側は比較的減る時期でもPuerto Limón 208.3。全国同じ乾き方とは言えない（WX09・24・34） | 繁忙期の宿代上昇は可能性。LIRからの乗合最低額、専用車、夕刻到着を比較。海況と監視員を当日確認（M01〜06・P35・H07） |
| メキシコ | ◎ 暑さが苦手ならMexico CityのRoma Norteを拠点に博物館。中心観測点2,309 m、平均16.5、月2.7。夜と明け方は冷える（WX07・44） | 2/1月曜の祝日には通常火〜日の人類学博物館を置かない。高地の値をCancúnへ流用不可 | 2/2以降の火〜日を軸に。AICM→Amajacと空港内移動の料金差、認可タクシー（E10・M07〜09・H06） |
| コロンビア | ◎ 石造りの街を歩くならCartagena、行列目的ならBarranquilla。空港の平均はいずれも27.1、月0.3と0.4（WX06・15・45）。前者は港と城塞、後者は2/6〜9に日を絞れる | × Tayronaの観光は2/1〜15休止。2/16も自動再開を前提としない。Rosario行き船には乾季も荒天休止例（T18〜24） | 祭りは現地泊、街歩きは旧市街泊。Vía 40沿いの停留所と観覧地点を照合し、交通規制に備え前日移動を検討。E09・E29、P21・P27・P50、H05・H12 |
| チリ | ◎ 文化競技と夜の舞台なら2/12までのTapati。島は平均23.8、月65.3。本土Santiagoの1.3とは別（WX04・42）。Vaka AmaのカヌーやTakonaの身体彩色はE02にある演目で個別日は未確認 | 本土なら2/4までFrutillarの音楽祭、2/22〜27はViña。南部の山旅はNatales空港の運用日に合わせられる場合だけ（E17・E55、P05・P28a・P72・H14） | SCL→IPC往復と登録宿を同時に。H02は登録証を確認するまで候補。入島申告、祭りの無料範囲、遺跡のガイド・券を分ける（T01〜07・P67・P70） |
| ブラジル | ○ 踊りの競技を観覧席から見る人はRioのSambódromo。2/7〜9競技と13の上位校。南東部の雨季。旧都市統計は日最高平均30.2、月105.3、2026年2月実測は別（WX21・38・39、P40） | 海辺の晴天優先ならCosta Ricaへ。Salvadorも候補だが同じ会期ではない（E18） | 購入区画と地下鉄の降車駅を照合。残券販売があっても在庫を保証しない。夜の帰路を確保（E07・E23・E24、T11〜15・H04） |
| アルゼンチン | ○ 収穫祭の幕開けならMendoza市滞在。空港平均24.0、月39.7。2/27はBendición。中心公演目当てなら3月へ（WX05・E06） | 2月しか取れず踊りが目的なら北西部Maimaráが2/6〜7。Jujuy空港の雨量を谷に転用不可。山歩きはEl Calafate空港値だけで判断しない（WX16〜17・E54a） | 金曜のワインバスに蔵の個別支払を加算。市中心の移動は手配車を優先（P69・P22、T08〜10・H03） |
| パナマ | ◎ 船の通航を見たい場合は太平洋側Panamá市。日最高平均34.2、月10.1。Bocas del Toroは同じ期間で266.1（WX27・35、M16〜17） | △ Las Tablasの2027年本祭未確認。静かな行程なら2/6〜9の前後を外し、Mirafloresの工事状況を照合（E15・E32・E33） | 通航時刻と入場時間を別に確認。Agua Claraと行き先を指定し分ける（M18〜22・P24・H11） |
| グアテマラ | ○ Antiguaの街を歩く。中南部の少雨期と2026/27年の地域見通しに整合。首都のWMO値は期間不明で市街の数値にはしない（WX26・37・P44） | × Fuego火口、El Camellón・La Mesetaを入れる登山。Acatenango自体は規制と火山活動を別確認。首都近郊の乾季をPetén全域へ広げない | 首都から日中の乗合、発地を便ごとに。2/10灰の水曜日は地域の交通規制発表と別（M10〜15・E27・H10） |
| ペルー | ○ Lima・Mirafloresの海辺を中心に。Callaoの平均23.6、月0.5に対しCuzcoは12.8、135.4、歴史地区は3,399 m。沿岸もNiñoの見通しを確認（WX01・02・43、P13） | × インカ道全月。鉄道と遺跡入場は別判断。Punoは宗教日のみ手掛かり、Juliacaは別地点（E01・WX12・P33） | 遺跡の入場枠を先に照合。バス乗換と帰路に余裕を残し、Lima空港交通の複数人割を単独料金にしない（P03・P08b・P19・P36・P66・H01） |
| エクアドル | △ Quitoで屋内を組み合わせる街歩き。標高2,850 m、都市表の日最低・最高平均10.1／21.0、月111.0。2/8〜9全国祝日（WX25・32・E12） | Ambatoの日程未確認。Galápagosや沿岸の少雨が必須なら優先度を下げる。季節見通しと地域限定勧告の両方を確認（P07・P15・P52） | 山間の陸路を詰めず、空港からは公認タクシー窓口。高地への対応に余裕を（P14・P34・H08） |
| ボリビア | △ 鏡面が目的ならUyuniは水量次第。La Paz経由は高所。Oruro市3,706 m、同名観測点の月89.4は塩原の雨量ではない（WX10・11・31） | × Incahuasi到達が必須の短日程。Oruroの2/6・7と全国2/8・9は独立に保留（B05・B06、E14・P17） | 迂回ルートと道路情報、帰国便との間の日を確保。H09はLa Paz滞在用、塩原前後はH13。Chapareの勧告を経路に照合（P09・P11・P32） |

### 予定を組むときの分岐

1. **2/1〜5**　Frutillarは4日まで、Tapatiは継続。メキシコの祝日は1日。Punoの2日は慣行。Tapatiの公開行事と公園で観光費が分かれ、入島には宿登録確認も絡む。旅程を追加しにくいならメキシコ市内かGuanacasteを単独拠点にする。
2. **2/6〜13**　2/7はMaimará、Barranquilla、Rio、Tapatiが重なる。Barranquillaなら2/5市内泊→6〜8のVía 40→9日終幕詳細の再確認→10日移動の案。2/7だけ見たいなら花車の6日ではなく伝統舞踊の回。Rioの13日は競技後の上位校を見る選択肢で、初日から滞在する必要はない。日別プランは編集案。
3. **2/14〜21**　Tayronaの恒例休止が解ける境目。現地告知がなければCartagenaの城塞・旧市街に振り替える。船を出発最終日に置かない。PatagoniaでNatales発着を使うなら2/15〜19を航空移動日にしない。
4. **2/22〜28**　Viñaは2/27終演、Mendozaは同日開幕。両方を連続して押さえる場合は最終夜と開幕を両立させる前提を外す。海外取引の現物受取、空港工事、ワイナリーの個別予約はそれぞれ別の締切で管理する。

**予約順の提案**　日が動かせない催事は現時点で公式の券種・該当日の帰路・変更できる宿を同時に照合。発表待ちの村の祭りは変更できる範囲だけ先に押さえる。2月の実売確認は同じ曜日・同じ部屋の2名1室・同じ税と返金条件で、2/5〜10と2/19〜24などを比べ、最低泊数を控える。比較の日付は調査設計例。運営者が示さない「何か月前まで」を作らない。

## カレンダーの照合　16件すべて

原簿は year=2027、checkedOn=2026-12-01。行の出典には12/05確認分もある。開始が3月より前で終了が2月以降の行を、月精度のまま抽出した。confirmed / provisional / expected は原簿の値。★は原簿の busy=true で、宿泊実績や運賃上昇の証明には使わない。両端の日を含む。

| 原簿ID・地域 | 原簿の期間・判定・混雑フラグ | 今回の再読 | 予約への影響・差分 |
|---|---|---|---|
| peru-candelaria-puno ｜ Puno | 1/30〜2/9 expected ★ | E01　中心日2/2は例年。全期間・競技日は未確認 | 在庫を探す範囲の目安。連盟の原発表を待つ。既存のEl Búho記事に依拠しない |
| chile-tapati ｜ Hanga Roa | 1/30〜2/12 confirmed ★ | E02　2027年の日程一致 | 公開行事は無料。遺跡は別。実施日別の演目は待つ |
| chile-chiloe-costumbrista ｜ Castro | 2/20〜21 expected | E03　第3週末の慣行のみ。暦上は一致 | 自治体の2027年発表を確認できず。busy=false でも集客あり |
| argentina-quebrada-carnival ｜ Jujuy | 2月 expected ★ | E04・E54a・E54　Tilcara未確認、Maimaráの大祭は2/6・7と州が発表 | 全国休日期間をそのまま村の会期にしない |
| argentina-carnival ｜ 全国 | 2/8〜9 confirmed ★ | E22＋E05c　月火の法定祝日と2027年の日付が対応 | 休館や道路規制の範囲は自治体・各施設次第 |
| argentina-vendimia ｜ Mendoza | 2/27〜3/7 confirmed ★ | E06　会期一致。州発表原文は取得不可 | 開幕は2/27、目玉は3月。別項の「水曜3/4」は暦と不一致 |
| brazil-rio-carnival-parades ｜ Rio | 2/7〜9 confirmed ★ | E07・E23・E24b　Grupo Especial競技3夜 | 市内全行事の日程とは別。8月と12月の券種・枚数条件を分ける |
| brazil-rio-champions-parade ｜ Rio | 2/13 confirmed ★ | E07・E23　上位6校のSábado das Campeãs | 競技3夜の通し券外。2/13も別に枠を確認 |
| colombia-barranquilla-carnival ｜ Barranquilla | 2/6〜9 confirmed ★ | E09・E09b　本祭一致。Agendaの2/2〜9表記は前行事込み | 2/9終幕を時刻まで確定しない |
| mexico-constitution-day ｜ 全国 | 2/1 confirmed | E10　法規＋暦算で一致 | 記念日2/5と休息日2/1を区別。月曜の博物館はM08 |
| ecuador-ambato-fruit-flowers ｜ Ambato | 2月 expected ★ | E11　2024年の背景記事のみ。主催者本文取得不可 | FFFの日別行事は保留。全国祝日で補完しない |
| ecuador-carnival ｜ 全国 | 2/8〜9 confirmed ★ | E12　2027年明記、一致 | 首都や島の宿・船の満席までは示さない |
| bolivia-oruro-carnival ｜ Oruro | 2/6〜7 expected ★ | B05・B06　2027年両日の根拠を読めず | 主催者のentradaの時刻・区画・有料席を未確認 |
| bolivia-carnival ｜ 全国 | 2/8〜9 provisional ★ | E14　原簿の法令は2026年限定 | 2027年の法定休日は保留。原簿を公式発表済みにしない |
| panama-carnival ｜ Las Tablas・首都 | 2/6〜9 expected ★ | E15b・E32・E33　首都の2026年規制とLas Tablasの例年の月のみ。2027年両市の会期は未確認 | 首都からLas Tablasへの移動を同一の混雑・交通規制として扱わない |
| panama-carnival-tuesday ｜ 全国 | 2/9 confirmed ★ | E15　火曜の休息は法律で確定。2027年はE12・E05c・E27の暦との照合 | パナマの年別日付表そのものは未確認。火曜以外の法定休息は導けない |

原簿の2月該当はコスタリカとグアテマラで各0件。別枠でFrutillar（E17）とSalvador（E18）、Viña del Mar（E55）、パナマの記念日（E56）、コスタリカの月別候補（E57）を補う。Tayronaの休止（E19・T23）や学校暦（M03）も同じ日程選択に影響する。

## 行事・暦・混雑の出典台帳

| ID | 主張・対象・条件・単位 | 一次資料 | 原文抜粋 | 発行・適用期 | 確認日 | 判定 |
|---|---|---|---|---|---|---|
| E01 | Punoの宗教上の中心日は例年2/2。説明には1/21〜2/17、2/12〜13の踊りと2/7終了が混在。連盟の日程は確定できない | [MINCETUR 2196](https://consultasenlinea.mincetur.gob.pe/fichaInventario/index.aspx?cod_Ficha=2196) | El día central de la festividad, el 2 de febrero | 2024-12-15登録・年次記述 | 2026-12-12 | 暫定 |
| E02 | Tapati Rapa Nui 第59回。Hanga RoaのHanga Vare Vareを中心に昼の競技と夜の舞台。公開競技・公開公演無料。遺跡は公園券別途事前購入。需要が高く航空券と宿を先に | [SERNATUR](https://chileestuyo.cl/eventos/tapati-2027/) | 30 Ene al 12 Feb 2027 ／ acceso liberado ／ alta demanda de febrero | 発表日不記載・2027/1/30〜2/12 | 2026-12-12 | 確定 |
| E03 | CastroのParque Municipal、例年2月第3週末。観光局は45,000人超と説明するが、年別の実績や室料ではない | [Chile Travel](https://chile.travel/en/blog/discover-the-typical-celebrations-of-chile/) | third weekend of February ／ more than 45,000 people | 2026-08-24・慣例 | 2026-12-12 | 暫定 |
| E04 | TilcaraのLos Caprichososの伝統。大祭と小祭、悪魔を掘り出し埋める儀礼。2027年の日付は示さない | [Argentina文化当局](https://www.argentina.gob.ar/cultura/manifestaciones-del-patrimonio-cultural-inmaterial/jujuy/musica-canto-y-festejo-en-el) | el Carnaval Grande y el Carnaval Chico | 発行日不記載・慣行 | 2026-12-12 | 未確認 |
| E06 | Vendimiaは2/27 Bendición de los Frutos開幕、3/5夜Vía Blanca、3/6昼Carrusel・本公演（要事前購入）、3/7再演。蔵と送迎は早めの予約推奨。Fiesta de la Cosechaは曜日矛盾あり | [Visit Argentina](https://www.argentina.travel/novedades/que-hacer-en-mendoza-durante-la-vendimia-2027) | 27 de febrero al domingo 7 de marzo de 2027 ／ miércoles 4 de marzo ／ Requiere compra previa | 2026-11-18・2027年。3/4のみ保留 | 2026-12-12 | 確定 |
| E07 | 競技3日と優勝校公演は別。第9区画を除く特別観覧席、8月は第12区画個別椅子も対象。Sambista R$230。競技3日通しPassaporte R$499、8月先行・一般単売R$250/枚。2026年3/9通し、4/6 Sambista、8/7〜9先行、8/10一般の販売実績。残席・転売価格ではない | [LIESA FAQ](https://liesa.org.br/noticias/260818-faq-ingressoss.html) | 7, 8 e 9 de fevereiro de 2027 ／ 13 de fevereiro ／ exceto o 9 ／ R$230 ／ R$499 ／ R$250 cada | 2026-08-18・2027年券 | 2026-12-12 | 確定 |
| E09 | Barranquillaの本祭は4日間。Agendaは前行事も含む。9日の終幕は詳細に留保 | [Carnaval de Barranquilla](https://carnavaldebarranquilla.org/carnaval-de-barranquilla-2027/) | 6, 7, 8 y 9 de febrero ／ a confirmar | 発表日不記載・2027年会期 | 2026-12-12 | 確定 |
| E11 | Ambatoのカーニバルで花・果物が主役。2027年プログラムの証拠はない | [INEC](https://www.ecuadorencifras.gob.ec/institucional/frutas-flores-y-empleo-el-carnaval-que-impulsa-la-economia-local-en-ecuador/) | Flores, frutas y colores distinguen al carnaval de Ambato | 2024-02-12・過去例 | 2026-12-12 | 未確認 |
| E12 | エクアドルの全国祝日。地方行事や個々の施設の休業は含まない | [政府カレンダー PDF p.4](https://www.produccion.gob.ec/wp-content/uploads/2026/11/Calendario-feriados-nacionales-2025-2030-1.pdf) | Carnaval: Lunes 08 y martes 09 de febrero. | 2025〜30年表の2027欄 | 2026-12-12 | 確定 |
| E14 | ボリビアDS 5521 第5条は2026年のみ。2/16〜17の例 | [鉱業省掲載官報 PDF p.2](https://intranet.mineria.gob.bo/wp-content/uploads/2026/01/DS-5521.pdf) | GESTIÓN 2026 ／ Carnaval Lunes 16 y martes 17 de febrero | 2026年限り。2027日付は未確認 | 2026-12-12 | 未確認 |
| E15 | パナマ法28号18条で改正の労働法46条b、カーニバル火曜の法定休息。月曜日や4日間全体へ拡張しない | [パナマ国会 PDF pp.12–13](https://s3-legispan.asamblea.gob.pa/legispan/NORMAS/2010/2015/LEY/Administrador%20Legispan_27772-A_2015_5_4_ASAMBLEA%20NACIONAL_28.pdf) | Son días de descanso obligatorio ／ El Martes de Carnaval. | 2015-05-04公布・曜日規則 | 2026-12-12 | 確定 |
| E15b | 市のVolumen CaribeはCinta Costera・Av. Balboa、2026/2/13〜17の規制。Las Tablasの根拠とは別 | [パナマ市](https://mupa.gob.pa/alcaldia-de-panama-emite-decreto-que-regula-el-festival-carnavalistico-volumen-caribe-2026/) | del 13 al 17 de febrero en la Cinta Costera | 2026-01-24・2026年の例 | 2026-12-12 | 未確認 |
| E17 | FrutillarのTeatro del Lagoで第59期。1/26特別公演とは区別 | [Semanas Musicales](https://semanasmusicales.cl/noticias/temporada-59-semanas-musicales-frutillar-18-conciertos-beethoven) | entre el 27 de enero y el 4 de febrero de 2027 | 2026-11-19・2027年 | 2026-12-12 | 確定 |
| E18 | Salvador。2/2 Festa de Iemanjá、2/4〜9カーニバル予定、2/10 Arrastão。Rioの観覧日とは別 | [Salvador da Bahia](https://www.salvadordabahia.com/salvador-hoje/calendario-de-festas-do-verao-2027-em-salvador-shows-ensaios-carnaval-festas-populares-e-muito-mais/) | O Carnaval está previsto para acontecer de 4 a 9 de fevereiro. | 2026-11-27、11/29更新・2027年予定 | 2026-12-12 | 暫定 |
| E19 | Tayrona国立公園のエコツーリズム活動とサービスは年3回休止。2月枠は1〜15日。海岸全域の閉鎖ではない | [Parques Nacionales Naturales](https://www.parquesnacionales.gov.co/nuestros-parques/pnn-tayrona/) | tres periodos de cierre anual ／ 1 al 15 de febrero | 発表日不記載・毎年規則 | 2026-12-12 | 確定 |
| E22 | アルゼンチン法27.399条文1、月火は移動対象外の全国祝日。E05cと併用 | [連邦政府・法令 PDF p.1](https://www.argentina.gob.ar/sites/default/files/ley_27399_publicada_18-10_0.pdf) | FERIADOS NACIONALES INAMOVIBLES ／ Lunes y Martes de Carnaval. | 2017-10-18掲載 | 2026-12-12 | 確定 |
| E05c | 2027/2/8・9をカーニバルと明記。休館は在ロサンゼルス総領事館に限定、全国性の根拠はE22 | [在LAアルゼンチン総領事館](https://clang.cancilleria.gob.ar/es/dias-no-laborables-en-2027) | Lunes 8 de febrero de 2027 Carnaval ／ Martes 9 de febrero de 2027 Carnaval | 掲載日不明・2027年 | 2026-12-12 | 確定 |
| E10 | 連邦労働法74条II。2/5を記念し2月最初の月曜が法定休息。2027年は暦算で2/1 | [メキシコ下院 LFT PDF p.23](https://www.diputados.gob.mx/LeyesBiblio/pdf/LFT.pdf) | El primer lunes de febrero en conmemoración del 5 de febrero | 全法2026-05-14最終改正公示。独立担当が全457頁版の表紙と条文を確認。主担当の取得は失敗 | 2026-12-12 | 確定 |
| E09b | Vía 40のBatalla de Floresは6日11時、Gran Parada de Tradiciónは7日正午、Comparsasは8日正午。9日JoselitoはCarrera 54・15時との欄と未確定表示が併存 | [主催者・Agendaと催事別](https://carnavaldebarranquilla.org/carnaval-de-barranquilla-2027/) | Vía 40 ／ 11:00 a. m. ／ Desfile de Joselito ／ Mar 9 feb · a confirmar | 2027年版・終幕は保留 | 2026-12-12 | 暫定 |
| E23 | リオ競技3夜と2/13上位6校の残券を12/2 18時から販売と告知。第6期の在庫限定。特別観覧席は1人1夜R$250（第9区画はR$700）、第12区画個別椅子R$250。arquibancadas popularesの第12・13区画は後日販売予定とした時点の情報 | [LIESA](https://liesa.org.br/noticias/261201-ingressos-remanescentes.html) | a R$ 250 por noite ／ Setor 9 possui valor (R$ 700) ／ O estoque é limitado | 2026-12-01発表・発売開始は経過済み。現時点の残席未確認 | 2026-12-12 | 確定 |
| E24 | 上記の第6期、通常の特別観覧席・第12区画椅子の割引R$125は学生、障害者、60歳以上、低所得若者の法定要件あり。購入者1人1日分につき2枚まで、半額はCPFごと合計1枚まで。外国証明書の可否未確認 | [Ticketmaster Brasil](https://www.ticketmaster.com.br/event/riocarnaval) | até dois ingressos por dia de desfile ／ uma meia-entrada por CPF | 2027年残券案内。外国人に割引保証なし | 2026-12-12 | 確定 |
| E24b | 通し券の説明は第2〜8、第10〜11区画。奇数側販売ページではオンライン手数料なし・CPFごと1枚、5歳以上は要券、5歳未満の券なしは膝上、16歳未満は親か法定保護者同伴。司法判断で変更あり。非公式DM購入不可 | [Ticketmaster・Passaporte奇数側](https://www.ticketmaster.com.br/event/rio-carnaval-2027-passaportes-arquibancadas-especiais-lado-impar) | do 2 ao 8, além do 10 e do 11 ／ Sem taxa ／ Menores de 16 anos | 2027年当該販売ページ。第6期の条件と別 | 2026-12-12 | 確定 |
| E27 | 2/10灰の水曜日。米国教区向けの典礼暦。カーニバル火曜の暦照合に限定し、中南米の法定休日やAntiguaの行列日程をこの資料だけで断定しない | [USCCB 2027 PDF p.7](https://www.usccb.org/resources/2027cal.pdf) | Ash Wednesday February 10, 2027 | 2025-04初版、2026-02修正 | 2026-12-12 | 確定 |
| E29 | Barranquilla市が2026年本祭前に見込んだ宿泊稼働率は平均90%超、主要日は最大100%。2026実績、2027占有率、価格上昇率には使えない | [市・前年予測](https://barranquilla.gov.co/gerencia-desarrollo-social/carnaval-2026-un-homenaje-a-la-cultura-y-a-la-tradicion-que-proyecta-mas-de-840-000-millones-en-impacto-economico) | se estima una ocupación promedio superior al 90% | 2026-02-12・2026年の予測 | 2026-12-12 | 暫定 |
| E29a | 同市は2026/2/13〜16に市内でナンバー末尾による自家用車規制を告知。イベント時の一時通行止めも案内 | [市交通局](https://barranquilla.gov.co/transito/comienza-el-carnaval-muevete-mejor-por-barranquilla) | habrá pico y placa para vehículos particulares ／ cierres viales temporales | 2026-02-13・当年に限る | 2026-12-12 | 確定 |
| E33 | Las Tablasは例年2月の案内。2027年実施の証明にはならない | [パナマ観光局](https://www.tourismpanama.com/places-to-visit/pedasi-and-tonosi/things-to-do/culture-arts/) | Las Tablas Carnival in February | 掲載日なし・慣行 | 2026-12-12 | 暫定 |
| E32 | Los Santos地震後、Las Tablasの競技場に支援物資集積所を開いた記録。2027年祭りの中止・開催のどちらもこれで判断できない | [大統領府](https://www.presidencia.gob.pa/publicacion/primera-dama-y-ministra-de-gobierno-acompanan-a-las-familias-afectadas-por-el-sismo-en-los-santos) | en Las Tablas, habilitado como centro de acopio | 2026-10-12・当時の状況 | 2026-12-12 | 確定 |
| E54a | Jujuy州MaimaráのCarnaval Grandeは2/6・7、12〜22時。各comparsaのmojónと町の通り。Tilcaraへ転用しない | [Jujuy州文化観光省](https://www.turismo.jujuy.gob.ar/evento/carnaval-grande-maimara/) | sábado 6 y domingo 7 de febrero de 2027 ／ Horario: 12:00 a 22:00 hs. | 発表日なし・2027年同村のみ | 2026-12-12 | 確定 |
| E54 | 同じ村で2/4 Jueves de Comadres、11日子どもの祭り。州都のLos Tekisは2/5〜8で別会場 | [Jujuy州2月一覧](https://www.turismo.jujuy.gob.ar/eventosjujuy/categoria/febrero-2027/) | Jueves de Comadres – Maimará ／ Carnaval de Niños – Maimará ／ Carnaval de los Tekis 2027 | 2027年2月一覧 | 2026-12-12 | 確定 |
| E55 | Viña del Mar、Quinta Vergaraで2/22〜27。1入場の手数料込例はGalería CLP 55,775（48,500＋7,275）、Palco 322,000（280,000＋42,000）、車いす枠と同伴枠はそれぞれ34,500。全員有料・記名制、名義変更不可。13歳未満は同区画券の責任ある大人同伴 | [Punto Ticket](https://www.puntoticket.com/festival-de-vina) | del 22 al 27 de febrero 2027 ／ Galería ／ $55.775 ／ $322.000 ／ $34.500 | 2027年版・残席未確認 | 2026-12-12 | 確定 |
| E55b | 国外からの取引は一般販売から、祭りの週に会場近くで対面受取のみ。使用した決済手段の現物と名義人の本国発行身分証を持参。一般ダウンロード開始2/15正午を海外販売に適用しない。外国人がチリID非保有なら入場時は外国旅券の原本（会場では期限切れも可、入国資格とは別）。他国IDカードや画像不可 | [同・Venta internacional](https://www.puntoticket.com/festival-de-vina) | retiro presencial ／ medio de pago utilizado ／ Pasaporte extranjero vigente o vencido | 2027年版。受取窓口・時刻は後日案内 | 2026-12-12 | 確定 |
| P72 | Viña del Mar・Reñacaは12〜2月の宿が取りにくく、前もっての計画推奨。価格上昇幅は不明 | [Chile Travel](https://chile.travel/en/destinations/vina-del-mar-and-renaca/) | In high season (December to February) it is more difficult to find accommodation | 掲載日なし・例年 | 2026-12-12 | 確定 |
| E56 | 2/25のRevolución DuleはGunaの歴史に関わる記念日。2026年の式典を再確認。2027年の開催地・催しは未確認 | [パナマ文化省](https://micultura.gob.pa/?p=303045) | 25 de febrero de 2026 ／ 101 aniversario de la Revolución Dule | 2026-02-25・過去例 | 2026-12-12 | 未確認 |
| E57 | Costa Rica・PuntarenasのCarnaval、FrailesのFeria del Caféは観光局の2月欄。丸1か月毎日開催、2027年確定とは読めない | [ICT](https://www.visitcostarica.com/press/events?page=2) | Carnaval de Puntarenas ／ Feria del Café ／ February 1 - 28 | 年表示なし・月の目安 | 2026-12-12 | 暫定 |
| P69 | Bus VitivinícolaのLuján Sur等5コースは移動券1枚あたり（表の$は同社AR$表示との照合でARSと解釈）1日ARS 67,500、午前又は午後半日ARS 52,000。車内調整ガイドと訪問枠あり、見学・試飲・昼食代別。Valle de Uco SurとRuta Prov.89の終日ARS 86,000、El Cepillo終日ARS 66,000。T09の日付未指定額を上書き | [Bus Vitivinícola・期間別公示](https://busvitivinicola.com/) | Enero a Junio 2027 $67.500 ／ $52.000 ／ $86.000 ／ $66.000 ／ Guía coordinador | 2027-01〜06。2月の空席・運行日例外未確認 | 2026-12-12 | 確定 |
| P70 | 島の公園券は本人限り・連続10日、交通・認定ガイドは別。販売者ページは13遺跡、既存記事の12と相違。施設別の開放状況は管理者を優先し総数・国籍別料金の転記を保留 | [Tur.com 公園券の取扱条件](https://www.tur.com/es/rapa-nui-225/parque-nacional-rapa-nui-4) | 13 sitios turísticos habilitados ／ Servicios de guía (se contratan aparte) | 不記載・券面条件だけ採用、T04〜07参照 | 2026-12-12 | 暫定 |

## 観測点別の気候資料と出典台帳

WX00｜[気象庁 東京気候センター（JMA/TCC）・平年値の定義](https://ds.data.jma.go.jp/tcc/tcc/products/climate/explanation/normal.html)｜原文 “the current base period is 1991 – 2020” “at least eight years”｜確認 2026-12-12、発行日記載なし、定義は確定。1991〜2020年の全30年がすべての地点で揃うとは限らない。各月のデータが揃う年が少なくとも8年ある場合に算出。

### 気象庁の月平年値（WX00の期間・方法を以下全行に適用）

各月は月平均気温（°C）／月降水量（mm）。2月欄は原表「月 気温 降水量」の抜粋。表の区切りを空白に統一し、ハイフンは未掲載を示す。リンクは観測点番号。標高は同表の Height（m）で市街・宿泊地の標高ではない。発行日記載なし。確定は過去の統計値に限る。雨日数、風、波、欠航率、2027年の天候をこの表から断定しない。

| ID | 国・地点と標高（m） | 一次表 | 1月 | 2月原文 | 3月 | 確認日・判定 |
|---|---|---|---|---|---|---|
| WX01 | ペルー LIMA/CALLAO・12 | [JMA 84628](https://ds.data.jma.go.jp/tcc/tcc/products/climate/normal/parts/NrmMonth_e.php?stn=84628) | 22.8／0.1 | 「2 23.6 0.5」 | 23.1／0.3 | 2026-12-12 確定 |
| WX02 | ペルー CUZCO・3248 | [JMA 84686](https://ds.data.jma.go.jp/tcc/tcc/products/climate/normal/parts/NrmMonth_e.php?stn=84686) | 13.0／143.5 | 「2 12.8 135.4」 | 12.8／98.6 | 2026-12-12 確定 |
| WX03 | チリ QUINTA NORMAL・520 | [JMA 85577](https://ds.data.jma.go.jp/tcc/tcc/products/climate/normal/parts/NrmMonth_e.php?stn=85577) | 21.5／2.0 | 「2 20.5 1.7」 | 18.6／12.2 | 2026-12-12 掲載保留、WX42優先 |
| WX04 | チリ ISLA DE PASCUA・172 | [JMA 85469](https://ds.data.jma.go.jp/tcc/tcc/products/climate/normal/parts/NrmMonth_e.php?stn=85469) | 23.3／69.6 | 「2 23.8 65.3」 | 23.3／75.4 | 2026-12-12 確定 |
| WX05 | アルゼンチン MENDOZA AERO・705 | [JMA 87418](https://ds.data.jma.go.jp/tcc/tcc/products/climate/normal/parts/NrmMonth_e.php?stn=87418) | 25.9／43.6 | 「2 24.0 39.7」 | 21.5／32.8 | 2026-12-12 確定 |
| WX06 | コロンビア CARTAGENA/RAFAEL NUNEZ・1 | [JMA 80022](https://ds.data.jma.go.jp/tcc/tcc/products/climate/normal/parts/NrmMonth_e.php?stn=80022) | 27.1／0.6 | 「2 27.1 0.3」 | 27.4／3.3 | 2026-12-12 確定 |
| WX07 | メキシコ MEXICO (CENTRAL), D.F.・2309 | [JMA 76680](https://ds.data.jma.go.jp/tcc/tcc/products/climate/normal/parts/NrmMonth_e.php?stn=76680) | 14.4／6.8 | 「2 16.5 2.7」 | 18.1／13.0 | 2026-12-12 確定 |
| WX08 | コスタリカ DANIEL ODUBER INT. AIRPORT・80 | [JMA 78774](https://ds.data.jma.go.jp/tcc/tcc/products/climate/normal/parts/NrmMonth_e.php?stn=78774) | 28.7／- | 「2 29.5 -」 | 30.5／- | 2026-12-12 気温確定・雨量未確認 |
| WX09 | コスタリカ PUERTO LIMON・5 | [JMA 78767](https://ds.data.jma.go.jp/tcc/tcc/products/climate/normal/parts/NrmMonth_e.php?stn=78767) | 24.8／318.3 | 「2 24.9 208.3」 | 25.6／193.2 | 2026-12-12 確定 |
| WX10 | ボリビア ORURO・標高保留 | [JMA 85242](https://ds.data.jma.go.jp/tcc/tcc/products/climate/normal/parts/NrmMonth_e.php?stn=85242) | 12.8／99.5 | 「2 12.6 89.4」 | 12.5／53.7 | 2026-12-12 確定 |
| WX11 | ボリビア LA PAZ/ALTO・4058 | [JMA 85201](https://ds.data.jma.go.jp/tcc/tcc/products/climate/normal/parts/NrmMonth_e.php?stn=85201) | 9.0／124.9 | 「2 9.0 119.6」 | 8.8／82.0 | 2026-12-12 確定 |
| WX12 | ペルー JULIACA・3826 | [JMA 84735](https://ds.data.jma.go.jp/tcc/tcc/products/climate/normal/parts/NrmMonth_e.php?stn=84735) | 12.1／117.3 | 「2 11.8 109.2」 | 12.0／68.8 | 2026-12-12 確定 |
| WX13 | チリ PUNTA ARENAS・38 | [JMA 85934](https://ds.data.jma.go.jp/tcc/tcc/products/climate/normal/parts/NrmMonth_e.php?stn=85934) | 10.8／34.2 | 「2 10.4 29.2」 | 8.7／39.8 | 2026-12-12 確定 |
| WX14 | チリ PUERTO MONTT・84 | [JMA 85799](https://ds.data.jma.go.jp/tcc/tcc/products/climate/normal/parts/NrmMonth_e.php?stn=85799) | 14.5／68.1 | 「2 13.9 62.0」 | 12.3／96.2 | 2026-12-12 確定 |
| WX15 | コロンビア BARRANQUILLA/ERNESTO CORTISSOZ・14 | [JMA 80028](https://ds.data.jma.go.jp/tcc/tcc/products/climate/normal/parts/NrmMonth_e.php?stn=80028) | 27.0／0.5 | 「2 27.1 0.4」 | 27.4／1.3 | 2026-12-12 確定 |
| WX16 | アルゼンチン EL CALAFATE AERO・199 | [JMA 87904](https://ds.data.jma.go.jp/tcc/tcc/products/climate/normal/parts/NrmMonth_e.php?stn=87904) | 14.0／6.8 | 「2 13.8 19.8」 | 11.2／11.9 | 2026-12-12 確定 |
| WX17 | アルゼンチン JUJUY AERO・921 | [JMA 87046](https://ds.data.jma.go.jp/tcc/tcc/products/climate/normal/parts/NrmMonth_e.php?stn=87046) | 23.9／144.1 | 「2 22.8 146.5」 | 21.3／128.9 | 2026-12-12 確定 |
| WX18 | アルゼンチン BUENOS AIRES OBSERVATORIO・- | [JMA 87585](https://ds.data.jma.go.jp/tcc/tcc/products/climate/normal/parts/NrmMonth_e.php?stn=87585) | 24.9／153.1 | 「2 23.8 115.3」 | 22.1／125.1 | 2026-12-12 確定 |

### WMO 世界気象情報サービス（WWIS）掲載の各国機関の都市統計

こちらの月別数値は「日最低気温の平均／日最高気温の平均（°C）／月降水量（mm）」の順。上の月平均気温とは別指標。各URLの city.stationName と climate.climateMonth を確認。forecast 欄は不使用。標高記載なし。資料日欄は2月の climateFromMemDate で、集計期間や2027年予報の発表日と混同しない。

| ID | 国・観測点 | 一次データ | 集計期間 | 1月 | 2月 | 3月 | 2月の原文（抜粋） | 資料日 | 確認日・判定 |
|---|---|---|---|---|---|---|---|---|---|
| WX21 | ブラジル Rio De Janeiro | [WMO INMET 1080](https://worldweather.wmo.int/en/json/1080_en.json) | 1961–1990 | 23.3／29.4／114.1 | 23.5／30.2／105.3 | 23.3／29.4／103.3 | `"month":2,"maxTemp":"30.2","minTemp":"23.5"` … `"rainfall":"105.3"` | 2004-08-02 | 2026-12-12 確定（過去） |
| WX22 | コロンビア Barranquilla | [WMO IDEAM 160](https://worldweather.wmo.int/en/json/160_en.json) | 1971–2000 | 23.4／31.4／1 | 23.7／31.6／0 | 24.1／32.1／1 | `"month":2,"maxTemp":"31.6","minTemp":"23.7"` … `"rainfall":"0"` | 2001-08-24 | 2026-12-12 確定（過去） |
| WX23 | コスタリカ Liberia | [WMO IMN 1124](https://worldweather.wmo.int/en/json/1124_en.json) | 気温 1973–2003、降水 1971–2003 | 20.0／33.4／1.3 | 21.2／34.4／1.8 | 21.6／35.4／5.1 | `"month":2,"maxTemp":"34.4","minTemp":"21.2"` … `"rainfall":"1.8"` | 2004-12-14 | 2026-12-12 確定（過去） |
| WX24 | コスタリカ Quepos | [WMO IMN 1129](https://worldweather.wmo.int/en/json/1129_en.json) | 1984–2003 | 22.0／31.3／45.9 | 22.0／32.0／25.8 | 22.6／32.4／40.0 | `"month":2,"maxTemp":"32.0","minTemp":"22.0"` … `"rainfall":"25.8"` | 2004-12-14 | 2026-12-12 確定（過去） |
| WX25 | エクアドル Quito Inamhi | [WMO INAMHI 291](https://worldweather.wmo.int/en/json/291_en.json) | 1981–2010 | 9.8／21.2／82.5 | 10.1／21.0／111.0 | 10.1／20.8／146.6 | `"month":2,"maxTemp":"21.0","minTemp":"10.1"` … `"rainfall":"111.0"` | 2015-06-08 | 2026-12-12 確定（過去） |
| WX26 | グアテマラ Guatemala City | [WMO INSIVUMEH 906](https://worldweather.wmo.int/en/json/906_en.json) | 未記載 | 11.5／23.8／3.2 | 12.9／25.2／4.9 | 14.0／26.6／6.9 | `"month":2,"maxTemp":"25.2","minTemp":"12.9"` … `"rainfall":"4.9"` | 2003-01-15 | 2026-12-12 期間未確認・掲載保留 |
| WX27 | パナマ Panama City | [WMO IMHPA 1221](https://worldweather.wmo.int/en/json/1221_en.json) | 1971–2000 | 18.5／33.4／29.3 | 18.4／34.2／10.1 | 18.4／34.8／13.1 | `"month":2,"maxTemp":"34.2","minTemp":"18.4"` … `"rainfall":"10.1"` | 2005-07-01 | 2026-12-12 確定（過去） |

### 標高・降水季節の根拠と相違

| ID | 主張・適用範囲 | 直接資料・原文 | 発行・時期 | 確認日・判定 |
|---|---|---|---|---|
| WX31 | オルロ市は3,706 m。WX10の観測点表示「Height: 3072 (m)」と差が大きい。地点の差か誤記か未確定。市の標高にはこちらを使う。 | [ボリビア教育省 Avanzamos 1号、PDF p.6 図中](https://www.minedu.gob.bo/files/publicaciones/unicom/Avanzamos/2023/Avanzamos_01_2023.pdf#page=6)「3.706 metros sobre el nivel del mar」 | 2023年2月 | 2026-12-12 市の紹介値は確定、観測点標高は保留 |
| WX32 | キト市の標高は2,850 m。WX25の観測点高度は不明。 | [Quito Turismo](https://visitquito.ec/es/quito-donde-el-tiempo-respira-entre-los-andes/)「a 2.850 metros sobre el nivel del mar」 | 2025-12-01 | 2026-12-12 確定 |
| WX33 | コスタリカのグアナカステでは乾期は12〜3月、4月は移行期。WX08は空港の表。欠測を雨量0と読まず、WX23の別地点・別期間で補足。 | [ICT 地域別気候](https://www.visitcostarica.com/climate/guanacaste-weather-forecast) “The dry period lasts from December to March” | 発行・統計期間記載なし、季節解説 | 2026-12-12 確定 |
| WX34 | 同国カリブ沿岸の2〜3月は相対的に雨が減る時期。明瞭な乾期を置けない。WX09で雨量の規模も示せる。 | [ICT Caribbean](https://www.visitcostarica.com/planning-your-trip/climate) “does not have a well-defined dry season” “between February and March” | 発行・統計期間記載なし | 2026-12-12 確定 |
| WX35 | パナマ太平洋側の12〜4月は乾期。大西洋側は12〜2月に多雨で、WX27をカリブ側に転用しない。 | [IMHPA 地域別降水](https://www.imhpa.gob.pa/es/regimen-pluviometrico-panama)「entre diciembre y abril corresponde a la época seca」「Entre diciembre y febrero se registran abundantes lluvias」 | 発行・統計期間記載なし | 2026-12-12 確定 |
| WX36 | グアテマラ国内の2月の月降水量の空間平均46.37 mm。1月74.59 mm、3月52.45 mm。2022年2月の90.56 mmと別列。都市値に使わない。 | [INSIVUMEH Estado del clima、PDF p.14 表2](https://insivumeh.gob.gt/wp-content/uploads/2026/02/Estado_del_Clima_2022-1.pdf#page=14)「febrero 0.00 90.56 370.78 1.18 46.37 193.43」 | 2022年版 ©2023、ENACTS 1991–2020 | 2026-12-12 確定 |
| WX37 | 同国中・南部は1〜4月の累積降水量の増加が緩やか。Izabal、Peténでは乾雨季が不明瞭。WX26は補助にとどめ、地域差はこちらを優先。 | [INSIVUMEH 同 PDF p.17 図13解説](https://insivumeh.gob.gt/wp-content/uploads/2026/02/Estado_del_Clima_2022-1.pdf#page=17)「se estabiliza en los meses de enero a abril」「no hay una época seca o lluviosa marcada」 | ©2023、1991–2020と2022年の比較 | 2026-12-12 確定 |
| WX38 | リオの2026年2月は大雨の過去例。図1の紹介文に2025年と混在。表1は2026年と明記。 | [INMET 本文・表題](https://portal.inmet.gov.br/noticias/nota-sobre-os-destaques-meteorol%C3%B3gicos-de-fevereiro-de-2026)「Tabela 1 – Precipitação total acumulada (mm) em fevereiro de 2026」 | 2026-03-11、2026年2月 | 2026-12-12 確定（表1の年に限定） |
| WX39 | リオ観測値510.8 mm、表の比較値113.5 mm。後者の期間は表自体に記載なし。図2の1991–2020年を自動で適用しない。WX21の旧平年値105.3 mmと差があるが、地点の同一性も不明。 | [INMET 表1画像](https://portal.inmet.gov.br/uploads/destaques-fevereiro-tab-1.png)「Rio de Janeiro RJ 510,8 113,5 397,3」 | WX38に添付、2026年2月 | 2026-12-12 実測確定、比較期間未確認 |
| WX42 | サンティアゴ Quinta Normal 330020の1／2／3月の月平均気温は22.0／21.4／19.7°C、月降水量は0.6／1.3／4.1 mm。2月の日最低平均13.0°C、日最高平均29.7°C。WX03と同名・同期間で相違。原因未確定。現地気象局の月別表を優先。 | [Dirección Meteorológica de Chile・Normales Mensuales、5° Normal](https://climatologia.meteochile.gob.cl/application/historico/datosNormales/330020)「Estación Quinta Normal, Santiago (330020)」「Febrero 21.4」「Febrero 1.3」「Febrero 13.0」「Febrero 29.7」 | 発行日記載なし。1991–2020、日別累積と別 | 2026-12-12 確定（同局値） |
| WX43 | クスコ歴史地区の標高は3,399 m。WX02の観測点標高と分ける。 | [PROMPERÚ 歴史地区](https://www.peru.travel/attractions/historic-center-of-cusco) “3 399 meters above sea level” | 発行日記載なし、通年 | 2026-12-12 確定 |
| WX44 | メキシコ市は12〜2月に夜・未明の冷え込みあり。WX07から服装を決める際に補足。 | [メキシコ市観光案内](https://mexicocity.cdmx.gob.mx/e/best-seasons-to-visit-mexico-city/)「de diciembre a febrero」「sobre todo por las noches y la madrugada」 | 発行日記載なし、冬 | 2026-12-12 確定 |
| WX45 | カルタヘナは11月末〜4月末に比較的乾き、海風がある。波の状態や船の出航は別確認。 | [Colombia Travel](https://colombia.travel/es/cartagena-de-indias)「finales de noviembre y finales de abril」「más seco y fresco por la brisa del mar」 | 発行日・統計期間記載なし、季節解説 | 2026-12-12 確定 |

**判断上の限界**　WX12はフリアカでプーノ市街とは別。WX13・16を山中の登山道、WX14をチロエ島、WX17をウマワカ渓谷の値として使わない。WX15の0.4 mmとWX22の0 mmは観測点表記・期間・表示桁が異なる。雨が降らない保証には使わない。WX18の標高欄は空欄扱い。各地点の気温差を1日の寒暖差や体感温度に換算しない。

**閲覧不可（2026-12-12）**　WX40｜[NOAA収録のグアテマラ INSIVUMEH 78640 CSV](https://www.nodc.noaa.gov/archive/arc0216/0253808/2.2/data/0-data/Region-4-WMO-Normals-9120/Guatemala/CSV/INSIVUMEH_78640.csv) と [6.6版候補](https://www.ncei.noaa.gov/data/oceans/archive/arc0216/0253808/6.6/data/0-data/Region-4-WMO-Normals-9120/Guatemala/CSV/INSIVUMEH_78640.csv) はツールで本文を取得できず。引用不可。WX26に1991–2020年を補わない。WX41｜[リオ市民防衛局 Plano Verão 24–25](https://defesacivil.prefeitura.rio/wp-content/uploads/sites/35/2025/04/Relatorio-Plano-Verao-24-25-REV01_compressed.pdf) は “Sua requisição foi negada.” のため数値不採用。気象表の確認はウェブの一次資料本文・表・PDFと画像を使用。クラウドのネットワーク制限で readpage.py からの外部サイト一括取得はできず。

## 予約を左右する追加検証　季節運用・料金・2027年の見通し

以下の季節予測は気候平年表と別に使う。特定の日に雨が降る確率や発生地点を示さない。交通の通常案内も祭り当日の運行保証ではない。

| ID | 主張・対象・条件・単位 | 一次資料 | 原文抜粋 | 発行・適用期 | 確認日 | 判定 |
|---|---|---|---|---|---|---|
| P03 | PeruRailは1〜4月、Cusco市発着の全便でバス＋鉄道の案内。往路Vistadome Observatory、Vistadome、ExpeditionはWanchaq→専用バス→Ollantaytamboまたは指定便のPachar→列車→Machu Picchu Pueblo。Hiram BinghamはHotel Rio Sagrado経由 | [PeruRail](https://www.perurail.com/bimodal-service/) | January to April ／ all frequencies ／ Wanchaq Station ／ Ollantaytambo or Pachar Station ／ Hotel Rio Sagrado | 通常・Pachar一部便2025-09-01〜。個別便は別照合 | 2026-12-12 | 確定 |
| P08b | Piskacucho（Km 82）発のCamino Incaは毎年2月全月保守閉鎖。開放時は認可会社・公認ガイド・要事前予約、1日500人枠は支援要員込み。遺跡本体と区別 | [MINCETUR 13701](https://consultasenlinea.mincetur.gob.pe/fichaInventario/index.aspx?cod_Ficha=13701) | Cierra todo el mes de febrero por mantenimiento ／ 500 personas, incluyendo personal de apoyo | 2026-04-16登録・例年 | 2026-12-12 | 確定 |
| P65 | 文化省一覧の12/3にRM431（遺跡）、432（道）を別々に掲載。PDFに紛れた古いタイトル年は使わない | [文化省決議一覧](https://transparencia.cultura.gob.pe/informaciongeneral/normaslegales/resoluciones-ministeriales) | Diciembre 2026 ／ 03 ／ RM N° 432-2026-MC ／ RM N° 431-2026-MC | 2026-12-03掲載・一覧は更新型 | 2026-12-12 | 確定 |
| P66 | インカ道網は2月の閉鎖を維持。20.7で最長365暦日前からの段階的通年販売に移っても第10条の閉鎖日は売らない。認定代理店は許可された販売期間内に購入可。臨時延長・再開日は別確認 | [文化省 RM432 pp.2,5–6](https://transparencia.cultura.gob.pe/sites/default/files/transparencia/2026/12/resoluciones-ministeriales/rm-432-2026-mc.pdf) | ni el cierre de febrero ／ No se habilitan para la venta las fechas del periodo de cierre | 2026-12-03一覧・閉鎖継続、2027年販売制度 | 2026-12-12 | 確定 |
| P36 | 遺跡Llaqtaは2027年2月通常期、全体上限4,500人/日で枠別。5,600人は1/1〜3、聖週間木〜日、6/19〜11/2、12/29〜31の枠。1-C・1-D・3-C・3-Dは繁忙期限定 | [文化省 RM431 pp.5–7](https://transparencia.cultura.gob.pe/sites/default/files/transparencia/2026/12/resoluciones-ministeriales/rm-431-2026-mc.pdf) | Temporada alta ／ En las demás fechas rige la capacidad de carga de 4,500 visitantes por día. | 2026-12-03一覧・2027年〜改定まで | 2026-12-12 | 確定 |
| P36b | 遺跡は本人又はDDC Cusco登録業者、TuBoleto又は認可窓口、全額即時払。日・時・コース・記名人固定。日・名義変更不可、明白な旅券番号の誤りは一度のみ訂正。未使用券は原則再設定・返金不可、証明された不可抗力等の例外を別扱い。最長365暦日前販売に段階移行 | [文化省 RM431 pp.4–6](https://transparencia.cultura.gob.pe/sites/default/files/transparencia/2026/12/resoluciones-ministeriales/rm-431-2026-mc.pdf) | TuBoleto ／ (365) días calendario ／ implementación progresiva | 同上。移行後の上限で全枠の発売日ではない | 2026-12-12 | 確定 |
| P18 | DDC Cuscoの官公庁告知一覧では12/15から日程表に沿い2027年分販売開始、1/1から通年販売の案内。詳細本文と2月枠発売日・時刻は確認できず。12/15一斉発売と書かない | [DDC Cusco・12/9告知見出しと導入](https://www.culturacusco.gob.pe/noticias/) | Desde el 15 de diciembre ／ para el 2027, según cronograma ／ desde el 1 de enero de 2027 | 2026-12-09・当局一覧のみ | 2026-12-12 | 暫定 |
| P19 | Lima空港→Mirafloresの片道券はPEN 15から。同便の搭乗券を持つ2名以上向けの提示条件あり。乗車前提示。2歳未満無料。1人旅の標準額としては不採用 | [Airport Express Lima](https://www.airportexpresslima.com/tickets/lima-airport-to-miraflores/) | From: 15 Soles ／ 2 or more passengers with a boarding ticket for the same flight | 日付なし・オファー、適用日未指定 | 2026-12-12 | 暫定 |
| P05 | Puerto NatalesのTeniente Julio Gallardo商業便運用日は2/5〜7、12〜14、20〜21、27〜28。2/1〜4、8〜11、15〜19、22〜26は非運用。代案はPunta Arenas着→Natalesへ都市間バスか車で約3時間。航空会社別便数・空席別 | [Chile Travel](https://chile.travel/en/blog/natales-airfield-to-have-partial-closures-between-january-and-march-2027/) | Friday 5 to Sunday 7 ／ Friday 12 to Sunday 14 ／ Saturday 20 and Sunday 21 ／ Saturday 27 and Sunday 28 | 2026-11-13発表、2027-01-01〜03-31計画 | 2026-12-12 | 確定 |
| P28a | 担当省庁は部分運用で繁忙期の毎週末に商業便接続を維持と発表。2月半ばから3月全面閉鎖案は採用されなかった | [チリ公共事業省DAP](https://aeropuertos.mop.gob.cl/2026/08/14/mop-confirma-plan-de-conservacion-por-turnos-en-el-aerodromo-de-puerto-natales-priorizando-la-seguridad-y-la-vida-de-las-personas/) | mediante un sistema de turnos parciales ／ todos los fines de semana de la temporada alta | 2026-08-14・2027年1〜3月 | 2026-12-12 | 確定 |
| P27 | Línea MarはBarranquilla⇄Cartagena直通。BAQ市側はTerminal Metropolitana又はVía 40とCircunvalar交差部のEDS Santa María del Mar乗車、Cartagena側発着はMarbellaのCarrera 2 N°44–124。券面COP 40,000と解釈（原文は$のみ、変更あり）。方向別の最終便、規制時の停留所は要確認 | [Expreso Brasilia](https://www.expresobrasilia.com/2026/11/13/todo-lo-que-debes-saber-sobre-linea-mar/) | $40 mil (tarifa sujeta a cambios) ／ Vía 40 con La Circunvalar ／ carrera 2 N° 44 – 124 | 2026-11-13案内・2月実売は暫定 | 2026-12-12 | 暫定 |
| P27a | MarsolのBarranquilla→Cartagena到着は市内Marbellaの同社事務所。P27と別住所 | [Transportes Marsol](https://www.marsol.com.co/destinos/distancia-barranquilla-cartagena) | Marsol llega a su oficina dentro de la ciudad ／ Carrera 2A # 43-111, Marbella | 日付なし・通常案内 | 2026-12-12 | 確定 |
| P42 | Cartagena都市表の2月日最低平均24.0°C、最高平均30.6°C、降水量1 mm。WX06の0.3 mmと観測名・期間・表示桁が異なる | [WMO IDEAM 161](https://worldweather.wmo.int/en/json/161_en.json) | “month”:2,“maxTemp”:“30.6”,“minTemp”:“24.0” … “rainfall”:“1” | 1971–2000、資料日2001-08-24 | 2026-12-12 | 確定 |
| P43 | Wingo Bogotá→Medellín、エコノミー片道の月別最低表示は2027年1・2・3月いずれもCOP 89,900から。過去48時間集計、荷物・任意サービス別料金の場合あり。対象人数や税の内訳、実売未確認 | [Wingo](https://www.wingo.com/es/vuelos-de-bogota-a-medellin) | Feb 2027 ／ Desde COP89,900* ／ Ida/Económica ／ últimas 48 hrs | 2026-12-12閲覧時の月別表示のみ | 2026-12-12 | 暫定 |
| P04 | エクアドルの降雨影響が12〜4月に増え、2〜3月に強まる可能性という旧見通し。P07で再評価 | [ERFEN 第6頁](https://www.inocar.mil.ec/boletin/ERFEN/erfen_20261119.pdf) | con una posible intensificación durante febrero y marzo | 2026-11-19・2026/27年 | 2026-12-12 | 暫定 |
| P07 | エクアドル海岸とGalápagosは平年超の雨に有利な条件。2027年1〜3月には多雨側上位20%に入る可能性が高いというモデル傾向。地域差あり。20%を降水確率と取り違えない | [ERFEN 第5頁](https://www.inocar.mil.ec/boletin/ERFEN/erfen_20261208.pdf) | precipitaciones superiores a lo normal en la Costa y Galápagos ／ enero–marzo de 2027 | 2026-12-08・季節見通し | 2026-12-12 | 暫定 |
| P17 | Uyuni塩原の運営者は12〜4月に薄い水で反射、水が多いとIsla Incahuasiへ行けない場合と説明。鏡面と島の両立を保証しない | [Posada Rossy 運営ツアー](https://www.rossyuyuni.com/tours/) | Diciembre – abril · lluvias ／ la Isla Incahuasi puede quedar sin acceso cuando hay mucha agua | 日付なし・運営者の季節説明 | 2026-12-12 | 暫定 |
| P44 | グアテマラの2026年12月〜2027年3月の見通し。太平洋側・Bocacosta・Altiplano・東部は期間累計40〜80 mmの平年並みを予想、1・2月が少雨の見込み。2月単月やAntiguaの値ではない | [INSIVUMEH](https://insivumeh.gob.gt/insivumeh-presenta-resultados-del-foro-del-clima-de-america-central-para-el-periodo-de-diciembre-de-2026-a-marzo-2027/) | entre 40 y 80 milímetros durante el período de análisis ／ Enero y febrero serían los meses más secos | 2026-12-02・2026/12〜2027/3 | 2026-12-12 | 暫定 |

### 渡航助言・災害情報の適用範囲

英国FCDOの英国人向け情報を使用。改定日は国別案内のもの。旅行者自身の国籍・政府勧告・保険条件も取り直す。以下は旅程に関係する抜粋で、国別の対象地域全リストではない。都市別の防犯助言と、特定地域への渡航回避勧告を分離した。高所リスクは個人の健康判断に代えず、該当者は渡航前に専門家に相談。

| ID | 主張・対象・条件・単位 | 一次資料 | 原文抜粋 | 発行・適用期 | 確認日 | 判定 |
|---|---|---|---|---|---|---|
| P13 | ペルーはCuscoなどアンデスの雨季が11〜5月。2026年末〜2027年4月は特に北・中部沿岸で大雨・浸水・土砂災害のおそれ。抗議で道路・鉄道が止まる場合もある | [FCDO・ペルー安全](https://www.gov.uk/foreign-travel-advice/peru/safety-and-security) | especially in, but not restricted to, the northern and central coast ／ November to May | [2026-11-26更新](https://www.gov.uk/foreign-travel-advice/peru)、2026-12-12時点 | 2026-12-12 | 確定 |
| P33 | 高山病に特に注意する地域にCuscoとPunoを明記。海岸到着日のまま高地の観覧・行程を詰めない判断材料 | [FCDO・ペルー健康](https://www.gov.uk/foreign-travel-advice/peru/health) | Altitude sickness is a serious risk in parts of Peru, including Cusco, Puno | [2026-11-26更新](https://www.gov.uk/foreign-travel-advice/peru)、2026-12-12時点 | 2026-12-12 | 確定 |
| P49 | 不要不急の渡航回避はVRAEM、LoretoのPutumayo川・対コロンビア国境の南20 km以内。Amazon川とCaballocochaを含みSanta Rosa de Yavariまでの三国境地域は例外。Putumayo川そのものとペルー側川岸を区別 | [FCDO・ペルー地域](https://www.gov.uk/foreign-travel-advice/peru/regional-risks) | within 20km south of the Putumayo River ／ though not on the river itself | [2026-11-26更新](https://www.gov.uk/foreign-travel-advice/peru)、2026-12-12時点 | 2026-12-12 | 確定 |
| P23 | チリで森林火災が道路・国立公園閉鎖につながった例あり。具体的な閉園日は管理者の告知による | [FCDO・チリ安全](https://www.gov.uk/foreign-travel-advice/chile/safety-and-security) | closure of national parks and roads | [2026-12-03更新](https://www.gov.uk/foreign-travel-advice/chile)、2026-12-12時点 | 2026-12-12 | 確定 |
| P67 | Rapa Nuiへは申告、復路券、SERNATUR登録予約又は当局の招待状。宿検索はValparaiso→Rapa Nui。登録の確認手順と宿自体の掲載有無を分ける | [FCDO・チリ入島](https://www.gov.uk/foreign-travel-advice/chile/entry-requirements) | show a return ticket ／ select region ‘Valparaiso’ and comuna ‘Rapa Nui’ | [2026-12-03更新](https://www.gov.uk/foreign-travel-advice/chile)、2026-12-12時点 | 2026-12-12 | 確定 |
| P22 | Mendoza中心街に注意。タクシーは事前手配優先。流しなら扉にロゴのあるradio taxiに限るとの助言 | [FCDO・アルゼンチン](https://www.gov.uk/foreign-travel-advice/argentina/safety-and-security) | In Mendoza, be particularly cautious downtown. ／ only use a ‘radio taxi’ | [2026-05-07更新](https://www.gov.uk/foreign-travel-advice/argentina)、2026-12-12時点 | 2026-12-12 | 確定 |
| P40 | Rioを含む南・南東部の雨季は11〜3月。ブラジル北東部は4〜7月。その他の時期も豪雨の可能性あり | [FCDO・ブラジル気象災害](https://www.gov.uk/foreign-travel-advice/brazil/safety-and-security) | from November until March in the south and south-east of Brazil | [2026-11-17更新](https://www.gov.uk/foreign-travel-advice/brazil)、2026-12-12時点 | 2026-12-12 | 確定 |
| P21 | コロンビアでは認可された電話・ネット配車か宿手配を使い、路上で拾わないよう助言。Bogotá空港の乗り場規定を沿岸都市に拡張しない | [FCDO・コロンビア安全](https://www.gov.uk/foreign-travel-advice/colombia/safety-and-security) | Do not hail taxis on the street. | [2026-11-23更新](https://www.gov.uk/foreign-travel-advice/colombia)、2026-12-12時点 | 2026-12-12 | 確定 |
| P50 | Bolívarの不要不急渡航回避は南部を指定。Caquetá県Cartagena del Chairáへの同勧告をカリブ海側Cartagena de Indiasと混同しない | [FCDO・コロンビア地域](https://www.gov.uk/foreign-travel-advice/colombia/regional-risks) | the southern part of Bolívar Department ／ Cartagena del Chairá | [2026-11-23更新](https://www.gov.uk/foreign-travel-advice/colombia)、2026-12-12時点 | 2026-12-12 | 確定 |
| P35 | Costa Ricaは離岸流が多く、監視員がいない浜も多い。空港の正規タクシーについてはオレンジ色などの目印がある | [FCDO・コスタリカ安全](https://www.gov.uk/foreign-travel-advice/costa-rica/safety-and-security) | rip currents are very common and there are often no lifeguards ／ orange at the airport | [2026-05-19更新](https://www.gov.uk/foreign-travel-advice/costa-rica)、2026-12-12時点 | 2026-12-12 | 確定 |
| P14 | エクアドルは通常10〜5月の雨季で6月まで延びることも。強雨による道路閉鎖あり。Quito国際空港には公認タクシー窓口。市内登録黄色車はメーターのリセット確認、呼び出し時は乗る前に値決め | [FCDO・エクアドル安全](https://www.gov.uk/foreign-travel-advice/ecuador/safety-and-security) | authorised taxi booths at Quito and Guayaquil international airports ／ usually runs from October to May | [2026-11-20更新](https://www.gov.uk/foreign-travel-advice/ecuador)、2026-12-12時点 | 2026-12-12 | 確定 |
| P34 | エクアドルの一部に高山病リスク。場所の標高はWX32に分けた | [FCDO・エクアドル健康](https://www.gov.uk/foreign-travel-advice/ecuador/health) | Altitude sickness is a risk in parts of Ecuador. | [2026-11-20更新](https://www.gov.uk/foreign-travel-advice/ecuador)、2026-12-12時点 | 2026-12-12 | 確定 |
| P15 | エクアドルで不要不急渡航回避はEsmeraldas、Manabí、Santa Elena、Guayas、El Oro、Los Ríos、Santo Domingo de los Tsáchilasの7県。Guayaquil空港の制限区域内乗継は例外。別に対コロンビア国境20 km内、ただしCarchiのEl Ángel保護区・Rumichaca検問所・Tulcán市街・Pan-American Highwayを除く。Pichinchaの時限的措置を同一視しない | [FCDO・エクアドル警告](https://www.gov.uk/foreign-travel-advice/ecuador) | airside transit within Guayaquil Airport ／ within 20km of the Ecuador-Colombia border | 2026-11-20更新・12/12有効表示 | 2026-12-12 | 確定 |
| P52 | Galápagosへの便でGuayaquilを経る場合は予約前に航空会社に制限区域内のままか確認。空港外泊を当然の代替にしない | [FCDO・エクアドル入国](https://www.gov.uk/foreign-travel-advice/ecuador/entry-requirements) | ensure you will remain airside at Guayaquil airport | [2026-11-20更新](https://www.gov.uk/foreign-travel-advice/ecuador)、2026-12-12時点 | 2026-12-12 | 確定 |
| P09 | ボリビアの雨季11〜3月は土砂崩れで山道が数日通れない場合あり。現地当局の通行情報を確認 | [FCDO・ボリビア安全](https://www.gov.uk/foreign-travel-advice/bolivia/safety-and-security) | rainy season (November to March) ／ impassable for days at a time | [2026-12-02更新](https://www.gov.uk/foreign-travel-advice/bolivia)、2026-12-12時点 | 2026-12-12 | 確定 |
| P32 | La PazとSalar de Uyuniで高山病リスク | [FCDO・ボリビア健康](https://www.gov.uk/foreign-travel-advice/bolivia/health) | including in La Paz and the Salar de Uyuni salt flats | [2026-12-02更新](https://www.gov.uk/foreign-travel-advice/bolivia)、2026-12-12時点 | 2026-12-12 | 確定 |
| P11 | 不要不急の渡航回避はCochabamba県Chapare地域。Villa Tunariと同地域を通る国道4・24号を含む。Oruro全域と解さない | [FCDO・ボリビア警告](https://www.gov.uk/foreign-travel-advice/bolivia) | Chapare region of Cochabamba Department including Villa Tunari and highway routes 4 and 24 | 2026-12-02更新・12/12有効表示 | 2026-12-12 | 確定 |
| P24 | Panamá市での深夜の一人歩き・暗所を避ける。配車アプリか宿手配の移動を推奨 | [FCDO・パナマ安全](https://www.gov.uk/foreign-travel-advice/panama/safety-and-security) | use ride-hailing apps or hotel-arranged transport only | [2026-10-09更新](https://www.gov.uk/foreign-travel-advice/panama)、2026-12-12時点 | 2026-12-12 | 確定 |

## 交通・安全・料金の出典台帳　南米

| ID | 主張・対象・条件・単位 | 一次資料 | 原文抜粋 | 発行・適用期 | 確認日 | 判定 |
|---|---|---|---|---|---|---|
|T01|チリ本土からサンティアゴ（SCL）→マタベリ（IPC）直行。観光局の片道目安は5時間30分。航空券と宿を事前手配。1〜3月を乾燥寄りと紹介。季節案内であり無降雨や2月の便数は保証しない。|[Chile Travel](https://chile.travel/destinos/rapa-nui-isla-de-pascua/)|«Santiago (SCL)» «5 horas 30 minutos» «reservando el vuelo y el alojamiento» «Entre enero y marzo destaca por su clima seco»|掲載日なし、通常案内|2026-12-12|確定|
|T02|ラパ・ヌイ観光客は無料の入島申告FUIを出発空港・港でPDIに提示。本人用の譲渡不可の復路券（往路日から30日以内）とSernatur認可宿の住所入り予約。招待客は招待状要件が別。CONADI登録Rapa Nuiの人や法律21.070の有資格者は本人確認書類のみ。|[ChileAtiende／PDI、PDF](https://www.chileatiende.gob.cl/fichas/77683/1/pdf#page=2)|«aeropuerto o puerto de salida» «no superior a los 30 días» «Reserva de alojamiento autorizado por Sernatur» «No tiene costo»|2026-01-08更新、索引収録のPDF全文を確認。直URLの再取得は失敗|2026-12-12|確定|
|T03|LATAM搭乗のチリ人・外国人観光客は身分証（旅券等）とデジタルFUIの確認メールを用意し空港で警察PDIへ。滞在上限30日。チリ本土の入国要件は別。|[LATAM Airlines](https://www.latamairlines.com/es/es/help-center/faq/documentacion/documentos-viaje/isla-de-pascua)|«chileno o extranjero» «presentar el correo de confirmación en el aeropuerto ante la PDI»|掲載日なし、搭乗案内|2026-12-12|確定|
|T04|ラパ・ヌイ国立公園は各人の入場券とMa’u Henua認定ガイドを手配。石像の採石場Rano Raraku、儀礼の村ʻŌroŋoは券1枚で各1回。入島や祭り見物の要件と分ける。|[Ma’u Henua・Normas del parque](https://www.rapanuinationalpark.com/)|«Guía acreditado obligatorio» «Rano Raraku y ʻŌroŋo se visitan una sola vez por entrada»|掲載日なし、園内規則|2026-12-12|確定|
|T05|非チリ人には外国人用券を指定。誤券では入場できない場合あり。属性不明の一覧表示額は採用不可。|[公園・購入時注意](https://www.rapanuinationalpark.com/alert)|«Los visitantes que no sean chilenos deben seleccionar el ticket para extranjeros»|掲載日なし|2026-12-12|確定|
|T06|公園販売規約第6条の有効期間は島到着から10日。第4条に券ごとのサービス料、自己都合の返金不可。T07との起算の違いは、長期滞在で訪問を後ろに寄せる前に要確認。|[Ma’u Henua規約](https://www.rapanuinationalpark.com/terminos)|«10 días desde la llegada del usuario a Rapa Nui» «Cargo por servicio»|日付なし、販売先との優先関係不明|2026-12-12|暫定|
|T07|公園指定販売先は最初の遺跡入場から連続10日と記載。券種・実売一覧は取得できず、2月の入園料と別手配のガイド代は未確認。起算日の断定を保留。|[指定販売窓口・券の説明](https://rapanui.tur.com/es/events/parque-nacional-rapa-nui/)|«10 días consecutivos a partir de la fecha que ingresan al primer sitio arqueológico»|頁上部にMartes 15 Julio、年不詳、T06と矛盾|2026-12-12|暫定|
|T08|メンドーサ市の玄関はEl Plumerillo（Aeropuerto Internacional Gobernador Francisco Gabrielli、Las Heras）、市から11 km。所要時間換算や2027年2月の空港バス・トラム接続は未確認。|[アルゼンチン政府](https://www.argentina.gob.ar/mendoza/llegar)|«El Plumerillo, situado a 11 km de la ciudad de Mendoza»|掲載日なし、位置情報|2026-12-12|確定|
|T09|メンドーサ市内の指定停留所→ワイナリー→指定停留所、Bus Vitivinícolaの金曜Luján Sur・Full Day。日付未選択の表示は1人ARS 54,000で送迎分のみ。訪問枠あり、見学・試飲・昼食料金別。20番Terminalは工事で一時使用不可の表示。2月分の公示料金はP69を優先。空席・停留所復旧は未確認。|[Bus Vitivinícola](https://busvitivinicola.com/tour/camino-del-vino-lujan-sur/)|«1 pasajero · sin fecha AR$ 54.000» «no incluye visitas, degustaciones ni almuerzos en bodegas» «Terminal - Temporalmente no disponible»|日付未選択、金曜通常行程|2026-12-12|暫定|
|T10|国の観光案内はVendimia中のワイナリーと移動の早期予約を推奨。2月27日は開幕、中心街の行列と交通規制は3月側。3月6日Acto Centralは事前購入要。Plaza Independencia発の特別バスを勧めるのはその夜で、2月の移動には使えない。運行側の時刻・運賃は未確認。|[Visit Argentina](https://www.argentina.travel/novedades/que-hacer-en-mendoza-durante-la-vendimia-2027)|«Reservá las bodegas y los traslados con anticipación» «las calles céntricas se cortan» «Requiere compra previa»|2026-11-18発表、2027年祭向け。別項の3月4日の曜日に齟齬|2026-12-12|確定|
|T11|リオのSambódromoへはチケットの区画を先に確認。奇数区画はCentral do Brasil、偶数区画はPraça Onze下車との運営者案内。掲載の「土2/21～日2/22」は2027年の曜日と合わない。2027年の終夜運転、出口、帰路の乗車可否は未確認。|[MetrôRio・Carnaval](https://www.metrorio.com.br/carnaval/)|«Setores ímpares: desembarque na Estação Central do Brasil» «Setores pares: desembarque na Estação Praça Onze» «sábado (21/02)»|年表示なし、過去の特別運行案内|2026-12-12|暫定|
|T12|Praça Onzeは1号線の駅で偶数観覧席入口の近く。カーニバル中の駅の混雑を明記。駅の通常案内ではB口は土日祝休止、エレベーターはA口。特別運用を別途確認。|[MetrôRio・駅案内](https://www.metrorio.com.br/Estacoes?p_ponto=13)|«próxima à entrada das arquibancadas pares» «grande fluxo de pessoas durante o carnaval» «Elevador no acesso A»|掲載日なし、通常案内|2026-12-12|確定|
|T13|1・2・4号線の普通運賃は1回BRL 7.90。認定額BRL 8.20と乗客支払額を区別。社会割引・他交通機関との連絡利用を除く。2027年特別券の価格ではない。|[MetrôRio・Tarifas](https://www.metrorio.com.br/como-pagar/meios-e-tarifas)|«a partir do dia 12 de abril de 2026» «será cobrada dos usuários o valor de R$ 7,90»|州令50.208（2026-03-10）、2026-04-12から|2026-12-12|確定|
|T14|英国FCDOはブラジル大都市のカーニバルで犯罪に注意を促す。見知らぬ人に誘われて公共の場所から離れない。リオなど海岸に山が迫る地域では観光地も急な増水・土砂崩れに注意。大雨時の道路移動は避けるよう助言。|[FCDO・安全](https://www.gov.uk/foreign-travel-advice/brazil/safety-and-security)|“Criminals target large-scale celebrations” “Avoid travelling on the road during heavy rain.”|[ブラジル版](https://www.gov.uk/foreign-travel-advice/brazil) 2026-11-17更新、英国渡航者向け|2026-12-12|確定|
|T15|在リオ英国人の被害としてCopacabana・Ipanema両海岸、Lapa、Santa Teresa周辺の盗難・すりを明記。Amazonas州西部の指定河川向けの不要不急の渡航回避勧告をリオに適用しない。各自の政府勧告も確認。|[FCDO・地域別](https://www.gov.uk/foreign-travel-advice/brazil/regional-risks)|“British nationals in Rio de Janeiro” “thefts and pickpocketing”|ブラジル版2026-11-17更新、英国人の被害例|2026-12-12|確定|
|T16|カルタヘナ旧市街の時計塔→サン・フェリペ城塞（Pie del Cerro、Av. Antonio Arévalo）は施設の車移動目安10分。ETCARが実施する毎月最終日曜の無料枠（1・12月除く）は身分証cédula de ciudadanía提示のコロンビア人対象。2月の全旅行者無料とは書かない。|[ETCAR城塞案内](https://fortificacionescartagena.com.co/es/planee-su-visita/castillo-de-san-felipe-de-barajas/)|«10 minutos de la Torre del Reloj» «ingreso gratuito de los colombianos» «a excepción de enero y diciembre»|掲載日なし、2027年2月の個別開催未確認|2026-12-12|確定|
|T17|城塞の2026年通常入場料（Tarifa Plena）は1人COP 38,000。国内向け・減免対象・事業者向けと別。年次改定は1月15日、原則IPCに従い千ペソ単位切り上げ、委員会が別額設定可。2027年2月の料金には使わない。施設ページとPDFの1頁目は005、2〜4頁の見出しは006。|[ETCAR・料金改定PDF](https://fortificacionescartagena.com.co/wp-content/uploads/2026/01/RESOLUCION-MODIFICACION-POLITICA-TARIFA-2.pdf)|«Tarifa Plena» «$ 38.000» «incremento anual automático» «15 de enero»|2026-01-09決議、01-15発効|2026-12-12|確定|
|T18|ロサリオ諸島方面は国立公園の乾季が12〜4月。カルタヘナLa Bodeguita桟橋（Av. Blas de Lezo、Parque de La Marina向かい）から認可業者の船で公園方面へ1〜2時間、船種・立寄先による。公園案内の往路出航帯は08:00〜10:00、帰路時刻は港長と海況次第。Playa Blancaから園内他地区への小型船乗船は不可。|[PNNC・Corales del Rosario y de San Bernardo](https://www.parquesnacionales.gov.co/nuestros-parques/pnn-corales-del-rosario-y-de-san-bernardo/)|«de diciembre a abril» «1-2 h según tipo de embarcación y sitios a recorrer» «según lo establecido por capitanías de puerto»|掲載日なし、通常案内|2026-12-12|確定|
|T19|La Bodeguitaの桟橋利用料と国立公園入域料は別項目。ツアー価格への包含を業者ごとに確認。黄旗は注意または部分制限、赤旗は全面航行制限。2027年の桟橋料・往復乗船料は未確認。|[Corpoturismo・桟橋FAQ、PDF 1–2頁](https://www.corpoturismo.com/documentos/695/descargar)|«tarifa de uso de muelle» «derecho de ingreso a Parques Nacionales» «Bandera roja: Restricción total de la navegación»|本文日付なし、新公式掲載先のPDFを確認|2026-12-12|確定|
|T20|過去例。強風・荒れた海・長雨を受け、コロンビアのカリブ海側の指定保護区でエコツーリズムを一時休止。Corales del Rosario y San Bernardoも対象だった。毎年の運休とせず、帰国便直前に船旅を組まないための材料に。|[PNNC・荒天告知](https://www.parquesnacionales.gov.co/sala-prensa/parques-nacionales-naturales-fortalece-medidas-de-prevencion-y-seguridad-en-las-areas-protegidas-del-caribe-ante-condiciones-climaticas-adversas/)|«suspendemos temporalmente las actividades ecoturísticas» «PNN Corales del Rosario y San Bernardo»|2026-02-02告知、過去例のみ|2026-12-12|確定|
|T21|2026年のCorales del Rosario y San Bernardoの個人入域料は減免対象を除き1人COP 13,500、San Bernardo地区は別行COP 11,000。合算しない。年次改定は1月1日。公園区分上の繁忙期は11/1〜1/31、6/15〜8/15、聖週間。2月のカルタヘナ市内の宿代推定には使えない。|[PNNC・決議551、PDF 6・16頁ほか](https://www.parquesnacionales.gov.co/wp-content/uploads/2026/02/RESOLUCION-551-DE-2025-ACTUALIZA-EL-VALOR-DERECHOS-DE-INGRESO-Y-SERVICIOS-COMPLEMENTARIOS-A-LAS-AREAS-PROTEGIDAS.pdf)|«MONTO ÚNICO» «SECTOR SAN BERNANDO» «$11.000» «$13.500» «enero de cada año»|2025-12-19決議、2026-01-01発効、第6・12・22条等|2026-12-12|確定|
|T22|上記公園の次期個人入域料は案の表で1人COP 14,500（免除規定別）、San Bernardo地区の別行が見当たらない。決議番号・署名日欄が未確定。2027年の確定額・地区統一と断定不可。|[PNNC・次期料金案、PDF 第6・22条](https://www.parquesnacionales.gov.co/wp-content/uploads/2026/12/PROYECTO-RESOLUCION-TARIFAS-DE-INGRESO_Publicacion.pdf)|«$14.500» «enero de 2027, o desde la fecha de su publicación en el Diario Oficial si esta fuere posterior»|2026-12案、2027-01-01と官報掲載日の遅い方を予定|2026-12-12|暫定|
|T23|同じコロンビアのカリブ海側でもTayronaは別公園。恒例閉園は2/1〜15（Kugkui shikasa）、6/1〜15、10/19〜11/2、各末日含む。観光客入場・エコツーリズムサービス・当該期間分の前売り停止。現行規則なら2027年も対象。|[PNNC・決議005第1〜2条、PDF](https://www.parquesnacionales.gov.co/wp-content/uploads/2024/01/Resolucion-No.-005-de-04-de-enero-de-2024-cierres-temporales-y-se-prohibe-el-ingreso-de-visitantes-PNN-Tayrona.pdf) ／ [現行の園案内](https://www.parquesnacionales.gov.co/nuestros-parques/pnn-tayrona/)|«no se realicen preventas de boletería» ／ «tres periodos de cierre anual» «1 al 15 de febrero»|2024-01-04決議、官報掲載から恒例化、年別告知とは別|2026-12-12|確定|
|T24|Tayronaでは2026年2月16日にも気象条件でCañaveral、Arrecifes、Cabo San Juan各区画の臨時閉鎖が決定。恒例閉園明けの16日から公園全域利用可能とは限らない。|[PNNC・決議090、PDF](https://www.parquesnacionales.gov.co/wp-content/uploads/2026/02/Res_090_16022026_cierre-pnn-tayrona.pdf)|«cierre Temporal del Sector Cañaveral, Arrecifes y Cabo San Juan» «por condiciones climáticas»|2026-02-16、過去例のみ|2026-12-12|確定|

## 交通・安全・料金の出典台帳　メキシコ・中米

| ID | 主張・対象・条件・単位 | 一次資料 | 原文抜粋 | 発行・適用期 | 確認日 | 判定 |
|---|---|---|---|---|---|---|
|M01|コスタリカ太平洋側の気候区分は12〜3月が乾季、4月は移行期。同じページの観光上の区分は12〜4月。GuanacasteのTamarindo・Playa Grande・Playa Conchal・Nosaraは乾季の海岸候補。2月はどちらの区分でも乾季。|[ICT・Climate](https://www.visitcostarica.com/planning-your-trip/climate)|The dry season lasts from December to March. April is a transition month. ／ Beach time at Tamarindo|発行日記載なし・例年|2026-12-12|確定|
|M02|ICTの2月FAQは繁忙期で、雨季より宿・体験が高くなる可能性を示す。全国の傾向で、個別の浜の稼働率や値上がり率は不明。|[ICT・2月の費用と混雑](https://www.visitcostarica.com/faq/html/costa-rica.html)|February is generally during the high tourist season ／ Prices for accommodations and activities may be higher than in the rainy season|発行日記載なし・例年2月|2026-12-12|確定|
|M03|コスタリカ教育省の2027年度は3月1日授業開始、2月8日は教員研修・準備開始。2月の家族旅行需要を考慮する材料で、全国の教職員が月末まで休暇という扱いは不可。|[MEP・Calendario Escolar 2027](https://www.mep.go.cr/noticias/calendario-escolar-2027-clases-1o-marzo-30-noviembre)|Las clases del curso lectivo 2027 comenzarán el 1.º de marzo ／ El personal docente ingresará el 8 de febrero|2026-10-27発表・2027年度|2026-12-12|確定|
|M04|Liberia空港（LIR）→Tamarindo Area、逆方向にも乗合便。事前予約必須、空席次第。片道1人USD 30、1便3席分最低。便全体の予約が1人ならUSD 90、2人なら各USD 45。税はM05参照。|[Tamarindo Transfers & Tours・乗合](https://tamarindoshuttle.com/transfers/service/shared-shuttle/)|$30 per passenger, with a minimum of 3 seats per trip ／ booking in advance is required|日付なし・現行掲示、2027年2月の在庫未確認|2026-12-12|確定|
|M05|同社はUSD税別で、オンライン・支払いリンク決済には13%税加算。支払い完了前は変更あり。乗合は同乗者待ち最大45分、発着時刻は保証なし。|[同社・利用規約§1、§3](https://tamarindoshuttle.com/terms-and-conditions)|U.S. Dollars (USD) and do not include the 13% tax ／ up to 45 minutes for other passengers|日付なし・現行規約|2026-12-12|確定|
|M06|海岸では離岸流（corrientes de retorno）に注意。監視員の近くで泳ぎ、標識・旗で当日の海況を確認。赤旗は危険。乾季というだけでは遊泳可否を判断できない。|[ICT・Seguridad para bañistas PDF](https://es.visitcostarica.com/sites/default/files/legacy/33_V2%20Seguridad%20para%20Ba%C3%B1istas.pdf)|Nade cerca de un guardavidas. ／ las de color rojo indican peligro.|発行日記載なし・通年の一般助言|2026-12-12|確定|
|M07|メキシコ市Benito Juárez空港のMetrobúsはT1（7番扉外）↔T2（4番扉出口）のみ片道MXN 6.00、毎日04:30〜00:00。空港↔市内Amajac駅は片道MXN 30.00のまま。両経路を混同しない。|[Metrobús CDMX・運賃変更](https://www.metrobus.cdmx.gob.mx/comunicacion/nota/MBB-181124)|$6.00 pesos por trayecto ／ desde y hacia la estación Amajac conservará su tarifa habitual de $30.00 pesos|2026-11-18発表、11-16適用。2027年の特別ダイヤ未確認|2026-12-12|確定|
|M08|国立人類学博物館（Museo Nacional de Antropología）の通常開館は火〜日09:00〜18:00。地下鉄7号線Auditorioか1号線Chapultepecから約1.3 km。2月1日（月）を含む祝日の特別開館、最終入場は別途確認。|[INAH・来館情報](https://lugares.inah.gob.mx/es/node/4955)|Martes a domingo de 09:00 a 18:00 h ／ aproximadamente 1.3 km de las estaciones de metro|日付なし・通常週|2026-12-12|確定|
|M09|英国FCDOの英国人向けメキシコ助言。メキシコ市を含め無許可タクシーで被害例。市内では認可乗り場のsitioか宿の手配、空港タクシーは認可済み前払いのみを勧める。|[FCDO・安全](https://www.gov.uk/foreign-travel-advice/mexico/safety-and-security)／[改定日](https://www.gov.uk/foreign-travel-advice/mexico)|including in Mexico City ／ At airports, only use authorised pre-paid airport taxi services.|渡航情報全体2026-11-24更新・12-12有効表示|2026-12-12|確定|
|M10|グアテマラ市→Antigua Guatemala。Atitransの毎日運行の乗合は便によりLa Aurora空港かZona 10・13のホテルから乗車。所要約1.5時間は同社目安。乗車場所を便ごとに確認。|[Atitrans・往路](https://www.atitrans.net/shuttle/guatemala-city/to-antigua-gcag/)|Airport or hotel in zone 10, 13 (Depending on the selected time) ／ Journey Duration: 1.5 hours|日付なし・現行案内。2027年2月の運行保証なし|2026-12-12|確定|
|M11|英国FCDOの英国人向け助言。グアテマラ市・Antigua・Tikal・Petén・Atitlán湖を結ぶ観光ルートで武装襲撃・強盗の事例。単独・夜間移動を避けるよう助言。国境方面の不要不急渡航回避勧告（M12）と区別。|[FCDO・安全](https://www.gov.uk/foreign-travel-advice/guatemala/safety-and-security)|armed attacks or robberies ／ not travelling alone or at night|渡航情報全体2026-12-06更新・12-12有効表示|2026-12-12|確定|
|M12|同勧告の不要不急の渡航回避は、太平洋岸からGracias a Dios検問所を含む区間のメキシコ国境5 km以内と、Huehuetenango県のSanta Ana Huista、San Antonio Huista、La Democraciaの3町。別に首都Zona 4・9・10・16等で襲撃脅威の増大に言及。|[FCDO・警告と対象地域](https://www.gov.uk/foreign-travel-advice/guatemala)|within 5km of the Mexican border ／ including in Zones 4, 9, 10 and 16|2026-12-06更新・12-12有効表示|2026-12-12|確定|
|M13|グアテマラ防災当局CONREDは国内外の観光客・ガイド等に、Fuego火口への接近とEl Camellón・La Mesetaへの立入・滞在の禁止を再告知。Acatenango発の追加行程でもこの2区域を勧めない。|[CONRED 407-2026](https://conred.gob.gt/volcanes-de-fuego-y-santiaguito-mantienen-actividad-respeta-las-restricciones-de-ascenso/)|está prohibido acercarse al cráter del volcán de Fuego ／ El Camellón y La Meseta|2026-12-01、2027年2月は再確認|2026-12-12|確定|
|M14|Fuegoの活動によりAcatenango自体への観光客の登山を制限した例。2027年2月の全山閉鎖・開放は未確認。|[CONRED 211-2026](https://conred.gob.gt/sistema-conred-resguarda-ingreso-al-volcan-acatenango/)|ingreso al volcán de Acatenango para evitar el ascenso de turistas|2026-08-04の過去例のみ|2026-12-12|確定|
|M15|火山登山はINSIVUMEHの予報と現地規制を確認し、土地を知る認可ガイド同行をCONREDが推奨。法的義務には読み替えない。|[CONRED 235-2025](https://conred.gob.gt/aventura-con-prevencion-recomendaciones-para-ascenso-a-volcanes/)|acompañamiento de un guía turístico autorizado que conozca la zona|2025-11-05、一般助言|2026-12-12|確定|
|M16|パナマ太平洋側の乾季は12〜4月。大西洋側はほぼ通年雨で、12〜2月は多雨。首都とBocas del Toroを一括りにしない。|[Instituto de Meteorología e Hidrología de Panamá（IMHPA）](https://www.imhpa.gob.pa/es/regimen-pluviometrico-panama)|El período entre diciembre y abril corresponde a la época seca. ／ Entre diciembre y febrero se registran abundantes lluvias|日付なし・季節解説|2026-12-12|確定|
|M17|Bocas del Toro観測点、1971〜2000年平年。2月は平均最低20.2℃、平均最高30.7℃、月降水量266.1 mm。1月123.9 mm、3月83.8 mm。予報ではない。|[WMO・IMHPA 1245](https://worldweather.wmo.int/en/json/1245_en.json)|"month":2,"maxTemp":"30.7","minTemp":"20.2" … "rainfall":"266.1"|climateFromMemDate 2005-07-01、標高記載なし|2026-12-12|確定|
|M18|Panamá市中心→太平洋側のMiraflores閘門見学施設は車15分との観光局目安。Colónに近いAgua Claraは首都から車1時間の別施設。カーニバル時の時間は不明。|[Tourism Panama・Panama Canal](https://www.tourismpanama.com/places-to-visit/panama-city/things-to-do/historical-sites/panama-canal/)|15-minute drive away from downtown Panama City ／ an hour's drive from the capital|発行日記載なし・通常時の案内|2026-12-12|暫定|
|M19|Mirafloresは通常毎日08:00〜18:00、窓口08:00〜17:00。IMAX込み1人、非居住者は大人B/.17.22、6〜12歳B/.7.22、6歳未満無料。自国民・居住者は要身分証、大人B/.3.00、18歳以下無料、退職者はcédula提示でB/.1.50。|[ACP・英語](https://visitcanaldepanama.com/en/points-of-interest/miraflores-visitor-center/)／[西語](https://visitcanaldepanama.com/es/sitios-de-interes/centro-de-visitantes-de-miraflores/)|No residentes ／ Adultos: B/.17.22 ／ Menores (entre 6 y 12 años): B/.7.22 ／ Jubilados con cédula|日付なし・通常料金。2027年2月特別営業未確認|2026-12-12|確定|
|M20|Mirafloresの非居住者の13歳以上を大人とする明文は旧料金表の2095.0134。金額は現行ページと一致するが2027年の年齢境界は予約時再確認。|[ACP料金表PDF p.1](https://pancanal.com/wp-content/uploads/2024/12/2095-0100-ENTRADAS-CV.pdf#page=1)|Adultos y niños desde los 13 años ／ B/.17.22 x persona|2024-12-18版、当該行は2023-01-01発効|2026-12-12|暫定|
|M21|Mirafloresの船の通過時刻は日別更新。閲覧画面は12月11日分。2月の固定時刻として使わない。|[ACP・¿A qué hora pasan los barcos?](https://visitcanaldepanama.com/es/)|11 de diciembre, y se actualizan diariamente|年表示なし・日替わり|2026-12-12|確定|
|M22|Miraflores改修は2026年末までの予定で、工事中の混雑時間帯08:00・14:00に待ち時間が延び得るとの告知。完工実績や2027年2月の混雑時刻は未確認。|[ACP・改修告知](https://pancanal.com/canal-de-panama-avanza-con-modernizacion-del-centro-de-visitantes-de-miraflores-para-mejorar-experiencia-turistica/)|Las obras se extenderán hasta finales de 2026. ／ horarios de alta demanda (8:00 a.m. y 2:00 p.m.)|本文に発行日なし、適用は工事中|2026-12-12|暫定|

## 宿を置く地区と候補　内部用

H01〜H11とH13・H14は11か国の既存宿ガイドの hotelBases に実名で収録されている（表記揺れは下記）。H12はBarranquillaを補う新規候補。旧記事の価格帯は商品ランクの手掛かりに限る。**全14軒とも、2027年2月の宿泊日・人数・部屋・通貨・税・取消条件がそろった実売は未確認**。宿泊料金表の例は適用期間を限定できない。宿の施設情報の確定と料金確定は別。

| ID | 主張・対象・条件・単位 | 一次資料 | 原文抜粋 | 発行・適用期 | 確認日 | 判定 |
|---|---|---|---|---|---|---|
| H01 | LimaのMiraflores。JW Marriott Hotel Lima、海岸側を拠点にする場合。15時入室・正午退室 | [Marriott](https://www.marriott.com/en-us/hotels/limdt-jw-marriott-hotel-lima/overview/) | Malecon De La Reserva 615, Miraflores ／ 3:00 pm ／ 12:00 pm | 日付不記載・通常案内 | 2026-12-12 | 確定 |
| H02 | Hanga RoaのHotel Atavai。Avenida Pont s/n、入室13〜20時、退室10時、手続者18歳以上。出発前に宿へ到着情報を連絡、空港送迎は両方向とも要事前依頼（無料とは断定不可）、朝食CLP 12,000/人加算。祭りの航空便に合わせ遅着可否を先に確認 | [Hotel Atavai](https://www.hotel-atavai.cl/el-hotel/) | Avenida Pont s/n ／ de 13:00 a 20:00 ／ 18 años ／ debe pedirse con anterioridad ／ 12.000 CLP por persona | 日付不記載・登録状況はB10参照。島の宿候補は条件付き | 2026-12-12 | 暫定 |
| H03 | Central Mendoza。Park Hyatt Mendoza, Hotel, Casino & Spa。ワイン産地ではなく市内に滞在する選択 | [Hyatt所在地](https://www.hyatt.com/park-hyatt/en-US/menph-park-hyatt-mendoza-hotel-casino-and-spa/hotel-info) | Chile 1124, 5500 Mendoza, Argentina | 日付不記載・所在地 | 2026-12-12 | 確定 |
| H03b | 同宿入室15時、退室正午。時間外はリクエストと空き次第 | [Hyatt FAQ](https://www.hyatt.com/park-hyatt/en-US/menph-park-hyatt-mendoza-hotel-casino-and-spa/faqs) | Check-in begins at 3:00 p.m. and check-out is at 12:00 p.m. | 日付不記載・通常案内 | 2026-12-12 | 確定 |
| H04 | Rioのibis Rio de Janeiro Botafogo。宿案内で地下鉄Botafogo駅まで徒歩5分。15時から入室、正午までに退室 | [Accor](https://all.accor.com/hotel/7547/index.en.shtml) | Rua Paulino Fernandes 39, Botafogo ／ 5-minute walk ／ 03:00 PM ／ 12:00 PM | 日付不記載・通常案内、祭りの乗換とは別 | 2026-12-12 | 確定 |
| H05 | Cartagena旧市街San Diego。Hotel 3 Banderas。港やバス到着地区と別 | [ホテル連絡先](https://www.hotel3banderas.com/contactenos) | Barrio San Diego, Calle Cochera de Hobo #38-66 | 日付不記載・同頁下部del Hobo表記もあり | 2026-12-12 | 確定 |
| H05b | 同宿のCartagena la nueva y la colonialにある朝食付き宿2泊部分は閑散期COP 820,000、繁忙期COP 1,590,000と表示。人数・部屋・税・2月の区分未確定。ツアーを合算せず、1泊換算もしない | [ホテルのプラン](https://www.hotel3banderas.com/) | 2 noches ／ Temporada Baja: $820.000 cop. ／ Temporada Alta: $1.590.000 cop. ／ Desayuno incluido | 日付不記載・プラン表示 | 2026-12-12 | 暫定 |
| H06 | Mexico City・Roma NorteのStanza Hotel。15時入室、11時退室。延長・早着は空き次第 | [Stanza Hotel](https://stanzahotel.com/) | Avenida Álvaro Obregón 13 ／ 15:00 hrs ／ 11:00 hrs | 日付不記載・通常案内 | 2026-12-12 | 確定 |
| H07 | GuanacasteのTamarindo Diria Beach Resort。海辺。15時入室、11時退室、21時半を過ぎる到着は事前連絡必須。LIR発の専用送迎は事前手配、1〜5名で約USD 125/車、税の扱い不明。車で約1時間25分が宿の目安。M04の乗合とは別 | [リゾートFAQ](https://www.tamarindodiria.com/faq) | directly on Playa Tamarindo ／ approximately $125 USD ／ 1–5 passengers ／ after 9:30 PM must contact the resort in advance | 日付不記載・概算、既存のCalle Centralの番地未確認 | 2026-12-12 | 暫定 |
| H08 | Quito歴史地区のHotel Plaza Grande。既存表記Plaza Grande Hotel。同じ交差点を確認 | [施設の所在地](https://www.plazagrandequito.com/contactos) | García Moreno N5 - 16 y Chile esq. | 日付不記載 | 2026-12-12 | 確定 |
| H08b | 同宿のSuite Presidencialはキッチンとバルコニー付き。他の部屋への一般化不可 | [ホテル客室](https://www.plazagrandequito.com/suites) | Suite Presidencial ／ cocina y una distinguida habitación con dos balcones | 日付不記載 | 2026-12-12 | 確定 |
| H09 | La Paz中心のHotel Tiquina Palace。24時間受付。既存の通り名José Indalecioと公式のJosé Ignacioに差。番地150は一致、予約時は宿の場所ピン優先。Oruro用の宿ではない | [公式所在地・館内](https://hoteltiquina.com/) | Calle José Ignacio Sanjinés y Calderón, Nro. 150. ／ Recepción 24/7 | 日付不記載・通り名は要照合 | 2026-12-12 | 暫定 |
| H10b | Antigua GuatemalaのHotel Las Marías。既存表記San Bartolomé Becerra、施設ページはBercerra。街区名と7番を照合。ページ内にはHostal Las Marias表記もある | [宿の地図](https://hotellasmariasantigua.com/es/mapa-y-ubicacion/) | Calle a San Bartolome Bercerra. Lotificación Las Jacarandas #7. | 日付不記載・表記揺れ | 2026-12-12 | 暫定 |
| H10 | 同宿Estándard、queen又はダブルベッドのDoble Q.520.00、Sencilla Q.480.00、税・朝食込み。ケツァル（GTQ）で料金表区分を維持。対象日・泊数単位・取消条件が明示されず、日付指定の見積もりには使わない | [料金表](https://hotellasmariasantigua.com/es/precios-y-tarifas/) | cama queen o cama doble ／ Doble Q.520.00 ／ Sencilla Q.480.00 ／ incluyen todos los impuestos y desayuno | 日付なし・表示例 | 2026-12-12 | 暫定 |
| H11 | Panama Cityの金融街、The Executive Hotel。Standard Doublesはフルベッド2台。既存のCalle 52とAquilino de la Guardiaの角は今回の公式本文に表示なし。地区まで採用 | [The Executive Hotel](https://www.executivehotel-panama.com/en) | Panama City's Financial District ／ Standard Doubles rooms are equipped with 2 full beds | 日付不記載・地区と客室 | 2026-12-12 | 確定 |
| H12 | Barranquilla・Hotel El Prado。コロンビア既存宿ガイドはこの市の実名なし。Cartagenaから当日往復を避ける場合の独立候補。主催者送迎や桟敷付きとは言えない | [Hotel El Prado 所在地](https://www.hotelelpradobarranquilla.com/contacto) | Cra 54 Calle 70-10, Barranquilla, Atlántico, Colombia. | 日付不記載 | 2026-12-12 | 確定 |
| H12b | 同宿は屋外のプールを紹介。カーニバル期間の利用可否・最低泊数は未確認 | [Hotel El Prado 設備](https://hotelelpradobarranquilla.com/) | piscina rodeada de palmeras | 日付不記載・施設情報のみ | 2026-12-12 | 確定 |
| H13 | UyuniのPosada Rossy。入室15時、正午退室。Parejaの2人用個室1泊BOB 120表示。2月の適用日・税・返金条件は不明。P17と同一事業者だがツアー代と合算しない | [Posada Rossy](https://www.rossyuyuni.com/) | Calle Fernando Alonso, entre Sucre y Camacho ／ 120 Bs / noche · 2 personas ／ Habitación privada para dos | 日付なし・掲載額 | 2026-12-12 | 暫定 |
| H14 | Puerto NatalesのHotel Costaustralis（本文にはCosta Australis）。工事時に南から陸路で入る拠点 | [ホテル所在地](https://www.hotelcostaustralis.com/) | Pedro Montt 262 Puerto Natales, Chile 6160000 | 日付なし | 2026-12-12 | 確定 |
| H14b | 同宿の往復方向の送迎を依頼可能。Punta Arenas市内・空港、Natales空港・バスターミナル。到着の最低24時間前まで変更・取消無料は送迎条件のみ。運賃と空席未確認 | [同宿の送迎案内](https://www.hotelcostaustralis.com/servicios/servicio-de-traslado-a-puerto-natales) | traslado in/ out ／ aeropuerto de Punta Arenas ／ 24 horas previa a la llegada | 日付なし・通常案内 | 2026-12-12 | 確定 |

補足　Puno・Oruro・Ambato・Las Tablasはそれぞれの国の既存宿ガイドに当該地の実名枠なし。2月の未確定行事として扱い、他市の候補で代用しない。チリの宿名で検索に出る[同名Tupaの所在地](https://www.hoteltupa.com/contacto)（H13b、2026-12-12確認、発行日なし）は「Puerto Iguazú, Misiones Province, Argentina」。島の宿から除外した。H02の登録要件はT02を満たす旨が別途必要。

## 本文を使えなかった一次資料

Webで本文が落ちたもの、確認画面か空欄だけのものを区別した。公開の有無を判断しない。検索結果の文言で補っていない。

| ID | 主張・対象・条件・単位 | 一次資料 | 原文抜粋 | 発行・適用期 | 確認日 | 判定 |
|---|---|---|---|---|---|---|
| B01 | PDF版E22で代替。主張には不採用 | [Argentina法令Web版](https://www.argentina.gob.ar/normativa/nacional/ley-27399-281835/texto) | 引用なし | 本文の発行日・条件を確認できず | 2026-12-12 | 閲覧不可 |
| B02 | 原簿の州URLは取得失敗。E06は別資料。主張には不採用 | [Mendoza州 Vendimia](https://prensa.mendoza.gob.ar/mendoza-se-prepara-para-vivir-la-fiesta-nacional-de-la-vendimia-2027-con-un-homenaje-historico-a-los-trovadores-de-cuyo-y-a-pocho-sosa/) | 引用なし | 本文の発行日・条件を確認できず | 2026-12-12 | 閲覧不可 |
| B03 | 本文取得不可。主張には不採用 | [Ambato祭事委員会](https://fiestasdeambato.com/) | 引用なし | 本文の発行日・条件を確認できず | 2026-12-12 | 閲覧不可 |
| B04 | 本文取得不可。主張には不採用 | [Puno関連・外務省](https://www.gob.pe/institucion/rree/noticias/1406989-puno-adoptan-acuerdos-sobre-la-promocion-de-la-festividad-virgen-de-la-candelaria) | 引用なし | 本文の発行日・条件を確認できず | 2026-12-12 | 閲覧不可 |
| B05 | 人間確認画面。主張には不採用 | [UNESCO Oruro](https://ich.unesco.org/en/RL/carnival-of-oruro-00003) | Please enable JavaScript | 本文の発行日・条件を確認できず | 2026-12-12 | 閲覧不可 |
| B06 | 年付きの表題のみで日程は空。主張には不採用 | [Oruro市](https://carnaval.gamo.gob.bo/) | no readable lines | 本文の発行日・条件を確認できず | 2026-12-12 | 閲覧不可 |
| B07 | 沿岸Niñoの強度・終了月を転記しない。主張には不採用 | [ペルー ENFEN 21](https://cdn.www.gob.pe/uploads/document/file/11052598/8882391-comunicado-oficial-enfen-n-21-2026.pdf) | 引用なし | 本文の発行日・条件を確認できず | 2026-12-12 | 閲覧不可 |
| B08 | 2026年路線別の保守告知。P08bを併読。主張には不採用 | [SERNANP](https://www.gob.pe/institucion/sernanp/noticias/1340984-comunicado-red-de-caminos-inka-suspension-temporal-por-conservacion-y-mantenimiento-anual) | 引用なし | 本文の発行日・条件を確認できず | 2026-12-12 | 閲覧不可 |
| B09 | 記事詳細は取得不可。P18は機関の告知一覧で別に確認。主張には不採用 | [クスコ文化局の発売日程](https://www.culturacusco.gob.pe/noticia/imagen/desde-el-15-de-diciembre-se-inicia-la-venta-de-boletos-de-ingreso-a-machupicchu-y-camino-inka-para-el-2027-segun-cronograma/) | 引用なし | 本文の発行日・条件を確認できず | 2026-12-12 | 閲覧不可 |
| B10 | H02の現行登録・有効期限は未確認。主張には不採用 | [SERNATUR Atavai](https://serviciosturisticos.sernatur.cl/19659-hotel-atavai) | 引用なし | 本文の発行日・条件を確認できず | 2026-12-12 | 閲覧不可 |
| B11 | 本文取得不可。主張には不採用 | [SERNATUR Tupa](https://serviciosturisticos.sernatur.cl/7133-hotel-tupa) | 引用なし | 本文の発行日・条件を確認できず | 2026-12-12 | 閲覧不可 |
| B12 | 本文取得不可。主張には不採用 | [SERNATUR Taha Tai](https://serviciosturisticos.sernatur.cl/42-hotel-taha-tai) | 引用なし | 本文の発行日・条件を確認できず | 2026-12-12 | 閲覧不可 |
| B13 | 本文取得不可。主張には不採用 | [Taha Tai施設本文](https://hoteltahatai.cl/es/) | 引用なし | 本文の発行日・条件を確認できず | 2026-12-12 | 閲覧不可 |
| B14 | 本文空欄。H07は別の施設。主張には不採用 | [Hotel Pasatiempo](https://hotelpasatiempo.com/) | no readable lines | 本文の発行日・条件を確認できず | 2026-12-12 | 閲覧不可 |
| B15 | メキシコの既存値との期間・統計差を確認できず。主張には不採用 | [Tacubaya 76680 CSV](https://www.ncei.noaa.gov/data/oceans/archive/arc0216/0253808/6.6/data/0-data/Region-4-WMO-Normals-9120/Mexico/CSV/Tacubaya_76680.csv) | 引用なし | 本文の発行日・条件を確認できず | 2026-12-12 | 閲覧不可 |
| B16 | Request Denied 表示。主張には不採用 | [Rio市英語版](https://en.prefeitura.rio/rio-acontece/melhor-carnaval-de-todos-os-tempos-no-rio-mais-de-10-milhoes-de-folioes-e-alto-indice-de-aprovacao-por-turistas/) | 引用なし | 本文の発行日・条件を確認できず | 2026-12-12 | 閲覧不可 |
| B17 | 本文取得不可。主張には不採用 | [ENFEN 21掲載ページ](https://enfen.imarpe.gob.pe/download/comunicado-oficial-enfen-n-21-2026-2/) | 引用なし | 本文の発行日・条件を確認できず | 2026-12-12 | 閲覧不可 |
| B18 | 本文取得不可。主張には不採用 | [Guatemala INGUAT](https://biblioteca.inguat.gob.gt/library/images/6/66/PDTC_ANTIGUA_GUATEMALA_2019-2022-2.pdf) | 引用なし | 本文の発行日・条件を確認できず | 2026-12-12 | 閲覧不可 |
| B19 | 動的な空き枠は取得できず。主張には不採用 | [TuBoleto・空き状況](https://tuboleto.cultura.pe/disponibilidad/llaqta_machupicchu) | no readable lines | 本文の発行日・条件を確認できず | 2026-12-12 | 閲覧不可 |
| B20 | 動的画面のため申告可能時間を確認できず。主張には不採用 | [入島フォーム](https://ingresorapanui.interior.gob.cl/) | no readable lines | 本文の発行日・条件を確認できず | 2026-12-12 | 閲覧不可 |

## 既存記事に戻す情報と今回の差分

同じSHAの [content](https://github.com/YukiIkemori/latamvela/tree/64ebef8633b4342c9ff1a9419fabfdbc6c79f70f/content) 以下で11か国の registry.json 計249件を対象に重複を点検。国別の `best-time-国slug`、`festivals-and-events-国slug`、`where-to-stay-国slug`（ペルーのみ `where-to-stay-lima`）を確認した。個別記事も下記の該当箇所を照合。本メモは英語版の新規調査に限り、公開物は変更していない。比較に必要な条件を冒頭に置き、1年分の表、個別都市の見どころ一覧、宿の選定表は既存ページに任せる。

| 国・既存の関連slug | 既存の判断・重なる範囲 | 今回取り出す点・差分 |
|---|---|---|
| peru ／ lima、machu-picchu、puno-and-lake-titicaca | 2月は難しい、道閉鎖・Puno。同遺跡記事は変更・返金不可と要約 | Limaと山を分離。RM431の不可抗力例外・段階販売、RM432の道閉鎖維持を追加。既存S/163をここでは再検証済みとしない |
| chile ／ rapa-nui、puerto-natales-and-torres-del-paine、puerto-varas-and-frutillar | 島券は初回入場から10日、12遺跡、外国大人CLP 95,000、申告48時間前との記載 | T06・07、P70に起算とサイト数の差。今回価格内訳と申告時間窓を確認できず。Santiago既存の1.3 mmは一致しても1981〜2010の表。WX42の平均気温は1991〜2020で別 |
| argentina ／ mendoza、salta-and-jujuy | 収穫祭、北西部の祝日、ワインバス | T09の初期額をP69の期間料金で修正。Maimaráは日付公表済み、Tilcaraは未確認。3/4の曜日齟齬は3月にも渡す |
| brazil ／ rio-de-janeiro、salvador | 祭りの両市を推奨 | 両市の暦と券種を分ける。E07・E23・E24bで販売回と適用席を分離。通常の地下鉄運賃と終夜運転は別 |
| colombia ／ barranquilla、cartagena、tayrona、day-trips-from-cartagena | 2月のCartagena降水1 mm、国内線最安とする。Wingo BOG→MDEの根拠メモはCOP 59,900 | 1 mmはP42由来、WX06との差は観測条件。P43はCOP 89,900からで両隣月同額。全国最安・沿岸便の安値・祭り当日への拡張を外す。前日移動案は既存5泊の判断と整合 |
| mexico ／ mexico-city、day-trips-from-mexico-city | 中心高地とカリブ海岸をともに推す。既存2月5.2 mm | 今回は街歩き優先。既存TacubayaとWX07は識別数字76680が同じでも2.7 mmと差。CSVが読めず両者の同一性・期間差を保留。平均と最高最低は混ぜない |
| costa-rica ／ manuel-antonio、puerto-viejo-and-cahuita | 両岸が可能、既存Limón 228.1 mm | 同国内の乾きの度合いを示す。WX09の208.3 mmを別の系列として扱い、片方の誤りと決めない。Tamarindo専用の既存目的地slugは見当たらず、宿・季節記事へ |
| ecuador ／ quito、galapagos | 2月は暖かい海・祝日需要。11月の気候見通し | P07の12/8更新を重視。沿岸・島と高地を分ける。Ambatoで2027年の客室が埋まったという根拠はない |
| bolivia ／ la-paz、salar-de-uyuni | Uyuni鏡面・Oruro予定。Uyuniの観測2011〜15年 | 5年間を30年平年と扱わない。水量と島アクセスがトレードオフ。Oruroの出典不足を明記 |
| guatemala ／ antigua-guatemala、volcano-hikes-near-antigua | 首都2月4.2 mm、登山に向く季節と四旬節の行列 | 旧CSV未取得とWMO期間欠落を明示。CONRED禁止地点と高所の一般助言、暦と自治体交通規制を分離 |
| panama ／ panama-city、panama-canal、bocas-del-toro | 首都10.1 mm、2/6〜9のカーニバル | M16〜17とWX27で海岸差。全国火曜と各市会期を切り分け、10月地震後の開催可否は自治体確認へ |

## 隣月への索引

| 共有する時期と地域 | 引き継げる事実・ID | そのまま移せないこと |
|---|---|---|
| 1〜2月 チリ・Frutillar、Rapa Nui ／ ペルー・Puno | E17は1/27〜2/4、E02は1/30〜2/12、E01は2/2中心の例年 | 旧Puno行の1/30を公式初日にしない |
| 1〜3月 チリ・Natales | P28a・P05で工事計画。1月1〜10日は通常、3月運用は6〜7、13〜14、20〜21、26〜28。H14bが陸路手掛かり | 週末すべて同じ曜日と仮定しない。通常運航への復帰日も別確認 |
| 1〜4月 ペルー・Cusco発着 | P03の併用方式。P36・P66で道と市街遺跡の制度を分ける | 2月の保守閉鎖を3月まで自動延長しない。3/1再開も保証しない |
| 2〜3月 アルゼンチン・Mendoza | E06・T10の開幕と本公演。P69は1〜6月料金 | 3月公演を2月に含めず、Fiesta de la Cosechaの曜日を原典再照合 |
| 1〜3月 コロンビア沿岸・コスタリカ・パナマ | WX06・23・27、M16〜17。T18〜20は海況留保。T17の1/15とT21〜22の年初改定を追跡 | 旧入域料・旧城塞料金、2/1〜15のTayrona休止を隣月へ転用しない |
| 1〜3月 エクアドル海岸・島 ／ グアテマラ高地 ／ ボリビア塩原 | P07・P44の対象期間とP17の水位条件。気象表の各月は観測点・期間ごと利用可 | ENSOの地域傾向を他国の発生確率に変換しない。鏡面の再現保証なし |

## 独立検収と次の確認

最終集計は出典ID 200件（気象41、行事等33、追加資料39、交通46、宿21、本文未取得台帳20）。複数IDで同じ資料の異なる条件を分けた例を含み、資料の本数・確認済み主張数とは異なる。カレンダー16件のID突合、台帳IDの重複と参照先、表の列数を検査。

2026-12-12に執筆・集計とは別の担当が、行事5資料（E02・E06・E07・E09・E12）、気象定義と4地点（WX00・04・06・07・23）、追加5資料（P36・P05・H02・P69・E55）を再読した。別担当もE02・E07・E12・E15・T13を独立照合し、E10の法令本文を取得。全行の二重検収、英語版の編集審査、公開承認は含まない。

- **修正**　E06の「miércoles 4 de marzo」は2027年3月4日が木曜なので当該催しの曜日・日を保留。E09終幕は同じ主催者の二つの欄で確度が違い暫定。E07は第9区画を除き8月の第12区画椅子を明記。E55は海外取引の受取条件を分離。T09とP69の差を販売時期で解決し、表の通貨表記を補足した。
- **一致と留保**　WX23は気温と降水の期間が別。E12は政府PDF4頁目で年と行を確認。T13は認定額と乗客支払額を区別。P36は導入時期、P05は商業便の範囲、H02は送迎の事前連絡まで確認。Rapa Nui公園券起算の矛盾は未解消。T16のリンクは確認済みの正規URLに統一。
- **公開判断前**　Puno・Oruro・Ambato・Las Tablas・首都Panamáの主催者、ボリビア2027年休日、Rapa Nui宿の有効登録、Peruの実際の発売表と手配先、Cartagenaの新料金、Rioの外国人購入・復路、Viñaの海外受取場所を優先。特定日を売り切れ・高騰と表現するには、日別の取引条件や在庫を改めて確認する。
- **出発前**　El Niño関連の各国最新報、火山・山火事・高地道路、船の出航、臨時閉鎖、当日規制、渡航者自身の政府助言を照合。本文に原文を引用する際は当該機関の再読を前提にする。
