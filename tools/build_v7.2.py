"""Build v7.2: src/v7.2/*.md -> drafts/v7.2/index.html (needs pandoc)."""
import html
import re
import shutil
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC, OUT = ROOT / "src/v7.2", ROOT / "drafts/v7.2"
V60 = "https://claude.ai/artifact/BRv7siLszwrpVvDHr3GeaE"
TITLE = "She stays put"


def md(text):
    r = subprocess.run(["pandoc", "-f", "markdown-implicit_figures", "-t", "html"], input=text,
                       capture_output=True, text=True, check=True)
    return r.stdout.strip()


def inline(text):
    return re.sub(r"^<p>|</p>$", "", md(text))


number = 0

# What stands in for each film on paper. The other two films already sit beside stills.
STILLS = {
    "harry": [("s_harry_1", "0:01"), ("s_harry_2", "0:04"), ("s_harry_3", "0:08"), ("s_harry_4", "0:12")],
    "prey": [("s_prey_1", "0:01"), ("s_prey_2", "0:04"), ("s_prey_3", "0:09"), ("s_prey_4", "0:11")],
    "molly_young": [("s_molly_young_1", "0:01"), ("s_molly_young_2", "0:03"), ("s_molly_young_3", "0:09"), ("s_molly_young_4", "0:11")],
    "takeover": [("s_takeover_1", ""), ("s_takeover_2", ""), ("s_takeover_3", ""), ("s_takeover_4", "")],
    "courtship": [("s_courtship_1", "1:08, palps up"), ("s_courtship_2", "1:15, legs in a V"), ("s_courtship_3", "2:07, the run"), ("s_courtship_4", "2:16, on her")],
}


def fig(caption, items, cols=None, cls="wide", ratio=None):
    """items: (file, label) pairs; .mp4 files become players with the poster beside them."""
    global number
    number += 1
    cells = []
    many = sum(not f.endswith(".mp4") for f, _ in items) > 1
    letters = iter("ABCDEFGHIJ")
    for f, label in items:
        key = f"<i>{next(letters)}</i> " if many and not f.endswith(".mp4") else ""
        lab = f'<span class="t">{key}{label}</span>' if key or label else ""
        if f.endswith(".mp4"):
            p = f[:-4]
            strip = "".join(f'<div><img src="fig/{k}.jpg" alt=""><span class="t">{t}</span></div>' for k, t in STILLS.get(p, []))
            strip = f'<div class="stills">{strip}</div>' if strip else ""
            cells.append(f'<div class="film"><video controls muted playsinline preload="none" poster="vid/{p}.jpg" src="vid/{f}" '
                         f'aria-label="{html.escape(label or "Video clip")}"></video>{lab}{strip}</div>')
        else:
            cells.append(f'<div><img src="fig/{f}.jpg" alt="{html.escape(label or "Figure " + str(number))}">{lab}</div>')
    n = cols or len(items)
    g = "g" + (" solo" if n == 1 else "") + (" fill" if ratio else "")
    style = f"--n:{n}" + (f";--r:{ratio}" if ratio else "")
    return (f'<figure class="{cls}"><div class="{g}" style="{style}">{"".join(cells)}</div>'
            f"<figcaption><b>Figure {number}.</b> {inline(caption)}</figcaption></figure>")


# ---------------------------------------------------------------- cast
CODES = dict(sally="A", minty="B", low="D", high="E", knob="K", orange="J", molly="M", sally2="C", harry="H")
CAST = [
    ("sally", "Sally", "Tree 1, at the fork. Two seasons in one spot, or so I believe."),
    ("minty", "Minty", "Taken indoors for one clutch, 2024. About 44 young."),
    ("low", "The low female", "Tree 1, near the ground. Three sheets in one hollow in two months."),
    ("high", "The high female", "Tree 1, head height. Vanished from an untouched nest."),
    ("knob", "The knob girl", "Tree 3. Nested under a lump of bark that fell off."),
    ("orange", "The orange girl", "Tree 3, the other side. Seven legs. Went home."),
    ("dash", "Scarface", "Tree 3. One small black dash beside one eye."),
    ("molly", "Molly", "From outside Cairns Hospital. Laid her eggs on a window."),
    ("sally2", "Sally2", "From Sally’s tree, possibly her daughter. Mated with Harry. Ate Harry."),
    ("harry", "Harry", "Captive, October 2026. Probably him in the picture. See Sally2."),
]


def cast():
    cells = "".join(f'<div><img src="fig/cast_{k}.jpg" alt="{n}"><b>{n}{" <i>" + CODES[k] + "</i>" if k in CODES else ""}</b>{t}</div>' for k, n, t in CAST)
    return (f'<div class="wide cast">{cells}</div><p class="kw">Not pictured: Steve and Ron, two more captive males; '
            "the tree 2 female; and the two females side by side on tree 4.</p>")


# ---------------------------------------------------------------- season chart, days counted from 28 October 2026
SPAN = 67


def day(month, d):
    return {10: d - 28, 11: d + 3, 12: d + 33, 1: d + 64}[month]


