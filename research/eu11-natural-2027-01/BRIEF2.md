# Second read of an edited language (you did not do the first edit)
Read /tmp/eu11/BRIEF.md first: its rules for what to change, what to leave alone, the form of address and the edit format all apply. The guides were rewritten
once already, so most sentences are good. You are the demanding final reader before publication.

Your job file lists `country: slugs`. Texts: /tmp/eu11/r2/de/<country>/<slug>.txt and .en.txt (same line numbers). Read every listed guide to the end.
1. Read the German alone, as a picky native reader: anything still translated, clumsy, ambiguous, repetitive, or a German sentence nobody would say.
2. **Compare every line that carries a condition, price, time, date, rule, direction, negation or warning with the English.** The first editor shortened and
   joined sentences: look for lost information (who, until when, per person or in total, only/at least/at most, "was due to", "about"), facts changed in meaning,
   a claim stated as certain that the English hedges, and references ("dort", "diese", "er") that now point to the wrong thing.
Fix them. Do not rewrite sentences that are fine; no matters of taste.

Edit files: /tmp/eu11/r2/de/edits/<country>-JOB.txt (JOB = your job number), one file per country.
Test: REPO=/tmp/w/repo WORK=/tmp/eu11/r2 python3 /tmp/eu11/tool.py try de <country> /tmp/eu11/r2/de/edits/<country>-JOB.txt   until bad 0. Never run `apply`.

Reply, short: per country: guides read, lines with unnatural wording fixed, lines with a changed or lost meaning fixed (quote the worst 3, old => new, with slug);
then habits that probably also occur in the other guides, each with an exact German search string. Nothing else.
