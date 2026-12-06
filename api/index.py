"""Vercel entrypoint: reuse the existing, access-controlled Python server."""
import os
import sys

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

from app import FocusPulseHandler


class handler(FocusPulseHandler):
    """A concrete class lets Vercel detect the Python HTTP entrypoint."""
    pass
