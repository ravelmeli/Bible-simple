"""Vidéo longue EN « Was Jesus at Hanukkah? » — style 02, 16:9.

Construit avec le moteur du kit (kit-style-02/moteur/style02.py), option retention, thème beige.
Lancer : python3 build.py ; node ../../kit-style-02/outils/audit_chevauchements.js . ; npx hyperframes check
"""
import difflib
import json
import os
import re
import sys

from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "kit-style-02", "moteur"))
import style02 as s  # noqa: E402

THEME = {"brand": "Faith Engineering", "title": "Faith Engineering - Hanukkah - style 02", "lang": "en",
         "bg": "#EFE4CC", "ink": "#2B2118", "grey": "#7A6C58", "grey2": "#B3A58D", "line": "#CDBFA3", "tile": "#DDD0B6", "land": "#E2D6BB"}
DUR_ = json.load(open(os.path.join(HERE, "dur.json")))["dur"]
s.setup(here=HERE, duration=DUR_, cols=5, rows=4, fmt="16:9", theme=THEME, bpm=96, zoom=1.15, xmap=(190, 0.8539), ymap=(208, 0.85))
from style02 import *  # noqa: E402,F401,F403
import style02  # noqa: E402

MANQUES = []
SUPP = []


def _norm(t):
    return re.sub(r"[^\wÀ-ÿ]", "", t.lower().replace("’", "").replace("'", ""))


_lines = [l for l in open(os.path.join(HERE, "script.md")).read().split("\n") if l.strip()]
_idx = [i for i, x in enumerate(style02.words) if _norm(x["text"])]
_tw = [_norm(style02.words[i]["text"]) for i in _idx]
_sw, _ls = [], []
for _L, _l in enumerate(_lines):
    for _t in _l.split():
        if _norm(_t):
            _sw.append(_norm(_t))
            _ls.append(_L + 1)
_map = {}
for _tag, _i1, _i2, _j1, _j2 in difflib.SequenceMatcher(None, _sw, _tw, autojunk=False).get_opcodes():
    if _tag == "equal":
        for _k in range(_i2 - _i1):
            _map[_i1 + _k] = _j1 + _k
LS = {}
for _si, _L in enumerate(_ls):
    if _L not in LS and _si in _map:
        LS[_L] = style02.words[_idx[_map[_si]]]["start"]
for _L in range(1, len(_lines) + 2):
    if _L not in LS:
        LS[_L] = LS.get(_L - 1, 0.0) + 2.0
LS[len(_lines) + 1] = DUR_


PRE = ("",)


def A(word, after=0.0, n=0):
    keys = {style02.norm(pre + word) for pre in PRE}
    hits = sorted(w["start"] for w in style02.words if style02.norm(w["text"]) in keys and w["start"] >= after - 0.01)
    if len(hits) > n:
        return hits[n]
    MANQUES.append((word, after, n))
    return max(after, 1.0) + 0.5


def AL(word, line, n=0):
    return A(word, LS[line] - 0.05, n)


def FW(name, w, maxh=385):
    """Largeur d'un autocollant limitée pour que sa hauteur (px de conception) ne dépasse pas maxh."""
    iw, ih = Image.open(os.path.join(HERE, "assets/stickers", name + ".png")).size
    return round(min(w, maxh * iw / ih))


def S_(station, name, x, y, w, t, **kw):
    i, h = sticker(station, name, x, y, FW(name, w), t, **kw)
    return i


def kq(station, x, y, ref_txt, text, line, first, width=1000, size=34, last=None, fade_at=None, n=0):
    t0 = AL(first, line, n) - 0.05
    t1 = (LS[line + 1] - 0.25) if last is None else last
    SUPP.append((t0 - 0.1, t1 + 0.2))
    i = kinetic_quote(station, x, y, ref_txt, text, t0, t1, width=width, size=size)
    fade(i, (LS[line + 1] - 0.4) if fade_at is None else fade_at)
    return i


def E(word, line, dt, early=0.5):
    """Instant d'apparition : le mot moins dt, mais au plus tard LS[ligne] + early (pas de scène vide)."""
    return min(AL(word, line) - dt, LS[line] + early)


def gone(ids, t):
    for _i in ids:
        fade(_i, t)


def card(station, x, y, small, body, t, w=800, size=38, accent=False):
    c = put(station, x, y, f"<small>{small}</small>{body}", "card", f"width:{w}px;font-size:{size}px" + (f";border-color:{ACC}" if accent else ""))
    blur_in(c, t, 14)
    return c


