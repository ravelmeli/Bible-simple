"""Short « Plus de bonheur à donner qu'à recevoir » (actualité, Téléthon) — style 02, 9:16.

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
THEME = {"brand": BRAND, "title": BRAND + " - Donner Recevoir - style 02", "lang": LANG,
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
    K = dict(pas=(1, "aucun"), tele=(2, "Téléthon"), vient=(2, "vient"), mat=(3, "Matthieu"), marc=(3, "Marc"), luc=(3, "Luc"), jean=(3, "Jean"),
             actes=(4, "Actes"), paul=(5, "Paul"), mains=(5, "mains"), q5=(6, "Vous"), v34=(6, "Verset"), q6=(7, "Il"), v35=(7, "Puis"),
             selon=(8, "Selon"), abs=(8, "rapportent"), comment=(9, "Comment"), pasdit=(9, "dit"), cherch=(9, "chercheurs"),
             q9=(10, "Que"), cor=(10, "Corinthiens"), ress=(11, "ressort"), libr=(11, "librement"), joie=(11, "joie"), bible=(12, "Bible"),
             abo=(13, "abonne-toi"))
    X = dict(h1=["Pas dans les", "[Évangiles]"], k1="« Plus de bonheur à donner »", st1="Attribuée à Jésus",
             h2=["D'où [vient]-elle ?"], k2="Ce week-end : le Téléthon", t2a="Pas dans Matthieu", t2b="Pas dans Marc", t2c="Ni dans Luc, ni dans Jean",
             h3=["[Actes] 20.35"], k3="Ailleurs dans la Bible", t3="Le livre des Actes des Apôtres",
             h4=["[Paul] à Éphèse"], k4="Avant de partir", t4a="Il parle aux responsables", t4b="Il a travaillé de ses mains",
             h5=["Actes [20.34]"], k5="Premier verset", r5="Actes 20.34 · Louis Segond 1910", q5="« Vous savez vous-mêmes que ces mains ont pourvu à mes besoins et à ceux des personnes qui étaient avec moi. »",
             h6=["Actes [20.35]"], k6="La phrase", r6="Actes 20.35 · Louis Segond 1910", q6="« Il faut soutenir les faibles, et se rappeler les paroles du Seigneur, qui a dit lui-même : Il y a plus de bonheur à donner qu'à recevoir. »",
             h7=["Une parole [absente]"], k7="Selon Paul", t7a="Elle vient de Jésus", t7b="Mais pas des 4 Évangiles",
             h8=["Comment Paul la [connaît] ?"], k8="Le texte ne le dit pas", st8="Hypothèse", t8="Tradition orale, selon des chercheurs",
             h9=["2 [Corinthiens] 9.7"], k9="Un texte voisin", r9="2 Corinthiens 9.7 · Louis Segond 1910", q9="« Que chacun donne comme il l'a résolu en son cœur, sans tristesse ni contrainte ; car Dieu aime celui qui donne avec joie. »",
             h10=["Donner [librement]"], k10="Ce qui ressort", t10a="Sans contrainte", t10b="Avec joie",
             h11=["Dans la [Bible]"], k11="Pas dans un Évangile", c11="Attribuée à Jésus par Paul",
             end=("Abonne-toi", "La Bible<br />[Simple]", "S'abonner"), chap=("Pas dans les Évangiles", "Actes 20", "Donner"))
elif LANG == "en":
    K = dict(pas=(1, "none"), tele=(2, "season"), vient=(2, "come"), mat=(3, "Matthew"), marc=(3, "Mark"), luc=(3, "Luke"), jean=(3, "John"),
             actes=(4, "Acts"), paul=(5, "Paul"), mains=(5, "hands"), q5=(6, "You"), v34=(6, "Verse"), q6=(7, "you"), v35=(7, "Then"),
             selon=(8, "According"), abs=(8, "record"), comment=(9, "How"), pasdit=(9, "say"), cherch=(9, "scholars"),
             q9=(10, "Let"), cor=(10, "Corinthians"), ress=(11, "stands"), libr=(11, "freely"), joie=(11, "joy"), bible=(12, "Bible"),
             abo=(13, "subscribe"))
    X = dict(h1=["Not in the", "[Gospels]"], k1="“More blessed to give”", st1="Attributed to Jesus",
             h2=["Where does it [come] from?"], k2="The season of giving", t2a="Not in Matthew", t2b="Not in Mark", t2c="Not in Luke, not in John",
             h3=["[Acts] 20:35"], k3="Elsewhere in the Bible", t3="The book of Acts",
             h4=["[Paul] in Ephesus"], k4="Before leaving", t4a="He speaks to the leaders", t4b="He worked with his own hands",
             h5=["Acts [20:34]"], k5="First verse", r5="Acts 20:34 · World English Bible", q5="“You yourselves know that these hands served my necessities, and those who were with me.”",
             h6=["Acts [20:35]"], k6="The sentence", r6="Acts 20:35 · World English Bible", q6="“...you ought to help the weak, and to remember the words of the Lord Jesus, that he himself said, ‘It is more blessed to give than to receive.’”",
             h7=["A saying [absent]"], k7="According to Paul", t7a="It comes from Jesus", t7b="But not from the 4 Gospels",
             h8=["How does Paul [know] it?"], k8="The text does not say", st8="Hypothesis", t8="Oral tradition, per scholars",
             h9=["2 [Corinthians] 9:7"], k9="A neighboring text", r9="2 Corinthians 9:7 · World English Bible", q9="“Let each man give according as he has determined in his heart; not grudgingly, or under compulsion; for God loves a cheerful giver.”",
             h10=["Give [freely]"], k10="What stands out", t10a="Without compulsion", t10b="With joy",
             h11=["In the [Bible]"], k11="Not in a Gospel", c11="Attributed to Jesus by Paul",
             end=("Subscribe", "Faith<br />[Engineering]", "Subscribe"), chap=("Not in the Gospels", "Acts 20", "Giving"))
else:
    K = dict(pas=(1, "nessuno"), tele=(2, "tempo"), vient=(2, "viene"), mat=(3, "Matteo"), marc=(3, "Marco"), luc=(3, "Luca"), jean=(3, "Giovanni"),
             actes=(4, "Atti"), paul=(5, "Paolo"), mains=(5, "mani"), q5=(6, "Voi"), v34=(6, "Versetto"), q6=(7, "bisogna"), v35=(7, "Poi"),
             selon=(8, "Secondo"), abs=(8, "riportano"), comment=(9, "Come"), pasdit=(9, "dice"), cherch=(9, "studiosi"),
             q9=(10, "Dia"), cor=(10, "Corinzi"), ress=(11, "emerge"), libr=(11, "liberamente"), joie=(11, "gioia"), bible=(12, "Bibbia"),
             abo=(13, "iscriviti"))
    X = dict(h1=["Non nei", "[Vangeli]"], k1="« Più felice cosa è il dare »", st1="Attribuita a Gesù",
             h2=["Da dove [viene]?"], k2="Il tempo del dono", t2a="Non in Matteo", t2b="Non in Marco", t2c="Né in Luca, né in Giovanni",
             h3=["[Atti] 20,35"], k3="Altrove nella Bibbia", t3="Il libro degli Atti",
             h4=["[Paolo] a Efeso"], k4="Prima di partire", t4a="Parla ai responsabili", t4b="Ha lavorato con le sue mani",
             h5=["Atti [20,34]"], k5="Primo versetto", r5="Atti 20,34 · Riveduta", q5="«Voi stessi sapete che queste mani hanno provveduto ai bisogni miei e di coloro che eran meco.»",
             h6=["Atti [20,35]"], k6="La frase", r6="Atti 20,35 · Riveduta", q6="«bisogna venire in aiuto ai deboli, e ricordarsi delle parole del Signor Gesù, il quale disse egli stesso: Più felice cosa è il dare che il ricevere.»",
             h7=["Una parola [assente]"], k7="Secondo Paolo", t7a="Viene da Gesù", t7b="Ma non dai 4 Vangeli",
             h8=["Come la [conosce] Paolo?"], k8="Il testo non lo dice", st8="Ipotesi", t8="Tradizione orale, secondo studiosi",
             h9=["2 [Corinzi] 9,7"], k9="Un testo vicino", r9="2 Corinzi 9,7 · Riveduta", q9="«Dia ciascuno secondo che ha deliberato in cuor suo; non di mala voglia, né per forza perché Iddio ama un donatore allegro.»",
             h10=["Dare [liberamente]"], k10="Ciò che emerge", t10a="Senza costrizione", t10b="Con gioia",
             h11=["Nella [Bibbia]"], k11="Non in un Vangelo", c11="Attribuita a Gesù da Paolo",
             end=("Iscriviti", "La Bibbia<br />[Semplice]", "Iscriviti"), chap=("Non nei Vangeli", "Atti 20", "Dare"))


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
headline(S1, 300, X["h1"], 0.0, kicker=X["k1"], hl_t=kk("pas") - 0.3, size=130)
sticker(S1, "livres", 60, 760, 300, 0.0, rot=-3, instant=True)
stamp(S1, 120, 1230, X["st1"], early(kk("pas") + 0.4, 1, 3.0), rot=-3, size=48)
hit(kk("pas"), 0.9)

# --- S2 : d'où vient-elle ? (lignes 2-3)
t2 = LS[2] - 0.3
cam(t2, S2)
headline(S2, 300, X["h2"], t2 + 0.1, kicker=X["k2"], hl_t=kk("vient") - 0.3, size=100)
tag(S2, 70, 820, X["t2a"], kk("mat") - 0.4, "", 54)
tag(S2, 70, 990, X["t2b"], kk("marc") - 0.4, "", 54)
tag(S2, 70, 1160, X["t2c"], kk("luc") - 0.4, "acc", 50)

# --- S3 : Actes 20.35 (ligne 4)
t3 = LS[4] - 0.3
cam(t3, S3)
headline(S3, 300, X["h3"], t3 + 0.1, kicker=X["k3"], hl_t=kk("actes") - 0.3, size=130)
sticker(S3, "rouleau", 560, 760, 300, LS[4] + 0.3, rot=3)
tag(S3, 70, 1250, X["t3"], early(kk("actes") - 0.3, 4, 0.9), "acc", 50)

# --- S4 : Paul à Éphèse (ligne 5)
t4 = LS[5] - 0.3
cam(t4, S4)
headline(S4, 300, X["h4"], t4 + 0.1, kicker=X["k4"], hl_t=kk("paul") - 0.3, size=112)
sticker(S4, "scribe", 760, 540, 180, LS[5] + 0.3, rot=3)
tag(S4, 70, 820, X["t4a"], early(kk("paul") + 0.6, 5, 1.6), "", 50)
tag(S4, 70, 990, X["t4b"], kk("mains") - 0.5, "acc", 50)

# --- S5, S6 : les deux versets (lignes 6 et 7)
SUP = [quote_station(S5, 5, 6, "q5", kk("v34") - 0.1, 130, 54, "ancien")]
SUP.append(quote_station(S6, 6, 7, "q6", kk("v35") - 0.1, 130, 50))

# --- S7 : une parole absente (ligne 8)
t7 = LS[8] - 0.3
cam(t7, S7)
headline(S7, 300, X["h7"], t7 + 0.1, kicker=X["k7"], hl_t=kk("abs") - 0.5, size=100)
tag(S7, 70, 820, X["t7a"], early(kk("selon") + 0.4, 8, 1.2), "", 54)
tag(S7, 70, 990, X["t7b"], kk("abs") - 0.7, "acc", 54)

# --- S8 : comment Paul la connaît ? (ligne 9)
t8 = LS[9] - 0.3
cam(t8, S8)
headline(S8, 300, X["h8"], t8 + 0.1, kicker=X["k8"], hl_t=kk("comment") + 0.3, size=100)
stamp(S8, 120, 880, X["st8"], kk("cherch") - 0.6, rot=-3, size=54)
tag(S8, 70, 1100, X["t8"], kk("cherch") - 0.2, "acc", 46)

# --- S9 : 2 Corinthiens 9.7 (ligne 10)
SUP.append(quote_station(S9, 9, 10, "q9", kk("cor") - 0.3, 100, 52, "foule"))

# --- S10 : donner librement (ligne 11)
t10 = LS[11] - 0.3
cam(t10, S10)
headline(S10, 300, X["h10"], t10 + 0.1, kicker=X["k10"], hl_t=kk("libr") - 0.3, size=110)
tag(S10, 70, 820, X["t10a"], early(kk("libr") + 0.4, 11, 1.4), "", 56)
tag(S10, 70, 990, X["t10b"], kk("joie") - 0.4, "acc", 56)

# --- S11 : dans la Bible (ligne 12)
t11 = LS[12] - 0.3
cam(t11, S11)
headline(S11, 300, X["h11"], t11 + 0.1, kicker=X["k11"], hl_t=kk("bible") - 0.3, size=130)
c11 = put(S11, 70, 820, X["c11"], "card", "width:940px;font-size:56px")
blur_in(c11, early(kk("bible") + 0.2, 12, 1.8), 14)

t_end = kk("abo") - 0.6
cam(t_end, "all")

build(
    chapters=[("01", X["chap"][0], 0, LS[4]), ("02", X["chap"][1], LS[4], LS[8]), ("03", X["chap"][2], LS[8], DUR_)],
    suppress=SUP + [(kk("abo") - 0.7, DUR_)],
    endcard={"kicker": X["end"][0], "title": X["end"][1], "button": X["end"][2],
             "stickers": [("scribe", 30, 1450, 420, -4), ("jesus-pied", 800, 1480, 220, 5)]},
    endcard_t=kk("abo") - 0.1,
    music_volume=0.075,
    pulse_volume=0.05,
    retention=True,
)
print("MANQUES:", MANQUES)
