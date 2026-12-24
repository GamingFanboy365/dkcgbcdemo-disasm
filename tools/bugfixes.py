"""Optional fixes for six bugs of the original game (docs: docs/differences.md).

The normal build reproduces the original ROM, bugs included. "make bugfix"
assembles the same sources with BUGFIX defined and writes dkc_demo_bugfix.gbc.
tools/emit.py puts each fix next to the original code:

    IF DEF(BUGFIX)
        (fixed)
    ELSE
        (original)
    ENDC

Every fix takes exactly as many bytes as the code it replaces, so nothing else
in the ROM moves. The original lines are compared with what the generator
writes, so a fix can't end up at the wrong place unnoticed.
"""

# (bank, address): (what it fixes, original lines, fixed lines)
FIXES = {
    (0x09, 0x7363): ("halve the launch speed properly",
                     ["rl e"], ["rr e"]),
    (0x09, 0x738E): ("halve the launch speed properly",
                     ["rl e"], ["rr e"]),
    (0x08, 0x4A37): ("speed up as much to the left as to the right",
                     ["sub $40"], ["sub $20"]),
    (0x08, 0x50C9): ("use the object's own number",
                     ["ld l, a"], ["ld l, [hl]"]),
    (0x08, 0x512C): ("use the object's own number",
                     ["ld l, a"], ["ld l, [hl]"]),
    (0x09, 0x77A8): ("use the object's own number",
                     ["ld l, a"], ["ld l, [hl]"]),
    (0x09, 0x77FB): ("use the object's own number",
                     ["ld l, a"], ["ld l, [hl]"]),
    (0xF2, 0x4D14): ("end like a banner with a border, which checks for a printer error",
                     ["ld a, BANK(FE_EnableInterrupts_Printer)", "ld hl, FE_EnableInterrupts_Printer"], ["jp .last_strip", "nop", "nop"]),
    (0xF0, 0x6A65): ("put the start of the line back on the stack",
                     ["jr .next_char"], ["jr .next_line"]),
    # goes on in the blue banana's code, which turns the ring back
    (0x09, 0x456D): ("turn the ring back, not the letter",
                     ["ld hl, wObjects + OBJ_VAR_31", "call NegateObjectWord", "ld a, $28", "ld [wSFXQueue + 1], a"],
                     ["ld a, $28", "ld [wSFXQueue + 1], a", "jr SpellBonus_BlueBanana_Touch.turn_back",
                      "nop", "nop", "nop", "nop"]),
}

# extra labels the fixes jump to: (bank, address): label
LABELS = {
    (0x09, 0x4580): ".turn_back",
    (0xF2, 0x4DA9): ".last_strip",
    (0xF0, 0x6A20): ".next_line",
}