def season():
    B, H, D, Y = "", "h", "d", "y"
    rows = [
        ("Low female, tree 1", [(H, day(10, 30.7), day(10, 31.5)), (H, day(11, 26.8), day(11, 29.6)), (B, day(11, 29.6), day(12, 16)), (D, day(12, 23.4), day(1, 1.7))],
         [("×", day(10, 31.7)), ("×", day(12, 16.8))], "Bitten open within a day. Torn off, 15–17 December. A third sheet by 23 December, eggs not seen. Still on it on the 30th, and very probably on 1 January."),
        ("High female, tree 1", [(H, day(11, 18), day(11, 20)), (B, day(11, 20), day(12, 2.6))], [("×", day(12, 2.8))],
         "She was gone from 29 November. Ants opened it on 2 December."),
        ("Tree 2 female", [(B, day(11, 24.7), day(11, 26.7)), (D, day(11, 26.7), day(12, 4))], [("×", day(12, 4.6))],
         "Found with eggs. Eaten some time after 26 November, date not noted."),
        ("Orange girl, tree 3", [(H, day(11, 26.7), day(11, 30.7)), (B, day(11, 30.7), day(12, 12.6)), (Y, day(12, 12.6), day(12, 19.6)), (D, day(12, 19.6), day(12, 25)), (H, day(12, 29.75), day(12, 30.75)), (B, day(12, 30.75), day(1, 1.7))],
         [("♂", day(12, 23.7)), ("♂", day(12, 26.6))], "Young seen 12 December, only skins by the 19th. A male on the nest 23 December, scraps by the 25th, mounted on the 26th. Back in the same hollow by the 29th, on new eggs by the evening of the 30th."),
        ("Knob girl, tree 3", [(B, day(12, 9), day(12, 12))], [("×", day(12, 12.5))], "White silk by 10 December, eggs not seen. The knob fell 11–12 December."),
        ("Tree 4, first nest", [(H, day(12, 11), day(12, 13)), (B, day(12, 13), day(12, 25.7)), (Y, day(12, 25.7), day(12, 26.7)), (D, day(12, 26.7), day(1, 1.7))], [],
         "At least 12 dark young on 25 December. Mother still there on the 30th. On 1 January, empty skins and no mother in view."),
        ("Tree 4, second nest", [(H, day(12, 14.8), day(12, 15.8)), (B, day(12, 15.8), day(12, 27.6)), (D, day(12, 27.6), day(12, 30.5)), (Y, day(12, 30.5), day(1, 1.7))], [], "Laid 14–15 December. Guarded on the 27th, no spider seen on it on the 28th, a female close by on the 29th. On the 30th and on 1 January a female was on it, with dark young under the silk."),
        ("Molly, indoors", [(B, day(11, 24), day(12, 3.7)), (Y, day(12, 3.7), day(12, 15.3))], [], "Hatching on day 9. First spiderling free on day 21."),
        ("Sally2, indoors", [(B, day(11, 26.9), day(11, 29.7)), (D, day(11, 29.7), day(12, 22))], [("○", day(11, 11.3))], "Made a small, misshapen sac on 11 November, sat on it until the 19th, and left it. It was empty. Laid the night of 26 November. A ragged, empty-looking sheet by 22 December."),
    ]
    pc = lambda v: f"{100 * v / SPAN:.2f}%"
    out = []
    for name, bars, marks, note in rows:
        b = "".join(f'<i class="{c}" style="left:{pc(a)};width:{pc(z - a)}"></i>' for c, a, z in bars)
        m = "".join(f'<s class="{"m" if t == "♂" else ""}" style="left:{pc(x)}">{t}</s>' for t, x in marks)
        out.append(f'<div class="row"><b>{name}</b><div class="tr">{b}{m}</div><small>{note}</small></div>')
    ticks = "".join(f'<span style="left:{pc(day(m, d))}">{t}</span>' for m, d, t in
                    [(10, 28, "28 Oct"), (11, 11, "11 Nov"), (11, 25, "25 Nov"), (12, 9, "9 Dec")])
    global number
    number += 1
    return (f'<figure class="wide ch"><div class="ax2"><span></span><div class="ax">{ticks}</div></div>{"".join(out)}'
            '<div class="keyrow"><span><i style="background:repeating-linear-gradient(135deg,var(--her) 0 3px,transparent 3px 6px)"></i>laid some time in here</span>'
            '<span><i></i>eggs in the nest</span><span><i style="background:var(--ink)"></i>hatched young in the nest</span>'
            '<span><i style="background:none;border:1.5px dashed var(--her)"></i>contents unknown</span><span><b>×</b> nest lost</span><span><b>○</b> empty sac, no eggs</span>'
            '<span><b style="color:var(--him)">♂</b> male with her or on her nest</span></div>'
            f"<figcaption><b>Figure {number}.</b> One season on four trees, 28 October 2026 to 1 January 2027, with the two captives below. "
            "Vertical lines are a week apart. Every × here is a nest; whether each still held eggs is in the notes.</figcaption></figure>")


# ---------------------------------------------------------------- Boxing Day charts
def gap():
    global number
    number += 1
    return ('<figure class="wide"><svg id="gap" role="img" aria-label="Distance between the pair on Boxing Day, from about 13 body lengths at 3:40 pm '
            'to contact at 4:35 pm, with no shared frame between 3:48 and 4:21"></svg>'
            f"<figcaption><b>Figure {number}.</b> The gap between them on Boxing Day, in her body lengths. The scale is stretched near zero, "
            "so equal steps are equal multiples. Bars show the range where there is one. The first point of the climb is soft: "
            "with his length as the ruler it is well over 100.</figcaption></figure>")


def posture():
    """Postures in the 16:33:35 clip, to scale, from the author's own timings of 28 December 2026 (Table A4)."""
    seq = [("p", 0, 15, ""), ("v", 15, 17, "2"), ("p", 17, 33, ""), ("v", 33, 42, "9"), ("p", 42, 72, ""),
           ("v", 72, 81, "9"), ("p", 81, 93, ""), ("v", 93, 102, "9"), ("p", 102, 110, ""), ("v", 110, 127, "17"),
           ("r", 127, 128, ""), ("mm", 128, 175, "on her, 47")]
    pc = lambda s: f"{s / 1.755:.2f}%"
    bars = "".join(f'<i class="{c}" style="left:{pc(a)};width:{pc(z - a)};height:{26 + (z - a) * 3.4 if c == "v" else 26:.0f}px">{t}</i>' for c, a, z, t in seq)
    ticks = "".join(f'<span style="left:{pc(s)}">{s // 60}:{s % 60:02d}</span>' for s in (0, 30, 60, 90, 127, 175))
    return (f'<div class="post" role="img" aria-label="Postures to scale. Five Vs of 2, 9, 9, 9 and 17 seconds, with palps up between them. He runs at 2:07 and is on her for 47 seconds.">{bars}</div>'
            f'<div class="ax">{ticks}</div>'
            '<div class="keyrow ch"><span><i style="background:var(--him)"></i>palps up</span><span><i style="background:#f3e6cf"></i>legs in a V, numbered in seconds</span>'
            '<span><i style="background:#8d6b9c"></i>the run</span></div>')


