"""Vidéo longue IT « Gesù era a Hanukkà? » — style 02, 16:9.

Construit avec le moteur du kit (kit-style-02/moteur/style02.py), option retention, thème beige.
Lancer : python3 build.py ; node ../../kit-style-02/outils/audit_chevauchements.js . ; npx hyperframes check
"""
import difflib
import json
import os
import re
import sys

from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "kit-style-02", "moteur"))
import style02 as s  # noqa: E402

THEME = {"brand": "La Bibbia Semplice", "title": "La Bibbia Semplice - Hanukkà - style 02", "lang": "it",
         "bg": "#EFE4CC", "ink": "#2B2118", "grey": "#7A6C58", "grey2": "#B3A58D", "line": "#CDBFA3", "tile": "#DDD0B6", "land": "#E2D6BB"}
DUR_ = json.load(open(os.path.join(HERE, "dur.json")))["dur"]
s.setup(here=HERE, duration=DUR_, cols=5, rows=4, fmt="16:9", theme=THEME, bpm=96, zoom=1.15, xmap=(190, 0.8539), ymap=(208, 0.85))
from style02 import *  # noqa: E402,F401,F403
import style02  # noqa: E402

MANQUES = []
SUPP = []


def _norm(t):
    return re.sub(r"[^\wÀ-ÿ]", "", t.lower().replace("’", "").replace("'", ""))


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


PRE = ("", "l", "d", "j", "n", "s", "qu", "c", "m", "t", "dell", "un", "v", "quest", "sant", "tutt")


def A(word, after=0.0, n=0):
    keys = {style02.norm(pre + word) for pre in PRE}
    hits = sorted(w["start"] for w in style02.words if style02.norm(w["text"]) in keys and w["start"] >= after - 0.01)
    if len(hits) > n:
        return hits[n]
    MANQUES.append((word, after, n))
    return max(after, 1.0) + 0.5


def AL(word, line, n=0):
    return A(word, LS[line] - 0.05, n)


def FW(name, w, maxh=385):
    """Largeur d'un autocollant limitée pour que sa hauteur (px de conception) ne dépasse pas maxh."""
    iw, ih = Image.open(os.path.join(HERE, "assets/stickers", name + ".png")).size
    return round(min(w, maxh * iw / ih))


def S_(station, name, x, y, w, t, **kw):
    i, h = sticker(station, name, x, y, FW(name, w), t, **kw)
    return i


def kq(station, x, y, ref_txt, text, line, first, width=1000, size=34, last=None, fade_at=None, n=0):
    t0 = AL(first, line, n) - 0.05
    t1 = (LS[line + 1] - 0.25) if last is None else last
    SUPP.append((t0 - 0.1, t1 + 0.2))
    i = kinetic_quote(station, x, y, ref_txt, text, t0, t1, width=width, size=size)
    fade(i, (LS[line + 1] - 0.4) if fade_at is None else fade_at)
    return i


def E(word, line, dt, early=0.5):
    """Instant d'apparition : le mot moins dt, mais au plus tard LS[ligne] + early (pas de scène vide)."""
    return min(AL(word, line) - dt, LS[line] + early)


def gone(ids, t):
    for _i in ids:
        fade(_i, t)


def card(station, x, y, small, body, t, w=800, size=38, accent=False):
    c = put(station, x, y, f"<small>{small}</small>{body}", "card", f"width:{w}px;font-size:{size}px" + (f";border-color:{ACC}" if accent else ""))
    blur_in(c, t, 14)
    return c


def grab(station, fn):
    n0 = len(style02.NODES.get(station, []))
    fn()
    return list(style02.NODES[station][n0:])


S1, S2, S3, S4, S5 = (0, 0), (1, 0), (2, 0), (3, 0), (4, 0)
S6, S7, S8, S9, S10 = (4, 1), (3, 1), (2, 1), (1, 1), (0, 1)
S11, S12, S13 = (0, 2), (1, 2), (2, 2)
STN = [S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12, S13]
BIB = " · Riveduta"

