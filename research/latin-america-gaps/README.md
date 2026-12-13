# LatamVela 引継書｜2026-12-12 JST

> **2026-12-13 追記（統合後の書き先）:** ラタムベラは 2026-12-13 に閉鎖され、記事はすべてアジアベラ
> （`YukiIkemori/mononippon` の `asiavela/`）に移った。下の latamvela リポジトリへのリンクは参考用。
> 英語版は `asiavela/content/<country>/` と、新設する地域 `asiavela/content/latin-america/` に書く。
> ルールは `asiavela/CLAUDE.md` と `asiavela/docs/english-edition-rules.md` に従う。
> 原本はプロジェクトのファイル置き場 `latamvela/handoff-2026-12-12/` から 2026-12-13 に写した。


## まず読むところ

- 24本の英語記事向け下調べは完了。英語記事本文、記事JSON、翻訳、公開は、**この24本では実施していない**。
- 下の索引から同梱のMarkdownを開く。各メモは現行の出典・適用条件・未確認点を分けている。引用する前に公式の原資料を開き直す。調査時点は原則2026-12-12。参照main: `64ebef8633b4342c9ff1a9419fabfdbc6c79f70f`。次の着手時には最新mainを読み直す。
- リマの宿は既存記事の**増補**。新規slugにしない。地域ハブ `/latin-america/` の導線・内部リンク案は1月メモ末尾。25本目の記事は作っていない。
- 以下のPRは別作業。**どれも2026-12-12 12:49 JST 頃のGitHub再確認でドラフト・未マージ**。本引き継ぎによるマージ・公開の指示はない。重なる変更がある国は合流前に差分を照合。

## 次にやるなら

