"""Short « Le mot « Bible » (n° 19) » (n° 50) — style 02, 9:16.

Même fichier dans les trois dossiers (short-rois-mages = FR, -en, -it) : la langue vient du nom du dossier.
Construit avec le moteur du kit (kit-style-02/moteur/style02.py), option retention, calé mot par mot sur transcript.json.
Contrôles : python3 build.py ; node ../../kit-style-02/outils/audit_chevauchements.js . 0.25 400 ; npx hyperframes check
"""
import difflib
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "kit-style-02", "moteur"))
import style02 as s  # noqa: E402

LANG = "en" if HERE.endswith("-en") else "it" if HERE.endswith("-it") else "fr"
DUR_ = json.load(open(os.path.join(HERE, "dur.json")))["dur"]
BRAND = {"fr": "La Bible Simple", "en": "Faith Engineering", "it": "La Bibbia Semplice"}[LANG]
THEME = {"brand": BRAND, "title": BRAND + " - Mot Bible - style 02", "lang": LANG,
         "bg": "#EFE4CC", "ink": "#2B2118", "grey": "#7A6C58", "grey2": "#B3A58D", "line": "#CDBFA3", "tile": "#DDD0B6", "land": "#E2D6BB"}
s.setup(here=HERE, duration=DUR_, cols=3, rows=4, theme=THEME)
from style02 import *  # noqa: E402,F401,F403
import style02  # noqa: E402

MANQUES = []
PRE = ("", "l", "d", "j", "n", "s", "qu", "c", "m", "t", "dell", "nell", "all", "dall", "sull", "un", "v", "quest", "nel", "sant", "tutt")


def _norm(t):
    return re.sub(r"[^\wà-ÿ]", "", t.lower().replace("’", "").replace("'", ""))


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


def A(word, after=0.0, n=0):
    keys = {style02.norm(pre + word) for pre in PRE}
    hits = sorted(w["start"] for w in style02.words if style02.norm(w["text"]) in keys and w["start"] >= after - 0.01)
    if len(hits) > n:
        return hits[n]
    MANQUES.append((word, after, n))
    return max(after, 1.0) + 0.5


def AL(word, line, n=0):
    return A(word, LS[line] - 0.05, n)


def tiles(station, x, y, n, t, cols=7, size=56, gap=12, step=0.09):
    """Cases grises qui passent à l'accent une à une (une case = un animal)."""
    cells = "".join(f'<i style="width:{size}px;height:{size}px"></i>' for _ in range(n))
    i = put(station, x, y, cells, "grid", f"grid-template-columns:repeat({cols},{size}px);gap:{gap}px")
    blur_in(i, t - 0.3, 10)
    tw.append(f'tl.fromTo("#{i} i", {{ backgroundColor: "{THEME.get("tile", "#DDD0B6")}", scale: 0.6 }}, '
              f'{{ backgroundColor: "{ACC}", scale: 1, duration: 0.2, ease: "back.out(3)", stagger: {step} }}, {at(t)});')
    sfx("tick", t, 0.25, min(n * step + 0.2, 1.5))
    return i


def gone(ids, t):
    for _i in ids:
        fade(_i, t)


