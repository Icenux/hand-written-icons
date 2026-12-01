"""Batch 9: names used by GTK/GNOME applications beyond the spec (compared with the names in Adwaita; names only, no content).

The list of missing names is in spec/adwaita_missing.txt (context name). The -rtl mirrors and battery levels are generated from drawings.
"""
import math
import os

import handicons as h
from defs_actions_apps import HANDSET
from defs_desktop import CONTEXTS as BASE
from defs_desktop import SLASH, SUN, WIFI, page
from defs_rest import CORNERS, EYES, FROWN, OPEN, SHUT, SMILE, WAVE, face
from defs_status import LOCK, person, star
from handicons import arc, circle, line, poly, rrect

I = h.ICONS
PI = math.pi
ALL = {n: p for c in BASE.values() for n, p in c.items()}
from paths import SPEC


def mirror(paths):
    return [[(96 - x, y) for x, y in p] for p in paths]


def xf(paths, s=1.0, dx=0.0, dy=0.0):
    return [[(x * s + dx, y * s + dy) for x, y in p] for p in paths]


def dots(cx, cy, gap=9, r=2.2):
    return [circle(cx - gap, cy, r), circle(cx, cy, r), circle(cx + gap, cy, r)]


def bang(cx, cy):
    return [line((cx, cy - 9), (cx, cy + 1)), circle(cx, cy + 7, 2)]


def heart(cx, cy, r):
    return [arc(cx - r / 2, cy, r / 2, r / 2, PI, 2 * PI) + arc(cx + r / 2, cy, r / 2, r / 2, PI, 2 * PI)
            + [(cx + r, cy), (cx, cy + 1.15 * r), (cx - r, cy)]]


def bolt(cx=48, cy=48, s=1.0):
    return [poly([(cx + 4 * s, cy - 18 * s), (cx - 10 * s, cy + 2 * s), (cx + 6 * s, cy + 2 * s), (cx - 6 * s, cy + 20 * s)])]


def tick(cx, cy):
    return [poly([(cx - 10, cy), (cx - 2, cy + 8), (cx + 12, cy - 10)])]


def check_in_circle():
    return [circle(48, 48, 34), poly([(32, 50), (44, 62), (66, 36)])]


G = {}      # name -> paths (new icons of this batch)
CTX = {}    # name -> context

# contexts as in Adwaita; legacy → applications, ui → status
SRC = {}
path = os.path.join(SPEC, "adwaita_missing.txt")
for ln in open(path):
    c, n = ln.split()
    SRC[n] = {"legacy": "applications", "ui": "status"}.get(c, c)


def add(name, paths):
    G[name] = paths


def look(n):
    return G.get(n) or ALL[n]


# ---------- battery ----------
def battery_lvl(n, top=()):
    return ([rrect(10, 38, 66, 36, 6), poly([(76, 50), (86, 50), (86, 62), (76, 62)])]
            + [line((22 + 11 * i, 47), (22 + 11 * i, 65)) for i in range(n)] + list(top))


