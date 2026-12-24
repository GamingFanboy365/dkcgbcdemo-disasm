"""Object behaviour scripts in bank $0A ($6E91-$75EE; $7358-$7AF5 in the
retail game).

Several object handlers in bank $0A step through a small byte-code script
whose pointer they keep in an object variable. Every interpreter shares the
same outline (see RunKritterScript):

  read a command byte; 0 = jump to the word that follows (a jump to $0000
  stops the script for the interpreters that check for it); other commands
  either continue with the next command or store the pointer and return
  until the handler calls the interpreter again; an unknown command stops.

The command sets differ per interpreter. Each entry below gives the
argument bytes ("b" byte, "w" word, "o" word naming an object initialiser
list) and a short description.

Platforms, millstones and Croctopus move with Obj_MoveToTarget: there
OBJ_TARGET_XVEL / OBJ_TARGET_YVEL hold a position in the level and
OBJ_XACCEL / OBJ_YACCEL a constant speed, so the script lists the corners of
a path.

  python3 tools/objscripts.py [baserom.gbc]   prints the decoded scripts
"""
import sys

BANK, START, END = 0x0A, 0x6E91, 0x8000

# interpreter -> (object variable holding the pointer, {command: (args, text)})
INTERPRETERS = {
    0x5791: (0x32, {1: ("b", "wait"), 2: ("b", "walk"), 3: ("w", "jump: y speed (Kritter_JumpStart)"),
                    4: ("", "turn around"), 5: ("", "save position"), 6: ("", "restore position")}),
    0x5AA6: (0x2E, {1: ("b", "wait"), 2: ("", "animation Anim_RunNeckyScript_1"), 3: ("w", "throw a nut: x speed (Necky_Throw)")}),
    0x60F5: (0x2E, {1: ("b", "wait"), 2: ("", "open (Anim_RunClamboScript_3)"), 3: ("", "close (Anim_RunClamboScript_1)"),
                    4: ("ww", "pearl: x speed, y speed")}),
    0x633A: (0x2E, {1: ("b", "wait"), 2: ("", "yield"), 3: ("w", "x to go to"), 4: ("w", "y to go to"),
                    5: ("w", "speed"), 6: ("", "fall (ObjInit_ArrowPlatform_Fall_2)"), 7: ("", "end")}),
    0x6595: (0x2E, {1: ("b", "wait (MiniNecky_Hover)"), 2: ("b", "wait (MiniNecky_Swoop)"), 3: ("", "finish (MiniNecky_Spit)")}),
    0x66ED: (0x2E, {1: ("b", "wait"), 2: ("w", "throw a barrel (ObjInit_MankyKong_Throw)")}),
    0x6861: (0x2E, {2: ("", "yield (Croctopus_Chase)"), 3: ("w", "x to go to"), 4: ("w", "y to go to"),
                    5: ("", "end"), 6: ("", "yield (Croctopus_WaitForPlayer)")}),
    0x6AFE: (0x2E, {1: ("b", "wait"), 2: ("", "yield"), 3: ("w", "x to go to"), 4: ("w", "y to go to"),
                    5: ("", "yield (Millstone_Despawn)"), 6: ("w", "speed"), 7: ("w", "x speed"),
                    8: ("w", "y speed")}),
    0x6C75: (0x31, {1: ("b", "wait"), 2: ("o", "spawn")}),
    0x6D24: (0x31, {2: ("", "burn (ObjInit_OilDrum_Burn_2)"), 3: ("", "burn (ObjInit_OilDrum_Burn_1)"),
                    4: ("b", "wait (ObjInit_OilDrum_Wait_1)"), 5: ("b", "wait (ObjInit_OilDrum_Wait_2)"),
                    6: ("", "set DRUM_OPTIONS bit 7"), 7: ("", "clear DRUM_OPTIONS bit 7"),
                    8: ("", "sound $94"), 9: ("", "sound $9a")}),
}
# the handler an object starts with -> the interpreter it calls
HANDLERS = {0x5852: 0x5791, 0x5B11: 0x5AA6, 0x6191: 0x60F5, 0x63BB: 0x633A, 0x63E7: 0x633A, 0x65F8: 0x6595,
            0x67A0: 0x66ED, 0x6909: 0x6861, 0x6B8E: 0x6AFE, 0x6CEA: 0x6C75, 0x6DD4: 0x6D24}
