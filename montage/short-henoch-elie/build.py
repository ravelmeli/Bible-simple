"""Short « Hénoc et Élie : deux hommes sans tombe » (n° 20) — style 02, 9:16.

Même fichier dans les trois dossiers (short-henoch-elie = FR, -en, -it) : la langue vient du nom du dossier.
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
THEME = {"brand": BRAND, "title": BRAND + " - Henoch Elie - style 02", "lang": LANG,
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
# clés : (ligne, mot) ; le mot est cherché à partir du début de la ligne
if LANG == "fr":
    K = dict(tombe=(1, "tombe"), jamais=(1, "jamais"), henoc=(2, "Hénoc"), gen=(3, "Genèse"), q3=(3, "marcha"), mourut=(4, "mourut"), lui=(4, "Lui"),
             heb=(5, "Hébreux"), q5=(5, "par"), elie=(6, "Élie"), q7=(7, "Sais-tu"), disc=(7, "disciples"), q8=(8, "Un"), char=(8, "char"),
             crie=(9, "crie"), vit=(9, "vit"), cinq=(10, "cinquante"), troue=(10, "trouvèrent"), aucun=(11, "Aucun"), ensuite=(12, "ensuite"), sobre=(12, "sobre"),
             tombe2=(13, "tombe"), taire=(13, "taire"), abo=(14, "Abonne-toi"))
    X = dict(h1=["Deux hommes", "sans [tombe]"], k1="Dans la Bible", st1="Jamais de récit de mort",
             h2=["[Hénoc]"], k2="Le premier", r2="Genèse 5.24 · Louis Segond 1910", q2="« Hénoc marcha avec Dieu ; puis il ne fut plus, parce que Dieu le prit. »",
             h3=["Les autres :", "[il mourut]"], k3="Genèse 5", t3a="Tous les autres : « il mourut »", t3b="Hénoc : aucune mort racontée",
             h4=["[Hébreux] 11.5"], k4="Le Nouveau Testament", r4="Hébreux 11.5 · Louis Segond 1910", q4="« C'est par la foi qu'Énoch fut enlevé pour qu'il ne vît point la mort. »",
             h5=["[Élie]"], k5="Le second", t5a="Le prophète Élie", t5b="Bien des siècles plus tard",
             h6=["2 [Rois] 2"], k6="Ses disciples le savent", r6="2 Rois 2.3 · Louis Segond 1910", q6="« Sais-tu que l'Éternel enlève aujourd'hui ton maître au-dessus de ta tête ? »",
             h7=["Le [char] de feu"], k7="2 Rois 2.11", r7="2 Rois 2.11 · Louis Segond 1910", q7="« Un char de feu et des chevaux de feu les séparèrent l'un de l'autre, et Élie monta au ciel dans un tourbillon. »",
             h8=["Il ne le [vit] plus"], k8="Élisée", t8a="Élisée regarde, il crie", t8b="50 hommes · 3 jours : en vain",
             h9=["Aucun récit de [mort]"], k9="Ni l'un, ni l'autre", t9a="Pas pour Hénoc", t9b="Pas pour Élie",
             h10=["Et [ensuite] ?"], k10="Le texte", st10="Il ne le dit pas", t10="Interprétations variées",
             h11=["Un texte [sobre]"], k11="Deux hommes sans tombe", c11="Le texte préfère se taire",
             end=("Abonne-toi", "La Bible<br />[Simple]", "S'abonner"), chap=("Hénoc", "Élie", "Sans tombe"))
elif LANG == "en":
    K = dict(tombe=(1, "grave"), jamais=(1, "never"), henoc=(2, "Enoch"), gen=(3, "Genesis"), q3=(3, "walked"), mourut=(4, "died"), lui=(4, "Not"),
             heb=(5, "Hebrews"), q5=(5, "By"), elie=(6, "Elijah"), q7=(7, "Do"), disc=(7, "disciples"), q8=(8, "Behold"), char=(8, "chariot"),
             crie=(9, "cries"), vit=(9, "saw"), cinq=(10, "fifty"), troue=(10, "find"), aucun=(11, "No"), ensuite=(12, "became"), sobre=(12, "sober"),
             tombe2=(13, "grave"), taire=(13, "silent"), abo=(14, "subscribe"))
    X = dict(h1=["Two men", "with no [grave]"], k1="In the Bible", st1="No account of a death",
             h2=["[Enoch]"], k2="The first", r2="Genesis 5:24 · World English Bible", q2="“Enoch walked with God, and he was not found, for God took him.”",
             h3=["The others:", "[“he died”]"], k3="Genesis 5", t3a="Everyone else: “and he died”", t3b="Enoch: no death told",
             h4=["[Hebrews] 11:5"], k4="The New Testament", r4="Hebrews 11:5 · World English Bible", q4="“By faith, Enoch was taken away, so that he wouldn't see death.”",
             h5=["[Elijah]"], k5="The second", t5a="The prophet Elijah", t5b="Many centuries later",
             h6=["2 [Kings] 2"], k6="His disciples already know", r6="2 Kings 2:3 · World English Bible", q6="“Do you know that Yahweh will take away your master from your head today?”",
             h7=["The [chariot] of fire"], k7="2 Kings 2:11", r7="2 Kings 2:11 · World English Bible", q7="“Behold, a chariot of fire and horses of fire separated them, and Elijah went up by a whirlwind into heaven.”",
             h8=["He saw him [no more]"], k8="Elisha", t8a="Elisha watches, he cries out", t8b="50 men · 3 days: in vain",
             h9=["No account of [death]"], k9="Neither man", t9a="Not for Enoch", t9b="Not for Elijah",
             h10=["And [next]?"], k10="The text", st10="It does not say", t10="Interpretations vary",
             h11=["A [sober] text"], k11="Two men with no grave", c11="The text prefers to stay silent",
             end=("Subscribe", "Faith<br />[Engineering]", "Subscribe"), chap=("Enoch", "Elijah", "No grave"))
else:
    K = dict(tombe=(1, "tomba"), jamais=(1, "mai"), henoc=(2, "Enoc"), gen=(3, "Genesi"), q3=(3, "camminò"), mourut=(4, "morì"), lui=(4, "Lui"),
             heb=(5, "Ebrei"), q5=(5, "Per"), elie=(6, "Elia"), q7=(7, "Sai"), disc=(7, "discepoli"), q8=(8, "Ecco"), char=(8, "carro"),
             crie=(9, "grida"), vit=(9, "vide"), cinq=(10, "cinquanta"), troue=(10, "trovarono"), aucun=(11, "Nessun"), ensuite=(12, "dopo"), sobre=(12, "sobria"),
             tombe2=(13, "tomba"), taire=(13, "tacere"), abo=(14, "iscriviti"))
    X = dict(h1=["Due uomini", "senza [tomba]"], k1="Nella Bibbia", st1="Nessun racconto di morte",
             h2=["[Enoc]"], k2="Il primo", r2="Genesi 5,24 · Riveduta", q2="«Ed Enoc camminò con Dio; poi disparve, perché Iddio lo prese.»",
             h3=["Gli altri:", "[morì]"], k3="Genesi 5", t3a="Tutti gli altri: «morì»", t3b="Enoc: nessuna morte raccontata",
             h4=["[Ebrei] 11,5"], k4="Il Nuovo Testamento", r4="Ebrei 11,5 · Riveduta", q4="«Per fede Enoc fu trasportato perché non vedesse la morte.»",
             h5=["[Elia]"], k5="Il secondo", t5a="Il profeta Elia", t5b="Molti secoli dopo",
             h6=["2 [Re] 2"], k6="I suoi discepoli lo sanno", r6="2 Re 2,3 · Riveduta", q6="«Sai tu che l'Eterno quest'oggi rapirà in alto il tuo signore?»",
             h7=["Il [carro] di fuoco"], k7="2 Re 2,11", r7="2 Re 2,11 · Riveduta", q7="«Ecco un carro di fuoco e de' cavalli di fuoco che li separarono l'uno dall'altro, ed Elia salì al cielo in un turbine.»",
             h8=["Non lo [vide] più"], k8="Eliseo", t8a="Eliseo guarda, grida", t8b="50 uomini · 3 giorni: invano",
             h9=["Nessun racconto di [morte]"], k9="Né l'uno, né l'altro", t9a="Non per Enoc", t9b="Non per Elia",
             h10=["E [dopo]?"], k10="Il testo", st10="Non lo dice", t10="Interpretazioni diverse",
             h11=["Un testo [sobrio]"], k11="Due uomini senza tomba", c11="Il testo preferisce tacere",
             end=("Iscriviti", "La Bibbia<br />[Semplice]", "Iscriviti"), chap=("Enoc", "Elia", "Senza tomba"))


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
    """Station à citation : titre, citation animée mot par mot, fondu à la fin de la ligne."""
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


# --- S1 : accroche (ligne 1)
cam(0, S1)
headline(S1, 300, X["h1"], 0.0, kicker=X["k1"], hl_t=kk("tombe") - 0.3, size=112)
sticker(S1, "livres", 60, 760, 300, 0.0, rot=-3, instant=True)
stamp(S1, 120, 1230, X["st1"], kk("jamais") - 0.2, rot=-3, size=46)
hit(kk("jamais"), 0.9)

# --- S2 : Hénoc, Genèse 5.24 (ligne 3 ; la ligne 2 introduit)
t2 = LS[2] - 0.3
cam(t2, S2)
headline(S2, 300, X["h2"], t2 + 0.1, kicker=X["k2"], hl_t=kk("henoc") - 0.3, size=150)
sticker(S2, "ancien", 70, 1070, 150, LS[2] + 0.3, rot=3)
k2 = kinetic_quote(S2, 60, 720, X["r2"], X["q2"], kk("q3") - 0.2, LS[4] - 0.3, width=960, size=52)
fade(k2, LS[4] - 0.4)
SUP = [(kk("q3") - 0.3, LS[4] - 0.1)]

# --- S3 : les autres meurent (ligne 4)
t3 = LS[4] - 0.3
cam(t3, S3)
headline(S3, 300, X["h3"], t3 + 0.1, kicker=X["k3"], hl_t=kk("mourut") - 0.3, size=104)
tag(S3, 70, 820, X["t3a"], early(LS[4] + 0.5, 4, 0.8), "", 50)
tag(S3, 70, 990, X["t3b"], kk("lui") - 0.4, "acc", 50)

# --- S4 : Hébreux 11.5 (ligne 5)
SUP.append(quote_station(S4, 4, 5, "q5", kk("heb") - 0.3, 112, 56, "rouleau"))

# --- S5 : Élie (ligne 6)
t5 = LS[6] - 0.3
cam(t5, S5)
headline(S5, 300, X["h5"], t5 + 0.1, kicker=X["k5"], hl_t=kk("elie") - 0.3, size=170)
sticker(S5, "veilleur", 560, 760, 300, LS[6] + 0.3, rot=-3)
tag(S5, 70, 1250, X["t5a"], early(kk("elie") - 0.3, 6, 0.8), "", 50)
tag(S5, 70, 1420, X["t5b"], LS[7] - 0.9, "acc", 50)

# --- S6 : ses disciples le savent (ligne 7)
SUP.append(quote_station(S6, 6, 7, "q7", kk("disc") - 0.3, 130, 54, "foule"))

# --- S7 : le char de feu (ligne 8)
SUP.append(quote_station(S7, 7, 8, "q8", kk("char") - 0.3, 104, 52))

# --- S8 : il ne le vit plus (lignes 9-10)
t8 = LS[9] - 0.3
cam(t8, S8)
headline(S8, 300, X["h8"], t8 + 0.1, kicker=X["k8"], hl_t=kk("vit") - 0.4, size=100)
tag(S8, 70, 820, X["t8a"], early(kk("crie") - 0.4, 9, 1.0), "", 50)
tag(S8, 70, 990, X["t8b"], kk("cinq") - 0.4, "acc", 50)
stamp(S8, 120, 1200, X["h8"][0].replace("[", "").replace("]", ""), kk("troue") - 0.2, rot=-3, size=46)
gone_ids = None

# --- S9 : aucun récit de mort (ligne 11)
t9 = LS[11] - 0.3
cam(t9, S9)
headline(S9, 300, X["h9"], t9 + 0.1, kicker=X["k9"], hl_t=kk("aucun") + 0.3, size=100)
tag(S9, 70, 820, X["t9a"], early(LS[11] + 0.6, 11, 1.0), "", 54)
tag(S9, 70, 990, X["t9b"], LS[12] - 1.0, "acc", 54)

# --- S10 : et ensuite ? (ligne 12)
t10 = LS[12] - 0.3
cam(t10, S10)
headline(S10, 300, X["h10"], t10 + 0.1, kicker=X["k10"], hl_t=kk("ensuite") - 0.3, size=130)
stamp(S10, 120, 840, X["st10"], early(kk("ensuite") + 0.4, 12, 2.0), rot=-3, size=54)
tag(S10, 70, 1080, X["t10"], kk("sobre") - 1.6, "acc", 50)
sticker(S10, "pretre", 760, 1120, 150, LS[12] + 0.5, rot=3)

# --- S11 : un texte sobre (ligne 13)
t11 = LS[13] - 0.3
cam(t11, S11)
headline(S11, 300, X["h11"], t11 + 0.1, kicker=X["k11"], hl_t=kk("taire") - 0.5, size=130)
c11 = put(S11, 70, 820, X["c11"], "card", "width:940px;font-size:56px")
blur_in(c11, early(kk("taire") - 0.8, 13, 1.4), 14)

t_end = kk("abo") - 0.6
cam(t_end, "all")

build(
    chapters=[("01", X["chap"][0], 0, LS[5]), ("02", X["chap"][1], LS[5], LS[9]), ("03", X["chap"][2], LS[9], DUR_)],
    suppress=SUP + [(kk("abo") - 0.7, DUR_)],
    endcard={"kicker": X["end"][0], "title": X["end"][1], "button": X["end"][2],
             "stickers": [("foule", 30, 1450, 420, -4), ("scribe", 800, 1480, 220, 5)]},
    endcard_t=kk("abo") - 0.1,
    music_volume=0.075,
    pulse_volume=0.05,
    retention=True,
)
print("MANQUES:", MANQUES)
