"""Společné cesty. Generátor žije v src/, výstupy se zapisují mimo něj.

ROOT  kořen repozitáře
OUT   kam se sestavuje (výchozí ROOT/build, přepíše HW_OUT); obsahuje theme/, ui/, web/
SPEC  src/spec (seznamy jmen)
"""
import os

SRC = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(SRC)
OUT = os.environ.get("HW_OUT") or os.path.join(ROOT, "build")
SPEC = os.path.join(SRC, "spec")
