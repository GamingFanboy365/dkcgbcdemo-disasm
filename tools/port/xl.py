"""Retail -> demo address translation (ROM and RAM)."""
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import paths  # noqa: E402
W, R, P = paths.WORK, paths.RETAIL_REPO, paths.WORK
import pickle, sys, collections
sys.path.insert(0, R+'/tools')
from tracer import decode
B=0x4000
d=open(paths.DEMO_ROM,'rb').read(); r=open(paths.RETAIL_ROM,'rb').read()
M=pickle.load(open(P+'/map.pkl','rb')); TR=pickle.load(open(P+'/retail_trace.pkl','rb'))
bytemap=M['bytemap']; quality=M['quality']; insmatch=M['insmatch']; romvotes=M['romvotes']; ramvotes=M['ramvotes']
identical=set(M['identical'])
def off(b,a): return a if a<0x4000 else b*B+a-0x4000
def unoff(o): return (0,o) if o<B else (o//B, o%B+0x4000)
def consensus(c, minw=2, ratio=0.7):
    if not c: return None
    top,n=c.most_common(1)[0]
    return top if n>=minw and n/sum(c.values())>=ratio else None
def same_insn(ro, do):
    a=TR['insns'].get(ro)
    if a is None: return False
    b_,addr=unoff(do)
    j=decode(d, b_ if b_ else 1, addr)
    return j is not None and j.op==a[2] and j.length==a[3] and (a[2]!=0xCB or j.raw[1]==a[7][1])
def rom_o(ro):
    """retail file offset -> demo file offset or None"""
    if ro<B:
        pass
    elif ro//B in identical: return ro
    v=consensus(romvotes.get(ro,collections.Counter()))
    if ro in TR['insns']:
        if v is not None and same_insn(ro, v): return v
        if ro in insmatch: return insmatch[ro]
        return None
    if v is not None: return v
    if ro in bytemap:
        q=quality[ro]
        # data: accept if inside an equal run, or a short operand change between equal runs
        return bytemap[ro]
    return None
def rom(b,a):
    o=rom_o(off(b,a))
    return None if o is None else unoff(o)
# ---- RAM
def _ram_table(prog):
    rows={}
    for (p,a),c in ramvotes.items():
        if p!=prog: continue
        v=consensus(c,1,0.7)
        if v is not None: rows[a]=(v, sum(c.values()))
    return rows
def _clean(rows):
    # a demo address claimed by several retail ones goes to the best supported
    best={}
    for a,(v,w) in rows.items():
        if v not in best or w>rows[best[v]][1]: best[v]=a
    rows={a:x for a,x in rows.items() if best[x[0]]==a}
    # single votes must agree with the delta of a supported neighbour
    out={}
    ks=sorted(rows)
    for i,a in enumerate(ks):
        v,w=rows[a]
        if w>=2: out[a]=(v,w); continue
        nb=[k for k in ks[max(0,i-3):i+4] if k!=a and rows[k][1]>=2 and abs(k-a)<=0x20]
        if any(rows[k][0]-k==v-a for k in nb): out[a]=(v,w)
    return out
RAMT={p:_clean(_ram_table(p)) for p in ('main','fe','fish')}
def ram(a, prog='main', allow_interp=True):
    t=RAMT[prog]
    if a in t: return t[a][0]
    if not allow_interp: return None
    # nearest observed neighbours with weight >= 2 on both sides agreeing on delta
    lo=[x for x in t if x<a and a-x<=0x40 and t[x][1]>=2]
    hi=[x for x in t if x>a and x-a<=0x40 and t[x][1]>=2]
    if not lo or not hi: 
        # far from anything changed: identity if surrounding deltas within 0x100 are 0
        near=[x for x in t if abs(x-a)<=0x100]
        if near and all(t[x][0]==x for x in near): return a
        return None
    l=max(lo); h=min(hi)
    if t[l][0]-l==t[h][0]-h: return a+t[l][0]-l
    return None

# ---- signature search fallback for code labels
from sm83 import OPS as _OPS
def _tok(rom, o):
    op=rom[o]; ent=_OPS[op]
    if ent is None: return None,1
    ln=ent[1]
    if op==0xC7: return 'c7 W %02x'%rom[o+3],4
    if op==0x10 and rom[o+1]!=0: return None,1
    if ln==3: return '%02x W'%op,3
    if op in (0x18,0x20,0x28,0x30,0x38): return '%02x J'%op,2
    if op in (0xE0,0xF0): return '%02x H'%op,2
    return ' '.join('%02x'%x for x in rom[o:o+ln]),ln
END_OPS={0xC9,0xD9,0xC3,0x18,0xE9}
def sig(rom, o, n=10):
    toks=[]
    for _ in range(n):
        t,ln=_tok(rom,o)
        if t is None: break
        toks.append(t)
        if rom[o] in END_OPS: break
        o+=ln
    return toks
_IDX={}
def _index(bank):
    if bank in _IDX: return _IDX[bank]
    base=0 if bank==0 else bank*B
    idx=collections.defaultdict(list)
    for o in range(base, base+B):
        s=sig(d,o,3)
        if len(s)==3 or (s and s[-1] and int(s[-1][:2],16) in END_OPS):
            idx[tuple(s)].append(o)
    _IDX[bank]=idx
    return idx
def sig_search(ro, banks, expect=None):
    s=sig(r, ro, 12)
    if len(s)<5: return None
    cands=[]
    for b in banks:
        for o in _index(b).get(tuple(s[:3]),()):
            if sig(d,o,len(s))==s: cands.append(o)
    if len(cands)==1: return cands[0]
    if len(cands)>1 and expect is not None and len(s)>=6:
        cands.sort(key=lambda o: abs(o-expect))
        if abs(cands[0]-expect) < abs(cands[1]-expect)/4: return cands[0]
    return None

_SRC=collections.defaultdict(set)
for rb,db in M['pairs']: _SRC[rb].add(db)
import bisect as _bis
_MATCHED=sorted(insmatch)
def expect_of(ro):
    k=_bis.bisect_right(_MATCHED, ro)-1
    if k<0: return None
    p=_MATCHED[k]
    if p//B!=ro//B: return None
    return insmatch[p]+(ro-p)
def rom_o_full(ro):
    t=rom_o(ro)
    if t is not None: return t
    if ro not in TR['insns']: return None
    rb=ro//B if ro>=B else 0
    banks=[0] if rb==0 else sorted(_SRC.get(rb,set())|({rb} if any(d[rb*B:(rb+1)*B]) else set()))
    return sig_search(ro, banks, expect_of(ro))

def ref_votes(addr, banks=None):
    """demo operand values of aligned instructions whose retail operand is addr"""
    c=collections.Counter()
    for o,v in TR['insns'].items():
        if v[5]!=addr or v[3]!=3: continue
        if banks is not None and (o//B if o>=B else 0) not in banks: continue
        t=insmatch.get(o)
        if t is None: continue
        c[d[t+1]|d[t+2]<<8]+=1
    return c

def delta_search(b, a, n, stride=2, banks=None):
    """demo addresses in bank(s) where n words (at stride) have the same successive differences as retail"""
    o=off(b,a)
    ws=[r[o+stride*k]|r[o+stride*k+1]<<8 for k in range(n)]
    ds=[ws[k+1]-ws[k] for k in range(n-1)]
    out=[]
    for db in (banks or [b]):
        base=db*B
        for i in range(0, B-stride*n):
            w0=d[base+i]|d[base+i+1]<<8
            if not (0x4000<=w0<0x8000) and ws[0]>=0x4000: continue
            ok=True; prev=w0
            for k in range(1,n):
                j=base+i+stride*k; w=d[j]|d[j+1]<<8
                if w-prev!=ds[k-1]: ok=False; break
                prev=w
            if ok: out.append((db,0x4000+i, w0-ws[0]))
    return out
