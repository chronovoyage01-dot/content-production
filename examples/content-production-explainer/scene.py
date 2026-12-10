"""Code-generated, evidence-free visual treatment for the Content Production explainer."""

from engine import BigText, Card, Film, PenMark, Route

ACCENT = (20, 118, 128)
INK = (31, 39, 43)
CARD_W, CARD_H, GAP = 2900, 1450, 3900
STEPS = [
    ("BRIEF", ["Audience", "Purpose", "A clear starting point"], 2),
    ("STORY", ["One useful idea", "A path people can follow"], 3),
    ("VISUAL PLAN", ["Choose visuals", "Choose sound", "Make each point clear"], 4),
    ("BUILD", ["Cut a first draft", "Find the rhythm"], 5),
    ("REVIEW", ["Check facts", "Test pacing and clarity"], 6),
    ("REFINE", ["Remove distractions", "Keep what helps"], 7),
    ("DELIVER", ["Package the finished work", "Meet the audience where they are"], 8),
]
XS = [index * GAP for index in range(len(STEPS))]
MID = (XS[0] + XS[-1]) / 2


def build_film(doc):
    L, E, W = doc.L, doc.E, doc.W
    film = Film(doc.duration, fps=30, look="studio")

    film.add(BigText("CONTENT PRODUCTION", 0, -1850, 700, L(1) - 0.1,
                     rgb=INK, shadow=False, grunge=False, type_on=0.8))
    film.add(PenMark("underline", 0, -1600, 6600, 56, t_in=W(1, "content") - 0.1,
                     dur=0.55, width=30, rgb=ACCENT))

    for (title, lines, line), x in zip(STEPS, XS):
        film.add(Card(x, 0, CARD_W, CARD_H, L(line) + 0.05, title=title, lines=lines,
                      accent=ACCENT, title_size=260, body_size=120))

    for left, right, line in zip(XS, XS[1:], range(3, 9)):
        film.add(Route((left + CARD_W / 2 + 90, 0), (right - CARD_W / 2 - 90, 0),
                       t_in=L(line) - 0.18, dur=0.55, bend=-0.16, width=24, rgb=INK))

    film.shot(0.0, 0, -1750, 0.48)
    film.shot(E(1) - 0.1, 0, -1450, 0.44)
    for (title, lines, line), x in zip(STEPS, XS):
        film.shot(L(line) + 0.38, x, 0, 0.68, rot=-0.25 if line % 2 else 0.25)
        film.shot(E(line) - 0.12, x, 0, 0.65)

    film.shot(L(8) + 0.4, MID, 0, 0.15, radius=10500, strength=0.2)
    film.shot(doc.duration, MID, 0, 0.145, radius=11000, strength=0.16)
    return film
