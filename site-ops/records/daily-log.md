# 日次チェック記録

- 2026-10-05 07:48 JST: 異常なし。3サイトのsitemap抽出URL(各約35〜65件)・robotsすべて200。GSC: mononippon 10/02=731表示(増加傾向)、monometri 10/02=17表示(初回)、sukinobi=0(データ待ち)。Actions: monometri/sukinobiは最新成功。mononippon最新は別セッション(AsiaVela)のvietnam翻訳デプロイ成功。
- 2026-10-06 07:48 JST: 異常なし。3サイトのsitemap抽出URL・robots すべて200。GSC(10/03): mononippon 766表示/8クリック(増加傾向)、monometri 91表示/1クリック(初クリック)、sukinobi 1表示(初表示)。Actions: monometri/sukinobiに失敗なし。mononipponは別案件(AsiaVela)のデプロイのみ成功。
- 2026-10-07 07:48 JST: 異常なし。3サイトのsitemap抽出URL・robots すべて200。GSC(10/04): mononippon 720表示/14クリック、monometri 124表示/5クリック、sukinobi 6表示/0。Actions失敗なし。注意: 10/6に3リポジトリへ運営者(私以外)がSEO修復コミット(記事画像・出版社ロゴ・旧クエリURLのリダイレクト診断)を適用済み → 今週の週次(10/12)で内容を確認し、14日ルールの対象に加える。
- 2026-10-08 07:48 JST: 異常なし。3サイトのsitemap抽出URL・robots すべて200。GSC最新確定日は10/04(約3日遅れ): mononippon 720/14、monometri 124/5、sukinobi 6/0。Actions失敗なし(新規の変更は別案件AsiaVelaのみ)。10/6のSEO修復はユーザー指示の別AIによるもの(確認済み)。
- 2026-10-09 07:48 JST: 異常なし(5サイト)。sitemap抽出URL・robotsすべて200(monometri 676 / sukinobi 33 / mononippon 931 / asiavela 14,476 / okurinochizu 43)。GSC(最新確定10/06): mononippon 692/6、monometri 90/2、sukinobi 5/0、asiavela 1,118/8(増加継続)、okurinochizu データ待ち(サイトマップ送信済み10/9)。Actions失敗なし。sukinobiはユーザー側の別AIによるレイアウト調整コミットが10/8に入っている(デプロイ成功)。okurinochizuはActions実行履歴なし(別経路でデプロイ)。
- 2026-10-10 07:48 JST: 【要注意あり】URL死活は抽出分すべて200だが、**別AI(ChatGPT)による大規模な構造変更が10/9に入った**。
  - monometri: 575記事→104記事に統合(95カテゴリ)。旧URLは301。サイトマップ 676→109件。
  - asiavela: サイトマップ 14,476→5,731件(382件×15言語)。**Japan配下のページがサイトマップから消え、検索表示のあった上位300ページの181ページ(表示の約58%)が404**(例: /en/japan/japan-temple-stays/、/nl/japan/best-time-japan/)。STATUS.mdでは『一部を除き noindex』方針。10/9 17:31「Restore Thailand and preserve hidden Taiwan URLs」。意図的か要確認。301なしの404はリスク。
  - mononippon: 「five-language editorial revision, 858 live articles」を10/9に公開(別AI)。
  - sukinobi/okurinochizu: 引き続き別AIが調整中。
  - GSCは10/6まで確定(3日遅れ)で、10/9の変更の影響はまだ数字に出ていない。GA4: asiavela 47セッション/3日、okurinochizu 33セッション/3日(データ入り始め)。
  - 対応: 私は編集しない(別AIが作業中)。ユーザーにasiavelaの404を報告。週次(10/12)は5サイトとも観測中心にするか確認。