# --------------------------------------------------------------------- textes par langue
if LANG == "fr":
    K = dict(hook=(1, "Bible"), z2=(2, "zéro"), ecr3=(3, "Écriture"), v3=(3, "verset"), v4=(4, "verset"), v5=(5, "verset"), bib6=(6, "biblia"), gr6=(6, "grec"),
             mot7=(7, "Bible"), bibl8=(8, "bibliothèque"), dit9=(9, "dit"), nd10=(10, "pas"), tard11=(11, "plus"), lit12=(12, "littéralement"), cher13=(13, "cherchant"), abo=(14, "Abonne-toi"))
    X = dict(h1=["Le mot", "[« Bible »]"], k1="Dans la Bible ?", st1="Pas dans le texte",
             h2=["[Zéro]", "résultat"], k2="Trois traductions", t2a="Louis Segond 1910", t2b="World English Bible", st2="0 occurrence",
             h3=["2 Timothée [3.16]"], k3="L'Écriture", r3="2 Timothée 3.16 · Louis Segond 1910", q3="« Toute Écriture est inspirée de Dieu, et utile pour enseigner, pour convaincre, pour corriger, pour instruire dans la justice… »",
             h4=["Daniel [9.2]"], k4="Les livres", r4="Daniel 9.2 · Louis Segond 1910", q4="« La première année de son règne, moi, Daniel, je vis par les livres qu'il devait s'écouler soixante-dix ans pour les ruines de Jérusalem, d'après le nombre des années dont l'Éternel avait parlé à Jérémie, le prophète. »",
             h5=["2 Timothée [4.13]"], k5="Les livres", r5="2 Timothée 4.13 · Louis Segond 1910", q5="« Quand tu viendras, apporte le manteau que j'ai laissé à Troas chez Carpus, et les livres, surtout les parchemins. »",
             h6=["Le mot [grec]"], k6="Derrière « les livres »", t6a="βιβλία · biblia", t6b="« Les livres »",
             h7=["Le mot", "[« Bible »]"], k7="Vient de là", t7a="biblia → Bible",
             h8=["Une [bibliothèque]"], k8="Pas un seul livre", t8a="Des auteurs différents",
             h9=["Ce que le", "texte [dit]"], k9="Le texte", t9a="Des Écritures", t9b="Des livres",
             h10=["Ce qu'il", "[ne dit pas]"], k10="Le texte", st10="Absent du texte",
             h11=["Un nom", "[venu plus tard]"], k11="Le sens d'origine", st11="Plus tard", t11a="Même sens",
             h12=["Les [livres]"], k12="Littéralement", t12a="Chercher dans le texte",
             end=("Abonne-toi", "La Bible<br />[Simple]", "S'abonner"), chap=("Le mot", "Les livres", "Le sens"))
elif LANG == "en":
    K = dict(hook=(1, "Bible"), z2=(2, "zero"), ecr3=(3, "Scripture"), v3=(3, "verse"), v4=(4, "verse"), v5=(5, "verse"), bib6=(6, "biblia"), gr6=(6, "Greek"),
             mot7=(7, "Bible"), bibl8=(8, "library"), dit9=(9, "says"), nd10=(10, "doesn't"), tard11=(11, "later"), lit12=(12, "literally"), cher13=(13, "searching"), abo=(14, "Subscribe"))
    X = dict(h1=["The word", "[“Bible”]"], k1="In the Bible?", st1="Not in the text",
             h2=["[Zero]", "results"], k2="Three translations", t2a="World English Bible", t2b="Louis Segond 1910", st2="0 occurrences",
             h3=["2 Timothy [3:16]"], k3="Scripture", r3="2 Timothy 3:16 · World English Bible", q3="“Every Scripture is God-breathed and profitable for teaching, for reproof, for correction, and for instruction in righteousness…”",
             h4=["Daniel [9:2]"], k4="The books", r4="Daniel 9:2 · World English Bible", q4="“In the first year of his reign I, Daniel, understood by the books the number of the years about which Yahweh's word came to Jeremiah the prophet, for the accomplishing of the desolations of Jerusalem, even seventy years.”",
             h5=["2 Timothy [4:13]"], k5="The books", r5="2 Timothy 4:13 · World English Bible", q5="“Bring the cloak that I left at Troas with Carpus when you come, and the books, especially the parchments.”",
             h6=["The [Greek] word"], k6="Behind “the books”", t6a="βιβλία · biblia", t6b="“The books”",
             h7=["The word", "[“Bible”]"], k7="Comes from it", t7a="biblia → Bible",
             h8=["A [library]"], k8="Not a single book", t8a="Different authors",
             h9=["What the", "text [says]"], k9="The text", t9a="Scriptures", t9b="Books",
             h10=["What it", "[doesn't say]"], k10="The text", st10="Absent from the text",
             h11=["A name", "[from later]"], k11="The original meaning", st11="Later", t11a="Same meaning",
             h12=["The [books]"], k12="Literally", t12a="Search the text",
             end=("Subscribe", "Faith<br />[Engineering]", "Subscribe"), chap=("The word", "The books", "The meaning"))
