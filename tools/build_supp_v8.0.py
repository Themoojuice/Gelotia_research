"""Build the v8.0 supplement: src/v6.0/08_supp.md + Table 3 of v6.0 + src/v8.0/corrections.py -> drafts/v8.0/supplement.html and supp/*.csv

The old record is reused, but every row is renamed (letters to names), stripped of links, figure numbers, iNaturalist
numbers and distances from Site 1, and put right where later work changed it. A change that no longer finds its row stops the build."""
import csv
import html
import importlib.util
import re
import shutil
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "drafts/v8.0"
DATA = OUT / "supp"
PAPER = "https://claude.ai/artifact/2v2cxoWnDfT13Nx8FyTpWU"
LOG = Path("/mnt/project-files/gelotia_video_master_20261231/video_master_log.csv")
strip_q = lambda t: re.sub(r'<sup class="aq"[^>]*>(?:<a[^>]*>[^<]*</a>)+</sup>', "", t)
OLD = strip_q((ROOT / "src/v6.0/08_supp.md").read_text())
spec = importlib.util.spec_from_file_location("corrections", ROOT / "src/v8.0/corrections.py")
WRONG = importlib.util.module_from_spec(spec)
spec.loader.exec_module(WRONG)
WRONG = WRONG.WRONG


def md(text):
    return subprocess.run(["pandoc", "-f", "markdown-implicit_figures", "-t", "html"], input=text, capture_output=True, text=True, check=True).stdout


def rows_between(start, end, text=OLD):
    part = text[text.index(start):]
    part = part[:part.index(end)]
    rows = [[c.strip() for c in r.strip().strip("|").split("|")] for r in part.splitlines() if r.startswith("|")]
    return rows[0], rows[2:]


NAMES = [
    (r"[Ff]emale J \(nest Y\)", "the orange girl"), (r"[Ff]emale D \(nest X\)", "the low female"), (r"[Ff]emale D’s hollow \(nest X\)", "the low female’s hollow"),
    (r"[Ff]emale of nest Y", "the orange girl"), (r"[Ff]emale J’s nest \(nest Y\)", "the orange girl’s nest"),
    (r"[Nn]est X, tree 1, low", "the low nest on tree 1"), (r"site of nest X, low on tree 1", "site of the low nest on tree 1"), (r"[Nn]est X", "the low nest on tree 1"), (r"probably D\b", "probably the low female"), (r"probably C\b", "probably Sally2"), (r"perhaps K\b", "perhaps the knob girl"), (r"nests 1 and 2", "first and second nests"), (r" \(Fig\. 9D shows the same wound on 17 December\)", ""), (r"probably nest 2", "probably the second nest"), (r"nest 1 until", "the first nest until"), (r"[Tt]ree 4, nest 1:", "Tree 4, first nest:"), (r"[Tt]ree 4, nest 2:", "Tree 4, second nest:"), (r"[Nn]est Y", "the orange girl’s nest"),
    (r"[Ff]emales A and B", "Sally and Minty"), (r"[Ff]emales C and M", "Sally2 and Molly"), (r"[Ff]emales E and D", "the high and low females"),
    (r"[Ff]emale A\b", "Sally"), (r"[Ff]emale B\b", "Minty"), (r"[Ff]emale C\b", "Sally2"), (r"[Ff]emale D\b", "the low female"), (r"[Ff]emale E\b", "the high female"),
    (r"[Ff]emale G\b", "the tree 2 female"), (r"[Ff]emale J\b", "the orange girl"), (r"[Ff]emale K\b", "the knob girl"), (r"[Ff]emale M\b", "Molly"), (r"[Ff]emale R\b", "the Redlynch female"),
    (r"[Mm]ale H\b", "Harry"), (r"[Mm]ale S\b", "Steve"), (r"[Mm]ale “Ron”", "Ron"),
    (r"tree 4, nest 1|nest 1 on tree 4|[Tt]ree 4 nest 1", "tree 4, first nest"), (r"tree 4, nest 2|nest 2 on tree 4|[Tt]ree 4 nest 2", "tree 4, second nest"),
]
CODE = {"the orange girl": "J", "the low female": "D", "the high female": "E", "the tree 2 female": "G", "the knob girl": "K", "the Redlynch female": "R",
        "Sally2": "C", "Sally": "A", "Minty": "B", "Molly": "M", "Harry": "H", "Steve": "S", "Ron": "N"}


