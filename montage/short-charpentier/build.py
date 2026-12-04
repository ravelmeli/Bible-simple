"""Short « Jésus n'était peut-être pas charpentier » (n° 24) — style 02, 9:16.

Même fichier dans les trois dossiers (short-charpentier = FR, -en, -it) : la langue vient du nom du dossier.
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
THEME = {"brand": BRAND, "title": BRAND + " - Charpentier - style 02", "lang": LANG,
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
    K = dict(peut=(1, "peut-être"), imagine=(1, "imagine"), mat=(2, "Matthieu"), q2=(2, "N'est-ce"), marc=(3, "Marc"), q3=(3, "N'est-ce"),
             tekton=(4, "tekton"), grec=(4, "grec"), artisan=(5, "artisan"), bat=(5, "bâtisseur"), matl=(5, "matériau"), bois=(6, "bois"),
             prec=(6, "précise"), pierre=(6, "pierre"), trad=(7, "traduction"), planches=(7, "planches"), faux=(8, "faux"), large=(8, "large"),
             justin=(9, "Justin"), charrues=(9, "charrues"), tardif=(9, "tardif"), dit=(10, "dit"), manuel=(10, "manuel"), nedit=(11, "ne"),
             mat11=(11, "matériau"), chantier=(11, "chantier"), mot=(12, "mot"), neutre=(12, "neutre"), abo=(13, "abonne-toi"))
    X = dict(h1=["Jésus n'était", "peut-être pas", "[charpentier]"], k1="Matthieu 13 · Marc 6", st1="Pas au sens où on l'imagine",
             h2=["[Matthieu] 13.55"], k2="Premier verset", r2="Matthieu 13.55 · Louis Segond 1910", q2="« N'est-ce pas le fils du charpentier ? »",
             h3=["[Marc] 6.3"], k3="Deuxième verset", r3="Marc 6.3 · Louis Segond 1910", q3="« N'est-ce pas le charpentier, le fils de Marie ? »",
             h4=["Le mot [grec]"], k4="Derrière « charpentier »", t4a="« Charpentier » (traduction)", t4b="Grec : tekton",
             h5=["[Artisan]", "bâtisseur"], k5="Tekton", t5a="Un artisan, un bâtisseur", t5b="Il travaille un matériau",
             h6=["Le [bois] ?"], k6="On y pense d'abord", t6a="Le bois : possible", t6b="Le mot ne le précise pas", t6c="Pierre, construction…",
             h7=["La [traduction]"], k7="D'où vient l'image ?", t7a="La traduction a choisi", t7b="« charpentier »",
             h8=["Pas [faux]"], k8="Mais plus large", t8a="Le bois : une possibilité", t8b="Le mot grec : plus large",
             h9=["Justin [Martyr]"], k9="IIe siècle", st9="Témoignage tardif", t9="Charrues et jougs",
             h10=["Ce que le [texte] dit"], k10="Et ce qu'il ne dit pas", t10a="Un métier manuel", t10b="Quel matériau ?", t10c="Quel chantier ?",
             h11=["Un seul [mot]"], k11="Une traduction n'est jamais neutre", c11="Un mot peut fixer une image",
             end=("Abonne-toi", "La Bible<br />[Simple]", "S'abonner"), chap=("Les versets", "Le mot grec", "Ce que dit le texte"))
elif LANG == "en":
    K = dict(peut=(1, "may"), imagine=(1, "picture"), mat=(2, "Matthew"), q2=(2, "Isn't"), marc=(3, "Mark"), q3=(3, "Isn't"),
             tekton=(4, "tekton"), grec=(4, "Greek"), artisan=(5, "craftsman"), bat=(5, "builder"), matl=(5, "material"), bois=(6, "wood"),
             prec=(6, "say"), pierre=(6, "stone"), trad=(7, "translation"), planches=(7, "planks"), faux=(8, "wrong"), large=(8, "broader"),
             justin=(9, "Justin"), charrues=(9, "plows"), tardif=(9, "late"), dit=(10, "says"), manuel=(10, "manual"), nedit=(11, "not"),
             mat11=(11, "material"), chantier=(11, "site"), mot=(12, "single"), neutre=(12, "neutral"), abo=(13, "subscribe"))
    X = dict(h1=["Jesus may not", "have been a", "[carpenter]"], k1="Matthew 13 · Mark 6", st1="Not the way we picture it",
             h2=["[Matthew] 13:55"], k2="First verse", r2="Matthew 13:55 · World English Bible", q2="“Isn't this the carpenter's son?”",
             h3=["[Mark] 6:3"], k3="Second verse", r3="Mark 6:3 · World English Bible", q3="“Isn't this the carpenter, the son of Mary?”",
             h4=["The [Greek] word"], k4="Behind “carpenter”", t4a="“Carpenter” (translation)", t4b="Greek: tekton",
             h5=["[Craftsman]", "builder"], k5="Tekton", t5a="A craftsman, a builder", t5b="Works a material",
             h6=["What about [wood]?"], k6="We think of it first", t6a="Wood: possible", t6b="The word does not say so", t6c="Stone, building work…",
             h7=["The [translation]"], k7="Where does the image come from?", t7a="The translation chose", t7b="“carpenter”",
             h8=["Not [wrong]"], k8="But broader", t8a="Wood: a possibility", t8b="The Greek word: broader",
             h9=["Justin [Martyr]"], k9="2nd century", st9="A late testimony", t9="Plows and yokes",
             h10=["What the [text] says"], k10="And what it does not say", t10a="A manual trade", t10b="Which material?", t10c="Which building site?",
             h11=["A single [word]"], k11="A translation is never neutral", c11="One word can fix an image",
             end=("Subscribe", "Faith<br />[Engineering]", "Subscribe"), chap=("The verses", "The Greek word", "What the text says"))
else:
    K = dict(peut=(1, "forse"), imagine=(1, "immaginiamo"), mat=(2, "Matteo"), q2=(2, "Non"), marc=(3, "Marco"), q3=(3, "Non"),
             tekton=(4, "tekton"), grec=(4, "greca"), artisan=(5, "artigiano"), bat=(5, "costruttore"), matl=(5, "materiale"), bois=(6, "legno"),
             prec=(6, "precisa"), pierre=(6, "pietra"), trad=(7, "traduzione"), planches=(7, "tavole"), faux=(8, "sbagliata"), large=(8, "ampia"),
             justin=(9, "Giustino"), charrues=(9, "aratri"), tardif=(9, "tarda"), dit=(10, "dice"), manuel=(10, "manuale"), nedit=(11, "non"),
             mat11=(11, "materiale"), chantier=(11, "cantiere"), mot=(12, "sola"), neutre=(12, "neutra"), abo=(13, "iscriviti"))
    X = dict(h1=["Gesù forse", "non era un", "[falegname]"], k1="Matteo 13 · Marco 6", st1="Non come lo immaginiamo",
             h2=["[Matteo] 13,55"], k2="Primo versetto", r2="Matteo 13,55 · Riveduta", q2="«Non è questi il figliuol del falegname?»",
             h3=["[Marco] 6,3"], k3="Secondo versetto", r3="Marco 6,3 · Riveduta", q3="«Non è costui il falegname, il figliuol di Maria?»",
             h4=["La parola [greca]"], k4="Dietro « falegname »", t4a="« Falegname » (traduzione)", t4b="Greco: tekton",
             h5=["[Artigiano]", "costruttore"], k5="Tekton", t5a="Un artigiano, un costruttore", t5b="Lavora un materiale",
             h6=["E il [legno]?"], k6="Ci si pensa per primo", t6a="Il legno: possibile", t6b="La parola non lo precisa", t6c="Pietra, costruzione…",
             h7=["La [traduzione]"], k7="Da dove viene l'immagine?", t7a="La traduzione ha scelto", t7b="« falegname »",
             h8=["Non [sbagliata]"], k8="Ma più ampia", t8a="Il legno: una possibilità", t8b="La parola greca: più ampia",
             h9=["Giustino [Martire]"], k9="II secolo", st9="Testimonianza tarda", t9="Aratri e gioghi",
             h10=["Ciò che il [testo] dice"], k10="E ciò che non dice", t10a="Un mestiere manuale", t10b="Quale materiale?", t10c="Quale cantiere?",
             h11=["Una sola [parola]"], k11="Una traduzione non è mai neutra", c11="Una parola può fissare un'immagine",
             end=("Iscriviti", "La Bibbia<br />[Semplice]", "Iscriviti"), chap=("I versetti", "La parola greca", "Ciò che dice il testo"))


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

ST = [(0, 0), (1, 0), (2, 0), (2, 1), (1, 1), (0, 1), (0, 2), (1, 2), (2, 2), (2, 3), (1, 3), (0, 3)]
S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11 = ST[:11]


def quote_station(S, n, line, qkey, hl, size_h, qsize, sticker_name=None):
    t = LS[line] - 0.3
    cam(t, S)
    headline(S, 300, X["h%d" % n], t + 0.1, kicker=X["k%d" % n], hl_t=hl, size=size_h)
    if sticker_name:
        sticker(S, sticker_name, 70, 1120, 150, LS[line] + 0.4, rot=-3)
    t0 = kk(qkey) - 0.2
    t1 = LS[line + 1] - 0.3
    k = kinetic_quote(S, 60, 720, X["r%d" % n], X["q%d" % n], t0, t1, width=960, size=qsize)
    fade(k, LS[line + 1] - 0.4)
    return (t0 - 0.1, t1 + 0.2)


# --- S1 : accroche
cam(0, S1)
headline(S1, 300, X["h1"], 0.0, kicker=X["k1"], hl_t=kk("peut") - 0.2, size=104)
sticker(S1, "jesus-pied", 730, 700, 200, 0.0, rot=3, instant=True)
stamp(S1, 80, 1250, X["st1"], kk("imagine") - 0.4, rot=-3, size=44)
hit(kk("peut"), 0.9)

# --- S2, S3 : les deux versets
SUP = [quote_station(S2, 2, 2, "q2", kk("mat") - 0.3, 112, 60, "livres")]
SUP.append(quote_station(S3, 3, 3, "q3", kk("marc") - 0.3, 150, 60, "livres"))

# --- S4 : le mot grec
t4 = LS[4] - 0.3
cam(t4, S4)
headline(S4, 300, X["h4"], t4 + 0.1, kicker=X["k4"], hl_t=kk("grec") - 0.3, size=104)
tag(S4, 70, 820, X["t4a"], early(LS[4] + 0.6, 4, 0.9), "", 48)
tag(S4, 70, 990, X["t4b"], kk("tekton") - 0.4, "acc", 56)
sticker(S4, "rouleau", 700, 1120, 150, LS[4] + 0.5, rot=3)

# --- S5 : artisan, bâtisseur
t5 = LS[5] - 0.3
cam(t5, S5)
headline(S5, 300, X["h5"], t5 + 0.1, kicker=X["k5"], hl_t=kk("artisan") - 0.3, size=110)
tag(S5, 70, 940, X["t5a"], kk("bat") - 0.5, "acc", 48)
tag(S5, 70, 1110, X["t5b"], kk("matl") - 0.4, "", 48)

# --- S6 : le bois ?
t6 = LS[6] - 0.3
cam(t6, S6)
headline(S6, 300, X["h6"], t6 + 0.1, kicker=X["k6"], hl_t=kk("bois") - 0.3, size=110)
tag(S6, 70, 820, X["t6a"], early(kk("bois") - 0.4, 6, 0.9), "", 48)
tag(S6, 70, 990, X["t6b"], kk("prec") - 0.5, "acc", 46)
tag(S6, 70, 1160, X["t6c"], kk("pierre") - 0.4, "", 46)

# --- S7 : la traduction
t7 = LS[7] - 0.3
cam(t7, S7)
headline(S7, 300, X["h7"], t7 + 0.1, kicker=X["k7"], hl_t=kk("trad") - 0.4, size=112)
tag(S7, 70, 820, X["t7a"], kk("planches") + 0.2, "", 48)
tag(S7, 70, 990, X["t7b"], kk("trad") - 0.2, "acc", 56)

# --- S8 : pas faux
t8 = LS[8] - 0.3
cam(t8, S8)
headline(S8, 300, X["h8"], t8 + 0.1, kicker=X["k8"], hl_t=kk("faux") - 0.3, size=130)
tag(S8, 70, 820, X["t8a"], early(kk("faux") + 0.3, 8, 1.6), "", 48)
tag(S8, 70, 990, X["t8b"], kk("large") - 0.5, "acc", 48)

# --- S9 : Justin Martyr
t9 = LS[9] - 0.3
cam(t9, S9)
headline(S9, 300, X["h9"], t9 + 0.1, kicker=X["k9"], hl_t=kk("justin") - 0.3, size=104)
sticker(S9, "scribe", 700, 620, 200, LS[9] + 0.3, rot=3)
tag(S9, 70, 1100, X["t9"], kk("charrues") - 0.4, "acc", 54)
stamp(S9, 80, 1250, X["st9"], kk("tardif") - 0.3, rot=-3, size=48)

# --- S10 : ce que le texte dit / ne dit pas
t10 = LS[10] - 0.3
cam(t10, S10)
headline(S10, 300, X["h10"], t10 + 0.1, kicker=X["k10"], hl_t=kk("dit") - 0.3, size=100)
tag(S10, 70, 820, X["t10a"], kk("manuel") - 0.4, "acc", 54)
tag(S10, 70, 990, X["t10b"], kk("mat11") - 0.4, "", 54)
tag(S10, 70, 1160, X["t10c"], kk("chantier") - 0.4, "", 54)

# --- S11 : un seul mot
t11 = LS[12] - 0.3
cam(t11, S11)
headline(S11, 300, X["h11"], t11 + 0.1, kicker=X["k11"], hl_t=kk("mot") - 0.4, size=104)
c11 = put(S11, 70, 820, X["c11"], "card", "width:940px;font-size:56px")
blur_in(c11, early(kk("neutre") - 0.6, 12, 1.6), 14)

t_end = kk("abo") - 0.6
cam(t_end, "all")

build(
    chapters=[("01", X["chap"][0], 0, LS[4]), ("02", X["chap"][1], LS[4], LS[10]), ("03", X["chap"][2], LS[10], DUR_)],
    suppress=SUP + [(kk("abo") - 0.7, DUR_)],
    endcard={"kicker": X["end"][0], "title": X["end"][1], "button": X["end"][2],
             "stickers": [("scribe", 30, 1450, 420, -4), ("jesus-pied", 800, 1480, 220, 5)]},
    endcard_t=kk("abo") - 0.1,
    music_volume=0.075,
    pulse_volume=0.05,
    retention=True,
)
print("MANQUES:", MANQUES)
