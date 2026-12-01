"""Batch 6: remaining actions and application / preferences icons."""
import math

import handicons as h
from defs_desktop import CONTEXTS as BASE
from defs_desktop import SLASH, page
from handicons import arc, circle, line, poly, rrect

I = h.ICONS
PI = math.pi
ACT, ST, PL, MT, DV = (BASE[k] for k in ("actions", "status", "places", "mimetypes", "devices"))


def xf(paths, s=1.0, dx=0.0, dy=0.0):
    return [[(x * s + dx, y * s + dy) for x, y in p] for p in paths]


def mirror(paths):
    return [[(96 - x, y) for x, y in p] for p in paths]


def lines(rows, x0, x1s):
    return [line((x0, y), (x1, y)) for y, x1 in zip(rows, x1s)]


PLUS = [line((48, 30), (48, 66)), line((30, 48), (66, 48))]
ENV = [rrect(10, 24, 76, 52, 5), poly([(12, 28), (48, 54), (84, 28)])]
CALENDAR = [rrect(12, 18, 72, 64, 6), line((12, 38), (84, 38)), line((30, 10), (30, 26)), line((66, 10), (66, 26))]
BOOK = [rrect(16, 12, 56, 72, 5), line((16, 28), (8, 28)), line((16, 48), (8, 48)), line((16, 68), (8, 68))]
HANDSET = [rrect(10, 14, 28, 20, 6), rrect(58, 62, 28, 20, 6), arc(60, 36, 34, 34, PI, PI / 2)]
ROWS = (26, 42, 58, 74)