else:
    K = dict(hook=(1, "Bibbia"), z2=(2, "zero"), ecr3=(3, "Scrittura"), v3=(3, "versetto"), v4=(4, "versetto"), v5=(5, "versetto"), bib6=(6, "biblia"), gr6=(6, "greca"),
             mot7=(7, "Bibbia"), bibl8=(8, "biblioteca"), dit9=(9, "dice"), nd10=(10, "non"), tard11=(11, "tardi"), lit12=(12, "letteralmente"), cher13=(13, "cercando"), abo=(14, "Iscriviti"))
    X = dict(h1=["La parola", "[« Bibbia »]"], k1="Nella Bibbia?", st1="Non nel testo",
             h2=["[Zero]", "risultati"], k2="Tre traduzioni", t2a="Riveduta", t2b="Louis Segond 1910", st2="0 occorrenze",
             h3=["2 Timoteo [3,16]"], k3="La Scrittura", r3="2 Timoteo 3,16 · Riveduta", q3="« Ogni scrittura è ispirata da Dio e utile a insegnare, a riprendere, a correggere, a educare alla giustizia… »",
             h4=["Daniele [9,2]"], k4="I libri", r4="Daniele 9,2 · Riveduta", q4="« Il primo anno del suo regno, io, Daniele, meditando sui libri, vidi che il numero degli anni di cui l'Eterno avea parlato al profeta Geremia, e durante i quali Gerusalemme dovea essere in ruine, era di settant'anni. »",
             h5=["2 Timoteo [4,13]"], k5="I libri", r5="2 Timoteo 4,13 · Riveduta", q5="« Quando verrai porta il mantello che ho lasciato a Troas da Carpo, e i libri, specialmente le pergamene. »",
             h6=["La parola [greca]"], k6="Dietro « i libri »", t6a="βιβλία · biblia", t6b="« I libri »",
             h7=["La parola", "[« Bibbia »]"], k7="Viene da lì", t7a="biblia → Bibbia",
             h8=["Una [biblioteca]"], k8="Non un solo libro", t8a="Autori diversi",
             h9=["Ciò che il", "testo [dice]"], k9="Il testo", t9a="Delle Scritture", t9b="Dei libri",
             h10=["Ciò che", "[non dice]"], k10="Il testo", st10="Assente dal testo",
             h11=["Un nome", "[più tardi]"], k11="Il senso d'origine", st11="Più tardi", t11a="Stesso senso",
             h12=["I [libri]"], k12="Letteralmente", t12a="Cercare nel testo",
             end=("Iscriviti", "La Bibbia<br />[Semplice]", "Iscriviti"), chap=("La parola", "I libri", "Il senso"))


def kk(name):
    ln, w = K[name]
    return AL(w, ln)


def early(t, line, d=0.8):
    return min(t, LS[line] + d)


html.append('<style>'
            '.node.card{background:#fff;border:3px solid ' + INK + ';padding:22px 28px 26px;box-sizing:border-box;font-weight:700;line-height:1.3;'
            'box-shadow:8px 8px 0 rgba(43,33,24,.15)}'
            '.card small{display:block;font-size:24px;font-weight:600;letter-spacing:4px;text-transform:uppercase;color:' + THEME["grey"] + ';margin-bottom:8px}'
            '</style>')

def quote_station(S, n, line, hl, size_h, qsize, sticker_name, t_start, t_stop=None):
    t = LS[line] - 0.3
    cam(t, S)
    headline(S, 300, X["h%d" % n], t + 0.1, kicker=X["k%d" % n], hl_t=hl, size=size_h)
    sticker(S, sticker_name, 70, 1120, 150, LS[line] + 0.4, rot=-3)
    t1 = (LS[line + 1] - 0.3) if t_stop is None else t_stop
    k = kinetic_quote(S, 60, 720, X["r%d" % n], X["q%d" % n], t_start, t1, width=960, size=qsize)
    fade(k, t1 - 0.1)
    return (t_start - 0.1, t1 + 0.2)


ST = [(0, 0), (1, 0), (2, 0), (2, 1), (1, 1), (0, 1), (0, 2), (1, 2), (2, 2), (2, 3), (1, 3), (0, 3)]
S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12 = ST

# --- S1 : accroche
cam(0, S1)
headline(S1, 300, X["h1"], 0.0, kicker=X["k1"], hl_t=kk("hook") - 0.9, size=130)
sticker(S1, "livres", 740, 860, 220, 0.0, rot=-3, instant=True)
stamp(S1, 120, 1230, X["st1"], early(kk("hook") + 0.4, 1, 3.0), rot=-3, size=54)
hit(kk("hook") - 0.5, 0.9)

# --- S2 : zéro résultat (ligne 2)
t2 = LS[2] - 0.3
cam(t2, S2)
headline(S2, 300, X["h2"], t2 + 0.1, kicker=X["k2"], hl_t=kk("z2") - 0.3, size=130)
tag(S2, 70, 860, X["t2a"], early(LS[2] + 0.9, 2, 1.2), "", 54)
tag(S2, 70, 1030, X["t2b"], early(LS[2] + 2.0, 2, 2.4), "", 54)
stamp(S2, 120, 1230, X["st2"], kk("z2") + 0.1, rot=-3, size=58)

