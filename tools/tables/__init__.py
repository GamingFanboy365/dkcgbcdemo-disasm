"""Data tables of the demo, one module per part of the game.

Each module may define
  CODE         (bank, address) entry points the tracer does not find by itself
  claim(t, rom)  claims the tables with t._claim (tools/tracer.py)
  NAMES        (bank, address) -> label, for data the generator names itself
tools/run_trace.py calls claim() and tools/emit.py uses NAMES. The addresses
are the demo's; comments give the retail game's where a table has a
counterpart there.
"""
from . import game, objects, fishing, cranky, menus

MODULES = (game, objects, fishing, cranky, menus)