def pumps():
    """The eleven pumps in the 16:33:35 clip, seconds after 2:10, timed frame by frame at 30 frames a second."""
    at = [1.20, 1.40, 1.64, 1.90, 2.20, 2.53, 2.93, 3.37, 3.80, 4.30, 4.80]
    bars = "".join(f'<i style="left:{t * 10:.1f}%"></i>' for t in at)
    ticks = "".join(f'<span style="left:{s * 10}%">2:{10 + s}</span>' for s in range(0, 11, 2))
    return f'<div class="pumps" role="img" aria-label="Eleven pumps between 2:11.2 and 2:14.8, closest together at the start, and none after">{bars}</div><div class="ax pax">{ticks}</div>'


# ---------------------------------------------------------------- figures
def blocks():
    b = {}
    b["FIG_MAP0"] = fig("Where the names come from. Cairns stands for all my sites, whose exact places are withheld. Coastline from Natural Earth.", [("map", "")], 1, cls="")
    b["FIG_HABITUS"] = fig("The animal. Above, a male, and all three are Scarface. Below, females: one from October with something in her jaws, a swollen one, and the orange girl. Adults are about 8 mm long. None of these pictures has a scale in it. I have no true side view of a female, so B and E do not match.",
                         [("hab_m1", "Male, from above"), ("hab_m2", "Male, from the side"), ("hab_m3", "Male, from the front"), ("hab_f1", "Female, from above"), ("hab_f2", "Female, three-quarter view"), ("hab_f3", "Female, from the front")], 3, ratio="1")
    b["CAST"] = cast()
    b["FIG_SITE"] = fig("The whole of Site 1. Left, trees 1, 2 and 3 on 26 November 2026; the thin palm in front of tree 2 is not one of the four. Right, tree 4 on 27 December.",
                        [("site", ""), ("site_t4", "")], 2, ratio="3/2")
    b["FIG_TAPE"] = fig("Three nests and a tape measure, on the evening of 23 December. The large white oval on tree 4 is not hers; I do not know who made it. The numbers are centimetres above the ground.",
                        [("tape_t3", "Tree 3, the orange girl’s nest: 133 cm"), ("tape_t4a", "Tree 4, first nest: 150 cm"), ("tape_t4b", "Tree 4, second nest: 134 cm")], 3, ratio="4/3")
    b["SEASON"] = season()
    b["FIG_XMAS"] = fig("Christmas 2024 on tree 1. Spiderlings on the bark, Sally on the sac, and the last cluster two days later.",
                        [("xmas_0", "25 December, 3:11 pm"), ("xmas_1", "3:44 pm"), ("xmas_2", "4:10 pm"), ("xmas_3", "27 December, 9:36 am")], 4, ratio="16/11")
    b["FIG_SALLY"] = fig("One spot of bark, one week, December 2025. Heavy with eggs; laid, and thinner; robbed; heavy again.",
                         [("sally_0", "1 December"), ("sally_1", "2 December"), ("sally_2", "6 December"), ("sally_3", "8 December, by torchlight")], 4, ratio="16/11")
    b["FIG_NESTS"] = fig("What a nest is. Left, the high female on her sheet, 26 November 2026. Next, the same sheet three days later without her, eggs showing as pale discs beneath the silk. Right, the second female of tree 4 on two evenings running. The violet light is an ultraviolet lamp.",
                         [("nest_sheet", "On the sheet"), ("nest_eggs", "Under it"), ("lay_before", "14 December, 7:18 pm"), ("lay_after", "15 December, 7:02 pm")], 4, ratio="1")
    b["STRIP"] = fig("Molly’s clutch from behind, through the wall she laid it on. The scratches are in the acrylic.",
                     [("m_5", "Day 5: eggs"), ("m_7", "Day 7: something inside"), ("m_9", "Day 9: hatching"), ("m_11", "Day 11: grey young, folded legs"),
                      ("m_14", "Day 14: dark and furry"), ("m_21", "Day 21: out")], 3, ratio="4/3") + \
        fig("Midnight on day 14. The young are moving their legs in the silk while Molly sits on top of them.", [("molly_young.mp4", "")], 1, cls="")
    b["LOSSES"] = ('<div class="wide stats"><div><b>16</b>wild clutches on record, three seasons</div><div><b>9</b>whose end I know, to 25 December 2026</div>'
                   '<div><b>8</b>lost, one of them open to doubt</div><div><b>1</b>known to have got its young out</div></div>') + \
        fig("Four ways it ends. The bark in the last pair was photographed before and after.",
            [("loss_gecko", "Bitten open, 31 October"), ("loss_ants", "Opened by ants, 2 December"), ("loss_torn", "Torn to scraps, 17 December"),
             ("loss_knob", "The knob, 10 December"), ("loss_knob_after", "No knob, 17 December")], 5, ratio="1")
    b["FIG_PREY"] = fig("Dinner. In the middle, the face of a young male *Jacksonoides* while he is being eaten; the female is just out of frame above. Right, a second before a strike and five seconds after it; the prey was being offered with tweezers.",
                        [("prey_hopper", "Leafhopper, January 2025"), ("prey_face", "*Jacksonoides*, 2 December 2026".replace("*", "")), ("prey_strike", "Captive, 14 December 2026")], 3, ratio="4/3") + \
        fig("A wild female with a *Jacksonoides*, 29 November 2026. She holds it with the front of its body in her jaws.", [("prey.mp4", "")], 1, cls="")
    b["FIG_WEB"] = fig("A female in somebody’s old web, Christmas Day 2026, 5:32 pm. Two crops of one photograph. I take her for a <i>Gelotia</i> at about 95%; the tree was not noted.",
                       [("web_1", "Eight legs"), ("web_2", "The web around her")], 2, cls="", ratio="1")
    b["FIG_OCT"] = fig("A female at Site 1, 11 October 2026, over something reddish. It may be a large leafhopper. I cannot tell from the pictures, so it is not in Table A3.",
                       [("oct_female", "")], 1, cls="wide oct", ratio="3/2")
    b["FIG_MALES"] = fig("Pieces of a routine. A captive male, probably Harry, with both palps up; Harry on Sally2’s back, facing her tail, while she holds a fly whose red eye is at lower left; two wild males with no female in frame.",
                         [("harry_palps", "Probably Harry, undated"), ("harry_mating", "23 October 2026"), ("wild_v", "Wild, 19 December 2024"), ("wild_palps", "Wild, 1 January 2025")], 4, ratio="1") + \
        fig("The hold. Both palps stay up for about 11 seconds. Probably Harry; the filming date was not recorded.", [("harry.mp4", "")], 1, cls="")
    b["MARKS"] = fig("How to know them. Left, the orange girl on 15 December: yellow dots mark the three legs on her right. Right, Scarface on Boxing Day: the dash is circled, and there is none on the other side.",
                     [("marks_orange", "Three legs on the right"), ("marks_dash", "A dash by the right rear eye")], 2, cls="", ratio="1")
    b["FIG_STARE"] = fig("6:41:53 pm, 23 December. Both of them, in one frame. She is ringed in blue, beside the planthopper’s wax; he is ringed in yellow, on her nest. I recognise them both. Judged from the film alone, it is 97% likely that there are two spiders here and 90% that she is the orange girl, from where she was before and after. Her missing leg cannot be counted at this size.",
                         [("stare", "The whole scene"), ("stare_her", "Her, enlarged"), ("stare_him", "Him, enlarged")], 2, cls="wide stare", ratio="4/3").replace("<div><img", '<div style="grid-column:1/-1"><img', 1)
    b["FIG_TAKEOVER"] = fig("The evening of 23 December, frame by frame.",
                            [("t1802", "6:02 pm. She is on her nest"), ("t1806", "6:06. He is at its right edge"), ("t1822", "6:22. He is on it"),
                             ("t1832", "6:32. Turning on her silk, under the threads"), ("t1844", "6:44. She is back"), ("t1846", "6:46. He is leaving")], 3, ratio="4/3") + \
        fig("The same evening in 48 seconds, cut from separate clips and not all in order.", [("takeover.mp4", "")], 1)
    b["FIG_WRECK"] = fig("Forty-seven hours apart, turned to the same bark. The circled speck of wax never moved.",
                         [("wreck_before", "23 December, about 6:24 pm"), ("wreck_after", "25 December, about 5:12 pm")], 2, ratio="1.1")
    b["FIG_RUSH"] = fig("3:47:59 pm. She is ringed in blue, he in yellow. <span class=\"web\">The clip runs once at full speed and then again five times slower.</span>",
                        [("she_charges.mp4", ""), ("rush", "")], 1)
    b["FIG_WAVE"] = fig("3:56 pm. Pale palps like bottle brushes, going round together. No male is in frame, though he had been photographed less than half a minute before she began. Nothing shows that it was for him.",
                        [("her_waving.mp4", "Ten seconds of it"), ("wave_1", "3:56:13"), ("wave_2", "3:56:21"), ("wave_3", "3:56:39")], 4, ratio="10/11")
    b["FIG_PORTRAITS"] = fig("Boxing Day, a few minutes before four. Him, him again, and her. His palps are down; the red between them is his jaws. Hers are the pale brushes.",
                             [("p_him1", "3:54:57 pm"), ("p_him2", "3:55:44"), ("p_her", "3:56:03, the orange girl")], 3, ratio="1")
    b["FIG_LEAP"] = fig("4:07:36 pm, just after I touched his leg by accident. Four frames in a row, a thirtieth of a second apart. There is no scale in the shot, so I can give no speed.",
                        [("leap_1", "Sharp"), ("leap_2", "One thirtieth later"), ("leap_3", "A smear"), ("leap_4", "Bark")], 4)
    b["GAP"] = gap()
    b["FIG_MAP"] = fig("The climb, on a map of the trunk stitched from the film itself. Yellow is him, blue is her.", [("climb", "")], 1, cls="")
    b["FIG_POSTURES"] = fig("The two postures, seen from directly behind him. The blurred shape ahead of him is her. The bars are my own timings, to the second.",
                            [("palps_up", "Palps up"), ("v", "The V")], 2, cls="bleed").replace("</div><figcaption", "</div>" + f'<div style="max-width:1180px;margin:16px auto 0;padding:0 20px">{posture()}</div>' + "<figcaption")
    b["FIG_MOUNT"] = fig("4:35:40 pm. He runs past, turns, and is on her. Each picture is a frame from the same unbroken shot.",
                         [("run", "The run"), ("turn", "The turn, 1.3 seconds later"), ("hold", "Nine seconds later"), ("hold2", "Still there")], 4) + \
        fig("The courtship and the mounting, cut to 36 seconds. <span class=\"web\">The clock shows the time in the full shot.</span>", [("courtship.mp4", "")], 1)
    b["FIG_PUMPS"] = fig("Eleven pumps in 3.6 seconds, then stillness. <span class=\"web\">The film is at quarter speed and starts with his run.</span> Three pairs of frames, at rest and in mid-pump; the blur is speed. Below, each bar is one pump, from 2:11.20 to 2:14.80 in the shot.",
                         [("pumps.mp4", "A quarter of full speed"), ("pump_1", "2:11.13, at rest"), ("pump_2", "2:11.40, a pump"), ("pump_3", "2:12.10, at rest"), ("pump_4", "2:12.20, a pump"), ("pump_5", "2:13.27, at rest"), ("pump_6", "2:13.37, a pump")], 3,
                         ratio="1.06").replace("</div><figcaption", "</div>" + pumps() + "<figcaption")
    b["FIG_ABOVE"] = fig("Above the eyes. A captive male in profile, probably Harry, with both palps up: the two dark clubs at upper left are higher than anything else on him. A frame of film, date not recorded.", [("above_side", "")], 1, cls="")
    b["FIG_LAST"] = fig("The afternoon of 27 December 2026. Three at home, one bare hollow, and one stranger.",
                        [("d27_low", "Tree 1, low, 1:22 pm"), ("d27_t4a", "Tree 4, first nest, 1:23"), ("d27_t4b", "Tree 4, second nest, 1:24"), ("d27_empty", "Tree 3, the orange girl’s hollow, 1:25"), ("d27_wanderer", "Tree 2, no nest, 1:34")], 5, ratio="1")
    b["FIG_T4"] = fig("The first nest on tree 4, Christmas Day 2026, 5:35 pm. The mother is above, and about nine of her dark young are in the torn silk below. The pale thing among them, at lower right, is probably a cast skin or a spiderling that died in its moult.",
                      [("t4_young", "")], 1, cls="")
    b["FIG_HOME"] = HOME()
    b["FIG_NY"] = NY()
    b["FIG_T42"] = T42()
    b["FIG_28"] = fig("28 December 2026. The bark in the fourth picture is probably where the young sat three days earlier. The two frames at the bottom right are the same female, two seconds apart, spreading her palps, with no other spider in the picture.",
                      [("d28_low", "Tree 1, low, 12:35 pm. The small divisions are millimetres"), ("d28_t4b", "Tree 4, second nest, 12:44. No spider seen on it"), ("d28_t4a", "Tree 4, first nest, 12:44. The mother"),
                       ("d28_bark", "The same nest, 12:45. No young"), ("d28_w1", "Tree 4, bare bark, 12:47:15"), ("d28_w2", "12:47:17")], 3, ratio="16/9")
    b["WRONG"] = wrong()
    b["NEXT"] = md(NEXT).replace("<p>{{FIG_LAST}}</p>", b["FIG_LAST"]).replace("<p>{{FIG_T4}}</p>", b["FIG_T4"]).replace("<p>{{FIG_28}}</p>", b["FIG_28"]).replace("<p>{{FIG_T42}}</p>", b["FIG_T42"]).replace("<p>{{FIG_NY}}</p>", b["FIG_NY"])
    b["TABLES"] = tables()
    b["REFS"] = refs()
    return b


