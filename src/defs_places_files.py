"""Batch 3: places (folders with symbols) and file types (MIME)."""
import math

import handicons as h
from defs_desktop import FOLDER, TRASH, page
from handicons import arc, circle, line, poly, rrect

# a bigger folder so a symbol fits inside (free area ~ x 16–80, y 36–78)
BODY = [poly([(10, 24), (36, 24), (44, 32), (86, 32), (86, 80), (10, 80)], True)]


def person(cx=48, cy=32, r=11, w=26):
    """Person: head + arc of the shoulders right below the head."""
    return [circle(cx, cy, r), arc(cx, cy + r + 4 + w, w, w, math.pi, 2 * math.pi)]


def shield():
    return [poly([(48, 12), (80, 24), (80, 50), (48, 84), (16, 50), (16, 24)], True)]


FOLDERS = {
    "folder-documents": [line((34, 48), (62, 48)), line((34, 58), (62, 58)), line((34, 68), (50, 68))],
    "folder-download": [line((48, 44), (48, 68)), poly([(38, 60), (48, 70), (58, 60)])],
    "folder-music": [circle(40, 66, 5), line((45, 66), (45, 46)), poly([(45, 46), (60, 50), (60, 57), (45, 53)])],
    "folder-pictures": [poly([(30, 70), (42, 56), (50, 64), (60, 52), (68, 70)]), circle(38, 47, 3)],
    "folder-videos": [poly([(41, 46), (41, 70), (61, 58)], True)],
    "folder-publicshare": [circle(36, 58, 4), circle(60, 47, 4), circle(60, 69, 4), line((40, 56), (56, 49)),
                           line((40, 60), (56, 67))],
    "folder-templates": [poly([(32, 56), (32, 46), (42, 46)]), poly([(54, 46), (64, 46), (64, 56)]),
                         poly([(64, 62), (64, 72), (54, 72)]), poly([(42, 72), (32, 72), (32, 62)])],
    "folder-remote": [circle(48, 57, 13), line((35, 57), (61, 57)), arc(48, 57, 6, 13, 0, 6.9)],
}

PLACES = {n: BODY + g for n, g in FOLDERS.items()}
PLACES.update({
    "user-desktop": [rrect(10, 14, 76, 58, 5), line((10, 58), (86, 58)), line((36, 84), (60, 84)), line((48, 72), (48, 84))],
    "user-bookmarks": [poly([(28, 12), (68, 12), (68, 84), (48, 66), (28, 84)], True)],
    "network-server": [rrect(14, 14, 68, 28, 5), rrect(14, 54, 68, 28, 5), line((26, 28), (44, 28)),
                       line((26, 68), (44, 68)), circle(68, 28, 2.5), circle(68, 68, 2.5)],
    "network-workgroup": person(30, 28, 9, 17) + person(66, 28, 9, 17),
    "start-here": [poly([(48, 12), (80, 30), (80, 66), (48, 84), (16, 66), (16, 30)], True), circle(48, 48, 10)],
    "user-trash-full": [line((16, 30), (80, 30)), poly([(22, 30), (26, 82), (70, 82), (74, 30)]),
                        poly([(34, 30), (40, 14), (50, 22), (58, 12), (64, 30)])],
    "inode-directory": FOLDER,
})

MIMETYPES = {
    "application-pdf": page() + [rrect(30, 50, 38, 20, 3), line((36, 38), (50, 38))],
    "application-zip": page() + [line((49, 20), (49, 28)), line((49, 36), (49, 44)), rrect(42, 52, 14, 18, 3)],
    "application-x-archive": page() + [line((49, 20), (49, 28)), line((49, 36), (49, 44)), rrect(42, 52, 14, 18, 3)],
    "package-x-generic": [poly([(48, 12), (84, 28), (84, 66), (48, 84), (12, 66), (12, 28)], True),
                          poly([(12, 28), (48, 44), (84, 28)]), line((48, 44), (48, 84))],
    "text-html": page() + [poly([(40, 50), (30, 60), (40, 70)]), poly([(56, 50), (66, 60), (56, 70)])],
    "text-x-script": page() + [poly([(34, 48), (44, 58), (34, 68)]), line((50, 70), (64, 70))],
    "x-office-document": page() + [rrect(30, 36, 24, 10, 2), line((32, 58), (66, 58)), line((32, 70), (56, 70))],
    "x-office-spreadsheet": page() + [poly([(32, 42), (66, 42), (66, 76), (32, 76)], True), line((32, 59), (66, 59)),
                                      line((49, 42), (49, 76))],
    "x-office-presentation": [rrect(12, 14, 72, 48, 4), line((48, 62), (48, 78)), line((32, 82), (64, 82)),
                              line((30, 52), (30, 44)), line((44, 52), (44, 30)), line((58, 52), (58, 38))],
    "x-office-calendar": [rrect(12, 18, 72, 64, 6), line((12, 38), (84, 38)), line((30, 10), (30, 26)),
                          line((66, 10), (66, 26)), circle(32, 54, 2), circle(48, 54, 2), circle(64, 54, 2),
                          circle(32, 68, 2), circle(48, 68, 2)],
    "x-office-address-book": [rrect(16, 12, 60, 72, 5), circle(46, 36, 8), arc(46, 66, 16, 16, math.pi, 2 * math.pi),
                              line((16, 28), (8, 28)), line((16, 48), (8, 48)), line((16, 68), (8, 68))],
    "font-x-generic": page() + [poly([(36, 72), (49, 32), (62, 72)]), line((41, 60), (57, 60))],
    "application-certificate": [circle(48, 38, 22), poly([(36, 56), (30, 86), (48, 76), (66, 86), (60, 56)]),
                                circle(48, 38, 8)],
    "application-rss+xml": [circle(26, 70, 4), arc(26, 70, 22, 22, -math.pi / 2, 0), arc(26, 70, 42, 42, -math.pi / 2, 0)],
}

CONTEXTS = {"places": PLACES, "mimetypes": MIMETYPES}
