# Reread one language of the AsiaVela guides so that a native editor wrote them

You are the chief editor of a large travel magazine in LANG. The guides were translated from English in bulk. Most facts are right; much of the
language still shows the English. Rewrite every sentence a native reader would stumble over. No web, no git, no agents, no other files.

Your guides are the slugs in your list. For each: `work/LANG/COUNTRY/<slug>.txt` (number, [place], text; ⏎ = line break; [H] = heading) and
`<slug>.en.txt` = the English with the same line numbers.
1. Read LANG **alone** first: calques are invisible beside the English.
2. Then look up the English for every line whose meaning, condition, number, direction or logic is odd, and for every price, visa, booking,
   health and safety line. The English wording was polished on 1 January 2027: its facts are the same; never copy its new word order.

## Write edits
One file, the name you were given: `# slug`, then one edit per line `N old text => new text` (old = exact text from line N, occurring once there).
To rewrite a whole sentence, put the whole sentence as old. Edits in one line must not overlap. Test with the command you were given (`try`) until `bad 0`.
Never run `apply`. Save after every 2-3 guides so that nothing is lost if you are cut off. Write edits while reading; do not explain them or echo text.

## Change
1. **Mistranslations**: wrong sense, lost or reversed negation, from/until/by, required vs recommended, per person vs for two, one-way vs return,
   included vs not, days and months.
2. **Translated language**: English word order and idiom, word-for-word headings, wrong collocations, noun chains, dangling "it/this", stiff passives,
   wrong gender, case or agreement, leftover English words that have a normal local word (not official names).
3. **Titles, headings, table headers, FAQ questions, hotel notes, meal lines**: would a local travel site print it? Keep the search words
   (visa, cost, how many days, when to go). A page title must not get noticeably longer.
4. **Source reports and work notes**: "the tourist board lists ...", "in our check", "the edition", "the budget is in", "as a comparison" -> state the fact.
   KEEP who says it for government warnings, disputed claims and an operator's promises.
5. Local typography (but leave number spacing such as 10% or S$45 alone) and one form of each place name inside a guide.

## Leave alone
Numbers, prices, currencies, dates, times, names, conditions, hedges, negations, warnings, hotel names, links and their order, number of `**`, table shape,
`{placeholders}`. Every number the English writes in digits stays in digits (24 hours = "24 Stunden", never "rund um die Uhr"; ratio 4:1 stays); never put two numbers
side by side ("Highway 2 205 km"). Add no fact. A sentence that is clear and natural stays as it is: no matters of taste.

## Form of address (keep it everywhere)
de Sie · fr vous · es tú · it voi · pt European Portuguese (autocarro, comboio, pequeno-almoço) with the form the guides already use ·
nl je · pl ty form (zarezerwuj, możesz) · sv du · da du · no du (bokmål) · fi sinä form (varaa, voit)

## Dates
Write a full date the way this language does in prose, month in words ("14. Oktober 2026", "14 octobre 2026"); an ISO date in the text (2026-10-14) becomes that, with
` ## FACT iso`. In narrow table cells keep the short form that the table already uses.

## Reply
Only: number of edits; then, one line each, mistranslations or contradictions you could NOT settle (slug, line). No summary.
