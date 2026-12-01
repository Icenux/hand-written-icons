"""Definitions of the desktop icons (freedesktop names) on a 96×96 canvas.

Structure: CONTEXTS[context][name] = list of paths (see the geometry helpers in handicons.py).
Contexts correspond to the theme folders (actions, places, mimetypes, status, devices, categories).
Margin ≥ 12 px so the stroke (width 4.4) is not clipped.
"""
import math

import handicons as h
from handicons import arc, circle, line, poly, rrect

I = h.ICONS


def arrow(direction):
    """go-* arrow: shaft + head."""
    if direction == "previous":
        return [line((82, 48), (18, 48)), poly([(40, 26), (18, 48), (40, 70)])]
    if direction == "next":
        return [line((14, 48), (78, 48)), poly([(56, 26), (78, 48), (56, 70)])]
    if direction == "up":
        return [line((48, 82), (48, 18)), poly([(26, 40), (48, 18), (70, 40)])]
    return [line((48, 14), (48, 78)), poly([(26, 56), (48, 78), (70, 56)])]


def page():
    return [poly([(22, 10), (58, 10), (76, 28), (76, 86), (22, 86)], True), poly([(58, 10), (58, 28), (76, 28)])]


def speaker():
    return [poly([(12, 38), (28, 38), (46, 22), (46, 74), (28, 58), (12, 58)], True)]


TRASH = [line((16, 28), (80, 28)), poly([(38, 28), (38, 16), (58, 16), (58, 28)]),
         poly([(22, 28), (26, 82), (70, 82), (74, 28)]), line((40, 40), (41, 70)), line((56, 40), (55, 70))]

FOLDER = [poly([(12, 28), (36, 28), (44, 38), (84, 38), (84, 76), (12, 76)], True)]

CROSS = [line((22, 22), (74, 74)), line((74, 22), (22, 74))]
SLASH = line((18, 16), (78, 80))


def battery(bars):
    return ([rrect(10, 30, 66, 36, 6), poly([(76, 42), (86, 42), (86, 54), (76, 54)])]
            + [line((x, 40), (x, 56)) for x in (25, 41, 57)[:bars]])


def volume(arcs):
    return speaker() + [arc(50, 48, r, r, -0.85, 0.85) for r in (14, 26, 38)[:arcs]]


WIFI = [circle(48, 72, 2.5), arc(48, 72, 16, 16, -2.37, -0.77), arc(48, 72, 30, 30, -2.37, -0.77),
        arc(48, 72, 44, 44, -2.37, -0.77)]
MIC = [rrect(36, 10, 24, 40, 12), arc(48, 42, 26, 26, 0.15, 2.99), line((48, 68), (48, 80)), line((34, 82), (62, 82))]
BLUETOOTH = [line((48, 12), (48, 84)), poly([(26, 34), (70, 62), (48, 84), (48, 12), (70, 34), (26, 62)])]
SUN = [circle(48, 48, 13)] + [line((48 + 24 * math.cos(a), 48 + 24 * math.sin(a)),
                                   (48 + 36 * math.cos(a), 48 + 36 * math.sin(a)), 0)
                               for a in [i * math.pi / 4 for i in range(8)]]