html.append('<style>'
            f'.word{{font-weight:900;letter-spacing:-3px;line-height:1.05;color:{INK};border-bottom:16px solid {ACC};display:inline-block}}'
            '@font-face{font-family:"Frank Ruhl Libre";src:url("assets/fonts/FrankRuhlLibre.ttf") format("truetype");font-weight:300 900}'
            '.heb{font-family:"Frank Ruhl Libre",serif;direction:rtl;display:inline-block}'
            '.node.card{background:#fff;border:3px solid ' + INK + ';padding:22px 28px 26px;box-sizing:border-box;font-weight:700;line-height:1.3;'
            'box-shadow:8px 8px 0 rgba(43,33,24,.15)}'
            '.card small{display:block;font-size:24px;font-weight:600;letter-spacing:4px;text-transform:uppercase;color:' + THEME["grey"] + ';margin-bottom:8px}'
            '</style>')

# (première ligne, dernière ligne, titre, intertitre, (mot, ligne) du soulignement, autocollant, largeur)
ST = [
    (1, 7, "Una festa che [Gesù] ha vissuto", "Hanukkà", ("Gesù", 1), "jesus-portrait", 230),
    (8, 9, "Giovanni [10.22-23]", "L'unico versetto", ("Giovanni", 8), "livres", 200),
    (10, 16, "La parola [Dedicazione]", "Greco · ebraico", ("chiave", 10), "rouleau", 220),
    (17, 21, "Due secoli [prima] di Gesù", "L'impero di Alessandro", ("secoli", 17), "porte-ville", 220),
    (22, 25, "[Antioco] IV", "Re seleucide", ("Antioco", 22), "soldat", 150),
    (26, 33, "Il Tempio [profanato]", "Verso il 167 a.E.V.", ("precipita", 26), "pretre", 190),
    (34, 38, "La [rivolta] dei Maccabei", "Mattatia · Giuda", ("resistenza", 34), "veilleur", 190),
    (39, 45, "Il 25 di [Chislev]", "164 a.E.V.", ("Chislev", 39), "levite", 190),
    (46, 51, "Non nella [vostra] Bibbia", "Libri deuterocanonici", ("vostra", 46), "scribe", 190),
    (52, 60, "Le [candele]", "Storia e tradizione", ("candele", 52), "sym-balance", 240),
    (61, 70, "Giovanni 10: la [scena]", "Sotto il portico di Salomone", ("scena", 61), "jesus-pied", 190),
    (71, 80, "Una [lettura] possibile", "Ipotesi", ("ipotesi", 75), "docteur-portrait", 190),
    (81, 90, "Che cosa ci dice [Hanukkà]", "Zaccaria 4.6", ("Hanukkà", 83), "ancien", 190),
]