# --- S3 : 2 Timothée 3.16 (ligne 3)
SUP = [quote_station(S3, 3, 3, kk("ecr3") - 0.1, 104, 44, "scribe", kk("v3") + 0.7)]

# --- S4 : Daniel 9.2 (ligne 4)
SUP.append(quote_station(S4, 4, 4, kk("v4") - 0.2, 118, 42, "rouleau", kk("v4") + 0.7))

# --- S5 : 2 Timothée 4.13 (ligne 5)
SUP.append(quote_station(S5, 5, 5, kk("v5") - 0.2, 104, 48, "livres", kk("v5") + 0.7))

# --- S6 : biblia (ligne 6)
t6 = LS[6] - 0.3
cam(t6, S6)
headline(S6, 300, X["h6"], t6 + 0.1, kicker=X["k6"], hl_t=kk("gr6") - 0.3, size=118)
tag(S6, 70, 860, X["t6a"], kk("bib6") - 0.1, "acc", 60)
tag(S6, 70, 1030, X["t6b"], early(kk("bib6") + 1.8, 6, 3.5), "", 54)

# --- S7 : notre mot Bible (ligne 7)
t7 = LS[7] - 0.3
cam(t7, S7)
headline(S7, 300, X["h7"], t7 + 0.1, kicker=X["k7"], hl_t=kk("mot7") - 0.3, size=130)
tag(S7, 70, 860, X["t7a"], LS[7] + 0.6, "acc", 58)

# --- S8 : une bibliothèque (ligne 8)
t8 = LS[8] - 0.3
cam(t8, S8)
headline(S8, 300, X["h8"], t8 + 0.1, kicker=X["k8"], hl_t=kk("bibl8") - 0.3, size=118)
sticker(S8, "ancien", 800, 640, 170, LS[8] + 0.3, rot=3)
tag(S8, 70, 860, X["t8a"], early(kk("bibl8") + 1.0, 8, 4.0), "", 54)

# --- S9 : ce que le texte dit (ligne 9)
t9 = LS[9] - 0.3
cam(t9, S9)
headline(S9, 300, X["h9"], t9 + 0.1, kicker=X["k9"], hl_t=kk("dit9") - 0.3, size=110)
tag(S9, 70, 860, X["t9a"], early(kk("dit9") + 0.4, 9, 1.2), "", 54)
tag(S9, 70, 1030, X["t9b"], early(kk("dit9") + 1.2, 9, 2.0), "acc", 54)

# --- S10 : ce qu'il ne dit pas (ligne 10)
t10 = LS[10] - 0.3
cam(t10, S10)
headline(S10, 300, X["h10"], t10 + 0.1, kicker=X["k10"], hl_t=kk("nd10") - 0.3, size=110)
stamp(S10, 120, 880, X["st10"], early(kk("nd10") + 1.0, 10, 2.5), rot=-3, size=58)

# --- S11 : plus tard (ligne 11)
t11 = LS[11] - 0.3
cam(t11, S11)
headline(S11, 300, X["h11"], t11 + 0.1, kicker=X["k11"], hl_t=kk("tard11") - 0.4, size=118)
stamp(S11, 120, 880, X["st11"], kk("tard11") - 0.1, rot=-3, size=60)
tag(S11, 70, 1100, X["t11a"], early(kk("tard11") + 1.6, 11, 3.2), "acc", 54)

# --- S12 : littéralement les livres (lignes 12-13)
t12 = LS[12] - 0.3
cam(t12, S12)
headline(S12, 300, X["h12"], t12 + 0.1, kicker=X["k12"], hl_t=kk("lit12") - 0.3, size=130)
sticker(S12, "veilleur", 800, 640, 170, LS[12] + 0.3, rot=3)
tag(S12, 70, 860, X["t12a"], kk("cher13") - 0.4, "acc", 54)

t_end = kk("abo") - 0.6
cam(t_end, "all")

build(
    chapters=[("01", X["chap"][0], 0, LS[3]), ("02", X["chap"][1], LS[3], LS[7]), ("03", X["chap"][2], LS[7], DUR_)],
    suppress=SUP + [(kk("abo") - 0.7, DUR_)],
    endcard={"kicker": X["end"][0], "title": X["end"][1], "button": X["end"][2],
             "stickers": [("jesus-portrait", 30, 1450, 420, -4), ("veilleur", 800, 1480, 220, 5)]},
    endcard_t=kk("abo") - 0.1,
    music_volume=0.075,
    pulse_volume=0.05,
    retention=True,
)
print("MANQUES:", MANQUES)