ACTIONS = {
    "address-book-new": BOOK + [line((44, 36), (44, 60)), line((32, 48), (56, 48))],
    "application-exit": I["logout"],
    "appointment-new": CALENDAR + [line((48, 50), (48, 72)), line((36, 61), (60, 61))],
    "call-start": HANDSET,
    "call-stop": HANDSET + [SLASH],
    "contact-new": [circle(36, 30, 10), arc(36, 66, 22, 22, PI, 2 * PI)] + [line((70, 54), (70, 78)), line((58, 66), (82, 66))],
    "document-open-recent": [arc(48, 48, 32, 32, 0.5, 5.9)] + h.arrowhead(48, 48, 32, 5.9, 10)
    + [line((48, 32), (48, 48)), line((48, 48), (60, 56))],
    "document-page-setup": page() + [poly([(34, 40), (34, 32), (42, 32)]), poly([(56, 32), (64, 32), (64, 40)]),
                                     poly([(64, 64), (64, 72), (56, 72)]), poly([(42, 72), (34, 72), (34, 64)])],
    "document-print-preview": [poly([(14, 12), (50, 12), (62, 24), (62, 44)]), poly([(14, 12), (14, 78), (36, 78)]),
                               circle(56, 58, 16), line((68, 70), (84, 86))],
    "document-properties": page() + [circle(34, 46, 2), line((44, 46), (66, 46)), circle(34, 60, 2),
                                     line((44, 60), (66, 60)), circle(34, 74, 2), line((44, 74), (58, 74))],
    "document-revert": ACT["edit-undo"],
    "document-save-as": ACT["document-save"] + [line((60, 84), (86, 58))],
    "document-send": page() + [line((30, 52), (62, 52)), poly([(52, 42), (62, 52), (52, 62)])],
    "document-edit": [poly([(16, 80), (22, 58), (62, 18), (78, 34), (38, 74)], True), line((52, 28), (68, 44))],
    "edit-clear": [poly([(34, 22), (86, 22), (86, 74), (34, 74), (10, 48)], True), line((50, 38), (70, 58)), line((70, 38), (50, 58))],
    "edit-find-replace": [circle(36, 36, 20), line((50, 50), (66, 66)), line((58, 82), (86, 82)), poly([(78, 74), (86, 82), (78, 90)])],
    "edit-select-all": [poly([(14, 36), (14, 14), (36, 14)]), poly([(60, 14), (82, 14), (82, 36)]),
                        poly([(82, 60), (82, 82), (60, 82)]), poly([(36, 82), (14, 82), (14, 60)]),
                        poly([(34, 34), (62, 34), (62, 62), (34, 62)], True)],
    "folder-new": PL["folder"] + [line((48, 48), (48, 68)), line((38, 58), (58, 58))],
    "bookmark-new": [poly([(28, 12), (68, 12), (68, 84), (48, 66), (28, 84)], True), line((48, 26), (48, 48)), line((38, 37), (58, 37))],
    "format-indent-less": lines(ROWS, 40, (84, 84, 84, 84)) + [poly([(26, 36), (14, 50), (26, 64)])],
    "format-indent-more": lines(ROWS, 40, (84, 84, 84, 84)) + [poly([(14, 36), (26, 50), (14, 64)])],
    "format-justify-left": [line((14, 26), (82, 26)), line((14, 42), (60, 42)), line((14, 58), (82, 58)), line((14, 74), (60, 74))],
    "format-justify-center": [line((14, 26), (82, 26)), line((26, 42), (70, 42)), line((14, 58), (82, 58)), line((26, 74), (70, 74))],
    "format-justify-right": [line((14, 26), (82, 26)), line((36, 42), (82, 42)), line((14, 58), (82, 58)), line((36, 74), (82, 74))],
    "format-justify-fill": [line((14, 26), (82, 26)), line((14, 42), (82, 42)), line((14, 58), (82, 58)), line((14, 74), (82, 74))],
    "format-text-bold": [poly([(30, 80), (30, 16), (52, 16)]), arc(52, 32, 16, 16, -PI / 2, PI / 2), poly([(52, 48), (30, 48)]),
                         poly([(52, 48), (58, 48)]), arc(56, 64, 16, 16, -PI / 2, PI / 2), poly([(56, 80), (30, 80)])],
    "format-text-italic": [line((40, 16), (68, 16)), line((28, 80), (56, 80)), line((54, 16), (42, 80))],
    "format-text-underline": [poly([(28, 14), (28, 50)]), arc(48, 50, 20, 22, PI, 0), poly([(68, 50), (68, 14)]), line((20, 84), (76, 84))],
    "format-text-strikethrough": [arc(48, 32, 16, 16, -0.6, -3 * PI / 2), arc(48, 64, 16, 16, -PI / 2, 2.6), line((16, 48), (80, 48))],
    "go-bottom": [line((48, 14), (48, 62)), poly([(28, 44), (48, 64), (68, 44)]), line((20, 82), (76, 82))],
    "go-top": [line((48, 84), (48, 36)), poly([(28, 54), (48, 34), (68, 54)]), line((20, 14), (76, 14))],
    "go-first": [line((22, 16), (22, 80)), poly([(70, 24), (34, 48), (70, 72)])],
    "go-last": [line((74, 16), (74, 80)), poly([(26, 24), (62, 48), (26, 72)])],
    "go-home": PL["user-home"],
    "go-jump": [poly([(20, 74), (20, 42), (66, 42)]), poly([(52, 28), (68, 42), (52, 56)])],
    "mail-forward": [poly([(14, 68), (14, 46), (26, 34), (66, 34)]), poly([(54, 20), (72, 34), (54, 48)])],
    "mail-reply-sender": [poly([(82, 68), (82, 46), (70, 34), (30, 34)]), poly([(42, 20), (24, 34), (42, 48)])],
    "mail-reply-all": [poly([(88, 68), (88, 46), (76, 34), (44, 34)]), poly([(56, 20), (38, 34), (56, 48)]),
                       poly([(36, 20), (18, 34), (36, 48)])],
    "mail-mark-important": [circle(48, 48, 34), line((48, 28), (48, 54)), circle(48, 68, 2.4)],
    "mail-mark-junk": ENV + [line((64, 62), (84, 82)), line((84, 62), (64, 82))],
    "mail-mark-notjunk": ENV + [poly([(60, 70), (70, 80), (88, 60)])],
    "mail-mark-read": ST["mail-read"],
    "mail-mark-unread": ST["mail-unread"],
    "mail-message-new": ENV + [line((82, 8), (82, 30)), line((71, 19), (93, 19))],
    "mail-send": [poly([(10, 46), (86, 12), (60, 84), (46, 56)], True), line((46, 56), (86, 12))],
    "mail-send-receive": I["sync"],
    "media-eject": [poly([(48, 20), (80, 56), (16, 56)], True), line((16, 76), (80, 76))],
    "media-seek-backward": [poly([(80, 24), (80, 72), (48, 48)], True), poly([(48, 24), (48, 72), (16, 48)], True)],
    "media-seek-forward": [poly([(16, 24), (16, 72), (48, 48)], True), poly([(48, 24), (48, 72), (80, 48)], True)],
    "object-flip-horizontal": [poly([(38, 22), (38, 74), (12, 74)], True), poly([(58, 22), (58, 74), (84, 74)], True), line((48, 12), (48, 84))],
    "object-flip-vertical": [poly([(22, 38), (74, 38), (74, 12)], True), poly([(22, 58), (74, 58), (74, 84)], True), line((12, 48), (84, 48))],
    "object-rotate-left": mirror(I["restart"]),
    "object-rotate-right": I["restart"],
    "process-stop": [poly([(34, 14), (62, 14), (82, 34), (82, 62), (62, 82), (34, 82), (14, 62), (14, 34)], True),
                     line((34, 34), (62, 62)), line((62, 34), (34, 62))],
    "system-run": I["settings"],
    "tools-check-spelling": [poly([(12, 52), (28, 70), (52, 30)]), line((62, 34), (84, 34)), line((62, 54), (84, 54)), line((62, 74), (84, 74))],
    "view-restore": [poly([(14, 32), (66, 32), (66, 84), (14, 84)], True), poly([(30, 32), (30, 14), (82, 14), (82, 66), (66, 66)])],
    "view-sort-ascending": lines(ROWS, 14, (38, 54, 70, 86)),
    "view-sort-descending": lines(ROWS, 14, (86, 70, 54, 38)),
    "view-list": [line((14, 26), (14, 26)), line((28, 26), (84, 26)), line((14, 48), (14, 48)), line((28, 48), (84, 48)),
                  line((14, 70), (14, 70)), line((28, 70), (84, 70))],
    "view-grid": [rrect(14, 14, 28, 28, 3), rrect(54, 14, 28, 28, 3), rrect(14, 54, 28, 28, 3), rrect(54, 54, 28, 28, 3)],
    "view-more": [circle(22, 48, 5), circle(48, 48, 5), circle(74, 48, 5)],
    "open-menu": [line((16, 26), (80, 26)), line((16, 48), (80, 48)), line((16, 70), (80, 70))],
    "window-new": [rrect(12, 18, 72, 60, 5), line((12, 34), (84, 34)), line((48, 44), (48, 68)), line((36, 56), (60, 56))],
    "zoom-fit-best": [poly([(14, 36), (14, 14), (36, 14)]), poly([(60, 14), (82, 14), (82, 36)]),
                      poly([(82, 60), (82, 82), (60, 82)]), poly([(36, 82), (14, 82), (14, 60)]), circle(48, 48, 12)],
    "zoom-original": [circle(40, 40, 22), line((56, 56), (82, 82)), line((40, 30), (40, 50)), line((34, 36), (40, 30))],
    "pan-up": [poly([(22, 62), (48, 34), (74, 62)])],
    "pan-down": [poly([(22, 34), (48, 62), (74, 34)])],
    "pan-start": [poly([(62, 22), (34, 48), (62, 74)])],
    "pan-end": [poly([(34, 22), (62, 48), (34, 74)])],
}

