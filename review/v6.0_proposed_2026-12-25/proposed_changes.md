# Proposed changes to draft v6.0: implications of the 23 and 25 December footage

25 December 2026. **Applied on 26 December**, after Brendan agreed to items 2, 3 and 4 and answered on item 1: he doubts weather and suspects that the male came back, which section 11 now gives as his suspicion. They come from `reports/takeover_implications_2026-12-25/implications_report.md` (branch `claude/hypotheses-2026-12-25`), each checked again here.

| Change | Verdict |
|---|---|
| 1. Weather and nest Y (section 11) | Holds, with a correction: some light rain did fall. "Unlikely", not "ruled out". Cause stays open |
| 2. Seven or eight losses (Discussion) | Holds. 5.3% and 6.0% a day to 20 December are right. Nothing shows that the brood left |
| 3. Laying at tree 4, nest 1 (section 8) | 11-13 December stands; 9-12 does not fit the photographs of 11 December |
| 4. *Euryattus* (Discussion) | Holds: Jackson 1985, pp. 150 and 168 |
| 4. *Phaeacius* (Discussion) | Holds, but the author did suggest a cause: John 2020, p. 2 and Fig. 2:4 (p. 4) |

## 1. Section 11, the paragraph "The nest did not last"

**Checked.** Half-hourly automatic reports from Cairns Airport, about 5 km away (`data/cairns_airport_metar_2026-12-08_to_25.csv`, from the Iowa Environmental Mesonet archive). Between 18:48 on 23 December and 17:11 on 25 December: highest mean wind 19 km/h, no gust reported, and light rain in six reports, at 17:00-17:30 and 19:30-21:00 on 24 December. The reports give no usable rain amounts. The report's Cairns Racecourse figures (0.2 mm; strongest gust 30 km/h) could not be checked: the Bureau's page refuses automated reading, so they are left out below until someone opens it. The better control is on the site itself: the sheets of nest X and tree 4 nest 2 were whole on 25 December. The torn sheet of tree 4 nest 1 is the exception, and is stated.

**Figure.** The lined-up pair holds. The wax, the loose white speck and the bark are in place and the sheet is gone. In A the male is probably the brown shape just off the left edge of the sheet; he moves on and off it in that clip (20261223_182233). B is soft. Fig. 27M, N already shows the same thing, so this is offered as Fig. S4 (`figS4_candidate.jpg`), not as a main figure.

**Insert after** "...in three clips.":

> Weather is an unlikely cause. Cairns Airport, about 5 km away, reported light rain on the evening of 24 December and no wind above 19 km/h between the two visits; two other sheets on these trees, nest X and nest 2 on tree 4, came through the same days whole, although that of nest 1 on tree 4 was torn; and beside nest Y a loose speck of white wax stayed where it was while the sheet went (Fig. S4). Something seems to have taken the silk and left what lay next to it.

**Caption, Fig. S4:** Nest Y before and after its loss, turned and scaled to the same bark. A, 23 December 2026, about 18:24, with the male probably just off the left edge of the sheet; B, 25 December, about 17:12. The circles, added, mark the same speck of wax. Frames from phone video, cropped.

## 2. Discussion, "Losing clutches"

**Recalculated** with `analysis/clutch_exposure/clutch_loss.py` (exact Poisson intervals).

| | 8 losses | 7 losses |
|---|---|---|
| To 20 Dec, 133.3 clutch-days (table as it stands) | 6.0% (2.6-11.8) | 5.3% (2.1-10.8) |
| To 25 Dec, 146.8 clutch-days (tree 4 nests carried to 25 Dec; nest 1 laid 11-13 Dec) | 5.5% (2.4-10.7) | 4.8% (1.9-9.8) |
| Surviving 21 days, to 25 Dec | 32% | 37% |

The exposure table still has the old laying date for tree 4 nest 1, so the 25 December row should replace the old one. Nest Y is not counted as a lost clutch, because no eggs were seen in the new sheet.

**For a finished brood:** the sheet was 16-21 days old, and female M's first spiderling walked free on day 21. **Against:** the sheet was whole, with the female on it, at 18:59 on 15 December; no young or cast skins were ever seen there; female B's brood took 36 days to come out. An attack remains the simpler reading, so eight stays the main figure and seven is the alternative. Rain may have played a part here: the airport had showers at 05:10-06:30 on 17 December.

**Replace** the sentence beginning "Dividing losses by the days" and the one after it:

> Dividing losses by the days on which clutches were at risk (Mayfield 1975) gives an exploratory estimate of about 5.5% a day to 25 December 2026 (8 losses in about 147 clutch-days; exact 95% interval 2.4–10.7%; 4.2–7.4% if every uncertain date is taken at its longest or shortest; `data/clutch_exposure.csv`). One of the eight is open to doubt: female D’s second sheet was 16–21 days old when it went, and female M’s first spiderling was walking free on day 21, so that brood may have finished and left, although no young or cast skins were seen. With seven losses the estimate is about 4.8% a day (1.9–9.8%). At these rates about a third of clutches would survive 21 days, the age at which female M’s first spiderling was walking free.

Also to change if accepted: "Eight of nine" (Table of comparisons, limitations) gains "or seven, if one brood had already left"; "Of nine wild clutches whose end is known, one produced spiderlings" gains "and a second may have".

## 3. Section 8, the second wild brood

**One range: the evening of 11 December to 13 December (about 85%).**

- *The young.* Female M's young were dark and banded by day 13 and still dark, with cast skins among them, on day 16; female J's were at this stage at 12-16 days. That alone gives 9-13 December. The airport averaged 28.3 °C over 12-24 December, against 28.1 °C at female M's clutch, so the timetable should carry over; the trunk itself was not measured.
- *The sheet.* 8 December: broad and white. 11 December, 18:35-18:36: a few strands, bare bark showing beside and in front of her, her abdomen broad. 17 December: dense again, her abdomen slimmer.
- *What a thin sheet shows.* There was no finished egg sheet in view, and nest 2 on the same tree had one within a day of laying. *What it does not show:* that there were no eggs. The bark beneath her body is hidden, a small new clutch could lie there, and abdomen size also follows meals and camera angle. So 9-11 December is unlikely, not excluded.
- *Unexplained:* the sheet of 8 December went while she stayed. Whether it had covered eggs is unknown.

Expected dates move with it: cast skins about 27-29 December, first free spiderling about 1-3 January.

**Replace** from "The sheet, dense on 8 December" to the end of the paragraph:

> Counting back from the young alone gives 9–13 December. The photographs narrow it. The sheet was broad and white on 8 December; at 18:36 on 11 December only strands of it were left, bare bark showed around the female, and her abdomen was broad; by 17 December the sheet was dense again and she was slimmer. A finished clutch at nest 2 on the same tree was under a dense sheet within a day. I therefore take her to have laid between the evening of 11 December and 13 December. A thin sheet does not prove that there were no eggs, since any beneath her body would have been hidden, so a laying a day or two earlier is unlikely but not excluded. What became of the sheet of 8 December, and whether it had covered eggs, is not known. The trunk’s temperature was not measured; the air at Cairns Airport averaged 28.3 °C from 12 to 24 December, close to the 28.1 °C beside female M’s clutch.

Table 4 needs no change.

## 4. Discussion

**Jackson 1985, read in the PDF.** P. 150: males built no nests; all sexes and ages were found in suspension nests in nature, males sometimes sharing one with a sub-adult female; in the laboratory all adopted vacated ones. P. 168: males and juveniles will adopt abandoned suspension nests. So the *adoption* of empty nests is a laboratory observation. Already in the reference list.

**John 2020, read in the PDF.** P. 2: seven days after the structure was first seen, its upper silk was torn off and discarded; eggs or egg remnants were present. The report calls the cause unknown, but John suggests that the female may have eaten her own eggs, as *Phaeacius* does in captivity. Fig. 2:4 (p. 4) shows her at the uncovered sac on 6 May 2020. One female.

**Insert after** "...courted the female when she returned (Jackson 1988).":

> In the Queensland salticid *Euryattus* males build no nests, but in the laboratory they adopted vacated ones (Jackson 1985: 150, 168), so an empty nest may be worth having for its own sake.

**Add at the end of the paragraph** "Not all enemies need be of other species":

> Nor need the damage always be an enemy’s. In a *Phaeacius* on a palm trunk in the Andaman Islands the upper silk of an egg sac was torn off within seven days while the female stayed beside it, and the author suggested that she had eaten her own eggs (John 2020: 2). Two of the sheets here, those of female D and of nest 1 on tree 4, also went or thinned while a female remained. Whether a *Gelotia* female ever removes her own silk was not seen.

**Reference:** John, S. J. (2020). Hunting and brooding behaviour in *Phaeacius* sp. indet. (Araneae: Salticidae: Spartaeini), a new record for the Andaman Islands. *Peckhamia* 213.1: 1–6.