def HOME():
    return fig("The orange girl’s hollow on tree 3. A, as it was left by Christmas. B, her face on 29 December, threads over her and no mat under her. C, her legs the same evening: four on the left side, at the top, and three on the right. Yellow dots mark the three. D and E, a day later, slimmer, on a thick new mat, and still three on the right; her fourth left leg lies along her abdomen. F, rounded tan shapes under the silk: the eggs. B has a millimetre ruler beside her.",
               HOME_ITEMS, 3, ratio="1.3")


def T42():
    return fig("The second nest on tree 4. Left, a female on the bark by the big white oval, which is not hers and lies against her nest. Right, a day later, dark bodies and banded legs under the silk of the nest. The long banded leg in front of the silk is the adult’s.", [("t42_out", "29 December, 6:02 pm"), ("t42_young", "30 December, 5:59 pm")], 2, ratio="1.33")


def NY():
    return fig("New Year’s Day. A, the orange girl, head down on her new mat. B and C, the first nest on tree 4, two days apart, with the same scrap of debris hanging beside it. In B the mother is on the silk. In C she is not. D, closer: pale empty skins with their legs spread, about 90% certain. No live young can be seen.",
               [("ny_home", "1 January, 4:21 pm"), ("ny_t4_before", "30 December, 5:56 pm"), ("ny_t4_after", "1 January, 4:31 pm"), ("ny_skins", "1 January, 4:26 pm")], 2, ratio="1.33")


