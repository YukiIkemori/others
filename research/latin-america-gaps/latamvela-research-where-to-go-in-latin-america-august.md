# 2027年8月のラテンアメリカ旅行先選び｜編集調査メモ

対象 `where-to-go-in-latin-america-august`（ハンドオーバー§2、第4波・月別12本の8月）。2026-12-12 UTC 調査。日本語の調査資料。掲載稿・翻訳・予約情報の確約を含まない。

## 調査範囲と使い方

- [LatamVela main 64ebef8633b4342c9ff1a9419fabfdbc6c79f70f](https://github.com/YukiIkemori/latamvela/tree/64ebef8633b4342c9ff1a9419fabfdbc6c79f70f)。GitHubで main を解決し、旧ローカル作業版 5230b588 と異なるためファイルは原則 GitHub の上記 SHA 指定で参照。AGENTS.md、CLAUDE.md、docs/english-edition-rules.md §§1–5・8–9・16、docs/expansion-2026-12.md、国別編集履歴・registry、11か国の best-time と宿ガイド、各地の記事、site/calendar.json を照合。月別対象ファイルと地域 registry は当該パスで取得できず（404）。国別 registry に同名なし。site/country-policy.json の regionPages は slug が latin-america、monthPrefix が where-to-go-in-latin-america-。納品直前も両リポジトリの main は同じSHA。
- [AsiaVela の調査方式](https://github.com/YukiIkemori/mononippon/blob/528797e93958484c011acea06305290c9d062e67/asiavela/docs/research/next-2026-11/README.md) と同版の docs/runbooks/sea-rail-briefs/research.md、docs/english-edition-rules.md §§1–5 を参考に、既存値と原典、平年と予報、年次行事と実際の休日、催事と宿泊需要を区別。月別は CLAUDE.md の latin-america に従う。§16 の Asia は旧テンプレート。planning ページに宿・食事のボックスは置かず、以下の宿は編集用照合候補。可変事実には将来の原稿で checkedOn と節の asOf が必要。
- 台帳の「確定」は記載した適用範囲に限る。法律の曜日計算、発行済みの2027年暦、過年度の公式実績、更新日不詳の現行掲示は相互に別扱い。「暫定」は例年の傾向・予定。「未確認」は読めた範囲で根拠が足りないもの。「閲覧不可」は資料の不存在を意味しない。日付と時刻は現地基準。URLのない推奨順は編集判断。検索結果の抜粋を採用しない。

## 選定結論と既存記事との境界

8月の第一群は、**遺跡の予約と高所順応ができるならペルー、旧市街中心ならキト、標高の高い行程を避けて街歩きをするならサンパウロ**。乾いた塩原が目的ならウユニを加える。8月特有の動物観察と催事は、入域許可・抽選・公式日程の制約があるため別建てにする。以下は11か国の比較で、国全体を順位付けしない。分類は編集判断。

|国・既存調査先|判定と目的地|8月に選ぶ条件、外す条件と根拠ID|既存best-timeとの照合・重複を避ける論点|宿照合ID|
|---|---|---|---|---|
|peru [季節](https://github.com/YukiIkemori/latamvela/blob/64ebef8633b4342c9ff1a9419fabfdbc6c79f70f/content/peru/en/best-time-peru.json)・[宿](https://github.com/YukiIkemori/latamvela/blob/64ebef8633b4342c9ff1a9419fabfdbc6c79f70f/content/peru/en/where-to-stay-lima.json)・[cusco](https://github.com/YukiIkemori/latamvela/blob/64ebef8633b4342c9ff1a9419fabfdbc6c79f70f/content/peru/en/cusco.json)・[machu-picchu](https://github.com/YukiIkemori/latamvela/blob/64ebef8633b4342c9ff1a9419fabfdbc6c79f70f/content/peru/en/machu-picchu.json)・[peru-trip-cost](https://github.com/YukiIkemori/latamvela/blob/64ebef8633b4342c9ff1a9419fabfdbc6c79f70f/content/peru/en/peru-trip-cost.json)|有力｜Cuscoと谷・遺跡|降水の少ない高地が主役。W01の8月5.1 mmは9月16.8 mmより小さい。低地から到着直後の登山と固定入場を重ねず、順応日と列車途絶時の予備泊を先に確保。Limaの少雨を山の晴天へ外挿しない。PE01–19・S01–02|W18の8.6 mmは既存値と一致するが参照年空欄。年次記事の降雨量の再録より、8月の限定回路・発売日・新保護区料金を優先。|H01|
|ecuador [季節](https://github.com/YukiIkemori/latamvela/blob/64ebef8633b4342c9ff1a9419fabfdbc6c79f70f/content/ecuador/en/best-time-ecuador.json)・[宿](https://github.com/YukiIkemori/latamvela/blob/64ebef8633b4342c9ff1a9419fabfdbc6c79f70f/content/ecuador/en/where-to-stay-ecuador.json)・[quito](https://github.com/YukiIkemori/latamvela/blob/64ebef8633b4342c9ff1a9419fabfdbc6c79f70f/content/ecuador/en/quito.json)・[galapagos](https://github.com/YukiIkemori/latamvela/blob/64ebef8633b4342c9ff1a9419fabfdbc6c79f70f/content/ecuador/en/galapagos.json)|有力｜Quito旧市街|W11で7月よりやや雨が多く、9月より少ない。高地の中心街を短い徒歩区間で回り、8/9の休業を日別確認。島を足すなら船酔い・受託荷物・乗継時の保安区域を先に点検。EC01–08・C11・C22・S03–04|既存27.7 mmと一致。San Cristóbalの少雨9.8 mmは穏やかな海の証明にならない。島を1拠点に絞る案を比較対象に。|H02・03|
|brazil [季節](https://github.com/YukiIkemori/latamvela/blob/64ebef8633b4342c9ff1a9419fabfdbc6c79f70f/content/brazil/en/best-time-brazil.json)・[宿](https://github.com/YukiIkemori/latamvela/blob/64ebef8633b4342c9ff1a9419fabfdbc6c79f70f/content/brazil/en/where-to-stay-brazil.json)・[sao-paulo](https://github.com/YukiIkemori/latamvela/blob/64ebef8633b4342c9ff1a9419fabfdbc6c79f70f/content/brazil/en/sao-paulo.json)・[pantanal](https://github.com/YukiIkemori/latamvela/blob/64ebef8633b4342c9ff1a9419fabfdbc6c79f70f/content/brazil/en/pantanal.json)|有力｜São Paulo。条件付きでPantanal|W22の官署平年で市街歩きと美術館を組み合わせる。雨季が11～3月の南東部に限る。湿原の野生動物目的なら別旅程。国立公園本部に入るには事前許可と船が必要。BR01–05・S05–06|既存32.3 mmをINMET発表で再確認。W03の36.3 mmとは平均しない。ロッジの観察ツアーと国立公園の入域許可を分ける。|H04・05|
|bolivia [季節](https://github.com/YukiIkemori/latamvela/blob/64ebef8633b4342c9ff1a9419fabfdbc6c79f70f/content/bolivia/en/best-time-bolivia.json)・[宿](https://github.com/YukiIkemori/latamvela/blob/64ebef8633b4342c9ff1a9419fabfdbc6c79f70f/content/bolivia/en/where-to-stay-bolivia.json)・[salar-de-uyuni](https://github.com/YukiIkemori/latamvela/blob/64ebef8633b4342c9ff1a9419fabfdbc6c79f70f/content/bolivia/en/salar-de-uyuni.json)・[la-paz](https://github.com/YukiIkemori/latamvela/blob/64ebef8633b4342c9ff1a9419fabfdbc6c79f70f/content/bolivia/en/la-paz.json)|有力・条件付き｜Salar de Uyuni|白い塩の六角形を狙う人向き。夜の冷えと高所が難点。鏡面目的は不向き。閉塞を考慮し到着直後の10:30ツアーは避ける。8/6の交通増は未立証。BO01–03・S07–08・C12・C19|既存 La Paz/Alto の8月値はW06と一致。Uyuniの最低気温としては不可。既存の日帰り島あり400 Bsは乗合・入島条件を付して再確認。|H06|
|chile [季節](https://github.com/YukiIkemori/latamvela/blob/64ebef8633b4342c9ff1a9419fabfdbc6c79f70f/content/chile/en/best-time-chile.json)・[宿](https://github.com/YukiIkemori/latamvela/blob/64ebef8633b4342c9ff1a9419fabfdbc6c79f70f/content/chile/en/where-to-stay-chile.json)・[san-pedro-de-atacama](https://github.com/YukiIkemori/latamvela/blob/64ebef8633b4342c9ff1a9419fabfdbc6c79f70f/content/chile/en/san-pedro-de-atacama.json)・[puerto-natales-and-torres-del-paine](https://github.com/YukiIkemori/latamvela/blob/64ebef8633b4342c9ff1a9419fabfdbc6c79f70f/content/chile/en/puerto-natales-and-torres-del-paine.json)|条件付き｜San Pedro de Atacama|晴天保証を避け、高度・寒さと送迎を優先。W23–24はCalama側の指標。到着日は村、El Tatioは後半に。冬のW・Oを無条件で個人縦走する案は不向き。CL01–07・C20・S09|既存の砂漠欄0.7 mmに対しCalama累積差0.9 mmは別地点・期間の比較。早朝ツアーと宿朝食の時刻が合わない。|H07|
|colombia [季節](https://github.com/YukiIkemori/latamvela/blob/64ebef8633b4342c9ff1a9419fabfdbc6c79f70f/content/colombia/en/best-time-colombia.json)・[宿](https://github.com/YukiIkemori/latamvela/blob/64ebef8633b4342c9ff1a9419fabfdbc6c79f70f/content/colombia/en/where-to-stay-colombia.json)・[medellin](https://github.com/YukiIkemori/latamvela/blob/64ebef8633b4342c9ff1a9419fabfdbc6c79f70f/content/colombia/en/medellin.json)・[tayrona](https://github.com/YukiIkemori/latamvela/blob/64ebef8633b4342c9ff1a9419fabfdbc6c79f70f/content/colombia/en/tayrona.json)|催事目的｜Medellín|月初の花祭に期待する場合のみ日程を柔軟に。W04で7月より湿り9月より少雨。雨の少なさが最優先なら第一候補から外す。8/16連休はMAMMや海岸側Tayronaの扱いが変わり得る。C05–07・C16–18・C23・CO01–04・S10–11|既存WMOのMedellin系列W19と近年基準W04で差。空港MDEとOlaya Herreraを混同せず、宿増額率へ稼働率を転用しない。|H08|
|argentina [季節](https://github.com/YukiIkemori/latamvela/blob/64ebef8633b4342c9ff1a9419fabfdbc6c79f70f/content/argentina/en/best-time-argentina.json)・[宿](https://github.com/YukiIkemori/latamvela/blob/64ebef8633b4342c9ff1a9419fabfdbc6c79f70f/content/argentina/en/where-to-stay-argentina.json)・[buenos-aires](https://github.com/YukiIkemori/latamvela/blob/64ebef8633b4342c9ff1a9419fabfdbc6c79f70f/content/argentina/en/buenos-aires.json)・[festivals-and-events-argentina](https://github.com/YukiIkemori/latamvela/blob/64ebef8633b4342c9ff1a9419fabfdbc6c79f70f/content/argentina/en/festivals-and-events-argentina.json)|文化中心の代替｜Buenos Aires|冬の街でタンゴと市場。平年W05の8月平均13.3°C、9月14.8°C。公演目当てなら変更可の宿を選び本大会日程を待つ。南部の山歩きは分ける。C02～04a・C13–15・C24・AR01・S09・S12|既存W20とW05は同じ観測点名でも30年期間が違う。8月中に競技決勝まで見られる前提は外す。|H09|
|costa-rica [季節](https://github.com/YukiIkemori/latamvela/blob/64ebef8633b4342c9ff1a9419fabfdbc6c79f70f/content/costa-rica/en/best-time-costa-rica.json)・[宿](https://github.com/YukiIkemori/latamvela/blob/64ebef8633b4342c9ff1a9419fabfdbc6c79f70f/content/costa-rica/en/where-to-stay-costa-rica.json)・[tortuguero](https://github.com/YukiIkemori/latamvela/blob/64ebef8633b4342c9ff1a9419fabfdbc6c79f70f/content/costa-rica/en/tortuguero.json)・[puerto-viejo-and-cahuita](https://github.com/YukiIkemori/latamvela/blob/64ebef8633b4342c9ff1a9419fabfdbc6c79f70f/content/costa-rica/en/puerto-viejo-and-cahuita.json)|生態観察の代替｜Tortuguero|雨を許容し夜の公認観察を目的にする。月後半に孵化の可能性。W07・16のLimónは園内値ではない。太平洋側QueposのW15も多雨。カリブ海側で乾きやすさを求めるなら比較先は9月。CR01–06・C08–10a・S13|既存Limónの315.5 mmは長い旧系列。W07と混ぜない。パレード、公共船と宿の船、観察抽選を別手続に分ける。|H10|
|panama [季節](https://github.com/YukiIkemori/latamvela/blob/64ebef8633b4342c9ff1a9419fabfdbc6c79f70f/content/panama/en/best-time-panama.json)・[宿](https://github.com/YukiIkemori/latamvela/blob/64ebef8633b4342c9ff1a9419fabfdbc6c79f70f/content/panama/en/where-to-stay-panama.json)・[panama-canal](https://github.com/YukiIkemori/latamvela/blob/64ebef8633b4342c9ff1a9419fabfdbc6c79f70f/content/panama/en/panama-canal.json)・[panama-city](https://github.com/YukiIkemori/latamvela/blob/64ebef8633b4342c9ff1a9419fabfdbc6c79f70f/content/panama/en/panama-city.json)|代替｜首都と運河|W13の首都は219.9 mm。午後の雷雨に備え屋内見学を残す。太平洋側は南方のクジラに季節性あり。BocasのW14は440.7 mmで乾いたビーチ優先には不向き。W25・PA01–03・S14・S18|既存2地点の雨量を確認。veranillo を8月の任意の予約週の好天と扱わない。海上観察は別途事業者確認が必要。|H11|
|mexico [季節](https://github.com/YukiIkemori/latamvela/blob/64ebef8633b4342c9ff1a9419fabfdbc6c79f70f/content/mexico/en/best-time-mexico.json)・[宿](https://github.com/YukiIkemori/latamvela/blob/64ebef8633b4342c9ff1a9419fabfdbc6c79f70f/content/mexico/en/where-to-stay-mexico.json)・[mexico-city](https://github.com/YukiIkemori/latamvela/blob/64ebef8633b4342c9ff1a9419fabfdbc6c79f70f/content/mexico/en/mexico-city.json)・[cancun](https://github.com/YukiIkemori/latamvela/blob/64ebef8633b4342c9ff1a9419fabfdbc6c79f70f/content/mexico/en/cancun.json)|雨天対応の代替｜Mexico City|美術館を事前予約し、屋外は入替可にする。CancúnはW17で7月より雨が増え、両岸に熱帯低気圧リスクあり。ビーチだけを目的に返金不可の行程を選ぶ月としては不向き。MX01–02・S15|Tacubayaの132.1 mmとW09の191.9 mmはWMO番号76680が同じ。期間も同じとの既存記載があり、集計元の再読まで数値比較を掲載保留。|H12|
|guatemala [季節](https://github.com/YukiIkemori/latamvela/blob/64ebef8633b4342c9ff1a9419fabfdbc6c79f70f/content/guatemala/en/best-time-guatemala.json)・[宿](https://github.com/YukiIkemori/latamvela/blob/64ebef8633b4342c9ff1a9419fabfdbc6c79f70f/content/guatemala/en/where-to-stay-guatemala.json)・[antigua-guatemala](https://github.com/YukiIkemori/latamvela/blob/64ebef8633b4342c9ff1a9419fabfdbc6c79f70f/content/guatemala/en/antigua-guatemala.json)・[lake-atitlan](https://github.com/YukiIkemori/latamvela/blob/64ebef8633b4342c9ff1a9419fabfdbc6c79f70f/content/guatemala/en/lake-atitlan.json)|根拠限定｜Antigua短期滞在|雨季。山間道路の当日乗継や好天必須の登山は不向き。変更可能な市内予定を残す。W21、W27で8月の厳密な比較材料が不足。GT01–02・S16–17・C21|既存Guatemala City 202.1 mmを保留。W21の181.6 mmは期間不明。AntiguaやTikalの定点値にせず、canícula（雨季の中休み）の週も断定不可。|H13|

### 予約を動かす順序

1. **入場方法を先に決める。** Machupicchuは2027年8～12月分のRed de Caminos Inkaが2026年12月24日09時、Llaqta単独が25日正午から（PE04、現地発表）。インカ道の遺跡訪問範囲を確認し二重購入を避ける。入場日・時刻・回路を固定してから鉄道と宿へ。PeruRailの「少なくとも3か月前」は同社列車の推奨で、遺跡の販売開始と同義ではない。発売実績や残数は確認していない。
2. **旅程に余白を入れる。** 高地へ一気に着く日には軽い行動に留める。Cusco・La Pazでは空港より低い場所で最初の1～2泊を取る方法もある（PE10）。遺跡券の通常変更は難しい。遅延・運休時に国際線を失わないよう最終日に鉄道・峠・小舟の帰着と変更不可の出発便を重ねない。
3. **祭典日程と宿泊条件を切り分ける。** 7月末～8月初めのMedellínは過年度の需要根拠あり。2027年の市公式プログラム発表までは取消可の枠を比較。月後半のBuenos Airesは公演種別と会場別配券、Limónは祝日と行進の発表をそれぞれ待つ。8/6、8/9、8/16、8/30を挟む日程は連休候補として営業と接続を点検。全市場の満室や上昇率を断定できる資料はない。
4. **船と夜間観察を個別手配。** Tortuga Lodgeは船だけでも最低2営業日前。観察枠は別で天候・抽選に依存。Galápagosでは島間船の往路・復路を別々に確認。2027年の国内線、送迎、宿、船の同条件の実売は全件未確認。料金は台帳の適用範囲でのみ使用し、総予算へ合算しない。

**宿台帳の読み方**　H01～H13は合計13施設。既存国別宿ガイドで実名がないCusco・Pantanalの2件は関連ガイドの例を追加照合。宿名ありの他11件と区別する。所在地や客室条件の「確定」は施設側の掲示に限る。全施設で2027年8月の指定日・人数・税込総額・在庫・取消条件は未検証。料金がない場合も無料と扱わない。

**安全情報**　S01～18は英国FCDOによる英国人向けの注意・勧告から関係する地域を抽出。「不要不急」は *advises against all but essential travel*。犯罪への注意と渡航勧告は区別する。全対象地域の網羅ではなく、自国の外務当局と通過地を予約前・出発直前に再読する。
## 2027年8月にかかる行事カレンダーの照合

[site/calendar.json](https://github.com/YukiIkemori/latamvela/blob/64ebef8633b4342c9ff1a9419fabfdbc6c79f70f/site/calendar.json) は2026-12-01調べ。8月と交差する12行。月単位の記載を日単位に補完しない。busy は既存の注意印で実測値ではない。全国祝日から店・施設の休業や運休を推定しない。

|既存ID・対象|既存期間|既存 status / busy|今回の検証結果と差分|
|---|---|---|---|
|peru-battle-of-junin・全国|2027-08-06|confirmed / false|法定。Batalla de Junín、8/6金。C01|
|peru-santa-rosa・全国|2027-08-30|confirmed / false|法定。8/30月。両日とも鉄道・遺跡の休業根拠なし。C01|
|argentina-tango-ba・argentina/buenos-aires|2027-08 ～ 2027-09|expected / false|期待時期のみ。本大会日程は未確認。7/18は国際予選の締切。本大会の開始日と混同不可。9月にも残す。C02–03|
|argentina-san-martin・全国|2027-08-16|confirmed / false|法定計算。記念日8/17火を直前の月曜8/16に移す。C04a|
|colombia-feria-de-las-flores・colombia/medellin|2027-08|expected / true|例年8月初旬。2027の行列日・交通規制は未確認。busy は宿率の過去例で補う。C05–06|
|colombia-battle-of-boyaca・全国|2027-08-07|confirmed / false|法定。8/7土は移動対象外。C07|
|colombia-assumption・全国|2027-08-16|confirmed / false|法定計算。8/15日から次の月曜8/16へ有給休息日を移す。C07|
|costa-rica-virgen-de-los-angeles・全国|2027-08-02|confirmed / false|法定かつTEC暦に明記。8/2月。巡礼の規制は別。C08–09|
|costa-rica-mothers-day・全国|2027-08-15|confirmed / false|法定かつTEC暦に明記。8/15日の母の日。翌日振替としない。C08–09|
|costa-rica-black-culture-day・Puerto Limón, Limón|2027-08-31|confirmed / false|分割。8/31火の祝日は確定。Limónの行進は例年の催しで2027日程は未確認。C08–10a|
|ecuador-independence-day・全国|2027-08-09|confirmed / false|政府暦で8/10火から8/9月へ移動。式典が全て9日とは言えない。C11|
|bolivia-independence-day・全国|2027-08-06|provisional / true|8/6金は記念日の見込み。DS5521は2026年限定で8/7も追加。2027特例・交通需要は未確認。C12|

チリ、ブラジル、グアテマラ、メキシコ、パナマは既存表に8月交差行がない。各地の行事がないことを意味しない。

## 気象台帳｜8月の選定に使える範囲

全行確認日 **2026-12-12 UTC**。ここでの「確定」は過去の統計値の確認のみ。2027年の出発日や特定の登山口の予報には使えない。日中の最高気温と月平均気温、月雨量と降雨確率を混同しない。7月・9月の月量も同じ観測点で載せる。高度は観測点の値で宿・市街・山頂とは別。

**W00**　[気象庁 Tokyo Climate Center・算出条件](https://www.data.jma.go.jp/tcc/tcc/products/climate/explanation/normal.html)「current base period is 1991 – 2020」「at least eight years」。気温は月平均°C、降水は月積算の平均mm。各月に使える年数が8年以上の地点で算出、全30年が揃う保証なし。以下は全て1991–2020基準・発行日記載なし。8月欄は原表の行抜粋（列区切りを整形）。

|ID|国・観測点と一次表|標高m|7月 mm|原文 月／°C／mm|9月 mm|判定・制限|
|---|---|---:|---:|---|---:|---|
|W01|[CUZCO - PERU 84686](https://ds.data.jma.go.jp/tcc/tcc/products/climate/normal/parts/NrmMonth_e.php?stn=84686)|3248|6.4|8 ／ 11.0 ／ 5.1|16.8|確定。遺跡の値には不可|
|W02|[LIMA/CALLAO - PERU 84628](https://www.data.jma.go.jp/tcc/tcc/products/climate/normal/parts/NrmMonth_e.php?stn=84628)|12|0.1|8 ／ 16.5 ／ 0.1|0.5|確定。海岸。日照は不明|
|W03|[SAO PAULO - BRAZIL 83781](https://www.data.jma.go.jp/tcc/tcc/products/climate/normal/parts/NrmMonth_e.php?stn=83781)|792|53.0|8 ／ 18.3 ／ 36.3|79.5|確定。市街の指標|
|W04|[MEDELLIN/OLAYA HERRERA - COLOMBIA 80110](https://www.data.jma.go.jp/tcc/tcc/products/climate/normal/parts/NrmMonth_e.php?stn=80110)|1490|103.8|8 ／ 23.7 ／ 122.1|170.7|確定。MDE空港と区別|
|W05|[BUENOS AIRES OBSERVATORIO - ARGENTINA 87585](https://www.data.jma.go.jp/tcc/tcc/products/climate/normal/parts/NrmMonth_e.php?stn=87585)|-|67.9|8 ／ 13.3 ／ 72.8|65.9|確定。標高欄は空白|
|W06|[LA PAZ/ALTO - BOLIVIA 85201](https://www.data.jma.go.jp/tcc/tcc/products/climate/normal/parts/NrmMonth_e.php?stn=85201)|4058|7.5|8 ／ 5.8 ／ 11.0|29.6|確定。Uyuniに転用不可|
|W07|[PUERTO LIMON - COSTA RICA 78767](https://www.data.jma.go.jp/tcc/tcc/products/climate/normal/parts/NrmMonth_e.php?stn=78767)|5|476.9|8 ／ 26.3 ／ 283.8|130.4|確定。Tortuguero園内ではない|
|W08|[JUAN SANTAMARIA INT. AIRPORT - COSTA RICA 78762](https://www.data.jma.go.jp/tcc/tcc/products/climate/normal/parts/NrmMonth_e.php?stn=78762)|-|168.4|8 ／ 22.8 ／ 221.9|333.4|確定。空港。標高欄は空白|
|W09|[MEXICO (CENTRAL), D.F. - MEXICO 76680](https://www.data.jma.go.jp/tcc/tcc/products/climate/normal/parts/NrmMonth_e.php?stn=76680)|2309|234.9|8 ／ 17.6 ／ 191.9|151.7|確定。首都のみ|
|W10|[PUDAHUEL - CHILE 85574](https://ds.data.jma.go.jp/tcc/tcc/products/climate/normal/parts/NrmMonth_e.php?stn=85574)|481|39.0|8 ／ 9.4 ／ 29.8|14.2|確定。サンティアゴ側。砂漠・公園に不可|

**WMO World Weather Information Service** の各国機関提供データ。city.stationName と climate のみ使用。8月の原文は minTemp、maxTemp、rainfall の順に抜粋。7・9月も rainfall。温度は日最低・日最高の平均°C、雨量mm。掲載月の取得日は統計期間と異なる。JSONの地点高度は未取得。期間空欄は2027年の比較数値には採らない。

|ID|国・stationName と公式データ|統計年|7月 mm|8月 抜粋（°C／°C／mm）|9月 mm|判定・制限|
|---|---|---|---:|---|---:|---|
|W11|EC [Quito Inamhi](https://worldweather.wmo.int/en/json/291_en.json)|1981–2010|21.5|9.6 ／ 22.2 ／ 27.7|68.9|確定|
|W12|EC [San Cristobal-Galapagos](https://worldweather.wmo.int/en/json/2049_en.json)|1981–2010|18.8|19.8 ／ 25.6 ／ 9.8|7.6|確定|
|W13|PA [Panama City](https://worldweather.wmo.int/en/json/1221_en.json)|1971–2000|168.5|20.9 ／ 33.9 ／ 219.9|253.9|確定|
|W14|PA [Bocas del Toro](https://worldweather.wmo.int/en/json/1245_en.json)|1971–2000|420.1|21.8 ／ 31.8 ／ 440.7|311.2|確定|
|W15|CR [Quepos](https://worldweather.wmo.int/en/json/1129_en.json)|1984–2003|444.9|22.7 ／ 30.4 ／ 468.7|544.3|確定|
|W16|CR [Limon](https://worldweather.wmo.int/en/json/1119_en.json)|気温1970–2003、雨量1941–2003|438.6|22.4 ／ 30.0 ／ 315.5|146.3|確定|
|W17|MX [Cancun](https://worldweather.wmo.int/en/json/1209_en.json)|1971–2000|57.0|24.8 ／ 33.6 ／ 109.5|224.6|確定|
|W18|PE [Cuzco](https://worldweather.wmo.int/en/json/110_en.json)|空欄|4.0|1.6 ／ 19.8 ／ 8.6|21.8|期間未確認。保留|
|W19|CO [Medellin](https://worldweather.wmo.int/en/json/159_en.json)|1971–2000|119|16.8 ／ 28.3 ／ 148|178|確定|
|W20|AR [Buenos Aires Observatorio](https://worldweather.wmo.int/en/json/294_en.json)|1981–2010|60.5|8.8 ／ 17.7 ／ 64.4|72.2|確定|
|W21|GT [Guatemala City](https://worldweather.wmo.int/en/json/906_en.json)|空欄|180.1|15.8 ／ 25.0 ／ 181.6|235.2|期間未確認。保留|

## 出典台帳と条件別判断


### 観測点と季節区分の補足

|ID|主張・適用範囲|一次資料|原文抜粋|発行・対象期間・条件|確認日 UTC|判定|
|---|---|---|---|---|---|---|
|W22|São Paulo、Mirante de Santana 8月平年32.3 mm。本文の37.2 mmは2022実測|[INMET](https://portal.inmet.gov.br/noticias/s%C3%A3o-paulo-sp-registra-frio-e-chuvas-dentro-da-normalidade-em-agosto-de-2022)|média para o mês, de 32,3 mm … Normal Climatológica/ 1991-2020|2022-09-01の8月報。地域官署の平年値を採用。W03と数値の差の理由は未解明|2026-12-12|確定|
|W23|El Loa, Calama Ad. 220002。8月の少雨の指標。7/31累積5.8 mm、8/31累積6.7 mmの差は0.9 mm（編集計算）|[DMC 累積日表](https://climatologia.meteochile.gob.cl/application/historico/datosNormales/220002)|PRECIPITACIÓN ACUMULADA … 5° Normal 1991 - 2020|1991–2020。年初からの累積値の差。San Pedro・El Tatioの現地値にしない|2026-12-12|確定|
|W24|DMC月報のCalama、8月平均気温の平年11.4°C|[DMC 2025年8月月報 p.11](https://climatologia.meteochile.gob.cl/publicaciones/boletinClimatologicoMensual/boletinClimatologicoMensual202508.pdf)|Climatología (1991-2020) … Calama 11,4 11,4 0,0|平均の実測と平年が一致。地点番号は表にない。地熱地帯の夜明けの値にしない|2026-12-12|確定|
|W25|パナマ太平洋側は5～11月雨季。特に午後の雷雨、7～8月に veranillo（短い雨の中休み）あり|[IMHPA](https://www.imhpa.gob.pa/es/regimen-pluviometrico-panama)|especialmente en horas de la tarde … Veranillo, entre julio y agosto|平年期間明記なしの季節解説。特定の週を保証しない|2026-12-12|確定|
|W26|太平洋側で明瞭な緑の季節は5月～12月半ば。カリブ側は雨の期間が長い|[ICT](https://www.visitcostarica.com/plan-your-trip/when-to-visit)|green (or wet) season (May through mid-December)|コスタリカ。通年解説、観測点なし|2026-12-12|確定|
|W27|既存記事のグアテマラ市 INSIVUMEH 1991–2020 202.1 mm は原CSVを確認できず|[NOAA所蔵 WMO 78640](https://www.nodc.noaa.gov/archive/arc0216/0253808/2.2/data/0-data/Region-4-WMO-Normals-9120/Guatemala/CSV/INSIVUMEH_78640.csv)|本文未取得|記事値の再利用不可。W21との比較不能|2026-12-12|閲覧不可|
|W28|既存記事のメキシコ市 Tacubaya 1991–2020 132.1 mm。W09と番号が同じなのに雨量が異なる|[NOAA所蔵 WMO 76680](https://www.ncei.noaa.gov/data/oceans/archive/arc0216/0253808/6.6/data/0-data/Region-4-WMO-Normals-9120/Mexico/CSV/Tacubaya_76680.csv)|本文未取得|採用判断保留。W09は読めた系列のみ示す|2026-12-12|閲覧不可|
|W29|既存のブラジル降水平年表のXLSXは読み取れず。W22で直接照合|[INMET 表](https://portal.inmet.gov.br/uploads/normais/Normal-Climatologica-PREC.xlsx)|本文未取得|1991–2020|2026-12-12|閲覧不可|


### 既存カレンダー資料

|ID|主張・適用範囲|一次資料|原文抜粋|発行・対象期間・条件|確認日 UTC|判定|
|---|---|---|---|---|---|---|
|C01|ペルー・全国祝日2日|[議会 法31788統合文 p.1](https://www.leyes.congreso.gob.pe/Documentos/2021_2026/ADLP/Texto_Consolidado/31788-TXM.pdf)|Batalla de Junín (6 de agosto) … Santa Rosa de Lima (30 de agosto)|2023-06-14付、翌15日公布。D.Leg.713 第6条の列挙、毎年|2026-12-12|確定|
|C02|BA市の8月案内。年の明記なし|[市 Agosto](https://buenosaires.gob.ar/descubrir/agosto)|18 de agosto al 2 de septiembre|年不詳。2027の根拠外|2026-12-12|暫定|
|C03|世界の公式予選の終了日。2027年の本大会開催日はここから読めない|[BA市 国際予選規則 §35](https://buenosaires.gob.ar/sites/default/files/2026-09/Bases%20y%20condiciones%20Internacionales%20-%20Tango%202027.pdf)|18 de Julio de 2027|2027年予選、規則のURLは2026-09|2026-12-12|確定|
|C04|既存の法令HTMLは取得できず。代替C04a|[アルゼンチン政府](https://www.argentina.gob.ar/normativa/nacional/ley-27399-281835/texto)|本文未取得|法27.399|2026-12-12|閲覧不可|
|C04a|移動祝日と火・水の繰上げ|[官報 法27.399 第1・6条](https://www.argentina.gob.ar/sites/default/files/ley_27399_publicada_18-10_0.pdf)|17 de agosto … martes y miércoles serán trasladados al día lunes anterior|2017-10-18。2027年の曜日を当てはめた計算|2026-12-12|確定|
|C05|MedellínのFeria de las Floresの通常期|[ProColombia](https://colombia.travel/en/medellin)|Typically held in the first weeks of August|発行日不詳。2027日程・料金は未確認|2026-12-12|暫定|
|C06|主担当は直接取得不可。独立担当はCronogramaの2027年表示を確認。日付は未確定|[Medellín市](https://www.medellin.gov.co/es/proyectos/feria-de-las-flores/)|Cronograma|2027詳細の判断保留|2026-12-12|未確認（開催日）|
|C07|コロンビア官民労働者の有給休息。移動対象に15日、7日は含まれない|[外務省 法51 第1条](https://cancilleria.gov.co/sites/default/files/Normograma/docs/ley_0051_1983.htm)|siete de agosto, quince de agosto … se trasladarán al lunes siguiente|1983-12-22、官報12/30。15日が月曜以外のとき|2026-12-12|確定|
|C08|コスタリカ。15日は支払義務あり、2・31日は同条の非義務区分|[MTSS 労働法148条 p.55](https://www.mtss.go.cr/elministerio/marco-legal/documentos/codigo_trabajo_cr.pdf)|el 15 de agosto … Los días 2 y 31 de agosto … su pago no será obligatorio|改訂版の年月未確定。個別の給与計算には使わない|2026-12-12|確定|
|C09|TECの2027暦で3日ともFeriado。学内の休業措置は区別|[TEC 2027](https://www.tec.ac.cr/vacaciones-dias-asueto-2027)|lunes, 2 de agosto … domingo, 15 de agosto … martes, 31 de agosto de 2027|2027年。行進日程の根拠外|2026-12-12|確定|
|C10|カリブ海ガイドPDFの本文が取れず|[ICT](https://www.visitcostarica.com/sites/default/files/2024-09/CARIBE_INGLES.pdf)|本文未取得|既存出典。C10a参照|2026-12-12|閲覧不可|
|C10a|Limónで月間行事を締めるパレード。記念日は毎年8/31|[ICT Caribe p.9](https://www.ict.go.cr/flipbook/guias/flip-en/GUIA_CARIBE/files/basic-html/page9.html)|The Grand Parade is the culmination of a month … August 31 of each year|発行日不明。2027年の行進開始・経路は別|2026-12-12|暫定|
|C11|エクアドルの全国休日を前日に振替|[政府2025–2030暦 p.4](https://www.produccion.gob.ec/wp-content/uploads/2026/11/Calendario-feriados-nacionales-2025-2030-1.pdf)|Martes 10 de agosto que se traslada al lunes 09 de agosto.|2027欄。Primer Grito de la Independencia|2026-12-12|確定|
|C12|ボリビア、特別の追加休日は2026だけ|[DS5521 第3条](https://intranet.mineria.gob.bo/wp-content/uploads/2026/01/DS-5521.pdf)|para la gestión 2026 … jueves 6 de agosto … viernes 7 de agosto|2026-01-13発令。2027の移動・追加日には転用不可|2026-12-12|確定（過去例）|


### 行事の差分・追加資料

|ID|主張・適用範囲|一次資料|原文抜粋|発行・対象期間・条件|確認日 UTC|判定|
|---|---|---|---|---|---|---|
|C13|タンゴ。総合日程は市概況の開始日より1日遅い。年明示の主催者を優先|[Tango BA](https://tangoba.org/festival-mundial/)|del 19 de agosto al 2 de septiembre|2026版。2027に転記しない|2026-12-12|確定（過去例）|
|C14|祭典閉幕8/30、競技決勝9/1・2 Gran Rex|[BA市](https://buenosaires.gob.ar/gcaba_historico/noticias/tango-ba-festival-y-mundial-2026-empezo-la-gran-fiesta-de-la-cultura)|El domingo 30 de agosto … el miércoles 2 se disputarán en el Gran Rex las finales|2026-08-21発表|2026-12-12|確定（過去例）|
|C15|Teatro Colón等の無料予約。正午・72時間前を併記。開始2時間前～20分前に会場受取。期限後取消|[主催者入場案内](https://tangoba.org/festival-mundial/politica-de-entradas-mundial/)|a las 12 del mediodía, 72 horas antes … hasta 20 minutos antes|2026版。全会場に適用しない。次回は主催枠ごとに再確認|2026-12-12|確定（過去例）|
|C16|Feria de las Floresは前年に7月から8月にまたがった|[Medellín市 公式行事](https://www.medellin.gov.co/es/feria-de-flores)|del 31 de julio al 9 de agosto|2026年。2027年7月末との重複可否は保留|2026-12-12|確定（過去例）|
|C17|花祭期の宿稼働率 2024年77.6%、2025年72.0%。市がCOTELCO Antioquiaを引用|[Medellín市 観光局](https://www.medellin.gov.co/es/sala-de-prensa/noticias/proyeccion-feria-de-las-flores-2026/)|77,6 % en 2024 y el 72,0 % en 2025|2026-07-22。2026年70–75%は事前予測。独立担当が本文確認、主担当は直接取得不可|2026-12-12|確定（過去例）|
|C18|第69回Desfile de Silleterosの観覧規模。45スタンドと沿道の市発表で宿泊数には使えない|[Medellín市](https://www.medellin.gov.co/es/sala-de-prensa/noticias/cada-rincon-de-medellin-volvio-a-florecer-con-una-programacion-80-publica-en-la-feria-de-las-flores/)|1.400.000 personas entre las 45 graderías y los laterales de la avenida|2026-08-10。独立担当の本文確認。主担当は取得不可|2026-12-12|確定（過去例）|
|C19|8/6はボリビアの年次の全国休日という法令前文。2027年特例は別|[官報 DS0411](https://www.gacetaoficialdebolivia.gob.bo/normas/verGratis_gob/28096)|6 de Agosto y 22 de Enero de cada año han sido declarados feriados nacionales|2010-01-27。独立担当読解。主担当の取得不可。C12と併用|2026-12-12|確定（過去資料）|
|C20|暦外。チリで8/15の列挙。2027は日曜。翌月曜への振替は未確認|[図書館 Ley 2977 第1条2号](https://www.bcn.cl/leychile/navegar?idNorma=23639&idParte=8275811)|15 de Agosto|毎年。参照条文から追加休日を推測しない|2026-12-12|確定|
|C21|暦外。グアテマラ市 Zona 2 の Feria de Jocotenango。Antiguaの予定にしない|[市公式](https://gis.muniguate.com/feriajocotenango/)|del 8 al 16 de agosto de 2026|2026年。独立担当が確認。主担当の取得不可|2026-12-12|確定（過去例）|
|C22|Quito、Verano de las Artes は前年7～9月の市内文化企画。祝休日と別|[Quito Informa](https://quitoinforma.quito.gob.ec/2026/06/22/verano-de-las-artes-con-400-eventos-el-arte-la-cultura-y-el-deporte-llegan-a-los-barrios-de-quito/)|Las actividades se realizarán en julio, agosto y septiembre.|2026-06-22。2027は日程未確認|2026-12-12|確定（過去例）|
|C23|2026の市公式日程を年月日で再確認。2027年の確定材料には使えない|[市イベント詳細](https://www.medellin.gov.co/es/eventos/feria-de-las-flores/)|Fecha de Inicio julio 31, 2026 … Fecha de finalización agosto 9, 2026|2026年開催分|2026-12-12|確定（過去例）|
|C24|アルゼンチン、8/16のSan MartínをLA総領事館も明記|[LA総領事館 休日暦](https://clang.cancilleria.gob.ar/es/dias-no-laborables-en-2027)|Lunes 16 de agosto de 2027 San Martin|2027年の同館の休業日。全国法の根拠はC04a|2026-12-12|確定|


### ペルーの入場枠・経路と高所の判断

|ID|主張・適用範囲|一次資料|原文抜粋|発行・対象期間・条件|確認日 UTC|判定|
|---|---|---|---|---|---|---|
|PE01|旧根拠。遺跡定員の季節指定と販路。下記改正を優先|[文化省 RM408 第1–3条](https://transparencia.cultura.gob.pe/sites/default/files/transparencia/2026/10/resoluciones-ministeriales/rm-408-2026-mc.pdf)|Del 19 de junio al 2 de noviembre de 2027|2026年10月。第1・2条はPE02で改正|2026-12-12|確定（旧規定）|
|PE02|Llaqtaの最大5,600人/日。6/19～11/2含む指定期間（ほか1/1～3、聖週木～日、12/29～31）。その他4,500人/日|[文化省 RM431 第3条 p.6](https://transparencia.cultura.gob.pe/sites/default/files/transparencia/2026/12/resoluciones-ministeriales/rm-431-2026-mc.pdf)|5,600 visitantes por día … 19 de junio al 2 de noviembre|2026-12改正。2027年から次の省令改正まで毎年。経路・販売形態・時間枠で配分|2026-12-12|確定|
|PE03|遺跡券は本人またはDDC登録旅行社、TuBoletoかDDC認可窓口。全額同時払・名と身分証番号を登録。日付・時刻・回路・名義限定。日付・名義の変更不可。明らかな誤記の旅券番号のみ1回訂正可|[同 15.1–15.5](https://transparencia.cultura.gob.pe/sites/default/files/transparencia/2026/12/resoluciones-ministeriales/rm-431-2026-mc.pdf)|fecha, hora, circuito y titular|未使用失効。再指定・返金は原則不可。来訪不能の不可抗力等の立証例外あり。原本証明条件を照合|2026-12-12|確定|
|PE04|2027年8～12月訪問分の先行発売。インカ道12/24 09:00、遺跡12/25 12:00。両方とも2026年。2027/1/1から最大365暦日前の連続販売|[DDC Cusco 公式日程](https://www.culturacusco.gob.pe/noticia/imagen/desde-el-15-de-diciembre-se-inicia-la-venta-de-boletos-de-ingreso-a-machupicchu-y-camino-inka-para-el-2027-segun-cronograma/)|12:00 del mediodía … 9:00 a. m. … para visitas de agosto a diciembre de 2027.|2026-12-09。現地発表時刻、時差表記なし。定員・残席・利用条件あり。連続販売開始から逆算して先行日を消さない|2026-12-12|確定|
|PE05|Red de Caminos Inka 券はTuBoleto、登録旅行社は顧客分を購入可。日付・回路・名義を限定。Anexo Dの期間内の遺跡訪問を含む。閉鎖日の販売なし|[官報 RM432 第20条](https://busquedas.elperuano.pe/dispositivo/EX/2581617-1)|incluye la visita a la Llaqta de Machupicchu … plazos del Anexo “D”|2026-12-04公示。別日・別回路の追加は要照合。添乗・人数枠の詳細未確認|2026-12-12|確定|
|PE06|繁忙期は3か月以上前の乗車券購入を推奨。列車のみのCusco～Machu Picchu往復は5～12月の一般案内|[PeruRail FAQ](https://www.perurail.com/faq/)|at least three months in advance … From April 1 to November 14 and from December 21 to December 31|発行日不明。事業者の繁忙期で遺跡の定員期間と別。義務・発売日・2027年確定便ではない|2026-12-12|確定|
|PE07|一部通年の複合便。Cusco Wanchaq発バス→OllantaytamboまたはPachar駅→列車でMachu Picchu Pueblo。遺跡まではさらに別移動|[PeruRail Bimodal](https://www.perurail.com/bimodal-service/)|Ollantaytambo or Pachar Station … Machu Picchu Pueblo|Pacharは2025-09-01から一部便。1～4月はCusco発着全便との案内。8月も券面で乗継駅を確認|2026-12-12|確定|
|PE08|同社案内で鉄道券に遺跡券は含まれない|[PeruRail](https://www.perurail.com/es/entradas-a-machu-picchu/)|Tu boleto de tren no incluye la entrada a Machu Picchu|通常鉄道券。包括商品へ広げない。文化省の販売日程を優先|2026-12-12|確定|
|PE09|【探索用】8月の雨によるインカ道1、2、3への影響と8/26再開の報道。文化省の発表原文を取得するまで本文利用を保留|[El Peruano 文化省発表](https://elperuano.pe/noticia/303167-desde-este-miercoles-26-de-agosto-se-reanuda-el-ingreso-a-las-rutas-1-2-y-3-de-caminos-inka)|Rutas 1, 2 y 3 … precipitaciones pluviales|2026-08-24。2026年の一時措置。遺跡内の回路や毎年の閉鎖と混同しない|2026-12-12|過去例（補助、一次未確認）|
|PE10|Cusco市の例は約3,350m。Cusco・La Pazでは初めに空港より低い場所に1～2泊する選択肢。高地最初の48時間は軽い運動に留める|[CDC Yellow Book](https://www.cdc.gov/yellow-book/hcp/environmental-hazards-risks/high-altitude-travel-and-altitude-illness.html)|Cusco, Peru (approximately 3,350 m … only mild exercise for the first 48 hours|2025-04-23。順応の一般論で入場条件・個人別保証ではない|2026-12-12|確定|
|PE11|自然保護区分の追加額。一般外国人18歳以上PEN 11、3～17歳5。コロンビア・エクアドル・ボリビアの外国人は18歳以上5、3～17歳3。ペルー国民・国内居住外国人・地元は18～65歳5、5～17歳3|[SERNANP 000017-2026-SERNANP/SHMPI 第1～2条](https://busquedas.elperuano.pe/dispositivo/EX/2575008-1)|Vigencia del 01/01/2027 al 31/12/2027 … S/ 11.00 … 1 día|2026-11-14発表。2027年1人1日。インカ道経由を除外。2026-11-14～12-31の当該額は全0。遺跡総額ではない|2026-12-12|確定|
|PE12|同保護区分の0ソル対象。3歳未満の外国人、認定国内退役軍人等。Cusco県在住者はDNI証明で日曜に全年齢|[同 第3～4条](https://busquedas.elperuano.pe/dispositivo/EX/2575008-1)|todos los domingos … extranjeros menores de 3 años|2026-11-14～2027-12-31。他の免除は第4条参照先の再読要。上記にない年齢・資格を推定しない|2026-12-12|確定|
|PE13|【探索用】TuBoletoで遺跡分と保護区分を一括支払とする報道。決済時は内訳で二重加算を防ぐ。単一券化の事実は一次確認まで保留|[El Peruano 発表報道](https://elperuano.pe/noticia/310269--machu-picchu-unifican-el-pago-de-ingreso-para-mejorar-la-experiencia-turistica)|una sola compra y contar con un único boleto de ingreso|2026-12-03発表報道、2027-01-01から。公式報道を補助利用、料金の根拠はPE11。先行決済での表示・最終総額は未確認|2026-12-12|未確認（一次資料）|
|PE14|広報原ページに到達できず。遺跡単独総額もここから引用不可|[DDC Cusco 支払案内](https://www.culturacusco.gob.pe/noticia/imagen/ministerio-de-cultura-y-sernanp-unifican-el-pago-por-ingreso-a-machupicchu-para-mejorar-la-experiencia-y-los-servicios-al-visitante/)|本文未取得|PE11–13を優先|2026-12-12|閲覧不可|
|PE15|繁忙期限定の1-C Inti Punku、1-D Puente Inca、3-C Gran Caverna、3-D Huchuypicchu。2-A・2-Bとは別枠|[文化省 RM431 15.6](https://transparencia.cultura.gob.pe/sites/default/files/transparencia/2026/12/resoluciones-ministeriales/rm-431-2026-mc.pdf)|Puente Inca (Temporada alta)|2027年8月。実際の空き・開放状況に従う|2026-12-12|確定|
|PE16|2027改正。1-C往復約2時間、1-D往復約1時間。3-Cの追加経路への入場は10時まで、帰路に着く期限12時。該当券・体調・入退場登録、指定の定員と時間枠が前提|[文化省 RM407 第1–3条](https://transparencia.cultura.gob.pe/sites/default/files/transparencia/2026/10/resoluciones-ministeriales/rm-407-2026-mc.pdf)|12.2.5 Ruta Alterna 3-C: Gran Caverna … el ingreso es hasta las 10:00 horas|2027-01-01発効。遺跡全体の最終入場時刻には使わない|2026-12-12|確定|
|PE17|保護区入域料の制度開始と協定・オンライン及び対面販売の準備を確認。単一決済画面の挙動までは裏付けない|[官報 SERNANP](https://busquedas.elperuano.pe/dispositivo/EX/2574829-1)|prototipos de venta de boletos en las modalidades virtual y presencial|2026-11-12付、13日公布。具体額は翌日のPE11|2026-12-12|確定|
|PE18|雨によるインカ道休止告知。原文未取得|[文化省](https://www.gob.pe/institucion/cultura/noticias/1431926-ministerio-de-cultura-suspende-temporalmente-el-acceso-a-la-red-de-caminos-inka-de-machupicchu-por-intensas-lluvias)|本文未取得|2026年8月の探索先。PE09を本文利用しない|2026-12-12|閲覧不可|
|PE19|再開の原告知。検索結果から本文を開けず|[DDC Cusco](https://www.culturacusco.gob.pe/noticia/otras-noticias-importantes/desde-el-26-de-agosto-se-reanuda-el-ingreso-a-las-rutas-1-2-y-3-de-la-red-de-caminos-inka/)|本文未取得|2026年8月。PE09参照|2026-12-12|閲覧不可|


### エクアドルとボリビア

|ID|主張・適用範囲|一次資料|原文抜粋|発行・対象期間・条件|確認日 UTC|判定|
|---|---|---|---|---|---|---|
|EC01|Quito市約2,850m。空港Mariscal Sucre（UIO）はTababela、認可タクシー等がある|[Quito Turismo](https://visitquito.ec/es/como-llegar-a-quito-guia-completa-para-tu-proximo-viaje/)|Aproximadamente 2.850 metros … ubicado en Tababela|市の案内。空港と市街を区別。W11の観測標高ではない|2026-12-12|確定|
|EC02|UIO到着→市内ホテルの貸切送迎。約45～60分。1台$35から、セダン最大3人|[Ruta Shuttle](https://rutashuttle.com/quito/quito-airport-transfer/)|Quito Airport (UIO) … From, per vehicle$35|発行日不明。現地米ドルとして読むが当該ページは$表記のみ。片道、車種・日で変動、正確な見積り未取得|2026-12-12|確定|
|EC03|Metroの通常運賃 USD 0.45、駅で紙QR可。San FranciscoからLa Ronda・Plaza Grandeへ徒歩。日祝07～22時の記載|[Quito Turismo](https://visitquito.ec/es/como-moverte-en-quito-metro-buses-taxis-y-apps/)|Tarifa estándar … USD 0,45 … Código QR físico|日付特定せず。学校・高齢・障害等の割引は別。催事延長あり得る。8/9の特別ダイヤは未確認|2026-12-12|確定|
|EC04|TelefériQoは18か月から。18歳以上の成人はエクアドル身分証提示で$5.25、提示なし$9。休日も同率|[運営FAQ](https://teleferico.com.ec/preguntas-frecuentes/)|Presentando la cédula ecuatoriana … Adultos $5.25 … Adultos $9.00|日付不明。US$表記相当の1人料金で往復の明示は未確認。高齢・障害・未成年は別。国籍だけで割引判断不可|2026-12-12|確定|
|EC05|Galápagosは6～12月に風が強まり低温優勢。降雨が少なくても海況は別|[Charles Darwin Foundation](https://datazone.darwinfoundation.org/en/climate/)|From June to December, the winds strengthen and cooler temperatures dominate|日付不明。気候の解説。特定の海水温・出航は未確認|2026-12-12|確定|
|EC06|島間定期船。7～12月は波が強く所要目安2～3時間。1人1経路USD 30の掲示。Santa Cruz→San Cristóbal 13:45発16:00着、逆は07:00発09:30着|[国立公園 島間交通](https://galapagos.gob.ec/transporte-entre-islas-pobladas/)|de julio a diciembre … más fuerte el oleaje … por persona y por ruta|更新日不明。許可時間で2027年の運行・実売ではない。Floreana往復のみ火木の注。小舟・埠頭費等の込みを保証しない|2026-12-12|確定|
|EC07|保全料は一般非居住外国人12歳超USD 200／12歳未満100。指定CAN・MERCOSUR国籍100／50。エクアドル国民・国内居住外国人30／15、同65歳超・CONADIS手帳所持者15。国内校在籍の非居住外国学生50|[国立公園 料金表](https://galapagos.gob.ec/tributo-de-ingreso/)|Turistas extranjeros mayores de 12 años … US $200|州への入域1回1人当り。一般乗継・年齢境界は下記。2027改定の有無は要再読|2026-12-12|確定|
|EC08|2歳未満・CGREGの当日有効なtranseúnte資格者は免除。一般の乗継とは別。満2歳・満12歳は原文で区分不明。対象国列挙はBolivia、Colombia、Ecuador、Perú、Argentina、Brasil、Paraguay、Uruguay。チリ及び資格停止中のベネズエラは優遇外|[Registro Oficial 240 pp.17–19,24–25](https://esacc.corteconstitucional.gob.ec/storage/api/v1/10_DWL_FL/eyJjYXJwZXRhIjoicm8iLCJ1dWlkIjoiMzA4MzdiZGEtZTdiOS00N2Q4LTllY2MtZmIzYjBhYmZkYzQyLnBkZiJ9)|cada vez que ingresen a la provincia … menores de 2 años … ciudadanos de nacionalidad chilena|2026-01-27署名、03-10官報 MAE-PNG/DIR-2026-0010-RM。島間移動ごとに加算しない。TCTや港の費用とは別|2026-12-12|確定|
|BO01|Uyuni。5～11月の乾季は白い六角形、6～8月の夜は氷点下になり得るとの事業者説明。Incahuasiの表示3,656m|[Posada Rossy](https://www.rossyuyuni.com/tours/)|época seca … temperaturas bajo cero de junio a agosto|通年商品案内、観測平年ではない。雨季の鏡面を8月の売りにしない|2026-12-12|確定|
|BO02|同社日帰り乗合10:30発。島なし1人BOB 350／USD 35、島ありBOB 400／USD 40。同社固定換算。4WD・昼食・宿迎え・日帰りは当日払|[同 料金欄と脚注](https://www.rossyuyuni.com/tours/)|con Isla Incahuasi … 400 … ya incluye la entrada|2026–27掲示。一般欄に公園・島代別払ともある。島あり日帰りのみ入島料込みと明記、別掲30 Bsを重ねず契約時再照合。英語ガイド付は別商品|2026-12-12|確定|
|BO03|Todo Turismo のLa Paz発はAv. Uruguay・pasaje Kramer角の自社事務所。Uyuni発はAv. CabreraのBolivarとAv.6 de Agostoの間。所要10時間|[運行者FAQ](https://todoturismo.bo/en/trips-faq-2/)|From our offices on Av. Uruguay … Av. Cabrera … 10 hours|発行日不明。両方向で発着拠点を区別。2027日別運賃・出発時刻未確認|2026-12-12|確定|


### チリ・ブラジル・コロンビア・アルゼンチン

|ID|主張・適用範囲|一次資料|原文抜粋|発行・対象期間・条件|確認日 UTC|判定|
|---|---|---|---|---|---|---|
|CL01|Santiago→Calama（CJC）空路、Route 23でSan Pedroへ100km・1時間30分の観光局目安。冬の夜の冷え込み|[Chile Travel](https://chile.travel/en/destinations/san-pedro-de-atacama/)|100 km (1 hour 30 minutes) along Route 23 … in winter temperatures drop considerably|日付不明。便別は未確認。次の送迎事業者とは所要差あり|2026-12-12|確定|
|CL02|Transfer Pampaの通常便。空港発・町発各片道1人$17,900、往復$34,000。到着便基準21:15以上翌06:25未満は通常送迎なし。貸切は空き・確認要|[事業者 予約条件](https://transferpampa.cl/)|$17.900 … Ida y vuelta $34.000 … 21:15 y antes de las 06:25|日付不明。現地チリペソ相当（原文$でCLPコードなし）。5歳超を追加旅客とし、以下の無料扱い未確認。申請のみでは確定しない|2026-12-12|確定|
|CL03|同社空港→町の目安1時間15分。復路はSan Pedroを通常搭乗便の3時間30分前、国際線は5時間前に出発|[同 帰路](https://transferpampa.cl/)|1 hora y 15 minutos … 5 horas antes|更新日不詳。航空便出発時刻からの逆算で現地所要時間とは別|2026-12-12|確定|
|CL04|El Tatioは標高4,300m超、村から早朝にB-245未舗装路を80km・約1時間半|[Chile Travel](https://chile.travel/en/attractions/tatio-geysers/)|more than 4,300 meters … Route B-245|観光局概説。空港から村までの同頁1時間もCL01・03と不一致。乗継は送迎ごとに確認|2026-12-12|確定|
|CL05|SincroAtacamaの個別商品は04:30～11:00、4,200m超表記。低い方の閾値を最高地点としない|[事業者行程](https://sincroatacama.cl/tours/geysers-del-tatio)|04:30 a 11:00 … más de 4.200 metros|日付不明。催行日・運休・装備は出発前に確認|2026-12-12|確定|
|CL06|Torres del Paineは2026年にBase TorresとWで認定ガイド義務を9/15まで延長。Macizo Paine（O）は閉鎖、再開は評価次第|[CONAF](https://www.conaf.cl/por-condiciones-climaticas-y-estado-de-los-senderos-conaf-extiende-la-exigencia-de-guia-obligatorio-hasta-el-15-de-septiembre/)|hasta el 15 de septiembre … guías acreditados … Base Torres y “W”|2026-08-28。2027年8月の再開日・ガイド義務・宿営業を断定しない|2026-12-12|確定（過去例）|
|CL07|上記延長後の9/16からガイド義務解除の告知。全園自由化には拡大しない|[CONAF 続報](https://www.conaf.cl/conaf-no-exigira-guia-a-partir-del-16-de-septiembre-y-mantiene-medidas-de-seguridad-en-senderos/)|no exigirá guía a partir del 16 de septiembre|2026-09-14。2027年の公告優先|2026-12-12|確定（過去例）|
|BR01|GRU空港駅→13-JadeでEngenheiro Goulart、12-Safiraに接続|[Guarulhos空港](https://www.gru.com.br/pt/passageiro/como-chegar-sair/trem)|linha 13-Jade … Engenheiro Goulart|現行案内。Paraíso直通とは書かない|2026-12-12|確定|
|BR02|Metrô／CPTMのBilhete Unitário（QR）は1回BRL 5.40|[地下鉄 運賃表](https://www.metro.sp.gov.br/pt_BR/sua-viagem/bilhetes-cartoes/)|R$ 5,40 … válido para uma viagem|発行日不詳。バス込み・乗継全区間の一括料金としない|2026-12-12|確定|
|BR03|Paraísoで1-Azulと2-Verdeが接続|[地下鉄 駅案内](https://www.metro.sp.gov.br/sua-viagem/linhas-estacoes/linha-1-azul/estacao-paraiso)|Integração da Linha 1-Azul e Linha 2-Verde|現行駅情報。運休・臨時ダイヤは別|2026-12-12|確定|
|BR04|MASPは緑線Trianon-MASP。月休。火曜は全員無料、10～20時、入場19時まで。通常有料の全額券はBRL 85／人。金曜は18時以降無料枠|[MASP 来館案内](https://masp.org.br/visite)|TERÇA GRÁTIS NUBANK … INTEIRA: R$ 85,00 … O agendamento online … obrigatório|掲載時点。無料日もオンライン必須表記と窓口・推奨表記が併存。事前枠を優先。学生・教員・60歳超、10歳以下、障害者と同行者等は別。8月の臨時休館は未確認|2026-12-12|確定|
|CO01|MDE空港→Medellín San Diego、片道1人COP 20,000から。逆も運行。公称24時間15分間隔、未明は減る場合あり。所要表35分、空港発掲載例45分|[COMBUSES](https://www.combusessa.com/)|desde 20.000 COP por persona … De madrugada las salidas pueden ser menos frecuentes|日付不明。Metro Exposiciones系統は04～18時20分間隔。別系統に24時間を転用しない|2026-12-12|確定|
|CO02|Medellín市の普通タクシーの空港行き掲示COP 132,000／乗車。空港から市内の逆方向に使わない|[市 タクシー公告](https://www.medellin.gov.co/es/sala-de-prensa/noticias/desde-este-lunes-2-de-febrero-regiran-las-nuevas-tarifas-de-taxi-en-medellin/)|tarifa al aeropuerto José María Córdova de $132.000|2026-01-30発表、2026-02-02から。2027料金は未確認|2026-12-12|確定|
|CO03|MAMMは月曜と祝日後の火曜日に休館としつつ、土日祝の開館表記もある|[MAMM Visítanos](https://www.elmamm.org/visitanos/)|Todos los lunes y los martes después de festivo … cierra|更新日不詳。8/16祝月・17火の営業は当年の告知まで見込まない。売店・図書館と別|2026-12-12|確定|
|CO04|Tayronaの年次休止は2/1～15、6/1～15、10/19～11/2。8月全休の記載なし。月曜祝日を挟む連休は繁忙期扱い|[Parques Nacionales](https://www.parquesnacionales.gov.co/nuestros-parques/pnn-tayrona/)|tres periodos de cierre anual … Puentes con lunes festivo|現行案内。8/16前後は区分要確認。臨時閉鎖・窓口枠を保証しない|2026-12-12|確定|
|AR01|Ezeiza→Terminal Pellegriniのバス所要目安1時間。Aeroparque行きは別|[Tienda León](https://tiendaleon.com/)|Tiempo de viaje: 1h … Aeropuerto Ezeiza » Terminal Pellegrini|更新日不明。販促額の通貨コードと2027適用を確定できず、価格は採用保留|2026-12-12|確定|
|BR05|Pantanal Matogrossense国立公園は減水する5～9月を野生動物観察に推奨。訪問は例外的許可制、入園料なし。園本部へPorto JofreからCuiabá川を150km下るか、CorumbáからParaguai川を230km上る|[ICMBio 訪問案内](https://www.gov.br/icmbio/pt-br/assuntos/unidade-de-conservacao/unidades-de-biomas/pantanal/lista-de-ucs/parna-do-pantanal-mato-grossense/informacoes-sobre-visitacao-2013-parna-do-pantanal-matogrossense)|entre maio e setembro … Não há cobrança de ingresso, porém é necessária uma autorização prévia|更新日不明。園内に宿・飲食の支援施設なし。船・船宿・宿泊代は別。周辺ロッジ全体の規則と混同不可|2026-12-12|確定|


### メキシコ・中米

|ID|主張・適用範囲|一次資料|原文抜粋|発行・対象期間・条件|確認日 UTC|判定|
|---|---|---|---|---|---|---|
|CR01|Tortugueroのアオウミガメ（Green Sea Turtle）産卵は7～10月、孵化は8月下旬～10月という宿の季節案内|[Tortuga Lodge](https://www.tortugalodge.com/tortuguero-beach/)|nest from July to October … hatch from late August to October|年次の案内。観察保証・公園の許可日程とは別|2026-12-12|暫定|
|CR02|宿の産卵観察商品は7/1～10/31、最低7歳、約2時間。ガイド・送迎・入園込み。20時または22時の説明、抽選、強雨中止なら全額返金|[Tortuga Lodge 商品](https://www.tortugalodge.com/turtle-nesting/)|Minimum age: 7 years old … Start times are by lottery|更新日不明。概要欄は20時のみ。宿商品固有で全社共通ではない。2027実施未確認|2026-12-12|確定|
|CR03|公園案内では18～翌06時に海岸は一般閉鎖、認定ツアー・ガイドのみ。カメラ・白色光・接触禁止。公園資料は20、22、0時の記載|[ICT・SINAC 公園資料](https://es.visitcostarica.com/sites/default/files/legacy/pdf/17_PN%20Tortuguero.pdf)|Beach closed to the public … 18:00 to 06:00 … Cameras of any kind not allowed|発行年不詳のパンフ。宿商品の全時間を示さない。最新の抽選時刻・条件要確認|2026-12-12|確定|
|CR04|宿へは船か空路。乗合船はCaño Blanco発10:30の1日1回、到着の最低2営業日前予約。後発便は事前調整で15時までの発船|[Tortuga Lodge 行き方](https://www.tortugalodge.com/how-to-get-there/)|minimum of 2 business days prior to arrival … departing Caño Blanco only at 10:30am|現行宿手配のみ。La Pavonaと区別、駐車は有料。宿泊代で自動確保されない|2026-12-12|確定|
|CR05|公共動線はCariari→Pavona→公船。村の船着場から宿までの接続は別|[ICT・SINAC](https://es.visitcostarica.com/sites/default/files/legacy/pdf/17_PN%20Tortuguero.pdf)|bus to Pavona … take the public boat|パンフ発行日不明。2027の最終接続は未確認|2026-12-12|確定|
|CR06|南太平洋側の別候補。南半球のザトウクジラは7～11月、北半球は12～3月|[ICT 野生生物](https://www.visitcostarica.com/things-to-do/greatest-wildlife-spectacles)|from July to November, whales from the Southern Hemisphere|通年解説。航行・遭遇の保証なし|2026-12-12|確定|
|PA01|太平洋側のLas Perlas等。南方個体群ザトウクジラ6～7月頃から10月。北方は12～4月。観察距離・時間等の規則あり|[MiAmbiente](https://miambiente.gob.pa/ballenas-y-delfines-son-esenciales-en-la-conservacion-marina-y-el-turismo-sostenible-en-panama/)|entre junio-julio y octubre (poblaciones del sur)|2025-07-22、DM-0144-2022参照。2027の事業者・出船・料金は未確認|2026-12-12|確定|
|PA02|Tocumen空港の外部シャトルからMetroへ。T1 Puerta 2、T2 Puerta 18|[空港](https://www.tocumenaero.com/es/transporte/metro)|shuttle externo … Puerta 2 … Puerta 18|掲示日不明。送迎時刻・運賃未確認|2026-12-12|確定|
|PA03|Mirafloresの運河見学、地上階のテラスとIMAX。チケットに45分の映画含む|[運河庁](https://visitcanaldepanama.com/en/points-of-interest/miraflores-visitor-center/)|includes entrance to the IMAX Theater … Movie length: 45 minutes|発行日不詳。上映枠や船の通航時刻は当日照合。雨天の代替|2026-12-12|確定|
|GT01|グアテマラ市の空港又はZone 10・13の宿→Antiguaの宿または営業所、1.5時間目安|[ATITRANS](https://www.atitrans.net/shuttle/guatemala-city/to-antigua-gcag/)|Airport or hotel in zone 10, 13 (Depending on the selected time)|現行。時刻により乗車場所が違う。雨天の道路遅延・到着便待ちを含めない|2026-12-12|確定|
|GT02|Antigua→Panajachel、表示3時間。朝の便を選ぶ余地あり|[ATITRANS](https://www.atitrans.net/shuttle/antigua/panajachel-agp/)|Journey Duration: 3 hours|発行日不明。逆方向・2027時刻・運賃未確認。雨季の船同日接続を保証しない|2026-12-12|確定|
|MX01|Roma NorteのStanza近くでMetrobús Jardín Pushkin（3）かÁlvaro Obregón（1）を案内|[Stanza Hotel](https://stanzahotel.com/ubicacion/)|Jardín Pushkin (Línea 3) y Álvaro Obregón (Línea 1)|宿の周辺案内。空港直通とは扱わない|2026-12-12|確定|
|MX02|Coyoacán、Museo Frida Kahloは月休・現地券なし。1人一般MXN 320、学生・教員及びガイド等の証明付き60、居住証明付き国内居住者160、高齢者と6～12歳30、障害のある人と6歳未満は無料|[博物館 Visit](https://www.museofridakahlo.org.mx/visit/?lang=en)|NO IN-PERSON TICKET SALES. … General Admission: $320.00 MXN|更新日不詳。高齢者の年齢閾値不明。特別開館・休館日を日別照合。2027年8月価格は未確認|2026-12-12|確定|


### 宿の照合

|ID|主張・適用範囲|一次資料|原文抜粋|発行・対象期間・条件|確認日 UTC|判定|
|---|---|---|---|---|---|---|
|H01|Cusco。Novotel Cusco、公式表記 Calle San Augustin 239。Colonialツインは最大2名、専用浴室・Wi-Fi|[Accor](https://all.accor.com/hotel/3254/index.es.shtml)|Calle San Augustin 239 … Puede acomodar hasta 2 personas|不詳。国内宿ガイドはLimaのみでCusco実名候補なし。cusco→peru-trip-costの既存例と照合。プラン別朝食・取消は未確認|2026-12-12|確定|
|H02|Quito。La Casona de la Ronda、Calle Morales OE1-160、旧市街の歩行者街。朝食06～10時、持出し朝食は前夜申請|[宿 Welcome Kit](https://www.lacasonadelaronda.com/welcome-kit.html)|Calle Morales OE1- 160 … Box-breakfast requested the night before|不詳。既存旧市街中価格帯。全プラン朝食込み・車の玄関付けは断定しない|2026-12-12|確定|
|H03|Puerto Ayora。Hotel Mainao、Santa Cruz島のMatazarnosとIndefatigable角。Dobleの税朝食込み$159.99掲示|[宿 Tarifas](https://www.hotelmainao.com/es/tarifas/)|Doble … $159,99 (Incluye impuestos y desayunos)|既存ガイドのUSD表記と数値整合。公式表は$、対象日・1泊の明示未確認。島間船の遅れを吸収する候補|2026-12-12|確定|
|H04|São Paulo。Pousada Valparaíso、Rua Apeninos 1102。Duplo Standardはシングル2台でBRL 340、Duplo Casalはダブル1台で370。空き・期間で変動|[宿 Tarifas](https://www.pousadavalparaiso.com.br/tarifas/)|2 Camas Solteiro … R$ 340,00 … Tarifas dinâmicas|発行日不明。既存Paraíso中価格帯。1室1泊の参考。割引条件はH04a|2026-12-12|確定|
|H04a|13時～翌12時、朝食込み、前払。Pix 5%引きはFAQで2泊超、料金表で2泊以上。割引は計上しない|[宿 FAQ](https://www.pousadavalparaiso.com.br/duvidas-frequentes/)|acima de 2 diárias … inicio às 13 horas e término às 12 horas do dia seguinte|日付不明。駐車料金もFAQのBRL 25と料金表40で異なる（いずれも正午起算24時間）。駐車は別途確認|2026-12-12|確定|
|H05|Poconé。Pousada Piuval、Rodovia Transpantaneira km 10、レストラン・観察アクティビティ有|[宿 Hotel](https://pousadapiuval.com.br/hotel/)|Km 10 – Zona Rural, Poconé … Passeios de observação no Pantanal|宿ガイドに湿原の実名なし。既存pantanal記事の施設。園内やPorto Jofreの宿ではない。食事・舟の込みは未確認|2026-12-12|確定|
|H06|Uyuni。Jardines de Uyuni、Av Potosí 113、温水プール有|[宿公式](https://jardinesdeuyuni.com/)|Piscina climatizada … Av Potosí 113, Uyuni, Bolivia|不詳。既存町内上位。帰着後の町泊向き。全室暖房・受入時刻は未確認|2026-12-12|確定|
|H07|San Pedro de Atacama。Hotel Casa Algarrobo、公式Los Algarrobo 225。受付24時間、朝食07:30～10:00。CL05なら朝食に間に合わない|[宿 Hotel](https://www.casaalgarrobo.cl/hotel?lang=en)|Los Algarrobo 225 … 24 hour reception … 7:30 am to 10:00 am|不詳。既存中価格帯 Calle Algarrobos 225 と綴り差。送迎時は宿名と位置を照合。早朝弁当は未確認|2026-12-12|確定|
|H08|Medellín。574 Boutique Hotel、Transversal 6 #45–50、El Poblado、24時間受付|[宿 Contact](https://574hotel.com/contact.html)|Transversal 6 # 45–50 … Reception Open 24 hours|不詳。既存名574 Hotelと同所在地。旧掲載朝食込みや週日概算を祭礼日に転用しない|2026-12-12|確定|
|H09|Buenos Aires。Anselmo Buenos Aires, Curio Collection by Hilton、Anselmo Aieta 1069。15時入室、正午退出。取消はプランと日程次第|[Hilton](https://www.hilton.com/en/hotels/buebaqq-anselmo-buenos-aires/hotel-info/)|Anselmo Aieta 1069 … Check-in 3 pm →Check-out 12 pm|不詳。San Telmoの既存例。2027年の会場近接は未確認|2026-12-12|確定|
|H10|Tortuguero。Tortuga Lodgeは川沿い、村から船で約10分。宿手配乗合船の発地・期限はCR04|[宿 Access](https://www.tortugalodge.com/how-to-get-there/)|Tortuguero River … ten-minute boat ride|不詳。既存水路側上位。船賃・最低泊数・食事条件未確認|2026-12-12|確定|
|H11|Panama City。Bristol Panama、C. Aquilino de la Guardia。早着対応は24時間前に確定、加算あり得る|[宿 FAQ](https://www.bristolpanama.com/frequently-asked-questions)|Early check-in is confirmed 24 hours prior to your arrival|不詳。既存金融街上位。空港送迎料金未確認|2026-12-12|確定|
|H12|Mexico City。Stanza Hotel、Av. Álvaro Obregón 13、Roma Norte、無料Wi-Fi|[宿公式](https://stanzahotel.com/)|Avenida Álvaro Obregón 13 … WiFi Gratuita|不詳。既存首都の例。MX01の停留所利用。税・取消はプラン別未確認|2026-12-12|確定|
|H13|Antigua Guatemala。Hotel Las Marías、公式表記 Calle a San Bartolome Bercerra、Lotificación Las Jacarandas #7|[宿 所在地](https://hotellasmariasantigua.com/es/mapa-y-ubicacion/)|Lotificación Las Jacarandas #7 … Antigua Guatemala|不詳。既存の中心外中価格帯。ガイドはBecerra表記。送迎の戸口対応は未確認|2026-12-12|確定|
|H13a|Estándard、queen又はダブル1台のDoble掲示GTQ 520、税・朝食込み。2床では金額が違う|[宿 料金表](https://hotellasmariasantigua.com/es/precios-y-tarifas/)|Doble Q.520.00 … incluyen todos los impuestos y desayuno|日付・宿泊日数の明記不明。客室区分の参考のみ。8月の1泊総額にしない|2026-12-12|確定|


### 安全・地域限定の勧告

|ID|主張・適用範囲|一次資料|原文抜粋|発行・対象期間・条件|確認日 UTC|判定|
|---|---|---|---|---|---|---|
|S01|ペルー。抗議で鉄道も乱れ得る。Cusco市街の盗難等|[英国 FCDO Peru](https://www.gov.uk/foreign-travel-advice/peru/safety-and-security)|travel disruption, including trains … Lima, Cusco, Arequipa|英国人向け。参照節の更新年月は不明、旅行前に再照合|2026-12-12|確定（現行案内）|
|S02|ペルーVRAEMに不要不急の渡航を控える勧告。Cusco・Arequipa県内のApurímac川にも区域外部分がある|[英国 FCDO Peru 地域](https://www.gov.uk/foreign-travel-advice/peru/regional-risks)|some parts … are not within the VRAEM|英国人向け。参照節の更新年月は不明、旅行前に再照合|2026-12-12|確定（現行案内）|
|S03|Quito旧市街と交通拠点で強盗・すりに注意|[英国 FCDO Ecuador](https://www.gov.uk/foreign-travel-advice/ecuador/safety-and-security)|take care in Quito’s old town and at transport hubs|英国人向け。参照節の更新年月は不明、旅行前に再照合|2026-12-12|確定（現行案内）|
|S04|Guayas県は不要不急の渡航を控える対象。Guayaquil空港制限区域内の乗継のみ例外。島経由便は制限区域に留まれるか発券前照合|[英国 FCDO Ecuador 地域](https://www.gov.uk/foreign-travel-advice/ecuador/regional-risks)|airside transit within Guayaquil Airport in Guayas province|英国人向け。参照節の更新年月は不明、旅行前に再照合|2026-12-12|確定（現行案内）|
|S05|ブラジル。Avenida Paulista・中心街・Sé大聖堂周辺の英邦人の盗難・すり|[英国 FCDO Brazil 地域](https://www.gov.uk/foreign-travel-advice/brazil/regional-risks)|thefts or pickpocketing … Avenida Paulista|英国人向け。参照節の更新年月は不明、旅行前に再照合|2026-12-12|確定（現行案内）|
|S06|ブラジル南・南東の雨季は11～3月との案内。8月も豪雨は排除できない|[英国 FCDO Brazil](https://www.gov.uk/foreign-travel-advice/brazil/safety-and-security)|November until March in the south and south-east of Brazil|英国人向け。参照節の更新年月は不明、旅行前に再照合|2026-12-12|確定（現行案内）|
|S07|ボリビアの道路封鎖に車で突入しない。燃料不足による都市間バスへの影響|[英国 FCDO Bolivia](https://www.gov.uk/foreign-travel-advice/bolivia/safety-and-security)|Do not attempt to cross blockades … Bus services between cities may be affected|英国人向け。参照節の更新年月は不明、旅行前に再照合|2026-12-12|確定（現行案内）|
|S08|Cochabamba県Chapare（Villa Tunari及び同地域を通る4号・24号線含む）は不要不急の渡航を控える対象。Uyuniと混同しない|[英国 FCDO Bolivia 地域](https://www.gov.uk/foreign-travel-advice/bolivia/regional-risks)|includes Villa Tunari and highway routes 4 and 24|英国人向け。参照節の更新年月は不明、旅行前に再照合|2026-12-12|確定（現行案内）|
|S09|チリ・アルゼンチン高所国境は6～9月、冬季の一時閉鎖あり。Santiago～MendozaのLos Libertadoresを含む|[英国 FCDO Chile](https://www.gov.uk/foreign-travel-advice/chile/safety-and-security)|Between June and September … including the main Los Libertadores crossing|英国人向け。参照節の更新年月は不明、旅行前に再照合|2026-12-12|確定（現行案内）|
|S10|Medellín等の市街ではすり・強盗に注意|[英国 FCDO Colombia](https://www.gov.uk/foreign-travel-advice/colombia/safety-and-security)|Pickpocketing, mugging and armed robbery … Bogotá, Medellín, Cali|英国人向け。参照節の更新年月は不明、旅行前に再照合|2026-12-12|確定（現行案内）|
|S11|Antioquia県内のUrabá・Bajo Caucaは不要不急の渡航を控える対象。県全体やMedellín市への一律勧告ではない|[英国 FCDO Colombia 地域](https://www.gov.uk/foreign-travel-advice/colombia/regional-risks)|the Urabá and Bajo Cauca regions of Antioquia Department|英国人向け。参照節の更新年月は不明、旅行前に再照合|2026-12-12|確定（現行案内）|
|S12|Buenos AiresのSan Telmo市場周辺等で特に警戒。抗議による市内出入りの主要道の封鎖も|[英国 FCDO Argentina](https://www.gov.uk/foreign-travel-advice/argentina/safety-and-security)|San Telmo Market and general area of San Telmo|英国人向け。参照節の更新年月は不明、旅行前に再照合|2026-12-12|確定（現行案内）|
|S13|Tortugueroで小舟の事故例。経験ある業者を使う。雨季は陸路にも土砂崩れ|[英国 FCDO Costa Rica](https://www.gov.uk/foreign-travel-advice/costa-rica/safety-and-security)|incidents involving small boats in the Tortuguero area|英国人向け。参照節の更新年月は不明、旅行前に再照合|2026-12-12|確定（現行案内）|
|S14|パナマ。6～11月の大西洋ハリケーン季の間接的な豪雨、急な洪水・地滑り|[英国 FCDO Panama](https://www.gov.uk/foreign-travel-advice/panama/safety-and-security)|There may be flash floods and landslides|英国人向け。参照節の更新年月は不明、旅行前に再照合|2026-12-12|確定（現行案内）|
|S15|メキシコは通常6～11月に両岸で熱帯低気圧と交通障害に注意。都市のデモも避ける|[英国 FCDO Mexico](https://www.gov.uk/foreign-travel-advice/mexico/safety-and-security)|can affect the Pacific and Atlantic coasts … including transport networks|英国人向け。参照節の更新年月は不明、旅行前に再照合|2026-12-12|確定（現行案内）|
|S16|グアテマラの雨季は通常5～11月。洪水・土砂崩れ。高地の道路も影響を受け得る|[英国 FCDO Guatemala](https://www.gov.uk/foreign-travel-advice/guatemala/safety-and-security)|normally runs from May to November … flooding and landslides|英国人向け。参照節の更新年月は不明、旅行前に再照合|2026-12-12|確定（現行案内）|
|S17|メキシコ国境の太平洋岸からGracias a Dios越境点を含む区間5km以内、Huehuetenango県Santa Ana Huista・San Antonio Huista・La Democraciaは不要不急の渡航を控える対象|[英国 FCDO Guatemala 地域](https://www.gov.uk/foreign-travel-advice/guatemala/regional-risks)|within 5km of the Mexican border … including the Gracias a Dios crossing|英国人向け。参照節の更新年月は不明、旅行前に再照合|2026-12-12|確定（現行案内）|
|S18|パナマのPunta Carreto・Yaviza・Punta Piñaを結ぶ線より東側は組織ツアーと地元警察等への周知を求める。首都や全沿岸と区別|[英国 FCDO Panama 地域](https://www.gov.uk/foreign-travel-advice/panama/regional-risks)|to the east of this line in an organised group|英国人向け。参照節の更新年月は不明、旅行前に再照合|2026-12-12|確定（現行案内）|

## 独立検収と訂正記録

2026-12-12 UTC。主担当が執筆用の確認候補を抽出し、別の2担当が元データ・一次本文を再読。以下は調査メモに反映した訂正で、既存の記事とカレンダーには手を加えていない。

|検収範囲|再読時に見つかった問題|最終処理|
|---|---|---|
|担当A・暦|12行を別抽出。confirmed 9、expected 2、provisional 1、busy 2。祝日と催事が同じ行にあった|C08–10aの8/31祝日と行進を分割。8/17火→前月曜と8/15日→翌月曜をC04a・C07で区別。BO 8/7の追加を翌年へ持ち越さない|
|担当A・催事|BAの市ページ8/18と主催者の前年初日8/19が不一致。Medellínの2027表示は日別予定を示さない|C02–03・13–15で予選、本祭、決勝を別記。花祭の過去稼働率と予測を分離。C06・17–19・21は担当Aの直接読解に依拠。主担当側取得状況も記録|
|担当B・気象|JMA表で地点ごとに見出し行数が異なる|行番号でなく月番号8を再照合。W03～07・09の6点で気温、雨量、標高、期間が一致。W05の標高を補完せず|
|担当B・ペルー|既存のRM408の後にRM431・432が出た。発売時期と人数上限が別。追加保護区分を遺跡総額と誤読し得る|PE01～08・11～17を両者が再読。2027年以降の年次上限と2026年内の発売日を修正。Red de Caminos Inkaの除外と対象国別区分を明記。3か月は列車の推奨のみ|
|担当B・交通とホテル|CL02の深夜条件、CO01の公称所要と例示便、H04の割引開始の違い|21:15は対象、06:25は対象外。35分固定の接続は不可。Pix割引と駐車料は推算から外した|
|担当B・Galápagos|一般外国人の価格を全員・各島に広げる危険。年齢の不連続|EC07–08で国籍、居住、学生、資格、入域単位を細分。2歳ちょうどと12歳ちょうどは未確認|

### 7月・9月担当と共用可能な索引

|地域・有効期|共用可|共用不可|
|---|---|---|
|ペルー・Machupicchu、2027/6/19～11/2|PE02・04・11・15。7月訪問分の発売は2026/12/23インカ道・12/24遺跡。8～12月訪問分は各翌日|列車の空席、国籍・年齢区分の異なる価格|
|チリ・アンデス国境、6～9月|S09、冬季閉鎖の可能性。南部の過年度条件はCL06–07|2027のO再開、ガイド免除開始日|
|エクアドル・Galápagos、7～12月|EC05–08、波の季節差・移動の向き・州入域単位|島全体の水温、欠航率|
|アルゼンチン・Buenos Aires、8～9月|C03・13～15。前年は競技決勝が9月|次年の販売・公演日|
|コロンビア・Medellín、7月末～8月|C16～18・23。2026は両月にまたがる|毎年7月開始、2027年宿泊単価|
|ボリビア・Uyuni、5～11月|BO01–03。乾く塩原、6～8月の冷え|9月の氷点下予報、隣国峠の営業|
|ブラジル・Pantanal国立公園、5～9月|BR05。減水期・事前許可|周辺ロッジでの遭遇率、園内への自由入場|
|中米・カリブ海側と太平洋側|CR01–06、PA01。Tortuguero産卵7～10月、南太平洋側の回遊季は国別に参照|天候、孵化日、出船確約|
|各比較地点|W01～21の7・8・9月降水量。同一系列内の月差を使う|異なる集計地点・期間の混成、2027年予報|

### 再確認の優先順と限界

- **販売開始時**　PE04のTuBoletoで入場日ごとに選べる経路・時刻、観光資格と証明、保護区分を含む支払額を照合する。購入は行っていない。PE13・09は公的な報道でも手掛かり止まり。インカ道のガイド比率、許可数、各バスの2027運賃も未確認。
- **主催発表時**　MedellínのDesfile de Silleteros、Tango BAの本大会・配券、LimónのGrand Parade、Quitoの夏企画、Boliviaの特別休日について、該当年の主催告知へ差替え。取得できないページを根拠に「未発表」と断定しない。過去例の集客を国全体の混雑・ホテル値上がりに広げない。
- **比較表の採用前**　W27–28、W18・21は年次が読める定点統計を探し直す。Uyuni塩原、San Pedroの村、Tortuguero園内は現地の長期定点値が不足。参照点と営業者の季節説明を分ける。WMOは公開データの気候欄、DMCは月報・累積表、法令は条文・PDFを照合。ローカル取得補助は通信経路の制限があり、公式公開ページのWeb本文・表抽出に切り替えた。アクセス制限の回避は行っていない。
- **予約直前・出発直前**　保護区と鉄道の臨時閉鎖、峠の路況、欠航・雨天取消、祭典交通規制、各国安全情報を再確認。ホテル各社へ連絡せず、予約・決済・販売枠の確保なし。実売と未確定行事を補うまで、価格優位、予約の最終期限、目的地の安全保証を掲載しない。

