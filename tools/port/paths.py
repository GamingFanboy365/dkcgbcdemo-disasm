"""Locations used by the porting scripts (see tools/port/README.md).

RETAIL_REPO  a checkout of the retail disassembly (github.com/GamingFanboy365/dkcgbc-disasm),
             built once so that it has dkc.sym
RETAIL_ROM   the retail ROM (SHA-1 32522dfce902d564e69348541348afc054307f65)
DEMO_ROM     the demo ROM (defaults to baserom.gbc in this repository)
PORT_WORK    a scratch directory for intermediate files
"""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
RETAIL_REPO = os.environ.get("RETAIL_REPO", os.path.join(ROOT, "..", "dkcgbc-disasm"))
RETAIL_ROM = os.environ.get("RETAIL_ROM", os.path.join(RETAIL_REPO, "baserom.gbc"))
DEMO_ROM = os.environ.get("DEMO_ROM", os.path.join(ROOT, "baserom.gbc"))
WORK = os.environ.get("PORT_WORK", os.path.join(ROOT, "port_work"))
os.makedirs(WORK, exist_ok=True)