IT = {
    1: [("t", "Una festa di otto giorni", "otto"), ("a", "Quasi nessun cristiano lo sa", "quasi")],
    2: [("t", "Venerdì sera: una prima fiamma", "venerdì"), ("t", "Poi una seconda, una terza…", "terza"), ("a", "Fino a otto", ("otto", 0))],
    3: [("s", "Hanukkà", "Hanukkà"), ("a", "Introvabile nella vostra Bibbia?", "troverete")],
    4: [("a", "Un versetto del Vangelo di Giovanni", "versetto"), ("t", "Quasi di sfuggita", "sfuggita")],
    5: [("t", "Da dove viene questa festa?", "viene"), ("t", "Perché le candele?", "candele"), ("t", "Perché otto giorni?", "giorni"), ("a", "Che cosa fa Gesù nel Tempio?", "Tempio")],
    6: [("t", "Che cosa dice il testo", "testo"), ("t", "Che cosa dice la storia", "storia"), ("a", "Che cosa dice la tradizione", "tradizione")],
    7: [("a", "Cominciamo dal versetto", "versetto")],
    8: [("q", "Giovanni 10.22-23" + BIB, "« In quel tempo ebbe luogo in Gerusalemme la festa della Dedicazione. Era d'inverno, e Gesù passeggiava nel tempio, sotto il portico di Salomone. »", "In")],
    9: [("a", "Una sola frase", "sola"), ("t", "Niente candele, nessun miracolo dell'olio", "olio"), ("t", "Gesù cammina nel Tempio", "cammina")],
    10: [("a", "« Dedicazione » : la chiave", "chiave"), ("c", "Greco · Giovanni 10.22", "εγκαίνια = « inaugurazione »", "enkainia")],
    11: [("c", "Ebraico", "<span class='heb' style='font-size:96px'>חֲנֻכָּה</span> Hanukkà", "Hanukkà"), ("t", "Radice: inaugurare, consacrare", "radice")],
    12: [("c", "Numeri 7", "La dedicazione dell'altare", "altare"), ("t", "« nel giorno in cui fu unto »", "unto")],
    13: [("c", "1 Re 8.63" + BIB, "« …dedicarono la casa dell'Eterno. »", "dedicarono")],
    14: [("c", "Salmo 30" + BIB, "« Cantico per la dedicazione della Casa. »", "Cantico")],
    15: [("a", "Dedicazione: consegnare un luogo santo a Dio", "consegnato")],
    16: [("t", "Quale dedicazione, al tempo di Gesù?", "dedicazione"), ("a", "Perché rifare il Tempio?", "rifarlo")],
    17: [("a", "Due secoli prima di Gesù", "secoli")],
    18: [("t", "Alessandro Magno: un immenso impero", "impero"), ("a", "323 a.E.V.: muore giovane", "323")],
    19: [("t", "Tolomei · Egitto", "Tolomei"), ("t", "Seleucidi · Siria e Mesopotamia", "Seleucidi")],
    20: [("t", "La Giudea, nel mezzo", "Giudea"), ("a", "Verso il 200: sotto i Seleucidi", "200")],
    21: [("t", "Gli ebrei vivono secondo le loro leggi", "leggi"), ("a", "Il sommo sacerdote dirige il Tempio", "dirige")],
    22: [("s", "Antioco IV", "Antioco"), ("t", "Regna dal 175 al 164 a.E.V.", "175"), ("a", "« Epifane »: il dio che si manifesta", "manifesta")],
    23: [("a", "« Epimane »: il pazzo", "pazzo"), ("t", "Un gioco di parole riferito dagli antichi", "gioco")],
    24: [("t", "Una cultura greca per tutto il regno", "greca"), ("a", "Il ginnasio, la lingua, le abitudini", "ginnasio")],
    25: [("t", "Il sommo sacerdote destituito", "destituito"), ("a", "La carica si vende al miglior offerente", "vende")],
    26: [("s", "Verso il 167: tutto precipita", "precipita")],
    27: [("t", "Circoncisione vietata", "circoncisione"), ("t", "Sabato vietato", "sabato"), ("a", "Libri della Legge vietati", "libri")],
    28: [("a", "Un altare pagano nel Tempio", "altare"), ("t", "1 Maccabei: « l'abominazione della desolazione »", "abominazione")],
    29: [("s", "Il Tempio è profanato", "profanato")],
    30: [("q", "Daniele 11.31" + BIB, "« Delle forze mandate da lui si presenteranno e profaneranno il santuario, la fortezza, sopprimeranno il sacrifizio continuo, e vi collocheranno l'abominazione, che cagiona la desolazione. »", "Delle")],
    31: [("q", "Daniele 8.14" + BIB, "« Fino a duemila trecento sere e mattine; poi il santuario sarà purificato. »", "Fino")],
    32: [("a", "La maggioranza degli studiosi: la crisi di Antioco", "studiosi"), ("t", "Molti credenti: una portata più ampia", "credenti")],
    33: [("a", "Lo stesso tema: profanato, poi purificato", "tema")],
    34: [("t", "Una resistenza: la città di Modin", "Modin"), ("a", "Un anziano sacerdote: Mattatia", "Mattatia")],
    35: [("t", "Rifiuta il sacrificio pagano", "rifiuta"), ("a", "Fugge con i suoi cinque figli", "cinque")],
    36: [("a", "Giuda, soprannominato Maccabeo", "Maccabeo"), ("s", "Ipotesi: « martello »", "ipotesi")],
    37: [("a", "Circa tre anni di guerriglia", "tre"), ("t", "Un piccolo gruppo, un grande esercito", "potente")],
    38: [("a", "Gerusalemme è ripresa", "riprende"), ("t", "Il Tempio è libero", "libero")],
    39: [("a", "25 Chislev · 164 a.E.V.", "Chislev"), ("t", "Tre anni, giorno per giorno", "Tre")],
    40: [("t", "L'altare contaminato demolito", "Demoliscono"), ("a", "Un altare nuovo, di pietre grezze", "grezze")],
    41: [("t", "Gli utensili rifatti", "utensili"), ("a", "Il candelabro riacceso", "candelabro")],
    42: [("a", "Dedicazione dell'altare: otto giorni", "otto"), ("t", "Con gioia", "gioia")],
    43: [("s", "L'origine storica", "origine"), ("t", "Fonti antiche", "fonti")],
    44: [("a", "« Dedicazione »: restituire il Tempio a Dio", "consegnare")],
    45: [("a", "Testo dopo testo, insieme", "testo")],
    46: [("a", "Non nella vostra Bibbia: perché?", "perché")],
    47: [("t", "Libri deuterocanonici", "deuterocanonici"), ("a", "« del secondo canone »", "secondo")],
    48: [("t", "Bibbie cattoliche e ortodosse", "cattoliche"), ("a", "Né protestanti, né ebraica", "protestanti")],
    49: [("a", "Un disaccordo antico: non lo risolvo", "risolvo")],
    50: [("a", "Giovanni non spiega nulla", "spiega"), ("t", "Suppone che tutti sappiano", "Suppone")],
    51: [("a", "Nel primo secolo, tutti lo sapevano", "secolo")],
    52: [("a", "Le candele: più tardi", "candele")],
    53: [("t", "Maccabei: un candelabro riacceso", "candelabro"), ("a", "Nessun miracolo dell'olio", "olio")],
    54: [("a", "L'ampolla d'olio: otto giorni", "ampolla"), ("t", "Fonte: il Talmud", "Talmud")],
    55: [("s", "Una tradizione", "tradizione"), ("t", "Non nei racconti dell'epoca", "racconti")],
    56: [("t", "Giuseppe Flavio: la festa delle « Luci »", "Luci"), ("a", "La libertà, come una luce", "luce")],
    57: [("t", "Ipotesi: la festa delle Capanne", "Capanne"), ("a", "2 Maccabei: otto giorni, come Sukkot", "otto")],
    58: [("s", "Senza certezza", "certezza")],
    59: [("m", "candelabro", "fiamma"), ("a", "Una fiamma in più ogni sera", "fiamma"), ("t", "Otto bracci + uno per accendere", "nona")],
    60: [("a", "Alla finestra, visibile dalla strada", "finestra")],
    61: [("a", "Torniamo a Giovanni 10", "Giovanni")],
    62: [("t", "Il portico di Salomone", "portico"), ("a", "Una galleria coperta, al riparo dal freddo", "coperta")],
    63: [("a", "Lo circondano, lo interrogano", "circondano"), ("t", "Una discussione che diventa pericolosa", "pericolosa")],
    64: [("q", "Giovanni 10.24" + BIB, "« I Giudei dunque gli si fecero attorno e gli dissero: Fino a quando terrai sospeso l'animo nostro? Se tu sei il Cristo, diccelo apertamente. »", "I")],
    65: [("t", "Una festa di liberazione", "liberatore"), ("a", "« Sei tu il Messia? »", "Messia")],
    66: [("q", "Giovanni 10.25" + BIB, "« Ve l'ho detto, e non lo credete; le opere che fo nel nome del Padre mio, son quelle che testimoniano di me. »", "Ve")],
    67: [("q", "Giovanni 10.27" + BIB, "« Le mie pecore ascoltano la mia voce, e io le conosco, ed esse mi seguono. »", "Le")],
    68: [("q", "Giovanni 10.30" + BIB, "« Io ed il Padre siamo uno. »", "Io")],
    69: [("q", "Giovanni 10.31" + BIB, "« I Giudei presero di nuovo delle pietre per lapidarlo. »", "I")],
    70: [("s", "Non un popolo intero", "popolo"), ("t", "Abitanti e responsabili del Tempio", "responsabili")],
    71: [("a", "Il testo non dice mai: « celebra »", "mai"), ("t", "È nel Tempio, durante la festa", "festa")],
    72: [("a", "Un dettaglio, qualche versetto dopo", "dettaglio")],
    73: [("q", "Giovanni 10.36" + BIB, "« colui che il Padre ha santificato e mandato nel mondo »", "colui")],
    74: [("a", "« Santificato »: consacrato, dedicato", "consacrato"), ("t", "In una festa di dedicazione…", "dedicazione")],
    75: [("s", "Ipotesi aperta", "ipotesi")],
    76: [("q", "Giovanni 2.19" + BIB, "« Disfate questo tempio, e in tre giorni lo farò risorgere. »", "Disfate")],
    77: [("q", "Giovanni 2.21" + BIB, "« Ma egli parlava del tempio del suo corpo. »", "Ma")],
    78: [("a", "Gesù, un Tempio vivente", "vivente")],
    79: [("a", "Un Tempio purificato, restituito a Dio", "purificato"), ("t", "Uno sfondo impressionante", "impressionante")],
    80: [("s", "Una lettura, non l'unica", "lettura")],
    81: [("a", "Primo sabato: il profeta Zaccaria", "Zaccaria"), ("t", "Una tradizione successiva", "tradizione")],
    82: [("q", "Zaccaria 4.6" + BIB, "« Non per potenza, né per forza, ma per lo spirito mio, dice l'Eterno degli eserciti. »", "Non")],
    83: [("a", "Una vittoria militare…", "militare"), ("t", "…e un testo: « non per forza »", "forza")],
    84: [("a", "Consegnare a Dio ciò che è contaminato", "contaminato"), ("t", "Passo dopo passo", "passo")],
    85: [("a", "Da Mosè a Gesù", "Mosè"), ("t", "Salomone · Zorobabele", "Zorobabele")],
    86: [("a", "Quale piccola luce vi è bastata?", "luce"), ("cta", "Diteccelo nei commenti", "commenti")],
    87: [("a", "Gesù era a Hanukkà?", "Hanukkà")],
    88: [("a", "Sì: nel Tempio, un giorno d'inverno", "Sì"), ("t", "Sotto il portico di Salomone", "portico")],
    89: [("a", "Una festa nello scenario del Vangelo", "scenario")],
    90: [("a", "Una fiamma alla finestra: saprete", "fiamma")],
}


