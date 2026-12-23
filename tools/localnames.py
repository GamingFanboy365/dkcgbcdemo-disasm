"""Names for local labels from the shape of the code around them.

Every jump target inside a routine used to be called .jump_XXXX. This pass
gives each one a name that says what kind of place it is:

  .return      the label is an unconditional ret/reti
  .done        straight-line code from the label reaches a ret within a few
               instructions (no calls or branches on the way)
  .jp_Name     the label is an unconditional jump to the global label Name
  .jp_name     the same for a local label named by hand in another routine
  .loop        some instruction later in the same routine jumps back to it
  .skip        a conditional jump a few instructions back skips to it
  .else        the code just before it never falls through (ends in an
               unconditional jump or ret), so only jumps reach it
  .continue    any other place jumps reach from earlier in the routine
  .entry       nothing jumps to it: reached through a table or a pushed
               return address
  .back        reached only by jumps from after it in other routines

A name used once in a routine is written as it is; when a routine has
several labels of a kind, each gets its address (.loop_44f5, .loop_4502),
which also keeps them easy to find in a debugger. Labels named by hand come
first: HAND_NAMES below for those other routines jump to, and
tools/locallabels.py for the engine and the player code.
"""

DONE_MAX = 6     # instructions from the label to the ret for .done
SKIP_MAX = 6     # instructions a .skip jumps over

BRANCHES = ("jr", "jrc", "jp", "jpc", "call", "callc")

