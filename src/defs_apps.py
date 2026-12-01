"""Batch 8: application icons by the name used in .desktop files.

Generic glyphs by the application's function (not copies of brand logos). The names match the Icon= values of
common applications; once the theme is installed the desktop uses them instead of the application's own icon.
"""
import math

import handicons as h
from defs_desktop import CONTEXTS as BASE
from handicons import arc, circle, line, poly, rrect

I = h.ICONS
PI = math.pi
ALL = {n: p for c in BASE.values() for n, p in c.items()}  # names are unique across contexts
AP = DV = MT = PL = ST = AC = CAT = EM = ALL

DATABASE = [circle(48, 22, 30, 10), line((18, 22), (18, 72)), line((78, 22), (78, 72)), arc(48, 72, 30, 10, 0, PI),
            arc(48, 47, 30, 10, 0, PI)]
CHIP = [rrect(26, 26, 44, 44, 4)] + [line((x, 12), (x, 26)) for x in (38, 58)] + [line((x, 70), (x, 84)) for x in (38, 58)] \
    + [line((12, y), (26, y)) for y in (38, 58)] + [line((70, y), (84, y)) for y in (38, 58)]
MINDMAP = [circle(48, 48, 10), circle(16, 22, 6), circle(80, 22, 6), circle(16, 74, 6), circle(80, 74, 6),
           line((39, 41), (22, 26)), line((57, 41), (74, 26)), line((39, 55), (22, 70)), line((57, 55), (74, 70))]
FORMULA = [poly([(70, 16), (26, 16), (50, 48), (26, 80), (70, 80)])]
COMPARE = [rrect(10, 14, 32, 68, 3), rrect(54, 14, 32, 68, 3), line((42, 48), (54, 48))]
PIE = [circle(48, 48, 34), line((48, 48), (48, 14)), line((48, 48), (78, 64))]
WINDOW = [rrect(10, 16, 76, 64, 6), line((10, 32), (86, 32)), line((22, 24), (22, 24)), line((32, 24), (32, 24))]
BOOK = AP["help-contents"]
NOTE_PEN = MT["text-x-generic"] + [line((58, 78), (84, 52))]
SHIELD = ST["security-high"]
LOCK_KEY = ST["dialog-password"]
EQ = [line((24, 16), (24, 80)), line((48, 16), (48, 80)), line((72, 16), (72, 80)),
      circle(24, 30, 7), circle(48, 62, 7), circle(72, 44, 7)]
WAVE = [poly([(10, 48), (22, 48), (30, 22), (42, 74), (54, 30), (62, 56), (70, 48), (86, 48)])]
CAMERA = DV["camera-video"]
GAME = DV["input-gaming"]
DOWNLOAD = EM["emblem-downloads"]
DRIVE = DV["drive-harddisk"]
GLOBE = I["internet"]

BROWSER = ("brave-desktop", "chromium", "falkon")
TERMINAL = ("Alacritty", "foot", "nvim", "cliamp")
DEV = ("vscode", "godot", "android-studio", "designer", "linguist", "assistant", "CMakeSetup", "qdbusviewer",
       "java17-openjdk", "java27-openjdk", "kompare")
GAMES = ("0ad", "an-anime-game-launcher", "kmahjongg", "net.wz2100.warzone2100", "org.armagetronad.armagetronad",
         "pokerth", "xonotic")
AUDIO = ("ardour9", "cockos-reaper", "org.hydrogenmusic.Hydrogen", "mixxx", "easytag", "spotify-client", "voicestudio")
MIXER = ("com.github.wwmm.easyeffects", "hwmixvolume", "org.pulseaudio.pavucontrol", "envy24control", "hdspmixer",
         "hdspconf", "hdajackretask")
VIDEO = ("vlc", "mpv", "kdenlive", "com.obsproject.Studio", "qvidcap", "qv4l2")
IMAGE = ("imv", "digikam", "showfoto", "com.github.PintaProject.Pinta", "krita", "org.flameshot.Flameshot")
CHAT = ("discord", "signal-desktop", "org.telegram.desktop", "fluffychat", "zapfast")
BOOKS = ("calibre-gui", "calibre-viewer", "calibre-ebook-edit", "info.febvre.Komikku")

APPS = {}
for n in BROWSER:
    APPS[n] = GLOBE
for n in TERMINAL:
    APPS[n] = MT["application-x-executable"]
for n in DEV:
    APPS[n] = I["development"]
for n in GAMES:
    APPS[n] = GAME
for n in AUDIO:
    APPS[n] = MT["audio-x-generic"]
for n in MIXER:
    APPS[n] = EQ
for n in VIDEO:
    APPS[n] = CAMERA if n in ("com.obsproject.Studio", "qvidcap", "qv4l2") else MT["video-x-generic"]
for n in IMAGE:
    APPS[n] = MT["image-x-generic"]
for n in CHAT:
    APPS[n] = AP["internet-chat"]
for n in BOOKS:
    APPS[n] = BOOK

APPS.update({
    "4kvideodownloader": DOWNLOAD,
    "aether": WINDOW,
    "flare": AP["internet-chat"],
    "bitwarden": LOCK_KEY,
    "keepassxc": LOCK_KEY,
    "veracrypt": SHIELD,
    "portmaster": SHIELD,
    "blender": MT["package-x-generic"],
    "librecad": AP["applications-engineering"],
    "krita": I["graphics"],
    "com.github.PintaProject.Pinta": I["graphics"],
    "org.flameshot.Flameshot": AP["accessories-screenshot-tool"],
    "blueman": ST["bluetooth-active"],
    "blueman-device": ST["bluetooth-active"],
    "btop": AP["utilities-system-monitor"],
    "dbeaver": DATABASE,
    "disk-usage": PIE,
    "org.gnome.DiskUtility": DRIVE,
    "org.gnome.FileRoller": MT["application-zip"],
    "org.gnome.Evince": MT["application-pdf"],
    "org.gnome.Papers": MT["application-pdf"],
    "docker": MT["package-x-generic"],
    "cups": DV["printer"],
    "fcitx": DV["input-keyboard"],
    "hwloc": CHIP,
    "io.github.phase1geo.minder": MINDMAP,
    "com.github.xournalpp.xournalpp": NOTE_PEN,
    "obsidian": NOTE_PEN,
    "typora": NOTE_PEN,
    "libreoffice-writer": MT["x-office-document"],
    "libreoffice-calc": MT["x-office-spreadsheet"],
    "libreoffice-impress": MT["x-office-presentation"],
    "libreoffice-draw": I["graphics"],
    "libreoffice-math": FORMULA,
    "libreoffice-base": DATABASE,
    "libreoffice-startcenter": MT["x-office-document"],
    "proton-mail": AP["internet-mail"],
    "LimineSnapperSync": I["sync"],
    "rofi": AC["system-search"],
})
APPS = {k: v for k, v in APPS.items() if v and k not in ALL}

CONTEXTS = {"applications": APPS}
