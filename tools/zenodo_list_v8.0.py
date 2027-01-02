"""The clips worth archiving, with descriptions, checked against the master log."""
import csv
import sys
LOG = {r["file"]: r for r in csv.DictReader(open("/mnt/project-files/gelotia_video_master_20261231/video_master_log.csv", encoding="utf-8-sig"))}
C = [
 ("A", "S7, S8", "20261226_163333.mp4", "Courtship and mounting, one unbroken shot. Scarface, directly behind the orange girl, alternates raised palps with a wide V of the first legs, five times each. He runs past her, turns and mounts; eleven pumps follow, then stillness, then the pair break apart."),
 ("A", "S5", "20261226_154739.mp4", "The charge. The pair face each other on the trunk of tree 3; she rushes at him and stops short, and he bolts."),
 ("A", "S6", "20261226_155611.mp4", "The orange girl on bare bark, circling both pale palps together and sweeping her front legs. No male in frame."),
 ("A", "", "20261226_162852.mp4", "The approach. Scarface some way below the orange girl, both palps raised. She faces away."),
 ("A", "", "20261226_162947.mp4", "The approach, continued: palps raised in nearly every view of him. Her legs can be counted, four on the left and three on the right."),
 ("A", "", "20261226_163904.mp4", "After the mounting. He walks away down the trunk, head down; she stands on the bark above."),
 ("A", "S4", "20261223_180525.mp4", "The evening of 23 December. The orange girl is on her nest; a male works along its edge, comes close, turns and runs."),
 ("A", "S4", "20261223_182233.mp4", "Scarface on the orange girl's nest: steps off twice and climbs back twice."),
 ("A", "S4", "20261223_183232.mp4", "Scarface turns through a full circle on her silk, under the strung threads. The camera swings to her on the bark and back to him."),
 ("A", "", "20261223_184149.mp4", "The stand-off. Both in one frame: Scarface on the nest, the orange girl on the bark beside the planthopper wax, neither walking."),
 ("A", "S4", "20261223_184422.mp4", "The orange girl climbs back onto her nest; he walks off along the trunk."),
 ("A", "S1", "MacroCut_1000296227_20261208-0012 (1).mp4", "Molly's young on day 14, filmed through the clear wall of the enclosure: dark, hairy, moving their legs in the silk while she sits on them. An export; the camera original would be better if you have it."),
 ("A", "", "20261210_223320.mp4", "Molly's young on day 16, backlit under the silk."),
 ("A", "", "20261229_175749.mp4", "The orange girl back in her old hollow on tree 3, seven legs, thin new cover over her, bare bark under her."),
 ("A", "", "20261230_175429.mp4", "The same hollow a day later: a thick new mat, rounded shapes under the silk, the orange girl slimmer."),
 ("A", "", "20270101_162146.mp4", "New Year's Day: the orange girl still on the mat, right fourth leg missing."),
 ("A", "S2", "20261129_132156.mp4", "A wild female holding a Jacksonoides (probably J. queenslandicus) in her jaws."),
 ("A", "S3", "MacroCut_1000272875_20261101-2031.mp4", "A captive male, probably Harry, holds both palps up above the front of his head. An export; filming date not recorded."),
 ("B", "", "20261223_103638.mp4", "A male on the lip of a hollow near the orange girl's empty nest, in the picture from beginning to end but very hard to see."),
 ("B", "", "20261223_180302.mp4", "The start of the evening of 23 December: she is on her nest, turning to face a male who approaches from above."),
 ("B", "", "20261226_160732.mp4", "Scarface (almost certainly) leaps out of the picture just after the observer touched his leg by accident."),
 ("B", "", "20261202_152614.mp4", "A wild female feeding on a young male Jacksonoides (probably J. queenslandicus)."),
 ("B", "", "20261214_175533.mp4", "A captive female, probably Sally2, takes a small spider in one short leap. Tweezers in shot, nudging the prey."),
 ("B", "", "20261225_174032.mp4", "First nest on tree 4, Christmas Day: the mother and her dark young in torn silk."),
 ("B", "", "20261230_175842.mp4", "Second nest on tree 4: a female on the sheet, dark bodies and banded legs under the silk."),
 ("B", "", "20270101_162634.mp4", "First nest on tree 4, New Year's Day: pale empty skins in the silk, no mother in view."),
 ("B", "", "20261228_124710.mp4", "A female, not the orange girl, spreads and closes her palps on bare bark with no other spider in the picture. The comparison for Film S6."),
 ("B", "", "20261117_173816.mp4", "A wild female walking toward the camera, palps swinging: ordinary palp movement, for comparison."),
 ("B", "", "20261114_180517.mp4", "A wild male, palps raised before the face, one first leg lifted upright. No female in frame."),
 ("B", "", "IMG_0914.MOV.mp4", "Captive: Sally2 lunges at a male, probably not Harry, who escapes."),
]
assert not [c for c in C if c[2].startswith("20261222_1259")]
w = csv.writer(open(sys.argv[1], "w", newline="", encoding="utf-8-sig"))
w.writerow(["priority (A first)", "film number in v8.0", "file", "date", "time", "description for the archive", "on Drive", "on laptop"])
for p, n, f, d in C:
    r = LOG[f]
    stamp = f[:15] if f[:2] == "20" else ""
    date = f"{stamp[6:8]}/{stamp[4:6]}/{stamp[:4]}" if stamp else {"Mac": "", "IMG": "26/10/2026"}[f[:3]]
    if "0296227" in f: date = "08/12/2026"
    time = f"{stamp[9:11]}:{stamp[11:13]}:{stamp[13:15]}" if stamp else ("00:12" if "0296227" in f else "08:31" if f.startswith("IMG") else "")
    w.writerow([p, n, f, date, time, d, "yes" if r["link"] else "no", "yes" if r["on_laptop"] else "not listed"])
    print(p, n or "-", f, "drive" if r["link"] else "LAPTOP ONLY", r["on_laptop"][:60])