def clean(c):
    c = re.sub(r"\[([^\]]+)\]\(https?://[^)]+\)", r"\1", c)
    for a, b in NAMES:
        c = re.sub(a, b, c)
    c = re.sub(r"\s*\((?:sections? \d+|Materials and methods|Methods|judgement; Methods|[^()]*[Ee]arlier drafts?[^()]*|[^()]*unassigned in earlier drafts[^()]*)\)", "", c)
    c = re.sub(r"(?:\.|;|(?<=Gelotia))?\s*(?:Its position is Site 1: )?[Ee]arlier drafts (?:had a female|took 2026|attributed it|counted him)[^.|]*", "", c)
    c = re.sub(r"[;,]? ?(?:partly )?(?:Figs?\.? S?\d+[A-Z]?(?:[–,] ?[A-Z]?\d*[A-Z]?(?= ?[,;)–]|, [A-Z]\b))*(?:, [A-Z](?=[,;)]))*(?:, S?\d+[A-Z](?:[–,] ?[A-Z])?)*(?: and \d+[A-Z]?)?(?:, to come)?)", "", c)
    c = re.sub(r"[;,]? ?Videos? S\d+(?:, S\d+| and S\d+)*(?:, \d\d:\d\d)?", "", c)
    c = re.sub(r"iNat(?:uralist)? ?(?:note)? ?\(?(?:on )?\d{6,}\)?|iNat \d{6,}|, observation \d+|\(\d{9}\)", "iNaturalist", c)
    c = re.sub(r"iNat\b(?!u)", "iNaturalist", c)
    c = re.sub(r",? ?(?:at a site )?about [\d.–]+ k?m (?:[NESW]+|north|south) of S1|, [\d.]+ km [NESW]+ of S1| about [\d.]+ k?m from S1|, [\d.–]+ km from S1| \([\d.–]+ km\)", "", c)
    c = re.sub(r"\(\s*[;,]?\s*", "(", c)
    c = re.sub(r"\s*\(\s*\)", "", c)
    c = re.sub(r"\s+([,;.)])", r"\1", c)
    c = re.sub(r"  +", " ", c).strip()
    c = re.sub(r"\bthe the\b", "the", c)
    c = c.replace(" the hollow of.", " the hollow where the gravid female sat.").replace(" as in and E", "").strip(" ;,")
    return "T" + c[1:] if c.startswith("the ") else c


def who(c):
    """Names in the 'Animal' column carry their code."""
    c = clean(c)
    for n, k in CODE.items():
        c = re.sub(rf"(?i)\b{n}\b(?!2|’s| \()", lambda m: f"{m[0]} ({k})", c, count=1)
    return c


