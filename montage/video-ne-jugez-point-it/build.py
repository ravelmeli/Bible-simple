"""Vidéo longue « Non giudicate »: ciò che nessuno ti ha detto su Matteo 7 — style 02, 16:9.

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

THEME = {"brand": "La Bibbia Semplice", "title": "La Bibbia Semplice - Non giudicate - style 02", "lang": "it",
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


PRE = ("", "l", "d", "j", "n", "s", "qu", "c", "m", "t", "dell", "un", "v", "quest", "sant", "tutt", "nell", "all", "dall", "sull")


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
S11, S12, S13, S14, S15 = (0, 2), (1, 2), (2, 2), (3, 2), (4, 2)
STN = [S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12, S13, S14, S15]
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
    (1, 4, "[Non giudicate]", "Matteo 7", ("giudicate", 1), "jesus-portrait", 230),
    (5, 7, "Matteo [7:1-2]", "Il testo", ("Matteo", 5), "livres", 200),
    (8, 16, "Il [contesto] del versetto", "Sermone sul monte", ("Sermone", 9), "foule", 220),
    (17, 22, "Il verbo [krinô]", "Greco", ("krinô", 18), "rouleau", 220),
    (23, 31, "Il bruscolo e la [trave]", "Matteo 7:3-5", ("Ipocrita", 25), "docteur-portrait", 190),
    (32, 42, "Giudicare è anche [discernere]", "Matteo 7:6 · 7:15-20", ("discernere", 34), "veilleur", 190),
    (43, 47, "Giovanni [7:24]", "Giudicare diversamente", ("Giovanni", 43), "scribe", 190),
    (48, 52, "Quelli di [dentro]", "1 Corinzi 5", ("dentro", 49), "pretre", 190),
    (53, 58, "Riprendere un [fratello]", "Matteo 18", ("Matteo", 53), "levite", 190),
    (59, 65, "Il cattivo [giudizio]", "Romani 2 · Giacomo 4", ("avvertimenti", 59), "soldat", 150),
    (66, 69, "La donna sorpresa in [adulterio]", "Giovanni 8", ("adulterio", 66), "ancien", 190),
    (70, 77, "Le [quattro] constatazioni", "Il bilancio", ("Primo", 71), "sym-balance", 240),
    (78, 83, "Tre [domande]", "Per applicarlo", ("tre", 79), "jesus-pied", 190),
    (84, 88, "La [misura]", "Luca 6:37-38", ("misurato", 84), "porte-ville", 220),
    (89, 97, "Cosa Gesù voleva [davvero] dire", "Conclusione", ("davvero", 89), "jesus-portrait", 230),
]


# items par ligne : t = bandeau gris, a = bandeau accent, s = tampon, c = carte, q = citation animée, cta = invitation
IT = {
    1: [("t", "La frase di Gesù più citata", "cita"), ("a", "Per far tacere qualcuno", "tacere")],
    2: [("t", "Nello stesso capitolo", "capitolo"), ("a", "« Guardatevi dai falsi profeti »", "falsi")],
    3: [("a", "Guardarsi senza giudicare?", "giudicarlo"), ("t", "Una contraddizione apparente", "contraddizione")],
    4: [("t", "Leggere Matteo 7 per intero", "intero"), ("t", "Guardare la parola usata", "parola"), ("a", "Cosa Gesù vieta… e chiede", "chiede")],
    5: [("q", "Matteo 7:1" + BIB, "« Non giudicate acciocché non siate giudicati; »", "Non")],
    6: [("q", "Matteo 7:2" + BIB, "« perché col giudicio col quale giudicate, sarete giudicati; e con la misura onde misurate, sarà misurato a voi. »", "perché")],
    7: [("a", "Una regola di reciprocità", "reciprocità"), ("t", "La tua misura vale per te", "misura")],
    8: [("t", "Rimettere le parole nel contesto", "contesto")],
    9: [("a", "Il Sermone sul monte", "Sermone"), ("t", "Matteo 5 – 7", "capitolo")],
    10: [("t", "Collera · perdono", "collera"), ("t", "Denaro · preghiera", "denaro"), ("a", "Come vivono i suoi discepoli", "vivere")],
    11: [("q", "Matteo 5:7" + BIB, "« Beati i misericordiosi, perché a loro misericordia sarà fatta. »", "Beati")],
    12: [("a", "Il tema: la misericordia", "misericordia"), ("t", "Non un regolamento per i tribunali", "tribunali")],
    13: [("q", "Luca 6:37" + BIB, "« Non giudicate, e non sarete giudicati; non condannate, e non sarete condannati; perdonate, e vi sarà perdonato. »", "Non")],
    14: [("a", "Giudicare + condannare", "condannate"), ("t", "I due verbi vanno insieme", "insieme")],
    15: [("q", "Luca 6:36" + BIB, "« Siate misericordiosi com\'è misericordioso il Padre vostro. »", "Siate")],
    16: [("a", "Il comando è legato alla misericordia", "misericordia"), ("t", "Parla di condannare", "condannare")],
    17: [("a", "La parola", "parola")],
    18: [("c", "Greco · Matteo 7:1", "κρίνω (krinô) = « giudicare »", "krinô")],
    19: [("t", "Separare · distinguere", "separare"), ("t", "Decidere · stabilire", "decidere"), ("a", "Giudicare · condannare", "condannare")],
    20: [("a", "Il contesto decide il senso", "contesto")],
    21: [("a", "Qui: un verdetto di superiorità", "verdetto"), ("t", "Un giudizio che condanna", "condanna")],
    22: [("t", "Gesù dà un\'immagine", "immagine")],
    23: [("q", "Matteo 7:3" + BIB, "« E perché guardi tu il bruscolo che è nell\'occhio del tuo fratello, mentre non iscorgi la trave che è nell\'occhio tuo? »", "Versetto")],
    24: [("q", "Matteo 7:4" + BIB, "« Ovvero, come potrai tu dire al tuo fratello: Lascia ch\'io ti tragga dall\'occhio il bruscolo, mentre ecco la trave è nell\'occhio tuo? »", "Versetto")],
    25: [("q", "Matteo 7:5" + BIB, "« Ipocrita, trai prima dall\'occhio tuo la trave, e allora ci vedrai bene per trarre il bruscolo dall\'occhio del tuo fratello. »", "Ipocrita")],
    26: [("a", "« Allora ci vedrai bene »", "allora")],
    27: [("t", "Non: non occuparti mai di lui", "mai")],
    28: [("a", "Prima la tua trave", "trave"), ("t", "Poi ci vedrai bene per aiutare", "aiutare")],
    29: [("t", "Notare un difetto: non è il problema", "difetto"), ("a", "Il problema: l\'ipocrisia", "ipocrisia")],
    30: [("s", "Ipocrita", "ipocrita")],
    31: [("a", "Seconda constatazione", "constatazione"), ("t", "Il giudizio ipocrita che guarda dall\'alto", "ipocrita")],
    32: [("a", "La parte che quasi nessuno legge", "nessuno")],
    33: [("q", "Matteo 7:6" + BIB, "« Non date ciò ch\'è santo ai cani e non gettate le vostre perle dinanzi ai porci, che talora non le pestino co\' piedi e rivolti contro a voi non vi sbranino. »", "Non")],
    34: [("a", "Per obbedire: bisogna discernere", "discernere"), ("t", "Valutare persone e situazioni", "valutare")],
    35: [("q", "Matteo 7:15" + BIB, "« Guardatevi dai falsi profeti i quali vengono a voi in vesti da pecore, ma dentro son lupi rapaci. »", "Guardatevi")],
    36: [("q", "Matteo 7:16" + BIB, "« Voi li riconoscerete dai loro frutti. Si colgon forse delle uve dalle spine, o dei fichi dai triboli? »", "Voi")],
    37: [("a", "Valutare dai loro frutti", "frutti"), ("t", "Azioni e conseguenze", "conseguenze")],
    38: [("q", "Matteo 7:20" + BIB, "« Voi li riconoscerete dunque dai loro frutti. »", "Voi")],
    39: [("a", "Due cose distinte", "distingue"), ("t", "Non si contraddice", "contraddice")],
    40: [("t", "Condannare una persona con disprezzo", "disprezzo")],
    41: [("a", "Discernere una parola o un atto", "discernere")],
    42: [("a", "Il testo li mette fianco a fianco", "accanto")],
    43: [("t", "Il Vangelo di Giovanni", "Giovanni"), ("a", "Capitolo 7, versetto 24", "versetto")],
    44: [("q", "Giovanni 7:24" + BIB, "« Non giudicate secondo l\'apparenza, ma giudicate con giusto giudizio. »", "Non")],
    45: [("a", "Questa volta: un ordine di giudicare", "ordine"), ("t", "Non l\'apparenza · il giusto giudizio", "giusto")],
    46: [("a", "Giudicare diversamente", "diversamente")],
    47: [("t", "E gli apostoli?", "apostoli"), ("a", "Applicano il principio", "principio")],
    48: [("a", "1 Corinzi 5", "Corinzi"), ("t", "Una chiesa che tollera una condotta grave", "tollera")],
    49: [("q", "1 Corinzi 5:12" + BIB, "« Poiché, ho io forse da giudicar que\' di fuori? Non giudicate voi quelli di dentro? »", "Poiché")],
    50: [("q", "1 Corinzi 5:13" + BIB, "« Que\' di fuori li giudica Iddio. Togliete il malvagio di mezzo a voi stessi. »", "Que\'")],
    51: [("t", "Fuori: non spetta ai credenti", "fuori"), ("a", "Dentro: la comunità se ne occupa", "dentro")],
    52: [("a", "Non giudicare fuori, esaminare dentro", "esaminare")],
    53: [("q", "Matteo 18:15" + BIB, "« Se poi il tuo fratello ha peccato contro di te, va\' e riprendilo fra te e lui solo. Se t\'ascolta, avrai guadagnato il tuo fratello; »", "Se")],
    54: [("a", "Vai da lui, tu solo", "solo"), ("t", "Con dolcezza, per guadagnarlo", "dolcezza")],
    55: [("q", "Matteo 18:16" + BIB, "« ma, se non t\'ascolta, prendi teco ancora una o due persone, affinché ogni parola sia confermata per bocca di due o tre testimoni. »", "ma")],
    56: [("q", "Matteo 18:17" + BIB, "« E se rifiuta d\'ascoltarli, dillo alla chiesa. »", "E")],
    57: [("a", "Una procedura in più tappe", "tappe"), ("t", "Lo scopo: guadagnare il fratello", "guadagnare")],
    58: [("a", "Riprendere: sì, con umiltà", "umiltà"), ("t", "Prima in privato", "privato")],
    59: [("a", "Avvertimenti contro il cattivo giudizio", "avvertimenti")],
    60: [("q", "Romani 2:1" + BIB, "« Perciò, o uomo, chiunque tu sii che giudichi, sei inescusabile; poiché nel giudicare gli altri, tu condanni te stesso; poiché tu che giudichi, fai le medesime cose. »", "Perciò")],
    61: [("a", "La trave e il bruscolo, di nuovo", "trave"), ("t", "Giudicare gli altri per le proprie colpe", "colpe")],
    62: [("q", "Giacomo 4:11" + BIB, "« Non parlate gli uni contro gli altri, fratelli. Chi parla contro un fratello, o giudica il suo fratello, parla contro la legge e giudica la legge. »", "Non")],
    63: [("q", "Giacomo 4:12" + BIB, "« Uno soltanto è il legislatore e il giudice, Colui che può salvare e perdere; ma tu chi sei, che giudichi il tuo prossimo? »", "Uno")],
    64: [("a", "Mettersi al posto di Dio", "posto"), ("t", "Decidere la sorte di una persona", "sorte")],
    65: [("a", "Il giudizio finale: non è nostro", "finale")],
    66: [("a", "La donna sorpresa in adulterio", "adulterio"), ("t", "Giovanni 8", "Giovanni")],
    67: [("q", "Giovanni 8:7" + BIB, "« Chi di voi è senza peccato, scagli il primo la pietra contro di lei. »", "Chi")],
    68: [("s", "Una precisazione onesta", "onesta"), ("t", "Assente dai manoscritti più antichi", "manoscritti")],
    69: [("t", "Non chiude gli occhi", "occhi"), ("a", "Rifiuta che degli uomini condannino", "Rifiuta")],
    70: [("a", "Facciamo il punto", "punto")],
    71: [("a", "1. Vietato: il giudizio ipocrita", "ipocrita"), ("t", "Condanna · disprezza", "disprezza")],
    72: [("a", "2. Parlare male · il posto di Dio", "male")],
    73: [("a", "3. Richiesto: discernere", "discernere"), ("t", "Riconoscere dai frutti", "frutti")],
    74: [("a", "4. Richiesto: riprendere con dolcezza", "dolcezza")],
    75: [("a", "« Non giudicate » : usata male", "male")],
    76: [("t", "Per far tacere ogni osservazione", "tacere")],
    77: [("t", "Per non esaminare se stessi", "esaminare")],
    78: [("a", "Come applicarlo?", "applicare")],
    79: [("t", "Tre domande semplici", "tre")],
    80: [("c", "Domanda 1", "Ho guardato la mia trave?", "trave")],
    81: [("c", "Domanda 2", "Guadagnarlo o stare sopra?", "guadagnarlo")],
    82: [("c", "Domanda 3", "Un atto… o tutta la persona?", "frutti")],
    83: [("a", "Evitare l\'ipocrisia", "ipocrisia"), ("t", "Senza rinunciare al discernimento", "discernimento")],
    84: [("a", "« Sarà misurato a voi »", "misurato")],
    85: [("t", "Non una punizione meccanica", "meccanicamente"), ("a", "La severità diventa la regola", "regola")],
    86: [("a", "Chi non perdona nulla…", "perdona")],
    87: [("q", "Luca 6:37" + BIB, "« perdonate, e vi sarà perdonato. »", "perdonate")],
    88: [("a", "Perdonare: il contrario di condannare", "contrario")],
    89: [("a", "Cosa voleva dire davvero Gesù?", "davvero")],
    90: [("t", "Non condannare con ipocrisia", "ipocrisia"), ("t", "Non prendere il posto di Dio", "posto"), ("a", "Guardare la propria vita", "vita")],
    91: [("t", "Discernere il bene dal male", "discerni"), ("t", "Riconoscere dai frutti", "frutti"), ("a", "Riprendere con dolcezza", "dolcezza")],
    92: [("a", "Giudicare con umiltà, verità, misericordia", "umiltà")],
    93: [("s", "Ciò che il testo dice", "dice"), ("t", "Non condannare · non disprezzare", "disprezzare")],
    94: [("s", "Ciò che non dice", "non"), ("a", "Mai distinguere il bene dal male?", "mai")],
    95: [("a", "Quando ti hanno citato la frase?", "ultima")],
    96: [("a", "In quale situazione?", "situazione"), ("cta", "Scrivilo nei commenti", "commenti")],
    97: [("a", "Altri testi citati a metà", "metà")],
}


def KW(kw, line):
    w, n = (kw, 0) if isinstance(kw, str) else kw
    return AL(w, line, n)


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

t_end = AL("iscriviti", 97) - 0.4
cam(t_end, "all")

_af = os.path.join(HERE, "autofade.json")
if os.path.exists(_af):
    for _id, _t in json.load(open(_af)):
        fade(_id, _t)

supp = list(SUPP) + [(AL("iscriviti", 97) - 0.5, DUR_)]
build(
    chapters=[("01", "Il versetto", 0, LS[17]), ("02", "La parola e l'immagine", LS[17], LS[32]), ("03", "Giudicare e discernere", LS[32], LS[59]),
              ("04", "I limiti", LS[59], LS[78]), ("05", "Applicare", LS[78], DUR_)],
    suppress=supp,
    endcard={"kicker": "Ogni settimana", "title": "La Bibbia<br />[Semplice]", "button": "Iscriviti",
             "stickers": [("scribe", 150, 560, 280, -6), ("jesus-portrait", 1550, 330, 230, 5)]},
    endcard_t=AL("iscriviti", 97) - 0.2,
    music_volume=0.075,
    pulse_volume=0.05,
    retention=True,
)
print("MANQUES:", MANQUES)