SLIDERS = [line((24, 16), (24, 80)), line((48, 16), (48, 80)), line((72, 16), (72, 80)),
           circle(24, 34, 7), circle(48, 62, 7), circle(72, 44, 7)]

APPS = {
    "accessories-calculator": [rrect(18, 10, 60, 76, 5), rrect(28, 20, 40, 16, 2)]
    + [line((x, y), (x + 6, y)) for y in (52, 64, 76) for x in (30, 45, 60)],
    "accessories-character-map": [arc(48, 40, 22, 22, 2.2, 2 * PI + 0.94), poly([(35, 58), (35, 74), (22, 74)]),
                                  poly([(61, 58), (61, 74), (74, 74)])],
    "accessories-dictionary": [rrect(18, 12, 60, 72, 5), poly([(32, 64), (48, 28), (64, 64)]), line((38, 52), (58, 52))],
    "accessories-text-editor": page() + [line((32, 46), (52, 46)), line((32, 58), (48, 58)), line((62, 78), (86, 54))],
    "help-browser": ST["dialog-question"],
    "multimedia-volume-control": SLIDERS,
    "preferences-desktop-accessibility": [circle(48, 20, 7), line((16, 38), (80, 38)), line((48, 38), (48, 60)),
                                          line((48, 60), (34, 84)), line((48, 60), (62, 84))],
    "preferences-desktop-font": [poly([(22, 80), (48, 16), (74, 80)]), line((33, 58), (63, 58))],
    "preferences-desktop-keyboard": DV["input-keyboard"],
    "preferences-desktop-locale": I["internet"],
    "preferences-desktop-multimedia": MT["audio-x-generic"],
    "preferences-desktop-screensaver": [rrect(10, 14, 76, 52, 5), line((36, 82), (60, 82)), line((48, 66), (48, 82))]
    + xf(I["suspend"][:1], 0.5, 16, 12),
    "preferences-desktop-theme": I["graphics"],
    "preferences-desktop-wallpaper": MT["image-x-generic"],
    "preferences-desktop": I["settings"],
    "preferences-other": SLIDERS,
    "system-file-manager": [rrect(10, 16, 76, 64, 5), line((38, 16), (38, 80)), line((48, 34), (76, 34)), line((48, 48), (76, 48)), line((48, 62), (68, 62))],
    "system-software-install": MT["package-x-generic"],
    "system-software-update": ST["software-update-available"],
    "utilities-system-monitor": [rrect(10, 16, 76, 56, 5), poly([(18, 54), (32, 54), (40, 30), (52, 64), (60, 44), (78, 44)]),
                                 line((36, 84), (60, 84)), line((48, 72), (48, 84))],
    "utilities-terminal": MT["application-x-executable"],
    "internet-mail": ENV,
    "internet-web-browser": I["internet"],
    "internet-chat": [rrect(10, 16, 76, 48, 10), poly([(30, 64), (28, 84), (50, 64)])],
    "system-users": PL["network-workgroup"],
    "avatar-default": [circle(48, 48, 34), circle(48, 38, 9), arc(48, 74, 17, 17, PI, 2 * PI)],
}

CONTEXTS = {"actions": ACTIONS, "applications": APPS}