CONTEXTS = {
    "actions": {
        "document-new": page() + [line((49, 44), (49, 68)), line((37, 56), (61, 56))],
        "document-open": [poly([(12, 76), (12, 28), (36, 28), (44, 36), (74, 36), (74, 46)]),
                          poly([(12, 76), (22, 48), (88, 48), (78, 76)], True)],
        "document-save": [poly([(14, 14), (70, 14), (82, 26), (82, 82), (14, 82)], True),
                          poly([(28, 14), (28, 34), (62, 34), (62, 14)]),
                          poly([(26, 82), (26, 56), (70, 56), (70, 82)])],
        "edit-copy": [rrect(34, 14, 46, 56, 4), poly([(26, 26), (14, 26), (14, 82), (60, 82), (60, 74)])],
        "edit-delete": TRASH,
        "edit-find": [circle(40, 40, 22), line((56, 56), (82, 82))],
        "list-add": [line((48, 18), (48, 78)), line((18, 48), (78, 48))],
        "list-remove": [line((18, 48), (78, 48))],
        "go-previous": arrow("previous"),
        "go-next": arrow("next"),
        "go-up": arrow("up"),
        "go-down": arrow("down"),
        "view-refresh": I["sync"],
        "window-close": CROSS,
        "system-shutdown": I["shutdown"],
        "system-reboot": I["restart"],
        "system-lock-screen": I["lock"],
        "system-log-out": I["logout"],
        "system-suspend": I["suspend"],
        "system-hibernate": I["hibernate"],
        "system-search": [circle(40, 40, 22), line((56, 56), (82, 82))],
        "media-playback-start": [poly([(30, 16), (30, 80), (80, 48)], True)],
        "media-playback-pause": [line((34, 18), (34, 78)), line((62, 18), (62, 78))],
        "media-playback-stop": [poly([(22, 22), (74, 22), (74, 74), (22, 74)], True)],
        "media-skip-forward": [poly([(14, 20), (14, 76), (58, 48)], True), line((76, 20), (76, 76))],
        "media-skip-backward": [poly([(82, 20), (82, 76), (38, 48)], True), line((20, 20), (20, 76))],
        "media-record": [circle(48, 48, 32), circle(48, 48, 12)],
        "view-fullscreen": [poly([(14, 36), (14, 14), (36, 14)]), poly([(60, 14), (82, 14), (82, 36)]),
                            poly([(82, 60), (82, 82), (60, 82)]), poly([(36, 82), (14, 82), (14, 60)])],
        "zoom-in": [circle(40, 40, 22), line((56, 56), (82, 82)), line((40, 30), (40, 50)), line((30, 40), (50, 40))],
        "zoom-out": [circle(40, 40, 22), line((56, 56), (82, 82)), line((30, 40), (50, 40))],
        "edit-cut": [circle(28, 70, 10), circle(68, 70, 10), line((34, 62), (72, 14)), line((62, 62), (24, 14))],
        "edit-paste": [rrect(18, 18, 60, 66, 6), poly([(36, 18), (36, 10), (60, 10), (60, 18)]),
                       line((30, 46), (66, 46)), line((30, 62), (54, 62))],
        "edit-undo": [arc(50, 56, 26, 26, math.pi, 2 * math.pi + 0.6)] + h.arrowhead(50, 56, 26, math.pi, 11, cw=False),
        "edit-redo": [arc(50, 56, 26, 26, math.pi - 0.6, 2 * math.pi)] + h.arrowhead(50, 56, 26, 2 * math.pi, 11),
        "document-print": [poly([(26, 38), (26, 14), (70, 14), (70, 38)]), rrect(10, 38, 76, 32, 6),
                           poly([(26, 62), (26, 84), (70, 84), (70, 62)]), circle(72, 50, 2.2)],
        "window-minimize": [line((20, 72), (76, 72))],
        "window-maximize": [poly([(20, 20), (76, 20), (76, 76), (20, 76)], True)],
    },
    "places": {
        "folder": FOLDER,
        "folder-open": [poly([(12, 76), (12, 28), (36, 28), (44, 36), (74, 36), (74, 46)]),
                        poly([(12, 76), (22, 48), (88, 48), (78, 76)], True)],
        "user-home": [poly([(10, 48), (48, 16), (86, 48)]), poly([(20, 42), (20, 82), (76, 82), (76, 42)]),
                      poly([(41, 82), (41, 60), (55, 60), (55, 82)])],
        "user-trash": TRASH,
    },
    "mimetypes": {
        "text-x-generic": page() + [line((32, 46), (66, 46)), line((32, 58), (66, 58)), line((32, 70), (54, 70))],
        "image-x-generic": [rrect(10, 20, 76, 56, 6), circle(32, 40, 6),
                            poly([(14, 70), (36, 52), (50, 64), (64, 48), (82, 70)])],
        "audio-x-generic": [circle(34, 68, 10), line((44, 68), (44, 20)),
                            poly([(44, 20), (72, 30), (72, 42), (44, 32)])],
        "video-x-generic": [rrect(10, 24, 76, 48, 6), poly([(40, 36), (40, 60), (62, 48)], True)],
        "application-x-executable": [rrect(10, 16, 76, 64, 6), line((10, 32), (86, 32)),
                                     poly([(24, 46), (34, 54), (24, 62)]), line((40, 64), (58, 64))],
    },
    "status": {
        "dialog-information": [circle(48, 48, 34), line((48, 44), (48, 68)), circle(48, 30, 2.5)],
        "dialog-warning": [poly([(48, 14), (86, 80), (10, 80)], True), line((48, 38), (48, 58)), circle(48, 69, 2.2)],
        "dialog-error": [circle(48, 48, 34), line((34, 34), (62, 62)), line((62, 34), (34, 62))],
        "battery-full": battery(3),
        "battery-good": battery(2),
        "battery-low": battery(1),
        "battery-empty": battery(0),
        "battery-full-charging": battery(0) + [poly([(52, 34), (38, 50), (54, 50), (42, 66)])],
        "battery-missing": battery(0) + [line((34, 40), (52, 56)), line((52, 40), (34, 56))],
        "network-wireless": WIFI,
        "network-wireless-offline": WIFI + [SLASH],
        "network-wired": [rrect(38, 12, 20, 18, 3), line((48, 30), (48, 44)), line((20, 44), (76, 44)),
                          line((20, 44), (20, 56)), line((76, 44), (76, 56)), rrect(10, 56, 20, 18, 3),
                          rrect(38, 56, 20, 18, 3), rrect(66, 56, 20, 18, 3), line((48, 44), (48, 56))],
        "network-offline": [circle(48, 48, 32), line((16, 48), (80, 48)), SLASH],
        "network-vpn": [poly([(48, 12), (80, 24), (80, 50), (48, 84), (16, 50), (16, 24)], True),
                        circle(48, 40, 6), line((48, 47), (48, 60))],
        "bluetooth-active": BLUETOOTH,
        "bluetooth-disabled": BLUETOOTH + [SLASH],
        "display-brightness": SUN,
        "dialog-question": [circle(48, 48, 34), arc(48, 40, 11, 11, math.pi, 2 * math.pi + 1.3),
                            line((48, 52), (48, 57)), circle(48, 66, 2.2)],
        "audio-input-microphone": MIC,
        "microphone-sensitivity-muted": MIC + [SLASH],
        "audio-volume-low": volume(1),
        "audio-volume-medium": volume(2),
        "audio-volume-high": volume(3),
        "audio-volume-muted": speaker() + [line((60, 38), (82, 58)), line((82, 38), (60, 58))],
    },
    "devices": {
        "computer": [rrect(10, 14, 76, 50, 5), poly([(36, 64), (34, 80), (62, 80), (60, 64)]),
                     line((26, 82), (70, 82))],
        "drive-harddisk": [rrect(10, 30, 76, 38, 8), line((22, 56), (50, 56)), circle(70, 56, 2.5)],
        "input-keyboard": [rrect(8, 22, 80, 52, 6), line((24, 40), (30, 40)), line((45, 40), (51, 40)),
                           line((66, 40), (72, 40)), line((28, 58), (68, 58))],
    },
    "categories": {
        "applications-graphics": I["graphics"],
        "applications-games": I["games"],
        "applications-internet": I["internet"],
        "applications-office": I["office"],
        "applications-multimedia": I["multimedia"],
        "preferences-system": I["settings"],
        "applications-utilities": I["tools"],
        "applications-other": I["other"],
        "applications-system": I["system"],
        "applications-education": I["education"],
        "applications-development": I["development"],
    },
}

