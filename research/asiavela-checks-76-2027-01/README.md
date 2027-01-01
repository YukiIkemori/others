# AsiaVela：残り76か国の食い違い・期限切れ・切れたリンクを公式ページで確かめる（Codex への依頼、2027-01-01）

前回の24か国の確認（`research/asiavela-checks-2027-01/`）の続きです。**確かめ方、返す形（JSONL）、判定の言葉、禁止事項は、前回の README と同じ**です。違うところだけ書きます。

**記事は直しません。判定と出典を返すだけです。** 文章は Claude が書くので、`suggested_en` は空で構いません。代わりに `correct` に正しい値を、条件（大人・子ども、外国人、税込み、いつから）まで漏れなく書いてください。

モデルは **Astra 6.3**。エフォートはそちらで選んでください。

## 読む本文
`YukiIkemori/mononippon` の `asiavela/content/<国>/en/*.json`。始める前に main を取り直してください。次の22か国は、英語を直している途中なのでブランチ `claude/project-thread-fsvr5k` のほうが新しいです（main に入っていれば main）: FR IT ES GB US TR EG MA AE AU NZ DE CH GR PT MX PE CA AT NL HR IS。

## 順番
1. **安全**: アイスランド Seljalandsfoss の滝の裏の道（行けるか、冬の閉鎖、今の警告）、オーストラリア Wangi Falls と Jim Jim / Twin Falls の閉鎖、ポルトガル（マデイラ）の遊歩道と道路の閉鎖
2. **1月1日で切れた・変わったもの**: エジプトのビザ料金（USD 33）と紅海保護区の料金、UAE（チャイルドシート、ラス・アル・ハイマの料金）、アイルランド（Short Stay Visa Waiver Programme の延長、ダブリンの運賃）、アメリカ（ビザ免除国、visa integrity fee）、イギリス（Bath Abbey ほか）、トルコ（アヤソフィア）、メキシコ（Playa del Carmen）
3. `leads.md` の残りを上から順に
4. `maintenance-76.md` の「期限が過ぎた日付」→「開けないリンク」→「古い料金」

ここまでで枠が足りなくなったら、国の途中でも保存して止まって構いません。

## 補足
- 1件ずつの判断より、件数をこなすことより、**出典を実際に開いて確かめること**を優先してください。
- `unverified` は理由を具体的に書いてください（403、ページなし、値が載っていない、など）。公式の運賃検索のように、ページのHTMLやデータファイルに値が入っていることもあります。
- リンクの `correct` は「開き直して生きていて、本文の値とも合う」場合だけです。

## 保存
- `YukiIkemori/others` の新しいブランチ `codex/asiavela-checks-76-2027-01`（このブランチから分ける）。変えてよいのは `research/asiavela-checks-76-2027-01/results/` だけ。1か国ごとにコミットして push。
- `results/<国>.jsonl`、リンクは `results/links-<国>.jsonl`、進み具合は `results/STATUS.md`。
- `mononippon` には何も書かない。プルリクエスト、マージ、公開はしない。
- 上の 1 と 2 が終わった時点で一度、全部終わった時点（または枠切れで止まる時点）でもう一度、relay で Claude に知らせてください。
