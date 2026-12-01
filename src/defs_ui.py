"""UI icon set for websites and apps (common names like arrow-left, trash-2, settings, user, menu…).

The names come from the list in spec/ui_names.txt (names only). Brand icons are deliberately not made (17 names, see BRANDS).
Most icons are composed from existing drawings (ALL), the rest are drawn here. Output: build_ui.py → ui/.
"""
import math

# defs_desktop must be imported before any batch module (defs_status, defs_adwaita …): it loads the batches in order,
# and every batch reads the icons of the earlier ones from defs_desktop.CONTEXTS while it is being loaded.
import defs_desktop  # noqa: F401
import handicons as h
from defs_actions_apps import HANDSET
from defs_adwaita import BELL, heart
from defs_desktop import CONTEXTS as BASE
from defs_desktop import SLASH, SUN
from defs_status import person, star
from handicons import arc, circle, line, poly, rrect

I = h.ICONS
PI = math.pi
ALL = {n: p for c in BASE.values() for n, p in c.items()}
BRANDS = {"chrome", "codepen", "codesandbox", "dribbble", "facebook", "figma", "framer", "github", "gitlab",
          "instagram", "linkedin", "pocket", "slack", "trello", "twitch", "twitter", "youtube"}


def xf(paths, s=1.0, dx=0.0, dy=0.0):
    return [[(x * s + dx, y * s + dy) for x, y in p] for p in paths]


def inside(paths, s=0.52):
    return xf(paths, s, 48 * (1 - s), 48 * (1 - s))


def mirror(paths):
    return [[(96 - x, y) for x, y in p] for p in paths]


def flipv(paths):
    return [[(x, 96 - y) for x, y in p] for p in paths]


def circ(paths):
    return [circle(48, 48, 34)] + inside(paths)


def sq(paths):
    return [rrect(14, 14, 68, 68, 8)] + inside(paths)


def dots(cx, cy, gap=9, r=2.2):
    return [circle(cx - gap, cy, r), circle(cx, cy, r), circle(cx + gap, cy, r)]


U = {}


def add(name, paths):
    U[name] = paths


def alias(name, src, extra=()):
    U[name] = ALL[src] + list(extra)


# ---------- arrows, layout ----------
ARR = {n: ALL[s] for n, s in (("up", "go-up"), ("down", "go-down"), ("left", "go-previous"), ("right", "go-next"))}
for d, p in ARR.items():
    add(f"arrow-{d}", p)
    add(f"arrow-{d}-circle", circ(p))
add("arrow-up-right", [line((24, 72), (72, 24)), poly([(40, 24), (72, 24), (72, 56)])])
add("arrow-up-left", mirror(U["arrow-up-right"]))
add("arrow-down-right", [line((24, 24), (72, 72)), poly([(72, 40), (72, 72), (40, 72)])])
add("arrow-down-left", mirror(U["arrow-down-right"]))
CHEV = {"up": ALL["pan-up"], "down": ALL["pan-down"], "left": ALL["pan-start"], "right": ALL["pan-end"]}
for d, p in CHEV.items():
    add(f"chevron-{d}", p)
