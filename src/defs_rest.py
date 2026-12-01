"""Dávka 7: zbylá jména ze specifikace (obličeje, nápověda, vkládání, tiskárna, …)."""
import math

import handicons as h
from defs_desktop import CONTEXTS as BASE
from defs_desktop import battery, page
from handicons import arc, circle, line, poly, rrect

I = h.ICONS
PI = math.pi
ST, PL, MT, DV, AC = (BASE[k] for k in ("status", "places", "mimetypes", "devices", "actions"))


def xf(paths, s=1.0, dx=0.0, dy=0.0):
    return [[(x * s + dx, y * s + dy) for x, y in p] for p in paths]


def mirror(paths):
    return [[(96 - x, y) for x, y in p] for p in paths]


# ---------- obličeje ----------
HEAD = [circle(48, 48, 34)]
EYES = [circle(36, 40, 2.6), circle(60, 40, 2.6)]
SMILE = [arc(48, 50, 18, 14, 0.4, PI - 0.4)]
FROWN = [arc(48, 72, 16, 12, PI + 0.4, 2 * PI - 0.4)]
OPEN = [arc(48, 54, 17, 16, 0, PI), line((31, 54), (65, 54))]
SHUT = [arc(36, 44, 6, 6, PI, 2 * PI), arc(60, 44, 6, 6, PI, 2 * PI)]
WAVE = [poly([(34, 64), (41, 59), (48, 64), (55, 59), (62, 64)])]


def face(*parts):
    return HEAD + [p for part in parts for p in part]


FACES = {
    "face-smile": face(EYES, SMILE),
    "face-smile-big": face(EYES, OPEN),
    "face-plain": face(EYES, [line((38, 64), (58, 64))]),
    "face-sad": face(EYES, FROWN),
    "face-angry": face([circle(36, 42, 2.6), circle(60, 42, 2.6), line((26, 30), (44, 38)), line((70, 30), (52, 38))], FROWN),
    "face-cool": face([rrect(22, 34, 24, 14, 3), rrect(50, 34, 24, 14, 3), line((46, 40), (50, 40))], SMILE),
    "face-crying": face(EYES, [line((33, 48), (33, 62)), line((63, 48), (63, 62))], [arc(48, 80, 14, 10, PI + 0.4, 2 * PI - 0.4)]),
    "face-devilish": xf(face(EYES, SMILE), 0.88, 5.8, 9) + [poly([(22, 22), (26, 8), (38, 18)]), poly([(74, 22), (70, 8), (58, 18)])],
    "face-angel": xf(face(EYES, SMILE), 0.88, 5.8, 9) + [circle(48, 8, 16, 4)],
    "face-embarrassed": face(EYES, WAVE),
    "face-kiss": face(EYES, [circle(48, 62, 4)]),
    "face-laugh": face(SHUT, OPEN),
    "face-monkey": face(EYES, SMILE, [circle(10, 50, 7), circle(86, 50, 7)]),
    "face-raspberry": face(EYES, [line((34, 60), (62, 60)), arc(54, 60, 8, 10, 0, PI)]),
    "face-sick": face([line((31, 36), (41, 44)), line((41, 36), (31, 44)), line((55, 36), (65, 44)), line((65, 36), (55, 44))], WAVE),
    "face-smirk": face(EYES, [poly([(36, 62), (50, 66), (64, 56)])]),
    "face-surprise": face([circle(36, 38, 4), circle(60, 38, 4)], [circle(48, 64, 7)]),
    "face-tired": face([line((28, 40), (44, 40)), line((52, 40), (68, 40))], [circle(48, 64, 5)]),
    "face-uncertain": face(EYES, [line((36, 64), (60, 58))]),
    "face-wink": face([circle(36, 40, 2.6), line((54, 40), (68, 40))], SMILE),
    "face-worried": face([circle(36, 44, 2.6), circle(60, 44, 2.6), line((28, 34), (42, 30)), line((68, 34), (54, 30))],
                         [arc(48, 74, 14, 10, PI + 0.4, 2 * PI - 0.4)]),
}

ENV = [rrect(10, 24, 76, 52, 5), poly([(12, 28), (48, 54), (84, 28)])]
PRINTER = DV["printer"]
CORNERS = [poly([(32, 42), (32, 34), (40, 34)]), poly([(54, 34), (62, 34), (62, 42)]),
           poly([(62, 58), (62, 66), (54, 66)]), poly([(40, 66), (32, 66), (32, 58)])]
PILCROW = [line((36, 16), (36, 52)), poly([(36, 16), (54, 16)]), arc(54, 28, 12, 12, -PI / 2, PI / 2), poly([(54, 40), (36, 40)])]
LTR = PILCROW + [line((14, 72), (78, 72)), poly([(66, 60), (80, 72), (66, 84)])]

