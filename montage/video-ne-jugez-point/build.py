"""Vidéo longue « Ne jugez point : ce que personne ne vous a dit sur Matthieu 7 » — style 02, 16:9.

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

THEME = {"brand": "La Bible Simple", "title": "La Bible Simple - Ne jugez point - style 02", "lang": "fr",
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
S11, S12, S13, S14, S15 = (0, 2), (1, 2), (2, 2), (3, 2), (4, 2)
STN = [S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12, S13, S14, S15]
BIB = " · Louis Segond 1910"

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
    (1, 4, "[Ne jugez] point", "Matthieu 7", ("jugez", 1), "jesus-portrait", 230),
    (5, 7, "Matthieu [7.1-2]", "Le texte", ("Matthieu", 5), "livres", 200),
    (8, 16, "Le [cadre] du verset", "Sermon sur la montagne", ("Sermon", 9), "foule", 220),
    (17, 22, "Le verbe [krinô]", "Grec", ("krinô", 18), "rouleau", 220),
    (23, 31, "La paille et la [poutre]", "Matthieu 7.3-5", ("Hypocrite", 25), "docteur-portrait", 190),
    (32, 42, "Juger, c'est aussi [discerner]", "Matthieu 7.6 · 7.15-20", ("discerner", 34), "veilleur", 190),
    (43, 47, "Jean [7.24]", "Juger autrement", ("Jean", 43), "scribe", 190),
    (48, 52, "Ceux du [dedans]", "1 Corinthiens 5", ("dedans", 49), "pretre", 190),
    (53, 58, "Reprendre un [frère]", "Matthieu 18", ("Matthieu", 53), "levite", 190),
    (59, 65, "Le mauvais [jugement]", "Romains 2 · Jacques 4", ("avertissements", 59), "soldat", 150),
    (66, 69, "La femme [adultère]", "Jean 8", ("adultère", 66), "ancien", 190),
    (70, 77, "Les [quatre] constats", "Le bilan", ("Premièrement", 71), "sym-balance", 240),
    (78, 83, "Trois [questions]", "Pour appliquer", ("trois", 79), "jesus-pied", 190),
    (84, 88, "La [mesure]", "Luc 6.37-38", ("mesurera", 84), "porte-ville", 220),
    (89, 97, "Ce que Jésus [voulait dire]", "Conclusion", ("vraiment", 89), "jesus-portrait", 230),
]

# items par ligne : t = bandeau gris, a = bandeau accent, s = tampon, c = carte, q = citation animée, cta = invitation
IT = {
    1: [("t", "La phrase de Jésus la plus citée", "phrase"), ("a", "Pour faire taire quelqu'un", "taire")],
    2: [("t", "Dans le même chapitre", "chapitre"), ("a", "« Gardez-vous des faux prophètes »", "faux")],
    3: [("a", "Se garder sans juger ?", "juger"), ("t", "Une contradiction apparente", "contradiction")],
    4: [("t", "Lire Matthieu 7 en entier", "entier"), ("t", "Regarder le mot utilisé", "mot"), ("a", "Ce que Jésus interdit… et demande", "demande")],
    5: [("q", "Matthieu 7.1" + BIB, "« Ne jugez point, afin que vous ne soyez point jugés. »", "Ne")],
    6: [("q", "Matthieu 7.2" + BIB, "« Car on vous jugera du jugement dont vous jugez, et l'on vous mesurera avec la mesure dont vous mesurez. »", "Car")],
    7: [("a", "Une règle de réciprocité", "réciprocité"), ("t", "Ta mesure vaut aussi pour toi", "mesure")],
    8: [("t", "Replacer ces mots dans leur cadre", "cadre")],
    9: [("a", "Le Sermon sur la montagne", "Sermon"), ("t", "Matthieu 5 à 7", "chapitre")],
    10: [("t", "La colère · le pardon", "colère"), ("t", "L'argent · la prière", "argent"), ("a", "Comment vivre à sa suite", "manière")],
    11: [("q", "Matthieu 5.7" + BIB, "« Heureux les miséricordieux, car ils obtiendront miséricorde ! »", "Heureux")],
    12: [("a", "Le thème : la miséricorde", "miséricorde"), ("t", "Pas un règlement de tribunal", "tribunaux")],
    13: [("q", "Luc 6.37" + BIB, "« Ne jugez point, et vous ne serez point jugés ; ne condamnez point, et vous ne serez point condamnés ; absolvez, et vous serez absous. »", "Ne")],
    14: [("a", "Juger + condamner", "condamnez"), ("t", "Les deux verbes vont ensemble", "ensemble")],
    15: [("q", "Luc 6.36" + BIB, "« Soyez donc miséricordieux, comme votre Père est miséricordieux. »", "Soyez")],
    16: [("a", "L'ordre est lié à la miséricorde", "miséricorde"), ("t", "Il parle de condamner", "condamner")],
    17: [("a", "Le mot", "mot")],
    18: [("c", "Grec · Matthieu 7.1", "κρίνω (krinô) = « juger »", "krinô")],
    19: [("t", "Séparer · distinguer", "séparer"), ("t", "Décider · trancher", "trancher"), ("a", "Juger · condamner", "condamner")],
    20: [("a", "Le contexte décide du sens", "contexte")],
    21: [("a", "Ici : un verdict de supériorité", "verdict"), ("t", "Un jugement qui condamne", "condamne")],
    22: [("t", "Jésus donne une image", "image")],
    23: [("q", "Matthieu 7.3" + BIB, "« Pourquoi vois-tu la paille qui est dans l'œil de ton frère, et n'aperçois-tu pas la poutre qui est dans ton œil ? »", "Verset")],
    24: [("q", "Matthieu 7.4" + BIB, "« Ou comment peux-tu dire à ton frère : Laisse-moi ôter une paille de ton œil, toi qui as une poutre dans le tien ? »", "Verset")],
    25: [("q", "Matthieu 7.5" + BIB, "« Hypocrite, ôte premièrement la poutre de ton œil, et alors tu verras comment ôter la paille de l'œil de ton frère. »", "Hypocrite")],
    26: [("a", "« Alors tu verras »", "verras")],
    27: [("t", "Pas : ne t'occupe jamais de l'autre", "jamais")],
    28: [("a", "D'abord ta poutre", "poutre"), ("t", "Ensuite : tu verras clair pour aider", "aider")],
    29: [("t", "Remarquer un défaut : pas le problème", "remarquer"), ("a", "Le problème : l'hypocrisie", "hypocrisie")],
    30: [("s", "Hypocrite", "hypocrite")],
    31: [("a", "Deuxième constat", "constat"), ("t", "Le jugement hypocrite, qui regarde de haut", "hypocrite")],
    32: [("a", "La partie que presque personne ne lit", "personne")],
    33: [("q", "Matthieu 7.6" + BIB, "« Ne donnez pas les choses saintes aux chiens, et ne jetez pas vos perles devant les pourceaux, de peur qu'ils ne les foulent aux pieds, ne se retournent et ne vous déchirent. »", "Ne")],
    34: [("a", "Pour obéir : il faut discerner", "discerner"), ("t", "Évaluer personnes et situations", "évaluer")],
    35: [("q", "Matthieu 7.15" + BIB, "« Gardez-vous des faux prophètes. Ils viennent à vous en vêtements de brebis, mais au dedans ce sont des loups ravisseurs. »", "Gardez-vous")],
    36: [("q", "Matthieu 7.16" + BIB, "« Vous les reconnaîtrez à leurs fruits. Cueille-t-on des raisins sur des épines, ou des figues sur des chardons ? »", "Vous")],
    37: [("a", "Évaluer à leurs fruits", "fruits"), ("t", "Leurs actes et leurs conséquences", "conséquences")],
    38: [("q", "Matthieu 7.20" + BIB, "« C'est donc à leurs fruits que vous les reconnaîtrez. »", "C'est")],
    39: [("a", "Deux choses distinctes", "distingue"), ("t", "Il ne se contredit pas", "contredit")],
    40: [("t", "Condamner une personne, avec mépris", "mépris")],
    41: [("a", "Discerner une parole ou un acte", "discerner")],
    42: [("a", "Le texte met tout côte à côte", "côte")],
    43: [("t", "L'Évangile de Jean", "Jean"), ("a", "Chapitre 7, verset 24", "verset")],
    44: [("q", "Jean 7.24" + BIB, "« Ne jugez pas selon l'apparence, mais jugez selon la justice. »", "Ne")],
    45: [("a", "Cette fois : un ordre de juger", "ordre"), ("t", "Pas sur l'apparence · selon la justice", "justice")],
    46: [("a", "Juger autrement", "autrement")],
    47: [("t", "Que font les apôtres ?", "apôtres"), ("a", "Ils appliquent le principe", "appliquent")],
    48: [("a", "1 Corinthiens 5", "Corinthiens"), ("t", "Une Église qui tolère un comportement grave", "tolère")],
    49: [("q", "1 Corinthiens 5.12" + BIB, "« Qu'ai-je, en effet, à juger ceux du dehors ? N'est-ce pas ceux du dedans que vous avez à juger ? »", "ai-je")],
    50: [("q", "1 Corinthiens 5.13" + BIB, "« Pour ceux du dehors, Dieu les juge. Ôtez le méchant du milieu de vous. »", "Pour")],
    51: [("t", "Ceux du dehors : pas aux croyants de juger", "dehors"), ("a", "Ceux du dedans : la communauté s'en occupe", "dedans")],
    52: [("a", "Ne pas juger le dehors, examiner l'intérieur", "intérieur")],
    53: [("q", "Matthieu 18.15" + BIB, "« Si ton frère a péché, va et reprends-le entre toi et lui seul. S'il t'écoute, tu as gagné ton frère. »", "Si")],
    54: [("a", "Va le voir, toi seul", "seul"), ("t", "Avec douceur, pour le gagner", "douceur")],
    55: [("q", "Matthieu 18.16" + BIB, "« Mais, s'il ne t'écoute pas, prends avec toi une ou deux personnes, afin que toute l'affaire se règle sur la déclaration de deux ou de trois témoins. »", "Mais")],
    56: [("q", "Matthieu 18.17" + BIB, "« S'il refuse de les écouter, dis-le à l'Église. »", "il")],
    57: [("a", "Une procédure en plusieurs étapes", "étapes"), ("t", "Le but : gagner le frère", "gagner")],
    58: [("a", "Reprendre : oui, avec humilité", "humilité"), ("t", "En privé d'abord", "privé")],
    59: [("a", "Avertissements contre le mauvais jugement", "avertissements")],
    60: [("q", "Romains 2.1" + BIB, "« Ô homme, qui que tu sois, toi qui juges, tu es donc inexcusable ; car, en jugeant les autres, tu te condamnes toi-même, puisque toi qui juges, tu fais les mêmes choses. »", "Ô")],
    61: [("a", "La poutre et la paille, encore", "poutre"), ("t", "Juger les autres pour ses propres fautes", "fautes")],
    62: [("q", "Jacques 4.11" + BIB, "« Ne parlez point mal les uns des autres, frères. Celui qui parle mal d'un frère, ou qui juge son frère, parle mal de la loi et juge la loi. »", "Ne")],
    63: [("q", "Jacques 4.12" + BIB, "« Un seul est législateur et juge, c'est celui qui peut sauver et perdre ; mais toi, qui es-tu, qui juges le prochain ? »", "Un")],
    64: [("a", "Se placer à la place de Dieu", "place"), ("t", "Décider du sort d'une personne", "sort")],
    65: [("a", "Le jugement final : pas à nous", "final")],
    66: [("a", "La femme surprise en adultère", "adultère"), ("t", "Jean 8", "Jean")],
    67: [("q", "Jean 8.7" + BIB, "« Que celui de vous qui est sans péché jette le premier la pierre contre elle. »", "Que")],
    68: [("s", "Précision honnête", "honnête"), ("t", "Absent des plus anciens manuscrits", "manuscrits")],
    69: [("t", "Il ne ferme pas les yeux", "ferme"), ("a", "Il refuse que des hommes condamnent", "refuse")],
    70: [("a", "Faisons le point", "point")],
    71: [("a", "1. Interdit : le jugement hypocrite", "hypocrite"), ("t", "Qui condamne · qui méprise", "méprise")],
    72: [("a", "2. Parler mal · prendre la place de Dieu", "place")],
    73: [("a", "3. Demandé : discerner", "discerner"), ("t", "Reconnaître à leurs fruits", "fruits")],
    74: [("a", "4. Demandé : reprendre avec douceur", "douceur")],
    75: [("a", "« Ne jugez point » : mal utilisé", "utilisée")],
    76: [("t", "Pour faire taire une remarque juste", "taire")],
    77: [("t", "Pour éviter de s'examiner", "examiner")],
    78: [("a", "Comment appliquer ?", "appliquer")],
    79: [("t", "Trois questions simples", "trois")],
    80: [("c", "Question 1", "Ai-je regardé ma propre poutre ?", "poutre")],
    81: [("c", "Question 2", "Gagner ou dominer ?", "gagner")],
    82: [("c", "Question 3", "Un acte… ou toute la personne ?", "fruits")],
    83: [("a", "Éviter l'hypocrisie", "hypocrisie"), ("t", "Sans renoncer au discernement", "discernement")],
    84: [("a", "« On vous mesurera avec la mesure »", "mesurera")],
    85: [("t", "Pas une punition mécanique", "mécaniquement"), ("a", "La sévérité devient la règle", "règle")],
    86: [("a", "Qui ne pardonne rien…", "pardonne")],
    87: [("q", "Luc 6.37" + BIB, "« absolvez, et vous serez absous. »", "absolvez")],
    88: [("a", "Pardonner : le contraire de condamner", "contraire")],
    89: [("a", "Que voulait dire Jésus ?", "vraiment")],
    90: [("t", "Ne pas condamner avec hypocrisie", "hypocrisie"), ("t", "Ne pas prendre la place de Dieu", "place"), ("a", "Regarder sa propre vie", "propre")],
    91: [("t", "Discerner le bien du mal", "discerne"), ("t", "Reconnaître à leurs fruits", "fruits"), ("a", "Reprendre avec douceur", "douceur")],
    92: [("a", "Juger avec humilité, vérité, miséricorde", "humilité")],
    93: [("s", "Ce que le texte dit", "dit"), ("t", "Ne condamne pas · ne méprise pas", "méprise")],
    94: [("s", "Ce qu'il ne dit pas", "pas"), ("a", "Jamais distinguer le bien du mal ?", "jamais")],
    95: [("a", "Quelle phrase t'a-t-on citée ?", "dernière")],
    96: [("a", "Dans quelle situation ?", "situation"), ("cta", "Dites-le en commentaire", "commentaire")],
    97: [("a", "D'autres textes cités à moitié", "moitié")],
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

t_end = AL("abonne-toi", 97) - 0.4
cam(t_end, "all")

_af = os.path.join(HERE, "autofade.json")
if os.path.exists(_af):
    for _id, _t in json.load(open(_af)):
        fade(_id, _t)

supp = list(SUPP) + [(AL("abonne-toi", 97) - 0.5, DUR_)]
build(
    chapters=[("01", "Le verset", 0, LS[17]), ("02", "Le mot et l'image", LS[17], LS[32]), ("03", "Juger et discerner", LS[32], LS[59]),
              ("04", "Les limites", LS[59], LS[78]), ("05", "Appliquer", LS[78], DUR_)],
    suppress=supp,
    endcard={"kicker": "Chaque semaine", "title": "La Bible<br />[Simple]", "button": "S'abonner",
             "stickers": [("scribe", 150, 560, 280, -6), ("jesus-portrait", 1550, 330, 230, 5)]},
    endcard_t=AL("abonne-toi", 97) - 0.2,
    music_volume=0.075,
    pulse_volume=0.05,
    retention=True,
)
print("MANQUES:", MANQUES)