# freedesktop contexts (value of Context= in index.theme)
CONTEXT_NAMES = {"actions": "Actions", "places": "Places", "mimetypes": "MimeTypes", "status": "Status",
                 "devices": "Devices", "categories": "Categories"}

CONTEXT_NAMES["emblems"] = "Emblems"
CONTEXT_NAMES["applications"] = "Applications"
CONTEXT_NAMES["emotes"] = "Emotes"
ORIGIN = {n: "batch1-2" for icons in CONTEXTS.values() for n in icons}

# further batches: every module has its own CONTEXTS (context -> name -> paths); order = batch order.
# A batch imports this module and reads the icons of the earlier batches from CONTEXTS while it is loaded, so this
# module is the entry point: import it before importing any batch module directly (see defs_ui.py).
EXTRA = ["defs_places_files", "defs_devices", "defs_status", "defs_actions_apps", "defs_rest", "defs_apps", "defs_adwaita"]

import importlib  # noqa: E402
import os  # noqa: E402

# optional local module with icons of your own apps (not in the public repository; HW_PUBLIC=1 turns it off)
if os.environ.get("HW_PUBLIC") != "1" and os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)), "defs_apps_private.py")):
    EXTRA.append("defs_apps_private")

for _mod in EXTRA:
    _m = importlib.import_module(_mod)
    for _ctx, _icons in _m.CONTEXTS.items():
        CONTEXTS.setdefault(_ctx, {}).update(_icons)
        ORIGIN.update({n: _mod for n in _icons})
