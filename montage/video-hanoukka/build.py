"""Vidéo longue « Jésus était à Hanoukka : ce que la Bible dit vraiment » — style 02, 16:9.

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

THEME = {"brand": "La Bible Simple", "title": "La Bible Simple - Hanoukka - style 02", "lang": "fr",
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
    (1, 7, "Une fête que [Jésus] a vécue", "Hanoukka", ("Jésus", 1), "jesus-portrait", 230),
    (8, 9, "Jean [10.22-23]", "Le seul verset", ("Jean", 8), "livres", 200),
    (10, 16, "Le mot [Dédicace]", "Grec · hébreu", ("clé", 10), "rouleau", 220),
    (17, 21, "Deux siècles [avant] Jésus", "L'empire d'Alexandre", ("siècles", 17), "porte-ville", 220),
    (22, 25, "[Antiochus] IV", "Roi séleucide", ("Antiochus", 22), "soldat", 150),
    (26, 33, "Le Temple [profané]", "Vers 167 avant notre ère", ("bascule", 26), "pretre", 190),
    (34, 38, "La [révolte] des Maccabées", "Mattathias · Judas", ("résistance", 34), "veilleur", 190),
    (39, 45, "Le 25 [Kislev]", "164 avant notre ère", ("Kislev", 39), "levite", 190),
    (46, 51, "Pas dans [votre] Bible", "Livres deutérocanoniques", ("votre", 46), "scribe", 190),
    (52, 60, "Les [bougies]", "Histoire et tradition", ("bougies", 52), "sym-balance", 240),
    (61, 70, "Jean 10 : la [scène]", "Sous le portique de Salomon", ("scène", 61), "jesus-pied", 190),
    (71, 80, "Une [lecture] possible", "Hypothèses", ("hypothèse", 75), "docteur-portrait", 190),
    (81, 90, "Ce que [Hanoukka] nous dit", "Zacharie 4.6", ("Hanoukka", 83), "ancien", 190),
]

# items par ligne : t = bandeau gris, a = bandeau accent, s = tampon, c = carte, q = citation animée, m = chandelier, cta = invitation
# (kind, texte, mot-clé) ; mot-clé = "mot" ou ("mot", n)
IT = {
    1: [("t", "Une fête de huit jours", "huit"), ("a", "Presque aucun chrétien ne sait", "aucun")],
    2: [("t", "Vendredi soir : une première flamme", "vendredi"), ("t", "Puis une deuxième, une troisième…", "troisième"), ("a", "Jusqu'à huit", ("huit", 0))],
    3: [("s", "Hanoukka", "Hanoukka"), ("a", "Introuvable dans votre Bible ?", "trouverez")],
    4: [("a", "Un verset de l'Évangile de Jean", "verset"), ("t", "Presque en passant", "passant")],
    5: [("t", "D'où vient cette fête ?", "vient"), ("t", "Pourquoi des bougies ?", "bougies"), ("t", "Pourquoi huit jours ?", "huit"), ("a", "Que fait Jésus dans le Temple ?", "Temple")],
    6: [("t", "Ce que dit le texte", "texte"), ("t", "Ce que dit l'histoire", "histoire"), ("a", "Ce que dit la tradition", "tradition")],
    7: [("a", "Commençons par le verset", "verset")],
    8: [("q", "Jean 10.22-23" + BIB, "« On célébrait à Jérusalem la fête de la Dédicace. C'était l'hiver. Et Jésus se promenait dans le temple, sous le portique de Salomon. »", "célébrait")],
    9: [("a", "Une seule phrase", "seule"), ("t", "Pas de bougies, pas de miracle d'huile", "huile"), ("t", "Jésus marche dans le Temple", "marche")],
    10: [("a", "« Dédicace » : la clé", "clé"), ("c", "Grec · Jean 10.22", "εγκαίνια = « inauguration »", "enkainia")],
    11: [("c", "Hébreu", "<span class='heb' style='font-size:96px'>חֲנֻכָּה</span> Hanoukka", "Hanoukka"), ("t", "Racine : inaugurer, consacrer", "racine")],
    12: [("c", "Nombres 7", "La dédicace de l'autel", "autel"), ("t", "« le jour où on l'oignit »", "oignit")],
    13: [("c", "1 Rois 8.63" + BIB, "« …firent la dédicace de la maison de l'Éternel. »", "dédicace")],
    14: [("c", "Psaume 30.1" + BIB, "« Cantique pour la dédicace de la maison. »", "Cantique")],
    15: [("a", "Dédicace : remettre un lieu saint à Dieu", "remet")],
    16: [("t", "Quelle dédicace, au temps de Jésus ?", "dédicace"), ("a", "Pourquoi refaire le Temple ?", "refaire")],
    17: [("a", "Deux siècles avant Jésus", "siècles")],
    18: [("t", "Alexandre le Grand : un immense empire", "empire"), ("a", "323 av. notre ère : il meurt jeune", "323")],
    19: [("t", "Ptolémées · Égypte", "Ptolémées"), ("t", "Séleucides · Syrie et Mésopotamie", "Séleucides")],
    20: [("t", "La Judée, entre les deux", "Judée"), ("a", "Vers 200 : sous les Séleucides", "200")],
    21: [("t", "Les Juifs vivent selon leurs lois", "lois"), ("a", "Le grand prêtre dirige le Temple", "dirige")],
    22: [("s", "Antiochus IV", "Antiochus"), ("t", "Règne : 175 à 164 av. notre ère", "175"), ("a", "« Épiphane » : le dieu qui se manifeste", "manifeste")],
    23: [("a", "« Épimane » : le fou", "fou"), ("t", "Un jeu de mots rapporté par les anciens", "jeu")],
    24: [("t", "Une culture grecque pour tout le royaume", "grecque"), ("a", "Le gymnase, la langue, les habitudes", "gymnase")],
    25: [("t", "Le grand prêtre destitué", "destitué"), ("a", "La charge se vend au plus offrant", "vend")],
    26: [("s", "Vers 167 : tout bascule", "bascule")],
    27: [("t", "Circoncision interdite", "circoncision"), ("t", "Sabbat interdit", "sabbat"), ("a", "Livres de la Loi interdits", "livres")],
    28: [("a", "Un autel païen dans le Temple", "autel"), ("t", "1 Maccabées : « l'abomination de la désolation »", "abomination")],
    29: [("s", "Le Temple est profané", "profané")],
    30: [("q", "Daniel 11.31" + BIB, "« Des troupes se présenteront sur son ordre ; elles profaneront le sanctuaire, la forteresse, elles feront cesser le sacrifice perpétuel, et dresseront l'abomination du dévastateur. »", "troupes")],
    31: [("q", "Daniel 8.14" + BIB, "« Deux mille trois cents soirs et matins ; puis le sanctuaire sera purifié. »", "mille")],
    32: [("a", "Majorité des chercheurs : la crise d'Antiochus", "chercheurs"), ("t", "Beaucoup de croyants : une portée plus large", "croyants")],
    33: [("a", "Le même thème : profané, puis purifié", "thème")],
    34: [("t", "Une résistance : la ville de Modin", "Modin"), ("a", "Un prêtre âgé : Mattathias", "Mattathias")],
    35: [("t", "Il refuse le sacrifice païen", "refuse"), ("a", "Il fuit avec ses cinq fils", "cinq")],
    36: [("a", "Judas, surnommé Maccabée", "Maccabée"), ("s", "Hypothèse : « marteau »", "hypothèse")],
    37: [("a", "Environ trois ans de guérilla", "trois"), ("t", "Un petit groupe, une grande armée", "puissante")],
    38: [("a", "Jérusalem est reprise", "reprend"), ("t", "Le Temple est libéré", "libéré")],
    39: [("a", "25 Kislev · 164 av. notre ère", "Kislev"), ("t", "Trois ans, jour pour jour", "Trois")],
    40: [("t", "L'autel souillé est démoli", "démolissent"), ("a", "Un autel neuf, en pierres brutes", "brutes")],
    41: [("t", "Les ustensiles refaits", "ustensiles"), ("a", "Le chandelier rallumé", "chandelier")],
    42: [("a", "Dédicace de l'autel : huit jours", "huit"), ("t", "Dans la joie", "joie")],
    43: [("s", "L'origine historique", "origine"), ("t", "Des sources anciennes", "sources")],
    44: [("a", "« Dédicace » : remettre le Temple à Dieu", "remettre")],
    45: [("a", "Texte après texte, ensemble", "texte")],
    46: [("a", "Pas dans votre Bible : pourquoi ?", "pourquoi")],
    47: [("t", "Livres deutérocanoniques", "deutérocanoniques"), ("a", "« du second canon »", "second")],
    48: [("t", "Bibles catholiques et orthodoxes", "catholiques"), ("a", "Ni protestantes, ni hébraïque", "protestantes")],
    49: [("a", "Un désaccord ancien : je ne tranche pas", "tranche")],
    50: [("a", "Jean n'explique rien", "explique"), ("t", "Il suppose que tout le monde sait", "suppose")],
    51: [("a", "Au Ier siècle, tout le monde le savait", "savait")],
    52: [("a", "Les bougies : plus tard", "bougies")],
    53: [("t", "Maccabées : un chandelier rallumé", "chandelier"), ("a", "Pas de miracle d'huile", "huile")],
    54: [("a", "La fiole d'huile : huit jours", "fiole"), ("t", "Source : le Talmud", "Talmud")],
    55: [("s", "Une tradition", "tradition"), ("t", "Pas dans les récits de l'époque", "récits")],
    56: [("t", "Josèphe : la fête des « Lumières »", "Lumières"), ("a", "La liberté, comme une lumière", "lumière")],
    57: [("t", "Hypothèse : la fête des Tentes", "Tentes"), ("a", "2 Maccabées : huit jours, comme Soukkot", "huit")],
    58: [("s", "Sans certitude", "certitude")],
    59: [("m", "chandelier", "flamme"), ("a", "Une flamme de plus chaque soir", "flamme"), ("t", "Huit branches + une pour allumer", "neuvième")],
    60: [("a", "À la fenêtre, visible de la rue", "fenêtre")],
    61: [("a", "Retour à Jean 10", "Jean")],
    62: [("t", "Le portique de Salomon", "portique"), ("a", "Une galerie couverte, à l'abri du froid", "couverte")],
    63: [("a", "On l'entoure, on l'interroge", "entoure"), ("t", "Une discussion qui devient dangereuse", "dangereuse")],
    64: [("q", "Jean 10.24" + BIB, "« Les Juifs l'entourèrent, et lui dirent : Jusques à quand tiendras-tu notre esprit en suspens ? Si tu es le Christ, dis-le nous franchement. »", "Les")],
    65: [("t", "Une fête de libération", "libérateur"), ("a", "« Es-tu le Messie ? »", "Messie")],
    66: [("q", "Jean 10.25" + BIB, "« Je vous l'ai dit, et vous ne croyez pas. Les œuvres que je fais au nom de mon Père rendent témoignage de moi. »", "Je")],
    67: [("q", "Jean 10.27" + BIB, "« Mes brebis entendent ma voix ; je les connais, et elles me suivent. »", "Mes")],
    68: [("q", "Jean 10.30" + BIB, "« Moi et le Père nous sommes un. »", "Moi")],
    69: [("q", "Jean 10.31" + BIB, "« Alors les Juifs prirent de nouveau des pierres pour le lapider. »", "Alors")],
    70: [("s", "Pas un peuple entier", "peuple"), ("t", "Habitants et responsables du Temple", "responsables")],
    71: [("a", "Le texte ne dit pas : « il célèbre »", "jamais"), ("t", "Il est au Temple, pendant la fête", "fête")],
    72: [("a", "Un détail, quelques versets plus loin", "détail")],
    73: [("q", "Jean 10.36" + BIB, "« celui que le Père a sanctifié et envoyé dans le monde »", "celui")],
    74: [("a", "« Sanctifié » : consacré, dédié", "consacré"), ("t", "Dans une fête de dédicace…", "dédicace")],
    75: [("s", "Hypothèse ouverte", "hypothèse")],
    76: [("q", "Jean 2.19" + BIB, "« Détruisez ce temple, et en trois jours je le relèverai. »", "Détruisez")],
    77: [("q", "Jean 2.21" + BIB, "« Mais il parlait du temple de son corps. »", "Mais")],
    78: [("a", "Jésus, un Temple vivant", "vivant")],
    79: [("a", "Un Temple purifié, rendu à Dieu", "purifié"), ("t", "Un arrière-plan frappant", "frappant")],
    80: [("s", "Une lecture, pas la seule", "lecture")],
    81: [("a", "Premier sabbat : le prophète Zacharie", "Zacharie"), ("t", "Une tradition ultérieure", "tradition")],
    82: [("q", "Zacharie 4.6" + BIB, "« Ce n'est ni par la puissance ni par la force, mais c'est par mon esprit, dit l'Éternel des armées. »", "Ce")],
    83: [("a", "Une victoire militaire…", "militaire"), ("t", "…et un texte : « pas par la force »", "force")],
    84: [("a", "Remettre à Dieu ce qui est souillé", "souillé"), ("t", "Pas à pas", "oublie")],
    85: [("a", "De Moïse à Jésus", "Moïse"), ("t", "Salomon · Zorobabel", "Zorobabel")],
    86: [("a", "Quelle petite lumière vous a suffi ?", "lumière"), ("cta", "Dites-le en commentaire", "commentaire")],
    87: [("a", "Jésus était-il à Hanoukka ?", "Hanoukka")],
    88: [("a", "Oui : au Temple, un jour d'hiver", "Oui"), ("t", "Sous le portique de Salomon", "portique")],
    89: [("a", "Une fête dans le décor de l'Évangile", "décor")],
    90: [("a", "Une flamme à la fenêtre : vous saurez", "flamme")],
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
    chapters=[("01", "Le mot", 0, LS[17]), ("02", "L'histoire", LS[17], LS[46]), ("03", "Canon et bougies", LS[46], LS[61]), ("04", "Jean 10", LS[61], DUR_)],
    suppress=supp,
    endcard={"kicker": "Chaque semaine", "title": "La Bible<br />[Simple]", "button": "S'abonner",
             "stickers": [("scribe", 150, 560, 280, -6), ("jesus-portrait", 1550, 330, 230, 5)]},
    endcard_t=LS[91] - 0.1,
    music_volume=0.075,
    pulse_volume=0.05,
    retention=True,
)
print("MANQUES:", MANQUES)