# scripts no object list points at (format from their neighbours)
UNREFERENCED = [(0x6FCE, 0x5791), (0x6FE5, 0x5791)]
ENDS = ("end",)


def off(bank, addr):
    return bank * 0x4000 + addr - 0x4000


def parse(rom, starts):
    """starts: {addr: interpreter}. Returns {addr: (interpreter, [(addr, cmd, args, text)])}
    with one entry per run between boundaries (starts and jump targets)."""
    b = lambda a: rom[off(BANK, a)]  # noqa: E731
    seen, todo, cmds, interp = set(), sorted(starts.items()), {}, {}
    bounds = set(starts)
    while todo:
        a, it = todo.pop()
        if a in seen:
            continue
        seen.add(a)
        table = INTERPRETERS[it][1]
        p = a
        while True:
            if p in cmds:  # ran into a script parsed already
                bounds.add(p)
                break
            c = b(p)
            interp[p] = it
            if c == 0:
                tgt = b(p + 1) | b(p + 2) << 8
                cmds[p] = (0, [tgt], "jump" if tgt else "stop")
                if tgt:
                    bounds.add(tgt)
                    todo.append((tgt, it))
                break
            if c not in table:
                cmds[p] = (c, [], "stop")
                break
            args, text = table[c]
            vals, q = [], p + 1
            for x in args:
                if x == "b":
                    vals.append(b(q))
                    q += 1
                else:
                    vals.append(b(q) | b(q + 1) << 8)
                    q += 2
            cmds[p] = (c, vals, text)
            p = q
            if text in ENDS:
                break
    # split into runs at the boundaries
    out, cur = {}, None
    for p in sorted(cmds):
        if p in bounds or cur is None or p != nxt:
            cur = p
            out[cur] = (interp[p], [])
        c, vals, text = cmds[p]
        out[cur][1].append((p, c, vals, text))
        nxt = p + 1 + sum(1 if x == "b" else 2 for x in arg_kinds(interp[p], c, vals))
        if c == 0 or text in ("stop",) + ENDS:
            cur = None
    return out


def arg_kinds(it, c, vals):
    if c == 0:
        return ["w"]
    table = INTERPRETERS[it][1]
    return list(table[c][0]) if c in table else []


def script_starts(t, rom):
    """Pointers set by object initialiser lists, resolved to interpreters by
    the handler each list ends up with (following includes)."""
    lists = {o: v for o, v in t.data.items() if v[0] == "objinit"}

    def fields(o, depth=0):
        _, bank, entries, _ = lists[o]
        f = {}
        for e in entries:
            if e[0] == "byte":
                f[e[1]] = e[2]
            elif e[0] == "word":
                f[e[1]], f[e[1] + 1], f[("w", e[1])] = e[2] & 0xFF, e[2] >> 8, e[2]
            elif e[0] == "include":
                io = off(0 if e[1] < 0x4000 else bank, e[1])
                if io in lists and depth < 10:
                    f.update(fields(io, depth + 1))
        return f
    starts = {}
    for o in lists:
        f = fields(o)
        if f.get(1) != BANK:
            continue
        it = HANDLERS.get(f.get(2, 0) | f.get(3, 0) << 8)
        if it is None:
            continue
        v = f.get(("w", INTERPRETERS[it][0]))
        if v is not None and START <= v < END:
            starts[v] = it
    for a, it in UNREFERENCED:
        starts.setdefault(a, it)
    return starts


def main():
    sys.path.insert(0, "tools")
    from run_trace import make
    rom = open(sys.argv[1] if len(sys.argv) > 1 else "baserom.gbc", "rb").read()
    t = make(rom)
    runs = parse(rom, script_starts(t, rom))
    n = 0
    for a, (it, cs) in sorted(runs.items()):
        print("$%04x  Func_0a_%04x" % (a, it))
        for p, c, vals, text in cs:
            print("   %02x %-20s %s" % (c, text, " ".join("$%x" % v for v in vals)))
            n += 1 + sum(1 if x == "b" else 2 for x in arg_kinds(it, c, vals))
    print("bytes:", n)


if __name__ == "__main__":
    main()