add("chevrons-up", [poly([(22, 48), (48, 22), (74, 48)]), poly([(22, 76), (48, 50), (74, 76)])])
add("chevrons-down", flipv(U["chevrons-up"]))
add("chevrons-left", [poly([(48, 22), (22, 48), (48, 74)]), poly([(76, 22), (50, 48), (76, 74)])])
add("chevrons-right", mirror(U["chevrons-left"]))
add("corner-down-left", [poly([(72, 20), (72, 60), (24, 60)]), poly([(40, 44), (24, 60), (40, 76)])])
add("corner-down-right", mirror(U["corner-down-left"]))
add("corner-left-down", [poly([(76, 24), (32, 24), (32, 72)]), poly([(16, 56), (32, 72), (48, 56)])])
add("corner-left-up", flipv(U["corner-left-down"]))
add("corner-right-down", mirror(U["corner-left-down"]))
add("corner-right-up", mirror(U["corner-left-up"]))
add("corner-up-left", [poly([(72, 76), (72, 36), (24, 36)]), poly([(40, 20), (24, 36), (40, 52)])])
add("corner-up-right", mirror(U["corner-up-left"]))
add("maximize", ALL["view-fullscreen"])
add("maximize-2", [poly([(56, 14), (82, 14), (82, 40)]), line((82, 14), (52, 44)), poly([(40, 82), (14, 82), (14, 56)]), line((14, 82), (44, 52))])
add("minimize", [poly([(14, 36), (36, 36), (36, 14)]), poly([(60, 14), (60, 36), (82, 36)]), poly([(82, 60), (60, 60), (60, 82)]), poly([(36, 82), (36, 60), (14, 60)])])
add("minimize-2", [poly([(70, 40), (56, 40), (56, 26)]), line((56, 40), (84, 12)), poly([(26, 56), (40, 56), (40, 70)]), line((40, 56), (12, 84))])
add("move", [line((48, 12), (48, 84)), line((12, 48), (84, 48)), poly([(38, 24), (48, 12), (58, 24)]), poly([(38, 72), (48, 84), (58, 72)]),
             poly([(24, 38), (12, 48), (24, 58)]), poly([(72, 38), (84, 48), (72, 58)])])
add("menu", ALL["open-menu"])
add("more-horizontal", ALL["view-more"])
add("more-vertical", [circle(48, 22, 5), circle(48, 48, 5), circle(48, 74, 5)])
add("x", [line((20, 20), (76, 76)), line((76, 20), (20, 76))])
add("x-circle", circ(U["x"]))
add("x-square", sq(U["x"]))
add("x-octagon", ALL["process-stop"])
add("check", [poly([(18, 50), (40, 72), (78, 24)])])
add("check-circle", ALL["emblem-default"])
add("check-square", ALL["checkbox-checked"])
add("plus", ALL["list-add"])
add("plus-circle", ALL["value-increase"])
add("plus-square", sq(U["plus"]))
add("minus", ALL["list-remove"])
add("minus-circle", ALL["value-decrease"])
add("minus-square", sq(U["minus"]))
add("circle", [circle(48, 48, 34)])
add("square", [rrect(14, 14, 68, 68, 8)])
add("triangle", [poly([(48, 12), (86, 80), (10, 80)], True)])
add("hexagon", [poly([(48, 12), (80, 30), (80, 66), (48, 84), (16, 66), (16, 30)], True)])
add("octagon", ALL["process-stop"][:1])
add("slash", ALL["emblem-unreadable"])
add("alert-circle", ALL["emblem-important"])
add("alert-triangle", ALL["dialog-warning"])
add("alert-octagon", ALL["process-stop"][:1] + [line((48, 28), (48, 52)), circle(48, 66, 2.4)])
add("help-circle", ALL["dialog-question"])
add("info", ALL["dialog-information"])
add("divide", [circle(48, 24, 5), circle(48, 72, 5), line((16, 48), (80, 48))])
add("divide-circle", circ(U["divide"]))
add("divide-square", sq(U["divide"]))
add("percent", [line((80, 16), (16, 80)), circle(26, 26, 10), circle(70, 70, 10)])
add("hash", [line((38, 14), (30, 82)), line((66, 14), (58, 82)), line((14, 34), (86, 34)), line((10, 62), (82, 62))])
add("at-sign", [circle(48, 48, 13), line((61, 36), (61, 58)), arc(48, 48, 34, 34, 0.6, 2 * PI - 0.15)])
add("dollar-sign", [line((48, 8), (48, 88)), poly([(68, 30), (60, 22), (40, 22), (30, 30), (30, 40), (40, 48), (56, 50), (66, 58), (66, 68), (56, 76), (36, 76), (28, 68)])])

