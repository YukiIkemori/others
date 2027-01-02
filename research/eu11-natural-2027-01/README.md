# 欧州11言語の書き直し（公開中のアジア24か国、2027-01）

- `BRIEF.md`：読み直し担当への指示（英語）。`tool.py`：書き出し・試し・適用・検査。
- 順番：de fr es → it pt nl pl sv da no fi。1言語 約830記事。
- 国の順：japan thailand vietnam south-korea taiwan indonesia singapore malaysia philippines india china nepal sri-lanka cambodia laos macau uzbekistan kazakhstan kyrgyzstan maldives mongolia bhutan brunei hong-kong（香港は運賃の修正が入るので最後）
- 出力：mononippon の枝 `claude/eu11-<言語>`、言語ごとに下書きPR1本。CI・マージ・公開はしない。

## 記事以外も入れる（2027-01-01追加）
Googleに出している文をすべて読み直すため、各言語で24か国のほかに次も直す。
- `content/asia/<言語>/`（月別ガイド12本と地域ページ）：`tool.py dump <言語> asia` でそのまま使える。
- `content/chile/<言語>/chilean-wine-valleys.json`（この1本だけ）。
- `site/` の共通文：content.json、ui.json、tables/<言語>.json、calendar.json、entry-table.json、entry-americas.json、themes.json、photo-copy.json、compare.json、alerts.json、intro-warnings.json（本文の intro と一字一句同じにする）、terms / privacy / contact / contributors / clarity / readers。1言語 約34万字。tool.py の対象外なので、書き出しと適用を別に用意する。
- content.json の文を変えると翻訳チェックの保存分が消えてCIが長くなるので、site/ の変更は全言語ぶんを1回のPRにまとめる。

## ドイツ語で分かったこと（2027-01-02）
- 各言語は自分のスレッドが `claude/eu11-<言語>` で進め、下書きPRで止める。`site/` の変更は記事と別のコミット1つ。取りまとめ・CI・公開は「英語版24か国を自然な文に直す」のスレッド。
- 書き出しは1担当20〜30万字。担当は8人まで同時でよい（1組12〜19分）。
- `apply` は1か国1回だけ。出たエラーは `python3 tool.py check <言語> <国> | python3 show.py <言語> <国>` で英語と並べて見て、`fix.py` で直す。
- 出やすいエラー：英語の数字が文から消えた（24 hours →「24 Stunden」のように数字を残す。「Bus 210」「Terminal 1」のような名前の数字も、英語と同じ回数でなくてよいが1回は要る）、数字が2つ並んで1つに読まれる（「A2 113 km」）、年（2026 / 2027）の書き落とし、英語とまったく同じ文字列になった行（道具が自動で飛ばす）。
- `over 10 and IDR 250,000` のような英語は、検査が10も金額と読む。訳文も「10 と IDR」が並ぶ形を保つ。
- 本文の日付は月を言葉で書く。ISOの日付を直したら ` ## FACT iso`。
- `tool.py dump <言語> site 3` で `site/` の共通文も同じ形で直せる。alerts と intro-warnings は、記事の intro と一字一句同じにする決まりがあるので、intro-warnings を直したら記事側の intro も同じ文にする。