# (start of the date cell, text in the row that picks it out, {column: new text}); column 0 date, 1 animal, 2 observation, 3 evidence. None deletes the row.
FIX = [
    ("25 Oct 2026", "Eats a fly; male H mates", {0: "23 Oct 2026, 15:58", 2: "Sally2 eats a large fly; Harry mounts and mates with her while she feeds. She had backed off from him the first time. The photographs carry the time; the approach is from memory", 3: "Three photographs; my account; notebook has the fly on 27 Oct"}),
    ("Oct 2026, by 26 Oct", "Palp-raising", {1: "Captive males, probably Harry in clip 875 and another male in clip 881", 2: "Palp-raising display filmed in the enclosure: palps held up, one or both, for many seconds, with no rhythmic waving; in 881 one leg held lifted over his back, and briefly one held straight out in front. A blurred second animal, probably Sally2, in 875 at 0:01–0:05", 3: "Edited clips 875, 879 and 881; no filming date on any of them"}),
    ("26 Oct 2026, 08:17", "On a branch", {1: "Captive male, probably not Harry"}),
    ("26 Oct 2026, 08:25", "Five minutes before", {1: "Female C; a captive male, probably not Harry"}),
    ("26 Oct 2026", "lunges at male H", {0: "26 Oct 2026, 08:31", 1: "Female C; a captive male, probably not Harry", 2: "She lunges at the male, who escapes", 3: "Video IMG_0914"}),
    ("24 Nov 2026", "3 m from tree 1", {2: "Guarding eggs in a nest on tree 2; about 15 cm from the eggs when found, she returns over them as the camera approaches, without displaying"}),
    ("29 Nov 2026, 13:21–13:25", "Holding", {2: "Holding a *Jacksonoides*, probably *J. queenslandicus*, as prey in her chelicerae on the bark; the 93-s video shows feeding, not capture"}),
    ("2 Dec 2026, 15:26", "Feeding", {2: "Feeding on a subadult male *Jacksonoides*, probably *J. queenslandicus*, with long dark chelicerae and long first legs"}),
    ("14 Dec 2026, 17:55", "Catches", {2: "Catches a small, pale-legged spider on the wall of her enclosure in a single strike. Tweezers are in shot, nudging the prey toward her", 3: "Video 20261214_175533"}),
    ("23 Dec 2026, 18:42:50", "Very small", {1: "Very small jumping spider, species not known"}),
    ("25 Dec 2024,", "Both broods emerge", {0: "25 Dec 2024", 2: "Both broods found emerging on the same day: about 40 on the tree, about 44 indoors (confirmed by phone). Spiderlings use the stalking walk before their first meal"}),
    ("26 Jan 2025", "Young females", {2: "Close to maturity, in bark crevices"}),
    ("26 Nov 2026, night", "32 days after", {2: "Lays her clutch, 34 days after mating"}),
    ("By 31 Oct 2026, 20:13", "lifts and lowers", {1: "Captive male, probably Steve, by file number and date"}),
    ("29 Nov 2026, 13:21–13:25", "Holding", {1: "Adult female on tree 2 or tree 3; not the orange girl"}),
    ("25 Nov 2026, 17:58", "Between the loss", {2: "Her hollow between the loss of her first clutch and the laying of her second"}),
    ("25 Nov 2026, 18:03", "without eggs", {1: "Female J"}),
    ("9 Nov 2026", "sucked out", {2: "Feeding notes: a fly “sucked out”, a small spider “chewed and swallowed”; a housefly took 2 h; a fruit fly at 16:30 took 1½ h"}),
    ("24 Dec 2024", "Listed in earlier", None),
    ("3 Nov 2024", "CapCut", None),
    ("18–? Nov 2026", "Elongate eggs", {1: "Not *Gelotia*: a planthopper’s eggs"}),
    ("26 Dec 2026, 16:33:35", "five times each", {2: "Palps raised and first legs in a V, five times each; he runs past her, turns and mounts at 2:08; eleven pumps; they break apart at 2:55"}),
    ("26 Dec 2026, 15:47:39", "Both in one frame", {2: "Both in one frame and facing each other, seven or eight of her body lengths apart; she rushes three to four body lengths at him and stops short, and he bolts"}),
    ("23 Dec 2026, 18:22–18:43", "On the sheet", {1: "Scarface on the orange girl’s nest; the orange girl off it", 2: "On the sheet from 18:22:33, off it twice for about 40 and 27 s, and on it in every later clip that shows the nest, to 18:43:48; a full turn on the silk. She is on bark at 18:31:43, and beside the nest at 18:32:57 and 18:43:21. At 18:41:49 both are in one frame, four or five body lengths apart and facing each other"}),
    ("28 Apr – 13 May 2026", "Earlier drafts excluded", {2: "A female *Gelotia* on a sheet of crimped white silk in a bark hollow on S1 from 28 Apr, recorded then as probably Sally; on 3 May spiderlings in file on threads below the nest, and my note that the female was not Sally and the spiderlings not *Gelotia* (probably *Jacksonoides*); nest empty 13 May. The spiderlings do not match known *Gelotia* spiderlings"}),
    ("26 Dec 2026, 16:08", "Palps held forward", {2: "Palps held forward and apart, not raised; no female in frame"}),
    ("20 Dec 2026, 18:28", "A walk round", {2: "A walk round trees 1–4 naming each nest site. Female near the low nest on tree 1 (0:40); a female on the spot of the tree 2 female’s lost nest (4:32–5:05); the orange girl’s nest bare at 1:31–1:46, its female back on it at 3:24; both females of tree 4 on their nests"}),
]
NEW = [  # (row goes after the last row whose date cell starts with this, row)
    ("4 Oct 2026", ["11 Oct 2026", "Female at Site 1", "Over something reddish, perhaps a large leafhopper; the prey cannot be told from the pictures", "Photographs"]),
    ("23 Oct 2026", ["About 24 Oct 2026", "Sally2 (C), Harry (H)", "She kills and eats him. The day after mating as I remember it; the notebook has it on 28 Oct", "My account; notebook"]),
    ("10 Dec 2026, 22:14", ["10 Dec 2026, 22:33", "Molly’s (M) young", "Day 16: live young under the silk, backlit through the wall, dark bodies and pale legs", "Video 20261210_223320"]),
    ("25 Dec 2026, 17:14", ["25 Dec 2026, 17:32", "Adult female, eight legs, tree not noted", "Hanging in a loose, dusty web of old silk; not plucking, not eating", "Photograph"]),
    ("26 Dec 2026, 16:06", ["26 Dec 2026, 16:07:36", "Adult male, almost certainly Scarface (F)", "Leaps out of the picture, just after I touched his leg by accident", "Video 20261226_160732"]),
]
AFTER = [
    ["27 Dec 2026, 13:22–13:24", "Low female (D); both tree 4 females (P, Q)", "All three on their nests", "Video 20261227_132212"],
    ["27 Dec 2026, 13:25", "Orange girl’s (J) hollow", "Bare bark, nobody in it; the planthopper’s wax still above", "Video 20261227_132449"],
    ["27 Dec 2026, 13:30–13:35", "A small, plain female on tree 2", "Walking about, no nest in sight; eight legs, so not the orange girl", "Videos 20261227_133058, _133148, _133348, _133440"],
    ["28 Dec 2026, 12:26–12:35", "Low female (D)", "On her third sheet, about 13 by 14 mm against a ruler; eggs not seen", "Video 20261228_122628; photographs"],
    ["28 Dec 2026, 12:44–12:45", "Tree 4, first nest (P) and second (Q)", "First nest: the mother there, no young to be seen where they sat on 25 Dec. Second nest: sheet whole, no spider seen on it", "Video 20261228_124450; photographs"],
    ["28 Dec 2026, 12:47", "A female on tree 4, eight legs", "On bare bark, spreading and closing her palps, no other spider in the picture", "Video 20261228_124710"],
    ["29 Dec 2026, 17:57–17:59", "Orange girl (J)", "Back in her old hollow on tree 3: four left legs, three right, abdomen round, a thin new cover over her and bare bark under her", "Videos 20261229_175749 to _175941; seen by me"],
    ["29 Dec 2026, 18:00–18:03", "Tree 4 females (P, Q)", "First nest: the mother there, no young made out. Second nest: a female on bare bark beside the large white oval, eight legs", "Videos 20261229_180039 to _180250"],
    ["29 Dec 2026, 18:07", "Low female (D)", "On her sheet", "Video 20261229_180749"],
    ["30 Dec 2026, 17:52–17:55", "Orange girl (J)", "Slimmer, on a thick new mat, with rounded tan shapes under the silk; three right legs. Eggs seen by me that evening", "Videos 20261230_175202, _175429; my account"],
    ["30 Dec 2026, 17:56", "Tree 4, first nest (P)", "The mother there; no young made out", "Video 20261230_175626"],
    ["30 Dec 2026, 17:58–18:00", "Tree 4, second nest (Q)", "A female on the sheet; dark bodies and banded legs under the silk", "Videos 20261230_175842, _175946"],
    ["30 Dec 2026, 18:00", "Low female (D)", "On her sheet, no young to be seen", "Video 20261230_180017"],
    ["1 Jan 2027, 16:21", "Orange girl (J)", "Still on the mat, right fourth leg missing", "Video 20270101_162146"],
    ["1 Jan 2027, 16:22", "Probably the low female (D)", "On a thick white mat behind hanging wax", "Video 20270101_162234"],
    ["1 Jan 2027, 16:26 and 16:31", "Tree 4, first nest (P)", "No mother in view; several pale, empty skins in the silk; no live young seen", "Videos 20270101_162634, _163109"],
    ["1 Jan 2027, 16:28", "Tree 4, second nest (Q)", "A female on the sheet, probably with dark young under the silk", "Video 20270101_162825"],
    ["1 Jan 2027, 16:29", "A female off any nest", "Walking on mossy bark; both fourth legs present, so not the orange girl; perhaps the mother from the first nest on tree 4", "Video 20270101_162940"],
]

