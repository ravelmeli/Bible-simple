"""Short « « Qui ne travaille pas ne mange pas » (actualité n° 14) » (n° 50) — style 02, 9:16.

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
THEME = {"brand": BRAND, "title": BRAND + " - Ne mange pas - style 02", "lang": LANG,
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
    K = dict(hook=(1, "travaille"), q2s=(2, "1910"), veut3=(3, "veut"), trouver3=(3, "trouver"), v4=(4, "Verset"), thes5=(5, "Thessalonique"), cert5=(5, "certains"),
             v6=(6, "Verset"), v7=(7, "verset"), pourq8=(8, "Pourquoi"), hyp8=(8, "hypothèse"), dit9=(9, "dit"), pain9=(9, "pain"), nd10=(10, "pas"), emploi10=(10, "emploi"),
             ctx11=(11, "contexte"), cit12=(12, "citer"), lire13=(13, "Lire"), abo=(14, "Abonne-toi"))
    X = dict(h1=["Qui ne travaille pas", "[ne mange pas]"], k1="Dans la Bible ?", st1="Un raccourci",
             h2=["2 Thess. [3.10]"], k2="Le verset", r2="2 Thessaloniciens 3.10 · Louis Segond 1910", q2="« Car, lorsque nous étions chez vous, nous vous disions expressément : Si quelqu'un ne veut pas travailler, qu'il ne mange pas non plus. »",
             h3=["« Ne [veut] pas »"], k3="Regarde bien", t3a="« Ne veut pas travailler »", t3b="Pas : « n'en trouve pas »",
             h4=["2 Thess. [3.11]"], k4="Le contexte", r4="2 Thessaloniciens 3.11 · Louis Segond 1910", q4="« Nous apprenons, cependant, qu'il y en a parmi vous quelques-uns qui vivent dans le désordre, qui ne travaillent pas, mais qui s'occupent de futilités. »",
             h5=["[Thessalonique]"], k5="Certains membres", t5a="Quelques-uns",
             h6=["2 Thess. [3.8]"], k6="L'exemple de Paul", r6="2 Thessaloniciens 3.8 · Louis Segond 1910", q6="« Nous n'avons mangé gratuitement le pain de personne ; mais, dans le travail et dans la peine, nous avons été nuit et jour à l'œuvre, pour n'être à charge à aucun de vous. »",
             h7=["2 Thess. [3.12]"], k7="La consigne", r7="2 Thessaloniciens 3.12 · Louis Segond 1910", q7="« Nous invitons ces gens-là, et nous les exhortons par le Seigneur Jésus-Christ, à manger leur propre pain, en travaillant paisiblement. »",
             h8=["Pourquoi ?"], k8="Le texte ne le dit pas", st8="Hypothèse", t8a="Le retour du Christ ?",
             h9=["Ce que le", "texte [dit]"], k9="2 Thessaloniciens 3", t9a="Le désordre, pas de travail", t9b="Manger son propre pain",
             h10=["Ce qu'il", "[ne dit pas]"], k10="Le texte", t10a="Ceux qui cherchent", st10="Rien sur le chômage",
             h11=["Hors", "[contexte]"], k11="Le risque", t11a="Le verset et ses voisins",
             h12=["[Lire]", "puis citer"], k12="Notre méthode", t12a="Le texte d'abord",
             end=("Abonne-toi", "La Bible<br />[Simple]", "S'abonner"), chap=("Le verset", "Le contexte", "Texte et usage"))
elif LANG == "en":
    K = dict(hook=(1, "work"), q2s=(2, "Bible"), veut3=(3, "not"), trouver3=(3, "find"), v4=(4, "Verse"), thes5=(5, "Thessalonica"), cert5=(5, "some"),
             v6=(6, "Verse"), v7=(7, "verse"), pourq8=(8, "Why"), hyp8=(8, "hypothesis"), dit9=(9, "says"), pain9=(9, "bread"), nd10=(10, "doesn't"), emploi10=(10, "job"),
             ctx11=(11, "context"), cit12=(12, "quoting"), lire13=(13, "Reading"), abo=(14, "Subscribe"))
    X = dict(h1=["If you don't work,", "[you don't eat]"], k1="In the Bible?", st1="A shortcut",
             h2=["2 Thess. [3:10]"], k2="The verse", r2="2 Thessalonians 3:10 · World English Bible", q2="“For even when we were with you, we commanded you this: ‘If anyone will not work, neither let him eat.’”",
             h3=["“Will [not] work”"], k3="Look closely", t3a="“Will not work”", t3b="Not: “can't find any”",
             h4=["2 Thess. [3:11]"], k4="The context", r4="2 Thessalonians 3:11 · World English Bible", q4="“For we hear of some who walk among you in rebellion, who don't work at all, but are busybodies.”",
             h5=["[Thessalonica]"], k5="Some members", t5a="Some of them",
             h6=["2 Thess. [3:8]"], k6="Paul's example", r6="2 Thessalonians 3:8 · World English Bible", q6="“Neither did we eat bread from anyone's hand without paying for it, but in labor and travail worked night and day, that we might not burden any of you.”",
             h7=["2 Thess. [3:12]"], k7="The instruction", r7="2 Thessalonians 3:12 · World English Bible", q7="“Now those who are that way, we command and exhort in the Lord Jesus Christ, that with quietness they work, and eat their own bread.”",
             h8=["Why?"], k8="The text doesn't say", st8="Hypothesis", t8a="Christ's return?",
             h9=["What the", "text [says]"], k9="2 Thessalonians 3", t9a="Disorder, no work", t9b="Eat their own bread",
             h10=["What it", "[doesn't say]"], k10="The text", t10a="Those looking for work", st10="Nothing on unemployment",
             h11=["Out of", "[context]"], k11="The risk", t11a="The verse and its neighbors",
             h12=["[Read]", "then quote"], k12="Our method", t12a="The text first",
             end=("Subscribe", "Faith<br />[Engineering]", "Subscribe"), chap=("The verse", "The context", "Text and use"))
else:
    K = dict(hook=(1, "lavora"), q2s=(2, "Luzzi"), veut3=(3, "vuol"), trouver3=(3, "trovarlo"), v4=(4, "Versetto"), thes5=(5, "Tessalonica"), cert5=(5, "alcuni"),
             v6=(6, "Versetto"), v7=(7, "versetto"), pourq8=(8, "Perché"), hyp8=(8, "ipotesi"), dit9=(9, "dice"), pain9=(9, "pane"), nd10=(10, "non"), emploi10=(10, "impiego"),
             ctx11=(11, "contesto"), cit12=(12, "citare"), lire13=(13, "Leggere"), abo=(14, "Iscriviti"))
    X = dict(h1=["Chi non lavora", "[non mangia]"], k1="Nella Bibbia?", st1="Una scorciatoia",
             h2=["2 Tess. [3,10]"], k2="Il versetto", r2="2 Tessalonicesi 3,10 · Riveduta", q2="« E invero quand'eravamo con voi, vi comandavamo questo: che se alcuno non vuol lavorare, neppure deve mangiare. »",
             h3=["« Non [vuol] »"], k3="Guarda bene", t3a="« Non vuol lavorare »", t3b="Non: « non lo trova »",
             h4=["2 Tess. [3,11]"], k4="Il contesto", r4="2 Tessalonicesi 3,11 · Riveduta", q4="« Perché sentiamo che alcuni si conducono fra voi disordinatamente, non lavorando affatto, ma affaccendandosi in cose vane. »",
             h5=["[Tessalonica]"], k5="Alcuni membri", t5a="Alcuni di loro",
             h6=["2 Tess. [3,8]"], k6="L'esempio di Paolo", r6="2 Tessalonicesi 3,8 · Riveduta", q6="« né abbiam mangiato gratuitamente il pane d'alcuno, ma con fatica e con pena abbiam lavorato notte e giorno per non esser d'aggravio ad alcun di voi. »",
             h7=["2 Tess. [3,12]"], k7="La consegna", r7="2 Tessalonicesi 3,12 · Riveduta", q7="« A quei tali noi ordiniamo e li esortiamo nel Signor Gesù Cristo che mangino il loro proprio pane, quietamente lavorando. »",
             h8=["Perché?"], k8="Il testo non lo dice", st8="Ipotesi", t8a="Il ritorno di Cristo?",
             h9=["Ciò che il", "testo [dice]"], k9="2 Tessalonicesi 3", t9a="Disordine, niente lavoro", t9b="Mangiare il proprio pane",
             h10=["Ciò che", "[non dice]"], k10="Il testo", t10a="Chi cerca lavoro", st10="Nulla sulla disoccupazione",
             h11=["Fuori", "[contesto]"], k11="Il rischio", t11a="Il versetto e i suoi vicini",
             h12=["[Leggere]", "poi citare"], k12="Il nostro metodo", t12a="Prima il testo",
             end=("Iscriviti", "La Bibbia<br />[Semplice]", "Iscriviti"), chap=("Il versetto", "Il contesto", "Testo e uso"))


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
headline(S1, 300, X["h1"], 0.0, kicker=X["k1"], hl_t=kk("hook") - 0.2, size=118)
sticker(S1, "veilleur", 740, 860, 220, 0.0, rot=-3, instant=True)
stamp(S1, 120, 1230, X["st1"], early(kk("hook") + 2.4, 1, 3.5), rot=-3, size=54)
hit(kk("hook"), 0.9)

# --- S2 : 2 Thess 3.10 (ligne 2)
SUP = [quote_station(S2, 2, 2, LS[2] + 0.4, 104, 50, "scribe", (kk("q2s") + 0.1) if LANG != "it" else (kk("q2s") + 0.2))]

# --- S3 : ne veut pas travailler (ligne 3)
t3 = LS[3] - 0.3
cam(t3, S3)
headline(S3, 300, X["h3"], t3 + 0.1, kicker=X["k3"], hl_t=kk("veut3") - 0.3, size=118)
tag(S3, 70, 860, X["t3a"], kk("veut3") + 0.1, "", 54)
tag(S3, 70, 1030, X["t3b"], kk("trouver3") - 1.2, "acc", 54)

# --- S4 : 2 Thess 3.11 (ligne 4)
SUP.append(quote_station(S4, 4, 4, kk("v4") - 0.2, 104, 50, "livres", kk("v4") + 0.7))

# --- S5 : Thessalonique (ligne 5)
t5 = LS[5] - 0.3
cam(t5, S5)
headline(S5, 300, X["h5"], t5 + 0.1, kicker=X["k5"], hl_t=kk("thes5") - 0.3, size=104)
sticker(S5, "porte-ville", 800, 640, 170, LS[5] + 0.3, rot=3)
tag(S5, 70, 860, X["t5a"], kk("cert5") - 0.1, "acc", 56)

# --- S6 : 2 Thess 3.8 (ligne 6)
SUP.append(quote_station(S6, 6, 6, kk("v6") - 0.2, 118, 48, "rouleau", kk("v6") + 0.7))

# --- S7 : 2 Thess 3.12 (ligne 7)
SUP.append(quote_station(S7, 7, 7, kk("v7") - 0.2, 104, 50, "ancien", kk("v7") + 0.7))

# --- S8 : pourquoi ? hypothèse (ligne 8)
t8 = LS[8] - 0.3
cam(t8, S8)
headline(S8, 300, X["h8"], t8 + 0.1, kicker=X["k8"], hl_t=kk("pourq8") - 0.2, size=130)
sticker(S8, "soldat", 800, 640, 170, LS[8] + 0.3, rot=3)
tag(S8, 70, 860, X["t8a"], early(kk("hyp8") - 1.0, 8, 3.5), "", 54)
stamp(S8, 120, 1100, X["st8"], kk("hyp8") - 0.1, rot=-3, size=60)

# --- S9 : ce que le texte dit (ligne 9)
t9 = LS[9] - 0.3
cam(t9, S9)
headline(S9, 300, X["h9"], t9 + 0.1, kicker=X["k9"], hl_t=kk("dit9") - 0.3, size=110)
tag(S9, 70, 860, X["t9a"], early(kk("dit9") + 0.8, 9, 2.0), "", 52)
tag(S9, 70, 1030, X["t9b"], kk("pain9") - 0.6, "acc", 54)

# --- S10 : ce qu'il ne dit pas (ligne 10)
t10 = LS[10] - 0.3
cam(t10, S10)
headline(S10, 300, X["h10"], t10 + 0.1, kicker=X["k10"], hl_t=kk("nd10") - 0.3, size=110)
tag(S10, 70, 860, X["t10a"], kk("emploi10") - 0.5, "", 54)
stamp(S10, 120, 1080, X["st10"], early(kk("emploi10") + 1.0, 10, 4.0), rot=-3, size=48)

# --- S11 : hors contexte (lignes 11-12)
t11 = LS[11] - 0.3
cam(t11, S11)
headline(S11, 300, X["h11"], t11 + 0.1, kicker=X["k11"], hl_t=kk("ctx11") - 0.3, size=130)
sticker(S11, "scribe", 800, 640, 170, LS[11] + 0.3, rot=3)
tag(S11, 70, 860, X["t11a"], early(kk("ctx11") + 1.0, 11, 3.0), "acc", 54)

# --- S12 : lire puis citer (ligne 13)
t12 = LS[13] - 0.3
cam(t12, S12)
headline(S12, 300, X["h12"], t12 + 0.1, kicker=X["k12"], hl_t=kk("lire13") - 0.2, size=130)
sticker(S12, "veilleur", 800, 640, 170, LS[13] + 0.3, rot=3)
tag(S12, 70, 860, X["t12a"], early(kk("lire13") + 1.0, 13, 2.2), "acc", 54)

t_end = kk("abo") - 0.6
cam(t_end, "all")

build(
    chapters=[("01", X["chap"][0], 0, LS[4]), ("02", X["chap"][1], LS[4], LS[9]), ("03", X["chap"][2], LS[9], DUR_)],
    suppress=SUP + [(kk("abo") - 0.7, DUR_)],
    endcard={"kicker": X["end"][0], "title": X["end"][1], "button": X["end"][2],
             "stickers": [("jesus-portrait", 30, 1450, 420, -4), ("veilleur", 800, 1480, 220, 5)]},
    endcard_t=kk("abo") - 0.1,
    music_volume=0.075,
    pulse_volume=0.05,
    retention=True,
)
print("MANQUES:", MANQUES)
