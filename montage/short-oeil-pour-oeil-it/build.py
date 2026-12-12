"""Short « Œil pour œil » (n° 45, cycle 4) — style 02, 9:16.

Même fichier dans les trois dossiers (short-oeil-pour-oeil = FR, -en, -it) : la langue vient du nom du dossier.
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
THEME = {"brand": BRAND, "title": BRAND + " - Œil pour œil - style 02", "lang": LANG,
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
    K = dict(hook=(1, "permis"), v2=(2, "versets"), q2=(2, "Mais"), amende=(3, "amende"), juges3=(3, "juges"), trib=(3, "tribunaux"),
             peine=(4, "peine"), dom=(4, "dommage"), prop=(4, "proportion"), lev5=(5, "Lévitique"), q5=(5, "Vous"), lev6=(6, "verset"), q6=(6, "Tu"),
             donc=(7, "Donc"), veng=(7, "vengeras"), mt8=(8, "Matthieu"), q8=(8, "Vous"), loin=(9, "loin"), mal=(9, "mal"),
             dit=(10, "dit"), pro=(10, "proportionnée"), jug10=(10, "juges"), interd=(10, "interdite"), pas=(11, "pas"), coup=(11, "coup"),
             inv=(12, "invitation"), lim=(12, "limite"), just=(12, "justice"), abo=(13, "Abonne-toi"))
    X = dict(h1=["« Œil pour œil » :", "[permis] de se venger ?"], k1="Ce que dit le texte", st1="Autre chose",
             h2=["[Exode] 21.23-25"], k2="La loi de Moïse", r2="Exode 21.23-25 · Louis Segond 1910", q2="« Mais s'il y a un accident, tu donneras vie pour vie, œil pour œil, dent pour dent, main pour main, pied pour pied, brûlure pour brûlure, blessure pour blessure, meurtrissure pour meurtrissure. »",
             h3=["Une règle pour", "les [tribunaux]"], k3="Exode 21.22", t3a="Une amende", t3b="Devant les juges",
             h4=["La peine =", "le [dommage]"], k4="Un principe de proportion", t4a="Un œil pour un œil", t4b="Pas une vie pour un œil",
             h5=["[Lévitique] 24.22"], k5="Une même loi", r5="Lévitique 24.22 · Louis Segond 1910", q5="« Vous aurez la même loi, l'étranger comme l'indigène. »",
             h6=["[Lévitique] 19.18"], k6="La vengeance interdite", r6="Lévitique 19.18 · Louis Segond 1910", q6="« Tu ne te vengeras point, et tu ne garderas point de rancune contre les enfants de ton peuple. Tu aimeras ton prochain comme toi-même. »",
             h7=["La [même] loi"], k7="Deux phrases, un seul livre", t7a="« Œil pour œil »", t7b="« Tu ne te vengeras point »",
             h8=["[Matthieu] 5.38"], k8="Jésus cite la loi", r8="Matthieu 5.38 · Louis Segond 1910", q8="« Vous avez appris qu'il a été dit : œil pour œil, et dent pour dent. »",
             h9=["Aller [plus loin]"], k9="Matthieu 5", t9a="Plus loin que la loi", t9b="Le mal pour le mal : non",
             h10=["Ce que le texte", "[dit]"], k10="En résumé", t10a="Une peine proportionnée", t10b="Décidée par des juges", t10c="Vengeance personnelle interdite",
             h11=["Ce qu'il", "[ne dit pas]"], k11="Le silence du texte", st11="Pas dans le texte", t11a="Rendre coup pour coup",
             h12=["Une [limite]", "à la justice"], k12="« Œil pour œil »", t12a="Pas une invitation", t12b="Une limite",
             end=("Abonne-toi", "La Bible<br />[Simple]", "S'abonner"), chap=("La loi de Moïse", "Le contexte", "Ce que dit le texte"))
elif LANG == "en":
    K = dict(hook=(1, "license"), v2=(2, "verses"), q2=(2, "But"), amende=(3, "fine"), juges3=(3, "judges"), trib=(3, "courts"),
             peine=(4, "penalty"), dom=(4, "harm"), prop=(4, "proportion"), lev5=(5, "Leviticus"), q5=(5, "You"), lev6=(6, "verse"), q6=(6, "You"),
             donc=(7, "So"), veng=(7, "vengeance"), mt8=(8, "Matthew"), q8=(8, "You"), loin=(9, "further"), mal=(9, "evil"),
             dit=(10, "says"), pro=(10, "proportionate"), jug10=(10, "judges"), interd=(10, "forbidden"), pas=(11, "doesn't"), coup=(11, "blow"),
             inv=(12, "invitation"), lim=(12, "limit"), just=(12, "justice"), abo=(13, "Subscribe"))
    X = dict(h1=["“Eye for eye”:", "a [license] for revenge?"], k1="What the text says", st1="Something else",
             h2=["[Exodus] 21:23-25"], k2="The law of Moses", r2="Exodus 21:23-25 · World English Bible", q2="“But if any harm follows, then you must take life for life, eye for eye, tooth for tooth, hand for hand, foot for foot, burning for burning, wound for wound, and bruise for bruise.”",
             h3=["A rule for", "the [courts]"], k3="Exodus 21:22", t3a="A fine", t3b="As the judges allow",
             h4=["The penalty =", "the [harm]"], k4="A principle of proportion", t4a="An eye for an eye", t4b="Not a life for an eye",
             h5=["[Leviticus] 24:22"], k5="One law", r5="Leviticus 24:22 · World English Bible", q5="“You shall have one kind of law for the foreigner as well as the native-born.”",
             h6=["[Leviticus] 19:18"], k6="Revenge forbidden", r6="Leviticus 19:18 · World English Bible", q6="“You shall not take vengeance, nor bear any grudge against the children of your people; but you shall love your neighbor as yourself.”",
             h7=["The [same] law"], k7="Two phrases, one book", t7a="“Eye for eye”", t7b="“You shall not take vengeance”",
             h8=["[Matthew] 5:38"], k8="Jesus quotes the law", r8="Matthew 5:38 · World English Bible", q8="“You have heard that it was said, ‘An eye for an eye, and a tooth for a tooth.’”",
             h9=["Going [further]"], k9="Matthew 5", t9a="Further than the law", t9b="Evil for evil: no",
             h10=["What the text", "[says]"], k10="In short", t10a="A proportionate penalty", t10b="Decided by judges", t10c="Personal revenge forbidden",
             h11=["What it", "[doesn't say]"], k11="The text's silence", st11="Not in the text", t11a="Hitting back blow for blow",
             h12=["A [limit]", "on justice"], k12="“Eye for eye”", t12a="Not an invitation", t12b="A limit",
             end=("Subscribe", "Faith<br />[Engineering]", "Subscribe"), chap=("The law of Moses", "The context", "What the text says"))
else:
    K = dict(hook=(1, "permesso"), v2=(2, "versetti"), q2=(2, "ma"), amende=(3, "ammenda"), juges3=(3, "giudici"), trib=(3, "tribunali"),
             peine=(4, "pena"), dom=(4, "danno"), prop=(4, "proporzione"), lev5=(5, "Levitico"), q5=(5, "Avrete"), lev6=(6, "versetto"), q6=(6, "Non"),
             donc=(7, "Dunque"), veng=(7, "vendicherai"), mt8=(8, "Matteo"), q8=(8, "Voi"), loin=(9, "oltre"), mal=(9, "male"),
             dit=(10, "dice"), pro=(10, "proporzionata"), jug10=(10, "giudici"), interd=(10, "vietata"), pas=(11, "non"), coup=(11, "colpo"),
             inv=(12, "invito"), lim=(12, "limite"), just=(12, "giustizia"), abo=(13, "Iscriviti"))
    X = dict(h1=["« Occhio per occhio »:", "un [permesso] di vendetta?"], k1="Cosa dice il testo", st1="Altro",
             h2=["[Esodo] 21,23-25"], k2="La legge di Mosè", r2="Esodo 21,23-25 · Riveduta", q2="« ma se ne segue danno, darai vita per vita, occhio per occhio, dente per dente, mano per mano, piede per piede, scottatura per scottatura, ferita per ferita, contusione per contusione. »",
             h3=["Una regola per", "i [tribunali]"], k3="Esodo 21,22", t3a="Un'ammenda", t3b="Come stabiliscono i giudici",
             h4=["La pena =", "il [danno]"], k4="Un principio di proporzione", t4a="Un occhio per un occhio", t4b="Non una vita per un occhio",
             h5=["[Levitico] 24,22"], k5="Una stessa legge", r5="Levitico 24,22 · Riveduta", q5="« Avrete una stessa legge tanto per il forestiero quanto per il nativo del paese. »",
             h6=["[Levitico] 19,18"], k6="Vendetta vietata", r6="Levitico 19,18 · Riveduta", q6="« Non ti vendicherai, e non serberai rancore contro i figliuoli del tuo popolo, ma amerai il prossimo tuo come te stesso. »",
             h7=["La [stessa] legge"], k7="Due frasi, un solo libro", t7a="« Occhio per occhio »", t7b="« Non ti vendicherai »",
             h8=["[Matteo] 5,38"], k8="Gesù cita la legge", r8="Matteo 5,38 · Riveduta", q8="« Voi avete udito che fu detto: Occhio per occhio e dente per dente. »",
             h9=["Andare [oltre]"], k9="Matteo 5", t9a="Oltre la legge", t9b="Male per male: no",
             h10=["Ciò che il testo", "[dice]"], k10="In sintesi", t10a="Una pena proporzionata", t10b="Decisa dai giudici", t10c="Vendetta personale vietata",
             h11=["Ciò che", "[non dice]"], k11="Il silenzio del testo", st11="Non nel testo", t11a="Rendere colpo per colpo",
             h12=["Un [limite]", "alla giustizia"], k12="« Occhio per occhio »", t12a="Non un invito", t12b="Un limite",
             end=("Iscriviti", "La Bibbia<br />[Semplice]", "Iscriviti"), chap=("La legge di Mosè", "Il contesto", "Ciò che dice il testo"))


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
headline(S1, 300, X["h1"], 0.0, kicker=X["k1"], hl_t=kk("hook") - 0.3, size=110)
sticker(S1, "rouleau", 740, 860, 220, 0.0, rot=-3, instant=True)
stamp(S1, 120, 1230, X["st1"], early(kk("hook") + 1.2, 1, 3.5), rot=-3, size=54)
hit(kk("hook"), 0.9)

# --- S2 : Exode 21.23-25 (ligne 2)
SUP = [quote_station(S2, 2, 2, "q2", kk("v2") - 0.1, 118, 40, "scribe")]

# --- S3 : une règle pour les tribunaux (ligne 3)
t3 = LS[3] - 0.3
cam(t3, S3)
headline(S3, 300, X["h3"], t3 + 0.1, kicker=X["k3"], hl_t=kk("trib") - 0.4, size=112)
sticker(S3, "porte-ville", 800, 640, 170, LS[3] + 0.3, rot=3)
tag(S3, 70, 860, X["t3a"], kk("amende") - 0.2, "", 56)
tag(S3, 70, 1030, X["t3b"], kk("juges3") - 0.4, "acc", 56)

# --- S4 : la peine = le dommage (ligne 4)
t4 = LS[4] - 0.3
cam(t4, S4)
headline(S4, 300, X["h4"], t4 + 0.1, kicker=X["k4"], hl_t=kk("dom") - 0.4, size=112)
sticker(S4, "sym-balance", 800, 640, 190, LS[4] + 0.3, rot=-3)
tag(S4, 70, 860, X["t4a"], kk("peine") - 0.2, "", 54)
tag(S4, 70, 1030, X["t4b"], kk("prop") - 1.4, "acc", 54)

# --- S5, S6, S8 : trois autres citations
SUP.append(quote_station(S5, 5, 5, "q5", kk("lev5") - 0.1, 112, 56, "ancien"))
SUP.append(quote_station(S6, 6, 6, "q6", kk("lev6") - 0.1, 112, 50, "livres"))

# --- S7 : la même loi (ligne 7)
t7 = LS[7] - 0.3
cam(t7, S7)
headline(S7, 300, X["h7"], t7 + 0.1, kicker=X["k7"], hl_t=kk("donc") - 0.2, size=130)
tag(S7, 70, 860, X["t7a"], early(kk("donc") + 0.5, 7, 1.4), "", 56)
tag(S7, 70, 1030, X["t7b"], kk("veng") - 0.6, "acc", 52)

SUP.append(quote_station(S8, 8, 8, "q8", kk("mt8") - 0.1, 112, 56, "jesus-portrait"))

# --- S9 : aller plus loin (ligne 9)
t9 = LS[9] - 0.3
cam(t9, S9)
headline(S9, 300, X["h9"], t9 + 0.1, kicker=X["k9"], hl_t=kk("loin") - 0.3, size=118)
tag(S9, 70, 860, X["t9a"], kk("loin") - 0.1, "", 54)
tag(S9, 70, 1030, X["t9b"], kk("mal") - 0.6, "acc", 50)

# --- S10 : ce que le texte dit (ligne 10)
t10 = LS[10] - 0.3
cam(t10, S10)
headline(S10, 300, X["h10"], t10 + 0.1, kicker=X["k10"], hl_t=kk("dit") - 0.3, size=104)
tag(S10, 70, 860, X["t10a"], kk("pro") - 0.4, "", 52)
tag(S10, 70, 1030, X["t10b"], kk("jug10") - 0.4, "", 52)
tag(S10, 70, 1200, X["t10c"], kk("interd") - 0.5, "acc", 48)

# --- S11 : ce qu'il ne dit pas (ligne 11)
t11 = LS[11] - 0.3
cam(t11, S11)
headline(S11, 300, X["h11"], t11 + 0.1, kicker=X["k11"], hl_t=kk("pas") - 0.3, size=104)
tag(S11, 70, 860, X["t11a"], kk("coup") - 0.5, "acc", 56)
stamp(S11, 120, 1100, X["st11"], early(kk("coup") + 0.3, 11, 2.2), rot=-3, size=60)

# --- S12 : une limite à la justice (lignes 12-13)
t12 = LS[12] - 0.3
cam(t12, S12)
headline(S12, 300, X["h12"], t12 + 0.1, kicker=X["k12"], hl_t=kk("lim") - 0.4, size=118)
tag(S12, 70, 860, X["t12a"], early(kk("inv") - 0.3, 12, 1.2), "", 56)
tag(S12, 70, 1030, X["t12b"], kk("lim") - 0.3, "acc", 56)

t_end = kk("abo") - 0.6
cam(t_end, "all")

build(
    chapters=[("01", X["chap"][0], 0, LS[3]), ("02", X["chap"][1], LS[3], LS[8]), ("03", X["chap"][2], LS[8], DUR_)],
    suppress=SUP + [(kk("abo") - 0.7, DUR_)],
    endcard={"kicker": X["end"][0], "title": X["end"][1], "button": X["end"][2],
             "stickers": [("jesus-portrait", 30, 1450, 420, -4), ("rouleau", 800, 1480, 220, 5)]},
    endcard_t=kk("abo") - 0.1,
    music_volume=0.075,
    pulse_volume=0.05,
    retention=True,
)
print("MANQUES:", MANQUES)