MORE_WRONG = [
    ("Two sightings on 29 September 2024.", "There was one. The other photograph is a <i>Jacksonoides</i>."),
    ("A sac on 2 January 2025, gone by the 6th; a male at the sac on the 9th.", "The dated notes and photographs support neither."),
    ("Sally with her front legs in a V, 25 December 2025.", "All her visible feet were down."),
    ("A female on the bark at dusk, 30 December 2025.", "An edited copy of film from the morning of the 28th. So were the “new” clips of June and July 2026: all were edits of older ones."),
    ("An adult male, 1 January 2026.", "His palps were swollen and pale, so he was one moult short of adult."),
    ("The gravid female of 11 November 2026.", "Put down first as Sally2 indoors, then as the high female. The picture shows the low hollow on tree 1."),
    ("Sally2 waving both front legs, 27 November 2026.", "They were the first and second legs of one side."),
    ("Nests mixed up, 5 to 17 December 2026.", "Several photographs of the low nest on tree 1, the orange girl’s nest, the knob girl’s and the two on tree 4 were filed under one another until the bark was matched."),
    ("Tree 2 empty on 20 December 2026.", "A large female was on it. She had been missed."),
    ("His palps up at 4:08 pm on Boxing Day.", "They were held forward and apart."),
    ("Trees 1 and 2, three metres apart.", "About six."),
    ("Percentages of certainty.", "Versions 7.0 to 7.2 gave figures such as 85% or 97% for how sure we were. They were judgements, not measurements. Version 8.0 gives the evidence instead. The measured percentages stay."),
]