def grab(station, fn):
    n0 = len(style02.NODES.get(station, []))
    fn()
    return list(style02.NODES[station][n0:])


S1, S2, S3, S4, S5 = (0, 0), (1, 0), (2, 0), (3, 0), (4, 0)
S6, S7, S8, S9, S10 = (4, 1), (3, 1), (2, 1), (1, 1), (0, 1)
S11, S12, S13 = (0, 2), (1, 2), (2, 2)
STN = [S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12, S13]
BIB = " · World English Bible"

html.append('<style>'
            f'.word{{font-weight:900;letter-spacing:-3px;line-height:1.05;color:{INK};border-bottom:16px solid {ACC};display:inline-block}}'
            '@font-face{font-family:"Frank Ruhl Libre";src:url("assets/fonts/FrankRuhlLibre.ttf") format("truetype");font-weight:300 900}'
            '.heb{font-family:"Frank Ruhl Libre",serif;direction:rtl;display:inline-block}'
            '.node.card{background:#fff;border:3px solid ' + INK + ';padding:22px 28px 26px;box-sizing:border-box;font-weight:700;line-height:1.3;'
            'box-shadow:8px 8px 0 rgba(43,33,24,.15)}'
            '.card small{display:block;font-size:24px;font-weight:600;letter-spacing:4px;text-transform:uppercase;color:' + THEME["grey"] + ';margin-bottom:8px}'
            '</style>')

# (première ligne, dernière ligne, titre, intertitre, (mot, ligne) du soulignement, autocollant, largeur)
ST = [
    (1, 7, "A festival [Jesus] attended", "Hanukkah", ("Jesus", 1), "jesus-portrait", 230),
    (8, 9, "John [10:22-23]", "The only verse", ("John", 8), "livres", 200),
    (10, 16, "The word [Dedication]", "Greek · Hebrew", ("key", 10), "rouleau", 220),
    (17, 21, "Two centuries [before] Jesus", "Alexander's empire", ("centuries", 17), "porte-ville", 220),
    (22, 25, "[Antiochus] IV", "Seleucid king", ("Antiochus", 22), "soldat", 150),
    (26, 33, "The Temple [desecrated]", "Around 167 BCE", ("tips", 26), "pretre", 190),
    (34, 38, "The [revolt] of the Maccabees", "Mattathias · Judas", ("resistance", 34), "veilleur", 190),
    (39, 45, "The 25th of [Kislev]", "164 BCE", ("Kislev", 39), "levite", 190),
    (46, 51, "Not in [your] Bible", "Deuterocanonical books", ("your", 46), "scribe", 190),
    (52, 60, "The [candles]", "History and tradition", ("candles", 52), "sym-balance", 240),
    (61, 70, "John 10: the [scene]", "In Solomon's Porch", ("scene", 61), "jesus-pied", 190),
    (71, 80, "A possible [reading]", "Hypotheses", ("hypothesis", 75), "docteur-portrait", 190),
    (81, 90, "What [Hanukkah] tells us", "Zechariah 4:6", ("Hanukkah", 83), "ancien", 190),
]