1. 英語執筆の指示を受けてから、[AGENTS.md](https://github.com/YukiIkemori/latamvela/blob/main/AGENTS.md)、[CLAUDE.md](https://github.com/YukiIkemori/latamvela/blob/main/CLAUDE.md)、[英語版ルール](https://github.com/YukiIkemori/latamvela/blob/main/docs/english-edition-rules.md)、[英語工程](https://github.com/YukiIkemori/latamvela/blob/main/docs/english-workflow.md) と対象国ログを確認。優先順は定番3本→宿6本→越境3本→月別12本。
2. 日程・料金・安全は一次情報で再確認。2027年の公式発表・暫定・前年例を混ぜない。宿の実売、現地の特別運行、閉鎖や入国の当日条件が取れなければ未確認のまま扱う。越境は方向、国籍、複数回入国と保険条件を区別。例：チチカカ湖の一部バスは運行制限、実際の対象便は未確認。イグアスは勧告次第でアルゼンチン側のみの代替案あり。
3. 原本は執筆用資料。作業リポジトリの規則に従い、明細台帳・作業者報告をコミットせず、必要な要約だけ残す。この記事調査のためにGit・本番設定は変更していない。

## 調査原本の索引

### 定番ルート（3本）

- [brazil-classic-route](latamvela-research-brazil-classic-route.md)
- [peru-classic-route](latamvela-research-peru-classic-route.md)
- [argentina-classic-route](latamvela-research-argentina-classic-route.md)

### 都市別の宿（6本）

- [where-to-stay-lima](latamvela-research-where-to-stay-lima.md)
- [where-to-stay-cartagena](latamvela-research-where-to-stay-cartagena.md)
- [where-to-stay-cusco](latamvela-research-where-to-stay-cusco.md)
- [where-to-stay-buenos-aires](latamvela-research-where-to-stay-buenos-aires.md)
- [where-to-stay-rio-de-janeiro](latamvela-research-where-to-stay-rio-de-janeiro.md)
- [where-to-stay-mexico-city](latamvela-research-where-to-stay-mexico-city.md)

### 越境ルート（3本）

- [argentina-brazil-iguazu](latamvela-research-argentina-brazil-iguazu.md)
- [peru-bolivia-lake-titicaca](latamvela-research-peru-bolivia-lake-titicaca.md)
- [argentina-chile-patagonia](latamvela-research-argentina-chile-patagonia.md)

### 月別の行き先（12本）

- [where-to-go-in-latin-america-january](latamvela-research-where-to-go-in-latin-america-january.md)
- [where-to-go-in-latin-america-february](latamvela-research-where-to-go-in-latin-america-february.md)
- [where-to-go-in-latin-america-march](latamvela-research-where-to-go-in-latin-america-march.md)
- [where-to-go-in-latin-america-april](latamvela-research-where-to-go-in-latin-america-april.md)
- [where-to-go-in-latin-america-may](latamvela-research-where-to-go-in-latin-america-may.md)
- [where-to-go-in-latin-america-june](latamvela-research-where-to-go-in-latin-america-june.md)
- [where-to-go-in-latin-america-july](latamvela-research-where-to-go-in-latin-america-july.md)
- [where-to-go-in-latin-america-august](latamvela-research-where-to-go-in-latin-america-august.md)
- [where-to-go-in-latin-america-september](latamvela-research-where-to-go-in-latin-america-september.md)
- [where-to-go-in-latin-america-october](latamvela-research-where-to-go-in-latin-america-october.md)
- [where-to-go-in-latin-america-november](latamvela-research-where-to-go-in-latin-america-november.md)
- [where-to-go-in-latin-america-december](latamvela-research-where-to-go-in-latin-america-december.md)

## 別作業：更新済みのドラフトPR

- 新規記事：パナマ・アルゼンチン・ボリビア・ブラジル。各PRの翻訳チェックは作業時点でERROR 0。残WARNINGはPRや国別ログ参照。
- §3 既存記事：10か国62記事、英語＋14言語。該当範囲のチェックは作業時点でERROR 0。
- PRは今回読取確認のみ。公開する場合は別途判断。下のSHAは確認した各ブランチ先端。

| PR | 作業名 | 先端 | 引き継ぎ |
|---|---|---|---|
| [#129](https://github.com/YukiIkemori/latamvela/pull/129) | Panama: add reviewed translations for three unpublished travel guides | `97f2e6830261` | パナマ3本×14。ERROR 0 / WARNING 41。 |
| [#130](https://github.com/YukiIkemori/latamvela/pull/130) | Argentina: add five English guides and 70 prechecked translations | `cdc4a3048146` | アルゼンチン5本×14。ERROR 0 / WARNING 151。英語が公開扱いを継承し、現状のマージでは英語だけが出る設定。15言語同時公開を意図する場合は公開設定を別途確認。 |
| [#131](https://github.com/YukiIkemori/latamvela/pull/131) | Brazil: refresh Pantanal dorm rates and Salvador coach terminal details in 15 languages | `69fefb684dc9` | 既存記事の事実更新。 |
| [#132](https://github.com/YukiIkemori/latamvela/pull/132) | Bolivia: clarify Sucre shuttle uncertainty and verify La Paz cable car times | `e36537e54947` | 既存記事の事実更新。 |
| [#133](https://github.com/YukiIkemori/latamvela/pull/133) | Chile: clarify visitor rules, room rates and the IMEI deadline in 15 languages | `ebf12166c128` | 既存記事の事実更新。 |
| [#134](https://github.com/YukiIkemori/latamvela/pull/134) | Argentina: update mountain access, ferries, fares, SIM budgets and festival guidance in 15 languages | `14f61ba16c18` | 既存記事の事実更新。 |
| [#135](https://github.com/YukiIkemori/latamvela/pull/135) | Costa Rica: clarify Río Celeste tours, Poás admission and Jacó departures in 15 languages | `f12222d60d3b` | 既存記事の事実更新。 |
| [#136](https://github.com/YukiIkemori/latamvela/pull/136) | Ecuador: clarify emergency dates and Baltra child fares in 15 languages | `dfa78de146f2` | 非常措置の期限以降・後続措置は未確認。 |
| [#137](https://github.com/YukiIkemori/latamvela/pull/137) | Colombia: align transport costs, Tigo terms and travel advisories in 15 languages | `e1c02b6b4880` | 既存記事の事実更新。 |
| [#138](https://github.com/YukiIkemori/latamvela/pull/138) | Guatemala: show the seven-day budget breakdown and explain rounding in 15 languages | `b6a910809dfa` | 既存記事の事実更新。 |
| [#139](https://github.com/YukiIkemori/latamvela/pull/139) | Peru: refresh SKY fares, eSIM budgets and Machu Picchu booking advice in 15 languages | `849ba017aa0d` | 12/26以降のSIM・指紋登録の適用と時期は未確認。 |
| [#140](https://github.com/YukiIkemori/latamvela/pull/140) | Mexico: refresh fares, budgets and rules for travelling with minors in 15 languages | `5cbe58f0365e` | 既存記事の事実更新。 |
| [#141](https://github.com/YukiIkemori/latamvela/pull/141) | Bolivia ／ Family travel, connectivity and day trips from La Paz and Sucre in 15 languages | `a3c3f908ff38` | ボリビア4本×14。ERROR 0 / WARNING 38。宿2軒の直接料金・現行交通は未確認。 |
| [#142](https://github.com/YukiIkemori/latamvela/pull/142) | Brazil ／ Five unpublished family, connectivity and day-trip guides in 15 languages | `ad1bfbec9dcf` | ブラジル5本×14。ERROR 0 / WARNING 102。公開前にTUPAの5歳区分と12月タクシーの臨時条件を再確認。 |