def KW(kw, line):
    w, n = (kw, 0) if isinstance(kw, str) else kw
    return AL(w, line, n)


def menorah(station, x, y, t):
    cand = ""
    for k in range(9):
        cx = 40 + k * 62
        h = 90 if k != 4 else 130
        cand += f'<rect x="{cx - 9}" y="{190 - h}" width="18" height="{h}" rx="3" fill="#E2D6BB" stroke="{INK}" stroke-width="3"/>'
        cand += f'<path d="M{cx} {190 - h - 34} q 14 20 0 34 q -14 -14 0 -34 z" fill="{ACC}" stroke="{INK}" stroke-width="2"/>'
    svg = (f'<svg viewBox="0 0 580 230" width="560" height="222"><path d="M40 190 h500 M40 190 q 250 60 500 0" fill="none" stroke="{INK}" stroke-width="6"/>'
           f'<rect x="270" y="190" width="40" height="30" fill="{INK}"/>{cand}</svg>')
    n = put(station, x, y, svg, "")
    blur_in(n, t, 14)
    return n


def run_line(st, line, items):
    S = STN[st]
    ids = []
    y = 430
    for k, it in enumerate(items):
        kind = it[0]
        cap = LS[line] + 0.6 + 1.6 * k
        if kind == "q":
            t0 = A(it[3], LS[line] - 0.05) - 0.05
            t1 = LS[line + 1] - 0.25
            SUPP.append((t0 - 0.1, t1 + 0.2))
            q = kinetic_quote(S, 90, 420, it[1], it[2], t0, t1, width=1250, size=46)
            fade(q, LS[line + 1] - 0.4)
            continue
        if kind == "m":
            t = min(KW(it[2], line) - 0.8, cap)
            ids.append(menorah(S, 1060, 400, t))
            continue
        if kind == "cta":
            t = KW(it[2], line) - 1.0
            c = put(S, 90, 640, '<svg viewBox="0 0 120 100"><path d="M10 12 h100 a8 8 0 0 1 8 8 v46 a8 8 0 0 1 -8 8 h-58 l-22 20 v-20 h-20 a8 8 0 0 1 -8 -8 v-46 a8 8 0 0 1 8 -8 z"/></svg>' + it[1], "cta")
            blur_in(c, t, 14)
            sfx("click", t, 0.8)
            ids.append(c)
            continue
        if kind == "c":
            t = min(KW(it[3], line) - 0.3, cap)
            ids.append(card(S, 90, y, it[1], it[2], t, w=1000, size=46))
            y += 300 if 'heb' in it[2] else 220
        elif kind == "s":
            t = min(KW(it[2], line) - 0.5, cap)
            ids.append(stamp(S, 90, y + 20, it[1], t, rot=-3, size=60))
            y += 185
        else:
            t = min(KW(it[2], line) - 0.4, cap)
            ids.append(tag(S, 90, y, it[1], t, "acc" if kind == "a" else "", 50))
            y += 110
    gone(ids, LS[line + 1] - 0.4)