IT = {
    1: [("t", "An eight-day festival", "eight"), ("a", "Almost no Christian knows", "almost")],
    2: [("t", "Friday evening: a first flame", "Friday"), ("t", "Then a second, a third…", "third"), ("a", "Up to eight", ("eight", 0))],
    3: [("s", "Hanukkah", "Hanukkah"), ("a", "Not in your Bible?", "find")],
    4: [("a", "One verse in John's Gospel", "verse"), ("t", "Almost in passing", "passing")],
    5: [("t", "Where does it come from?", "come"), ("t", "Why candles?", "candles"), ("t", "Why eight days?", "days"), ("a", "What does Jesus do in the Temple?", "Temple")],
    6: [("t", "What the text says", "text"), ("t", "What history says", "history"), ("a", "What tradition says", "tradition")],
    7: [("a", "Let's start with the verse", "verse")],
    8: [("q", "John 10:22-23" + BIB, "“It was the Feast of the Dedication at Jerusalem. It was winter, and Jesus was walking in the temple, in Solomon’s porch.”", "Feast")],
    9: [("a", "One sentence", "sentence"), ("t", "No candles, no miracle of the oil", "oil"), ("t", "Jesus walks in the Temple", "walking")],
    10: [("a", "“Dedication”: the key", "key"), ("c", "Greek · John 10:22", "εγκαίνια = “inauguration”", "enkainia")],
    11: [("c", "Hebrew", "<span class='heb' style='font-size:96px'>חֲנֻכָּה</span> Hanukkah", "Hanukkah"), ("t", "Root: to inaugurate, to dedicate", "root")],
    12: [("c", "Numbers 7", "The dedication of the altar", "altar"), ("t", "“the day it was anointed”", "anointed")],
    13: [("c", "1 Kings 8:63" + BIB, "“…dedicated Yahweh’s house.”", "dedicated")],
    14: [("c", "Psalm 30" + BIB, "“A song for the dedication of the Temple.”", "song")],
    15: [("a", "Dedication: giving a holy place to God", "handed")],
    16: [("t", "Which dedication, in Jesus' time?", "dedication"), ("a", "Why do it again?", "again")],
    17: [("a", "Two centuries before Jesus", "centuries")],
    18: [("t", "Alexander the Great: an immense empire", "empire"), ("a", "323 BCE: he dies young", "323")],
    19: [("t", "Ptolemies · Egypt", "Ptolemies"), ("t", "Seleucids · Syria and Mesopotamia", "Seleucids")],
    20: [("t", "Judea, in the middle", "Judea"), ("a", "Around 200: under the Seleucids", "200")],
    21: [("t", "The Jews live by their laws", "laws"), ("a", "The high priest runs the Temple", "runs")],
    22: [("s", "Antiochus IV", "Antiochus"), ("t", "Reigns 175 to 164 BCE", "175"), ("a", "“Epiphanes”: the god made manifest", "manifest")],
    23: [("a", "“Epimanes”: the madman", "madman"), ("t", "A pun reported by ancient historians", "pun")],
    24: [("t", "Greek culture for the whole kingdom", "Greek"), ("a", "The gymnasium, the language, the habits", "gymnasium")],
    25: [("t", "The high priest removed", "removed"), ("a", "The office sold to the highest bidder", "sold")],
    26: [("s", "Around 167: everything tips", "tips")],
    27: [("t", "Circumcision banned", "circumcision"), ("t", "Sabbath banned", "Sabbath"), ("a", "Books of the Law banned", "books")],
    28: [("a", "A pagan altar in the Temple", "altar"), ("t", "1 Maccabees: “the abomination of desolation”", "abomination")],
    29: [("s", "The Temple is desecrated", "desecrated")],
    30: [("q", "Daniel 11:31" + BIB, "“Forces will stand on his part, and they will profane the sanctuary, even the fortress, and will take away the continual burnt offering. Then they will set up the abomination that makes desolate.”", "Forces")],
    31: [("q", "Daniel 8:14" + BIB, "“To two thousand and three hundred evenings and mornings. Then the sanctuary will be cleansed.”", "two")],
    32: [("a", "Most scholars: the crisis of Antiochus", "scholars"), ("t", "Many believers: a wider reach", "believers")],
    33: [("a", "The same theme: defiled, then cleansed", "theme")],
    34: [("t", "A resistance: the town of Modein", "Modein"), ("a", "An elderly priest: Mattathias", "Mattathias")],
    35: [("t", "He refuses the pagan sacrifice", "refuses"), ("a", "He flees with his five sons", "five")],
    36: [("a", "Judas, nicknamed Maccabeus", "Maccabeus"), ("s", "Hypothesis: “hammer”", "hypothesis")],
    37: [("a", "About three years of guerrilla war", "three"), ("t", "A small band, a great army", "powerful")],
    38: [("a", "Jerusalem is retaken", "retakes"), ("t", "The Temple is freed", "freed")],
    39: [("a", "25 Kislev · 164 BCE", "Kislev"), ("t", "Three years to the day", "Three")],
    40: [("t", "The defiled altar torn down", "tear"), ("a", "A new altar, uncut stones", "uncut")],
    41: [("t", "The utensils remade", "utensils"), ("a", "The lampstand relit", "lampstand")],
    42: [("a", "Dedication of the altar: eight days", "eight"), ("t", "With joy", "joy")],
    43: [("s", "The historical origin", "origin"), ("t", "Ancient sources", "sources")],
    44: [("a", "“Dedication”: giving the Temple back to God", "back")],
    45: [("a", "Text after text, together", "text")],
    46: [("a", "Not in your Bible: why?", "why")],
    47: [("t", "Deuterocanonical books", "deuterocanonical"), ("a", "“of the second canon”", "second")],
    48: [("t", "Catholic and Orthodox Bibles", "Catholic"), ("a", "Not Protestant, not Hebrew", "Protestant")],
    49: [("a", "An old disagreement: I don't settle it", "settling")],
    50: [("a", "John explains nothing", "explains"), ("t", "He assumes everyone knows", "assumes")],
    51: [("a", "In the first century, everyone did", "century")],
    52: [("a", "The candles: later", "candles")],
    53: [("t", "Maccabees: a lampstand relit", "lampstand"), ("a", "No miracle of the oil", "oil")],
    54: [("a", "The flask of oil: eight days", "flask"), ("t", "Source: the Talmud", "Talmud")],
    55: [("s", "A tradition", "tradition"), ("t", "Not in the accounts of the time", "accounts")],
    56: [("t", "Josephus: the festival of “Lights”", "Lights"), ("a", "Freedom, like a light", "light")],
    57: [("t", "Hypothesis: the Feast of Tabernacles", "Tabernacles"), ("a", "2 Maccabees: eight days, like Sukkot", "eight")],
    58: [("s", "No certainty", "certainty")],
    59: [("m", "chandelier", "flame"), ("a", "One more flame each evening", "flame"), ("t", "Eight branches + one to light", "ninth")],
    60: [("a", "By the window, seen from the street", "window")],
    61: [("a", "Back to John 10", "John")],
    62: [("t", "Solomon's Porch", "Porch"), ("a", "A covered gallery, sheltered from the cold", "covered")],
    63: [("a", "People surround him, question him", "surround"), ("t", "A discussion that turns dangerous", "dangerous")],
    64: [("q", "John 10:24" + BIB, "“The Jews therefore came around him and said to him, ‘How long will you hold us in suspense? If you are the Christ, tell us plainly.’”", "The")],
    65: [("t", "A festival of liberation", "liberator"), ("a", "“Are you the Messiah?”", "Messiah")],
    66: [("q", "John 10:25" + BIB, "“I told you, and you don’t believe. The works that I do in my Father’s name, these testify about me.”", "I")],
    67: [("q", "John 10:27" + BIB, "“My sheep hear my voice, and I know them, and they follow me.”", "My")],
    68: [("q", "John 10:30" + BIB, "“I and the Father are one.”", "I")],
    69: [("q", "John 10:31" + BIB, "“Therefore Jews took up stones again to stone him.”", "Therefore")],
    70: [("s", "Not a whole people", "people"), ("t", "Inhabitants and Temple authorities", "authorities")],
    71: [("a", "The text never says: “he celebrates”", "never"), ("t", "He is at the Temple, during the festival", "festival")],
    72: [("a", "A detail, a few verses later", "detail")],
    73: [("q", "John 10:36" + BIB, "“him whom the Father sanctified and sent into the world”", "him")],
    74: [("a", "“Sanctified”: consecrated, dedicated", "consecrated"), ("t", "In a festival of dedication…", "dedication")],
    75: [("s", "Open hypothesis", "hypothesis")],
    76: [("q", "John 2:19" + BIB, "“Destroy this temple, and in three days I will raise it up.”", "Destroy")],
    77: [("q", "John 2:21" + BIB, "“But he spoke of the temple of his body.”", "But")],
    78: [("a", "Jesus, a living Temple", "living")],
    79: [("a", "A Temple cleansed, given back to God", "cleansed"), ("t", "A striking backdrop", "striking")],
    80: [("s", "One reading, not the only one", "reading")],
    81: [("a", "First Sabbath: the prophet Zechariah", "Zechariah"), ("t", "A later tradition", "tradition")],
    82: [("q", "Zechariah 4:6" + BIB, "“Not by might, nor by power, but by my Spirit,” says Yahweh of Armies.", "Not")],
    83: [("a", "A military victory…", "military"), ("t", "…and a text: “not by might”", "force")],
    84: [("a", "Giving back to God what is defiled", "defiled"), ("t", "Step by step", "step")],
    85: [("a", "From Moses to Jesus", "Moses"), ("t", "Solomon · Zerubbabel", "Zerubbabel")],
    86: [("a", "What small light was enough?", "light"), ("cta", "Tell us in the comments", "comments")],
    87: [("a", "Was Jesus at Hanukkah?", "Hanukkah")],
    88: [("a", "Yes: in the Temple, on a winter day", "Yes"), ("t", "In Solomon's Porch", "Porch")],
    89: [("a", "A festival in the Gospel's own setting", "setting")],
    90: [("a", "A flame in the window: you will know", "flame")],
}


