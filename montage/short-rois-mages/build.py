"""Short « Les trois rois mages » (actualité n° 11) — style 02, 9:16.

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
THEME = {"brand": BRAND, "title": BRAND + " - Rois mages - style 02", "lang": LANG,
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
    K = dict(hook=(1, "trois"), v2=(2, "verset"), q2=(2, "Jésus"), mag3=(3, "magoi"), roi3=(3, "rois"), nb4=(4, "nombre"),
             v5=(5, "Verset"), q5=(5, "Ils"), pres6=(6, "présents"), pers6=(6, "personnes"),
             maison7=(7, "maison"), etable7=(7, "étable"), enf7=(7, "enfant"), nne7=(7, "nouveau-né"), deux8=(8, "deux"), her8=(8, "Hérode"),
             dedu9=(9, "déduction"), trad10=(10, "tradition"), mel10=(10, "Melchior"), dit11=(11, "dit"), etoile11=(11, "étoile"), pres11=(11, "présents"),
             pas12=(12, "pas"), nbr12=(12, "nombre"), roi12=(12, "roi"), noms12=(12, "noms"), crech13=(13, "crèche"), abo=(14, "Abonne-toi"))
    X = dict(h1=["Les « trois", "[rois] mages » ?"], k1="Ce que dit le texte", st1="Pas dans le texte",
             h2=["[Matthieu] 2.1"], k2="Premier passage", r2="Matthieu 2.1 · Louis Segond 1910", q2="« Jésus étant né à Bethléhem en Judée, au temps du roi Hérode, voici des mages d'Orient arrivèrent à Jérusalem… »",
             h3=["Des [mages],", "pas des rois"], k3="Le mot grec : magoi", t3a="Des savants d'Orient", t3b="Liés aux astres",
             h4=["Combien ?", "[Aucun] nombre"], k4="Dans Matthieu 2", t4a="Le texte ne le dit pas",
             h5=["Matthieu [2.11]"], k5="Les présents", r5="Matthieu 2.11 · Louis Segond 1910", q5="« Ils entrèrent dans la maison, virent le petit enfant avec Marie, sa mère, se prosternèrent et l'adorèrent ; ils ouvrirent ensuite leurs trésors, et lui offrirent en présent de l'or, de l'encens et de la myrrhe. »",
             h6=["Trois [présents]"], k6="Pas trois personnages", t6a="L'or", t6b="L'encens", t6c="La myrrhe",
             h7=["Dans la [maison]"], k7="Pas dans l'étable", t7a="« La maison »", t7b="« Le petit enfant »",
             h8=["Deux ans", "et [au-dessous]"], k8="Hérode", t8a="Les enfants visés", st8="Déduction",
             h9=["La [tradition]"], k9="Venue plus tard", st9="Tradition", t9a="Des rois", t9b="Melchior, Balthazar, Gaspard",
             h10=["Ce que le texte", "[dit]"], k10="Matthieu 2", t10a="Des mages d'Orient", t10b="Une étoile", t10c="Trois présents",
             h11=["Ce qu'il", "[ne dit pas]"], k11="Le silence du texte", t11a="Leur nombre", t11b="Leur titre de roi", t11c="Leurs noms",
             h12=["Texte et", "[tradition]"], k12="La crèche", t12a="Ce que dit le texte", t12b="Ce que dit la tradition",
             end=("Abonne-toi", "La Bible<br />[Simple]", "S'abonner"), chap=("Les mages", "Les présents et la visite", "Texte et tradition"))
elif LANG == "en":
    K = dict(hook=(1, "three"), v2=(2, "verse"), q2=(2, "Now"), mag3=(3, "magoi"), roi3=(3, "kings"), nb4=(4, "number"),
             v5=(5, "Verse"), q5=(5, "They"), pres6=(6, "gifts"), pers6=(6, "people"),
             maison7=(7, "house"), etable7=(7, "stable"), enf7=(7, "child"), nne7=(7, "newborn"), deux8=(8, "two"), her8=(8, "Herod"),
             dedu9=(9, "deduction"), trad10=(10, "tradition"), mel10=(10, "Melchior"), dit11=(11, "says"), etoile11=(11, "star"), pres11=(11, "gifts"),
             pas12=(12, "doesn't"), nbr12=(12, "number"), roi12=(12, "king"), noms12=(12, "names"), crech13=(13, "nativity"), abo=(14, "Subscribe"))
    X = dict(h1=["The “three", "[kings]” ?"], k1="What the text says", st1="Not in the text",
             h2=["[Matthew] 2:1"], k2="First passage", r2="Matthew 2:1 · World English Bible", q2="“Now when Jesus was born in Bethlehem of Judea in the days of King Herod, behold, wise men from the east came to Jerusalem…”",
             h3=["[Wise men],", "not kings"], k3="The Greek word: magoi", t3a="Scholars from the East", t3b="Linked to the stars",
             h4=["How many?", "[No] number"], k4="In Matthew 2", t4a="The text doesn't say",
             h5=["Matthew [2:11]"], k5="The gifts", r5="Matthew 2:11 · World English Bible", q5="“They came into the house and saw the young child with Mary, his mother, and they fell down and worshiped him. Opening their treasures, they offered to him gifts: gold, frankincense, and myrrh.”",
             h6=["Three [gifts]"], k6="Not three persons", t6a="Gold", t6b="Frankincense", t6c="Myrrh",
             h7=["In the [house]"], k7="Not in a stable", t7a="“The house”", t7b="“The young child”",
             h8=["Two years", "and [under]"], k8="Herod", t8a="The children targeted", st8="Deduction",
             h9=["The [tradition]"], k9="Came later", st9="Tradition", t9a="Kings", t9b="Melchior, Balthazar, Caspar",
             h10=["What the text", "[says]"], k10="Matthew 2", t10a="Wise men from the East", t10b="A star", t10c="Three gifts",
             h11=["What it", "[doesn't say]"], k11="The text's silence", t11a="Their number", t11b="Their title of king", t11c="Their names",
             h12=["Text and", "[tradition]"], k12="The nativity scene", t12a="What the text says", t12b="What tradition says",
             end=("Subscribe", "Faith<br />[Engineering]", "Subscribe"), chap=("The wise men", "The gifts and the visit", "Text and tradition"))
else:
    K = dict(hook=(1, "tre"), v2=(2, "versetto"), q2=(2, "Or"), mag3=(3, "magoi"), roi3=(3, "re"), nb4=(4, "numero"),
             v5=(5, "Versetto"), q5=(5, "Ed"), pres6=(6, "doni"), pers6=(6, "persone"),
             maison7=(7, "casa"), etable7=(7, "stalla"), enf7=(7, "fanciullino"), nne7=(7, "neonato"), deux8=(8, "due"), her8=(8, "Erode"),
             dedu9=(9, "deduzione"), trad10=(10, "tradizione"), mel10=(10, "Melchiorre"), dit11=(11, "dice"), etoile11=(11, "stella"), pres11=(11, "doni"),
             pas12=(12, "non"), nbr12=(12, "numero"), roi12=(12, "re"), noms12=(12, "nomi"), crech13=(13, "presepe"), abo=(14, "Iscriviti"))
    X = dict(h1=["I « tre", "[re] magi » ?"], k1="Cosa dice il testo", st1="Non nel testo",
             h2=["[Matteo] 2,1"], k2="Primo passo", r2="Matteo 2,1 · Riveduta", q2="« Or essendo Gesù nato in Betleem di Giudea, ai dì del re Erode, ecco dei magi d'Oriente arrivarono in Gerusalemme… »",
             h3=["[Magi],", "non re"], k3="La parola greca: magoi", t3a="Dotti d'Oriente", t3b="Legati agli astri",
             h4=["Quanti?", "[Nessun] numero"], k4="In Matteo 2", t4a="Il testo non lo dice",
             h5=["Matteo [2,11]"], k5="I doni", r5="Matteo 2,11 · Riveduta", q5="« Ed entrati nella casa, videro il fanciullino con Maria sua madre; e prostratisi, lo adorarono; ed aperti i loro tesori, gli offrirono dei doni: oro, incenso e mirra. »",
             h6=["Tre [doni]"], k6="Non tre persone", t6a="Oro", t6b="Incenso", t6c="Mirra",
             h7=["Nella [casa]"], k7="Non nella stalla", t7a="« La casa »", t7b="« Il fanciullino »",
             h8=["Due anni", "e [meno]"], k8="Erode", t8a="I bambini colpiti", st8="Deduzione",
             h9=["La [tradizione]"], k9="Arrivata più tardi", st9="Tradizione", t9a="Dei re", t9b="Melchiorre, Baldassarre, Gaspare",
             h10=["Ciò che il testo", "[dice]"], k10="Matteo 2", t10a="Magi d'Oriente", t10b="Una stella", t10c="Tre doni",
             h11=["Ciò che", "[non dice]"], k11="Il silenzio del testo", t11a="Il loro numero", t11b="Il loro titolo di re", t11c="I loro nomi",
             h12=["Testo e", "[tradizione]"], k12="Il presepe", t12a="Ciò che dice il testo", t12b="Ciò che dice la tradizione",
             end=("Iscriviti", "La Bibbia<br />[Semplice]", "Iscriviti"), chap=("I magi", "I doni e la visita", "Testo e tradizione"))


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
S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12 = ST


def quote_station(S, n, line, qkey, hl, size_h, qsize, sticker_name=None, t_stop=None, t_start=None):
    t = LS[line] - 0.3
    cam(t, S)
    headline(S, 300, X["h%d" % n], t + 0.1, kicker=X["k%d" % n], hl_t=hl, size=size_h)
    if sticker_name:
        sticker(S, sticker_name, 70, 1120, 150, LS[line] + 0.4, rot=-3)
    t0 = (kk(qkey) - 0.2) if t_start is None else t_start
    t1 = (LS[line + 1] - 0.3) if t_stop is None else t_stop
    k = kinetic_quote(S, 60, 720, X["r%d" % n], X["q%d" % n], t0, t1, width=960, size=qsize)
    fade(k, t1 - 0.1)
    return (t0 - 0.1, t1 + 0.2)


# --- S1 : accroche
cam(0, S1)
headline(S1, 300, X["h1"], 0.0, kicker=X["k1"], hl_t=kk("hook") - 0.3, size=130)
sticker(S1, "veilleur", 740, 860, 220, 0.0, rot=-3, instant=True)
stamp(S1, 120, 1230, X["st1"], early(kk("hook") + 1.6, 1, 4.0), rot=-3, size=54)
hit(kk("hook"), 0.9)

# --- S2 : Matthieu 2.1 (ligne 2)
SUP = [quote_station(S2, 2, 2, "q2", kk("v2") - 0.1, 118, 54, "scribe")]

# --- S3 : des mages, pas des rois (ligne 3)
t3 = LS[3] - 0.3
cam(t3, S3)
headline(S3, 300, X["h3"], t3 + 0.1, kicker=X["k3"], hl_t=kk("roi3") - 0.4, size=118)
sticker(S3, "veilleur", 800, 640, 170, LS[3] + 0.3, rot=3)
tag(S3, 70, 860, X["t3a"], kk("mag3") + 0.2, "", 54)
tag(S3, 70, 1030, X["t3b"], early(kk("mag3") + 2.2, 3, 5.0), "acc", 54)

# --- S4 : aucun nombre (ligne 4)
t4 = LS[4] - 0.3
cam(t4, S4)
headline(S4, 300, X["h4"], t4 + 0.1, kicker=X["k4"], hl_t=kk("nb4") - 0.3, size=118)
tag(S4, 70, 860, X["t4a"], kk("nb4") + 0.1, "acc", 56)

# --- S5 : Matthieu 2.11 (ligne 5)
if LANG == "fr":
    # la voix française ne lit pas le verset 11 : la citation reste affichée pendant les lignes 5 et 6
    SUP.append(quote_station(S5, 5, 5, "q5", kk("v5") - 0.1, 118, 40, "livres", t_stop=LS[7] - 0.3, t_start=kk("v5") + 0.3))
else:
    SUP.append(quote_station(S5, 5, 5, "q5", kk("v5") - 0.1, 118, 40, "livres"))

# --- S6 : trois présents (ligne 6)
if LANG != "fr":
    t6 = LS[6] - 0.3
    cam(t6, S6)
    headline(S6, 300, X["h6"], t6 + 0.1, kicker=X["k6"], hl_t=kk("pres6") - 0.3, size=130)
    tag(S6, 70, 860, X["t6a"], kk("pres6") + 0.2, "", 56)
    tag(S6, 70, 1030, X["t6b"], early(kk("pres6") + 0.9, 6, 2.0), "", 56)
    tag(S6, 70, 1200, X["t6c"], kk("pers6") - 0.5, "acc", 56)

# --- S7 : la maison, le petit enfant (ligne 7)
t7 = LS[7] - 0.3
cam(t7, S7)
headline(S7, 300, X["h7"], t7 + 0.1, kicker=X["k7"], hl_t=kk("maison7") - 0.3, size=130)
sticker(S7, "porte-ville", 800, 640, 170, LS[7] + 0.3, rot=3)
tag(S7, 70, 860, X["t7a"], kk("maison7") - 0.1, "", 56)
tag(S7, 70, 1030, X["t7b"], kk("enf7") - 0.3, "acc", 56)

# --- S8 : Hérode, deux ans (lignes 8-9)
t8 = LS[8] - 0.3
cam(t8, S8)
headline(S8, 300, X["h8"], t8 + 0.1, kicker=X["k8"], hl_t=kk("deux8") - 0.3, size=118)
sticker(S8, "soldat", 800, 640, 170, LS[8] + 0.3, rot=3)
tag(S8, 70, 860, X["t8a"], kk("her8") - 0.1, "", 54)
stamp(S8, 120, 1100, X["st8"], early(kk("dedu9") - 0.3, 9, 3.0), rot=-3, size=60)

# --- S9 : la tradition (ligne 10)
t9 = LS[10] - 0.3
cam(t9, S9)
headline(S9, 300, X["h9"], t9 + 0.1, kicker=X["k9"], hl_t=kk("trad10") - 0.3, size=118)
stamp(S9, 120, 880, X["st9"], early(kk("trad10") + 0.3, 10, 2.0), rot=-3, size=54)
tag(S9, 70, 1060, X["t9a"], early(kk("mel10") - 1.4, 10, 3.0), "", 54)
tag(S9, 70, 1230, X["t9b"], kk("mel10") - 0.3, "acc", 50)

# --- S10 : ce que le texte dit (ligne 11)
t10 = LS[11] - 0.3
cam(t10, S10)
headline(S10, 300, X["h10"], t10 + 0.1, kicker=X["k10"], hl_t=kk("dit11") - 0.3, size=104)
tag(S10, 70, 860, X["t10a"], early(kk("dit11") + 0.8, 11, 1.8), "", 54)
tag(S10, 70, 1030, X["t10b"], kk("etoile11") - 0.4, "", 54)
tag(S10, 70, 1200, X["t10c"], kk("pres11") - 0.4, "acc", 54)

# --- S11 : ce qu'il ne dit pas (ligne 12)
t11 = LS[12] - 0.3
cam(t11, S11)
headline(S11, 300, X["h11"], t11 + 0.1, kicker=X["k11"], hl_t=kk("pas12") - 0.3, size=104)
tag(S11, 70, 860, X["t11a"], kk("nbr12") - 0.3, "", 54)
tag(S11, 70, 1030, X["t11b"], kk("roi12") - 0.4, "", 54)
tag(S11, 70, 1200, X["t11c"], kk("noms12") - 0.4, "acc", 54)

# --- S12 : texte et tradition (lignes 13-14)
t12 = LS[13] - 0.3
cam(t12, S12)
headline(S12, 300, X["h12"], t12 + 0.1, kicker=X["k12"], hl_t=kk("crech13") - 0.3, size=118)
tag(S12, 70, 860, X["t12a"], early(kk("crech13") + 0.8, 13, 2.0), "", 54)
tag(S12, 70, 1030, X["t12b"], early(kk("crech13") + 2.6, 13, 4.5), "acc", 54)

t_end = kk("abo") - 0.6
cam(t_end, "all")

build(
    chapters=[("01", X["chap"][0], 0, LS[5]), ("02", X["chap"][1], LS[5], LS[10]), ("03", X["chap"][2], LS[10], DUR_)],
    suppress=SUP + [(kk("abo") - 0.7, DUR_)],
    endcard={"kicker": X["end"][0], "title": X["end"][1], "button": X["end"][2],
             "stickers": [("jesus-portrait", 30, 1450, 420, -4), ("veilleur", 800, 1480, 220, 5)]},
    endcard_t=kk("abo") - 0.1,
    music_volume=0.075,
    pulse_volume=0.05,
    retention=True,
)
print("MANQUES:", MANQUES)