HOME_ITEMS = [("home_wreck", "25 December, 5:12 pm"), ("home_face", "29 December, 5:59 pm"), ("home_legs", "29 December, 5:57 pm"), ("home_mat", "30 December, 5:54 pm"), ("home_legs30", "30 December, 5:55 pm"), ("home_eggs", "30 December, 5:54 pm")]


WRONG = [
    ("What I got wrong", [
        ("“She never once faced him.”", "That is how I remember Boxing Day. She did, at 3:47 pm, and then she charged him."),
        ("The male who took her leg.", "I thought he had. It was already missing in November."),
        ("Tree 2.", "Two trees were both called “tree 2” in my notes until I filmed myself walking round them and saying the names aloud."),
        ("September.", "I believed it was the peak month for males. There are two September records. Neither is a male."),
    ]),
    ("What the computer got wrong", [
        ("“She was alone in the last clip.”", "The male was in it, walking away down the trunk. The AI’s first log of Boxing Day missed him in several clips."),
        ("“No pumping seen.”", "There are eleven pumps. The AI had looked only at a stretch that begins 23 seconds after the last of them."),
        ("“Nothing came of that meeting.”", "Its first reading of the 3:47 pm clip. It went through the film too coarsely to catch a charge that lasts a sixth of a second."),
        ("“Her waving is not on film.”", "It is, four times."),
        ("“He was alone on her nest.”", "At 6:41 pm on the 23rd she was in the same shot the whole time, standing on the bark and facing him. Every log missed her until 28 December."),
        ("“No behaviour in this clip.”", "The male’s leap at 4:07 pm is in it. It is over in a few frames, and the first pass stepped over them."),
    ]),
    ("What went into earlier drafts", [
        ("The moth.", "The prey in the jaws of a tree 4 female hung in the same spot from 8 to 19 December. It was a bit of debris."),
        ("The date of the mating.", "Every draft said 25 October. The camera says 23 October, at 3:58 pm."),
        ("Harry’s narrow escape.", "Earlier drafts had him dodge her lunge on 26 October and die later that day. The male in that film was probably somebody else."),
        ("Harry’s fly.", "The shiny red thing in the face of a captive male, probably Harry, was his own jaws."),
        ("The silk above the nest.", "It was planthopper wax."),
        ("What made him jump.", "Version 6.3 said it was not known what set off the male’s leap at 4:07 pm. It was my finger, by accident."),
        ("The orphans that hatched.", "The high female’s abandoned eggs seemed to have hatched without her. The photograph was of the orange girl’s nest."),
        ("The two-distance dance.", "The males were supposed to wave legs from far off and raise palps up close, and a captive male’s stillness was taken for part of the signal. The wild male raised his palps at both distances, and rocked them."),
        ("The ever-longer V.", "“Each V is longer than the last”, said every draft up to version 6.45, on the computer’s timing. Mine makes the middle three equal."),
        ("Her waving.", "Taken for an answer to him. It runs at about the rate at which females swing their palps when nobody is there."),
        ("The sheet with nobody home.", "Version 7.0 counted the second nest on tree 4 as empty on 28 December. No spider could be seen on it, which is not the same thing. A female, very likely its owner, was a few centimetres off the next evening, and one was on it the evening after, with young."),
        ("The missing orange girl.", "Version 7.0 ended with her gone. She was back in her old hollow the day after it was finished."),
        ("The name of the prey.", "Up to version 7.0 the jumping spiders they eat were flatly called <i>Jacksonoides queenslandicus</i>. Photographs are enough for the genus. The species is only probable."),
        ("The egg nobody had seen.", "Version 7.1 said that nobody had seen one of the orange girl’s new eggs. I had, on the evening of 30 December. The sentence was written from the film alone."),
        ("The spiderling on the moss.", "Up to version 7.1 the very small spider below the nest on 23 December was probably a young <i>Gelotia</i>. Looked at again, it is too soft to name."),
        ("The sum I gave up on.", "I had worked out that the young in the first nest on tree 4 should walk free between 1 and 3 January. When they could not be seen from the 28th to the 30th, version 7.1 said the sum looked wrong. It was too soon to say that."),
        ("January 2025.", "Two clutches, and a male beside Sally on the silk. The dated photographs show one clutch, and never the two of them together."),
        ("The male of Christmas Eve 2024.", "He was a <i>Jacksonoides</i>."),
    ]),
]