def KW(kw, line):
    w, n = (kw, 0) if isinstance(kw, str) else kw
    return AL(w, line, n)


def menorah(station, x, y, t):
    cand = ""
    for k in range(9):
        cx = 40 + k * 62
        h = 90 if k != 4 else 130
        cand += f'<rect x="{cx - 9}" y="{190 - h}" width="18" height="{h}" rx="3" fill="#E2D6BB" stroke="{INK}" stroke-width="3"/>'
        cand += f'<path d="M{cx} {190 - h - 34} q 14 20 0 34 q -14 -14 0 -34 z" fill="{ACC}" stroke="{INK}" stroke-width="2"/>'
    svg = (f'<svg viewBox="0 0 580 230" width="560" height="222"><path d="M40 190 h500 M40 190 q 250 60 500 0" fill="none" stroke="{INK}" stroke-width="6"/>'
           f'<rect x="270" y="190" width="40" height="30" fill="{INK}"/>{cand}</svg>')
    n = put(station, x, y, svg, "")
    blur_in(n, t, 14)
    return n


def run_line(st, line, items):
    S = STN[st]
    ids = []
    y = 430
    for k, it in enumerate(items):
        kind = it[0]
        cap = LS[line] + 0.6 + 1.6 * k
        if kind == "q":
            t0 = A(it[3], LS[line] - 0.05) - 0.05
            t1 = LS[line + 1] - 0.25
            SUPP.append((t0 - 0.1, t1 + 0.2))
            q = kinetic_quote(S, 90, 420, it[1], it[2], t0, t1, width=1250, size=46)
            fade(q, LS[line + 1] - 0.4)
            continue
        if kind == "m":
            t = min(KW(it[2], line) - 0.8, cap)
            ids.append(menorah(S, 1060, 400, t))
            continue
        if kind == "cta":
            t = KW(it[2], line) - 1.0
            c = put(S, 90, 640, '<svg viewBox="0 0 120 100"><path d="M10 12 h100 a8 8 0 0 1 8 8 v46 a8 8 0 0 1 -8 8 h-58 l-22 20 v-20 h-20 a8 8 0 0 1 -8 -8 v-46 a8 8 0 0 1 8 -8 z"/></svg>' + it[1], "cta")
            blur_in(c, t, 14)
            sfx("click", t, 0.8)
            ids.append(c)
            continue
        if kind == "c":
            t = min(KW(it[3], line) - 0.3, cap)
            ids.append(card(S, 90, y, it[1], it[2], t, w=1000, size=46))
            y += 300 if 'heb' in it[2] else 220
        elif kind == "s":
            t = min(KW(it[2], line) - 0.5, cap)
            ids.append(stamp(S, 90, y + 20, it[1], t, rot=-3, size=60))
            y += 185
        else:
            t = min(KW(it[2], line) - 0.4, cap)
            ids.append(tag(S, 90, y, it[1], t, "acc" if kind == "a" else "", 50))
            y += 110
    gone(ids, LS[line + 1] - 0.4)


