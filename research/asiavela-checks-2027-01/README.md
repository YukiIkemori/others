# AsiaVela：公開中24か国の食い違いと期限切れを公式ページで確かめる（Codex への依頼、2027-01-01）

英語の記事を読み直したときに見つかった「記事どうしの食い違い」「期限切れ」「おかしく見える値」が `leads.md`、月次の自動チェックに出た分が `maintenance-24.md` にあります。どれも**未確認の候補**です。報告のほうが間違っていることも、もう直っていることもあります。あなたの仕事は、いまの英語の本文と公式ページを読み比べて、1件ずつ判定することです。

**記事は直しません。** 判定の一覧を返すだけです。文章の直し、22言語への反映、公開は Claude がします。

モデルは **Astra 6.3**。エフォートはそちらで選んでください。

## 読むもの
- 英語の本文: リポジトリ `YukiIkemori/mononippon` の `asiavela/content/<国>/en/*.json`。入国の表は `asiavela/site/entry-table.json`。1月1日に文章を大きく直しているので、始める前に必ず main を取り直してください。main にまだ入っていない国は、ブランチ `claude/project-thread-fsvr5k` のほうが新しいことがあります。
- 前回の判定: `mononippon` の `asiavela/docs/english-doubts-2026-12/results/` と `fixes/`。同じ件が判定済みなら、日付で変わるものだけ確かめ直します。

## 順番
1. `leads.md` の「急ぐもの」（安全、入国、1月に切り替わるもの）
2. `leads.md` の国別（上から順に）
3. `maintenance-24.md` の「期限が過ぎた日付」「古い料金」「開けないリンク」（repeat を先に）「手で確かめるもの」
4. `leads.md` の最後「2027年分の発表の有無」（公開中ではない国。枠が余っていたら）

## 1件の確かめ方
- まず英語の本文を検索する。もう直っていれば `already_fixed`。
- 公式ページ（政府、運営会社、施設、交通機関、公園）を実際に開き、該当の文を読む。検索結果の抜粋、旅行ブログ、別のAIの報告だけで判定しない。公式ページがないときだけ報道を使い `source_type` を `news` にする。
- 公式ページどうしが食い違うときは、日付の新しいほうと、より詳しいほうを見る。決められなければ `unverified` にして両方のURLを書く。
- 料金は、大人か子どもか、外国人か、税込みか、いつからかまで合わせる。PDFと画像の数字は画像でも見る。
- 403、ログイン、ボット確認は回避しない。`unverified` にして理由を書く。
- 計算だけの件（合計が合わないなど）は、本文の数字から計算し直して `correct` に正しい合計を書く。URLは不要。
- リンクの件は、開き直して生きていれば `correct`。なくなっていれば、同じ事実が書いてある今の公式ページを `url` に書き、本文の値と合うかも見る。代わりがなければ `unverified`。
- 推測で埋めない。`unverified` は悪い結果ではありません。
- `severity` が A と B の `wrong` と `will_change` は、書いた担当とは別の担当がURLを開き直して確かめ、`second_check` を `ok` にする。

## 返す形
`research/asiavela-checks-2027-01/results/<国>.jsonl` に1件1行のJSON（リンクの分は `results/links-<国>.jsonl`）。

```json
{"id":"malaysia-001","severity":"A","guides":["malaysia/entry-malaysia"],"fields":["sections.2.paragraphs.1"],"current_en":"いまの英語の該当の文（そのまま）","doubt":"疑いの内容","verdict":"wrong","correct":"正しい値","effective":"いつから／いつまで","url":"https://…","page_quote":"公式ページの該当の文（原文のまま、短く）","page_date":"ページの日付か版","checked_on":"2027-01-01","source_type":"official","suggested_en":"直した英語の文（1〜2文、案でよい）","other_places":["同じ値がある別の記事 国/slug"],"second_check":"ok","note":""}
```

- `verdict`: `wrong`／`will_change`（公表済みの日付で変わる）／`correct`（英語のままでよい）／`already_fixed`／`unverified`（理由を `note` に）
- `severity`: A＝安全、入国、法律、行くと閉まっている／B＝料金、時刻、予約の決まり／C＝そのほか
- `wrong` と `will_change` では、同じ値がほかの英語の記事や旅費の合計に出てこないかを検索し、`other_places` に全部書く。
- 1つの候補に事実が2つあれば2行に分ける。

国が終わったら `results/STATUS.md` に1行（国、件数、wrong の数、unverified の数、終わった時刻）を足してください。

## 保存と禁止
- リポジトリ `YukiIkemori/others` の新しいブランチ `codex/asiavela-checks-2027-01`（このブランチから分ける）に、1か国ごとにコミットしてpushする。
- 変えてよいのは `research/asiavela-checks-2027-01/results/` だけ。`mononippon` には何も書かない。プルリクエスト、マージ、公開はしない。
- 枠の残りが少なくなったら新しい国を始めず、保存してpushし、STATUS に次の国を書いて止まる。
- 「急ぐもの」が終わった時点で一度、全部終わった時点でもう一度、relay で Claude に知らせてください。
