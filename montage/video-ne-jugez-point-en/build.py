"""Vidéo longue “Do not judge”: what nobody told you about Matthew 7 — style 02, 16:9.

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

THEME = {"brand": "Faith Engineering", "title": "Faith Engineering - Do not judge - style 02", "lang": "en",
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
S11, S12, S13, S14, S15 = (0, 2), (1, 2), (2, 2), (3, 2), (4, 2)
STN = [S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12, S13, S14, S15]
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
    (1, 4, "[Do not judge]", "Matthew 7", ("judge", 1), "jesus-portrait", 230),
    (5, 7, "Matthew [7:1-2]", "The text", ("Matthew", 5), "livres", 200),
    (8, 16, "The [setting] of the verse", "Sermon on the Mount", ("Sermon", 9), "foule", 220),
    (17, 22, "The verb [krinô]", "Greek", ("krinô", 18), "rouleau", 220),
    (23, 31, "The speck and the [beam]", "Matthew 7:3-5", ("hypocrite!", 25), "docteur-portrait", 190),
    (32, 42, "Judging is also [discerning]", "Matthew 7:6 · 7:15-20", ("discern", 34), "veilleur", 190),
    (43, 47, "John [7:24]", "Judging differently", ("John", 43), "scribe", 190),
    (48, 52, "Those [inside]", "1 Corinthians 5", ("within", 49), "pretre", 190),
    (53, 58, "Correcting a [brother]", "Matthew 18", ("Matthew", 53), "levite", 190),
    (59, 65, "Bad [judging]", "Romans 2 · James 4", ("warnings", 59), "soldat", 150),
    (66, 69, "The woman caught in [adultery]", "John 8", ("adultery", 66), "ancien", 190),
    (70, 77, "The [four] observations", "Taking stock", ("First", 71), "sym-balance", 240),
    (78, 83, "Three [questions]", "To apply it", ("three", 79), "jesus-pied", 190),
    (84, 88, "The [measure]", "Luke 6:37-38", ("measure", 84), "porte-ville", 220),
    (89, 97, "What Jesus [really meant]", "Conclusion", ("really", 89), "jesus-portrait", 230),
]

# items par ligne : t = bandeau gris, a = bandeau accent, s = tampon, c = carte, q = citation animée, cta = invitation
IT = {
    1: [("t", "Jesus' most quoted sentence", "sentence"), ("a", "To silence someone", "silence")],
    2: [("t", "In the same chapter", "chapter"), ("a", "“Beware of false prophets”", "false")],
    3: [("a", "Beware without judging?", "judging"), ("t", "An apparent contradiction", "contradiction")],
    4: [("t", "Reading Matthew 7 in full", "full"), ("t", "Looking at the word used", "word"), ("a", "What Jesus forbids… and asks", "asks")],
    5: [("q", "Matthew 7:1" + BIB, "“Don't judge, so that you won't be judged.”", "Don't")],
    6: [("q", "Matthew 7:2" + BIB, "“For with whatever judgment you judge, you will be judged; and with whatever measure you measure, it will be measured to you.”", "For")],
    7: [("a", "A rule of reciprocity", "reciprocity"), ("t", "Your measure applies to you", "measure")],
    8: [("t", "Putting the words back in setting", "setting")],
    9: [("a", "The Sermon on the Mount", "Sermon"), ("t", "Matthew 5 to 7", "chapter")],
    10: [("t", "Anger · forgiveness", "anger"), ("t", "Money · prayer", "money"), ("a", "How his followers live", "live")],
    11: [("q", "Matthew 5:7" + BIB, "“Blessed are the merciful, for they shall obtain mercy.”", "Blessed")],
    12: [("a", "The theme: mercy", "mercy"), ("t", "Not a rulebook for courts", "courts")],
    13: [("q", "Luke 6:37" + BIB, "“Don't judge, and you won't be judged. Don't condemn, and you won't be condemned. Set free, and you will be set free.”", "Don't")],
    14: [("a", "Judge + condemn", "condemn"), ("t", "The two verbs go together", "together")],
    15: [("q", "Luke 6:36" + BIB, "“Therefore be merciful, even as your Father is also merciful.”", "Therefore")],
    16: [("a", "The command is tied to mercy", "mercy"), ("t", "It speaks of condemning", "condemning")],
    17: [("a", "The word", "word")],
    18: [("c", "Greek · Matthew 7:1", "κρίνω (krinô) = “to judge”", "krinô")],
    19: [("t", "Separate · distinguish", "separate"), ("t", "Decide · settle", "settle"), ("a", "Judge · condemn", "condemn")],
    20: [("a", "Context decides the meaning", "Context")],
    21: [("a", "Here: a verdict of superiority", "verdict"), ("t", "A judgment that condemns", "condemns")],
    22: [("t", "Jesus gives an image", "image")],
    23: [("q", "Matthew 7:3" + BIB, "“Why do you see the speck that is in your brother's eye, but don't consider the beam that is in your own eye?”", "Verse")],
    24: [("q", "Matthew 7:4" + BIB, "“Or how will you tell your brother, ‘Let me remove the speck from your eye;’ and behold, the beam is in your own eye?”", "Verse")],
    25: [("q", "Matthew 7:5" + BIB, "“You hypocrite! First remove the beam out of your own eye, and then you can see clearly to remove the speck out of your brother's eye.”", "You")],
    26: [("a", "“Then you can see clearly”", "clearly")],
    27: [("t", "Not: never mind your brother", "never")],
    28: [("a", "First your own beam", "beam"), ("t", "Then you see clearly to help", "help")],
    29: [("t", "Noticing a flaw: not the problem", "noticing"), ("a", "The problem: hypocrisy", "hypocrisy")],
    30: [("s", "Hypocrite", "hypocrite")],
    31: [("a", "Second observation", "observation"), ("t", "The hypocritical judgment that looks down", "hypocritical")],
    32: [("a", "The part almost nobody reads", "nobody")],
    33: [("q", "Matthew 7:6" + BIB, "“Don't give that which is holy to the dogs, neither throw your pearls before the pigs, lest perhaps they trample them under their feet, and turn and tear you to pieces.”", "Don't")],
    34: [("a", "To obey: you must discern", "discern"), ("t", "Assess people and situations", "assess")],
    35: [("q", "Matthew 7:15" + BIB, "“Beware of false prophets, who come to you in sheep's clothing, but inwardly are ravening wolves.”", "Beware")],
    36: [("q", "Matthew 7:16" + BIB, "“By their fruits you will know them. Do you gather grapes from thorns, or figs from thistles?”", "By")],
    37: [("a", "Assess by their fruits", "fruits"), ("t", "Their actions and consequences", "consequences")],
    38: [("q", "Matthew 7:20" + BIB, "“Therefore by their fruits you will know them.”", "Therefore")],
    39: [("a", "Two distinct things", "distinguishes"), ("t", "He does not contradict himself", "contradict")],
    40: [("t", "Condemning a person with contempt", "contempt")],
    41: [("a", "Discerning a word or an act", "discerning")],
    42: [("a", "The text puts both side by side", "side")],
    43: [("t", "The Gospel of John", "John"), ("a", "Chapter 7, verse 24", "verse")],
    44: [("q", "John 7:24" + BIB, "“Don't judge according to appearance, but judge righteous judgment.”", "Don't")],
    45: [("a", "This time: an order to judge", "order"), ("t", "Not by appearance · by justice", "justice")],
    46: [("a", "Judge differently", "differently")],
    47: [("t", "What do the apostles do?", "apostles"), ("a", "They apply the principle", "apply")],
    48: [("a", "1 Corinthians 5", "Corinthians"), ("t", "A church that tolerates misconduct", "tolerates")],
    49: [("q", "1 Corinthians 5:12" + BIB, "“For what do I have to do with also judging those who are outside? Don't you judge those who are within?”", "For")],
    50: [("q", "1 Corinthians 5:13" + BIB, "“But those who are outside, God judges. ‘Put away the wicked man from among yourselves.’”", "But")],
    51: [("t", "Outside: not for believers to judge", "outside"), ("a", "Inside: the community looks into it", "inside")],
    52: [("a", "Do not judge outside, examine inside", "examine")],
    53: [("q", "Matthew 18:15" + BIB, "“If your brother sins against you, go, show him his fault between you and him alone. If he listens to you, you have gained back your brother.”", "If")],
    54: [("a", "Go to him, you alone", "alone"), ("t", "Gently, to win him back", "gently")],
    55: [("q", "Matthew 18:16" + BIB, "“But if he doesn't listen, take one or two more with you, that at the mouth of two or three witnesses every word may be established.”", "But")],
    56: [("q", "Matthew 18:17" + BIB, "“If he refuses to listen to them, tell it to the assembly.”", "If")],
    57: [("a", "A procedure in several steps", "steps"), ("t", "The aim: win back the brother", "win")],
    58: [("a", "Correcting: yes, with humility", "humility"), ("t", "In private first", "private")],
    59: [("a", "Warnings against bad judging", "warnings")],
    60: [("q", "Romans 2:1" + BIB, "“Therefore you are without excuse, O man, whoever you are who judge. For in that which you judge another, you condemn yourself. For you who judge practice the same things.”", "Therefore")],
    61: [("a", "The beam and the speck, again", "beam"), ("t", "Judging others for your own faults", "faults")],
    62: [("q", "James 4:11" + BIB, "“Don't speak against one another, brothers. He who speaks against a brother and judges his brother, speaks against the law and judges the law.”", "Don't")],
    63: [("q", "James 4:12" + BIB, "“Only one is the lawgiver, who is able to save and to destroy. But who are you to judge another?”", "Only")],
    64: [("a", "Putting yourself in God's place", "place"), ("t", "Deciding a person's fate", "fate")],
    65: [("a", "The final verdict: not ours", "verdict")],
    66: [("a", "The woman caught in adultery", "adultery"), ("t", "John 8", "John")],
    67: [("q", "John 8:7" + BIB, "“He who is without sin among you, let him throw the first stone at her.”", "He")],
    68: [("s", "An honest note", "honest"), ("t", "Absent from the oldest manuscripts", "manuscripts")],
    69: [("t", "He does not close his eyes", "close"), ("a", "He refuses to let men condemn", "refuses")],
    70: [("a", "Let us take stock", "stock")],
    71: [("a", "1. Forbidden: hypocritical judging", "hypocritical"), ("t", "It condemns · it despises", "despises")],
    72: [("a", "2. Speaking against · God's place", "place")],
    73: [("a", "3. Asked: discern", "discern"), ("t", "Know them by their fruits", "fruits")],
    74: [("a", "4. Asked: correct gently", "gently")],
    75: [("a", "“Do not judge”: misused", "misused")],
    76: [("t", "To silence a fair remark", "silence")],
    77: [("t", "To avoid self-examination", "examining")],
    78: [("a", "How do we apply it?", "apply")],
    79: [("t", "Three simple questions", "three")],
    80: [("c", "Question 1", "Have I looked at my own beam?", "beam")],
    81: [("c", "Question 2", "Win him back, or look down on him?", "win")],
    82: [("c", "Question 3", "An act… or the whole person?", "fruits")],
    83: [("a", "Avoiding hypocrisy", "hypocrisy"), ("t", "Without giving up discernment", "discernment")],
    84: [("a", "“Measured to you”", "measured")],
    85: [("t", "Not a mechanical punishment", "mechanically"), ("a", "Severity becomes the rule", "rule")],
    86: [("a", "Who forgives nothing…", "forgives")],
    87: [("q", "Luke 6:37" + BIB, "“Set free, and you will be set free.”", "Set")],
    88: [("a", "Forgiving: the opposite of condemning", "opposite")],
    89: [("a", "What did Jesus really mean?", "really")],
    90: [("t", "Do not condemn with hypocrisy", "hypocrisy"), ("t", "Do not take God's place", "place"), ("a", "Look at your own life", "own")],
    91: [("t", "Discern good from evil", "discern"), ("t", "Know them by their fruits", "fruits"), ("a", "Correct gently", "gently")],
    92: [("a", "Judge with humility, truth, mercy", "humility")],
    93: [("s", "What the text says", "says"), ("t", "Do not condemn · do not despise", "despise")],
    94: [("s", "What it does not say", "not"), ("a", "Never tell good from evil?", "never")],
    95: [("a", "Which phrase was quoted to you?", "last")],
    96: [("a", "In what situation?", "situation"), ("cta", "Tell us in the comments", "comments")],
    97: [("a", "Other half-quoted texts", "half-quoted")],
}


def KW(kw, line):
    w, n = (kw, 0) if isinstance(kw, str) else kw
    return AL(w, line, n)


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

t_end = AL("subscribe", 97) - 0.4
cam(t_end, "all")

_af = os.path.join(HERE, "autofade.json")
if os.path.exists(_af):
    for _id, _t in json.load(open(_af)):
        fade(_id, _t)

supp = list(SUPP) + [(AL("subscribe", 97) - 0.5, DUR_)]
build(
    chapters=[("01", "The verse", 0, LS[17]), ("02", "The word and the image", LS[17], LS[32]), ("03", "Judging and discerning", LS[32], LS[59]),
              ("04", "The limits", LS[59], LS[78]), ("05", "Applying", LS[78], DUR_)],
    suppress=supp,
    endcard={"kicker": "Every week", "title": "Faith<br />[Engineering]", "button": "Subscribe",
             "stickers": [("scribe", 150, 560, 280, -6), ("jesus-portrait", 1550, 330, 230, 5)]},
    endcard_t=AL("subscribe", 97) - 0.2,
    music_volume=0.075,
    pulse_volume=0.05,
    retention=True,
)
print("MANQUES:", MANQUES)
