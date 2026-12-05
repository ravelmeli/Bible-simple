"""Short « Jérémie 29.11 » (n° 43) — style 02, 9:16.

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
THEME = {"brand": BRAND, "title": BRAND + " - Jérémie 29.11 - style 02", "lang": LANG,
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
    K = dict(hook=(1, "exilés"), v2=(2, "Verset"), q2=(2, "Car"), adr=(3, "vraiment"), lettre=(4, "lettre"), capt=(4, "captifs"),
             v4=(5, "Bâtissez"), q4=(5, "Bâtissez"), inst=(6, "installez-vous"), long=(6, "longtemps"),
             v6=(7, "Verset"), q6=(7, "Dès"), prom=(8, "promis"), exil=(8, "exil"), ans=(8, "soixante-dix"),
             non=(9, "Non"), paix=(9, "paix"), ep=(9, "épreuve"), v9=(10, "verset"), q9=(10, "Vous"),
             dit=(11, "dit"), p11=(11, "paix"), ex11=(11, "exilés"), ech=(11, "échéance"),
             nepas=(12, "pas"), mot=(12, "mot"), gar=(12, "garantit"), pol=(13, "polémique"), abo=(14, "abonne-toi"))
    X = dict(h1=["Écrit à des", "[exilés]"], k1="Jérémie 29.11", st1="70 ans",
             h2=["Jérémie [29.11]"], k2="Le verset cité partout", r2="Jérémie 29.11 · Louis Segond 1910", q2="« Car je connais les projets que j'ai formés sur vous, dit l'Éternel, projets de paix et non de malheur, afin de vous donner un avenir et de l'espérance. »",
             h3=["À qui", "[s'adresse]-il ?"], k3="On le cite partout", t3a="Une lettre de Jérémie", t3b="Aux captifs de Babylone",
             h4=["Jérémie [29.5]"], k4="Premier conseil", r4="Jérémie 29.5 · Louis Segond 1910", q4="« Bâtissez des maisons, et habitez-les ; plantez des jardins, et mangez-en les fruits. »",
             h5=["[Installez]-vous"], k5="Le sens du conseil", t5a="Vous allez rester longtemps",
             h6=["Jérémie [29.10]"], k6="L'échéance", r6="Jérémie 29.10 · Louis Segond 1910", q6="« Dès que soixante-dix ans seront écoulés pour Babylone, je me souviendrai de vous, et j'accomplirai à votre égard ma bonne parole, en vous ramenant dans ce lieu. »",
             h7=["L'avenir [promis]"], k7="D'abord", t7a="Le retour d'exil", t7b="Après 70 ans",
             h8=["Il garde sa [force]"], k8="Faut-il l'écarter ? Non", t8a="Paix et espérance", t8b="Même dans l'épreuve",
             h9=["Jérémie [29.13]"], k9="Le verset suivant", r9="Jérémie 29.13 · Louis Segond 1910", q9="« Vous me chercherez, et vous me trouverez, si vous me cherchez de tout votre cœur. »",
             h10=["Ce que le texte", "[dit]"], k10="Jérémie 29", t10a="Paix et avenir", t10b="Aux exilés de Babylone", t10c="Échéance : 70 ans",
             h11=["Ce qu'il", "[ne dit pas]"], k11="À ne pas ajouter", t11a="Pas mot pour mot pour chacun", t11b="Pas de garantie de réussite", c11="Le verset garde sa force",
             end=("Abonne-toi", "La Bible<br />[Simple]", "S'abonner"), chap=("Une lettre d'exil", "Le conseil et l'échéance", "Ce que dit le texte"))
elif LANG == "en":
    K = dict(hook=(1, "exiles"), v2=(2, "Verse"), q2=(2, "For"), adr=(3, "addressed"), lettre=(4, "letter"), capt=(4, "captives"),
             v4=(5, "Build"), q4=(5, "Build"), inst=(6, "settle"), long=(6, "long"),
             v6=(7, "Verse"), q6=(7, "After"), prom=(8, "promised"), exil=(8, "exile"), ans=(8, "seventy"),
             non=(9, "No"), paix=(9, "peace"), ep=(9, "hardship"), v9=(10, "verse"), q9=(10, "You"),
             dit=(11, "says"), p11=(11, "peace"), ex11=(11, "exiles"), ech=(11, "deadline"),
             nepas=(12, "not"), mot=(12, "word"), gar=(12, "guarantees"), pol=(13, "controversy"), abo=(14, "subscribe"))
    X = dict(h1=["Written to", "[exiles]"], k1="Jeremiah 29:11", st1="70 years",
             h2=["Jeremiah [29:11]"], k2="The verse quoted everywhere", r2="Jeremiah 29:11 · World English Bible", q2="“For I know the thoughts that I think toward you,” says Yahweh, “thoughts of peace, and not of evil, to give you hope and a future.”",
             h3=["Who is it", "[addressed] to?"], k3="Quoted everywhere", t3a="A letter from Jeremiah", t3b="To the captives in Babylon",
             h4=["Jeremiah [29:5]"], k4="First advice", r4="Jeremiah 29:5 · World English Bible", q4="“Build houses and dwell in them. Plant gardens and eat their fruit.”",
             h5=["[Settle] down"], k5="What the advice means", t5a="You will be there a long time",
             h6=["Jeremiah [29:10]"], k6="The deadline", r6="Jeremiah 29:10 · World English Bible", q6="“After seventy years are accomplished for Babylon, I will visit you and perform my good word toward you, in causing you to return to this place.”",
             h7=["The future [promised]"], k7="First of all", t7a="The return from exile", t7b="After 70 years",
             h8=["It keeps its [strength]"], k8="Should we set it aside? No", t8a="Peace and hope", t8b="Even in hardship",
             h9=["Jeremiah [29:13]"], k9="The next verse", r9="Jeremiah 29:13 · World English Bible", q9="“You shall seek me, and find me, when you search for me with all your heart.”",
             h10=["What the text", "[says]"], k10="Jeremiah 29", t10a="Peace and a future", t10b="To the exiles of Babylon", t10c="Deadline: 70 years",
             h11=["What it", "[does not say]"], k11="Not to add", t11a="Not word for word for everyone", t11b="No guarantee of success", c11="The verse keeps its strength",
             end=("Subscribe", "Faith<br />[Engineering]", "Subscribe"), chap=("A letter to exiles", "Advice and deadline", "What the text says"))
else:
    K = dict(hook=(1, "esiliati"), v2=(2, "Versetto"), q2=(2, "Poiché"), adr=(3, "davvero"), lettre=(4, "lettera"), capt=(4, "deportati"),
             v4=(5, "versetto"), q4=(5, "Fabbricate"), inst=(6, "stabilitevi"), long=(6, "lungo"),
             v6=(7, "Versetto"), q6=(7, "Quando"), prom=(8, "promesso"), exil=(8, "esilio"), ans=(8, "settant'anni"),
             non=(9, "No"), paix=(9, "pace"), ep=(9, "prova"), v9=(10, "versetto"), q9=(10, "Voi"),
             dit=(11, "dice"), p11=(11, "pace"), ex11=(11, "esiliati"), ech=(11, "scadenza"),
             nepas=(12, "non"), mot=(12, "parola"), gar=(12, "garantisca"), pol=(13, "polemica"), abo=(14, "iscriviti"))
    X = dict(h1=["Scritto a degli", "[esiliati]"], k1="Geremia 29,11", st1="70 anni",
             h2=["Geremia [29,11]"], k2="Il versetto citato ovunque", r2="Geremia 29,11 · Riveduta", q2="« Poiché io so i pensieri che medito per voi, dice l'Eterno: pensieri di pace e non di male, per darvi un avvenire e una speranza. »",
             h3=["A chi è", "[rivolto]?"], k3="Lo si cita ovunque", t3a="Una lettera di Geremia", t3b="Ai deportati a Babilonia",
             h4=["Geremia [29,5]"], k4="Primo consiglio", r4="Geremia 29,5 · Riveduta", q4="« Fabbricate delle case e abitatele; piantate de' giardini e mangiatene il frutto. »",
             h5=["[Stabilitevi]"], k5="Il senso del consiglio", t5a="Resterete a lungo",
             h6=["Geremia [29,10]"], k6="La scadenza", r6="Geremia 29,10 · Riveduta", q6="« Quando settant'anni saranno compiuti per Babilonia, io vi visiterò e manderò ad effetto per voi la mia buona parola, facendovi tornare in questo luogo. »",
             h7=["Il futuro [promesso]"], k7="Anzitutto", t7a="Il ritorno dall'esilio", t7b="Dopo 70 anni",
             h8=["Conserva la sua [forza]"], k8="Va scartato? No", t8a="Pace e speranza", t8b="Anche nella prova",
             h9=["Geremia [29,13]"], k9="Il versetto seguente", r9="Geremia 29,13 · Riveduta", q9="« Voi mi cercherete e mi troverete, perché mi cercherete con tutto il vostro cuore. »",
             h10=["Ciò che il testo", "[dice]"], k10="Geremia 29", t10a="Pace e avvenire", t10b="Agli esiliati di Babilonia", t10c="Scadenza: 70 anni",
             h11=["Ciò che", "[non dice]"], k11="Da non aggiungere", t11a="Non parola per parola per tutti", t11b="Nessuna garanzia di successo", c11="Il versetto conserva la sua forza",
             end=("Iscriviti", "La Bibbia<br />[Semplice]", "Iscriviti"), chap=("Una lettera ai deportati", "Consiglio e scadenza", "Ciò che dice il testo"))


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
stamp(S1, 120, 1230, X["st1"], early(kk("hook") + 0.6, 1, 4.0), rot=-3, size=54)
hit(kk("hook"), 0.9)

SUP = [quote_station(S2, 2, 2, "q2", kk("v2") - 0.1, 130, 50, "scribe")]

# --- S3 : à qui s'adresse-t-il ? (lignes 3-4)
t3 = LS[3] - 0.3
cam(t3, S3)
headline(S3, 300, X["h3"], t3 + 0.1, kicker=X["k3"], hl_t=kk("adr") - 0.3, size=104)
tag(S3, 70, 860, X["t3a"], early(kk("lettre") - 0.5, 3, 1.6), "", 54)
tag(S3, 70, 1030, X["t3b"], kk("capt") - 0.5, "acc", 54)

SUP.append(quote_station(S4, 4, 5, "q4", kk("v4") - 0.1, 130, 54, "porte-ville"))

# --- S5 : installez-vous (ligne 6)
t5 = LS[6] - 0.3
cam(t5, S5)
headline(S5, 300, X["h5"], t5 + 0.1, kicker=X["k5"], hl_t=kk("inst") - 0.3, size=130)
tag(S5, 70, 860, X["t5a"], kk("long") - 0.9, "acc", 56)

SUP.append(quote_station(S6, 6, 7, "q6", kk("v6") - 0.1, 130, 50, "pretre"))

# --- S7 : l'avenir promis (ligne 8)
t7 = LS[8] - 0.3
cam(t7, S7)
headline(S7, 300, X["h7"], t7 + 0.1, kicker=X["k7"], hl_t=kk("prom") - 0.3, size=130)
tag(S7, 70, 860, X["t7a"], early(kk("exil") - 0.4, 8, 1.3), "", 56)
tag(S7, 70, 1030, X["t7b"], kk("ans") - 0.4, "acc", 56)

# --- S8 : il garde sa force (ligne 9)
t8 = LS[9] - 0.3
cam(t8, S8)
headline(S8, 300, X["h8"], t8 + 0.1, kicker=X["k8"], hl_t=kk("non") - 0.2, size=112)
tag(S8, 70, 860, X["t8a"], early(kk("paix") - 0.4, 9, 1.3), "", 56)
tag(S8, 70, 1030, X["t8b"], early(kk("ep") - 0.6, 9, 3.2), "acc", 56)

SUP.append(quote_station(S9, 9, 10, "q9", kk("v9") - 0.1, 130, 54, "veilleur"))

# --- S10 : ce que le texte dit (ligne 11)
t10 = LS[11] - 0.3
cam(t10, S10)
headline(S10, 300, X["h10"], t10 + 0.1, kicker=X["k10"], hl_t=kk("dit") - 0.3, size=104)
tag(S10, 70, 860, X["t10a"], early(kk("p11") - 0.4, 11, 1.3), "", 54)
tag(S10, 70, 1030, X["t10b"], kk("ex11") - 0.4, "", 54)
tag(S10, 70, 1200, X["t10c"], kk("ech") - 0.5, "acc", 54)

# --- S11 : ce qu'il ne dit pas (lignes 12-13)
t11 = LS[12] - 0.3
cam(t11, S11)
headline(S11, 300, X["h11"], t11 + 0.1, kicker=X["k11"], hl_t=kk("nepas") - 0.3, size=104)
tag(S11, 70, 860, X["t11a"], early(kk("mot") - 0.5, 12, 1.5), "", 50)
tag(S11, 70, 1030, X["t11b"], kk("gar") - 0.5, "acc", 50)
c11 = put(S11, 70, 1230, X["c11"], "card", "width:940px;font-size:48px")
blur_in(c11, early(kk("pol") - 0.2, 13, 1.8), 14)
fade(c11, kk("abo") - 1.1)

t_end = kk("abo") - 0.6
cam(t_end, "all")

build(
    chapters=[("01", X["chap"][0], 0, LS[4]), ("02", X["chap"][1], LS[4], LS[8]), ("03", X["chap"][2], LS[8], DUR_)],
    suppress=SUP + [(kk("abo") - 0.7, DUR_)],
    endcard={"kicker": X["end"][0], "title": X["end"][1], "button": X["end"][2],
             "stickers": [("ancien", 30, 1450, 420, -4), ("scribe", 800, 1480, 220, 5)]},
    endcard_t=kk("abo") - 0.1,
    music_volume=0.075,
    pulse_volume=0.05,
    retention=True,
)
print("MANQUES:", MANQUES)
