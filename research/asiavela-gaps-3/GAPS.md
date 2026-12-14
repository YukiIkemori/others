# AsiaVela 未整備ガイド調査 第3弾

2026-12-14。対象は既存49か国と4地域ハブ。調査専用。記事作成・翻訳・公開は対象外。
 優先度内訳：A28, B161, C67。
## 照合対象と優先度

- mononippon の main `82f48ccfc6962c633425c226d7c39545bbb441fc`：49の国別 registry と3地域 registry、公開・drafted を同じく既存扱い。
- 対象時点の公開中 `claude/gap-*` PR #674, #675, #676, #677, #678, #679, #680, #681, #688, #690, #691 の新規74行も含めた（合計1,397の固有registry行）。
- others の既定ブランチ `claude/wifi-diagnosis-speedup-v7cd0c`：既存調査117本を実ファイル・別名で照合。月別12本と地域ハブは既存資料扱い。草稿26本のファクト更新は「新規記事」には数えない。
- 都市は国別ガイドや既存目的地の宿エリア説明と区別。独立した予約判断が未確定のものはC。観光局の掲載または宿泊統計は初訪問者の比率と同義ではない。
- A＝先行または指定のファクト更新、B＝調査対象、C＝重複解消・需要・安全を追加確認するまでパック対象外。既存の別名・短い同等ルートは注記。全案とも旅程の安全確認はこれから。

## asia

### japan

| Missing guide | Slug | Kind | Why it matters | Priority |
|---|---|---|---|---|
| where to stay japan | where-to-stay-japan | where-to-stay | 複数都市の宿泊配分と空港・駅からの移動 | B |

- 別名 `payments-japan` は money に既存扱い。
- No additional must-have destination: primary Golden Route and already broad regional coverage; don't inflate with Golden Route day trips.

