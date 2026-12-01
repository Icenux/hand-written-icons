"""Dávka 5: stavy (pošta, síť, bezpečnost, aktualizace, úkoly, uživatelé), počasí, emblémy."""
import math

import handicons as h
from defs_desktop import CONTEXTS as BASE
from defs_desktop import SLASH, SUN, TRASH, WIFI, page
from handicons import arc, circle, line, poly, rrect

I = h.ICONS
PI = math.pi


def xf(paths, s=1.0, dx=0.0, dy=0.0):
    """Změna měřítka a posun hotových cest."""
    return [[(x * s + dx, y * s + dy) for x, y in p] for p in paths]


def cloud(dy=0.0, dx=0.0):
    return xf([arc(28, 58, 12, 12, PI / 2, 3 * PI / 2) + arc(46, 44, 16, 16, PI, 2 * PI)
               + arc(66, 56, 14, 14, 3 * PI / 2, 5 * PI / 2) + [(28, 70)]], 1, dx, dy)


def rays(cx, cy, r1, r2, n=8):
    return [line((cx + r1 * math.cos(a), cy + r1 * math.sin(a)), (cx + r2 * math.cos(a), cy + r2 * math.sin(a)), 0)
            for a in [i * 2 * PI / n for i in range(n)]]


def star(cx=48, cy=50, ro=36, ri=15):
    pts = []
    for i in range(10):
        r = ro if i % 2 == 0 else ri
        a = -PI / 2 + i * PI / 5
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return [poly(pts, True)]


def person(cx=48, cy=30, r=11, w=24):
    return [circle(cx, cy, r), arc(cx, cy + r + 4 + w, w, w, PI, 2 * PI)]


ENV = [rrect(10, 24, 76, 52, 5), poly([(12, 28), (48, 54), (84, 28)])]
SHIELD = [poly([(48, 12), (80, 24), (80, 50), (48, 84), (16, 50), (16, 24)], True)]
LOCK = [rrect(22, 44, 52, 38, 6), arc(48, 44, 16, 18, PI, 2 * PI), line((48, 58), (48, 68))]
CLOCK = [circle(48, 48, 34), line((48, 26), (48, 48)), line((48, 48), (64, 58))]
CHECK = poly([(30, 50), (43, 63), (68, 34)])
BANG = [line((48, 28), (48, 54)), circle(48, 68, 2.4)]
SYNC = I["sync"]
NETW = BASE["status"]["network-wired"]
CALENDAR = [rrect(12, 18, 72, 64, 6), line((12, 38), (84, 38)), line((30, 10), (30, 26)), line((66, 10), (66, 26))]
SHARE = [circle(30, 48, 7), circle(66, 28, 7), circle(66, 68, 7), line((36, 45), (60, 31)), line((36, 51), (60, 65))]
BADGE = circle(70, 68, 13)