def wrong():
    return "".join(f'<h3>{h}</h3><dl class="err">' + "".join(f"<div><dt>{a}</dt><dd>{c}</dd></div>" for a, c in rows) + "</dl>" for h, rows in WRONG)


NEXT = """
{{FIG_LAST}}

**The orange girl** was not there on the 27th, and nothing I filmed on the 28th shows her. By the evening of the 29th she was home, and by the 30th she had laid ([above](#home)). On 1 January she was still on them. At 11:12 on the night of the mating I had written down a bet: she lays where they mated, and has done it by morning. I conceded it on the 27th. She was three or four days late, and she did it in her old hollow.

Here is what should happen next, written down on 1 January 2027, before anyone can know. If they keep Molly’s pace, they begin to hatch on about 7–8 January and the first spiderling walks free on about 19–20 January. At Minty’s pace, 36 days, it is 3–4 February. That is only if nothing finds them first, and at the loss rate in this paper they have about one chance in three of reaching day 21.

**Scarface** has not been seen since he walked off after the mating. That does not mean he has left. He is bark-coloured, the trunk is large, and these spiders have fooled me on the trunk before.

**On tree 2, a metre away from her hollow,** a small, plain, pinkish female was walking about in the open on the 27th with no nest in sight. I thought I had found the orange girl. The film says no: this one has eight legs, and a leg does not grow back overnight. So this is somebody else, and perhaps the very start of the story: small abdomen, no silk, no address yet. She may be the very young female I saw on the same tree on 17 December.

**The second nest on tree 4**, laid on 14–15 December, was guarded on the 27th. On the 28th the sheet was whole and I could see no spider on it. Three minutes later, on the same tree by the phone’s GPS, a female was standing on open bark, spreading and closing her palps. Version 7.0 said that nothing proved she was the owner. Nothing does yet, but on the 29th a female with all eight legs was turning on the spot on bare bark, beside the big white oval that lies against the nest. On the 30th there was a female back on the sheet. Under the silk by then were dark bodies and banded legs, about 85% certain to be her young. On 1 January she was there again, and so, less clearly (75%), were they. By Molly’s clock the first should walk free on about 4–5 January.

{{FIG_T42}}

**The first nest on tree 4** had its mother at every visit up to the 30th, beside the same scrap of hanging debris. It was laid, by my best estimate, between 11 and 13 December, and some of its young were on bare bark on the 26th, 13 to 15 days later. By Molly’s clock that is about a week early. Either the clutch was laid sooner than I think, or the tear in the sheet, some time after the evening of the 23rd, let them out before they were ready. The tear need not have been an attack: *Brettus* mothers take the old cover off themselves after the hatch (Hill et al. 2022). On the 28th, 29th and 30th the camera was close enough, and no young can be made out. Where the dark young had been on Christmas Day there was bark and a few threads. Some may be under her or behind the silk. I had worked out that they should walk free between 1 and 3 January, and I began to think the sum was wrong.

{{FIG_T4}}

Then, on the afternoon of 1 January, there was no mother in view. Where she had been sitting two days before, there were several pale, empty skins, legs spread, lying in the silk. So the brood did get as far as a moult. No live young could be seen. That is how the orange girl’s first nest looked on 19 December. It is what a nest should look like when everybody has grown up and gone, and it is on time. It is also what would be left if something had taken them after the moult. Nobody saw them go, so this one is not counted as a success.

{{FIG_NY}}

Three minutes after the first of those clips and a minute and a half before the second, a female was walking over mossy bark with no nest in sight. She has both of her fourth legs, so she is not the orange girl. She may be the mother from this nest, off duty at last. I would put that at about 70%.

**The low hollow on tree 1** still had its third white sheet, and she was on it every time, very probably on 1 January too. She has very probably laid under it. If she has, that is three clutches in one hollow in under two months, and the first two are gone.

{{FIG_28}}

So the count, on the evening of 30 December, was four females on four nests, every one of them where I had learned to look. On New Year’s Day it was three on three, and a fourth nest with nothing in it but skins. Scarface was still missing.
"""

# ---------------------------------------------------------------- tables
A1 = """Name|Who|Letter in v6.0
Sally|Wild female, tree 1 at the fork, November 2024 to April 2026|A
Minty|Female, 3.8 km east of Site 1, kept November to December 2024, released near Site 1 with her young|B
Sally2|Female, collected from Sally’s tree 18 October 2026, captive|C
Low female|Wild female, tree 1, low, from 30 October 2026|D (her second nest was “nest X”)
High female|Wild female, tree 1, about head height, 18 to 26 November 2026|E
Tree 2 female|Wild female, tree 2, 24 to 25 November 2026|G
Orange girl|Wild female, tree 3, from 25 November 2026, seven legs|J (“nest Y”)
Knob girl|Wild female, tree 3, opposite face, from 8 December 2026|K
Tree 4 females|Two wild females on neighbouring nests, from 8 December 2026|Nest 1 and nest 2
Molly|Female, collected in central Cairns 4 November 2026, captive|M
Redlynch female|Wild female on fresh eggs, 22 November 2026|R
Harry|Male, captive, killed late October 2026|H
Steve|Male, captive, from late October 2026|S
Ron|Male, from near the low nest on tree 1, captive by 20 November 2026|Ron
Scarface|Wild male with a black dash by one eye, tree 3, 23 and 26 December 2026|No letter"""