for _si, (_l0, _l1, _title, _kick, (_hw, _hl), _stk, _stw) in enumerate(ST):
    S = STN[_si]
    t = 0.0 if _si == 0 else LS[_l0] - 0.4
    cam(t, S)
    headline(S, 170, [_title], t + 0.1, kicker=_kick, hl_t=AL(_hw, _hl) + 0.05, size=96)
    S_(S, _stk, 1700 if _si == 9 else 1620, 420, min(_stw, 150 if _si == 9 else 200), LS[_l0] + 0.3, rot=2, **({"instant": True} if _si == 0 else {}))
    for _ln in range(_l0, _l1 + 1):
        run_line(_si, _ln, IT[_ln])

t_end = LS[91] - 0.2
cam(t_end, "all")

_af = os.path.join(HERE, "autofade.json")
if os.path.exists(_af):
    for _id, _t in json.load(open(_af)):
        fade(_id, _t)

supp = list(SUPP) + [(LS[91] - 0.8, DUR_)]
build(
    chapters=[("01", "The word", 0, LS[17]), ("02", "The history", LS[17], LS[46]), ("03", "Canon and candles", LS[46], LS[61]), ("04", "John 10", LS[61], DUR_)],
    suppress=supp,
    endcard={"kicker": "Every week", "title": "Faith<br />[Engineering]", "button": "Subscribe",
             "stickers": [("scribe", 150, 560, 280, -6), ("jesus-portrait", 1550, 330, 230, 5)]},
    endcard_t=LS[91] - 0.1,
    music_volume=0.075,
    pulse_volume=0.05,
    retention=True,
)
print("MANQUES:", MANQUES)
