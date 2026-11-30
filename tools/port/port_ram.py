import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import paths  # noqa: E402
W, R, P = paths.WORK, paths.RETAIL_REPO, paths.WORK
import re, sys
sys.path.insert(0,'.')
import xl
SRC=sys.argv[1]; DST=sys.argv[2]
ENTRY=re.compile(r'^(\s*)\((0x[0-9A-Fa-f]{4}),(.*)$')
LIST=re.compile(r'^([A-Z_]+) = \[')
prog_of={'WRAM':'main','UNIONS':'main','WRAM_EXTRA':'main','SRAM':'main','HRAM':'main',
 'FE_COMMON':'fe','FE_COMMON_HRAM':'fe','FE_MENUS':'fe','FE_MENUS_HRAM':'fe','CRANKY':'fe','CRANKY_HRAM':'fe',
 'FISHING':'fish','FISHING_HRAM':'fish','HISCORE':None}
out=[]; cur=None; lost=[]; kept=0; seen={}
skip_cont=False
for line in open(SRC):
    m=LIST.match(line)
    if m: cur=m.group(1); seen=set() if cur not in ('FE_COMMON_HRAM','FE_MENUS_HRAM','CRANKY_HRAM') else seen
    if line.startswith(']'): cur=None
    if skip_cont:
        if re.match(r'^\s+"',line): continue
        skip_cont=False
    e=ENTRY.match(line)
    if e and cur in prog_of and prog_of[cur]:
        ind,a,rest=e.groups(); a=int(a,16)
        t=xl.ram(a, prog_of[cur])
        if t is None:
            lost.append(f'{cur} {a:04x}{rest}')
            # entry may continue on the next line(s)
            if not rest.rstrip().endswith('),'): skip_cont=True
            continue
        out.append(f'{ind}(0x{t:04X},{rest}\n'); kept+=1
        continue
    out.append(line)
open(DST,'w').write(''.join(out))
open(_os.path.join(W,'lost_ram.txt'),'w').write('\n'.join(lost)+'\n')
print('kept',kept,'lost',len(lost))