OTHER = {
    "accessories-screenshot-tool": [poly([(14, 36), (14, 14), (36, 14)]), poly([(60, 14), (82, 14), (82, 36)]),
                                    poly([(82, 60), (82, 82), (60, 82)]), poly([(36, 82), (14, 82), (14, 60)]),
                                    line((48, 36), (48, 60)), line((36, 48), (60, 48))],
    "applications-accessories": [rrect(10, 34, 76, 28, 3), line((24, 34), (24, 46)), line((38, 34), (38, 50)),
                                 line((52, 34), (52, 46)), line((66, 34), (66, 50))],
    "applications-engineering": [circle(48, 14, 5), line((46, 18), (24, 84)), line((50, 18), (72, 84)), line((35, 58), (61, 58))],
    "applications-science": [poly([(38, 12), (38, 38), (16, 82), (80, 82), (58, 38), (58, 12)]), line((32, 12), (64, 12)),
                             line((26, 66), (70, 66))],
    "battery-caution": battery(0) + [line((43, 38), (43, 52)), circle(43, 59, 2)],
    "find-location": [arc(48, 38, 22, 22, 2.2, 2 * PI + 0.94) + [(48, 84), (35, 56.5)], circle(48, 38, 8)],
    "flag-aa": [line((24, 12), (24, 86)), poly([(24, 14), (80, 14), (68, 32), (80, 50), (24, 50)])],
    "folder-drag-accept": PL["folder"] + [poly([(36, 58), (46, 68), (64, 48)])],
    "folder-visiting": PL["folder"] + [line((34, 58), (60, 58)), poly([(52, 48), (62, 58), (52, 68)])],
    "format-text-direction-ltr": LTR,
    "format-text-direction-rtl": mirror(LTR),
    "help-about": ST["dialog-information"],
    "help-contents": [rrect(18, 12, 60, 72, 5), line((38, 30), (64, 30)), line((38, 46), (64, 46)), line((38, 62), (54, 62))],
    "help-faq": [rrect(10, 14, 76, 52, 10), poly([(30, 66), (28, 86), (50, 66)]),
                 arc(48, 34, 8, 8, PI, 2 * PI + 1.2), line((48, 44), (48, 47)), circle(48, 56, 1.8)],
    "insert-image": MT["image-x-generic"] + [line((82, 8), (82, 26)), line((73, 17), (91, 17))],
    "insert-link": [rrect(8, 32, 46, 26, 13), rrect(42, 40, 46, 26, 13)],
    "insert-object": [rrect(12, 24, 58, 58, 4), line((80, 10), (80, 34)), line((68, 22), (92, 22))],
    "insert-text": [line((20, 22), (76, 22)), line((48, 22), (48, 80)), line((38, 80), (58, 80))],
    "mail-signed": ENV + [circle(72, 66, 11)],
    "mail-signed-verified": ENV + [circle(72, 66, 11), poly([(66, 66), (71, 71), (79, 61)])],
    "media-tape": [rrect(8, 24, 80, 48, 5), circle(32, 46, 8), circle(64, 46, 8), line((32, 62), (64, 62))],
    "preferences-desktop-peripherals": DV["input-mouse"],
    "preferences-desktop-personal": [circle(48, 28, 13), arc(48, 74, 28, 28, PI, 2 * PI)],
    "preferences-system-network": ST["network-wired"],
    "printer-error": xf(PRINTER, 0.78, 0, 2) + [circle(72, 70, 14), line((72, 62), (72, 72)), circle(72, 78, 1.8)],
    "printer-printing": PRINTER + [line((48, 64), (48, 78)), poly([(42, 72), (48, 78), (54, 72)])],
    "process-working": ST["image-loading"],
    "system-help": ST["dialog-question"],
    "text-x-generic-template": page() + CORNERS,
}

CONTEXTS = {
    "emotes": FACES,
    "applications": {k: v for k, v in OTHER.items() if k.startswith(("accessories-", "applications-"))},
    "actions": {k: v for k, v in OTHER.items() if k.startswith(("format-", "help-", "insert-", "find-", "flag-", "system-help"))},
    "status": {k: v for k, v in OTHER.items() if k.startswith(("battery-", "folder-", "mail-", "printer-", "process-"))},
    "devices": {k: v for k, v in OTHER.items() if k in ("media-tape",)},
    "categories": {k: v for k, v in OTHER.items() if k.startswith("preferences-")},
    "mimetypes": {k: v for k, v in OTHER.items() if k.startswith("text-")},
}