for _si, (_l0, _l1, _title, _kick, (_hw, _hl), _stk, _stw) in enumerate(ST):
    S = STN[_si]
    t = 0.0 if _si == 0 else LS[_l0] - 0.4
    cam(t, S)
    headline(S, 170, [_title], t + 0.1, kicker=_kick, hl_t=AL(_hw, _hl) + 0.05, size=96)
    S_(S, _stk, 1700 if _si == 9 else 1620, 420, min(_stw, 150 if _si == 9 else 200), LS[_l0] + 0.3, rot=2, **({"instant": True} if _si == 0 else {}))
    for _ln in range(_l0, _l1 + 1):
        run_line(_si, _ln, IT[_ln])

t_end = LS[91] - 0.2
cam(t_end, "all")

_af = os.path.join(HERE, "autofade.json")
if os.path.exists(_af):
    for _id, _t in json.load(open(_af)):
        fade(_id, _t)

supp = list(SUPP) + [(LS[91] - 0.8, DUR_)]
build(
    chapters=[("01", "La parola", 0, LS[17]), ("02", "La storia", LS[17], LS[46]), ("03", "Canone e candele", LS[46], LS[61]), ("04", "Giovanni 10", LS[61], DUR_)],
    suppress=supp,
    endcard={"kicker": "Ogni settimana", "title": "La Bibbia<br />[Semplice]", "button": "Iscriviti",
             "stickers": [("scribe", 150, 560, 280, -6), ("jesus-portrait", 1550, 330, 230, 5)]},
    endcard_t=LS[91] - 0.1,
    music_volume=0.075,
    pulse_volume=0.05,
    retention=True,
)
print("MANQUES:", MANQUES)
