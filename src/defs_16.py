"""Ručně zjednodušené verze hustých ikon pro 16 px (jinak se generují zmenšením běžných cest)."""
import math

from defs_desktop import CONTEXTS as BASE
from defs_desktop import SLASH
from defs_status import person
from handicons import arc, circle, line, poly, rrect

PI = math.pi
DV, ST = BASE["devices"], BASE["status"]

KEYB = [rrect(8, 24, 80, 48, 6), line((26, 42), (70, 42)), line((32, 58), (64, 58))]
CALC = [rrect(18, 10, 60, 76, 5), line((30, 28), (66, 28)), line((30, 50), (66, 50)), line((30, 68), (66, 68))]
NETW = [rrect(34, 10, 28, 20, 3), line((48, 30), (48, 44)), line((22, 44), (74, 44)), line((22, 44), (22, 58)),
        line((74, 44), (74, 58)), rrect(8, 58, 28, 22, 3), rrect(60, 58, 28, 22, 3)]
USER = person(32, 26, 10, 18) + [circle(68, 66, 18)]
CAL = [rrect(12, 18, 72, 64, 6), line((12, 38), (84, 38)), line((30, 10), (30, 26)), line((66, 10), (66, 26)),
       line((30, 58), (66, 58))]

DETAIL16 = {
    "input-keyboard": KEYB, "preferences-desktop-keyboard": KEYB, "fcitx": KEYB,
    "accessories-calculator": CALC,
    "network-wired": NETW, "preferences-system-network": NETW, "network-wired-offline": NETW + [SLASH],
    "user-available": USER + [poly([(58, 66), (66, 74), (80, 56)])],
    "user-away": USER + [line((68, 56), (68, 68)), line((68, 68), (76, 74))],
    "user-idle": USER + [poly([(58, 56), (78, 56), (58, 76), (78, 76)])],
    "user-busy": USER + [line((58, 66), (78, 66))],
    "network-wireless-encrypted": [circle(34, 62, 2.5), arc(34, 62, 14, 14, -2.37, -0.77), arc(34, 62, 28, 28, -2.37, -0.77),
                                   rrect(54, 52, 30, 26, 3), arc(69, 52, 9, 10, PI, 2 * PI)],
    "printer-error": [rrect(10, 28, 56, 26, 5), poly([(22, 28), (22, 12), (54, 12), (54, 28)]),
                      circle(70, 68, 16), line((70, 60), (70, 70)), circle(70, 77, 2)],
    "x-office-calendar": CAL,
}