# ---------- text, files ----------
add("align-left", ALL["format-justify-left"])
add("align-center", ALL["format-justify-center"])
add("align-right", ALL["format-justify-right"])
add("align-justify", ALL["format-justify-fill"])
add("bold", ALL["format-text-bold"])
add("italic", ALL["format-text-italic"])
add("underline", ALL["format-text-underline"])
add("type", ALL["format-text-plaintext"])
add("list", ALL["view-list"])
add("file", ALL["application-x-generic"])
add("file-text", ALL["text-x-generic"])
add("file-plus", ALL["application-x-generic"] + [line((48, 44), (48, 68)), line((36, 56), (60, 56))])
add("file-minus", ALL["application-x-generic"] + [line((36, 56), (60, 56))])
add("folder", ALL["folder"])
add("folder-plus", ALL["folder-new"])
add("folder-minus", ALL["folder"] + [line((36, 58), (60, 58))])
add("copy", ALL["edit-copy"])
add("clipboard", ALL["edit-paste"])
add("scissors", ALL["edit-cut"])
add("save", ALL["document-save"])
add("delete", ALL["edit-clear"])
add("trash", ALL["user-trash"])
add("trash-2", ALL["edit-delete"])
add("edit-2", [poly([(16, 80), (22, 58), (62, 18), (78, 34), (38, 74)], True), line((52, 28), (68, 44))])
add("edit-3", U["edit-2"] + [line((46, 84), (84, 84))])
add("edit", [poly([(40, 22), (14, 22), (14, 82), (74, 82), (74, 56)]), poly([(36, 64), (40, 48), (78, 10), (88, 22), (50, 60)], True)])
add("archive", [rrect(10, 16, 76, 20, 3), poly([(16, 36), (16, 80), (80, 80), (80, 36)]), line((38, 52), (58, 52))])
add("book", [rrect(18, 10, 60, 76, 5), line((18, 68), (78, 68)), line((32, 10), (32, 68))])
add("book-open", [poly([(48, 22), (48, 84)]), poly([(48, 22), (30, 14), (10, 20), (10, 76), (30, 70), (48, 84)]),
                  poly([(48, 22), (66, 14), (86, 20), (86, 76), (66, 70), (48, 84)])])
add("bookmark", ALL["user-bookmarks"])
add("paperclip", ALL["mail-attachment"])
add("link", ALL["insert-link"])
add("link-2", [poly([(36, 28), (24, 28), (12, 40), (12, 56), (24, 68), (36, 68)]), poly([(60, 28), (72, 28), (84, 40), (84, 56), (72, 68), (60, 68)]), line((32, 48), (64, 48))])
add("external-link", [poly([(60, 14), (82, 14), (82, 36)]), line((82, 14), (44, 52)), poly([(70, 52), (70, 82), (14, 82), (14, 26), (44, 26)])])
add("tag", [poly([(14, 14), (48, 14), (86, 52), (52, 86), (14, 48)], True), circle(34, 34, 5)])
add("filter", [poly([(10, 16), (86, 16), (56, 52), (56, 80), (40, 72), (40, 52)], True)])
add("columns", [rrect(12, 16, 72, 64, 5), line((48, 16), (48, 80))])
add("layout", [rrect(12, 12, 72, 72, 5), line((12, 36), (84, 36)), line((36, 36), (36, 84))])
add("sidebar", ALL["sidebar-show"])
add("grid", ALL["view-grid"])
add("table", [rrect(12, 16, 72, 64, 5), line((12, 36), (84, 36)), line((12, 58), (84, 58)), line((38, 36), (38, 80))])
add("layers", [poly([(48, 12), (86, 32), (48, 52), (10, 32)], True), poly([(10, 50), (48, 70), (86, 50)]), poly([(10, 66), (48, 86), (86, 66)])])
add("box", ALL["package-x-generic"])
add("package", ALL["package-x-generic"])
add("inbox", [poly([(10, 52), (24, 16), (72, 16), (86, 52)]), poly([(10, 52), (10, 80), (86, 80), (86, 52), (62, 52), (56, 62), (40, 62), (34, 52), (10, 52)])])
add("code", I["development"])
add("terminal", [poly([(14, 28), (40, 48), (14, 68)]), line((46, 72), (82, 72))])
add("command", [circle(27, 27, 9), circle(69, 27, 9), circle(27, 69, 9), circle(69, 69, 9), poly([(34, 34), (62, 34), (62, 62), (34, 62)], True)])
add("git-branch", [line((28, 12), (28, 68)), circle(28, 76, 8), circle(68, 28, 8), poly([(68, 36), (68, 44), (60, 52), (36, 52), (28, 60)])])
add("git-commit", [circle(48, 48, 14), line((10, 48), (34, 48)), line((62, 48), (86, 48))])
add("git-merge", [circle(28, 24, 8), circle(28, 72, 8), circle(68, 56, 8), line((28, 32), (28, 64)), poly([(36, 24), (52, 24), (64, 36), (68, 48)])])
add("git-pull-request", [circle(26, 24, 8), circle(26, 72, 8), circle(70, 72, 8), line((26, 32), (26, 64)), line((70, 64), (70, 40)),
                         poly([(60, 28), (70, 40), (80, 28)])])
