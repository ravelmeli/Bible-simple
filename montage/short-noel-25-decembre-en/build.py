"""Short « Jésus est-il né le 25 décembre ? » (actualité, cycle 3) — style 02, 9:16.

Même fichier dans les trois dossiers (short-noel-25-decembre = FR, -en, -it) : la langue vient du nom du dossier.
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
THEME = {"brand": BRAND, "title": BRAND + " - Noël 25 décembre - style 02", "lang": LANG,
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
    K = dict(hook=(1, "décembre"), jour2=(2, "jour"), mois2=(2, "mois"), q3=(3, "Jésus"), v3=(3, "verset"), regne=(4, "règne"), date4=(4, "date"),
             luc5=(5, "Luc"), q5=(5, "Il"), indice=(6, "indice"), saison=(6, "saison"), dec7=(7, "décembre"),
             rome=(8, "Rome"), siecle=(8, "quatrième"), trois=(8, "trois"), hyp=(9, "hypothèses"), mars=(9, "mars"), sol=(9, "solstice"), deb=(10, "débattent"),
             dit=(11, "dit"), beth=(11, "Bethléhem"), her=(11, "Hérode"), berg=(11, "bergers"), luc12=(12, "Luc"), q12=(12, "Aujourd'hui"),
             nepas=(13, "pas"), jour13=(13, "jour"), trad=(14, "tradition"), cal=(15, "calendrier"), ne=(15, "né"), abo=(16, "Abonne-toi"))
    X = dict(h1=["Jésus est-il né", "le [25 décembre] ?"], k1="Ce que dit la Bible", st1="Aucune date",
             h2=["Aucun [jour]", "Aucun mois"], k2="Dans les Évangiles", t2a="Pas de jour", t2b="Pas de mois",
             h3=["[Matthieu] 2.1"], k3="Premier passage", r3="Matthieu 2.1 · Louis Segond 1910", q3="« Jésus étant né à Bethléhem en Judée, au temps du roi Hérode… »",
             h4=["Un [règne],", "pas une date"], k4="Au temps du roi Hérode", t4a="Une époque", t4b="Pas un jour précis",
             h5=["[Luc] 2.8"], k5="Deuxième passage", r5="Luc 2.8 · Louis Segond 1910", q5="« Il y avait, dans cette même contrée, des bergers qui passaient dans les champs les veilles de la nuit pour garder leurs troupeaux. »",
             h6=["Un [indice] ?"], k6="La saison", t6a="Le texte ne le dit pas", t6b="Aucune date à en tirer",
             h7=["Le [25 décembre],", "d'où ça vient ?"], k7="L'origine de la date", st7="Rome", t7a="Quatrième siècle", t7b="Plus de 300 ans après",
             h8=["[Hypothèses],", "pas certitudes"], k8="Pourquoi ce jour ?", st8="Hypothèse", t8a="Un calcul depuis le 25 mars", t8b="Fêtes romaines du solstice", c8="Les historiens en débattent",
             h9=["Ce que le texte", "[dit]"], k9="À propos de la naissance", t9a="Né à Bethléhem", t9b="Au temps d'Hérode", t9c="Des bergers prévenus",
             h10=["Luc [2.11]"], k10="La nouvelle", r10="Luc 2.11 · Louis Segond 1910", q10="« Aujourd'hui, dans la ville de David, il vous est né un Sauveur, qui est le Christ, le Seigneur. »",
             h11=["Ce qu'il", "[ne dit pas]"], k11="Le jour de la naissance", t11a="Le jour exact", c11="Noël le 25 décembre : une tradition de l'Église",
             h12=["Ce qui [compte]"], k12="Pour les Évangiles", t12a="Pas le calendrier", t12b="Celui qui est né",
             end=("Abonne-toi", "La Bible<br />[Simple]", "S'abonner"), chap=("Les textes", "L'origine du 25 décembre", "Ce qui compte"))
elif LANG == "en":
    K = dict(hook=(1, "December"), jour2=(2, "day"), mois2=(2, "month"), q3=(3, "Now"), v3=(3, "verse"), regne=(4, "reign"), date4=(4, "date"),
             luc5=(5, "Luke"), q5=(5, "There"), indice=(6, "hint"), saison=(6, "season"), dec7=(7, "December"),
             rome=(8, "Rome"), siecle=(8, "fourth"), trois=(8, "three"), hyp=(9, "hypotheses"), mars=(9, "March"), sol=(9, "midwinter"), deb=(10, "debate"),
             dit=(11, "says"), beth=(11, "Bethlehem"), her=(11, "Herod"), berg=(11, "shepherds"), luc12=(12, "Luke"), q12=(12, "For"),
             nepas=(13, "doesn't"), jour13=(13, "day"), trad=(14, "tradition"), cal=(15, "calendar"), ne=(15, "born"), abo=(16, "Subscribe"))
    X = dict(h1=["Was Jesus born", "on [December 25] ?"], k1="What the Bible says", st1="No date",
             h2=["No [day]", "No month"], k2="In the Gospels", t2a="No day", t2b="No month",
             h3=["[Matthew] 2:1"], k3="First passage", r3="Matthew 2:1 · World English Bible", q3="“Now when Jesus was born in Bethlehem of Judea in the days of King Herod…”",
             h4=["A [reign],", "not a date"], k4="In the days of King Herod", t4a="A period", t4b="Not a precise day",
             h5=["[Luke] 2:8"], k5="Second passage", r5="Luke 2:8 · World English Bible", q5="“There were shepherds in the same country staying in the field, and keeping watch by night over their flock.”",
             h6=["A [hint] ?"], k6="The season", t6a="The text doesn't say so", t6b="No date to draw from it",
             h7=["[December 25],", "where from?"], k7="Origin of the date", st7="Rome", t7a="Fourth century", t7b="300+ years later",
             h8=["[Hypotheses],", "not certainties"], k8="Why that day?", st8="Hypothesis", t8a="A calculation from March 25", t8b="Roman midwinter festivals", c8="Historians still debate it",
             h9=["What the text", "[says]"], k9="About the birth", t9a="Born in Bethlehem", t9b="In the days of Herod", t9c="Shepherds told the news",
             h10=["Luke [2:11]"], k10="The news", r10="Luke 2:11 · World English Bible", q10="“For there is born to you today, in David's city, a Savior, who is Christ the Lord.”",
             h11=["What it", "[doesn't say]"], k11="The day of the birth", t11a="The exact day", c11="Christmas on December 25: a tradition of the Church",
             h12=["What [matters]"], k12="For the Gospels", t12a="Not the calendar", t12b="The one who was born",
             end=("Subscribe", "Faith<br />[Engineering]", "Subscribe"), chap=("The texts", "Origin of December 25", "What matters"))
else:
    K = dict(hook=(1, "dicembre"), jour2=(2, "giorno"), mois2=(2, "mese"), q3=(3, "Or"), v3=(3, "versetto"), regne=(4, "regno"), date4=(4, "data"),
             luc5=(5, "Luca"), q5=(5, "Or"), indice=(6, "indizio"), saison=(6, "stagione"), dec7=(7, "dicembre"),
             rome=(8, "Roma"), siecle=(8, "quarto"), trois=(8, "trecento"), hyp=(9, "ipotesi"), mars=(9, "marzo"), sol=(9, "solstizio"), deb=(10, "discutono"),
             dit=(11, "dice"), beth=(11, "Betleem"), her=(11, "Erode"), berg=(11, "pastori"), luc12=(12, "Luca"), q12=(12, "Oggi"),
             nepas=(13, "non"), jour13=(13, "giorno"), trad=(14, "tradizione"), cal=(15, "calendario"), ne=(15, "nato"), abo=(16, "Iscriviti"))
    X = dict(h1=["Gesù è nato", "il [25 dicembre] ?"], k1="Cosa dice la Bibbia", st1="Nessuna data",
             h2=["Nessun [giorno]", "Nessun mese"], k2="Nei Vangeli", t2a="Nessun giorno", t2b="Nessun mese",
             h3=["[Matteo] 2,1"], k3="Primo passo", r3="Matteo 2,1 · Riveduta", q3="« Or essendo Gesù nato in Betleem di Giudea, ai dì del re Erode… »",
             h4=["Un [regno],", "non una data"], k4="Ai dì del re Erode", t4a="Un'epoca", t4b="Non un giorno preciso",
             h5=["[Luca] 2,8"], k5="Secondo passo", r5="Luca 2,8 · Riveduta", q5="« Or in quella medesima contrada v'eran de' pastori che stavano ne' campi e facean di notte la guardia al loro gregge. »",
             h6=["Un [indizio] ?"], k6="La stagione", t6a="Il testo non lo dice", t6b="Nessuna data da ricavare",
             h7=["Il [25 dicembre],", "da dove viene?"], k7="L'origine della data", st7="Roma", t7a="Quarto secolo", t7b="Oltre 300 anni dopo",
             h8=["[Ipotesi],", "non certezze"], k8="Perché quel giorno?", st8="Ipotesi", t8a="Un calcolo dal 25 marzo", t8b="Feste romane del solstizio", c8="Gli storici ne discutono ancora",
             h9=["Ciò che il testo", "[dice]"], k9="Sulla nascita", t9a="Nato a Betleem", t9b="Ai tempi di Erode", t9c="Pastori avvisati",
             h10=["Luca [2,11]"], k10="La notizia", r10="Luca 2,11 · Riveduta", q10="« Oggi, nella città di Davide, v'è nato un Salvatore, che è Cristo, il Signore. »",
             h11=["Ciò che", "[non dice]"], k11="Il giorno della nascita", t11a="Il giorno esatto", c11="Natale il 25 dicembre: una tradizione della Chiesa",
             h12=["Ciò che [conta]"], k12="Per i Vangeli", t12a="Non il calendario", t12b="Colui che è nato",
             end=("Iscriviti", "La Bibbia<br />[Semplice]", "Iscriviti"), chap=("I testi", "L'origine del 25 dicembre", "Ciò che conta"))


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
headline(S1, 300, X["h1"], 0.0, kicker=X["k1"], hl_t=kk("hook") - 0.3, size=118)
sticker(S1, "livres", 740, 760, 240, 0.0, rot=-3, instant=True)
stamp(S1, 120, 1230, X["st1"], early(kk("hook") + 0.9, 1, 3.0), rot=-3, size=54)
hit(kk("hook"), 0.9)

# --- S2 : ni jour ni mois (ligne 2)
t2 = LS[2] - 0.3
cam(t2, S2)
headline(S2, 300, X["h2"], t2 + 0.1, kicker=X["k2"], hl_t=kk("jour2") - 0.3, size=118)
tag(S2, 70, 860, X["t2a"], kk("jour2") - 0.2, "", 56)
tag(S2, 70, 1030, X["t2b"], kk("mois2") - 0.2, "acc", 56)

# --- S3 : Matthieu 2.1 (ligne 3)
SUP = [quote_station(S3, 3, 3, "q3", kk("v3") - 0.1, 130, 56, "rouleau")]

# --- S4 : un règne, pas une date (ligne 4)
t4 = LS[4] - 0.3
cam(t4, S4)
headline(S4, 300, X["h4"], t4 + 0.1, kicker=X["k4"], hl_t=kk("regne") - 0.3, size=118)
tag(S4, 70, 860, X["t4a"], early(kk("regne") + 0.2, 4, 1.2), "", 56)
tag(S4, 70, 1030, X["t4b"], kk("date4") - 0.3, "acc", 56)

# --- S5 : Luc 2.8 (ligne 5)
SUP.append(quote_station(S5, 5, 5, "q5", kk("luc5") - 0.1, 130, 50, "veilleur"))

# --- S6 : un indice ? (ligne 6)
t6 = LS[6] - 0.3
cam(t6, S6)
headline(S6, 300, X["h6"], t6 + 0.1, kicker=X["k6"], hl_t=kk("indice") - 0.3, size=130)
tag(S6, 70, 860, X["t6a"], early(kk("saison") + 0.4, 6, 2.2), "", 52)
tag(S6, 70, 1030, X["t6b"], LS[6] + (LS[7] - LS[6]) * 0.62, "acc", 52)

# --- S7 : d'où vient le 25 décembre ? (lignes 7-8)
t7 = LS[7] - 0.3
cam(t7, S7)
headline(S7, 300, X["h7"], t7 + 0.1, kicker=X["k7"], hl_t=kk("dec7") - 0.3, size=104)
sticker(S7, "soldat", 760, 640, 200, LS[8] + 0.2, rot=3)
stamp(S7, 120, 900, X["st7"], kk("rome") - 0.3, rot=-3, size=60)
tag(S7, 70, 1100, X["t7a"], kk("siecle") - 0.2, "", 54)
tag(S7, 70, 1270, X["t7b"], kk("trois") - 0.2, "acc", 54)

# --- S8 : hypothèses (lignes 9-10)
t8 = LS[9] - 0.3
cam(t8, S8)
headline(S8, 300, X["h8"], t8 + 0.1, kicker=X["k8"], hl_t=kk("hyp") - 0.3, size=104)
stamp(S8, 120, 880, X["st8"], kk("hyp") + 0.0, rot=-3, size=54)
tag(S8, 70, 1050, X["t8a"], kk("mars") - 0.5, "", 50)
tag(S8, 70, 1220, X["t8b"], kk("sol") - 0.5, "acc", 50)
c8 = put(S8, 70, 1400, X["c8"], "card", "width:940px;font-size:52px")
blur_in(c8, kk("deb") - 0.3, 14)

# --- S9 : ce que le texte dit (ligne 11)
t9 = LS[11] - 0.3
cam(t9, S9)
headline(S9, 300, X["h9"], t9 + 0.1, kicker=X["k9"], hl_t=kk("dit") - 0.3, size=104)
tag(S9, 70, 860, X["t9a"], kk("beth") - 0.4, "", 54)
tag(S9, 70, 1030, X["t9b"], kk("her") - 0.4, "", 54)
tag(S9, 70, 1200, X["t9c"], kk("berg") - 0.4, "acc", 54)

# --- S10 : Luc 2.11 (ligne 12)
SUP.append(quote_station(S10, 10, 12, "q12", kk("luc12") - 0.1, 130, 54, "porte-ville"))

# --- S11 : ce qu'il ne dit pas (lignes 13-14)
t11 = LS[13] - 0.3
cam(t11, S11)
headline(S11, 300, X["h11"], t11 + 0.1, kicker=X["k11"], hl_t=kk("nepas") - 0.3, size=104)
tag(S11, 70, 860, X["t11a"], kk("jour13") - 0.4, "acc", 56)
c11 = put(S11, 70, 1100, X["c11"], "card", "width:940px;font-size:52px")
blur_in(c11, kk("trad") - 0.8, 14)

# --- S12 : l'essentiel (lignes 15-16)
t12 = LS[15] - 0.3
cam(t12, S12)
headline(S12, 300, X["h12"], t12 + 0.1, kicker=X["k12"], hl_t=kk("cal") - 0.5, size=130)
tag(S12, 70, 860, X["t12a"], kk("cal") - 0.3, "", 56)
tag(S12, 70, 1030, X["t12b"], kk("ne") - 0.3, "acc", 56)

t_end = kk("abo") - 0.6
cam(t_end, "all")

build(
    chapters=[("01", X["chap"][0], 0, LS[7]), ("02", X["chap"][1], LS[7], LS[11]), ("03", X["chap"][2], LS[11], DUR_)],
    suppress=SUP + [(kk("abo") - 0.7, DUR_)],
    endcard={"kicker": X["end"][0], "title": X["end"][1], "button": X["end"][2],
             "stickers": [("jesus-portrait", 30, 1450, 420, -4), ("veilleur", 800, 1480, 220, 5)]},
    endcard_t=kk("abo") - 0.1,
    music_volume=0.075,
    pulse_volume=0.05,
    retention=True,
)
print("MANQUES:", MANQUES)