# (bank, address) -> local name (without the dot): the labels other
# routines jump into, which are entry points of a kind, named by hand.
HAND_NAMES = {
    (0x00, 0x0D03): "draw_at_camera",
    (0x00, 0x1865): "pop_and_spawn",
    (0x00, 0x19EB): "delete",
    (0x00, 0x1E21): "from_node",
    (0x00, 0x1E7F): "check_node",
    (0x00, 0x1EC7): "newly_cleared",
    (0x00, 0x2627): "enter",
    (0x00, 0x30CD): "store_regs",
    (0x00, 0x3291): "play_note",
    (0x00, 0x3293): "save_stream_pos",
    (0x00, 0x3298): "set_period",
    (0x00, 0x3369): "update_effects",
    (0x00, 0x337E): "write_regs",
    (0x00, 0x3383): "copy_regs",
    (0x00, 0x33DC): "set_pan",
    (0x00, 0x340E): "stop_channel",
    (0x00, 0x3434): "set_duty_envelope",
    (0x00, 0x3498): "call",
    (0x00, 0x3507): "ret",
    (0x00, 0x3536): "set_length",
    (0x00, 0x3582): "set_loop",
    (0x00, 0x3590): "loop_end",
    (0x00, 0x35B1): "set_echo",
    (0x00, 0x35F7): "set_volume",
    (0x00, 0x3995): "run_object",
    (0x00, 0x39D7): "apply_y",
    (0x00, 0x39FD): "undo",
    (0x00, 0x3FDC): "far_jump",
    (0x08, 0x447A): "run",
    (0x08, 0x46D1): "stop",
    (0x09, 0x4512): "next_object",
    (0x09, 0x5591): "bounced",
    (0x09, 0x5BF7): "common_update",
    (0x09, 0x603C): "set_speed",
    (0x09, 0x60C0): "drop",
    (0x09, 0x707B): "bounce",
    (0x09, 0x708E): "no_contact",
    (0x09, 0x7590): "swing_back",
    (0x0A, 0x4B84): "set_anim",
    (0x0A, 0x4D1E): "next_run",
    (0x0A, 0x4EC8): "hop",
    (0x0A, 0x5068): "start_kredits",
    (0x0A, 0x5073): "animate",
    (0x0A, 0x5A4F): "animate",
    (0x0A, 0x6A84): "spawn",
    (0x50, 0x4224): "far_jump",
    (0x50, 0x4DBB): "scale",
    (0x50, 0x4DE4): "read",
    (0xF0, 0x455B): "wait_lcd",
    (0xF0, 0x45E9): "soft_reset",
    (0xF0, 0x4829): "copy_unique_map",
    (0xF0, 0x4956): "load",
    (0xF0, 0x69B9): "next_char",
    (0xF1, 0x4133): "show",
    (0xF1, 0x47BE): "count_files",
    (0xF1, 0x47EB): "check_files",
    (0xF1, 0x47FD): "hide",
    (0xF1, 0x4A86): "run_action",
    (0xF1, 0x4D7A): "choose_file",
    (0xF1, 0x52F4): "highlight",
    (0xF1, 0x5B8D): "check_bits",
    (0xF1, 0x6EA5): "open_options",
    (0xF1, 0x6FED): "highlight",
    (0xF1, 0x7014): "next_page",
    (0xF1, 0x7038): "previous_page",
    (0xF1, 0x7117): "select",
    (0xF1, 0x7580): "set_bit0",
    (0xF1, 0x7584): "set_bit1",
    (0xF1, 0x7588): "set_bit2",
    (0xF1, 0x758C): "set_bit3",
    (0xF1, 0x7590): "set_bit4",
    (0xF1, 0x7594): "set_bit5",
    (0xF1, 0x7598): "set_bit6",
    (0xF1, 0x75BA): "test_bit0",
    (0xF1, 0x75BD): "test_bit1",
    (0xF1, 0x75C0): "test_bit2",
    (0xF1, 0x75C3): "test_bit3",
    (0xF1, 0x75C6): "test_bit4",
    (0xF1, 0x75C9): "test_bit5",
    (0xF1, 0x75CC): "test_bit6",
    (0xF1, 0x75D8): "retry",
    (0xF1, 0x763C): "retry",
    (0xF1, 0x7888): "copy",
    (0xF1, 0x78B4): "copy",
    (0xF1, 0x791B): "copy",
    (0xF1, 0x7C96): "show",
    (0xF2, 0x4507): "highlight",
    (0xF2, 0x4684): "check_text",
    (0xF2, 0x492D): "darkness",
    (0xF2, 0x4DD0): "print_strip",
    (0xF2, 0x4E5E): "print_end",
    (0xF2, 0x4E85): "finish",
    (0xF2, 0x655A): "timeout",
    (0xF2, 0x6569): "error_bit2",
    (0xF2, 0x6B76): "start",
    (0xF2, 0x6C68): "start",
    (0xF2, 0x6CC2): "show_menu",
    (0xF2, 0x6FE3): "leave",
    (0xF2, 0x7143): "return_to_menu",
    (0xF2, 0x717A): "signal_partner",
    (0xFE, 0x4124): "win",
    (0xFE, 0x4142): "lose",
    (0xFE, 0x4160): "quit",
    (0xFE, 0x4A50): "test_bit0",
    (0xFE, 0x4A54): "test_bit1",
    (0xFE, 0x4A58): "test_bit2",
    (0xFE, 0x4A5C): "test_bit3",
    (0xFE, 0x4A60): "test_bit4",
    (0xFE, 0x4A64): "test_bit5",
    (0xFE, 0x4A68): "test_bit6",
    (0xFE, 0x4A8B): "res_bit0",
    (0xFE, 0x4A8F): "res_bit1",
    (0xFE, 0x4A93): "res_bit2",
    (0xFE, 0x4A97): "res_bit3",
    (0xFE, 0x4A9B): "res_bit4",
    (0xFE, 0x4A9F): "res_bit5",
    (0xFE, 0x4AA3): "res_bit6",
    (0xFE, 0x4AC6): "set_bit0",
    (0xFE, 0x4ACA): "set_bit1",
    (0xFE, 0x4ACE): "set_bit2",
    (0xFE, 0x4AD2): "set_bit3",
    (0xFE, 0x4AD6): "set_bit4",
    (0xFE, 0x4ADA): "set_bit5",
    (0xFE, 0x4ADE): "set_bit6",
    (0xFE, 0x4B21): "draw",
    (0xFE, 0x4BB5): "swap",
    (0xFE, 0x4D70): "draw_now",
    (0xFE, 0x51BF): "run_actor",
    (0xFE, 0x58BB): "dir0",
    (0xFE, 0x58C5): "dir1",
    (0xFE, 0x58D8): "dir2",
    (0xFE, 0x58E2): "dir3",
    (0xFE, 0x58F5): "dir4",
    (0xFE, 0x58FF): "dir5",
    (0xFE, 0x5912): "dir6",
    (0xFE, 0x5BD2): "spawn",
    (0xFE, 0x5F91): "pick",
    (0xFE, 0x5FB5): "spawn",
    (0xFE, 0x6160): "spawn_kremling",
    (0xFE, 0x6195): "find_slot",
}


def _target_off(i, o, bank_size, off):
    t = i.target
    if t is None or t >= 0x8000:
        return None
    if t < 0x4000:
        return t
    b = o // bank_size
    if b == 0:
        b = i.ctx or 0
        if not b:
            return None
    return off(b, t)