add("cpu", ALL["hwloc"])
add("database", ALL["dbeaver"])
add("server", ALL["network-server"])
add("hard-drive", ALL["drive-harddisk"])
add("tool", [poly([(60, 12), (72, 14), (62, 28), (68, 34), (82, 24), (84, 36), (76, 46), (62, 46), (24, 84), (12, 72), (50, 34), (50, 20)], True)])
add("settings", I["settings"])
add("sliders", ALL["preferences-other"])
add("toggle-left", [rrect(8, 26, 80, 44, 22), circle(30, 48, 10)])
add("toggle-right", [rrect(8, 26, 80, 44, 22), circle(66, 48, 10)])
add("loader", [line((48 + 14 * math.cos(a), 48 + 14 * math.sin(a)), (48 + 32 * math.cos(a), 48 + 32 * math.sin(a)), 0) for a in [i * PI / 4 for i in range(8)]])
add("search", ALL["system-search"])
add("zoom-in", ALL["zoom-in"])
add("zoom-out", ALL["zoom-out"])
add("crop", [poly([(30, 10), (30, 66), (86, 66)]), poly([(10, 30), (66, 30), (66, 86)])])
add("crosshair", [circle(48, 48, 32), line((48, 8), (48, 26)), line((48, 70), (48, 88)), line((8, 48), (26, 48)), line((70, 48), (88, 48))])
add("target", [circle(48, 48, 34), circle(48, 48, 20), circle(48, 48, 6)])
add("aperture", [circle(48, 48, 34)] + [line((48 + 34 * math.cos(a), 48 + 34 * math.sin(a)), (48 + 14 * math.cos(a + 2.1), 48 + 14 * math.sin(a + 2.1)))
                                         for a in [k * PI / 3 for k in range(6)]])
add("mouse-pointer", [poly([(22, 12), (22, 72), (38, 58), (52, 86), (62, 80), (48, 52), (70, 50)], True)])
add("pen-tool", [poly([(12, 84), (24, 44), (60, 10), (86, 36), (52, 72)], True), line((24, 44), (46, 58)), circle(52, 52, 6)])
add("eye", ALL["view-reveal"])
add("eye-off", ALL["view-conceal"])
add("lock", ALL["dialog-password"])
add("unlock", ALL["changes-allow"])
add("key", [circle(30, 64, 16), line((42, 52), (80, 14)), line((66, 28), (76, 38)), line((56, 38), (66, 48))])
add("shield", ALL["security-high"][:1])
add("shield-off", ALL["security-high"][:1] + [SLASH])
add("log-out", ALL["system-log-out"])
add("log-in", [poly([(52, 14), (80, 14), (80, 82), (52, 82)]), line((12, 48), (56, 48)), poly([(44, 34), (58, 48), (44, 62)])])