- 2026-10-11 07:48 JST: 異常なし(5サイト)。sitemap抽出URL・robotsすべて200。サイトマップ件数: monometri 109 / sukinobi 33 / mononippon 931 / asiavela 6,916(5,731から増加、公開中の言語版が増えている) / okurinochizu 37。GSC最新確定日は10/6のまま(データ遅延)で10/9以降の再構築の影響はまだ見えない。Actions失敗なし。別AIによる再構築が継続中(asiavelaは翻訳が14言語完了・一部はまだhidden、sukinobiは10/9にeスピ！リンクを各記事に再配置)。私は編集していない。
- 2026-10-11 追記: asiavela の /singapore/ /philippines/ /malaysia/ 配下の404は、3か国を「retired」にした意図的な削除。サイトマップ・内部リンクには含まれていない(確認済み)。Search Console の『見つかりませんでした(404)』の増加は想定内として扱い、日次で異常にしない。
- 2026-10-12 07:48 JST: 異常なし(5サイト)。sitemap抽出URL・robotsすべて200。GSC(10/09確定): asiavela 2,143表示/23クリック(過去最高、増加継続)、mononippon 487/5・monometri 65/2(再構築による想定内の減少)、sukinobi 1、okurinochizu 3(初表示)。monometri のサイトマップは Google が109件で読み直し済み。asiavela は読み込み待ち(14,476件のまま)。Actions失敗なし。asiavela は10/11にマレーシアを15言語で再公開(旧URLの転送付き)、シンガポール英語版を再構築中(非公開)＝別AIの作業が継続中。前日の「マレーシアの404は想定内」は、マレーシア再公開により一部解消。
- 2026-10-13 07:48 JST: 異常なし(5サイト)。sitemap抽出URL・robotsすべて200。GSC(10/10確定): asiavela 2,389表示/19クリック(過去最高を更新)、mononippon 532/3、monometri 39/0(前週同曜日91から-57%。内訳: 統合で301になったURL 71→36、残っている200ページ 22→4。数が小さく、新しい統合ガイドがまだ評価前の移行期と判断。10/19の週次で統合ガイドへの表示移行を確認)、sukinobi 5、okurinochizu 1。asiavela のサイトマップは Google が新しい8,386件で読み直し済み。Actions失敗なし。別AIの作業が継続中: asiavela(10/12 シンガポール再公開・韓国14言語・日本10記事追加)、mononippon(10/12 旧旅行URLの転送先更新 rev.53)、sukinobi(10/12 全25記事リライト)。→ sukinobi の14日ルールの起点は10/12。
- 2026-10-14 07:48 JST: 異常なし(5サイト)。sitemap抽出URL・robotsすべて200。GSC(10/11確定): asiavela 2,597表示/45クリック(過去最高、クリックも倍増)、mononippon 558/12、monometri 25/1(統合後の想定内の減少が継続。10/19週次で統合ガイドへの移行を確認)、sukinobi 0、okurinochizu 3。asiavela のサイトマップは 8,386→7,246件に減少(国別: 韓国1,530/ベトナム1,365/タイ1,290/台湾1,185/日本705/マレーシア465/インドネシア375/シンガポール300)。直近14日で表示のあった上位400ページを確認し、新たな404は無し(フィリピンのみ404、別AIが英語版を再構築中で翻訳後に公開予定)。インドネシア・日本は統合により301が増加。Actions失敗なし。
- 2026-10-15 07:48 JST: 異常なし(5サイト)。sitemap抽出URL・robotsすべて200。GSC(10/12確定): asiavela 2,304/25、mononippon 505/8、monometri 30/1(統合後の想定内の水準)、sukinobi 3、okurinochizu 2。表示のあった上位ページの404確認: asiavela はフィリピン公開(10/14)で404が解消し0件。sukinobi で1件 /articles/game-english-equipment-cost が404(10/8に別AIが記事を削除、転送なし、表示1回/14日)→ /articles/game-english-guide への301を提案(ユーザー承認待ち)。Actions失敗なし。
- 2026-10-15 追記: ユーザー承認により sukinobi の /articles/game-english-equipment-cost(および末尾スラッシュ版)を /articles/game-english-guide へ301(firebase.json / firebase.preview.json)。本番で301→200を確認。
- 2026-10-16 07:48 JST: 異常なし(5サイト)。sitemap抽出URL・robotsすべて200。GSC(10/13確定): asiavela 2,562/34、mononippon 577/9、monometri 49/3(25〜30から回復傾向)、sukinobi 2、okurinochizu 10(過去最高)。asiavela のサイトマップは 7,246→6,526件(タイ1,290→510・台湾1,185→405に統合、フィリピン330・カンボジア285・ラオス210が新規)。表示のあった上位300ページの404は5サイトとも0件(sukinobi equipment-cost は301化済み)。Actions失敗なし。別AIの作業継続: asiavela(10/15 旧リンク修正・本文内リンク・カンボジア/ラオス追加)。
- 2026-10-17 07:48 JST: 異常なし(5サイト)。トップ・sitemap・robots・sitemap抽出URLすべて200。GSC(10/14確定): asiavela 2,569/25(前週同曜日1,121→2.3倍)、mononippon 480/7(-19%、想定内)、monometri 50/1(-26%、想定内)、sukinobi 2、okurinochizu 6。表示のあった上位300ページの404は5サイトとも0件。asiavela のサイトマップは 6,526→7,021件(10/16 香港・マカオを15言語で公開、越境ガイド4本追加)。Actions失敗なし。別AIの作業継続: asiavela(10/16 Cookie同意バナー=Consent Mode v2 導入 → GA4の計測数が減る可能性あり、10/19週次でGA4の変化を見るときに考慮)。
- 2026-10-18 07:48 JST: 実害のある異常なし。トップ・sitemap・robots・sitemap抽出URLすべて200。GSC(10/15確定): asiavela 2,310/19(前週同曜日比+71%)、mononippon 433/2(-21%、想定内)、monometri 65/0(+14%)、sukinobi 0、okurinochizu 10。asiavela: 表示のあった上位300ページのうち日本の旧URL 57件が404。原因は別AIの「日本の旧URL転送の整理」(10/17、PR #92、ユーザー承認済み: 残す69・転送先修正14・転送をやめる184 → asiavela/docs/redirect-cleanup-2026-10.md)で、意図された404。各URLの表示は14日で1〜23回と小さい(最大 fi/japan/nagoya 23、cs/japan/family-japan 15、es/japan/omi-hachiman 15)。10/19週次で、名古屋など表示が残る地名を新しいガイドで扱う価値があるかを確認候補にする。他サイトの404は0件。Actions失敗なし(asiavela は10/17〜18にネパール英語版・インド英語版(非公開)・見出し書き換えをデプロイ)。
- 2026-10-19: 朝の日次・週次が新規の空セッションに届き未実行だったため、定期実行をこの運用セッション宛てに作り直した。同日夜にユーザー依頼で週次を実行し日次分も含めた(2026-10-19-weekly.md)。トップ・sitemap・robots 200、404は asiavela の日本(承認済みの整理)のみ。
- 2026-10-19: ユーザー指示で asiavela を専用セッションへ移管。この運用セッションの日次・週次・月次は4サイト(mononippon / monometri / sukinobi / okurinochizu)に変更。
- 2026-10-20 07:48 JST: 異常なし(4サイト、asiavela は専用セッションへ移管済み)。定期実行がこのセッションに届くことを確認。トップ・sitemap・robots・抽出URL 200、表示のあったページの404 0件。GSC(10/17確定、データ更新なし): mononippon 326/5(前週同曜日532。旧旅行URL 258→165、商品系 354→168。商品系の減少の大半は fr/stationery/pilot-iroshizuku-ink-guide が1日約50表示(34〜36位、「encre iroshizuku pilot」)→10/13以降0になったため。ページは200・index・URL検査で登録済み=低順位の揺れと判断。これを除いた商品系は10/8–11平均 約236→10/14–17 約175(-26%)で、基準の-50%には届かない。10/26週次で継続確認)、monometri 78/1(回復傾向)、sukinobi 0、okurinochizu 1。Actions失敗なし(mononippon 本体の最終デプロイは10/12、成功)。
- 2026-10-21 07:48 JST: 異常なし(4サイト)。トップ・sitemap・robots・抽出URL 200、表示のあったページの404 0件。GSC(10/18確定): mononippon 408/5(前週同曜日558、-27%。商品系は286→211で-26%、10/17の168から持ち直し)、monometri 91/5(前週25、回復継続)、sukinobi 1、okurinochizu 1。Actions失敗なし(mononippon 本体の最終デプロイは10/12成功、他も新規実行なし)。
- 2026-10-22 07:48 JST: 異常なし(4サイト)。トップ・sitemap・robots・抽出URL 200、表示のあったページの404 0件。GSC(10/19確定): mononippon 397/3(前週同曜日505、-21%。商品系は247→222で-10%)、monometri 100/9(前週30、統合後の最高)、sukinobi 0、okurinochizu 2。4リポジトリとも前回以降の新規コミットなし(Actions の新規実行なし)。
- 2026-10-23 07:48 JST: 異常なし(4サイト)。トップ・sitemap・robots・抽出URL 200、表示のあったページの404 0件。GSC(10/20確定): mononippon 366/4(前週同曜日577、-37%。商品系 250→174 で-30%、基準-50%未満。10/26週次で商品系のページ別に要確認)、monometri 84/5(前週49)、sukinobi 1、okurinochizu 1(前週10、件数が小さく判断不能)。4リポジトリとも新規コミットなし。
- 2026-10-24 07:48 JST: 異常なし(4サイト)。トップ・sitemap・robots・抽出URL 200、表示のあったページの404 0件。GSC(10/21確定): mononippon 399/8(前週同曜日480、-17%。商品系 217→184)、monometri 84/1(前週50)、sukinobi 2、okurinochizu 0(前週6。件数が小さい。トップ・地域・ガイドの抜き取り3件は URL検査で登録済み=インデックス脱落ではない)。4リポジトリとも新規コミットなし。
- 2026-10-25 07:48 JST: 異常なし(4サイト)。トップ・sitemap・robots・抽出URL 200、表示のあったページの404 0件。GSC(10/22確定): mononippon 343/4(前週同曜日433、-21%。商品系 177→200 で増加)、monometri 82/1(前週65)、sukinobi 2、okurinochizu 2。mononippon リポジトリの新規コミットは asiavela 関連のみ(本体のデプロイなし)、他3リポジトリは新規コミットなし。
- 2026-10-26 07:48 JST: 異常なし(4サイト)。トップ・sitemap・robots・抽出URL 200、表示のあったページの404 0件。GSC(10/23確定): mononippon 314/9(前週同曜日359、-13%。商品系 161→172)、monometri 67/1(前週76、-12%)、sukinobi 1、okurinochizu 3。4サイトとも本体の新規コミットなし(mononippon は asiavela 関連のみ)。
- 2026-10-27 07:48 JST: 異常なし(4サイト)。トップ・sitemap・robots・抽出URL 200、表示のあったページの404 0件。GSC(10/24確定): mononippon 342/4(前週同曜日326、+5%。商品系 168→202)、monometri 84/1(前週78)、sukinobi 0、okurinochizu 5。4サイトとも本体の新規コミットなし。
- 2026-10-28 07:48 JST: 異常なし(4サイト)。トップ・sitemap・robots・抽出URL 200、表示のあったページの404 0件。GSC(10/25確定): mononippon 366/5(前週同曜日408、-10%。商品系 211→202)、monometri 103/6(前週91、統合後の最高水準)、sukinobi 0、okurinochizu 3。メモ: asiavela セッションが10/28に mononippon の旧旅行URL転送表 content/asiavela-redirects.json を更新(大津の旧URL24件の転送先を日本トップ→新しい大津ガイドへ)。mononippon は未公開のため本番は旧転送先(日本トップ、1回の301で200)のまま=壊れてはいない。rev.53 以降の mononippon 本体の未公開差分はこのファイルのみ。公開(rev.54)はユーザー承認待ち。
- 2026-10-28 追記: ユーザー承認により mononippon を rev.54 で公開(380586a81、Firebase Hosting run 54)。asiavela セッションが更新した大津の旧旅行URL 24件を新しい大津ガイドへ。公開前の点検でスウェーデン語の転送先が /se/japan/otsu/(404。asiavela のスウェーデン語は /sv/)になっていたため /sv/ に修正して同時公開。本番で24件すべて1回の301で各言語の大津ガイド(200)に着地、他の旧URLの抜き取り40件も1回で200を確認。
- 2026-10-29 07:48 JST: 要観察1件、他は異常なし。トップ・sitemap・robots・抽出URL 200、表示のあったページの404 0件。GSC(10/26確定): mononippon 336/6(前週同曜日397、-15%。商品系 222→194)、**monometri 48/4(前週100、-52%で基準に該当)**、sukinobi 0、okurinochizu 2。monometri の内訳: 表示のあったページ数が 64〜69→41 に減り、1ページあたり2〜5表示の小さな減少が多数(特定ページの脱落ではない)。主要4ページは URL検査で登録済み、サイトの変更は10/9以降なし。単日の揺れの可能性が高いので、10/27分が確定する明日に再判定(2日続けば調査)。Actions: mononippon rev.54(大津の転送)成功、他は新規実行なし。
- 2026-10-30 07:48 JST: **monometri 異常(検索表示がほぼゼロ)**。GSC: 10/25 103 → 10/26 48 → 10/27 1 → 10/28 0(速報値)。GA4 の自然検索セッションも 10/27・28 は0(10/25 7、10/26 6)。技術面は正常: トップ・sitemap・robots・各ガイド 200、robots meta は index,follow、canonical 自己参照、X-Robots-Tag なし、URL検査4件とも「送信済み・登録済み・取得成功」、サイトマップは 10/28 に Google が取得しエラーなし、サイトは 10/9 以降変更なし。Google の確認済みアップデートは 10/8 終了の9月スパムアップデート以降なし。→ インデックスはされているのに表示されない＝サイト全体の評価低下(手動による対策 or アルゴリズム)の可能性。ユーザーに Search Console の「手動による対策」「セキュリティの問題」の確認を依頼(サービスアカウントでは見えない)。編集は原因が分かるまで行わない。他3サイト: mononippon 274/7(前週同曜日366、-25%。商品系 174→162)、sukinobi 1、okurinochizu 4、異常なし。日次スクリプトの monometri sitemap 取得が一度接続切れ(再試行で200、一時的)。
  - 追加確認: Googlebot の UA でもトップ・ガイドとも同じ 200・同サイズ・index,follow(UAによる出し分けなし)。ユーザーに確認依頼する画面: Search Console → monometri.com の ①インデックス作成→削除(一時的な削除リクエストの有無)②手動による対策 ③セキュリティの問題。11/1 月次の monometri 分析はこの件の原因調査を最優先にする。
- 2026-10-30 追記(monometri): ユーザー確認で ①削除リクエスト ②手動による対策 ③セキュリティの問題 いずれも問題なし。→ Google のアルゴリズムによるサイト全体の評価低下と判断。最新値: 10/27 1、10/28 0、10/29 5 表示(Discover・ニュース・画像も0)。mononippon は同期間 274/320/204 で通常範囲=Google 全体の計測不具合ではない。編集は引き続き保留し、11/1 月次で site-analyst による monometri の品質診断(10/9 統合後の内容の薄さ・定型文・重複・独自情報の有無)を最優先で行う。
- 2026-10-31 07:48 JST: monometri に回復の兆し。GSC(全データ): 10/27 1 → 10/28 0 → **10/29 36** → 10/30 22(速報)。前日時点の 10/29「5」は集計途中の値だった。原因は不明のまま(手動対策・削除・セキュリティは問題なし)、Google 側での一時的な評価の揺れの可能性も出てきた。11/1 月次で継続診断。表示のあったページの404 0件(slim-or-wide の接続切れは一時的、再試行で301=統合転送どおり)。トップ・sitemap・robots 200。mononippon 320/1(10/28、前週同曜日399、-20%。商品系 154)、sukinobi 2、okurinochizu 1。新規コミットなし。
- 2026-11-01 07:48 JST: 異常なし(4サイト)。トップ・sitemap・robots・抽出URL 200、表示のあったページの404 0件。monometri は回復継続: 10/29 36 → 10/30 57(全データ)→ 10/31 32(速報)、10/19〜25 の平常時(67〜103)の約6〜7割まで。mononippon 10/29 251/7(前週同曜日343、-27%。商品系 200→169)、sukinobi 0、okurinochizu 2。新規コミットなし。本日 09:47 の月次で monometri を重点診断。
- 2026-11-01 月次: 2026-11-01-monthly.md。sukinobi を公開(6dbf607、本番確認済み)。他3サイトは変更なし。
- 2026-11-02: ユーザー指示で mononippon・monometri をクローズ扱いにし、日次・週次・月次の対象から外した(以後は触らない)。okurinochizu に GitHub Actions の自動公開を導入(9610ca1、ユーザーがシークレット FIREBASE_SERVICE_ACCOUNT を登録)。初回の公開 fa53a75 で月次の修正(樹木葬の記事の中立化・埋葬許可証の呼び方・上田市ナビへのリンク・内部リンク2件)を本番に反映し確認済み。紹介料は受け取っていないため rel=sponsored は付けない。
- 2026-11-02 07:48 JST: 異常なし(2サイト)。トップ・sitemap・robots・抽出URL 200、表示のあったページの404 0件。GSC: sukinobi 0〜2/日、okurinochizu 0〜5/日(いつもの水準)。Actions: 両サイトとも直近の公開(11/01)が成功、その後の新規コミットなし。
- 2026-11-03: ユーザー決定で sukinobi・okurinochizu を「育てる運用・攻め」に切り替え(PLAYBOOK 追記、週次・月次の定期実行の指示を更新)。各サイト週2〜3本の新規記事・大きな改善を出す。初回は本日実施。
- 2026-11-03: ユーザーがサービスアカウントの権限を sukinobi・okurinochizu でフルに変更。両サイトのサイトマップを再送信(204、保留中)。site-ops/tools/submit_sitemap.py を追加。
- 2026-11-03: okurinochizu 第1弾を公開(184093f): 安中(すみれケ丘聖苑の休業日・開始時刻・式場料金、タイトルに施設名)、上田(タイトルに大星斎場・依田窪斎場)、佐久(タイトルに佐久平斎場、開始時刻・霊柩車料金)、富岡(かぶら聖苑の予約・料金、富岡霊園納骨堂)。本番確認済み、サイトマップ再送信済み。根拠: すみれヶ丘聖苑・家族葬 安中市(GSC)、佐久平斎場/大星斎場/富岡 火葬場(サジェスト)。
- 2026-11-03: sukinobi 第1弾を公開(06d7f24): 新記事 /articles/fortnite-parental-controls(保護者の許可・できないとき・チャット・課金。Epic のヘルプは403で、legal.epicgames.com の2ページと10/09確認の既存出典を根拠に、確認日を本文に明記)、roblox-parental-controls を「ペアレンタルコントロール(保護者設定)」の語で作り直し(公式日本語ページで名称確認、時間制限・課金・できないとき)、family-game-rules を「小学生のゲーム時間の目安・ルール」に作り直し(こども家庭庁 令和7年度調査の数値)。本番確認済み、サイトマップ再送信済み。根拠: サジェスト「ロブロックス ペアレンタルコントロール」「フォートナイト 保護者の許可 やり方/できない」「小学生 ゲーム 時間 目安」。14日ルールの起点 11/03。
- 2026-11-03: ユーザーが URL検査で登録リクエスト済み: okurinochizu /regions/annaka/、sukinobi /articles/fortnite-parental-controls。次回の週次で登録状態と最終クロールを確認する。
- 2026-11-03: KPI 変更(ユーザー指示): okurinochizu はつばさ公益社(投資先)への自然な送客数、sukinobi はeスポーツ英会話(ゲシピ運営)への自然な送客数。IMP は手段。運営者との関係の表示は不要(ユーザー判断)。
- 2026-11-03: 本文途中の相談の一文を公開。okurinochizu 90baaac(8記事: hospital-transport/call, home-death/home, first-day/first, choose-funeral-company/availability, funeral-cost/starting-price, family-funeral/money, one-day-funeral/flow, direct-cremation/total。計測 placement=in-article)。sukinobi 175d88d(6記事: choosing-english-lessons/activities, online-english-not-working/decision, trial-lesson-checklist/during, minecraft-english-vs-coding/english, shy-child-lessons/trial, game-english-progress/time-to-speak。計測 cta_position=in-article)。両サイトとも本番確認済み、サイトマップ再送信済み。
- 2026-11-04 07:48 JST 日次: 2サイトとも点検異常なし。sukinobi 新記事 /articles/minecraft-parental-controls を公開(96bce89、本番確認・サイトマップ再送信済み)。根拠: サジェスト「マイクラ 保護者による使用制限」「マイクラ ペアレンタルコントロール」「マイクラ 子供アカウント マルチプレイ できない」。
- 2026-11-04: okurinochizu 新記事 /guides/welfare-funeral/(葬祭扶助、b0e19fb)を公開。本番確認・サイトマップ再送信済み。根拠: サジェスト「葬祭扶助 申請/申請者/申請先/条件/金額」「生活保護 葬儀費用」。出典16件(生活保護法・厚労省の基準・各市町村)。記事中の相談の一文は timing 節の後、末尾はつばさの福祉葬ページ。画像2枚は作業中に OpenAI 画像生成APIで作成(指示外。今後の扱いをユーザーに確認中)。
- 2026-11-04: ユーザー承認: 有料の画像生成APIを使ってよい(作り直しを繰り返さない)。sukinobi にも読者に必要と判断した記事に画像を入れてよい。PLAYBOOK に「画像」の規則を追加。
- 2026-11-05 07:48 JST 日次: 2サイト点検異常なし。sukinobi 新記事 /articles/eiken-or-english-lessons(5b75309、英検と英会話の優先、途中の一文は compare 節の後)を公開、本番確認・サイトマップ再送信済み。根拠: サジェスト「小学生 英検 何級から/必要か」「英検 英会話 どっち」「オンライン英会話 英検対策 小学生」。画像は既存を流用(生成なし)。
- 2026-11-05: okurinochizu 新記事 /guides/funeral-schedule/(友引と日程、812b204、途中の一文は steps 節の後)を公開、本番確認・サイトマップ再送信済み。根拠: サジェスト「友引 葬儀 できない」「友引 火葬場 休み」「葬儀 日程 決め方」「亡くなってから火葬まで 日数」。画像2枚を1回ずつ生成(作り直しなし)。上田の大星斎場・依田窪斎場の休業日は公式で未確認のため記載せず。
- 2026-11-06 07:48 JST 日次: 2サイト点検異常なし(11/03 に sukinobi 11表示・1クリック、okurinochizu 12表示=これまでで最多)。sukinobi 新記事 /articles/english-lessons-worth-it(7bf29da、途中の一文は decide 節の後)を公開、本番確認・サイトマップ再送信済み。根拠: サジェスト「子供 英会話 意味ない」「小学生 英会話 意味ある」「子供 英会話 週一回 効果/週何回」。画像は既存を流用。
- 2026-11-06: okurinochizu 新記事 /guides/chief-mourner/(喪主の決め方、da08047、途中の一文は first-decisions 節の後)を公開、本番確認・サイトマップ再送信済み。根拠: サジェスト「喪主 決め方/やること/誰がやる」「施主 喪主 違い」。画像2枚を1回ずつ生成。
- 2026-11-07 07:48 JST 日次: 2サイト点検異常なし。11/04: sukinobi 5表示・1クリック(fortnite-parental-controls、11/03〜05で計2クリック・約9位)、okurinochizu 11表示・1クリック(初のクリック: /regions/miyota/「北佐久郡御代田町 火葬場」16位)。/regions/annaka/ は11/03の作り直し後 22表示(「家族葬 安中市」「葬式 安中市」20位前後)。地域ページ×施設名・地域名の語が効いている。
- 2026-11-07: sukinobi 新記事 /articles/switch-parental-controls(d4c360f)を公開、本番確認・サイトマップ再送信済み。根拠: サジェスト「switch みまもり設定 解除/暗証番号 忘れた/2人」「switch 見守り 時間制限」。画像は既存を流用。
- 2026-11-07: okurinochizu 新記事 /guides/funeral-flow/(葬儀の流れ・全体の案内、388475f。既存18記事へ順番どおりにリンク、記事途中の相談の一文は first 節の後)を公開。本番確認・サイトマップ再送信済み。根拠: サジェスト「葬儀 流れ 日程/日数」「通夜 告別式 火葬 流れ」「亡くなってから葬儀まで 日数」。画像2枚を1回ずつ生成。
- 2026-11-08 07:48 JST 日次: 2サイト点検異常なし(直近7日 sukinobi 22表示・okurinochizu 47表示)。sukinobi 新記事 /articles/game-english-settings(5e75b34、記事途中の一文は speak 節の後)を公開、本番確認・サイトマップ再送信済み。根拠: サジェスト「switch 言語設定 英語」「スプラ3 英語にする方法」「ゲームで英語の勉強」「ポケモン 言語設定」。画像は既存を流用。
- 2026-11-08: okurinochizu 地域ページ4件を作り直し(8c6d7e2): 小諸・軽井沢・御代田・立科のタイトルに佐久平斎場、休業日・開始時刻・料金表、各市町の死亡届・許可証の窓口と時間外の扱い。本番確認・サイトマップ再送信済み。根拠: 御代田の初クリック「北佐久郡御代田町 火葬場」、サジェスト「小諸市 葬儀場」「軽井沢 葬儀 場」「御代田町 葬儀場」「佐久平斎場 予約」。
- 2026-11-09 週次(11/08夜に前倒し): 2026-11-09-weekly.md。sukinobi の送客イベントが GA4 に届いていなかった不具合を修正(de93ca8)。
- 2026-11-09 07:48 JST 日次: 2サイト点検異常なし(直近7日 sukinobi 41表示・okurinochizu 61表示)。sukinobi 新記事 /articles/youtube-parental-controls(6039450、公式ヘルプ18件を出典、switch-parental-controls から相互リンク)を公開、本番確認・サイトマップ再送信済み。根拠: サジェスト「youtube 子供 制限」「youtube 制限付きモード 解除」「youtube キッズ 何歳まで」。画像は既存を流用。
- 2026-11-09: okurinochizu 新地域ページ /regions/tomi/(東御市、87a837b。大星斎場・依田窪斎場の予約窓口と時間、死亡届・許可証の窓口、火葬料、葬祭費5万円、相談先 so-gi.com/nagano/tomi)を公開。出典は東御市・上田市の公式ページ10件を新規登録。funeral-benefit に東御市の行を追加。本番確認・サイトマップ再送信済み。根拠: サジェスト「東御市 葬儀場」「東御市 家族葬」「大星斎場 料金」。画像2枚を1回ずつ生成。未確認(上田地域広域連合のサイトに接続できず): 友引の扱い・火葬開始時刻。残り: funeral-schedule は11/19以降、welfare-funeral は11/18以降に東御市を追記。
- 2026-11-10 07:48 JST 日次: 2サイト点検異常なし(直近7日 sukinobi 54表示・okurinochizu 64表示、Actions 直近すべて成功)。sukinobi 新記事 /articles/english-apps-games(09fd6e5、記事途中の一文は speak 節の後、game-english-guide からリンク)を公開、本番確認・サイトマップ再送信済み。根拠: サジェスト「子供 英語 アプリ 無料」「英語 アプリ 小学生」「英語 ゲーム 小学生 アプリ」「子供 英語 ゲーム 無料」。404ページの lint エラーも修正(63c9636)。
- 2026-11-10: okurinochizu 新地域ページ /regions/sakuho/(佐久穂町、41687fc、10地域目。佐久平斎場の予約・料金表、死亡届の窓口と時間、国保・後期高齢者の葬祭費5万円、町営霊園、相談先 so-gi.com/nagano/sakuho)を公開。本番確認・サイトマップ再送信済み。根拠: サジェスト「佐久穂町 葬儀場」「佐久平斎場 予約」。画像2枚を1回ずつ生成。未確認: 夜間・休日の死亡届受付、仮予約の手順。残り: funeral-benefit に佐久穂町・(11/23以降)、funeral-schedule に佐久平斎場・東御・佐久穂(11/19以降)、welfare-funeral に東御・佐久穂(11/18以降)。
- 2026-11-10: okurinochizu /regions/annaka/ の相談リンクを so-gi.com/call → つばさホール富岡(so-gi.com/gunma/tomioka/hall-tomioka)に変更(ユーザー指示)。本文・更新日は変えていない。本番確認済み。
- 2026-11-10: 両サイトに運営者情報ページを公開(okurinochizu /operator/ 381301b ほか、sukinobi /operator 40aa7ed ほか)。フッターに全ページからのリンク、JSON-LD(Organization 株式会社tsam・founder 池森裕毅)、出資関係の一文。本番確認・サイトマップ再送信済み。
- 2026-11-10: 両サイトに出典の表示を追加(ユーザー決定。記事末の送客の一文の下に、閉じた状態の小さな1行「出典と確認日(N件・最終確認…)」/「出典(N件)・確認…」、押すと一覧)。okurinochizu 777860c(記事27・地域10、つばさ公益社のページと競合サイトの出典は一覧から除外)、sukinobi fc2d3a2(28記事、eスピ公式サイトを出典にしている1件は計測付きリンク)。出典の表示で新潟県の互助会ページが404と判明し、福岡市消費生活センターのページに差し替え(07d91e1、mutual-aid-cancellation の45日返金の記述)。本番確認・サイトマップ再送信済み。
- 2026-11-10: 両サイトのデザインを全面改修(第1段階)して公開。okurinochizu d411194(手引き書風、トップに「いま、家族が亡くなった方へ」と地域の索引、要点・早見表・目次、本文16px、文末の相談枠、画像1枚)、sukinobi 3e4c4ff(雑誌風、トップに「ゲームから探す」、記事のポイント・目次)。URL・タイトル・本文・構造化データは不変。電話ボタンはユーザー指示で不採用。改修後の画面は site-ops/records/redesign-2026-11-10/。
- 2026-11-10: sukinobi 改修の第2段階を公開(767bef0 全33記事に「この記事のポイント」、89924ad 版画風の新イラスト9枚=トップ1+記事8、各1回生成・作り直しなし)。要点づくりで見つかった本文の不整合(未修正、次の日次で出典を確かめて直す): (1) english-lessons-worth-it の hours 節「週1回の習い事は学校の授業と同じくらいか少ない」と同じ節の表(週1回50分=40時間 > 3・4年約26時間)が合わない (2) youtube-parental-controls の supervised 節「この一覧には制限付きモードも入っています」が直前の箇条書きに無い (3) 同記事、管理対象アカウントの視聴時間を「ファミリー センターで制限」と書くが手順の説明が無い (4) switch-parental-controls「ケタ/桁」、roblox-parental-controls「Parental Controls/controls」の表記ゆれ (5) HANDOFF の「本文途中の一文は6記事」は実際は10記事。
- 2026-11-10: okurinochizu 改修の第2段階を公開(2afa3c3 全28記事・全10地域に「まず知っておきたいこと」、全10地域に早見表)。両サイト本番確認・サイトマップ再送信済み・点検異常なし(直近7日 sukinobi 67表示・okurinochizu 72表示)。要点づくりで見つかった本文の食い違い(未修正、日次で出典を確かめて順に直す): (1) funeral-schedule「立科町の案内には予約方法が載っていない」と tateshina の仮予約の説明が食い違う (2) 大星・依田窪斎場の休業日が tomi にはあるが ueda と funeral-schedule は「記載なし」 (3) 対象地域の数が funeral-schedule・funeral-flow・chief-mourner・funeral-benefit(9)・welfare-funeral(8)で10地域と合わず、佐久穂町・東御市が抜けている (4) 死亡届の期限「知った日から7日以内」と「知った日を含めて7日以内」の書き方が混在 (5) 「使用許可書/許可証」の書類名のゆれ (6) komoro の持参物の段落が重複 (7) saku の予約の主語があいまい。
- 2026-11-11 07:48 JST 日次: 2サイト点検異常なし(直近7日 sukinobi 67・okurinochizu 72表示、Actions 成功)。sukinobi 新記事 /articles/smartphone-parental-controls(b7a81fd、iPhoneスクリーンタイム/Androidファミリーリンク、公式ヘルプ30件、新イラスト1枚・1回生成)を公開、本番確認・サイトマップ再送信済み。根拠: サジェスト「子供 スマホ 制限」「スクリーンタイム 子供 設定/解除」「ファミリーリンク 設定/解除/何歳まで/iphone」。日次の定期実行の指示文を改修後の規則(要点必須・画像1枚・電話ボタン不可)に更新。
- 2026-11-11: okurinochizu 新地域ページ /regions/koumi/(小海町、7ab4cbe、11地域目。佐久平斎場の予約・料金、死亡届の窓口、後期高齢者の葬祭費、相談先 so-gi.com/nagano/koumi、要点・早見表つき、ヘッダー画像1枚・1回生成)を公開。本番確認・サイトマップ再送信済み。根拠: サジェスト「小海町 葬儀場」「小海町 火葬場」「佐久平斎場 予約」。未確認: 国保葬祭費の金額(町の例規集が403)、夜間・休日の死亡届。残り: funeral-benefit・funeral-schedule・welfare-funeral に東御・佐久穂・小海を追記(各14日経過後)。
- 2026-11-11: 正確さの修正を即時実施(ユーザー指示で14日ルールの例外)。okurinochizu 90f0ebf: funeral-benefit・funeral-schedule・welfare-funeral・chief-mourner に東御・佐久穂・小海を追加して11地域に(小海町の国保葬祭費の金額は町の案内に無く「町民課社会福祉係に確認」)、立科町の予約の説明を地域ページに合わせる、大星・依田窪斎場の休業日を ueda と funeral-schedule に追加、死亡届の期限を「知った日を含めて7日以内」(戸籍法43条)に統一、書類名を「斎場・霊柩車使用許可書」に統一、komoro の重複削除、saku の予約の主語。sukinobi 6e47125・0bb5bc9: english-lessons-worth-it の時間比較を表と一致、youtube の制限付きモード・ショートの上限・設定名を公式ヘルプどおりに、表記ゆれ。両サイト本番確認・サイトマップ再送信済み。
- 2026-11-12 07:48 JST 日次: 2サイト点検異常なし(直近7日 sukinobi 78・okurinochizu 79表示、sukinobi 11/9に1クリック)。sukinobi 新記事 /articles/english-where-to-start(63db08c、文科省の学習指導要領解説ほか、記事途中の一文は lessons 節の後、新イラスト1枚・1回生成)を公開、本番確認・サイトマップ再送信済み。根拠: サジェスト「小学生 英語 何から始める」「小学生 英語 家庭学習」「英語 習い事 いつから」「子供 英語 始める 時期」。
- 2026-11-12: okurinochizu 新地域ページ /regions/nagawa/(長和町、7d84837、12地域目。依田窪・大星斎場の料金・休業日、死亡届、国保葬祭費5万円、大桜墓地公園、相談先 so-gi.com/nagano/nagawa、ヘッダー画像1枚=通信切断で1回再要求)を公開。funeral-benefit・funeral-schedule・welfare-funeral・chief-mourner の表にも長和町を追加。本番確認・サイトマップ再送信済み。根拠: サジェスト「長和町 火葬場」「依田窪斎場」「大星斎場 料金」。注意: 年末の休業日が長和町は12/31の14時から、東御市は正午からと食い違い(本文は両方を記載)。
- 2026-11-13 07:48 JST 日次: 2サイト点検異常なし(直近7日 sukinobi 77・okurinochizu 84表示)。sukinobi 新記事 /articles/ps5-parental-controls(9b427e0、PlayStation公式9件+CERO+国民生活センター、新イラスト1枚・1回生成)を公開、本番確認・サイトマップ再送信済み。根拠: サジェスト「ps5 ペアレンタルコントロール(解除)」「ps5 子供アカウント」「ps5 ファミリー管理」「プレステ 子供 制限」。
- 2026-11-13: okurinochizu 新地域ページ /regions/aoki/(青木村、b28ef6a、13地域目で対応エリアの地域ページがそろう。大星・依田窪斎場の料金、死亡届は斎場手続きを兼ねる、国保葬祭費は村の条例で20,000円(窓口でも確認を)、相談先 so-gi.com/nagano/aoki、ヘッダー画像1枚・1回生成)。funeral-benefit・funeral-schedule・welfare-funeral・chief-mourner に青木村を追加。初回の自動公開は「スマホのトップ1画面に全地域が収まる」テストで失敗(880px>844px)→行の高さと余白を詰めて再公開。本番確認・サイトマップ再送信済み。年末の休業開始の書き方が3通り(東御:正午/長和:14時/青木:午後)で併記。
- 2026-11-14 07:48 JST 日次: 2サイト点検異常なし(直近7日 sukinobi 72・okurinochizu 73表示)。sukinobi 新記事 /articles/phonics-pronunciation(d0d1f73、文科省の学習指導要領解説の該当ページ・British Council、記事途中の一文は lessons 節の後、新イラスト1枚・1回生成)を公開、本番確認・サイトマップ再送信済み。根拠: サジェスト「フォニックス 小学生」「フォニックス 何歳から」「フォニックス 意味ない」「小学生 英語 発音」。
- 2026-11-14: okurinochizu 新記事 /guides/critical-condition/(危篤と言われたら何を準備する、82a70b5、国民生活センター・法務省・厚労省ほか、記事途中の相談の一文は funeral-company 節の後、ヘッダー画像1枚・1回生成、ホームの「葬儀の前後」に掲載)を公開。preconsultation・choose-funeral-company からリンク。本番確認・サイトマップ再送信済み。根拠: サジェスト「危篤 準備(するもの/する こと)」「危篤 葬儀 準備」「親 危篤 準備」「危篤 連絡」。
- 2026-11-15 07:48 JST 日次: 2サイト点検異常なし(直近7日 sukinobi 71・okurinochizu 107表示、okurinochizu 11/12に1日25表示で最高)。注意: sukinobi の fortnite-parental-controls が11/10以降 平均7位→14位台(改修後、11/14に再クロール済み)。週次で確認。sukinobi 新記事 /articles/discord-parental-controls(cb004c6、Discord公式14件、新イラスト1枚・1回生成)を公開、本番確認・サイトマップ再送信済み。根拠: サジェスト「discord 子供(危険/設定/制限)」「discord 年齢制限」「discord 何歳から」「discord 小学生」。
- 2026-11-15: okurinochizu 新記事 /guides/forty-ninth-day/(四十九日はいつ、584d830、辞典項目・墓地埋葬法・佐久市の生活改善申合せ、記事途中の相談の一文は prepare 節の後、ヘッダー画像1枚・1回生成)を公開。funeral-etiquette・grave-selection からリンク。本番確認・サイトマップ再送信済み。根拠: サジェスト「四十九日 いつ(から数える/計算)」「四十九日 数え方」「四十九日 準備」。
- 2026-11-16 07:48 JST 日次: 2サイト点検異常なし(直近7日 sukinobi 74・okurinochizu 137表示、okurinochizu 11/13に1日46表示で最高)。fortnite-parental-controls の順位低下は一時的(11/12のみ59位、11/13は8位)。sukinobi 新記事 /articles/english-anime-videos(249fcae、文科省・British Council・Cambridge・Netflix/YouTube ヘルプ、記事途中の一文は lessons 節の後、新イラスト1枚・1回生成)を公開、本番確認・サイトマップ再送信済み。根拠: サジェスト「英語 アニメ 子供」「子供 英語 アニメ(効果/字幕)」「英語 字幕 効果」「英語 動画 小学生」。
- 2026-11-16: okurinochizu 新記事 /guides/funeral-greeting/(喪主の挨拶、764ebea、辞典項目・佐久市の申合せ、例文は「例」と明記、記事途中の相談の一文は confirm 節の後、ヘッダー画像1枚・1回生成)を公開。family-funeral・funeral-etiquette からリンク。根拠: サジェスト「喪主 挨拶(例文/家族葬/通夜/告別式/簡単)」「出棺 挨拶」「献杯 挨拶」。あわせて mutual-aid-cancellation の出典(福岡市)が404になったため、45日の記述を「約款で返金時期を確かめる」に改め出典を削除(リンク検査で自動公開が止まるのを防ぐ)。本番確認・サイトマップ再送信済み。
- 2026-11-17 07:48 JST 日次: 2サイト点検異常なし(直近7日 sukinobi 149・okurinochizu 146表示)。sukinobi 11/14に1日89表示・1クリック(最高)、うち ps5-parental-controls 52表示・約11位(「ps5 ペアレンタルコントロール」)。sukinobi 新記事 /articles/switch2-parental-controls(4c8564d、任天堂公式15件、ゲームチャットの許可・ビデオ通話・おすそわけ通信、新イラスト1枚・1回生成)を公開、本番確認・サイトマップ再送信済み。根拠: サジェスト「switch2 みまもり(解除/反映されない)」「switch2 ゲームチャット」「ゲームチャット みまもり」。
- 2026-11-17: okurinochizu /regions/annaka/ に家族葬の会場(聖苑の小式場区分10,690円・待合室の定員)と家族葬の順番の2節を加筆、タイトルを「安中市の家族葬・葬儀｜斎場すみれケ丘聖苑の式場・火葬と手続き」に(f8d08c2 ほか)。狙い:「家族葬 安中市」27位→10位以内。新出典 annaka-death-notice・annaka-yorisoi。本番確認・サイトマップ再送信済み。
- 2026-11-18 07:48 JST 日次: 2サイト点検異常なし(直近7日 sukinobi 204・okurinochizu 162表示、sukinobi 11/15に1クリック)。方針「主力を5位以内へ」の初回: sukinobi fortnite-parental-controls を大きく加筆(36ca561、保護者認証の方法・メールが届かない・設定の変更と解除・13歳とCERO C・島のIARC、タイトル「…できない・メールが届かないときと年齢制限」)、関連5記事から fortnite/ps5 へ内部リンク。本番確認・サイトマップ再送信済み。根拠: GSC「フォートナイト 保護者の許可 できない/やり方」、サジェスト「フォートナイト 保護者 メール届かない」「フォートナイト 年齢制限」。
- 2026-11-18: okurinochizu /regions/saku/ に家族葬の会場(佐久平斎場に式場はなく、家族葬向けの多目的室 6,110円・通夜不可、待合室)と家族葬の順番、生活改善の申合せ、斎場へのアクセスを加筆。タイトル「佐久市の家族葬・葬儀｜佐久平斎場の予約・火葬と手続き」(6186924、新出典 saku-okuyami-guide)。本番確認・サイトマップ再送信済み。根拠: サジェスト「佐久市 家族葬」「佐久平斎場 予約/アクセス」。
- 2026-11-19 07:48 JST 日次: 2サイト点検異常なし(直近7日 sukinobi 256・okurinochizu 197表示、sukinobi 11/16に1クリック)。sukinobi minecraft-parental-controls を大きく加筆(cdb7d61、保護者の同意でサインインできないとき・Realms・解除/ゆるめ方・日本は16歳未満は保護者管理・CERO A・PS Plus・課金と時間、タイトル「…許可と解除、できないとき」)、3記事から内部リンク。本番確認・サイトマップ再送信済み。根拠: サジェスト「マイクラ ペアレンタルコントロール 解除/マルチプレイ」「マイクラ 保護者の同意」「マイクラ 子供アカウント マルチプレイ」。
- 2026-11-19: okurinochizu /regions/ueda/ に家族葬で確かめること(両斎場の所在地・電話、部屋と使用料は公式に記載なし→葬儀社に確認、葬儀社に聞く項目、近隣の申合せ)と家族葬の順番を加筆、火葬料の表、タイトル「上田市の家族葬・葬儀｜大星斎場・依田窪斎場の料金と流れ」(a915035)。本番確認・サイトマップ再送信済み。根拠: サジェスト「上田市 葬儀 流れ」「大星斎場 料金」「依田窪斎場 アクセス」。上田地域広域連合サイトは今回も接続不可。
- 2026-11-20 07:48 JST 日次: 2サイト点検異常なし(直近7日 sukinobi 318・okurinochizu 240表示、11/17は両サイトとも1日の最高 72/60)。sukinobi family-game-rules を大きく加筆(1e58d24 ほか、国研 令和6年度全国学力・学習状況調査の小6平日ゲーム時間の分布、香川県条例、約束を守っているかの割合、時間制限の機能、GAMES test と公的相談先、FAQ4問、タイトル「小学生のゲーム時間は何時間まで？平日の実態と目安…」)。本番確認・サイトマップ再送信済み。根拠: GSC「ゲーム 時間 小学生」(45〜81位)、サジェスト「小学生 ゲーム 何時間まで」「ゲーム ルール 子供 守らない」「ゲーム依存 子供 チェック」。
- 2026-11-20: okurinochizu /regions/tomioka/ に家族葬の会場(かぶら聖苑の大式場22,000円・小式場11,000円/3時間、集会室・待合室1,100円、通夜と葬儀は各1回、アクセス・駐車場)と家族葬の順番(火葬の予約→死亡届)、他市町村火葬場の使用料補助を加筆、タイトル「富岡市の家族葬・葬儀｜かぶら聖苑の式場・料金と流れ」(e237138)。根拠: サジェスト「富岡市 家族葬」「富岡市 葬儀場」「かぶら聖苑」。
- 2026-11-20: okurinochizu の自動公開が2回失敗(運営者情報ページの信州大学 研究者総覧へのリンク先が落ちていたため)。出典ではないプロフィールリンクの一時的な障害(通信エラー・5xx)は公開を止めず警告にする修正を入れて再公開(リンク検査スクリプト)。
- 2026-11-20 レビュー後の対応(ユーザー承認): 運用を切り替え(毎日1本を廃止、plan.md と日次・週次の定期実行を更新)。okurinochizu a35859b・db93c96・83a044b・c900314 ほか: 解析は okurinochizu.jp でだけ動かしテストから Google へ一切送らない、フッターに「このメディアについて」「プライバシー」、地域ページ冒頭のリンク文を行き先に合わせて具体化(13地域)、saku・ueda・tomioka の家族葬の会場の節の後に相談の一文、リンク検査は障害(5xx・通信エラー)を警告扱いに。初回の自動公開はテスト2本が CI でだけ失敗→https の模擬ホストに直して再公開。本番で provider_referral_click が冒頭・本文中・末尾の3か所で積まれることを確認。sukinobi 9c2f785・8c5ab81・cb77afa・201cbaa ほか: 送客クリックの取りこぼし修正(試験40/40)、/privacy 新設とフッター、保護者設定→英語記事の導線(ps5・switch2 に言語設定の節、fortnite・minecraft・roblox に一文、related 入れ替え、ゲームから探すに Switch 2・PS5)、内部リンクの先読み停止(記事1本の転送量 1,550KB→384KB)、sitemap の日付、404 の robots。本番確認・サイトマップ再送信済み。これ以後、plan.md の「触らないページ」は Google の再取得まで凍結。
- 2026-11-21 07:48 JST 日次: 点検異常なし(直近7日 sukinobi 377・okurinochizu 277表示)。公開なし(予定なし)。Dots が URL検査の登録リクエストを7件実施→ 11/21 朝に Google が再取得: okurinochizu hospital-transport(未登録→登録済み)・annaka・saku・ueda・tomioka・karuizawa、sukinobi youtube(未登録→登録済み)。いずれも 11/20 の変更後の版。残り3件は 11/22 に再試行予定(Dots)。GA4 の追加設定とゲシピへの確認はユーザーが見送りと Dots から報告。plan.md を更新。
- 2026-11-22 07:48 JST 日次: 点検異常なし(直近7日 sukinobi 433・okurinochizu 299表示、11/19 は 58/47)。公開なし(予定なし)。Google が okurinochizu /guides/funeral-benefit/ を再取得(11/21)。sukinobi の fortnite・minecraft・ps5・switch2・family-game-rules は変更後まだ未取得(Dots が 11/22 に残り3件をリクエスト予定、返事はまだ)。

## 2026-11-23（月）週次（ユーザーの指示で早朝に実行）
- 計測と判断は 2026-11-23-weekly.md。
- sukinobi: ps5・switch2 のタイトルを短縮（35f0919）。公開を確認、サイトマップ再送信。
- okurinochizu: karuizawa に「家族葬」の節2つとタイトル変更（4809728）。公式ページで事実を確認。公開を確認、サイトマップ再送信。
- Dots に登録リクエスト6件を依頼（relay b36fadf3）。
- 今日の新規（sukinobi フォートナイトの子供アカウント）は、朝の日次で実行する。

## 2026-11-23（月）日次
- 点検: 異常なし。両サイトの今朝の公開は成功。直近7日の表示 sukinobi 514 / okurinochizu 272。計測と取得日は同日の週次に記録。
- 公開: sukinobi「フォートナイトの子供アカウントの作り方・紐付けとログインできないとき」/articles/fortnite-child-account（7e5ed8b）。根拠: GSC「フォートナイト 子供アカウント」14.8位・1クリック、サジェスト 作り方・紐付け・メールアドレス ない場合・名前変更・ログイン できない。Epic のヘルプセンターは自動取得を拒否するため、表示名の変更手順と解除の条件は書いていない。
- 月次の実行内容を新しい方針に更新。
- ユーザー指示（11/23）: okurinochizu も平日毎日1本に。候補が尽きたら既存ページの加筆・修正へ。PLAYBOOK・plan・日次の実行内容を更新。
- 公開: okurinochizu「佐久平斎場の予約・火葬料・アクセス｜多目的室・ペット火葬と当日の流れ」/facilities/sakudaira-saijo/（a843356）。斎場ページの型と一覧 /facilities/ を新設。根拠: GSC「佐久平斎場」10.8位、サジェスト アクセス・予約・予約システム・ペット。最寄り駅や所要時間は公式に記載が無いので書いていない。

## 2026-11-24（火）日次
- 点検: 異常なし。11/21 の表示 sukinobi 152（過去最多）・クリック1、okurinochizu 36・クリック1。直近7日 577 / 292。
- Google の取得: /facilities/sakudaira-saijo/ は公開当日に登録、/regions/miyota/ が 11/23 に取得。fortnite-child-account は未登録。
- 公開: sukinobi「ゲーム英会話（子供）の比較と選び方｜マイクラ・フォートナイト対応と料金」/articles/game-english-guide（作り直し。9サービスを公式サイトの情報だけで比較、表の直前に出資関係の開示）。根拠: サジェスト ゲーム英会話 子供・比較・マイクラ・料金。
- 公開: okurinochizu「大星斎場（上田市）の火葬料金と予約｜所在地・休業日・ペット火葬の窓口」/facilities/oboshi-saijo/。根拠: GSC「上田市 大星斎場」12.2位、サジェスト 料金・上田市・ペット。広域連合のサイトに接続できず、開始時刻・道順・ペット火葬の料金は書いていない。

## 2026-11-25（水）日次
- 点検: 異常なし。11/22 の表示 sukinobi 222（過去最多）・クリック1、okurinochizu 48・0。直近7日 731 / 313。youtube-parental-controls が登録直後から表示48（10.1位）。fortnite-parental-controls は平均6.7位。
- Google の取得: fortnite-child-account が 11/24 に登録。oboshi-saijo は未登録。Dots の残り4件は上限で停止 → 3件を依頼し直し。
- 公開: sukinobi「ロブロックスの時間制限のやり方は？できないとき・解除と時間帯の決め方」/articles/roblox-time-limit。根拠: GSC「ロブロックス 時間制限」11〜49位、サジェスト できない・やり方・何時から・解除。Roblox のヘルプセンターは今日は読めず、画面の項目名は 11/03 に確認した内容を日付つきで載せた。
- 公開: okurinochizu「すみれケ丘聖苑（安中市斎場）の火葬料・式場・予約｜休業日・アクセス」/facilities/sumiregaoka-seien/（依田窪斎場と入れ替え）。根拠: サジェスト 安中市斎場 すみれケ丘聖苑。あわせて welfare-funeral の出典（厚労省の手引）が 404 になっていたので、最新版の URL に直した。

## 2026-11-26（木）日次
- 点検: 異常なし。11/23 の表示 sukinobi 217・クリック1、okurinochizu 62・0（okurinochizu は最近で最多）。直近7日 884 / 328。
- Google の取得: Dots への依頼3件（karuizawa・tateshina・minecraft-parental-controls）は 11/25 に受理され、同日に取得。roblox-time-limit は公開当日、oboshi-saijo は翌日に登録。sumiregaoka-seien は未登録。
- 公開: sukinobi「マイクラ英会話（小学生・オンライン）の選び方｜使う版・人数・料金を比較」/articles/minecraft-english-vs-coding（作り直し。9サービスを公式サイトの情報で比較、表の直前に出資関係の開示、記事途中の eスピの一文は外した）。根拠: サジェスト マイクラ 英会話 小学生・オンライン・比較、マイクラ 英語 オンライン 料金。
- 公開: okurinochizu「かぶら聖苑（富岡市斎場）の式場・火葬料・予約｜ペット火葬・アクセス」/facilities/kabura-seien/。根拠: サジェスト かぶら聖苑 富岡・ペット火葬。富岡市の条例・規則と聖苑の公式サイトで確認。

## 2026-11-27（金）日次
- 点検: 異常なし（朝の点検スクリプトは通信エラーで1回やり直し）。11/24 の表示 sukinobi 211・クリック2、okurinochizu 60・0。直近7日 1,023 / 328（sukinobi は初めて1,000超）。
- 動き: /facilities/sakudaira-saijo/ が3日で表示17・平均6.3位（okurinochizu で最多）。sukinobi ps5-parental-controls はタイトル短縮後の3日間が平均13.8位（判定は 12/07）。
- Google の取得: sumiregaoka-seien と kabura-seien は公開の翌日までに登録。game-english-guide と minecraft-english-vs-coding は作り直し前の版のまま → Dots に登録リクエストを依頼。
- 公開: sukinobi「iPhoneでファミリーリンクは使える？親がAndroid・子がiPhoneの設定」/articles/iphone-family-link。根拠: GSC「iphone ファミリーリンク」24〜30位、サジェスト 親が android 子供が iphone・設定できない・位置情報・使える。
- 公開: okurinochizu「依田窪斎場（上田市上丸子）の火葬料金と予約｜所在地・休業日・ペット火葬」/facilities/yodakubo-saijo/。根拠: GSC「依田窪斎場」11〜16位。広域連合のサイトは接続できず、市町村と県の資料で作成。所在地は上田市上丸子（長和町ではない）。

## 2026-11-28（土）日次（点検と計測のみ）
- 点検: 異常なし。11/25 の表示 sukinobi 231（過去最多）・クリック1、okurinochizu 71（過去最多）・0。直近7日 1,194 / 343。
- 新しいページ: sukinobi fortnite-child-account が3日で表示23・クリック1・平均6.8位。okurinochizu の読者に /facilities/sumiregaoka-seien/ への検索流入（安中市から、同じページを2回表示・140秒。12/01 訂正: 2ページではない）。
- Google の取得: game-english-guide と minecraft-english-vs-coding は Dots の依頼が受理され 11/27 に取得。yodakubo-saijo は公開当日に登録。iphone-family-link は「取得済み・未登録」。
- 実際の読者（11/26 以降）: sukinobi 検索4人（うち3人が fortnite-child-account）、okurinochizu 検索4人（上田市2・すみれケ丘聖苑1・立科町1）。送客は0。

## 2026-11-29（日）日次（点検と計測のみ）
- 点検: 異常なし。11/26 の表示 sukinobi 187・クリック0、okurinochizu 73（過去最多）・クリック2。直近7日 1,323 / 369。
- okurinochizu の2クリックは斎場ページ（sakudaira-saijo 表示10・1クリック・9.2位、sumiregaoka-seien 表示4・1クリック・8位）。
- sukinobi の検索からの読者（11/27 以降）: 13人。fortnite-child-account が5人で最多。送客は0。
- iphone-family-link は 11/27 取得で登録済み。

## 2026-11-30（月）日次・週次
- 点検: 異常なし。11/27 の表示 sukinobi 347（過去最多）・クリック3、okurinochizu 55・クリック2。直近7日 1,567 / 405。週次の数字と判定は 2026-11-30-weekly.md。
- 公開: sukinobi「PS5のペアレンタルコントロールの解除方法は？解除できないときと年齢制限」/articles/ps5-parental-controls-remove。根拠: GSC「ps5 ペアレンタルコントロール 解除」10〜11位、サジェスト 解除方法・解除できない。
- 公開: okurinochizu「上田市の葬祭費｜支給額50,000円・申請の窓口・必要なもの・期限」/guides/ueda-funeral-benefit/。根拠: サジェスト 上田市 葬祭費の支給。市ごとの手続きページの型（検証とテスト）も追加。
- 週次の調整: sukinobi smartphone-parental-controls のタイトル短縮とリンク追加。Dots に登録リクエスト1件を依頼。

## 2026-12-01（火）日次・月次
- 点検: 異常なし。11/28 の表示 sukinobi 455（過去最多）・クリック5、okurinochizu 73・0。直近7日 1,870 / 442。月次の数字と方針は 2026-12-01-monthly.md。
- 公開: sukinobi「Switchのみまもり設定はアカウントごとにできる？兄弟で使うときの決め方」/articles/switch-parental-controls-per-user。根拠: GSC「switch 見守り アカウントごと」10〜15位、サジェスト アカウントごと・ユーザーごと・兄弟。
- 公開: okurinochizu「佐久市の葬祭費｜支給額50,000円・窓口と郵送・必要なもの・期限」/guides/saku-funeral-benefit/。根拠: サジェスト 佐久市 葬祭費。市別の手続きページはこの2本で止め、12/14 に続けるか決める。
- 月次の修正: sukinobi に計測2つ（末尾の一文の表示、本文中リンクのクリック）を追加。比較記事2本の開示文から代表の姓を外した。
- Dots: smartphone-parental-controls は Dots 側のタイムアウトで未実施 → 再依頼。月次で、長く取得されていない10ページの登録リクエストを依頼。

## 2026-12-02（水）日次
- 点検: 異常なし。11/29 の表示 sukinobi 412・クリック7（クリックは過去最多）、okurinochizu 83（過去最多）・0。直近7日 2,060 / 477。iphone-family-link が2日で表示131・クリック4・7.7位（サイトで最多）。
- OpenAI の API キーが期限切れで、今日の2本は専用の画像を作れなかった（既存の画像を一時使用）。ユーザーに新しいキーを依頼。
- 公開: sukinobi「フォートナイト英会話（小学生）の選び方｜人数・機器と通話・料金を比較」/articles/fortnite-english-lessons。根拠: GSC「フォートナイト 英会話 小学生」18〜26位、サジェスト 小学生・比較・中学生。9サービスを公式サイトの情報で比較、開示とサービス名のリンクは 12/01 の決まりどおり。
- 公開: okurinochizu「年末年始の火葬場の休み｜佐久・上田・富岡・安中の5斎場（2026–27）」/guides/year-end-crematorium/。根拠: サジェスト 火葬場 年末年始・休み、上田市 火葬場 休み。友引（12/30・1/5）は国立天文台の朔から数え、2つの暦で照合。2026–27年だけの公式のお知らせは 12/2 時点で無し。
- Dots: 11件の登録リクエストは Dots 側のブラウザ接続のタイムアウトで未実施 → ユーザーの指示で依頼し直した。

## 2026-12-03（木）・12-04（金）日次は未実行
- セッションが 12/03 朝（JST）の通知を読んだあと止まり、12/05 夕方にユーザーの発言で再開した。この2日は点検・公開とも行っていない。サイトは稼働していた（公開の失敗なし）。

## 2026-12-05（土）再開・遅れの回収
- OpenAI の API キー: ユーザーが入力フォームで新しいキーを保存。画像生成が復旧。
- 点検: 異常なし。表示 sukinobi 12/02 599・クリック13、12/03 514・クリック21（どちらも過去最多）。直近7日 2,961。okurinochizu 12/01 103（過去最多）、12/03 92・クリック2。直近7日 547。
- sukinobi ps5-parental-controls-remove（11/30 公開）が3日で表示339・クリック19・8.8位。検索からの読者は 12/01 以降の5日で65人（うち23人がこの記事）。
- 新しい計測（12/01〜）: 末尾の一文が画面に入ったのは2回（読者65人に対して）、本文中リンクのクリック1回。送客は0。
- okurinochizu yodakubo-saijo が3日で表示13・クリック3・5.6位。検索からの読者5人。
- Dots: 11件の登録リクエストは 12/02 にすべて受理。10件は同日に取得された。
- 遅れの回収（12/03・12/04 の予定分を 12/05 に公開）:
  - sukinobi「ゲーム好きな小学生の習い事は？eスポーツ・英会話・プログラミングの選び方」/articles/afterschool-schedule（作り直し。根拠: サジェスト eスポーツ 習い事 小学生、ゲーム 好き 小学生 習い事）。
  - sukinobi「ゲームで使える英語フレーズ18｜「よろしく」とgg・afkなど略語の意味」/articles/game-english-phrases（新規。根拠: サジェスト ゲームで使える英語フレーズ、ゲーム チャット 英語 よろしく、ゲーム 英語 略語、gg 意味 ゲーム。略語は辞書で確認）。
  - okurinochizu「上田市の直葬（火葬のみ）｜公的な費用・手続き・火葬までの流れ」/guides/ueda-direct-cremation/（新規。根拠: サジェスト 上田市 直葬）。
  - okurinochizu /regions/ueda/ の H1 と日程の見出しに「葬儀・家族葬」（調整。根拠: GSC 上田市 葬儀 19.4位・上田市 家族葬 14.6位）。
  - 画像の差し替え: sukinobi fortnite-english-lessons、okurinochizu year-end-crematorium。

## 2026-12-06（日）日次（点検と計測のみ）
- 点検: 異常なし。昨日の公開は4件とも成功。GSC は 12/03 までで変わらず（sukinobi 514・クリック21、okurinochizu 92・クリック2。直近7日 2,961 / 547）。
- sukinobi の検索からの読者: 12/04 以降の2日余りで41人（ps5-parental-controls-remove 19人）。末尾の一文の表示1回、本文中リンクのクリック1回、送客0。okurinochizu は 12/04 以降0人。
- Google の取得: 昨日の新規2本（game-english-phrases、ueda-direct-cremation）は当日に登録。afterschool-schedule の作り直し、ueda の見出し、smartphone-parental-controls のタイトルはまだ読まれていない → 明日の週次で Dots に依頼。