def record():
    head, rows = rows_between("**Table S1.**", "### S2.")
    for when, has, new in FIX:
        hits = [r for r in rows if r[0].startswith(when) and any(has in c for c in r)]
        assert len(hits) == 1, (when, has, len(hits))
        if new is None:
            rows.remove(hits[0])
        else:
            for k, v in new.items():
                hits[0][k] = v
    mating = next(r for r in rows if r[0].startswith("23 Oct 2026"))  # back into date order, before "Oct 2026, by 26 Oct"
    rows.remove(mating)
    rows.insert(next(i for i, r in enumerate(rows) if r[0].startswith("18 Oct 2026")) + 1, mating)
    rows = [[re.sub(r"\*", "*", clean(r[0])), who(r[1]), clean(r[2]), clean(r[3])] for r in rows]
    for after, row in NEW:
        at = max(i for i, r in enumerate(rows) if r[0].startswith(after))
        rows.insert(at + 1, row)
    return rows + AFTER


it = lambda c: re.sub(r"\*(.+?)\*", r"<i>\1</i>", html.escape(c, quote=False))


def table(head, rows):
    return ('<table class="stack"><thead><tr>' + "".join(f"<th>{h}</th>" for h in head) + "</tr></thead><tbody>" +
            "".join("<tr>" + "".join(f'<td data-l="{h}">{it(c)}</td>' for h, c in zip(head, r)) + "</tr>" for r in rows) + "</tbody></table>")