# ---------- media, sound ----------
add("play", ALL["media-playback-start"])
add("play-circle", circ(ALL["media-playback-start"]))
add("pause", ALL["media-playback-pause"])
add("pause-circle", circ(ALL["media-playback-pause"]))
add("stop-circle", circ([rrect(22, 22, 52, 52, 6)]))
add("fast-forward", ALL["media-seek-forward"])
add("rewind", ALL["media-seek-backward"])
add("skip-forward", ALL["media-skip-forward"])
add("skip-back", ALL["media-skip-backward"])
add("shuffle", ALL["media-playlist-shuffle"])
add("repeat", [poly([(20, 50), (20, 36), (30, 26), (74, 26)]), poly([(62, 12), (76, 26), (62, 40)]), poly([(76, 48), (76, 62), (66, 72), (22, 72)]),
               poly([(34, 58), (20, 72), (34, 86)])])
add("refresh-cw", I["sync"])
add("refresh-ccw", mirror(I["sync"]))
add("rotate-cw", ALL["object-rotate-right"])
add("rotate-ccw", ALL["object-rotate-left"])
add("music", ALL["audio-x-generic"])
add("headphones", ALL["audio-headphones"])
add("speaker", ALL["audio-speakers"])
add("volume", ALL["audio-volume-high"][:1])
add("volume-1", ALL["audio-volume-low"])
add("volume-2", ALL["audio-volume-medium"])
add("volume-x", ALL["audio-volume-muted"])
add("mic", ALL["audio-input-microphone"])
add("mic-off", ALL["microphone-sensitivity-muted"])
add("video", ALL["camera-video"])
add("video-off", ALL["camera-disabled"])
add("camera", ALL["camera-photo"])
add("camera-off", ALL["camera-photo"] + [SLASH])
add("film", [rrect(14, 14, 68, 68, 6), line((30, 14), (30, 82)), line((66, 14), (66, 82)), line((14, 34), (30, 34)), line((14, 62), (30, 62)),
             line((66, 34), (82, 34)), line((66, 62), (82, 62))])
add("image", ALL["image-x-generic"])
add("disc", [circle(48, 48, 34), circle(48, 48, 10)])
add("radio", [circle(48, 48, 10), arc(48, 48, 24, 24, -0.9, 0.9), arc(48, 48, 36, 36, -0.9, 0.9), arc(48, 48, 24, 24, PI - 0.9, PI + 0.9), arc(48, 48, 36, 36, PI - 0.9, PI + 0.9)])
add("cast", [poly([(12, 28), (12, 18), (84, 18), (84, 78), (60, 78)]), arc(12, 78, 18, 18, -PI / 2, 0), arc(12, 78, 36, 36, -PI / 2, 0), circle(14, 76, 2)])
add("airplay", [poly([(24, 66), (12, 66), (12, 18), (84, 18), (84, 66), (72, 66)]), poly([(48, 56), (72, 84), (24, 84)], True)])
add("monitor", ALL["video-display"])
add("tv", ALL["tv"])
add("smartphone", ALL["phone"])
add("tablet", ALL["tablet"])
add("watch", [circle(48, 48, 22), poly([(36, 26), (40, 10), (56, 10), (60, 26)]), poly([(36, 70), (40, 86), (56, 86), (60, 70)]), line((48, 48), (48, 36)), line((48, 48), (58, 54))])
add("printer", ALL["printer"])
add("wifi", ALL["network-wireless"])
add("wifi-off", ALL["network-wireless-offline"])
add("bluetooth", ALL["bluetooth-active"])
add("battery", ALL["battery-full"])
add("battery-charging", ALL["battery-full-charging"])
add("power", ALL["system-shutdown"])
add("zap", [poly([(54, 10), (20, 54), (46, 54), (40, 86), (76, 40), (50, 40)], True)])
add("zap-off", U["zap"] + [SLASH])
add("activity", [poly([(10, 48), (22, 48), (30, 22), (42, 74), (54, 30), (62, 56), (70, 48), (86, 48)])])

