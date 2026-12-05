"""Short « Pierre était marié » (n° 26) — style 02, 9:16.

Même fichier dans les trois dossiers (short-donner-recevoir = FR, -en, -it) : la langue vient du nom du dossier.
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
THEME = {"brand": BRAND, "title": BRAND + " - Pierre marié - style 02", "lang": LANG,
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
    K = dict(hook=(1, "marié"), mk=(2, "Marc"), q2=(2, "belle-mère"), s3=(3, "Simon"), p3=(3, "Pierre"), w3=(3, "épouse"),
             mt=(4, "Matthieu"), q4=(4, "Jésus"), v4=(4, "verset"), gu=(5, "guérit"), main=(5, "main"), serv=(5, "servit"),
             nomm=(6, "nommée"), nom6=(6, "jamais"), v7=(7, "verset"), q7=(7, "N'avons-nous"), ceph=(8, "Céphas"), aram=(8, "araméen"), voy=(8, "voyageaient"),
             trad=(9, "tradition"), clem=(9, "Clément"), dit=(10, "dit"), maison=(10, "maison"), belle=(10, "belle-mère"), epo=(10, "épouse"),
             nepas=(11, "pas"), nom11=(11, "nom"), enf=(11, "enfants"), pol=(12, "polémique"), abo=(13, "abonne-toi"))
    X = dict(h1=["Pierre était", "[marié]"], k1="Ce que dit la Bible", st1="Dans le texte",
             h2=["[Marc] 1.30"], k2="Premier passage", r2="Marc 1.30 · Louis Segond 1910", q2="« La belle-mère de Simon était couchée, ayant la fièvre ; et aussitôt on parla d'elle à Jésus. »",
             h3=["Simon = [Pierre]"], k3="Un détail qui compte", t3a="Simon : nom d'origine", t3b="Belle-mère : donc une épouse",
             h4=["[Matthieu] 8.14"], k4="La même scène", r4="Matthieu 8.14 · Louis Segond 1910", q4="« Jésus se rendit ensuite à la maison de Pierre, dont il vit la belle-mère couchée et ayant la fièvre. »",
             h5=["Jésus la [guérit]"], k5="Matthieu 8.15", t5a="Il toucha sa main", t5b="Elle se leva, et le servit",
             h6=["Épouse", "[jamais nommée]"], k6="Dans ces scènes", t6a="Aucun nom donné", t6b="Elle reste anonyme",
             h7=["1 [Corinthiens] 9.5"], k7="Un autre texte", r7="1 Corinthiens 9.5 · Louis Segond 1910", q7="« N'avons-nous pas le droit de mener avec nous une sœur qui soit notre femme, comme font les autres apôtres, et les frères du Seigneur, et Céphas ? »",
             h8=["[Céphas] = Pierre"], k8="Nom araméen", t8a="Les autres apôtres aussi", t8b="Ils voyageaient en couple",
             h9=["La [tradition]"], k9="Deuxième siècle", st9="Tradition", t9="Clément d'Alexandrie : épouse martyre",
             h10=["Ce que le texte", "[dit]"], k10="À propos de Pierre", t10a="Une maison", t10b="Une belle-mère", t10c="Sans doute une épouse",
             h11=["Ce qu'il", "[ne dit pas]"], k11="Le silence du texte", t11a="Son nom", t11b="Des enfants", c11="Rien de plus que les textes",
             end=("Abonne-toi", "La Bible<br />[Simple]", "S'abonner"), chap=("Marc et Matthieu", "1 Corinthiens 9", "Texte et tradition"))
elif LANG == "en":
    K = dict(hook=(1, "married"), mk=(2, "Mark"), q2=(2, "Now"), s3=(3, "Simon"), p3=(3, "Peter's"), w3=(3, "wife"),
             mt=(4, "Matthew"), q4=(4, "When"), v4=(4, "verse"), gu=(5, "heals"), main=(5, "hand"), serv=(5, "served"),
             nomm=(6, "named"), nom6=(6, "never"), v7=(7, "verse"), q7=(7, "Have"), ceph=(8, "Cephas"), aram=(8, "Aramaic"), voy=(8, "traveled"),
             trad=(9, "tradition"), clem=(9, "Clement"), dit=(10, "says"), maison=(10, "house"), belle=(10, "mother-in-law"), epo=(10, "wife"),
             nepas=(11, "not"), nom11=(11, "name"), enf=(11, "children"), pol=(12, "controversy"), abo=(13, "subscribe"))
    X = dict(h1=["Peter was", "[married]"], k1="What the Bible says", st1="In the text",
             h2=["[Mark] 1:30"], k2="First passage", r2="Mark 1:30 · World English Bible", q2="“Now Simon's wife's mother lay sick with a fever, and immediately they told him about her.”",
             h3=["Simon = [Peter]"], k3="A detail that matters", t3a="Simon: his original name", t3b="Mother-in-law: so a wife",
             h4=["[Matthew] 8:14"], k4="The same scene", r4="Matthew 8:14 · World English Bible", q4="“When Jesus came into Peter's house, he saw his wife's mother lying sick with a fever.”",
             h5=["Jesus [heals] her"], k5="Matthew 8:15", t5a="He touched her hand", t5b="She got up and served him",
             h6=["Wife", "[never named]"], k6="In these scenes", t6a="No name given", t6b="She stays anonymous",
             h7=["1 [Corinthians] 9:5"], k7="Another text", r7="1 Corinthians 9:5 · World English Bible", q7="“Have we no right to take along a wife who is a believer, even as the rest of the apostles, and the brothers of the Lord, and Cephas?”",
             h8=["[Cephas] = Peter"], k8="Aramaic name", t8a="The other apostles too", t8b="They traveled as couples",
             h9=["The [tradition]"], k9="Second century", st9="Tradition", t9="Clement of Alexandria: a martyr wife",
             h10=["What the text", "[says]"], k10="About Peter", t10a="A house", t10b="A mother-in-law", t10c="Most likely a wife",
             h11=["What it", "[does not say]"], k11="The text's silence", t11a="Her name", t11b="Any children", c11="Nothing more than the texts",
             end=("Subscribe", "Faith<br />[Engineering]", "Subscribe"), chap=("Mark and Matthew", "1 Corinthians 9", "Text and tradition"))
else:
    K = dict(hook=(1, "sposato"), mk=(2, "Marco"), q2=(2, "Or"), s3=(3, "Simone"), p3=(3, "Pietro."), w3=(3, "moglie"),
             mt=(4, "Matteo"), q4=(4, "Poi"), v4=(4, "versetto"), gu=(5, "guarisce"), main=(5, "mano"), serv=(5, "servirlo"),
             nomm=(6, "nominata"), nom6=(6, "mai"), v7=(7, "versetto"), q7=(7, "Non"), ceph=(8, "Cefa"), aram=(8, "aramaico"), voy=(8, "viaggiavano"),
             trad=(9, "tradizione"), clem=(9, "Clemente"), dit=(10, "dice"), maison=(10, "casa"), belle=(10, "suocera"), epo=(10, "moglie"),
             nepas=(11, "non"), nom11=(11, "nome"), enf=(11, "figli"), pol=(12, "polemica"), abo=(13, "iscriviti"))
    X = dict(h1=["Pietro era", "[sposato]"], k1="Cosa dice la Bibbia", st1="Nel testo",
             h2=["[Marco] 1,30"], k2="Primo passo", r2="Marco 1,30 · Riveduta", q2="« Or la suocera di Simone era a letto con la febbre; ed essi subito gliene parlarono. »",
             h3=["Simone = [Pietro]"], k3="Un dettaglio che conta", t3a="Simone: nome d'origine", t3b="Suocera: dunque una moglie",
             h4=["[Matteo] 8,14"], k4="La stessa scena", r4="Matteo 8,14 · Riveduta", q4="« Poi Gesù, entrato nella casa di Pietro, vide la suocera di lui che giaceva in letto con la febbre. »",
             h5=["Gesù la [guarisce]"], k5="Matteo 8,15", t5a="Le toccò la mano", t5b="Si alzò e lo servì",
             h6=["Moglie", "[mai nominata]"], k6="In queste scene", t6a="Nessun nome", t6b="Resta anonima",
             h7=["1 [Corinzi] 9,5"], k7="Un altro testo", r7="1 Corinzi 9,5 · Riveduta", q7="« Non abbiamo noi il diritto di condurre attorno con noi una moglie, sorella in fede, siccome fanno anche gli altri apostoli e i fratelli del Signore e Cefa? »",
             h8=["[Cefa] = Pietro"], k8="Nome aramaico", t8a="Anche gli altri apostoli", t8b="Viaggiavano in coppia",
             h9=["La [tradizione]"], k9="Secondo secolo", st9="Tradizione", t9="Clemente Alessandrino: moglie martire",
             h10=["Ciò che il testo", "[dice]"], k10="Su Pietro", t10a="Una casa", t10b="Una suocera", t10c="Con ogni probabilità una moglie",
             h11=["Ciò che", "[non dice]"], k11="Il silenzio del testo", t11a="Il suo nome", t11b="Dei figli", c11="Nient'altro che i testi",
             end=("Iscriviti", "La Bibbia<br />[Semplice]", "Iscriviti"), chap=("Marco e Matteo", "1 Corinzi 9", "Testo e tradizione"))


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
headline(S1, 300, X["h1"], 0.0, kicker=X["k1"], hl_t=kk("hook") - 0.3, size=130)
sticker(S1, "ancien", 740, 720, 240, 0.0, rot=-3, instant=True)
stamp(S1, 120, 1230, X["st1"], early(kk("hook") + 0.4, 1, 3.0), rot=-3, size=48)
hit(kk("hook"), 0.9)

# --- S2, S4, S7 : les trois citations
SUP = [quote_station(S2, 2, 2, "q2", kk("mk") - 0.1, 130, 54, "ancien")]

# --- S3 : Simon = Pierre (ligne 3)
t3 = LS[3] - 0.3
cam(t3, S3)
headline(S3, 300, X["h3"], t3 + 0.1, kicker=X["k3"], hl_t=kk("p3") - 0.3, size=112)
tag(S3, 70, 820, X["t3a"], early(kk("s3") + 0.3, 3, 1.0), "", 54)
tag(S3, 70, 990, X["t3b"], kk("w3") - 0.6, "acc", 50)

SUP.append(quote_station(S4, 4, 4, "q4", kk("v4") - 0.1, 130, 54, "porte-ville"))

# --- S5 : Jésus la guérit (ligne 5)
t5 = LS[5] - 0.3
cam(t5, S5)
headline(S5, 300, X["h5"], t5 + 0.1, kicker=X["k5"], hl_t=kk("gu") - 0.3, size=112)
tag(S5, 70, 820, X["t5a"], early(kk("main") - 0.5, 5, 1.6), "", 54)
tag(S5, 70, 990, X["t5b"], kk("serv") - 1.0, "acc", 50)

# --- S6 : épouse jamais nommée (ligne 6)
t6 = LS[6] - 0.3
cam(t6, S6)
headline(S6, 300, X["h6"], t6 + 0.1, kicker=X["k6"], hl_t=kk("nomm") - 0.4, size=104)
tag(S6, 70, 860, X["t6a"], kk("nom6") - 0.2, "acc", 56)
tag(S6, 70, 1030, X["t6b"], kk("nomm") - 0.2, "", 52)

SUP.append(quote_station(S7, 7, 7, "q7", kk("v7") - 0.1, 112, 46, "scribe"))

# --- S8 : Céphas = Pierre (ligne 8)
t8 = LS[8] - 0.3
cam(t8, S8)
headline(S8, 300, X["h8"], t8 + 0.1, kicker=X["k8"], hl_t=kk("ceph") - 0.3, size=112)
tag(S8, 70, 820, X["t8a"], early(kk("aram") + 0.6, 8, 2.4), "", 54)
tag(S8, 70, 990, X["t8b"], kk("voy") - 0.4, "acc", 54)

# --- S9 : la tradition (ligne 9)
t9 = LS[9] - 0.3
cam(t9, S9)
headline(S9, 300, X["h9"], t9 + 0.1, kicker=X["k9"], hl_t=kk("trad") - 0.3, size=130)
sticker(S9, "rouleau", 760, 540, 180, LS[9] + 0.3, rot=3)
stamp(S9, 120, 880, X["st9"], kk("clem") - 0.5, rot=-3, size=54)
tag(S9, 70, 1100, X["t9"], kk("clem") + 0.3, "acc", 46)

# --- S10 : ce que le texte dit (ligne 10)
t10 = LS[10] - 0.3
cam(t10, S10)
headline(S10, 300, X["h10"], t10 + 0.1, kicker=X["k10"], hl_t=kk("dit") - 0.3, size=104)
tag(S10, 70, 860, X["t10a"], kk("maison") - 0.4, "", 54)
tag(S10, 70, 1030, X["t10b"], kk("belle") - 0.4, "", 54)
tag(S10, 70, 1200, X["t10c"], kk("epo") - 0.5, "acc", 50)

# --- S11 : ce qu'il ne dit pas (lignes 11-12)
t11 = LS[11] - 0.3
cam(t11, S11)
headline(S11, 300, X["h11"], t11 + 0.1, kicker=X["k11"], hl_t=kk("nepas") - 0.3, size=104)
tag(S11, 70, 860, X["t11a"], kk("nom11") - 0.4, "", 56)
tag(S11, 70, 1030, X["t11b"], kk("enf") - 0.5, "acc", 56)
c11 = put(S11, 70, 1230, X["c11"], "card", "width:940px;font-size:52px")
blur_in(c11, early(kk("pol") - 0.2, 12, 1.8), 14)
fade(c11, kk("abo") - 1.1)

t_end = kk("abo") - 0.6
cam(t_end, "all")

build(
    chapters=[("01", X["chap"][0], 0, LS[7]), ("02", X["chap"][1], LS[7], LS[9]), ("03", X["chap"][2], LS[9], DUR_)],
    suppress=SUP + [(kk("abo") - 0.7, DUR_)],
    endcard={"kicker": X["end"][0], "title": X["end"][1], "button": X["end"][2],
             "stickers": [("ancien", 30, 1450, 420, -4), ("scribe", 800, 1480, 220, 5)]},
    endcard_t=kk("abo") - 0.1,
    music_volume=0.075,
    pulse_volume=0.05,
    retention=True,
)
print("MANQUES:", MANQUES)