POSTURES = [
    ["Palps raised", "One or both palps held up above the front of the head and kept there as he moves", "Two captive males, one probably Harry (steady); Scarface, 26 Dec 2026 (rocking from side to side); a wild male, 14 Nov 2026 (in front of and beside the face)", "Both up for about 11 s and one for about 24 s in a 28-s clip; 6 to 29 s at a time on 26 Dec"],
    ["Palps raised and V in turn", "Palps up with the first legs raised and bent, then palps down with the first legs straight in a wide V, and back. He gains ground with the Vs", "Scarface, behind a female who faced away", "Five of each in 127 s; Vs of 2, 9, 9, 9 and 17 s by hand"],
    ["V alone", "First legs up in a V", "Wild male, 19 Dec 2024, no female in frame", "About 3 s"],
    ["First legs arched, palps up", "First legs arched forward, palps before the face", "Wild male, 1 Jan 2025", "At least 12 s"],
    ["Palp swinging", "Palps swung down and out and back in, one first leg lifted", "Wild male, 29 Dec 2024", "Not timed"],
    ["Leg over the back", "One leg, first or second, lifted over the back with both palps up", "One captive male, one clip", "Not timed"],
    ["One palp raised, briefly", "One palp out and up to the level of the rear eyes, the other down", "Wild male, 6 Jun 2026", "About 1 s"],
    ["Both palps up and back, once", "Display or a wipe of the face; the film does not say", "Scarface, beside the orange girl’s nest, 23 Dec 2026", "About 1 s"],
    ["Approach and mounting", "He comes up behind her, runs forward past her side, turns, and is on her, facing her hind end", "Scarface and the orange girl; Harry and Sally2 in the same position", "47 s on her (wild); not known (captive)"],
    ["Abdomen turned", "Her abdomen rolls to bring one flank to his palps and stays there", "Orange girl, 26 Dec 2026", "Starts about a second after he mounts"],
    ["Pumps", "Quick movements while he is on her, each turning her abdomen a little", "The same pair", "Eleven, then stillness"],
    ["Breaking apart", "The pair separate violently; who moves first is not resolved", "The same pair", "Under a second"],
    ["Female palp movement", "Pale palps circling or opening and closing, together or out of step. Ordinary in females walking about alone", "Six wild females, with and without a male about", "A stroke every 1.5 to 3 s in most; 1 to 2.5 a second on 23 Dec, a male close by"],
    ["Rush at a male", "Facing him, she runs or leaps at him and stops short. Like “charging” in *Portia* (Jackson & Hallas 1986a: 456)", "Orange girl, 26 Dec 2026, 3:47:59 pm", "A fraction of a second"],
    ["Lunge at a male", "He escapes", "Sally2 at a male who was probably not Harry, 26 Oct 2026", "Under a second"],
    ["Flutter", "Rapid fluttering at an approaching male *Jacksonoides*, then a run to the hollow", "Low female, 24 Nov 2026; seen, not filmed", "Not timed"],
    ["Single legs waved", "One leg and then another, with other odd movements, when threatened", "Minty, Nov 2024; from my note", "Not timed"],
    ["Two front legs raised", "First and second legs of one side held up; signal or brace, not settled", "Sally2, 27 Nov 2026 and about 30 Oct 2026", "5 and 8 s"],
]


def notebook():
    _, rows = rows_between("**Table S4.**", "**Table S5.**")
    for r in rows:
        if "mating took place" in r[3]:
            r[3] = "Ate a fly; mating took place during this meal (photographs: 23 Oct)"
        r[2], r[3] = who(r[2]), clean(r[3])
        r[4] = re.sub(r"\s+", " ", r[4])
        r[0] = r[0].replace("*", " †")
    return rows


def molly():
    _, rows = rows_between("**Table S7b.**", "### S8.")
    return [[clean(c) if i == 4 else c for i, c in enumerate(r)] for r in rows]


def observers():
    _, rows = rows_between("**Table S6.**", "### S7.")
    for r in rows:
        if "Brinsmead" in r[2]:
            r[2] = "Cairns"
    return rows


def film_log():
    rows, edits = [], 0
    for x in csv.DictReader(LOG.open(encoding="utf-8-sig")):
        s = x["what_it_showed"]
        if x["gelotia"].startswith("Not") or re.search(r"Same content|Not Gelotia|No Gelotia|[Oo]ther jumping|Another jumping|Small yellow|no spider$|no spider\b(?! seen)|Not resolved|Rounded dark", s) or x["file"].startswith(("Seven_Legs", "20261222_1259")):
            continue
        edit = bool(re.search(r"^(edit of|of 2026|Edit of|MacroCut version|14 s cut|Same as)|not named in v6.0", s)) or "Same as 163333" in s or x["file"].endswith(".MOV.mp4") and "v6.0" in s
        edits += edit
        s = re.sub(r"\s*(CORRECTED|ADDED) 2 Jan:?.*$", "", s)
        s = re.sub(r"viewed 26-27 Dec, not named in v6.0 or logs|logged, not used in v6.0|used in v6.0", "logged; no description kept", s)
        s = re.sub(r"\s*\(\d+%(?:; ([^)]*))?\)|,? \d+%(?: from the film)?| \(\d+%\)", "", s).replace("Brendan", "the author")
        s = re.sub(r"Eggs:.*$", "Eggs seen by the author that evening", s)
        if re.search(r"20261226_154739|20261223_184149|20261226_155611|20261228_124710|20261223_183232|20261226_160732|1000272875|20261214_175533", x["file"]):
            s = "One of the ten moments in Table A4. Details held back until the author has timed it"
        rows.append([x["file"], x["date_from_name"] or "", "edit or copy" if edit else "clip", s.strip(), re.sub(r" frames/s$", "", x["how_closely_viewed"]) if "not re-viewed" in x["how_closely_viewed"] else x["how_closely_viewed"]])
    rows.sort(key=lambda r: (r[1] or "9", r[0]))
    with (DATA / "film_log.csv").open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["file", "date_from_name", "kind", "what_it_shows", "how_closely_viewed"])
        w.writerows(rows)
    return len(rows), edits