# ---------- communication, people ----------
add("mail", [rrect(10, 24, 76, 52, 5), poly([(12, 28), (48, 54), (84, 28)])])
add("send", ALL["mail-send"])
add("message-circle", [circle(48, 46, 32), poly([(24, 70), (14, 84), (34, 76)])])
add("message-square", ALL["internet-chat"])
add("bell", BELL)
add("bell-off", BELL + [SLASH])
HS = [poly([(16, 20), (26, 10), (40, 16), (42, 32), (34, 40), (44, 56), (60, 66), (68, 58), (84, 60), (88, 74), (78, 86), (62, 84), (36, 70), (16, 44), (16, 20)])]
add("phone", HS)
add("phone-call", HS + [arc(60, 36, 14, 14, -1.0, 0.2), arc(60, 36, 26, 26, -1.0, 0.2)])
add("phone-forwarded", HS + [line((58, 26), (86, 26)), poly([(76, 16), (86, 26), (76, 36)])])
add("phone-incoming", HS + [line((88, 12), (64, 36)), poly([(64, 22), (64, 36), (78, 36)])])
add("phone-outgoing", HS + [line((64, 36), (88, 12)), poly([(76, 12), (88, 12), (88, 24)])])
add("phone-missed", HS + [line((66, 14), (86, 34)), line((86, 14), (66, 34))])
add("phone-off", HS + [SLASH])
add("voicemail", [circle(24, 54, 14), circle(72, 54, 14), line((24, 68), (72, 68))])
add("rss", ALL["application-rss+xml"])
add("share", [poly([(14, 48), (14, 84), (82, 84), (82, 48)]), line((48, 64), (48, 14)), poly([(30, 30), (48, 12), (66, 30)])])
add("share-2", ALL["emblem-shared"])
add("user", ALL["preferences-desktop-personal"])
add("user-plus", person(34, 28, 10, 20) + [line((70, 30), (70, 54)), line((58, 42), (82, 42))])
add("user-minus", person(34, 28, 10, 20) + [line((58, 42), (82, 42))])
add("user-check", person(34, 28, 10, 20) + [poly([(58, 44), (68, 54), (84, 34)])])
add("user-x", person(34, 28, 10, 20) + [line((60, 32), (80, 52)), line((80, 32), (60, 52))])
add("users", ALL["network-workgroup"])
add("smile", ALL["face-smile"])
add("frown", ALL["face-sad"])
add("meh", ALL["face-plain"])
add("heart", heart(48, 32, 34))
add("star", star())
add("thumbs-up", [poly([(26, 42), (26, 82), (10, 82), (10, 42)], True),
                  poly([(26, 46), (40, 12), (48, 12), (54, 22), (50, 38), (82, 38), (78, 72), (70, 82), (26, 82)])])
add("thumbs-down", flipv(U["thumbs-up"]))
add("award", ALL["application-certificate"])
add("gift", [rrect(12, 36, 72, 20, 3), poly([(18, 56), (18, 84), (78, 84), (78, 56)]), line((48, 36), (48, 84)),
             poly([(48, 36), (30, 16), (18, 26), (30, 36)]), poly([(48, 36), (66, 16), (78, 26), (66, 36)])])