CHG = bolt(48, 22, 0.9)
PLUG = [line((38, 8), (38, 22)), line((58, 8), (58, 22)), line((32, 22), (64, 22))]
OK = tick(48, 22)
for lv in range(0, 101, 10):
    n = -(-lv // 20)
    add(f"battery-level-{lv}", battery_lvl(n))
    add(f"battery-level-{lv}-plugged-in", battery_lvl(n, PLUG))
    add(f"battery-level-{lv}-charged" if lv == 100 else f"battery-level-{lv}-charging",
        battery_lvl(n, OK if lv == 100 else CHG))
add("battery-action", battery_lvl(0, [line((43, 47), (43, 58)), circle(43, 66, 2)]))
add("battery-empty-charging", battery_lvl(0, CHG))
add("battery-caution-charging", battery_lvl(1, CHG))
add("battery-low-charging", battery_lvl(1, CHG))
add("battery-good-charging", battery_lvl(3, CHG))
add("battery-full-charged", battery_lvl(5, OK))
add("ac-adapter", [rrect(26, 36, 44, 36, 6), line((38, 36), (38, 18)), line((58, 36), (58, 18)), line((48, 72), (48, 86))])
add("gnome-power-manager", battery_lvl(3))

# ---------- network ----------
def wifi_level(k, extra=()):
    r = (11, 22, 33, 44)
    return [circle(48, 76, 2.5)] + [arc(48, 76, x, x, -2.37, -0.77) for x in r[:k]] + list(extra)


for nm, k in (("none", 0), ("weak", 1), ("ok", 2), ("good", 3), ("excellent", 4)):
    add(f"network-wireless-signal-{nm}", wifi_level(k))
add("network-wireless-acquiring", wifi_level(3, dots(72, 76, 7)))
add("network-wireless-connected", wifi_level(3, tick(70, 72)))
add("network-wireless-disabled", wifi_level(3, [SLASH]))
add("network-wireless-hardware-disabled", wifi_level(3, [SLASH, circle(72, 74, 9)]))
add("network-wireless-hotspot", wifi_level(3, [circle(48, 48, 5)]))
add("network-wireless-no-route", wifi_level(3, bang(76, 70)))
NETW = ALL["network-wired"]
add("network-wired-acquiring", NETW + dots(48, 90, 9))
add("network-wired-disconnected", NETW + [SLASH])
add("network-wired-no-route", NETW + bang(80, 22))
VPN = ALL["network-vpn"]
add("network-vpn-acquiring", VPN + dots(48, 92, 8))
add("network-vpn-disabled", VPN + [SLASH])
add("network-vpn-disconnected", VPN + [SLASH])
add("network-vpn-no-route", VPN + bang(80, 20))
add("network-no-route", ALL["network-error"])


def bars(k, extra=()):
    out = []
    for i in range(4):
        x, top = 20 + 18 * i, 66 - 14 * i
        out.append(line((x, 82), (x, top)) if i < k else circle(x, 82, 2.4))
    return out + list(extra)


for nm, k in (("none", 0), ("weak", 1), ("ok", 2), ("good", 3), ("excellent", 4)):
    add(f"network-cellular-signal-{nm}", bars(k))
add("network-cellular-connected", bars(4, tick(76, 20)))
add("network-cellular-acquiring", bars(2, dots(70, 18, 8)))
add("network-cellular-disabled", bars(4, [SLASH]))
add("network-cellular-hardware-disabled", bars(4, [SLASH, circle(76, 20, 8)]))
add("network-cellular-no-route", bars(4, bang(78, 18)))
add("network-cellular-offline", bars(0, [SLASH]))
TOWER = [line((48, 40), (48, 86)), poly([(32, 86), (48, 40), (64, 86)])]
for nm, k in (("gprs", 1), ("edge", 1), ("2g", 1), ("3g", 2), ("hspa", 2), ("4g", 3), ("5g", 3)):
    add(f"network-cellular-{nm}", TOWER + [arc(48, 36, 10 * j + 8, 10 * j + 8, -2.3, -0.84) for j in range(1, k + 1)])
add("network-cellular", TOWER + [arc(48, 36, 18, 18, -2.3, -0.84), arc(48, 36, 30, 30, -2.3, -0.84)])
add("airplane-mode", [poly([(48, 10), (54, 34), (88, 56), (88, 64), (54, 56), (52, 76), (64, 84), (64, 90), (48, 86), (32, 90),
                            (32, 84), (44, 76), (42, 56), (8, 64), (8, 56), (42, 34)], True)])
add("airplane-mode-disabled", G["airplane-mode"] + [SLASH])
BT = ALL["bluetooth-active"]
add("bluetooth", BT)
add("bluetooth-acquiring", BT + dots(76, 78, 7))
add("bluetooth-disconnected", BT + [SLASH])
add("bluetooth-hardware-disabled", BT + [SLASH, circle(72, 76, 9)])
add("thunderbolt", bolt(48, 48, 1.6))
add("thunderbolt-acquiring", bolt(40, 48, 1.4) + dots(76, 80, 7))
add("network-receive-rtl", ALL["network-receive"])
add("network-transmit-rtl", ALL["network-transmit"])

# ---------- audio / microphone / camera ----------
MIC = ALL["audio-input-microphone"]
add("microphone", MIC)
add("microphone-disabled", MIC + [SLASH])
add("microphone-hardware-disabled", MIC + [SLASH, circle(76, 74, 9)])
for lvl, k in (("low", 1), ("medium", 2), ("high", 3)):
    add(f"microphone-sensitivity-{lvl}", MIC + [line((72 + 6 * i, 52 - 6 * i * 1 - 2), (72 + 6 * i, 70 + 4 * i)) for i in range(k)])
add("audio-volume-overamplified", ALL["audio-volume-high"] + [line((72, 16), (84, 8)), line((82, 28), (94, 24))])
add("camera-disabled", ALL["camera-video"] + [SLASH])
add("camera-hardware-disabled", ALL["camera-video"] + [SLASH, circle(76, 76, 9)])
add("camera-switch", ALL["camera-photo"] + [arc(48, 53, 22, 22, 0.4, 2.7)] + h.arrowhead(48, 53, 22, 2.7, 8))
add("keyboard-brightness", [rrect(12, 46, 72, 34, 5), line((28, 60), (68, 60)), line((28, 70), (68, 70))]
    + [line((48 + 20 * math.cos(a), 26 + 20 * math.sin(a)), (48 + 28 * math.cos(a), 26 + 28 * math.sin(a)), 0)
       for a in (-2.4, -1.57, -0.74)] + [circle(48, 28, 6)])
add("media-playlist-consecutive", [poly([(14, 34), (82, 34)]), poly([(14, 62), (82, 62)]), poly([(70, 22), (82, 34), (70, 46)]),
                                   poly([(70, 50), (82, 62), (70, 74)])])
add("media-playlist-repeat-song", ALL["media-playlist-repeat"] + [line((48, 40), (48, 56))])
add("alarm", [circle(48, 52, 28), line((48, 34), (48, 52)), line((48, 52), (60, 60)), circle(20, 22, 8), circle(76, 22, 8)])
add("daytime-sunrise", [arc(48, 66, 20, 20, PI, 2 * PI), line((10, 66), (86, 66))]
    + [line((48 + 28 * math.cos(a), 66 + 28 * math.sin(a)), (48 + 38 * math.cos(a), 66 + 38 * math.sin(a)), 0) for a in (-2.4, -1.57, -0.74)]
    + [line((48, 78), (48, 90)), poly([(40, 84), (48, 76), (56, 84)])])
add("daytime-sunset", [arc(48, 66, 20, 20, PI, 2 * PI), line((10, 66), (86, 66))]
    + [line((48 + 28 * math.cos(a), 66 + 28 * math.sin(a)), (48 + 38 * math.cos(a), 66 + 38 * math.sin(a)), 0) for a in (-2.4, -1.57, -0.74)]
    + [line((48, 76), (48, 90)), poly([(40, 82), (48, 90), (56, 82)])])
add("night-light", I["suspend"][:1])
add("night-light-disabled", I["suspend"][:1] + [SLASH])
add("location-services-active", ALL["find-location"])
add("location-services-disabled", ALL["find-location"] + [SLASH])
add("mark-location", ALL["find-location"])

# ---------- status ----------
STAR = star()
add("starred", STAR + [line((36, 46), (60, 46)), line((40, 56), (56, 56)), line((44, 66), (52, 66))])
add("non-starred", STAR)
add("semi-starred", STAR + [line((38, 44), (38, 60)), line((46, 38), (46, 66))])
add("star-new", STAR + [line((82, 10), (82, 30)), line((72, 20), (92, 20))])
add("notifications-disabled", [arc(48, 38, 22, 22, PI, 2 * PI), poly([(26, 38), (26, 60), (16, 70), (80, 70), (70, 60), (70, 38)]),
                               arc(48, 76, 8, 6, 0, PI), SLASH])
BELL = [arc(48, 38, 22, 22, PI, 2 * PI), poly([(26, 38), (26, 60), (16, 70), (80, 70), (70, 60), (70, 38)]), arc(48, 76, 8, 6, 0, PI)]
add("computer-fail", ALL["computer"] + [line((36, 30), (60, 52)), line((60, 30), (36, 52))])
add("content-loading", ALL["image-loading"])
add("changes-allow", [rrect(22, 44, 52, 38, 6), arc(48, 44, 16, 18, PI, 2 * PI - 0.2), line((48, 58), (48, 68))])
add("changes-prevent", LOCK)
add("channel-secure", LOCK)
add("channel-insecure", [rrect(22, 44, 52, 38, 6), arc(66, 44, 16, 18, PI, 2 * PI), line((48, 58), (48, 68))])
add("printer-warning", xf(ALL["printer"], 0.78, 0, 2) + [poly([(72, 52), (88, 82), (56, 82)], True), line((72, 62), (72, 72)), circle(72, 77, 1.6)])
add("printer-network", ALL["printer"] + [line((48, 88), (48, 94)), line((24, 94), (72, 94))])
add("screen-shared", ALL["video-display"] + [poly([(34, 46), (50, 30), (50, 40), (64, 40), (64, 52), (50, 52), (50, 62)])])
add("touchpad-disabled", [rrect(10, 28, 76, 50, 6), line((10, 62), (86, 62)), SLASH])
add("touch-disabled", [circle(48, 48, 10), circle(48, 48, 26), SLASH])
add("input-touchpad", [rrect(10, 28, 76, 50, 6), line((10, 62), (86, 62)), line((48, 62), (48, 78))])
add("user-invisible", [poly([(10, 48), (48, 24), (86, 48), (48, 72)], True), circle(48, 48, 10), SLASH])
add("user-not-tracked", person(48, 28, 11, 24) + [line((10, 84), (86, 84))])
add("user-status-pending", person(36, 28, 10, 20) + dots(68, 70, 9))
add("view-reveal", [poly([(10, 48), (48, 24), (86, 48), (48, 72)], True), circle(48, 48, 10)])
add("view-conceal", G["view-reveal"] + [SLASH])
add("weather-tornado", [line((16, 20), (80, 20)), line((22, 34), (74, 34)), line((30, 48), (66, 48)), line((38, 62), (58, 62)), line((46, 76), (52, 76))])
add("weather-windy", [poly([(10, 34), (56, 34)]), arc(56, 24, 10, 10, PI / 2, -PI), poly([(10, 54), (72, 54)]), arc(72, 66, 10, 10, -PI / 2, PI),
                      poly([(10, 78), (46, 78)])])

# ---------- orientation ----------
def phone_o(w, h_, notch):
    x, y = 48 - w / 2, 48 - h_ / 2
    return [rrect(x, y, w, h_, 6)] + notch


add("orientation-landscape", phone_o(72, 44, [line((18, 40), (18, 56))]))
add("orientation-landscape-inverse", phone_o(72, 44, [line((78, 40), (78, 56))]))
add("orientation-portrait-left", phone_o(44, 72, [line((40, 20), (56, 20))]))
add("orientation-portrait-right", phone_o(44, 72, [line((40, 76), (56, 76))]))
add("rotation-allowed", [arc(48, 48, 28, 28, 0.4, 5.6)] + h.arrowhead(48, 48, 28, 5.6, 11))
add("rotation-locked", [arc(48, 48, 34, 34, 0.4, 5.6)] + h.arrowhead(48, 48, 34, 5.6, 9) + [rrect(36, 46, 24, 20, 3), arc(48, 46, 7, 8, PI, 2 * PI)])
add("power-profile-balanced", [arc(48, 58, 34, 34, PI, 2 * PI), line((48, 58), (48, 28)), line((14, 58), (82, 58))])
add("power-profile-performance", [arc(48, 58, 34, 34, PI, 2 * PI), line((48, 58), (72, 32)), line((14, 58), (82, 58))])
add("power-profile-power-saver", [poly([(20, 76), (24, 40), (50, 18), (76, 22), (72, 56), (46, 76)], True), line((26, 72), (62, 38))])

# ---------- calls ----------
add("call-incoming", HANDSET + [line((88, 12), (64, 36)), poly([(64, 22), (64, 36), (78, 36)])])
add("call-outgoing", HANDSET + [line((64, 36), (88, 12)), poly([(76, 12), (88, 12), (88, 24)])])
add("call-missed", HANDSET + [line((66, 14), (86, 34)), line((86, 14), (66, 34))])

# ---------- actions ----------
add("action-unavailable", ALL["emblem-unreadable"])
add("chat-message-new", ALL["internet-chat"] + [line((82, 6), (82, 26)), line((72, 16), (92, 16))])
add("color-select", [poly([(24, 72), (56, 40), (64, 48), (32, 80)], True), line((60, 44), (76, 28)), circle(80, 24, 7), line((18, 82), (28, 76))])
add("font-select", ALL["preferences-desktop-font"] + [line((78, 26), (90, 26)), line((84, 20), (84, 32))])
add("error-correct", [poly([(10, 74), (20, 66), (30, 74), (40, 66), (50, 74), (60, 66), (70, 74), (80, 66), (88, 72)]), line((16, 50), (36, 20)),
                      line((36, 20), (56, 50)), line((22, 40), (50, 40))])
add("edit-clear-all", ALL["edit-clear"])
add("edit-select", ALL["edit-select-all"])
add("object-select", check_in_circle())
add("format-text-direction", ALL["format-text-direction-ltr"])
add("format-text-plaintext", [line((20, 24), (76, 24)), line((48, 24), (48, 80)), line((38, 80), (58, 80))])
add("format-text-rich", [poly([(22, 70), (48, 14), (74, 70)]), line((32, 52), (64, 52)), line((16, 86), (80, 86))])
add("list-remove-all", [line((14, 26), (60, 26)), line((14, 48), (60, 48)), line((14, 70), (60, 70)), line((68, 36), (86, 56)), line((86, 36), (68, 56))])
add("media-view-subtitles", [rrect(10, 18, 76, 56, 6), line((22, 44), (36, 44)), line((44, 44), (74, 44)), line((22, 58), (52, 58)), line((60, 58), (74, 58))])
add("send-to", ALL["emblem-shared"])
add("selection-mode", [rrect(12, 14, 44, 44, 6), poly([(22, 36), (32, 46), (46, 26)]), line((64, 24), (86, 24)), line((64, 48), (86, 48)),
                       line((12, 76), (86, 76))])
add("sidebar-show", [rrect(10, 16, 76, 64, 5), line((36, 16), (36, 80))])
add("sidebar-show-right", [rrect(10, 16, 76, 64, 5), line((60, 16), (60, 80))])
add("system-switch-user", person(34, 28, 10, 20) + [line((56, 30), (86, 30)), poly([(76, 20), (86, 30), (76, 40)]), line((86, 66), (56, 66)), poly([(66, 56), (56, 66), (66, 76)])])
add("tab-new", [rrect(10, 28, 76, 56, 5), line((10, 40), (86, 40)), line((48, 50), (48, 72)), line((38, 61), (58, 61)), line((14, 16), (44, 16))])
add("value-decrease", [circle(48, 48, 34), line((30, 48), (66, 48))])
add("value-increase", [circle(48, 48, 34), line((30, 48), (66, 48)), line((48, 30), (48, 66))])
add("view-app-grid", [circle(24 + 24 * i, 24 + 24 * j, 5) for i in range(3) for j in range(3)])
add("view-continuous", [rrect(24, 8, 48, 36, 4), rrect(24, 52, 48, 36, 4)])
add("view-dual", [rrect(8, 16, 38, 64, 3), rrect(50, 16, 38, 64, 3)])
add("view-paged", [rrect(22, 12, 52, 72, 4), line((36, 54), (60, 54)), line((36, 40), (60, 40))])
add("view-list-bullet", ALL["view-list"])
add("view-list-ordered", [line((14, 22), (20, 18)), line((20, 18), (20, 34)), line((34, 26), (84, 26)), line((14, 52), (26, 52)), line((34, 50), (84, 50)),
                          line((14, 76), (26, 76)), line((34, 74), (84, 74))])
add("view-mirror", ALL["object-flip-horizontal"])
add("view-more-horizontal", ALL["view-more"])
add("view-pin", [poly([(34, 14), (62, 14), (58, 36), (70, 50), (26, 50), (38, 36)], True), line((48, 50), (48, 86))])
add("view-wrapped", [poly([(78, 24), (78, 54), (24, 54)]), poly([(38, 40), (22, 54), (38, 68)])])
add("window-restore", ALL["view-restore"])
add("application-exit-rtl", ALL["application-exit"])

# ---------- ui ----------
add("checkbox", [rrect(16, 16, 64, 64, 8)])
add("checkbox-checked", [rrect(16, 16, 64, 64, 8), poly([(30, 50), (42, 62), (66, 34)])])
add("checkbox-mixed", [rrect(16, 16, 64, 64, 8), line((32, 48), (64, 48))])
add("radio", [circle(48, 48, 32)])
add("radio-checked", [circle(48, 48, 32), circle(48, 48, 11)])
add("radio-mixed", [circle(48, 48, 32), line((34, 48), (62, 48))])
add("focus-legacy-systray", [rrect(10, 22, 76, 52, 5), circle(30, 48, 6), circle(52, 48, 6), circle(72, 48, 6)])
add("focus-top-bar", [rrect(10, 18, 76, 60, 5), line((10, 34), (86, 34)), line((24, 26), (24, 26))])
add("focus-windows", [rrect(10, 18, 40, 36, 4), rrect(36, 42, 50, 38, 4)])
add("list-drag-handle", [circle(36, 24 + 24 * j, 4) for j in range(3)] + [circle(60, 24 + 24 * j, 4) for j in range(3)])
add("selection-start", [circle(48, 62, 18), line((48, 44), (48, 14)), line((30, 62), (30, 44))])
add("selection-end", [circle(48, 62, 18), line((48, 44), (48, 14)), line((66, 62), (66, 44))])

# ---------- devices ----------
HDD = ALL["drive-harddisk"]
add("drive-harddisk-solidstate", [rrect(10, 22, 76, 52, 6), rrect(26, 34, 44, 28, 3), line((36, 48), (60, 48))])
add("drive-harddisk-usb", HDD + [line((20, 56), (46, 56))] + [line((30, 56), (30, 44)), poly([(26, 48), (30, 42), (34, 48)])])
add("drive-harddisk-system", HDD + [circle(40, 48, 7)])
add("drive-harddisk-ieee1394", HDD + [circle(34, 56, 4), line((44, 56), (56, 56))])
add("drive-multidisk", [rrect(10, 14, 76, 30, 6), rrect(10, 52, 76, 30, 6), circle(70, 29, 2.5), circle(70, 67, 2.5), line((22, 29), (48, 29)),
                        line((22, 67), (48, 67))])
add("media-removable", ALL["drive-removable-media"])
add("media-zip", ALL["media-floppy"] + [line((48, 14), (48, 34))])
DISC = ALL["drive-optical"]
add("media-optical-cd", DISC)
add("media-optical-dvd", DISC + [circle(48, 48, 24)])
add("media-optical-bd", DISC + [arc(48, 48, 24, 24, 0.3, 2.6)])
add("media-optical-cd-audio", DISC + [arc(48, 48, 24, 24, PI + 0.3, 2 * PI - 0.3)])
add("auth-face", [poly([(14, 34), (14, 14), (34, 14)]), poly([(62, 14), (82, 14), (82, 34)]), poly([(82, 62), (82, 82), (62, 82)]), poly([(34, 82), (14, 82), (14, 62)]),
                  circle(38, 42, 2.5), circle(58, 42, 2.5), arc(48, 56, 12, 8, 0.3, PI - 0.3)])
add("auth-fingerprint", [arc(48, 56, 10 + 8 * i, 10 + 8 * i, PI + 0.5 - i * 0.05, 2 * PI - 0.5 + i * 0.05) for i in range(4)] + [line((48, 56), (48, 80))])
add("auth-smartcard", [rrect(10, 22, 76, 52, 6), rrect(20, 34, 22, 18, 3), line((52, 38), (76, 38)), line((52, 52), (70, 52))])
add("auth-sim", [poly([(24, 12), (60, 12), (74, 26), (74, 84), (24, 84)], True), rrect(34, 40, 30, 28, 3), line((34, 54), (64, 54))])
add("auth-sim-locked", G["auth-sim"] + [circle(72, 74, 11)])
add("auth-sim-missing", G["auth-sim"] + [SLASH])
add("colorimeter-colorhug", [circle(48, 48, 32), circle(48, 48, 14), line((48, 16), (48, 8)), line((48, 80), (48, 88))])
add("computer-apple-ipad", [rrect(16, 10, 64, 76, 6), circle(48, 77, 2.5)])
add("tablet", [rrect(16, 10, 64, 76, 6), circle(48, 77, 2.5)])
add("phone-apple-iphone", [rrect(28, 10, 40, 76, 8), line((42, 22), (54, 22)), circle(48, 74, 3)])
add("phone-old", [rrect(26, 10, 44, 76, 6), rrect(34, 18, 28, 16, 2), circle(38, 48, 2.5), circle(48, 48, 2.5), circle(58, 48, 2.5), circle(38, 60, 2.5), circle(48, 60, 2.5),
                  circle(58, 60, 2.5), circle(48, 72, 2.5)])
add("multimedia-player-apple-ipod-touch", ALL["multimedia-player"])
add("ebook-reader", [rrect(18, 10, 60, 76, 6), line((30, 28), (66, 28)), line((30, 40), (66, 40)), line((30, 52), (54, 52)), circle(48, 74, 3)])
add("display-projector", [rrect(8, 30, 56, 32, 6), circle(36, 46, 9), line((64, 40), (88, 24)), line((64, 52), (88, 68)), line((20, 62), (20, 72)), line((52, 62), (52, 72))])
add("tv", [rrect(10, 18, 76, 52, 5), line((30, 70), (22, 84)), line((66, 70), (74, 84)), line((8, 10), (28, 18))])
add("uninterruptible-power-supply", [rrect(14, 14, 68, 68, 6), line((26, 30), (70, 30))] + bolt(48, 56, 1.0))
add("video-joined-displays", [rrect(6, 24, 38, 32, 4), rrect(52, 24, 38, 32, 4), line((22, 56), (22, 66)), line((70, 56), (70, 66)), line((14, 68), (30, 68)),
                              line((62, 68), (78, 68))])
add("video-single-display", ALL["video-display"])

# ---------- emblems, emotes ----------
add("emblem-link", ALL["insert-link"])
add("emblem-synchronizing", ALL["emblem-synchronized"])
add("emote-love", face([], SMILE) + heart(36, 36, 9) + heart(60, 36, 9))
add("face-confused", face(EYES, [poly([(34, 64), (44, 58), (54, 66), (62, 60)])], [line((26, 28), (44, 30))]))
add("face-glasses", face([circle(36, 40, 10), circle(60, 40, 10), line((46, 40), (50, 40))], SMILE))
add("face-shutmouth", face(EYES, [line((34, 62), (62, 62))] + [line((40 + 6 * i, 58), (40 + 6 * i, 66)) for i in range(4)]))
add("face-yawn", face(SHUT, [circle(48, 62, 9)]))

# ---------- categories (emoji) ----------
add("emoji-people", ALL["face-smile"])
add("emoji-recent", ALL["task-due"])
add("emoji-symbols", heart(48, 34, 30))
add("emoji-flags", ALL["flag-aa"])
add("emoji-activities", [circle(48, 48, 34), poly([(48, 32), (62, 42), (56, 58), (40, 58), (34, 42)], True), line((48, 32), (48, 14)), line((62, 42), (80, 36)),
                         line((56, 58), (68, 74)), line((40, 58), (28, 74)), line((34, 42), (16, 36))])
add("emoji-body", [poly([(26, 54), (26, 30)]), poly([(38, 52), (38, 22)]), poly([(50, 52), (50, 18)]), poly([(62, 54), (62, 26)]),
                   poly([(26, 54), (26, 70), (40, 86), (64, 86), (74, 70), (74, 52), (80, 40)])])
add("emoji-food", [circle(48, 56, 28), line((48, 30), (48, 16)), poly([(48, 22), (62, 12), (66, 22), (54, 28)], True)])
add("emoji-nature", [poly([(16, 80), (20, 40), (50, 16), (80, 20), (76, 56), (48, 80)], True), line((22, 76), (62, 36))])
add("emoji-objects", [circle(48, 38, 24), line((38, 66), (58, 66)), line((40, 76), (56, 76)), line((48, 14), (48, 8))])
add("emoji-travel", [rrect(10, 44, 76, 26, 8), poly([(24, 44), (32, 28), (64, 28), (72, 44)]), circle(28, 74, 8), circle(68, 74, 8)])

# ---------- mimetypes ----------
add("application-x-generic", page())
add("application-x-sharedlib", page() + [line((34, 50), (64, 50)), line((34, 64), (64, 64))])
add("application-x-addon", [rrect(26, 38, 44, 44, 5), line((40, 38), (40, 16)), line((56, 38), (56, 16))])
add("application-x-appliance", [rrect(10, 14, 76, 54, 5), line((10, 52), (86, 52)), line((30, 82), (66, 82)), line((48, 68), (48, 82))])
add("application-x-firmware", ALL["hwloc"])
add("inode-symlink", ALL["folder"] + [poly([(34, 66), (52, 48)]), poly([(44, 48), (54, 48), (54, 58)])])
add("model", ALL["package-x-generic"])
add("text-x-preview", page() + [poly([(30, 58), (48, 48), (66, 58), (48, 68)], True), circle(48, 58, 4)])
add("x-office-addressbook", ALL["x-office-address-book"])
add("x-office-document-template", ALL["x-office-document"])
add("x-office-drawing", page() + [poly([(34, 70), (46, 40), (58, 70)], True)])
add("x-office-presentation-template", ALL["x-office-presentation"])
add("x-office-spreadsheet-template", ALL["x-office-spreadsheet"])
add("x-package-repository", ALL["package-x-generic"] + [line((12, 90), (84, 90))])

# ---------- places ----------
FOLDER = [poly([(10, 24), (36, 24), (44, 32), (86, 32), (86, 80), (10, 80)], True)]
add("folder-bookmarks", FOLDER + [poly([(40, 44), (56, 44), (56, 70), (48, 62), (40, 70)], True)])
add("folder-projects", FOLDER + [poly([(34, 48), (30, 56), (34, 64)]), poly([(62, 48), (66, 56), (62, 64)]), line((52, 46), (44, 66))])
add("folder-saved-search", FOLDER + [circle(44, 54, 9), line((50, 61), (62, 72))])

# ---------- legacy (preferences, applications) ----------
add("applets-screenshooter", ALL["accessories-screenshot-tool"])
add("goa-panel", [arc(28, 62, 14, 14, PI / 2, 3 * PI / 2) + arc(46, 48, 16, 16, PI, 2 * PI) + arc(66, 60, 14, 14, 3 * PI / 2, 5 * PI / 2) + [(28, 76)]])
add("preferences-color", [circle(48, 48, 34), circle(34, 40, 5), circle(48, 30, 5), circle(62, 40, 5), circle(60, 60, 5)])
add("preferences-desktop-appearance", [rrect(10, 14, 76, 52, 5), line((36, 82), (60, 82)), line((48, 66), (48, 82)), poly([(24, 50), (36, 28), (46, 40), (58, 30), (70, 50)])])
add("preferences-desktop-apps", G["view-app-grid"])
add("preferences-desktop-display", ALL["video-display"])
add("preferences-desktop-keyboard-shortcuts", ALL["input-keyboard"])
add("preferences-desktop-multitasking", G["focus-windows"])
add("preferences-desktop-remote-desktop", ALL["video-display"] + [poly([(38, 40), (54, 28), (54, 36), (66, 36), (66, 44), (54, 44), (54, 52)])])
add("preferences-system-details", ALL["help-about"])
add("preferences-system-devices", ALL["drive-removable-media"])
add("preferences-system-network-proxy", [circle(48, 48, 32), line((16, 48), (80, 48)), poly([(62, 22), (76, 30), (62, 38)]), poly([(34, 58), (20, 66), (34, 74)])])
add("preferences-system-notifications", BELL)
add("preferences-system-parental-controls", person(36, 28, 10, 20) + [poly([(74, 46), (88, 52), (88, 66), (74, 80), (60, 66), (60, 52)], True)])
add("preferences-system-privacy", G["view-reveal"])
add("preferences-system-search", ALL["system-search"])
add("preferences-system-sharing", ALL["emblem-shared"])
add("preferences-system-time", ALL["task-due"])
add("text-editor", ALL["accessories-text-editor"])
add("user-info", person(48, 28, 11, 24) + [circle(48, 28, 3)])
add("web-browser", ALL["internet-web-browser"])

# ---------- -rtl mirrors ----------
for n in [x for x in SRC if x.endswith("-rtl")]:
    base = n[:-4]
    try:
        G[n] = mirror(look(base))
    except KeyError:
        pass

by_ctx = {}
for n, paths in G.items():
    if n in SRC and paths:
        by_ctx.setdefault(SRC[n], {})[n] = paths
CONTEXTS = by_ctx
