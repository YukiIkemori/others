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