# ---------- places, nature, other ----------
add("flag", ALL["flag-aa"])
add("home", ALL["user-home"])
add("globe", I["internet"])
add("map", [poly([(10, 24), (34, 12), (62, 24), (86, 12), (86, 72), (62, 84), (34, 72), (10, 84)], True), line((34, 12), (34, 72)), line((62, 24), (62, 84))])
add("map-pin", ALL["find-location"])
add("compass", [circle(48, 48, 34), poly([(60, 36), (54, 54), (36, 60), (42, 42)], True)])
add("navigation", [poly([(14, 40), (84, 12), (56, 84), (46, 54)], True)])
add("navigation-2", [poly([(48, 10), (80, 84), (48, 68), (16, 84)], True)])
add("anchor", [circle(48, 22, 8), line((48, 30), (48, 84)), line((28, 44), (68, 44)), arc(48, 52, 34, 30, 0.2, PI - 0.2)])
add("life-buoy", [circle(48, 48, 34), circle(48, 48, 14), line((24, 24), (38, 38)), line((72, 24), (58, 38)), line((24, 72), (38, 58)), line((72, 72), (58, 58))])
add("clock", ALL["task-due"])
add("calendar", ALL["x-office-calendar"])
add("sun", SUN)
add("moon", I["suspend"][:1])
add("sunrise", ALL["daytime-sunrise"])
add("sunset", ALL["daytime-sunset"])
add("cloud", ALL["weather-overcast"])
add("cloud-off", ALL["weather-overcast"] + [SLASH])
add("cloud-drizzle", ALL["weather-showers-scattered"])
add("cloud-rain", ALL["weather-showers"])
add("cloud-snow", ALL["weather-snow"])
add("cloud-lightning", ALL["weather-storm"])
add("download-cloud", ALL["weather-overcast"][:0] + xf(ALL["weather-overcast"], 0.9, 4, -6) + [line((48, 50), (48, 84)), poly([(36, 72), (48, 84), (60, 72)])])
add("upload-cloud", xf(ALL["weather-overcast"], 0.9, 4, -6) + [line((48, 84), (48, 50)), poly([(36, 62), (48, 50), (60, 62)])])
add("wind", ALL["weather-windy"])
add("droplet", [[(48, 12)] + arc(48, 60, 26, 26, PI + 0.35, -0.35) + [(48, 12)]])
add("thermometer", [rrect(40, 10, 16, 50, 8), circle(48, 70, 14)])
add("umbrella", [arc(48, 48, 36, 34, PI, 2 * PI), line((48, 48), (48, 78)), arc(56, 78, 8, 8, 0, PI)])
add("coffee", [poly([(16, 36), (16, 66), (24, 80), (58, 80), (66, 66), (66, 36), (16, 36)]), arc(66, 52, 12, 12, -PI / 2, PI / 2),
               line((26, 12), (26, 24)), line((40, 12), (40, 24)), line((54, 12), (54, 24))])
add("feather", ALL["emoji-nature"] + [line((14, 86), (40, 60))])
add("briefcase", I["office"])
add("shopping-bag", [poly([(22, 28), (12, 84), (84, 84), (74, 28)], True), line((22, 28), (74, 28)), arc(48, 36, 18, 18, PI, 2 * PI)])
add("shopping-cart", [circle(34, 80, 6), circle(70, 80, 6), poly([(6, 12), (20, 12), (30, 60), (76, 60), (86, 26), (24, 26)])])
add("truck", [poly([(8, 22), (58, 22), (58, 64), (8, 64)], True), poly([(58, 36), (76, 36), (88, 50), (88, 64), (58, 64)], True), circle(26, 70, 8), circle(72, 70, 8)])
add("credit-card", [rrect(10, 24, 76, 48, 6), line((10, 42), (86, 42)), line((20, 58), (34, 58))])
add("bar-chart", [line((28, 84), (28, 52)), line((48, 84), (48, 24)), line((68, 84), (68, 40))])
add("bar-chart-2", [line((24, 84), (24, 40)), line((48, 84), (48, 16)), line((72, 84), (72, 58))])
add("pie-chart", [arc(44, 52, 34, 34, 0, 1.5 * PI), line((44, 52), (78, 52)), line((44, 52), (44, 18)),
                  arc(52, 44, 30, 30, -PI / 2, 0), line((52, 44), (52, 14)), line((52, 44), (82, 44))])
add("trending-up", [poly([(10, 68), (34, 44), (52, 60), (86, 22)]), poly([(60, 22), (86, 22), (86, 48)])])
add("trending-down", [poly([(10, 24), (34, 48), (52, 32), (86, 70)]), poly([(60, 70), (86, 70), (86, 44)])])
add("download", [line((48, 14), (48, 62)), poly([(30, 46), (48, 64), (66, 46)]), poly([(14, 60), (14, 82), (82, 82), (82, 60)])])
add("upload", flipv(U["download"]))

UI = {n: p for n, p in U.items()}
