"""Dávka 4: zařízení."""
import math

from defs_desktop import MIC, battery, speaker
import handicons as h
from handicons import arc, circle, line, poly, rrect

CONTEXTS = {"devices": {
    "audio-card": [rrect(10, 22, 76, 52, 5), circle(34, 48, 10), circle(34, 48, 3), line((56, 36), (74, 36)),
                   line((56, 48), (74, 48)), line((56, 60), (74, 60))],
    "audio-headphones": [arc(48, 54, 32, 32, math.pi, 2 * math.pi), rrect(14, 54, 16, 28, 6), rrect(66, 54, 16, 28, 6)],
    "audio-headset": [arc(48, 50, 32, 32, math.pi, 2 * math.pi), rrect(14, 50, 16, 26, 6), rrect(66, 50, 16, 26, 6),
                      arc(58, 76, 20, 12, 0.4, 1.57), line((58, 88), (46, 88))],
    "audio-speakers": [rrect(26, 10, 44, 76, 8), circle(48, 32, 8), circle(48, 64, 14)],
    "battery": battery(3),
    "camera-photo": [rrect(10, 28, 76, 50, 6), poly([(30, 28), (36, 16), (60, 16), (66, 28)]), circle(48, 53, 14)],
    "camera-video": [rrect(10, 26, 52, 44, 6), poly([(62, 42), (86, 28), (86, 68), (62, 54)], True)],
    "camera-web": [circle(48, 38, 26), circle(48, 38, 9), line((48, 64), (48, 78)), line((30, 82), (66, 82))],
    "drive-optical": [circle(48, 48, 34), circle(48, 48, 9)],
    "drive-removable-media": [rrect(30, 36, 36, 48, 4), poly([(38, 36), (38, 12), (58, 12), (58, 36)]),
                              line((44, 20), (44, 26)), line((52, 20), (52, 26))],
    "input-gaming": [rrect(10, 28, 76, 42, 18), line((22, 49), (38, 49)), line((30, 41), (30, 57)),
                     circle(62, 43, 4), circle(72, 55, 4)],
    "input-mouse": [rrect(26, 12, 44, 72, 22), line((48, 12), (48, 40)), line((26, 40), (70, 40))],
    "input-tablet": [rrect(10, 22, 76, 52, 5), line((70, 80), (86, 64)), rrect(22, 34, 38, 28, 3)],
    "media-flash": [poly([(26, 12), (60, 12), (72, 24), (72, 84), (26, 84)], True), line((38, 22), (38, 34)),
                    line((48, 22), (48, 34)), line((58, 22), (58, 34))],
    "media-floppy": [poly([(14, 14), (70, 14), (82, 26), (82, 82), (14, 82)], True),
                     poly([(28, 14), (28, 34), (62, 34), (62, 14)]), poly([(26, 82), (26, 56), (70, 56), (70, 82)])],
    "media-optical": [circle(48, 48, 34), circle(48, 48, 9)],
    "modem": [rrect(10, 46, 76, 30, 6), line((26, 46), (16, 16)), line((70, 46), (80, 16)), circle(28, 62, 2.5),
              circle(42, 62, 2.5), line((58, 62), (74, 62))],
    "multimedia-player": [rrect(26, 10, 44, 76, 8), rrect(34, 20, 28, 20, 3), circle(48, 62, 12), circle(48, 62, 3)],
    "phone": [rrect(28, 10, 40, 76, 8), line((42, 22), (54, 22)), circle(48, 74, 3)],
    "pda": [rrect(28, 10, 40, 76, 8), line((42, 22), (54, 22)), circle(48, 74, 3)],
    "printer": [poly([(26, 38), (26, 14), (70, 14), (70, 38)]), rrect(10, 38, 76, 32, 6),
                poly([(26, 62), (26, 84), (70, 84), (70, 62)]), circle(72, 50, 2.2)],
    "scanner": [poly([(14, 46), (26, 22), (70, 22), (82, 46)]), rrect(10, 46, 76, 28, 5), line((22, 60), (74, 60))],
    "video-display": [rrect(10, 14, 76, 56, 5), line((36, 82), (60, 82)), line((48, 70), (48, 82))],
    "input-dialpad": [circle(30, 26, 4), circle(48, 26, 4), circle(66, 26, 4), circle(30, 44, 4), circle(48, 44, 4),
                      circle(66, 44, 4), circle(30, 62, 4), circle(48, 62, 4), circle(66, 62, 4), circle(48, 80, 4)],
}}