def data_files():
    shutil.rmtree(DATA, ignore_errors=True)
    DATA.mkdir()
    for f in ("clutch_exposure", "record_days", "indoor_logger_2026-11-27_to_2026-12-06", "cairns_airport_metar_2026-12-08_to_25"):
        shutil.copy(ROOT / f"data/{f}.csv", DATA / f"{f}.csv")
    p = DATA / "clutch_exposure.csv"
    p.write_text(p.read_text().replace("draft_letter,", "code,", 1).replace("\nT4-1,", "\nP,").replace("\nT4-2,", "\nQ,"))


def main():
    data_files()
    n, edits = film_log()
    rec = record()
    with (DATA / "dated_record.csv").open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["date", "animal", "observation", "evidence"])
        w.writerows([[c.replace("*", "") for c in r] for r in rec])
    wrong = "".join(f'<h3>{h}</h3><dl class="err">' + "".join(f"<div><dt>{a}</dt><dd>{c}</dd></div>" for a, c in rows) + "</dl>"
                    for h, rows in WRONG + [("Smaller slips in the record", MORE_WRONG)])
    count = sum(len(r) for _, r in WRONG) + len(MORE_WRONG)
    _, temps = rows_between("**Table S9.**", "### S10.")
    secs = [
        ("s1", "S1. Every correction", f"<p>These spiders are hard to see, and earlier versions of this paper were wrong about some of them. A record is only worth keeping if its mistakes are kept with it. Here are {count} things that were believed, by me, by the AI that read the film, or by a draft, and what put them right. “The AI” is Claude (Anthropic). Version numbers are those of the drafts, which ran from 2024 to January 2027.</p>".replace(", which ran from 2024 to January 2027", "") + wrong),
        ("s2", "S2. The dated record", "<p>Every accepted observation, oldest first, to 1 January 2027. Names are those of the paper, with each animal’s code beside it. “Notes” are my timeline for 2024–2025, and “notebook” is the captive notebook (S4). P and V numbers are photographs and videos in my archive up to 11 November 2026. Later pictures go by file name, with the number taken at that session in brackets. S1 is Site 1, S1b a spot about 55 m from it, and S3, L4 to L7 and R1 are other localities; exact places are withheld. Times are local. “Observer” is me, from memory or judgement. An animal named on a nest was put there by matching the bark, unless the row says otherwise.</p>" + table(["Date", "Animal", "Observation", "Evidence"], rec)),
        ("s3", "S3. Postures and movements", "<p>A provisional list. One courtship has been filmed from display to separation, so the order of its parts cannot yet be called typical.</p>" + table(["Element", "What it looks like", "Seen in", "How long"], POSTURES)),
        ("s4", "S4. The captive notebook, 25 October to 20 November 2026", "<p>The notebook’s own words are in the last column. † The first six entries are late. The fly of 27 October is the one Sally2 was eating when she mated, and the photographs of that are from the 23rd.</p>" + table(["Date", "Time", "Animal", "Observation", "Notebook text"], notebook())),
        ("s5", "S5. Molly’s clutch, day by day", "<p>Laid on 24 November 2026, day 0. Each session was scored for the most advanced stage in view, from one or two photographs, by the AI. The stages are working ones, read through a phone macro lens: <b>Y</b> yolk only; <b>H</b> hatched from the egg membrane, smooth and pale; <b>S</b> dark, with hairs and leg bands; <b>M</b> shed skins among the young; <b>X</b> out and walking.</p>" + table(["Day", "Date", "Sessions (photographs)", "Stage", "Notes"], molly())),
        ("s6", "S6. Temperature and humidity indoors", "<p>Daily summary of the logger beside Molly’s clutch, one reading every 15 minutes. The first and last days are part days. The logger record ends on day 12.</p>" + table(["Date", "Readings", "Lowest °C", "Mean °C", "Highest °C", "Lowest RH %", "Mean RH %", "Highest RH %"], temps)),
        ("s7", "S7. Records by other observers", "<p><i>Gelotia</i> in other people’s iNaturalist records, identified by me from the photographs.</p>".replace(", identified by me from the photographs", "") + table(["Date", "Observer", "Locality", "What the photographs show", "iNaturalist no."], observers())),
        ("s8", "S8. Film log and data files", f"""<p>The film log lists {n} files. Of these, {edits} are marked as edits or second copies of other clips. The descriptions are the AI’s working notes, made from sampled frames, and the last column says how closely each clip was looked at. That leaves {n - edits}. The paper’s count of 228 was kept separately, as the clips came in, and the clip between the two has not been traced. Where the log and the dated record differ, the record is the later reading. Details of the eight moments still to be timed by hand are held back.</p>
<p>These files go with the supplement:</p>
<ul><li><b>film_log.csv</b>: every clip of the species</li><li><b>dated_record.csv</b>: table S2</li><li><b>clutch_exposure.csv</b>: days at risk for each clutch, behind the loss rate</li>
<li><b>record_days.csv</b>: days with a wild record, and with an adult male</li><li><b>indoor_logger.csv</b>: raw temperature and humidity</li><li><b>cairns_airport_metar.csv</b>: weather at the airport, 8 to 25 December 2026</li></ul>"""),
        ("s9", "S9. The two animals known by their own marks", '<figure><img src="fig/fs3_seven_legs.jpg" alt="Six views of one female from above, three legs on her right side marked with yellow dots"><figcaption><b>Figure S1.</b> The orange girl, 26 November to 23 December 2026. Yellow dots mark the three legs on her right; there are four on her left. A, 26 November; B, 30 November; C, 8 December; D, 15 December; E, 17 December; F, 23 December, off her nest while the male was on it, the arrow on the stump of her right fourth leg. Dots and arrow added. Not to one scale.</figcaption></figure>'
         '<figure><img src="fig/fs7_male_mark.jpg" alt="Six close views of a male’s head from above, a short black dash circled inside the right rear eye"><figcaption><b>Figure S2.</b> Scarface on 23 and 26 December 2026. Circled, the short black dash just inside his right rear eye. Circles added. Not to one scale.</figcaption></figure>'),
    ]
    nav = '<a href="' + PAPER + '">The paper</a>' + "".join(f'<a href="#{i}">{t.split(". ", 1)[0]} {t.split(". ", 1)[1].split(",")[0]}</a>' for i, t, _ in secs)
    body = "".join(f'<section class="supp"><h2 id="{i}">{t}</h2>{b}</section>' for i, t, b in secs)
    page = f"""<!DOCTYPE html>
<html lang="en-AU"><head><meta charset="utf-8"><title>She stays put: supplement</title>
<meta name="claude:search" content="Supplement to an illustrated paper on Gelotia, an Australian spider-eating jumping spider: a list of every correction, the complete dated record, postures, the captive notebook, a clutch day by day, temperatures, other observers’ records and a film log. Long tables on pale lichen green.">
<meta name="viewport" content="width=device-width,initial-scale=1">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Alegreya:ital,wght@0,400;0,700;0,800;1,400;1,700&family=Alegreya+Sans:ital,wght@0,400;0,700;0,800;1,400&display=swap">
<link rel="stylesheet" href="style.css"></head><body class="suppl">
<nav class="scroll" aria-label="Sections">{nav}</nav><main><section class="supp"><h1>Supplement</h1><p class="lede">To <i>She stays put: courtship, mating, development and the loss of nests in an Australian spider-eating jumping spider, </i>Gelotia<i> sp.</i> Brendan Watts, Cairns, Queensland. Manuscript v8.0, records to 1 January 2027.</p></section>{body}</main></body></html>"""
    (OUT / "supplement.html").write_text(page)
    left = sorted(set(re.findall(r"[^.;|>]{0,50}(?:[Ee]arlier draft|Figs?\.|Video S|[Ss]ection \d|nest [XY]\b|[Ff]emale [A-M]\b(?! )|drive\.google|\bQ\d+|iNat\b|km [NESW]+ of)[^<]{0,40}", page)))
    print("corrections:", count, "| record rows:", len(rec), "| film:", n, "edits", edits, "| words:", len(re.sub(r"<[^>]+>", " ", page).split()))
    print("left over:", len(left), *left[:60], sep="\n  ")


if __name__ == "__main__":
    main()
