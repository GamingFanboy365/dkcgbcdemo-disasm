"""Instruction-level alignment of code banks, ignoring 16-bit operands."""
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import paths  # noqa: E402
W, R, P = paths.WORK, paths.RETAIL_REPO, paths.WORK
import subprocess, re, os, sys, pickle
sys.path.insert(0, R+'/tools')
from sm83 import OPS
d=open(paths.DEMO_ROM,'rb').read(); r=open(paths.RETAIL_ROM,'rb').read()
B=0x4000
TOK=W+'/tok'; os.makedirs(TOK,exist_ok=True)
HUNK=re.compile(r'^@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@')
tr=pickle.load(open(_os.path.join(W,'retail_trace.pkl'),'rb'))
def tokens(rom, bank, known=None):
    """linear sweep; known: dict offset->length of trusted instruction starts"""
    base = 0 if bank==0 else bank*B
    o=base; end=base+B; out=[]
    while o<end:
        if known is not None and o in known:
            ln=known[o]
        else:
            ent=OPS[rom[o]]
            ln = ent[1] if ent else 1
            if rom[o]==0xC7: ln=4
        if o+ln>end: ln=end-o
        op=rom[o]
        if ln==3: t='%02x W'%op
        elif ln==4 and op==0xC7: t='c7 W %02x'%rom[o+3]
        elif op in (0x18,0x20,0x28,0x30,0x38): t='%02x J'%op
        else: t=' '.join('%02x'%x for x in rom[o:o+ln])
        out.append((o,ln,t)); o+=ln
    return out
known={o:v[3] for o,v in tr['insns'].items()}
def align(rb, db):
    rt=tokens(r, rb, known); dt=tokens(d, db)
    fr=f'{TOK}/r{rb:02x}'; fd=f'{TOK}/d{db:02x}'
    open(fr,'w').write('\n'.join(t for _,_,t in rt)+'\n'); open(fd,'w').write('\n'.join(t for _,_,t in dt)+'\n')
    out=subprocess.run(['git','diff','--no-index','--histogram','-U0',fr,fd],capture_output=True,text=True).stdout
    hunks=[]
    for line in out.splitlines():
        mm=HUNK.match(line)
        if mm:
            a,al,b,bl=mm.groups(); a=int(a); b=int(b); al=1 if al is None else int(al); bl=1 if bl is None else int(bl)
            if al==0: a+=1
            if bl==0: b+=1
            hunks.append((a-1,al,b-1,bl))
    segs=[]; ra=0; da=0
    for (a,al,b,bl) in hunks:
        if a>ra: segs.append((ra,da,a-ra))
        da+=a-ra; ra=a; ra+=al; da+=bl
    if ra<len(rt): segs.append((ra,da,len(rt)-ra))
    res={}
    for (ra,da,n) in segs:
        if n<4: continue
        for k in range(n):
            ro,ln,_=rt[ra+k]; do,_,_=dt[da+k]
            for j in range(ln): res[ro+j]=(do+j,n)
    return res
if __name__=='__main__':
    for rb,db in [(0x0f,0x05),(0x0f,0x0f),(0xfe,0xfe),(0xf5,0xfe),(0xf5,0xf4),(0x50,0x50),(0x55,0x51),(0x05,0x05),(0x09,0x09),(0x04,0x04),(0xf2,0xf2)]:
        res=align(rb,db)
        ins=sum(1 for o in tr['insns'] if o//B==rb and o in res)
        print(hex(rb),hex(db),'bytes',len(res),'retail insns mapped',ins,'of',sum(1 for o in tr['insns'] if o//B==rb))
