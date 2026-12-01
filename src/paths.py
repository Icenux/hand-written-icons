"""Shared paths. The generator lives in src/, the output is written outside it.

ROOT  repository root
OUT   build output directory (default ROOT/build, overridden by HW_OUT); contains theme/, ui/, web/
SPEC  src/spec (lists of names)
"""
import os

SRC = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(SRC)
OUT = os.environ.get("HW_OUT") or os.path.join(ROOT, "build")
SPEC = os.path.join(SRC, "spec")