STATUS = {
    "mail-unread": ENV + [circle(80, 22, 7)],
    "mail-read": [poly([(10, 40), (48, 14), (86, 40)]), poly([(10, 40), (10, 78), (86, 78), (86, 40)]),
                  poly([(10, 78), (40, 54)]), poly([(86, 78), (56, 54)])],
    "mail-replied": ENV + [poly([(36, 60), (28, 67), (36, 74)]), line((28, 67), (50, 67))],
    "mail-attachment": [poly([(28, 28), (28, 68)]), arc(44, 68, 16, 16, PI, 0), poly([(60, 68), (60, 28)]),
                        arc(48, 28, 12, 12, 0, -PI), poly([(36, 28), (36, 62)]), arc(44, 62, 8, 8, PI, 0),
                        poly([(52, 62), (52, 40)])],
    "dialog-password": LOCK,
    "image-missing": [rrect(10, 20, 76, 56, 6), circle(32, 40, 6), poly([(14, 70), (36, 52), (50, 64), (64, 48), (82, 70)]), SLASH],
    "image-loading": [arc(48, 48, 30, 30, 0.6, 5.7), circle(48, 48, 3)],
    "network-error": xf(I["internet"], 0.85, 2, 2) + [circle(74, 74, 12), line((74, 68), (74, 74)), circle(74, 79, 1.6)],
    "network-idle": [line((32, 82), (32, 20)), poly([(20, 34), (32, 20), (44, 34)]), line((64, 14), (64, 76)),
                     poly([(52, 62), (64, 76), (76, 62)])],
    "network-receive": [line((48, 14), (48, 66)), poly([(32, 50), (48, 66), (64, 50)]), line((22, 82), (74, 82))],
    "network-transmit": [line((48, 82), (48, 30)), poly([(32, 46), (48, 30), (64, 46)]), line((22, 14), (74, 14))],
    "network-transmit-receive": [line((32, 82), (32, 20)), poly([(20, 34), (32, 20), (44, 34)]), line((64, 14), (64, 76)),
                                 poly([(52, 62), (64, 76), (76, 62)])],
    "network-wired-offline": NETW + [SLASH],
    "network-wireless-encrypted": xf(WIFI, 0.8, 0, -6) + [rrect(58, 58, 26, 20, 3), arc(71, 58, 7, 8, PI, 2 * PI)],
    "security-high": SHIELD + [CHECK],
    "security-medium": SHIELD + [line((34, 44), (62, 44))],
    "security-low": SHIELD + [line((48, 30), (48, 50)), circle(48, 63, 2.4)],
    "software-update-available": [circle(48, 48, 34), line((48, 66), (48, 30)), poly([(34, 44), (48, 30), (62, 44)])],
    "software-update-urgent": [circle(48, 48, 34)] + BANG,
    "sync-error": SYNC + [line((48, 40), (48, 50)), circle(48, 58, 2.2)],
    "sync-synchronizing": SYNC,
    "task-due": CLOCK,
    "task-past-due": [circle(48, 48, 34), line((34, 34), (62, 62)), line((62, 34), (34, 62))],
    "appointment-soon": CALENDAR + [circle(48, 60, 12), line((48, 54), (48, 60)), line((48, 60), (54, 64))],
    "appointment-missed": CALENDAR + [line((36, 50), (60, 72)), line((60, 50), (36, 72))],
    "user-available": person(38, 28, 10, 20) + [BADGE, poly([(63, 68), (69, 74), (78, 62)])],
    "user-away": person(38, 28, 10, 20) + [BADGE, line((70, 61), (70, 68)), line((70, 68), (76, 72))],
    "user-idle": person(38, 28, 10, 20) + [BADGE, poly([(64, 62), (77, 62), (64, 74), (77, 74)])],
    "user-busy": person(38, 28, 10, 20) + [BADGE, line((63, 68), (77, 68))],
    "user-offline": person(48, 30, 11, 24) + [SLASH],
    "media-playlist-shuffle": [poly([(12, 32), (34, 32), (58, 64), (76, 64)]), poly([(12, 64), (34, 64), (46, 48)]),
                               poly([(56, 40), (60, 32), (76, 32)]), poly([(66, 22), (80, 32), (66, 42)]),
                               poly([(66, 54), (80, 64), (66, 74)])],
    "media-playlist-repeat": SYNC,
    # počasí
    "weather-clear": SUN,
    "weather-clear-night": I["uspat"][:1],
    "weather-overcast": cloud(0),
    "weather-few-clouds": [circle(30, 30, 9)] + rays(30, 30, 14, 21, 6) + xf(cloud(), 0.9, 10, 14),
    "weather-few-clouds-night": xf(I["uspat"][:1], 0.5, 4, 0) + xf(cloud(), 0.9, 10, 14),
    "weather-fog": cloud(-14) + [line((18, 68), (78, 68)), line((26, 80), (70, 80))],
    "weather-showers": cloud(-12) + [line((32, 66), (27, 80)), line((50, 66), (45, 80)), line((68, 66), (63, 80))],
    "weather-showers-scattered": cloud(-12) + [line((36, 66), (31, 80)), line((62, 66), (57, 80))],
    "weather-snow": cloud(-12) + [circle(32, 72, 3), circle(50, 80, 3), circle(66, 72, 3)],
    "weather-storm": cloud(-14) + [poly([(52, 56), (42, 72), (54, 72), (46, 88)])],
    "weather-severe-alert": xf(cloud(), 0.8, -4, -6) + [poly([(68, 42), (88, 80), (48, 80)], True), line((68, 54), (68, 68)), circle(68, 74, 1.8)],
}

EMBLEMS = {
    "emblem-default": [circle(48, 48, 34), CHECK],
    "emblem-documents": page() + [line((32, 46), (66, 46)), line((32, 58), (66, 58))],
    "emblem-downloads": [line((48, 14), (48, 62)), poly([(30, 46), (48, 62), (66, 46)]), line((20, 82), (76, 82))],
    "emblem-favorite": star(),
    "emblem-important": [circle(48, 48, 34)] + BANG,
    "emblem-mail": ENV,
    "emblem-photos": [rrect(10, 20, 76, 56, 6), circle(32, 40, 6), poly([(14, 70), (36, 52), (50, 64), (64, 48), (82, 70)])],
    "emblem-readonly": LOCK,
    "emblem-shared": SHARE,
    "emblem-symbolic-link": [line((20, 76), (68, 28)), poly([(44, 24), (72, 24), (72, 52)])],
    "emblem-synchronized": SYNC,
    "emblem-system": I["nastaveni"],
    "emblem-unreadable": [circle(48, 48, 34), line((24, 24), (72, 72))],
}

CONTEXTS = {"status": STATUS, "emblems": EMBLEMS}
