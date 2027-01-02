Read /tmp/eu11/BRIEF.md (what to leave alone, edit format). A second reader found habits that repeat in the German guides. Your hits file lists places a
search found: `country/slug line {habit} …context…`. Judge each from the context (open /tmp/eu11/r3/de/<country>/<slug>.txt or .en.txt at that line only if unsure);
fix the real ones, skip the correct ones.
- comma: no comma before "und" when the subject is the same and no subordinate clause/relative clause/apposition ends there.
- addr: "in der 15 Ngo Quyen Street" -> name first, address in brackets or "in der Ngo Quyen Street 15" only if no official form is broken (keep the number).
- guenstig: "am günstigsten" meaning "most convenient" -> praktisch/nächst-. Leave it when it means cheapest.
- budget: "kostet X pro Person günstig, Y mittel, Z komfortabel" -> "mit kleinem Budget / in der Mittelklasse / mit Komfort"; "Ein günstiger Tag" for a budget day -> "Ein Tag mit kleinem Budget".
- the: article before English "The X" ("im The Datai") -> "im Hotel The Datai", or drop "The".   - taj: "das Taj Mahal" everywhere (fix pronouns).   - ghat: das Ghat.   - mrt: "die Airport MRT".
- keta: das K-ETA (ein/kein/das; compounds like "die K-ETA-Website" are right).   - som: uzbekistan only -> Sum.   - werktag: uzbekistan visa/registration -> Arbeitstagen.
- stand: "Die Preise haben den Stand X" -> "Preisstand: X" or "(Stand X)".   - two: two numbers side by side -> reword.   - netto: Thai/Viet "net" price = all charges included.
- best: after "Am besten für | Ideal für" the cells need the accusative (or reword the header to "Für wen").   - also: comma splice ", prüfen Sie also" after a main clause -> ";" or ". … Sie daher".
- visit: "Der Verkehr X–Y hatte" -> "Die Züge X–Y hatten".
- kasten: Essenskasten (no reader sees a box) -> reword; Komfortwahl; Kernteile -> wichtigste Bauteile; "haben wir nicht gefunden" -> state that it is not published; nicht explodierte Waffen -> Blindgänger;
  Fadenflosser-Brasse -> Scheinschnapper; one name "Platz mit Stellfläche für übergroßes Gepäck" in Japan; "gewöhnlichen Januar" -> "im Januar außerhalb der Feiertage" if the English means that; nationale Tourismusseite -> drop the source;
  "Autos holen Sie" -> passengers are picked up; "nutzen ihn" -> check what it points to; ist das Reisen eingeschränkt -> kann ... sein; roten Kanal -> roten Ausgang; vollwertiger -> regulärer britischer Reisepass;
  "verspäten" cannot take an object; "Schätzung nach" -> auf Basis von; Überstunden (car hire) -> zusätzliche Mietzeit; mit Taxameter (fare) -> nach Taxameter; halbem Doppelzimmer -> des halben Zimmerpreises;
  letzten Tickets -> letzten Ticketverkauf; "teilen Sie die Fahrt" (share trip status) -> Fahrtverlauf mit Freunden teilen; "in keinen Teil" -> "rät für keinen Landesteil von Reisen ab"; Ein- und Aussteigen (station gates) -> beim Betreten und Verlassen der Station;
  ein Grab -> eine Fahrt mit Grab; Commonwealth ... -> Außenministerium; einfacher Fahrt -> pro Person und Strecke.
Write edits per country: /tmp/eu11/r3/de/edits/<country>-JOB.txt in the BRIEF format (two edits of one line must not overlap). Test each: REPO=/tmp/w/repo WORK=/tmp/eu11/r3 python3 /tmp/eu11/tool.py try de <country> <file> until bad 0. Never `apply`.
Work straight through the list in order, several countries per call. Reply only: number of edits, number skipped as correct.
