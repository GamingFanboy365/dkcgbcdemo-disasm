# Porting names from the retail disassembly

These scripts carried the retail project's knowledge over to the demo. They are not part of the build. Run them again when the [retail disassembly](https://github.com/GamingFanboy365/dkcgbc-disasm) has named more things.

They need:

- a checkout of the retail disassembly, built once with `make` so that it has `dkc.sym` (`RETAIL_REPO`, default `../dkcgbc-disasm`)
- the retail ROM (`RETAIL_ROM`, default `$RETAIL_REPO/baserom.gbc`)
- the demo ROM (`DEMO_ROM`, default `baserom.gbc` here)
- a scratch directory (`PORT_WORK`, default `port_work/`, which is ignored by git)

The retail checkout is read-only input. Run Python with `-I` so that nothing in it is imported by accident.

```bash
export RETAIL_REPO=../dkcgbc-disasm
```

```bash
python3 -I tools/port/dump_retail.py
```

```bash
python3 -I tools/port/rommap.py
```

```bash
python3 -I tools/port/port_names.py hints.py names.py datanames.py localnames.py
```

| Script | What it does |
|---|---|
| `dump_retail.py` | runs the retail tracer and saves every instruction it found (`retail_trace.pkl`) |
| `rommap.py` | aligns each changed bank with its retail counterpart(s): bytes with `git diff --histogram`, and code as instructions with 16-bit operands ignored (`insalign.py`). Aligned instructions vote on where call targets and RAM operands moved. Writes `map.pkl` |
| `xl.py` | the translation functions the other scripts use: `rom(b, a)` and `ram(a, prog)`, a search by instruction signature for routines the alignment misses, and searches for pointer tables by their operand votes or by the differences between consecutive pointers |
| `port_names.py` | writes `ported_<file>` for each name table, plus `lost_<file>.txt` listing what could not be placed |
| `port_ram.py` | `port_ram.py <retail ramnames.py> <output>` translates the RAM lists |
| `hintx.py` | prints the demo translation of every address in the retail `hints.py`, with how many of the following bytes match, to help port tables by hand |

The checks: a routine name is kept when the routine's first instructions match (at least six, or all of a shorter routine). A data label is kept when at least half of its first eight bytes match. A RAM address that only one instruction mentions must agree with its neighbours. Merge the `ported_` files into `tools/` by hand. Several entries in `tools/hints.py` and `tools/names.py` were corrected by hand after the automatic port (the game states, for example), and a straight copy would undo that.
