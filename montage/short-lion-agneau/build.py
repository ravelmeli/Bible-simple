"""Short « Le lion et l'agneau (n° 50) » (n° 50) — style 02, 9:16.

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
THEME = {"brand": BRAND, "title": BRAND + " - Lion et agneau - style 02", "lang": LANG,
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
    K = dict(hook=(1, "Bible"), v2=(2, "verset"), loup3=(3, "loup"), pan3=(3, "panthère"), v4=(4, "Verset"), paille5=(5, "paille"), rac5=(5, "raccourci"),
             rej6=(6, "rejeton"), just6=(6, "justice"), mess7=(7, "messianique"), v8=(8, "Verset"), e9=(9, "65"), l9=(9, "loup"), p9=(9, "paîtront"),
             dit10=(10, "dit"), pan10=(10, "panthère"), paille10=(10, "paille"), nd11=(11, "pas"), lion11=(11, "lion"), paix12=(12, "paix"), viol12=(12, "violence"),
             lire13=(13, "lisant"), abo=(14, "Abonne-toi"))
    X = dict(h1=["Le lion avec", "[l'agneau] ?"], k1="Cette phrase", st1="Pas dans le texte",
             h2=["Ésaïe [11.6]"], k2="Le verset", r2="Ésaïe 11.6 · Louis Segond 1910", q2="« Le loup habitera avec l'agneau, Et la panthère se couchera avec le chevreau ; Le veau, le lionceau, et le bétail qu'on engraisse, seront ensemble, Et un petit enfant les conduira. »",
             h3=["Le [loup]", "et l'agneau"], k3="Regarde bien", t3a="Loup + agneau", t3b="Panthère + chevreau",
             h4=["Ésaïe [11.7]"], k4="Le verset suivant", r4="Ésaïe 11.7 · Louis Segond 1910", q4="« La vache et l'ourse auront un même pâturage, Leurs petits un même gîte ; Et le lion, comme le bœuf, mangera de la paille. »",
             h5=["Le lion mange", "de la [paille]"], k5="Ce que dit le texte", t5a="Pas couché avec l'agneau", st5="Un raccourci",
             h6=["Le [rejeton]", "d'Isaï"], k6="Ésaïe 11.1", t6a="Un règne de justice",
             h7=["Une paix", "[messianique]"], k7="Une lecture", t7a="Juifs et chrétiens",
             h8=["Ésaïe [11.9]"], k8="Une image poétique", r8="Ésaïe 11.9 · Louis Segond 1910", q8="« Il ne se fera ni tort ni dommage Sur toute ma montagne sainte ; Car la terre sera remplie de la connaissance de l'Éternel, Comme le fond de la mer par les eaux qui le couvrent. »",
             h9=["Ésaïe [65.25]"], k9="L'image revient", t9a="Le loup et l'agneau", t9b="Paîtront ensemble",
             h10=["Ce que le", "texte [dit]"], k10="Ésaïe 11", t10a="Loup et agneau", t10b="Panthère et chevreau", t10c="Lion et paille",
             h11=["Ce qu'il", "[ne dit pas]"], k11="Le raccourci", t11a="Lion et agneau couchés", st11="Absent du texte",
             h12=["La [paix]", "promise"], k12="Le sens général", t12a="Fin de la violence", t12b="Lire le texte",
             end=("Abonne-toi", "La Bible<br />[Simple]", "S'abonner"), chap=("Le verset", "Le sens", "Texte et raccourci"))
elif LANG == "en":
    K = dict(hook=(1, "Bible"), v2=(2, "verse"), q2s=(2, "wolf"), loup3=(3, "wolf"), pan3=(3, "leopard"), v4=(4, "Verse"), paille5=(5, "straw"), rac5=(5, "shortcut"),
             rej6=(6, "shoot"), just6=(6, "justice"), mess7=(7, "messianic"), v8=(8, "Verse"), e9=(9, "65"), l9=(9, "wolf"), p9=(9, "feeding"),
             dit10=(10, "says"), pan10=(10, "leopard"), paille10=(10, "straw"), nd11=(11, "doesn't"), lion11=(11, "lion"), paix12=(12, "peace"), viol12=(12, "violence"),
             lire13=(13, "reading"), abo=(14, "Subscribe"))
    X = dict(h1=["The lion with", "[the lamb] ?"], k1="This phrase", st1="Not in the text",
             h2=["Isaiah [11:6]"], k2="The verse", r2="Isaiah 11:6 · World English Bible", q2="“The wolf will live with the lamb, and the leopard will lie down with the young goat; the calf, the young lion, and the fattened calf together; and a little child will lead them.”",
             h3=["The [wolf]", "and the lamb"], k3="Look closely", t3a="Wolf + lamb", t3b="Leopard + young goat",
             h4=["Isaiah [11:7]"], k4="The next verse", r4="Isaiah 11:7 · World English Bible", q4="“The cow and the bear will graze. Their young ones will lie down together. The lion will eat straw like the ox.”",
             h5=["The lion eats", "[straw]"], k5="What the text says", t5a="Not lying with the lamb", st5="A shortcut",
             h6=["The [shoot]", "from Jesse"], k6="Isaiah 11:1", t6a="A reign of justice",
             h7=["A [messianic]", "peace"], k7="One reading", t7a="Jews and Christians",
             h8=["Isaiah [11:9]"], k8="A poetic image", r8="Isaiah 11:9 · World English Bible", q8="“They will not hurt nor destroy in all my holy mountain; for the earth will be full of the knowledge of Yahweh, as the waters cover the sea.”",
             h9=["Isaiah [65:25]"], k9="The image returns", t9a="The wolf and the lamb", t9b="Feeding together",
             h10=["What the", "text [says]"], k10="Isaiah 11", t10a="Wolf and lamb", t10b="Leopard and young goat", t10c="Lion and straw",
             h11=["What it", "[doesn't say]"], k11="The shortcut", t11a="Lion and lamb lying down", st11="Absent from the text",
             h12=["The promised", "[peace]"], k12="The general meaning", t12a="The end of violence", t12b="Read the text",
             end=("Subscribe", "Faith<br />[Engineering]", "Subscribe"), chap=("The verse", "The meaning", "Text and shortcut"))
else:
    K = dict(hook=(1, "Bibbia"), v2=(2, "versetto"), q2s=(2, "lupo"), loup3=(3, "lupo"), pan3=(3, "leopardo"), v4=(4, "Versetto"), paille5=(5, "paglia"), rac5=(5, "scorciatoia"),
             rej6=(6, "rampollo"), just6=(6, "giustizia"), mess7=(7, "messianico"), v8=(8, "Versetto"), e9=(9, "65"), l9=(9, "lupo"), p9=(9, "pasceranno"),
             dit10=(10, "dice"), pan10=(10, "leopardo"), paille10=(10, "paglia"), nd11=(11, "non"), lion11=(11, "leone"), paix12=(12, "pace"), viol12=(12, "violenza"),
             lire13=(13, "leggendo"), abo=(14, "Iscriviti"))
    X = dict(h1=["Il leone con", "[l'agnello] ?"], k1="Questa frase", st1="Non nel testo",
             h2=["Isaia [11,6]"], k2="Il versetto", r2="Isaia 11,6 · Riveduta", q2="« Il lupo abiterà con l'agnello, e il leopardo giacerà col capretto, il vitello, il giovin leone e il bestiame ingrassato staranno assieme, e un bambino li condurrà. »",
             h3=["Il [lupo]", "e l'agnello"], k3="Guarda bene", t3a="Lupo + agnello", t3b="Leopardo + capretto",
             h4=["Isaia [11,7]"], k4="Il versetto seguente", r4="Isaia 11,7 · Riveduta", q4="« La vacca pascolerà con l'orsa, i loro piccini giaceranno assieme, e il leone mangerà lo strame come il bue. »",
             h5=["Il leone mangia", "[paglia]"], k5="Ciò che dice il testo", t5a="Non coricato con l'agnello", st5="Una scorciatoia",
             h6=["Il [rampollo]", "di Isai"], k6="Isaia 11,1", t6a="Un regno di giustizia",
             h7=["Una pace", "[messianica]"], k7="Una lettura", t7a="Ebrei e cristiani",
             h8=["Isaia [11,9]"], k8="Un'immagine poetica", r8="Isaia 11,9 · Riveduta", q8="« Non si farà né male né guasto su tutto il mio monte santo, poiché la terra sarà ripiena della conoscenza dell'Eterno, come il fondo del mare dall'acque che lo coprono. »",
             h9=["Isaia [65,25]"], k9="L'immagine ritorna", t9a="Il lupo e l'agnello", t9b="Pasceranno assieme",
             h10=["Ciò che il", "testo [dice]"], k10="Isaia 11", t10a="Lupo e agnello", t10b="Leopardo e capretto", t10c="Leone e paglia",
             h11=["Ciò che", "[non dice]"], k11="La scorciatoia", t11a="Leone e agnello coricati", st11="Assente dal testo",
             h12=["La [pace]", "promessa"], k12="Il senso generale", t12a="Fine della violenza", t12b="Leggere il testo",
             end=("Iscriviti", "La Bibbia<br />[Semplice]", "Iscriviti"), chap=("Il versetto", "Il senso", "Testo e scorciatoia"))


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
headline(S1, 300, X["h1"], 0.0, kicker=X["k1"], hl_t=kk("hook") - 1.4, size=118)
sticker(S1, "rouleau", 740, 860, 220, 0.0, rot=-3, instant=True)
stamp(S1, 120, 1230, X["st1"], early(kk("hook") + 0.4, 1, 3.0), rot=-3, size=54)
hit(kk("hook") - 0.9, 0.9)

# --- S2 : Ésaïe 11.6 (ligne 2)
t2s = (kk("v2") + 0.5) if LANG == "fr" else (kk("q2s") - 0.3)
SUP = [quote_station(S2, 2, 2, kk("v2") - 0.1, 118, 40, "scribe", t2s)]

# --- S3 : loup et agneau (ligne 3)
t3 = LS[3] - 0.3
cam(t3, S3)
headline(S3, 300, X["h3"], t3 + 0.1, kicker=X["k3"], hl_t=kk("loup3") - 0.3, size=130)
tag(S3, 70, 860, X["t3a"], kk("loup3") + 0.1, "", 56)
tag(S3, 70, 1030, X["t3b"], kk("pan3") - 0.1, "acc", 56)

# --- S4 : Ésaïe 11.7 (ligne 4)
SUP.append(quote_station(S4, 4, 4, kk("v4") - 0.1, 118, 48, "livres", kk("v4") + 0.7))

# --- S5 : le lion mange de la paille (ligne 5)
t5 = LS[5] - 0.3
cam(t5, S5)
headline(S5, 300, X["h5"], t5 + 0.1, kicker=X["k5"], hl_t=kk("paille5") - 1.2, size=118)
tag(S5, 70, 860, X["t5a"], early(kk("paille5") + 0.3, 5, 3.0), "", 52)
stamp(S5, 120, 1080, X["st5"], kk("rac5") - 0.1, rot=-3, size=60)

# --- S6 : le rejeton d'Isaï (ligne 6)
t6 = LS[6] - 0.3
cam(t6, S6)
headline(S6, 300, X["h6"], t6 + 0.1, kicker=X["k6"], hl_t=kk("rej6") - 0.3, size=130)
sticker(S6, "ancien", 800, 640, 170, LS[6] + 0.3, rot=3)
tag(S6, 70, 860, X["t6a"], kk("just6") - 0.2, "acc", 56)

# --- S7 : paix messianique (ligne 7)
t7 = LS[7] - 0.3
cam(t7, S7)
headline(S7, 300, X["h7"], t7 + 0.1, kicker=X["k7"], hl_t=kk("mess7") - 0.4, size=118)
tag(S7, 70, 860, X["t7a"], LS[7] + 0.4, "", 56)

# --- S8 : Ésaïe 11.9 (ligne 8)
SUP.append(quote_station(S8, 8, 8, kk("v8") - 0.1, 118, 44, "rouleau", kk("v8") + 0.7))

# --- S9 : Ésaïe 65.25 (ligne 9)
t9 = LS[9] - 0.3
cam(t9, S9)
headline(S9, 300, X["h9"], t9 + 0.1, kicker=X["k9"], hl_t=kk("e9") - 0.4, size=118)
sticker(S9, "veilleur", 800, 640, 170, LS[9] + 0.3, rot=3)
tag(S9, 70, 860, X["t9a"], kk("l9") - 0.1, "", 54)
tag(S9, 70, 1030, X["t9b"], kk("p9") - 0.2, "acc", 54)

# --- S10 : ce que le texte dit (ligne 10)
t10 = LS[10] - 0.3
cam(t10, S10)
headline(S10, 300, X["h10"], t10 + 0.1, kicker=X["k10"], hl_t=kk("dit10") - 0.3, size=110)
tag(S10, 70, 860, X["t10a"], early(kk("dit10") + 0.6, 10, 1.6), "", 54)
tag(S10, 70, 1030, X["t10b"], kk("pan10") - 0.2, "", 54)
tag(S10, 70, 1200, X["t10c"], kk("paille10") - 0.3, "acc", 54)

# --- S11 : ce qu'il ne dit pas (ligne 11)
t11 = LS[11] - 0.3
cam(t11, S11)
headline(S11, 300, X["h11"], t11 + 0.1, kicker=X["k11"], hl_t=kk("nd11") - 0.4, size=110)
tag(S11, 70, 860, X["t11a"], kk("lion11") - 0.1, "", 52)
stamp(S11, 120, 1080, X["st11"], early(kk("lion11") + 1.0, 11, 3.0), rot=-3, size=58)

# --- S12 : la paix promise (lignes 12-13)
t12 = LS[12] - 0.3
cam(t12, S12)
headline(S12, 300, X["h12"], t12 + 0.1, kicker=X["k12"], hl_t=kk("paix12") - 0.4, size=130)
tag(S12, 70, 860, X["t12a"], early(kk("viol12") - 0.2, 12, 0.9), "", 54)
tag(S12, 70, 1030, X["t12b"], kk("lire13") - 0.4, "acc", 54)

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