A2 = """Female|Laid|What happened|Evidence
Sally|About 15–17 Nov 2024|Emerged 25 Dec 2024, about 40 young|Laying from memory; emergence photographed
Sally|1–6 Jan 2025|Unknown; she had left by 17 Jan|Photographs, notes
Second female, about 55 m away by the phone’s GPS (I remember the spot as tree 2)|9–25 Jan 2025|Unknown|Photographs
Sally|1–2 Dec 2025|Lost 3–6 Dec|Photographs, notes
Sally|About 9–10 Dec 2025|Lost|Notes and memory only
Sally|By 25 Dec 2025|Lost|Notes; female and sheet photographed
Sally|After that, before 13 Jan 2026|Unknown|Inferred from my count
Low female|30–31 Oct 2026|Bitten open by 31 Oct, gone in days|Photographs; gecko inferred
Low female|26–29 Nov 2026|Torn off 15–17 Dec; the doubtful loss|Photographs
High female|About 18–20 Nov 2026|Deserted by 29 Nov, opened by ants 2 Dec|Photographs; laying from notes
Tree 2 female|Before 24 Nov 2026|Eaten, date not noted|Photographs; loss from memory
Redlynch female|By 22 Nov 2026|Unknown|Photograph
Orange girl|26–30 Nov 2026|Young on 12 Dec, skins on 19 Dec; nest in scraps by 25 Dec, bare on 27 Dec|Photographs, film
Orange girl, same hollow|29–30 Dec 2026|On eggs 30 Dec, still on them 1 Jan; laid after the counts close on 25 Dec|Film, and seen by me
Knob girl|By 10 Dec 2026|Lost with the knob, 11–12 Dec|Photographs; eggs not seen
Tree 4, first nest|About 11–13 Dec 2026|At least 12 young on 25 Dec; mother present 30 Dec; empty skins and no mother in view 1 Jan|Photographs, film; laying inferred
Tree 4, second nest|14–15 Dec 2026|Guarded 27 Dec; no spider seen on it 28 Dec; female on it 30 Dec and 1 Jan, dark young under the silk|Photographs, film
Minty (indoors)|19 Nov 2024|Emerged 25 Dec 2024, day 36, about 44 young|Notes, photographs
Molly (indoors)|24 Nov 2026|Hatching day 9; first free spiderling day 21|Photographs, film, notes
Sally2 (indoors)|11 Nov 2026|An empty sac, not a clutch; left on 19 Nov, torn open by Ron on 29 Nov|Photographs, film, notes; first days from notes
Sally2 (indoors)|26 Nov 2026, at night|Unknown; sheet ragged on day 26|Photographs, film, notes"""

A3 = """Prey|Eaten by|When|Evidence
*Jacksonoides*, probably *J. queenslandicus*|Wild female, tree 2 or 3|29 Nov 2026|Photographs, film
*Jacksonoides*, probably *J. queenslandicus*, subadult male|Wild female, tree 2 or 3|2 Dec 2026|Film
Large leafhopper|Wild female, about 55 m from Site 1 by GPS (see A2)|7 Jan 2025|Photographs
Large fly with banded wings|Wild female, tree 1|25 Jan 2026|Photographs
Small dark prey, not identified|Sally|20 Dec 2025|Film
Large leafhopper or cicada|Sally|About 30 Nov 2025|Memory
Large prey, not identified|Sally|About 8–9 Dec 2025|Memory
Spiders|Sally|No date|Notes
Orb-weavers; freshly hatched cicadas|Not recorded|By Sep 2025|Notes
Leafhoppers and sharpshooters|Not recorded|No date|Notes
Pale insect, probably a cricket nymph|Minty|18 Nov 2024|Photographs
Large fly|Sally2, while mating|23 Oct 2026 (notebook: 27 Oct)|Photographs, notebook
Harry|Sally2|About 24 Oct 2026 by memory; notebook, 28 Oct|Notebook, my account
Small spider|Sally2|Late Oct 2026|Notebook
Housefly, about 2 h|Sally2|By 9 Nov 2026|Notebook
Fruit fly, about 1½ h|Sally2|9 Nov 2026|Notebook
Fly, 95 min|Sally2|20 Nov 2026|Notebook
Small pale-legged spider|Probably Sally2|14 Dec 2026|Capture filmed
Leafhopper|Molly|10 Nov 2026|Notebook
Housefly, offered|Molly|11 Nov 2026|Notebook
“Small spood” or small insect|Ron|20 Nov 2026|Notebook
Small cricket, refused|Steve|31 Oct 2026|Notebook
Small fly, ignored, then probably eaten overnight|Sally2|9 Nov 2026|Notebook"""


A4 = """Moment|What is timed|By me|By the AI
Tree 3, 26 December, 4:33 pm|The last run begins; he is on her; they are apart|2:07; 2:08; 2:55, so 47 s|2:07.1; 2:08.5; 2:55.5, so 47 s
The same clip|Pumps while he is on her|Eleven|None on the first pass; eleven when looked at again, knowing my count
The same clip|Length of each V|2, 9, 9, 9 and 17 s (0:15–0:17, 0:33–0:42, 1:12–1:21, 1:33–1:42, 1:50–2:07)|First pass 3, 9, 11, 12 and 18 s; second and third 3, 9, 10, 10 and 17 s
Tree 3, 26 December, 3:47 pm|Who moves first, when, and how long until the other goes|To come|Held back
Tree 3, 23 December, 6:41 pm|How many spiders, how long in view, whether either walks, how far apart|To come|Held back
Tree 3, 26 December, 3:56 pm|Her palps: strokes in the clip, together or in turn|To come|Held back
Tree 4, 28 December, 12:47 pm|The other female’s palps: the same, for 20 seconds|To come|Held back
Tree 3, 23 December, 6:32 pm|His turn on her silk: start, end, how far round|To come|Held back
Tree 3, 26 December, 4:07 pm|His leap: when he leaves the bark, frames until he is gone|To come|Held back
Captive male, undated|Both palps up; first one down|To come|Held back
Captive female, 14 December, 5:55 pm|Her strike: when, frames to contact, whether her back feet leave the wall|To come|Held back"""


def table(title, raw):
    rows = [r.split("|") for r in raw.strip().splitlines()]
    it = lambda c: re.sub(r"\*(.+?)\*", r"<i>\1</i>", c)
    head = "".join(f"<th>{c}</th>" for c in rows[0])
    body = "".join("<tr>" + "".join(f'<td data-l="{h}">{it(c)}</td>' for h, c in zip(rows[0], r)) + "</tr>" for r in rows[1:])
    return f'<details><summary>{title}</summary><table class="stack"><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table></details>'