def name_locals(locals_, names, insns, bank_size, off):
    """locals_: {offset: (scope offset, ".jump_xxxx")}; rewritten in place."""
    import bisect
    refs = {}
    for o, i in insns.items():
        if i.flow in BRANCHES:
            t = _target_off(i, o, bank_size, off)
            if t is not None:
                refs.setdefault(t, []).append(o)
    scopes = {}
    for o, (scope, _) in locals_.items():
        scopes.setdefault(scope, []).append(o)
    starts = {}
    for o in names:
        starts.setdefault(o // bank_size, []).append(o)
    for v in starts.values():
        v.sort()

    def scope_of(o):
        lst = starts.get(o // bank_size, [])
        k = bisect.bisect_right(lst, o) - 1
        best = lst[k] if k >= 0 else None
        # a local label's scope is the global before it
        return best

    def steps(o, n):
        """Up to n instructions from o in straight-line order."""
        out = []
        while len(out) < n and o in insns:
            i = insns[o]
            out.append((o, i))
            if i.flow in ("jp", "jr", "ret", "jphl", "stop") or i.flow is None and i.op in (0xD9,):
                break
            o += i.length
        return out

    def where(o):
        return o // bank_size, (o % bank_size) + (0x4000 if o >= bank_size else 0)

    import locallabels
    described = locallabels.names({where(o): names.get(scope) for o, (scope, _) in locals_.items()})

    prev_of = {o + i.length: o for o, i in insns.items()}

    def kind(o, scope):
        bank = o // bank_size
        addr = (o % bank_size) + (0x4000 if bank else 0)
        if (bank, addr) in HAND_NAMES:
            return HAND_NAMES[(bank, addr)], True
        i = insns.get(o)
        if i is not None and i.op in (0xC9, 0xD9):
            return "return", False
        if i is not None and i.flow in ("jp", "jr"):
            t = _target_off(i, o, bank_size, off)
            if t is not None and t in names and not names[t].startswith("."):
                return "jp_" + names[t], False
            if t is not None and t in locals_:
                key = (t // bank_size, (t % bank_size) + (0x4000 if t >= bank_size else 0))
                if key in HAND_NAMES and locals_[t][0] != scope:
                    return "jp_" + HAND_NAMES[key].replace("jp_", ""), False
        run = steps(o, DONE_MAX + 1)
        if run and run[-1][1].op in (0xC9, 0xD9) and all(
                x.flow not in BRANCHES + ("retc", "rst", "jphl") for _, x in run[:-1]):
            return "done", False
        srcs = refs.get(o, [])
        own = [s for s in srcs if scope_of(s) == scope]
        if any(s > o for s in own):
            return "loop", False
        p = prev_of.get(o)
        falls_in = p is not None and insns[p].flow not in ("jp", "jr", "ret", "jphl") and \
            insns[p].op not in (0xD9,)
        if own and falls_in:
            near = [s for s in own if s < o and insns[s].flow in ("jrc", "jpc")]
            for s in near:
                n, q = 0, s + insns[s].length
                while q < o and q in insns and n <= SKIP_MAX:
                    q += insns[q].length
                    n += 1
                if q == o and n <= SKIP_MAX:
                    return "skip", False
            return "continue", False
        if own:
            return "else", False
        if srcs:
            return "back" if all(s > o for s in srcs) else "continue", False
        return "entry", False

    for scope, offs in scopes.items():
        offs.sort()
        kinds = {}
        for o in offs:
            if not locals_[o][1].startswith(".jump_"):
                continue
            kinds[o] = kind(o, scope)
        count = {}
        for k, hand in kinds.values():
            count[k] = count.get(k, 0) + 1
        for o, (k, hand) in kinds.items():
            addr = (o % bank_size) + (0x4000 if o // bank_size else 0)
            nm = k if hand or count[k] == 1 else "%s_%04x" % (k, addr)
            locals_[o] = (scope, "." + described.get(where(o), nm))
        here = [locals_[o][1] for o in offs]
        assert len(here) == len(set(here)), "two local labels of one name in " + names[scope]
    import os
    dump = os.environ.get("LOCALS_DUMP")
    if dump:
        with open(dump, "w") as f:
            for o, (scope, nm) in sorted(locals_.items()):
                b = o // bank_size
                f.write("%02x %04x %s%s\n" % (b, (o % bank_size) + (0x4000 if b else 0), names.get(scope, "?"), nm))