拠点選定の一次資料: [出典1](https://www.japan.travel/en/faq/) / [出典2](https://www.mlit.go.jp/kankocho/news02_00090.html)

### south-korea

| Missing guide | Slug | Kind | Why it matters | Priority |
|---|---|---|---|---|
| Jeju Island day trips | day-trips-from-jeju-city | day-trips | Jeju Islandを拠点に、始発・最終便で往復できる近郊候補を比較。 | B |
| Jeju Island lodging | where-to-stay-jeju | where-to-stay | Jeju Islandで複数泊する場合の地区・駅／空港アクセス・宿の選択。既存記事の地区説明と差別化を要確認。 | C |

- Jeju City, Seogwipo and the east coast are alternatives within Jeju, not three more national city entries. Existing jeju explains all three; a stay-specific matrix only if genuinely deeper. Island day trips could use Jeju City separately from Seogwipo’s circuit; no new destination slug.

拠点選定の一次資料: [出典1](https://english.visitkorea.or.kr/svc/contents/contentsView.do?dataSetId=12&menuSn=745&vcontsId=1595359)

### taiwan

| Missing guide | Slug | Kind | Why it matters | Priority |
|---|---|---|---|---|
| Kaohsiung day trips | day-trips-from-kaohsiung | day-trips | Kaohsiungを拠点に、始発・最終便で往復できる近郊候補を比較。 | B |
| Tainan day trips | day-trips-from-tainan | day-trips | Tainanを拠点に、始発・最終便で往復できる近郊候補を比較。 | B |
| Kaohsiung lodging | where-to-stay-kaohsiung | where-to-stay | Kaohsiungで複数泊する場合の地区・駅／空港アクセス・宿の選択。 | B |
| Tainan lodging | where-to-stay-tainan | where-to-stay | Tainanで複数泊する場合の地区・駅／空港アクセス・宿の選択。 | B |
| where to stay taiwan | where-to-stay-taiwan | where-to-stay | 複数都市の宿泊配分と空港・駅からの移動 | B |

- Southbound bookable bases with distinct historical district vs harbour/transit decisions. Taichung is a valid alternate already present. taroko-gorge explicitly covers two Hualien nights and three lodging areas; no new Hualien destination. Recheck actual day-trip routes, tourism survey not readable.

拠点選定の一次資料: [出典1](https://eng.taiwan.net.tw/m1.aspx?sNo=0029003) / [出典2](https://eng.taiwan.net.tw/) / [出典3](https://admin.taiwan.net.tw/upload/contentFile/auser/b/annual_2025_htm/travel-market/taiwan.html)

### china

| Missing guide | Slug | Kind | Why it matters | Priority |
|---|---|---|---|---|
| Xi’an day trips | day-trips-from-xian | day-trips | Xi’anを拠点に、始発・最終便で往復できる近郊候補を比較。 | B |
| guangzhou | guangzhou | destination | Independent Guangzhou city multi-night route via Baiyun and intercity rail; accommodation area, heritage/river and Lingnan food. Distinct from Hong Kong/Macau. | B |
| Xi’an lodging | where-to-stay-xian | where-to-stay | Xi’anで複数泊する場合の地区・駅／空港アクセス・宿の選択。既存記事の地区説明と差別化を要確認。 | C |

- 別名 `china-food` は food に既存扱い。
- 別名 `payments-and-apps-china` は money に既存扱い。
- Xi’an is covered (two nights inside city wall) in where-to-stay-china; own lodging only if adding comparison and three hotels per meaningful district. Chengdu alternate existing. Guangzhou is a distinct missing overnight base, not Hong Kong/Macau or an extension of Beijing-Shanghai, even though not one of the initial three city-practical pairs.

拠点選定の一次資料: [出典1](https://english.beijing.gov.cn/travellinginbeijing/quickguideontravelservices/index.html) / [出典2](https://english.shanghai.gov.cn/en-TravelinShanghai/index.html) / [出典3](https://en.xa.gov.cn/MediaCenter/News/1691691335260164098.html) / [出典4](https://wglj.gz.gov.cn/xxgk/qt/tjsj/content/post_11131703.html)

### hong-kong

| Missing guide | Slug | Kind | Why it matters | Priority |
|---|---|---|---|---|
| 欠落なし | — | — | 現行範囲に重複しない新規項目なし | — |

- 7日枠は既存の `hong-kong-and-macau-7-days` を利用。国全体を回る別版とは区別する。
- 7日は香港・マカオの既存周遊で充足。10・14日の香港単独版は不要。
- City-market exception: Hong Kong Island and Kowloon neighborhoods are lodging alternatives, not separate city guides; Lantau and Sai Kung already destination/excursion content.

拠点選定の一次資料: [出典1](https://www.discoverhongkong.com/eng/place-to-go/travel.guide-tsim-sha-tsui-promenade.html)

### macau

| Missing guide | Slug | Kind | Why it matters | Priority |
|---|---|---|---|---|
| 欠落なし | — | — | 現行範囲に重複しない新規項目なし | — |

- 別名 `macau-food` は food に既存扱い。
- 2日版があり、単独の7・10・14日版は不要。
- City-market exception: peninsula vs Taipa/Cotai/Coloane are hotel areas; not distinct initial city or a stand-alone day trip volume. Existing historic centre and Taipa/Coloane. Hong Kong–Macao 7 days elsewhere is not an independent 7-day Macao trip.

拠点選定の一次資料: [出典1](https://www.macaotourism.gov.mo/en/accommodation/)

### mongolia

| Missing guide | Slug | Kind | Why it matters | Priority |
|---|---|---|---|---|
| Ulaanbaatar day trips | day-trips-from-ulaanbaatar | day-trips | Ulaanbaatarを拠点に、始発・最終便で往復できる近郊候補を比較。 | B |
| where to stay mongolia | where-to-stay-mongolia | where-to-stay | 複数都市の宿泊配分と空港・駅からの移動 | B |

- 別名 `mongolia-food` は food に既存扱い。
- Only major urban base of interest. Kharkhorin, Hövsgöl and Gobi are existing multi-night touring regions, not more urban stay guides. Day trip choices from Ulaanbaatar can cover near outings, not imply the Gobi or Hövsgöl in a day. No new must-have base.

拠点選定の一次資料: [出典1](https://mrt.gov.mn/up/news/InvestmentForum/3-1MRTD-Transport_eng-2023%20-_Final.pdf#page=17) / [出典2](https://orkhonvalley.gov.mn/orkhonvalley-tourism)

### thailand

| Missing guide | Slug | Kind | Why it matters | Priority |
|---|---|---|---|---|
| Phuket day trips | day-trips-from-phuket | day-trips | Phuketを拠点に、始発・最終便で往復できる近郊候補を比較。 | B |
| where to stay thailand | where-to-stay-thailand | where-to-stay | 複数都市の宿泊配分と空港・駅からの移動 | B |

- 別名 `safety-thailand` は health-and-safety に既存扱い。
- 14日枠は既存の `thailand-2-weeks` を利用。国全体を回る別版とは区別する。
- Phuket stay is a province/island guide, not Phuket Old Town only; a Phuket-based day trip guide is the practical gap. Existing Krabi and Koh Samui are separate booked bases but not additional first-pass city pairs.

拠点選定の一次資料: [出典1](https://www.tourismthailand.org/destinations/city/bangkok) / [出典2](https://www.tourismthailand.org/Destinations/Provinces/Chiang-Mai/101) / [出典3](https://www.tourismthailand.org/Destinations/Provinces/Phuket/219)

### vietnam

| Missing guide | Slug | Kind | Why it matters | Priority |
|---|---|---|---|---|
| Da Nang day trips | day-trips-from-da-nang | day-trips | Da Nangを拠点に、始発・最終便で往復できる近郊候補を比較。 | B |
| Da Nang lodging | where-to-stay-da-nang | where-to-stay | Da Nangで複数泊する場合の地区・駅／空港アクセス・宿の選択。 | B |

- 別名 `health-vietnam` は health-and-safety に既存扱い。
- Central coast choice is Da Nang city/beach vs separate Hoi An (already destination); they must not be used as interchangeable slugs. Hoi An is alternate city practical priority depending previous research. No new standalone base from nearby excursions.

拠点選定の一次資料: [出典1](https://vietnam.travel/plan-your-trip/recommended-trip/vietnam-highlights/) / [出典2](https://vietnam.travel/things-to-do/must-visit-places-in-da-nang/)

### cambodia

| Missing guide | Slug | Kind | Why it matters | Priority |
|---|---|---|---|---|
| Kampot day trips | day-trips-from-kampot | day-trips | Kampotを拠点に、始発・最終便で往復できる近郊候補を比較。 | B |
| Phnom Penh day trips | day-trips-from-phnom-penh | day-trips | Phnom Penhを拠点に、始発・最終便で往復できる近郊候補を比較。 | B |
| cambodia 14 days | cambodia-14-days | itinerary | 14日で泊地・日数・空港と移動手段を決める地図付きモデルコース | B |
| Kampot lodging | where-to-stay-kampot | where-to-stay | Kampotで複数泊する場合の地区・駅／空港アクセス・宿の選択。既存記事の地区説明と差別化を要確認。 | C |
| Phnom Penh lodging | where-to-stay-phnom-penh | where-to-stay | Phnom Penhで複数泊する場合の地区・駅／空港アクセス・宿の選択。既存記事の地区説明と差別化を要確認。 | C |

- Country stay already compares Phnom Penh river/central and Kampot/Kep; distinct city accommodation only if deeper. Kampot lower priority than the two primary gateways. Battambang and islands already separate destination bases. Ministry statistics shell exposed no city room nights for verification.

拠点選定の一次資料: [出典1](https://apsaraauthority.gov.kh/our-work/tourism-info/) / [出典2](https://visitcambodia.info/map/?lang=en) / [出典3](https://tourism.gov.kh/statistics-v2)

### laos

| Missing guide | Slug | Kind | Why it matters | Priority |
|---|---|---|---|---|
| Luang Prabang day trips | day-trips-from-luang-prabang | day-trips | Luang Prabangを拠点に、始発・最終便で往復できる近郊候補を比較。 | B |
| Vang Vieng day trips | day-trips-from-vang-vieng | day-trips | Vang Viengを拠点に、始発・最終便で往復できる近郊候補を比較。 | B |
| Vientiane day trips | day-trips-from-vientiane | day-trips | Vientianeを拠点に、始発・最終便で往復できる近郊候補を比較。 | B |
| si phan don | si-phan-don | destination | Compare Don Det vs Don Khon nights and ferry approaches, independent of Pakse and Bolaven. | B |
| laos 14 days | laos-14-days | itinerary | 14日で泊地・日数・空港と移動手段を決める地図付きモデルコース | B |
| Luang Prabang lodging | where-to-stay-luang-prabang | where-to-stay | Luang Prabangで複数泊する場合の地区・駅／空港アクセス・宿の選択。既存記事の地区説明と差別化を要確認。 | C |
| Vang Vieng lodging | where-to-stay-vang-vieng | where-to-stay | Vang Viengで複数泊する場合の地区・駅／空港アクセス・宿の選択。既存記事の地区説明と差別化を要確認。 | C |
| Vientiane lodging | where-to-stay-vientiane | where-to-stay | Vientianeで複数泊する場合の地区・駅／空港アクセス・宿の選択。既存記事の地区説明と差別化を要確認。 | C |

- National stay guide may cover the three; tier practical packages by verified incremental value, not just aliases. Si Phan Don is a distinct southern overnight stop, not a Pakse/Bolaven day trip for this crosswalk.

拠点選定の一次資料: [出典1](https://www.tourismlaos.org/2024/05/03/unlocking-laos-adventures-await-in-vang-vieng-luang-prabang/) / [出典2](https://www.tourismlaos.org/2023/08/28/4000-islands-in-southern-lao-pdr/) / [出典3](https://www.tourismlaos.org/2024/01/04/don-det-emerges-as-a-tranquil-haven-for-stressed-travelers/)

### malaysia

| Missing guide | Slug | Kind | Why it matters | Priority |
|---|---|---|---|---|
| George Town day trips | day-trips-from-george-town | day-trips | George Townを拠点に、始発・最終便で往復できる近郊候補を比較。 | B |
| Kota Kinabalu day trips | day-trips-from-kota-kinabalu | day-trips | Kota Kinabaluを拠点に、始発・最終便で往復できる近郊候補を比較。 | B |
| family malaysia | family-malaysia | planning | 子どもの運賃・年齢制限と家族で泊まる拠点 | B |
| Kota Kinabalu lodging | where-to-stay-kota-kinabalu | where-to-stay | Kota Kinabaluで複数泊する場合の地区・駅／空港アクセス・宿の選択。 | B |
| where to stay malaysia | where-to-stay-malaysia | where-to-stay | 複数都市の宿泊配分と空港・駅からの移動 | B |

- 別名 `malaysia-safety` は health-and-safety に既存扱い。
- where-to-stay-penang explicitly compares George Town, Gurney, beach and airport; do not add where-to-stay-george-town. For day trips use city naming where meaningful. Langkawi is separate resort region already covered, not another primary city. Sandakan/Sepilok areas overlap existing destination scopes, no new primary day-trip-only destination.

拠点選定の一次資料: [出典1](https://mypenang.gov.my/uploads/downloads/Penang-Trade-Foldable_ENG_July-2024.pdf#page=2) / [出典2](https://sabahtourism.com/district/kota-kinabalu/)

### singapore

| Missing guide | Slug | Kind | Why it matters | Priority |
|---|---|---|---|---|
| family singapore | family-singapore | planning | 子どもの運賃・年齢制限と家族で泊まる拠点 | B |

- 別名 `singapore-hawker-food` は food に既存扱い。
- 別名 `singapore-payments` は money に既存扱い。
- 7日版までで市内と近郊を扱える。10・14日は別の周遊記事向け。
- City-state exception: no extra where-to-stay or day-trip city guide. Sentosa and Pulau Ubin are destination/lodging decision subsets already present; cross-border day trip would need separate material and is not necessary here.

拠点選定の一次資料: [出典1](https://www.visitsingapore.com/neighbourhood/featured-neighbourhood/)

### brunei

| Missing guide | Slug | Kind | Why it matters | Priority |
|---|---|---|---|---|
| Bandar Seri Begawan day trips | day-trips-from-bandar-seri-begawan | day-trips | Bandar Seri Begawanを拠点に、始発・最終便で往復できる近郊候補を比較。 | C |

- 別名 `brunei-food` は food に既存扱い。
- 3日版を基準とし、長期はボルネオ周遊で扱う。
- Country stay explicitly compares downtown/Kianggeh, Gadong, Kiulap/Berakas and Jerudong plus Temburong; no city stay duplicate. Not a city-state; only consider bespoke day trips after verifying return routes and value above Ulu Temburong cover. No new destination required.

拠点選定の一次資料: [出典1](https://www.explorebrunei.gov.bn/?lang=en) / [出典2](https://www.tourism.gov.bn/)

### indonesia

| Missing guide | Slug | Kind | Why it matters | Priority |
|---|---|---|---|---|
| Jakarta day trips | day-trips-from-jakarta | day-trips | Jakartaを拠点に、始発・最終便で往復できる近郊候補を比較。 | B |
| Yogyakarta day trips | day-trips-from-yogyakarta | day-trips | Yogyakartaを拠点に、始発・最終便で往復できる近郊候補を比較。 | B |
| where to stay indonesia | where-to-stay-indonesia | where-to-stay | 複数都市の宿泊配分と空港・駅からの移動 | B |
| Jakarta lodging | where-to-stay-jakarta | where-to-stay | Jakartaで複数泊する場合の地区・駅／空港アクセス・宿の選択。 | B |
| Yogyakarta lodging | where-to-stay-yogyakarta | where-to-stay | Yogyakartaで複数泊する場合の地区・駅／空港アクセス・宿の選択。既存記事の地区説明と差別化を要確認。 | C |

- 別名 `payments-indonesia` は money に既存扱い。
- 別名 `safety-indonesia` は health-and-safety に既存扱い。
- 7日枠は既存の `bali-7-days` を利用。国全体を回る別版とは区別する。
- 10日枠は既存の `bali-lombok-10-days` を利用。国全体を回る別版とは区別する。
- Bali retail stay matrix already includes Ubud, Seminyak, Canggu, Uluwatu, Sanur, Nusa Dua. Yogyakarta destination already compares lodging and three-four nights, but specific stay decision or day trips could add value. Jakarta booking split or international gateway third; Labuan Bajo resort/park coverage exists. No new Bali town destination proposed without stronger distinct scope.

拠点選定の一次資料: [出典1](https://www.indonesia.travel/in/en/destination)

### philippines

| Missing guide | Slug | Kind | Why it matters | Priority |
|---|---|---|---|---|
| Cebu City and Mactan day trips | day-trips-from-cebu | day-trips | Cebu City and Mactanを拠点に、始発・最終便で往復できる近郊候補を比較。 | B |
| El Nido day trips | day-trips-from-el-nido | day-trips | El Nidoを拠点に、始発・最終便で往復できる近郊候補を比較。 | B |
| Metro Manila day trips | day-trips-from-manila | day-trips | Metro Manilaを拠点に、始発・最終便で往復できる近郊候補を比較。 | B |
| El Nido lodging | where-to-stay-el-nido | where-to-stay | El Nidoで複数泊する場合の地区・駅／空港アクセス・宿の選択。 | B |
| Metro Manila lodging | where-to-stay-manila | where-to-stay | Metro Manilaで複数泊する場合の地区・駅／空港アクセス・宿の選択。 | B |

- 別名 `entry-requirements-philippines` は entry に既存扱い。
- 別名 `philippines-payments` は money に既存扱い。
- 別名 `philippines-safety` は health-and-safety に既存扱い。
- 7日枠は既存の `cebu-and-bohol-7-days` を利用。国全体を回る別版とは区別する。
- 10日枠は既存の `palawan-10-days` を利用。国全体を回る別版とは区別する。
- Cebu City/Mactan lodging already #678 linked (not another Mactan stay guide). El Nido lodging could separate town, Corong-Corong, beach/isolated resorts; lagoon day tours are not automatic new destination guides. Metro Manila multi-area stay practical not confused with City of Manila only. No missing major destination proven.

拠点選定の一次資料: [出典1](https://philippines.travel/destinations/cebu-city/index) / [出典2](https://app.philippines.travel/destinations/manila) / [出典3](https://www.philippines.travel/destinations/palawan-el-nido/index) / [出典4](https://www.tourism.gov.ph/dot/news/central-visayas-tops-int-l-tourists-favorite-destination-calabarzon-shines-as-local-travel-hotspot/)

### india

| Missing guide | Slug | Kind | Why it matters | Priority |
|---|---|---|---|---|
| Jaipur day trips | day-trips-from-jaipur | day-trips | Jaipurを拠点に、始発・最終便で往復できる近郊候補を比較。 | B |
| Mumbai day trips | day-trips-from-mumbai | day-trips | Mumbaiを拠点に、始発・最終便で往復できる近郊候補を比較。 | B |
| Jaipur lodging | where-to-stay-jaipur | where-to-stay | Jaipurで複数泊する場合の地区・駅／空港アクセス・宿の選択。 | B |
| Mumbai lodging | where-to-stay-mumbai | where-to-stay | Mumbaiで複数泊する場合の地区・駅／空港アクセス・宿の選択。 | B |

- Jaipur is a first-timer northern lodging decision, Mumbai a distinct long International gateway; Kochi optional alternative, not fourth city here. Agra is already a destination; not another city package merely to cover Taj day tour. No strong new overnight destination crosswalk yet.

拠点選定の一次資料: [出典1](https://www.incredibleindia.gov.in/en/delhi) / [出典2](https://www.incredibleindia.gov.in/en/rajasthan/jaipur) / [出典3](https://www.incredibleindia.gov.in/en/maharashtra/mumbai)

### nepal

| Missing guide | Slug | Kind | Why it matters | Priority |
|---|---|---|---|---|
| Pokhara day trips | day-trips-from-pokhara | day-trips | Pokharaを拠点に、始発・最終便で往復できる近郊候補を比較。 | B |
| Pokhara lodging | where-to-stay-pokhara | where-to-stay | Pokharaで複数泊する場合の地区・駅／空港アクセス・宿の選択。 | B |
| Sauraha / Chitwan day trips | day-trips-from-chitwan | day-trips | Sauraha / Chitwanを拠点に、始発・最終便で往復できる近郊候補を比較。 | C |
| Sauraha / Chitwan lodging | where-to-stay-chitwan | where-to-stay | Sauraha / Chitwanで複数泊する場合の地区・駅／空港アクセス・宿の選択。既存記事の地区説明と差別化を要確認。 | C |

- Pokhara multi-night before/after trekking and distinct lodging, Sauraha main wildlife base only if separate gateway/area decisions; not another general Chitwan destination. Patan and Bhaktapur remain Kathmandu valley support unless distinct multi-night evidence; not default city pairs.

拠点選定の一次資料: [出典1](https://ntb.gov.np/en/kathmandu) / [出典2](https://ntb.gov.np/en/pokhara) / [出典3](https://ntb.gov.np/en/chitwan)

### bhutan

| Missing guide | Slug | Kind | Why it matters | Priority |
|---|---|---|---|---|
| Paro day trips | day-trips-from-paro | day-trips | Paroを拠点に、始発・最終便で往復できる近郊候補を比較。 | C |
| Punakha day trips | day-trips-from-punakha | day-trips | Punakhaを拠点に、始発・最終便で往復できる近郊候補を比較。 | C |
| Thimphu day trips | day-trips-from-thimphu | day-trips | Thimphuを拠点に、始発・最終便で往復できる近郊候補を比較。 | C |
| where to stay bhutan | where-to-stay-bhutan | where-to-stay | 複数都市の宿泊配分と空港・駅からの移動 | C |
| Paro lodging | where-to-stay-paro | where-to-stay | Paroで複数泊する場合の地区・駅／空港アクセス・宿の選択。既存記事の地区説明と差別化を要確認。 | C |
| Punakha lodging | where-to-stay-punakha | where-to-stay | Punakhaで複数泊する場合の地区・駅／空港アクセス・宿の選択。既存記事の地区説明と差別化を要確認。 | C |
| Thimphu lodging | where-to-stay-thimphu | where-to-stay | Thimphuで複数泊する場合の地区・駅／空港アクセス・宿の選択。既存記事の地区説明と差別化を要確認。 | C |

- 宿は認可事業者経由の行程と不可分のため、国別宿ガイドは既存の旅程・入国記事と別の予約判断が確認できるまで優先C。
- 別名 `bhutan-food` は food に既存扱い。
- 7日版が通常の初訪問コース。10・14日は別のルート需要が確認できるまで保留。
- Stay bases separate on a tour even if the existing thimphu-and-punakha guide spans both; don't duplicate route guides unless genuinely useful accommodation choice/detail. Day trips not forced as independent transport products; align with confirmed guided-tour conditions/booking before writing. No new major overnight base proposed.

拠点選定の一次資料: [出典1](https://bhutan.travel/visit) / [出典2](https://bhutan.travel/faqs) / [出典3](https://nsb.gov.bt/wp-content/uploads/2026/09/Statistical-Yearbook-2025.pdf#page=183)

### sri-lanka

| Missing guide | Slug | Kind | Why it matters | Priority |
|---|---|---|---|---|
| Galle day trips | day-trips-from-galle | day-trips | Galleを拠点に、始発・最終便で往復できる近郊候補を比較。 | B |
| Kandy day trips | day-trips-from-kandy | day-trips | Kandyを拠点に、始発・最終便で往復できる近郊候補を比較。 | B |
| Galle lodging | where-to-stay-galle | where-to-stay | Galleで複数泊する場合の地区・駅／空港アクセス・宿の選択。 | B |
| Kandy lodging | where-to-stay-kandy | where-to-stay | Kandyで複数泊する場合の地区・駅／空港アクセス・宿の選択。 | B |

- Country stay also spans several zones; Colombo already open #678. Galle Fort and nearby coast are related but distinguish guesthouses and beach resorts; Ella is a separate existing rail/hill base, optional instead of overproducing city pairs.

拠点選定の一次資料: [出典1](https://www.srilanka.travel/top-cities) / [出典2](https://www.sltda.gov.lk/storage/common_media/Year_in_Review_2025_Final_updated_Report_2026_04_02.pdf#page=33)

### maldives

| Missing guide | Slug | Kind | Why it matters | Priority |
|---|---|---|---|---|
| maldives 14 days | maldives-14-days | itinerary | 14日で泊地・日数・空港と移動手段を決める地図付きモデルコース | C |

- 別名 `maldives-food` は food に既存扱い。
- Do not list airport layover as first-timer multi-night city. Island and atoll choices are multi-night resort/guesthouse booking decisions; country stay already covers Maafushi, Thoddoo, Dhigurah and resort options. No extra destination without proven independent base shortfall; island aliases not island-hopping day trips.

拠点選定の一次資料: [出典1](https://atolls.visitmaldives.com/) / [出典2](https://visitmaldives.com/en/maldives/travel-information)

### uzbekistan

| Missing guide | Slug | Kind | Why it matters | Priority |
|---|---|---|---|---|
| Bukhara day trips | day-trips-from-bukhara | day-trips | Bukharaを拠点に、始発・最終便で往復できる近郊候補を比較。 | B |
| Samarkand day trips | day-trips-from-samarkand | day-trips | Samarkandを拠点に、始発・最終便で往復できる近郊候補を比較。 | B |
| Tashkent day trips | day-trips-from-tashkent | day-trips | Tashkentを拠点に、始発・最終便で往復できる近郊候補を比較。 | B |
| uzbekistan 14 days | uzbekistan-14-days | itinerary | 14日で泊地・日数・空港と移動手段を決める地図付きモデルコース | B |
| Bukhara lodging | where-to-stay-bukhara | where-to-stay | Bukharaで複数泊する場合の地区・駅／空港アクセス・宿の選択。既存記事の地区説明と差別化を要確認。 | C |
| Samarkand lodging | where-to-stay-samarkand | where-to-stay | Samarkandで複数泊する場合の地区・駅／空港アクセス・宿の選択。既存記事の地区説明と差別化を要確認。 | C |
| Tashkent lodging | where-to-stay-tashkent | where-to-stay | Tashkentで複数泊する場合の地区・駅／空港アクセス・宿の選択。既存記事の地区説明と差別化を要確認。 | C |

- 別名 `uzbekistan-food` は food に既存扱い。
- National stay already covers Silk Road stops; only split into a new city table to answer distinct station-to-bed, pedestrian and pickup booking decisions. Khiva is already destination with overnight value, no new destination. No city comparison from nationality-only national counts.

拠点選定の一次資料: [出典1](https://uzbekistan.travel/en/i/uzbekistan-cities/)

### kazakhstan

| Missing guide | Slug | Kind | Why it matters | Priority |
|---|---|---|---|---|
| Astana day trips | day-trips-from-astana | day-trips | Astanaを拠点に、始発・最終便で往復できる近郊候補を比較。 | B |
| shymkent and turkistan | shymkent-and-turkistan | destination | Choose Shymkent as a railway/airport southern gateway or move on to Turkistan for heritage and a night, not a generic Almaty day trip. | B |
| kazakhstan 10 days | kazakhstan-10-days | itinerary | 10日で泊地・日数・空港と移動手段を決める地図付きモデルコース | B |
| kazakhstan 14 days | kazakhstan-14-days | itinerary | 14日で泊地・日数・空港と移動手段を決める地図付きモデルコース | B |
| Shymkent day trips | day-trips-from-shymkent | day-trips | Shymkentを拠点に、始発・最終便で往復できる近郊候補を比較。 | C |
| Almaty lodging | where-to-stay-almaty | where-to-stay | Almatyで複数泊する場合の地区・駅／空港アクセス・宿の選択。既存記事の地区説明と差別化を要確認。 | C |
| Astana lodging | where-to-stay-astana | where-to-stay | Astanaで複数泊する場合の地区・駅／空港アクセス・宿の選択。既存記事の地区説明と差別化を要確認。 | C |

- 別名 `kazakhstan-food` は food に既存扱い。
- Shymkent is a genuine south regional starting city. Add Shymkent/Turkistan destination scope first, not duplicative city-pair articles in same research tier. Existing Almaty day trips and Astana/Almaty destinations, country stay guide.

拠点選定の一次資料: [出典1](https://kazakhstan.travel/en/publications/three-pillar-cities-in-kazakhstan-to-start-your-journey-with-astana-almaty-and-shymkent)

### kyrgyzstan

| Missing guide | Slug | Kind | Why it matters | Priority |
|---|---|---|---|---|
| Bishkek day trips | day-trips-from-bishkek | day-trips | Bishkekを拠点に、始発・最終便で往復できる近郊候補を比較。 | B |
| Karakol day trips | day-trips-from-karakol | day-trips | Karakolを拠点に、始発・最終便で往復できる近郊候補を比較。 | B |
| kyrgyzstan 10 days | kyrgyzstan-10-days | itinerary | 10日で泊地・日数・空港と移動手段を決める地図付きモデルコース | B |
| kyrgyzstan 14 days | kyrgyzstan-14-days | itinerary | 14日で泊地・日数・空港と移動手段を決める地図付きモデルコース | B |
| Osh day trips | day-trips-from-osh | day-trips | Oshを拠点に、始発・最終便で往復できる近郊候補を比較。 | C |
| osh | osh | destination | Southern Kyrgyz gateway and multi-night bazaar/heritage base; no claim cross-border road is safe or available. Verify actual accommodation flow and strict advisory before booking. | C |
| Bishkek lodging | where-to-stay-bishkek | where-to-stay | Bishkekで複数泊する場合の地区・駅／空港アクセス・宿の選択。既存記事の地区説明と差別化を要確認。 | C |
| Karakol lodging | where-to-stay-karakol | where-to-stay | Karakolで複数泊する場合の地区・駅／空港アクセス・宿の選択。既存記事の地区説明と差別化を要確認。 | C |

- 別名 `kyrgyzstan-food` は food に既存扱い。
- Existing Issyk Kul and Karakol guide aliases the eastern base; Osh independently serves the south and should first get a destination pack, not three articles at once. Song-Kul a separate yurt-stay idea but no sufficient current first-trip overnight support found to promote here.

拠点選定の一次資料: [出典1](https://tourism.gov.kg/digital-navigation/) / [出典2](https://oshcity.gov.kg/ky/turisttik-kooz-zhajlar/) / [出典3](https://tourism.gov.kg/tourist-sites/) / [出典4](https://stat.gov.kg/en/opendata/category/2397/)

### asia hub

| Missing guide | Slug | Kind | Why it matters | Priority |
|---|---|---|---|---|
| japan south korea taiwan first trip route | japan-south-korea-taiwan-first-trip-route | itinerary | 日本・韓国・台湾を航空区間で結び、入国条件と各地の泊数を比較。既存の日韓2週間版とは範囲を分ける。 | C |

## middle-east

### uae

| Missing guide | Slug | Kind | Why it matters | Priority |
|---|---|---|---|---|
| Abu Dhabi day trips | day-trips-from-abu-dhabi | day-trips | Abu Dhabiを拠点に、始発・最終便で往復できる近郊候補を比較。 | B |
| Ras Al Khaimah resort coast day trips | day-trips-from-ras-al-khaimah | day-trips | Ras Al Khaimah resort coastを拠点に、始発・最終便で往復できる近郊候補を比較。 | C |
| uae 14 days | uae-14-days | itinerary | 14日で泊地・日数・空港と移動手段を決める地図付きモデルコース | C |
| Abu Dhabi lodging | where-to-stay-abu-dhabi | where-to-stay | Abu Dhabiで複数泊する場合の地区・駅／空港アクセス・宿の選択。既存記事の地区説明と差別化を要確認。 | C |

- 別名 `uae-food` は food に既存扱い。
- Treat Ras Al Khaimah as emirate/resort coast rather than default urban practical pair. UAE country guide already compares Dubai creek/Downtown/Marina, Abu Dhabi Corniche, Ras Al Khaimah beach islands and Al Ain. Dubai/Abu Dhabi standalone stay only if scope adds a defensible wider neighborhood matrix. No new major destination.

拠点選定の一次資料: [出典1](https://www.visitdubai.com/en/explore-dubai/dubai-neighbourhoods) / [出典2](https://visitabudhabi.ae/en/where-to-go/regions) / [出典3](https://visitrasalkhaimah.com/plan-your-trip/accommodations/)

### oman

| Missing guide | Slug | Kind | Why it matters | Priority |
|---|---|---|---|---|
| Nizwa day trips | day-trips-from-nizwa | day-trips | Nizwaを拠点に、始発・最終便で往復できる近郊候補を比較。 | B |
| Salalah day trips | day-trips-from-salalah | day-trips | Salalahを拠点に、始発・最終便で往復できる近郊候補を比較。 | B |
| Muscat lodging | where-to-stay-muscat | where-to-stay | Muscatで複数泊する場合の地区・駅／空港アクセス・宿の選択。既存記事の地区説明と差別化を要確認。 | C |
| Nizwa lodging | where-to-stay-nizwa | where-to-stay | Nizwaで複数泊する場合の地区・駅／空港アクセス・宿の選択。既存記事の地区説明と差別化を要確認。 | C |
| Salalah lodging | where-to-stay-salalah | where-to-stay | Salalahで複数泊する場合の地区・駅／空港アクセス・宿の選択。既存記事の地区説明と差別化を要確認。 | C |

- 別名 `oman-food` は food に既存扱い。
- Country stay context may overlap; focus distinct accommodation/season/air gateway choices, especially Salalah. Jebel Akhdar, Musandam, Wahiba already destinations, not new primary city pairs. No current booking encouragement implied.

拠点選定の一次資料: [出典1](https://experienceoman.om/en/destinations)

### qatar

| Missing guide | Slug | Kind | Why it matters | Priority |
|---|---|---|---|---|
| best time qatar | best-time-qatar | fact-refresh | 既存の英語ドラフト。検証可能な各文を一次情報で still true / changed / unconfirmed に分類する。 | A |
| day trips from doha | day-trips-from-doha | fact-refresh | 既存の英語ドラフト。検証可能な各文を一次情報で still true / changed / unconfirmed に分類する。 | A |
| doha | doha | fact-refresh | 既存の英語ドラフト。検証可能な各文を一次情報で still true / changed / unconfirmed に分類する。 | A |
| doha stopover | doha-stopover | fact-refresh | 既存の英語ドラフト。検証可能な各文を一次情報で still true / changed / unconfirmed に分類する。 | A |
| entry qatar | entry-qatar | fact-refresh | 既存の英語ドラフト。検証可能な各文を一次情報で still true / changed / unconfirmed に分類する。 | A |
| festivals and events qatar | festivals-and-events-qatar | fact-refresh | 既存の英語ドラフト。検証可能な各文を一次情報で still true / changed / unconfirmed に分類する。 | A |
| first trip qatar | first-trip-qatar | fact-refresh | 既存の英語ドラフト。検証可能な各文を一次情報で still true / changed / unconfirmed に分類する。 | A |
| health and safety qatar | health-and-safety-qatar | fact-refresh | 既存の英語ドラフト。検証可能な各文を一次情報で still true / changed / unconfirmed に分類する。 | A |
| money qatar | money-qatar | fact-refresh | 既存の英語ドラフト。検証可能な各文を一次情報で still true / changed / unconfirmed に分類する。 | A |
| qatar food | qatar-food | fact-refresh | 既存の英語ドラフト。検証可能な各文を一次情報で still true / changed / unconfirmed に分類する。 | A |
| solo female travel qatar | solo-female-travel-qatar | fact-refresh | 既存の英語ドラフト。検証可能な各文を一次情報で still true / changed / unconfirmed に分類する。 | A |
| transport qatar | transport-qatar | fact-refresh | 既存の英語ドラフト。検証可能な各文を一次情報で still true / changed / unconfirmed に分類する。 | A |
| where to stay qatar | where-to-stay-qatar | fact-refresh | 既存の英語ドラフト。検証可能な各文を一次情報で still true / changed / unconfirmed に分類する。 | A |
| connectivity qatar | connectivity-qatar | planning | 現地SIMの本人確認・料金と到着空港での入手 | A |
| family qatar | family-qatar | planning | 子どもの運賃・年齢制限と家族で泊まる拠点 | B |
| qatar trip cost | qatar-trip-cost | planning | 二人一室での現実的な総予算と費目 | B |

- 別名 `qatar-food` は food に既存扱い。
- 既存のドーハ滞在／ストップオーバー／日帰りが主用途。長期化は固有の旅程需要が確認できるまで保留。
- Not formally city state, but existing Qatar stay draft is a Doha district/address guide including West Bay, Msheireb, Lusail and Pearl; day-trips-from-doha also drafted. Fact refresh before any booking direction, not an overlapping new stay guide. No other primary overnight base established.

拠点選定の一次資料: [出典1](https://visitqatar.com/intl-en/plan-your-trip/accommodation)

### bahrain

| Missing guide | Slug | Kind | Why it matters | Priority |
|---|---|---|---|---|
| bahrain food | bahrain-food | fact-refresh | 既存の英語ドラフト。検証可能な各文を一次情報で still true / changed / unconfirmed に分類する。 | A |
| best time bahrain | best-time-bahrain | fact-refresh | 既存の英語ドラフト。検証可能な各文を一次情報で still true / changed / unconfirmed に分類する。 | A |
| entry bahrain | entry-bahrain | fact-refresh | 既存の英語ドラフト。検証可能な各文を一次情報で still true / changed / unconfirmed に分類する。 | A |
| festivals and events bahrain | festivals-and-events-bahrain | fact-refresh | 既存の英語ドラフト。検証可能な各文を一次情報で still true / changed / unconfirmed に分類する。 | A |
| first trip bahrain | first-trip-bahrain | fact-refresh | 既存の英語ドラフト。検証可能な各文を一次情報で still true / changed / unconfirmed に分類する。 | A |
| health and safety bahrain | health-and-safety-bahrain | fact-refresh | 既存の英語ドラフト。検証可能な各文を一次情報で still true / changed / unconfirmed に分類する。 | A |
| manama | manama | fact-refresh | 既存の英語ドラフト。検証可能な各文を一次情報で still true / changed / unconfirmed に分類する。 | A |
| money bahrain | money-bahrain | fact-refresh | 既存の英語ドラフト。検証可能な各文を一次情報で still true / changed / unconfirmed に分類する。 | A |
| muharraq | muharraq | fact-refresh | 既存の英語ドラフト。検証可能な各文を一次情報で still true / changed / unconfirmed に分類する。 | A |
| transport bahrain | transport-bahrain | fact-refresh | 既存の英語ドラフト。検証可能な各文を一次情報で still true / changed / unconfirmed に分類する。 | A |
| where to stay bahrain | where-to-stay-bahrain | fact-refresh | 既存の英語ドラフト。検証可能な各文を一次情報で still true / changed / unconfirmed に分類する。 | A |
| connectivity bahrain | connectivity-bahrain | planning | 現地SIMの本人確認・料金と到着空港での入手 | A |
| bahrain trip cost | bahrain-trip-cost | planning | 二人一室での現実的な総予算と費目 | B |
| family bahrain | family-bahrain | planning | 子どもの運賃・年齢制限と家族で泊まる拠点 | B |
| solo female travel bahrain | solo-female-travel-bahrain | planning | 一人旅の到着時の移動と公的注意事項 | B |
| Manama day trips | day-trips-from-manama | day-trips | Manamaを拠点に、始発・最終便で往復できる近郊候補を比較。 | C |

- 別名 `bahrain-food` は food に既存扱い。
- マナーマ・ムハッラク短期滞在が主用途。7日以上の単独版は保留。
- Draft where-to-stay-bahrain covers Manama and Muharraq/airport neighborhood decisions (plus Seef, Bahrain Bay, Juffair). Existing separate destinations do not require competing accommodation guides. Only add a Manama day trips guide after safety and uniqueness checks; separate from mandatory 11-draft fact refresh.

拠点選定の一次資料: [出典1](https://www.bahrain.com/en/how-to-spend-a-memorable-3-day-holiday-in-bahrain)

### jordan

| Missing guide | Slug | Kind | Why it matters | Priority |
|---|---|---|---|---|
| Aqaba day trips | day-trips-from-aqaba | day-trips | Aqabaを拠点に、始発・最終便で往復できる近郊候補を比較。 | B |
| jordan 14 days | jordan-14-days | itinerary | 14日で泊地・日数・空港と移動手段を決める地図付きモデルコース | B |
| Wadi Musa / Petra day trips | day-trips-from-wadi-musa | day-trips | Wadi Musa / Petraを拠点に、始発・最終便で往復できる近郊候補を比較。 | C |
| Amman lodging | where-to-stay-amman | where-to-stay | Ammanで複数泊する場合の地区・駅／空港アクセス・宿の選択。既存記事の地区説明と差別化を要確認。 | C |
| Aqaba lodging | where-to-stay-aqaba | where-to-stay | Aqabaで複数泊する場合の地区・駅／空港アクセス・宿の選択。既存記事の地区説明と差別化を要確認。 | C |
| Wadi Musa / Petra lodging | where-to-stay-petra | where-to-stay | Wadi Musa / Petraで複数泊する場合の地区・駅／空港アクセス・宿の選択。既存記事の地区説明と差別化を要確認。 | C |

- 別名 `jordan-food` は food に既存扱い。
- Petra already a Wadi Musa overnight destination with accommodation section; not a duplicate new destination. Only separate stay guide when areas/timed gate access improve booking. Wadi Rum camps and Dead Sea resorts are separate overnight-region topics already supported. Must recheck safety by route before planning any trips.

拠点選定の一次資料: [出典1](https://international.visitjordan.com/where-to-go/)

### turkey

| Missing guide | Slug | Kind | Why it matters | Priority |
|---|---|---|---|---|
| Antalya day trips | day-trips-from-antalya | day-trips | Antalyaを拠点に、始発・最終便で往復できる近郊候補を比較。 | B |
| izmir | izmir | destination | Urban Aegean arrival, Kemeraltı/waterfront, transport and lodging zones; separate from one-night Selçuk/Ephesus base. | B |
| Göreme / Cappadocia day trips | day-trips-from-cappadocia | day-trips | Göreme / Cappadociaを拠点に、始発・最終便で往復できる近郊候補を比較。 | C |
| Antalya lodging | where-to-stay-antalya | where-to-stay | Antalyaで複数泊する場合の地区・駅／空港アクセス・宿の選択。既存記事の地区説明と差別化を要確認。 | C |
| Göreme / Cappadocia lodging | where-to-stay-cappadocia | where-to-stay | Göreme / Cappadociaで複数泊する場合の地区・駅／空港アクセス・宿の選択。既存記事の地区説明と差別化を要確認。 | C |

- 別名 `turkey-food` は food に既存扱い。
- Existing Cappadocia explicitly compares Göreme, Ürgüp, Uçhisar for two nights; new stay only if substantial hotel matrix, no village duplicate. Antalya logistics differ between city and resorts. Izmir city waterfront/bazaar/airport lodging is distinct from existing Ephesus/Selçuk and an additional destination, not a fourth practical city pair now.

拠点選定の一次資料: [出典1](https://goturkiye.com/tr/tum-turkiye-destinasyonlari) / [出典2](https://goturkiye.com/cappadocia) / [出典3](https://goturkiye.com/izmir/48-hours)

### middle-east hub

| Missing guide | Slug | Kind | Why it matters | Priority |
|---|---|---|---|---|
| gulf stopovers compared | gulf-stopovers-compared | fact-refresh | 既存の英語ドラフト。検証可能な各文を一次情報で still true / changed / unconfirmed に分類する。 | A |
| visas for a gulf trip | visas-for-a-gulf-trip | fact-refresh | 既存の英語ドラフト。検証可能な各文を一次情報で still true / changed / unconfirmed に分類する。 | A |
| oman and jordan two week route | oman-and-jordan-two-week-route | itinerary | 既存のUAE・オマーンおよびヨルダン・エジプト周遊と別の航空経由の比較。航空接続と渡航情報が成立するときのみ。 | C |

## africa

### egypt

| Missing guide | Slug | Kind | Why it matters | Priority |
|---|---|---|---|---|
| day trips from aswan | day-trips-from-aswan | day-trips | Aswan：Nile-town base rather than a cruise-only itinerary. | B |
| day trips from luxor | day-trips-from-luxor | day-trips | Luxor：East/West Bank and nights around archaeology. | B |
| where to stay aswan | where-to-stay-aswan | where-to-stay | Aswan：Nile-town base rather than a cruise-only itinerary. | B |
| where to stay luxor | where-to-stay-luxor | where-to-stay | Luxor：East/West Bank and nights around archaeology. | B |
| sharm el sheikh | sharm-el-sheikh | destination | Red Sea resort distinct from Hurghada; exact resort corridor/road safety gate required. | C |

- 別名 `egypt-food` は food に既存扱い。

拠点選定の一次資料: [出典1](https://www.experienceegypt.eg/en/city/1/d) / [出典2](https://www.experienceegypt.eg/en/Region/12/the-nile) / [出典3](https://www.experienceegypt.eg/en/City/16/sharm-al-sheikh)

### morocco

| Missing guide | Slug | Kind | Why it matters | Priority |
|---|---|---|---|---|
| day trips from f s | day-trips-from-f-s | day-trips | Fès：Old medina vs rail access; preserved city identity. | B |
| day trips from tangier | day-trips-from-tangier | day-trips | Tangier：Northern hub and distinct overnight booking; not Chefchaouen, Morocco's southern desert or Spain-facing ports as a whole. | B |
| tangier | tangier | destination | Tourism board describes a standalone city and medina. Consider Essaouira next if city-scope diversity needed; its destination already exists. | B |
| where to stay f s | where-to-stay-f-s | where-to-stay | Fès：Old medina vs rail access; preserved city identity. | B |
| where to stay tangier | where-to-stay-tangier | where-to-stay | Tangier：Northern hub and distinct overnight booking; not Chefchaouen, Morocco's southern desert or Spain-facing ports as a whole. | B |

- 別名 `morocco-food` は food に既存扱い。

拠点選定の一次資料: [出典1](https://www.visitmorocco.com/en/travel) / [出典2](https://www.visitmorocco.com/en/travel/tangier)

### south-africa

| Missing guide | Slug | Kind | Why it matters | Priority |
|---|---|---|---|---|
| gqeberha | gqeberha | destination | Secondary rail/road or Garden Route-to-Addo base; cross-check overlap in Garden Route guide and current official names. | B |
| where to stay durban | where-to-stay-durban | where-to-stay | Durban：Beach/central vs northern stays; day-trips guide already exists. | B |
| where to stay johannesburg | where-to-stay-johannesburg | where-to-stay | Johannesburg：Airport/rail access versus district choice; day-trips guide already exists. | B |

拠点選定の一次資料: [出典1](https://www.southafrica.net/gl/en/travel/article/explore-south-africa-s-top-10-vibrant-cities)

### namibia

| Missing guide | Slug | Kind | Why it matters | Priority |
|---|---|---|---|---|
| day trips from l deritz | day-trips-from-l-deritz | day-trips | Lüderitz：Southern coastal spur versus driving through Fish River/Karas; separate town rather than assuming shared coverage. | B |
| day trips from windhoek | day-trips-from-windhoek | day-trips | Windhoek：Airport access and beginning/end car-hire nights; archived lodging pack exists. | B |
| luderitz | luderitz | destination | Separate southern coastal base conditional on verified route; distinguish Walvis Bay overlap with Erongo travel guide. | B |
| namibia 7 days | namibia-7-days | itinerary | 7日で泊地・日数・空港と移動手段を決める地図付きモデルコース | B |
| where to stay l deritz | where-to-stay-l-deritz | where-to-stay | Lüderitz：Southern coastal spur versus driving through Fish River/Karas; separate town rather than assuming shared coverage. | B |
| where to stay swakopmund | where-to-stay-swakopmund | where-to-stay | Swakopmund：Independent coastal base and already published day trips. | B |

拠点選定の一次資料: [出典1](https://visitnamibia.com.na/explore/khomas-region/) / [出典2](https://visitnamibia.com.na/explore/erongo-region/) / [出典3](https://visitnamibia.com.na/explore/karas-region/)

### kenya

| Missing guide | Slug | Kind | Why it matters | Priority |
|---|---|---|---|---|
| day trips from diani beach | day-trips-from-diani-beach | day-trips | Diani Beach：Beach-stay decision distinct from Mombasa. | B |
| day trips from mombasa | day-trips-from-mombasa | day-trips | Mombasa：City/coast transit and old town vs north coast overnight choices. | B |
| mombasa | mombasa | destination | Official coastal circuit anchor; precise airport/train/coast access and independent lodging scope. | B |
| kenya 14 days | kenya-14-days | itinerary | 14日で泊地・日数・空港と移動手段を決める地図付きモデルコース | B |
| where to stay diani beach | where-to-stay-diani-beach | where-to-stay | Diani Beach：Beach-stay decision distinct from Mombasa. | B |
| where to stay mombasa | where-to-stay-mombasa | where-to-stay | Mombasa：City/coast transit and old town vs north coast overnight choices. | B |

拠点選定の一次資料: [出典1](https://magicalkenya.com/?nocache=1783121178&origen=app) / [出典2](https://tourkenya.go.ke/tourism/circuits/coastal-circuit/)

### tanzania

| Missing guide | Slug | Kind | Why it matters | Priority |
|---|---|---|---|---|
| tanzania 14 days | tanzania-14-days | itinerary | 14日で泊地・日数・空港と移動手段を決める地図付きモデルコース | B |
| where to stay arusha | where-to-stay-arusha | where-to-stay | Arusha：Northern-circuit overnight gateway; keep city and Arusha National Park distinct. | B |
| day trips from dar es salaam | day-trips-from-dar-es-salaam | day-trips | Dar es Salaam：Independent city/gateway and ferry staging; compare a genuinely city-based visit with airport/ferry transit. | C |
| dar es salaam | dar-es-salaam | destination | Distinct city nationally; evaluate exact local advisory/route and overlap before new assignment. | C |
| where to stay dar es salaam | where-to-stay-dar-es-salaam | where-to-stay | Dar es Salaam：Independent city/gateway and ferry staging; compare a genuinely city-based visit with airport/ferry transit. | C |

- 既存パック／記事で Stone Town の where-to-stay 同等範囲を確認。

拠点選定の一次資料: [出典1](https://www.us.tzembassy.go.tz/tanzania/destinations) / [出典2](https://us.tzembassy.go.tz/tanzania/travel-and-tourism-in-tanzania) / [出典3](https://www.nmt.go.tz/pages/museum-and-house-of-culture)

### rwanda

| Missing guide | Slug | Kind | Why it matters | Priority |
|---|---|---|---|---|
| rwanda 7 days | rwanda-7-days | itinerary | 7日で泊地・日数・空港と移動手段を決める地図付きモデルコース | B |
| day trips from huye | day-trips-from-huye | day-trips | Huye：Secondary cultural itinerary base conditional on credible overnight planning. | C |
| day trips from musanze | day-trips-from-musanze | day-trips | Musanze：Distinct base for park access; do not conflate city with national park or bordering mountains. | C |
| huye | huye | destination | Safer editorial candidate to gate before considering Rubavu, Karongi or other Lake Kivu/DRC border travel; no safety finding established. | C |
| rwanda 10 days | rwanda-10-days | itinerary | 9日版と異なる、独立した予約判断を示せる場合のみ | C |
| rwanda 14 days | rwanda-14-days | itinerary | 14日で泊地・日数・空港と移動手段を決める地図付きモデルコース | C |
| where to stay huye | where-to-stay-huye | where-to-stay | Huye：Secondary cultural itinerary base conditional on credible overnight planning. | C |
| where to stay musanze | where-to-stay-musanze | where-to-stay | Musanze：Distinct base for park access; do not conflate city with national park or bordering mountains. | C |

- 既存9日版と重なるため10日案は低優先。14日案は遠回りや国境沿いを無理に追加しない。

拠点選定の一次資料: [出典1](https://visitrwanda.com/tourisme/destinations/) / [出典2](https://visitrwanda.com/destinations/musanze/)

### mauritius

| Missing guide | Slug | Kind | Why it matters | Priority |
|---|---|---|---|---|
| day trips from mah bourg blue bay | day-trips-from-mah-bourg-blue-bay | day-trips | Mahébourg / Blue Bay：Southeast/airport-end base pair. | B |
| where to stay flic en flac | where-to-stay-flic-en-flac | where-to-stay | Flic en Flac：West-coast beach and accommodation choice. | B |
| where to stay grand baie | where-to-stay-grand-baie | where-to-stay | Grand Baie：Northern stay/base profile, not a new destination under the shorter alias. | B |
| where to stay mah bourg blue bay | where-to-stay-mah-bourg-blue-bay | where-to-stay | Mahébourg / Blue Bay：Southeast/airport-end base pair. | B |
| rodrigues | rodrigues | destination | Optional separate island and flight/overnight decision, not a day trip from Mauritius; prioritize existing island pack first. | C |
| mauritius 14 days | mauritius-14-days | itinerary | 14日で泊地・日数・空港と移動手段を決める地図付きモデルコース | C |

- 既存パック／記事で Grand Baie の day-trips 同等範囲を確認。
- 既存パック／記事で Flic en Flac の day-trips 同等範囲を確認。

拠点選定の一次資料: [出典1](https://mauritiusnow.com/blog/things-to-do/grand-baie/) / [出典2](https://mauritiusnow.com/blog/things-to-do/flic-en-flac-beach/) / [出典3](https://mauritiusnow.com/blog/things-to-do/mahebourg-museum/) / [出典4](https://mauritiusnow.com/blog/things-to-do/rodrigues-island/)

### africa hub

| Missing guide | Slug | Kind | Why it matters | Priority |
|---|---|---|---|---|
| south africa namibia and victoria falls | south-africa-namibia-and-victoria-falls | itinerary | 既存の南ア・ナミビア14日版と分け、滝の両側の国境と移動を比較する。ザンビア・ジンバブエの基礎調査と安全確認が前提。 | C |

## latin-america

### mexico

| Missing guide | Slug | Kind | Why it matters | Priority |
|---|---|---|---|---|
| day trips from guadalajara | day-trips-from-guadalajara | day-trips | Guadalajara：Neighbourhood choice + separate city base, potential high priority after exact safety gate. Mérida is already recognised destination (alternative staffing). | B |
| guadalajara | guadalajara | destination | Municipal tourism actually maps neighbourhoods, not just attractions statewide; check whether close towns belong in its own guide only. | B |
| mexico 14 days | mexico-14-days | itinerary | 14日で泊地・日数・空港と移動手段を決める地図付きモデルコース | B |
| where to stay guadalajara | where-to-stay-guadalajara | where-to-stay | Guadalajara：Neighbourhood choice + separate city base, potential high priority after exact safety gate. Mérida is already recognised destination (alternative staffing). | B |
| where to stay oaxaca | where-to-stay-oaxaca | where-to-stay | Oaxaca City：Distinct city lodging; day trips already exist. | B |

拠点選定の一次資料: [出典1](https://visitmexico.com/cdmx/) / [出典2](https://visitmexico.com/en/destinos/19/20) / [出典3](https://tequiero.guadalajara.gob.mx/planea-tu-viaje/explora/guia-de-barrios)

### guatemala

| Missing guide | Slug | Kind | Why it matters | Priority |
|---|---|---|---|---|
| day trips from antigua guatemala | day-trips-from-antigua-guatemala | day-trips | Antigua Guatemala：Main Highlands overnight and exact day trips; not Antigua Caribbean. | B |
| day trips from flores | day-trips-from-flores | day-trips | Flores：Town/airport/Tikal gateway; destination currently combined. | B |
| day trips from panajachel | day-trips-from-panajachel | day-trips | Panajachel：Lake bases and boat context, not a duplicate destination. | B |
| guatemala 14 days | guatemala-14-days | itinerary | 14日で泊地・日数・空港と移動手段を決める地図付きモデルコース | B |
| where to stay antigua guatemala | where-to-stay-antigua-guatemala | where-to-stay | Antigua Guatemala：Main Highlands overnight and exact day trips; not Antigua Caribbean. | B |
| where to stay flores | where-to-stay-flores | where-to-stay | Flores：Town/airport/Tikal gateway; destination currently combined. | B |
| where to stay panajachel | where-to-stay-panajachel | where-to-stay | Panajachel：Lake bases and boat context, not a duplicate destination. | B |
| quetzaltenango | quetzaltenango | destination | Official route identifies a separate base; check whether Guatemala City requires a separate arrival-night addendum, and keep old/alternative stops distinct. | C |

拠点選定の一次資料: [出典1](https://visitguatemala.gt/ciudades/) / [出典2](https://visitguatemala.gt/ciudades/isla-flores/)

### costa-rica

| Missing guide | Slug | Kind | Why it matters | Priority |
|---|---|---|---|---|
| day trips from monteverde | day-trips-from-monteverde | day-trips | Santa Elena / Monteverde：Cloud-forest booking and independent overnights, not one airport hop. | B |
| day trips from san jos | day-trips-from-san-jos | day-trips | San José：Compare city nights vs airport-side accommodation. | B |
| costa rica 14 days | costa-rica-14-days | itinerary | 14日で泊地・日数・空港と移動手段を決める地図付きモデルコース | B |
| where to stay la fortuna | where-to-stay-la-fortuna | where-to-stay | La Fortuna：Town vs lake/hot springs booking; exact day trips already. | B |
| where to stay monteverde | where-to-stay-monteverde | where-to-stay | Santa Elena / Monteverde：Cloud-forest booking and independent overnights, not one airport hop. | B |
| where to stay san jos | where-to-stay-san-jos | where-to-stay | San José：Compare city nights vs airport-side accommodation. | B |
| guanacaste pacific beaches | guanacaste-pacific-beaches | destination | Source supports commercial/visitor centres; decide whether a distinct multi-night destination is beach corridor rather than unsupported Liberia-only itinerary. | C |

拠点選定の一次資料: [出典1](https://www.visitcostarica.com/planning-your-trip/itineraries/adventure-8-days) / [出典2](https://www.visitcostarica.com/where-to-go/guanacaste)

### panama

| Missing guide | Slug | Kind | Why it matters | Priority |
|---|---|---|---|---|
| day trips from bocas town | day-trips-from-bocas-town | day-trips | Bocas Town：Separate island itinerary lodging-specific angle. | B |
| day trips from boquete | day-trips-from-boquete | day-trips | Boquete：Stay in town or a lodge; ongoing exact destination exists. | B |
| portobelo | portobelo | destination | Tourism office has standalone regional lodging material; screen road and town separately before any selection. | B |
| panama 14 days | panama-14-days | itinerary | 14日で泊地・日数・空港と移動手段を決める地図付きモデルコース | B |
| where to stay bocas town | where-to-stay-bocas-town | where-to-stay | Bocas Town：Separate island itinerary lodging-specific angle. | B |
| where to stay boquete | where-to-stay-boquete | where-to-stay | Boquete：Stay in town or a lodge; ongoing exact destination exists. | B |
| where to stay panama city | where-to-stay-panama-city | where-to-stay | Panama City：Gateway/urban districts; exact day-trips already. | B |

拠点選定の一次資料: [出典1](https://www.tourismpanama.com/places-to-visit/) / [出典2](https://www.tourismpanama.com/places-to-visit/bocas-del-toro/) / [出典3](https://www.tourismpanama.com/places-to-visit/portobelo/places-to-stay/)

### peru

| Missing guide | Slug | Kind | Why it matters | Priority |
|---|---|---|---|---|
| day trips from arequipa | day-trips-from-arequipa | day-trips | Arequipa：City-based alternative to Sacred Valley; don't conflate with Colca overnight. | B |
| iquitos | iquitos | destination | Primary tourist source identifies gateway for river journeys; distinguish city nights and lodge/boat nights. | B |
| where to stay arequipa | where-to-stay-arequipa | where-to-stay | Arequipa：City-based alternative to Sacred Valley; don't conflate with Colca overnight. | B |
| where to stay peru | where-to-stay-peru | where-to-stay | 複数都市の宿泊配分と空港・駅からの移動 | B |
| peru 7 days | peru-7-days | itinerary | 既存クラシック版とは別の、短い日数で成立する泊地配分を確認できる場合のみ | C |

- 既存クラシックルートを優先し、7日案は同一ルートとの差別化が必要。

拠点選定の一次資料: [出典1](https://www.peru.travel/destinations/lima) / [出典2](https://www.peru.travel/es/destinos/cusco) / [出典3](https://www.peru.travel/destinations/arequipa) / [出典4](https://www.peru.travel/es/atractivos/rio-amazonas)

### chile

| Missing guide | Slug | Kind | Why it matters | Priority |
|---|---|---|---|---|
| day trips from puerto natales | day-trips-from-puerto-natales | day-trips | Puerto Natales：Town strategy for park-day access vs in-park accommodation. | B |
| day trips from san pedro de atacama | day-trips-from-san-pedro-de-atacama | day-trips | San Pedro de Atacama：Desert tour departure and accommodation choice. | B |
| chile 14 days | chile-14-days | itinerary | 14日で泊地・日数・空港と移動手段を決める地図付きモデルコース | B |
| where to stay puerto natales | where-to-stay-puerto-natales | where-to-stay | Puerto Natales：Town strategy for park-day access vs in-park accommodation. | B |
| where to stay san pedro de atacama | where-to-stay-san-pedro-de-atacama | where-to-stay | San Pedro de Atacama：Desert tour departure and accommodation choice. | B |
| where to stay santiago | where-to-stay-santiago | where-to-stay | Santiago：Airport/urban base and day-trip stock already exists. | B |
| punta arenas | punta-arenas | destination | Separate southern gateway worth independent time if itinerary/season warrants; don't rebrand an existing combined Torres del Paine guide. | C |

拠点選定の一次資料: [出典1](https://chile.travel/en/itineraries/from-santiago-to-patagonia-what-to-do-in-chile-in-12-days/) / [出典2](https://chile.travel/paisajes/ciudades/)

### argentina

| Missing guide | Slug | Kind | Why it matters | Priority |
|---|---|---|---|---|
| day trips from bariloche | day-trips-from-bariloche | day-trips | Bariloche：Lake/mountain base, downtown vs lakeshore. | B |
| cordoba | cordoba | destination | Separate city and province logistics; keep Sierras/Alta Gracia separate. | B |
| where to stay bariloche | where-to-stay-bariloche | where-to-stay | Bariloche：Lake/mountain base, downtown vs lakeshore. | B |
| where to stay mendoza | where-to-stay-mendoza | where-to-stay | Mendoza：City logistics vs vineyard lodging; already exact day trips. | B |

拠点選定の一次資料: [出典1](https://www.argentina.travel/novedades/tourist-attractions-in-argentina) / [出典2](https://www.argentina.travel/cordoba/provincia-cordoba)

### brazil

| Missing guide | Slug | Kind | Why it matters | Priority |
|---|---|---|---|---|
| day trips from s o paulo | day-trips-from-s-o-paulo | day-trips | São Paulo：City/night stop near transport versus preferred neighbourhood; day trips covered already. | B |
| recife | recife | destination | Distinct north-east coastal urban base, 2027 event support; account for overlap in adjacent Olinda if covered. | B |
| where to stay s o paulo | where-to-stay-s-o-paulo | where-to-stay | São Paulo：City/night stop near transport versus preferred neighbourhood; day trips covered already. | B |
| where to stay salvador | where-to-stay-salvador | where-to-stay | Salvador：Historic centre vs seaside; exact day trips already exist. | B |

拠点選定の一次資料: [出典1](https://www.visitbrasil.com/en/location/rio-de-janeiro-en/) / [出典2](https://www.visitbrasil.com/pt/2027/recife/)

### colombia

| Missing guide | Slug | Kind | Why it matters | Priority |
|---|---|---|---|---|
| day trips from bogot | day-trips-from-bogot | day-trips | Bogotá：District/access lodging guide distinct, but exact day trips exist. | B |
| day trips from medell n | day-trips-from-medell-n | day-trips | Medellín：Distinct base; exact day trips exist. | B |
| cali | cali | destination | Standalone cultural base; safety screening before lineup (no nearby regional assumption). | B |
| colombia 14 days | colombia-14-days | itinerary | 14日で泊地・日数・空港と移動手段を決める地図付きモデルコース | B |
| where to stay bogot | where-to-stay-bogot | where-to-stay | Bogotá：District/access lodging guide distinct, but exact day trips exist. | B |
| where to stay medell n | where-to-stay-medell-n | where-to-stay | Medellín：Distinct base; exact day trips exist. | B |

拠点選定の一次資料: [出典1](https://colombia.travel/en/where-to-go) / [出典2](https://colombia.travel/en/cali)

### ecuador

| Missing guide | Slug | Kind | Why it matters | Priority |
|---|---|---|---|---|
| ecuador 14 days | ecuador-14-days | itinerary | 14日で泊地・日数・空港と移動手段を決める地図付きモデルコース | B |
| where to stay cuenca | where-to-stay-cuenca | where-to-stay | Cuenca：Historic city/arrival and day trips exist. | B |
| where to stay quito | where-to-stay-quito | where-to-stay | Quito：Base districts and airport, day trips exist. | B |
| day trips from guayaquil | day-trips-from-guayaquil | day-trips | Guayaquil：Conditional city/air gateway; don't recommend under any failed exact route advisory. | C |
| guayaquil | guayaquil | destination | City municipality reports tourism, no authorization to make extant safety claim. If any official source vetoes gate, substitute existing Baños base for planning. | C |
| where to stay guayaquil | where-to-stay-guayaquil | where-to-stay | Guayaquil：Conditional city/air gateway; don't recommend under any failed exact route advisory. | C |

拠点選定の一次資料: [出典1](https://visitquito.ec/es/puntos-de-informacion-turistica-de-quito-tu-mejor-aliado-para-recorrer-la-ciudad/) / [出典2](https://www.cuenca.gob.ec/content/como-llegar) / [出典3](https://guayaquil.gob.ec/turismo-cultura-entretenimiento-economia-guayaquil/)

### bolivia

| Missing guide | Slug | Kind | Why it matters | Priority |
|---|---|---|---|---|
| day trips from uyuni | day-trips-from-uyuni | day-trips | Uyuni：Town lodging versus tour-overland nights; check coverage in existing salar guide. | B |
| bolivia 14 days | bolivia-14-days | itinerary | 14日で泊地・日数・空港と移動手段を決める地図付きモデルコース | B |
| bolivia 7 days | bolivia-7-days | itinerary | 7日で泊地・日数・空港と移動手段を決める地図付きモデルコース | B |
| where to stay la paz | where-to-stay-la-paz | where-to-stay | La Paz：Highland arrival and lodging/transfer split; already exact day trips. | B |
| where to stay sucre | where-to-stay-sucre | where-to-stay | Sucre：Historic-city base; existing exact day trips. | B |
| where to stay uyuni | where-to-stay-uyuni | where-to-stay | Uyuni：Town lodging versus tour-overland nights; check coverage in existing salar guide. | B |
| santa cruz de la sierra | santa-cruz-de-la-sierra | destination | Underrepresented lowland alternative; municipal tourism/visitor services confirmed, city-level 2027 lodging demand unverified. | C |

拠点選定の一次資料: [出典1](https://www.gmsantacruz.gob.bo/Guia-Atencion-Migrante/)

### latin-america hub

| Missing guide | Slug | Kind | Why it matters | Priority |
|---|---|---|---|---|
| 欠落なし | — | — | 現行範囲に重複しない新規項目なし | — |

- 月別とハブは既存資料扱い。ペルー・ボリビア、アルゼンチン・チリ、ブラジル・アルゼンチン・パラグアイ等と重複しない地域案は、現時点で追加しない。