def tables():
    return (table("Table A1. Who is who, and their letters in the full record", A1) + table("Table A2. Every clutch", A2) +
            table("Table A3. Every meal", A3) +
            table("Table A4. Ten moments to be timed by hand", A4) +
            f'<p>The complete dated record, the list of display postures, the film log, the temperature data and the maps of other observers’ sightings are in <a href="{V60}">draft v6.0</a> and its repository. This version does not repeat them.</p>')


def refs():
    out = []
    for r in (SRC / "references.txt").read_text().splitlines():
        r = html.escape(r)
        for g in ["Brettus cingulatus", "Portia fimbriata", "Portia africana", "P. albimana", "P. fimbriata", "P. labiata", "P. shultzi", "Jacksonoides queenslandica", "Neobrettus tibialis", "Neobrettus", "Euryattus", "Cocalus gibbosus", "Cyrba",
                  "Cosmophasis umbratica", "Paraphidippus aurantia", "Clubiona cambridgei", "Pardosa lugubris", "Orsima ichneumon", "Stegodyphus lineatus", "Brettus adonis", "B. cingulatus", "Cyrba algerina", "Phaeacius", "Gelotia", "Parahelpis"]:
            r = r.replace(g, f"<i>{g}</i>", 1)
        r = re.sub(r"doi:(10\.\S+?)(?=\.?$|\s)", r'<a href="https://doi.org/\1">doi:\1</a>', r)
        out.append(f"<p>{r}</p>")
    return f'<div class="refs">{"".join(out)}</div>'


HERO = """
<header id="top">
<div class="hero" id="hero"><img src="fig/hero.jpg" alt="Lichen-covered bark, with two camouflaged jumping spiders in it" fetchpriority="high">
<span class="ring" data-x=".18" data-y=".275"><b>him</b></span><span class="ring" data-x=".717" data-y=".79"><b>her</b></span></div>
<div class="title"><div>
<div><h1>She stays put</h1>
<p class="sub">Courtship, mating, development and the loss of nests in an Australian spider-eating jumping spider, <i>Gelotia</i> sp. (Araneae: Salticidae: Spartaeinae)</p>
<p class="by">Brendan Watts, Cairns, Queensland<br>Working draft v7.2, 2 January 2027. <a href="%s" style="color:#ffb27a">Draft v6.0</a> holds the full record.</p></div>
<div><p class="tease">There are two jumping spiders in this picture. They are looking at each other.</p>
<button id="show" type="button">Show me</button>
<div class="close"><figure><img src="fig/hero_him.jpg" alt="The male, close up">Him, enlarged</figure><figure><img src="fig/hero_her.jpg" alt="The female, close up">Her, enlarged</figure></div>
<p class="after">A frame of film from tree 3, Boxing Day 2026, 3:47:44 pm. Fifteen seconds later she charged him. Forty-eight minutes later he was on her back.</p></div>
</div></div></header>
""" % V60

NAV = [("short", "Abstract"), ("open", "3:47 pm"), ("trees", "The cast"), ("sally", "Sally"), ("molly", "Molly"), ("losing", "Losing a nest"), ("males", "The males"),
       ("fourdays", "Four days in December"), ("meaning", "What I make of it"), ("wrong", "What fooled me"), ("methods", "Methods"), ("tables", "Tables")]


def main():
    text = blocks_in_order()
    nav = "".join(f'<a href="#{i}">{t}</a>' for i, t in NAV)
    page = f"""<!DOCTYPE html>
<html lang="en-AU"><head><meta charset="utf-8"><title>{TITLE}</title>
<meta name="claude:search" content="An illustrated natural history paper on Gelotia, an Australian spider-eating jumping spider: a filmed wild courtship on Boxing Day, eggs growing up through a window, nests on four trees, and clutches lost and laid again. Working draft v7.2, told as chapters with photographs, short clips, a season chart and data tables. Bark brown and lichen green, with one dark section.">
<meta name="viewport" content="width=device-width,initial-scale=1">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Alegreya:ital,wght@0,400;0,700;0,800;1,400;1,700&family=Alegreya+Sans:ital,wght@0,400;0,700;0,800;1,400&display=swap">
<link rel="stylesheet" href="style.css"></head><body>
{HERO}<nav class="scroll" aria-label="Sections">{nav}</nav><main>{text}</main>
<footer>Working draft v7.2. The facts are those of draft v6.0 as it stood early on 27 December 2026, with the visits up to 1 January 2027, later corrections, and a review of version 6.45 taken into account.</footer>
<script src="page.js"></script></body></html>"""
    order = {n: str(i) for i, n in enumerate(re.findall(r"<figcaption><b>Figure (\d+)\.", page), 1)}  # number in reading order
    page = re.sub(r"Figure (\d+)", lambda m: "Figure " + order[m[1]], page)
    (OUT / "index.html").write_text(page)
    shutil.copy(SRC / "style.css", OUT / "style.css")
    shutil.copy(SRC / "page.js", OUT / "page.js")
    left = re.findall(r"\{\{\w+\}\}", page)
    missing = [f for f in re.findall(r'(?:src|poster)="((?:fig|vid)/[^"]+)"', page) if not (OUT / f).exists()]
    used = set(re.findall(r'"((?:fig|vid)/[^"]+)"', page))
    unused = [str(p.relative_to(OUT)) for d in ("fig", "vid") for p in (OUT / d).iterdir() if str(p.relative_to(OUT)) not in used]
    print("placeholders left:", left, "| missing files:", missing, "| unused:", unused)
    print("words:", len(re.sub(r"<[^>]+>", " ", text).split()), "| figures:", number)


def blocks_in_order():
    """Figures are numbered as they appear, so the blocks are made in reading order."""
    made = blocks()
    parts = []
    for f in sorted(SRC.glob("0*.md")):
        h = md(f.read_text())
        h = re.sub(r"<p>\{\{(\w+)\}\}</p>", lambda m: made[m[1]], h)
        cls = ' class="night"' if f.name.startswith("06") else ""
        parts.append(f"<section{cls}>{h}</section>")
    return "\n".join(parts)


if __name__ == "__main__":
    main()
