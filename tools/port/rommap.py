"""Build a retail -> demo ROM address map and a RAM map.

Outputs map.pkl:
  bytemap: retail file offset -> demo file offset (best alignment)
  quality: retail file offset -> run length of the equal run containing it (0 for operand-replaced)
  romvotes: retail target (file off) -> Counter(demo target file off)
  ramvotes: retail RAM addr -> Counter(demo RAM addr)
"""
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import paths  # noqa: E402
W, R, P = paths.WORK, paths.RETAIL_REPO, paths.WORK
import subprocess, re, os, sys, pickle, collections
sys.path.insert(0, R+'/tools')
from tracer import decode, off
d=open(paths.DEMO_ROM,'rb').read(); r=open(paths.RETAIL_ROM,'rb').read()
B=0x4000
HUNK=re.compile(r'^@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@')
HEX=W+'/hex2'; os.makedirs(HEX,exist_ok=True)
def hexfile(tag,rom,bank):
    p=f'{HEX}/{tag}{bank:02x}'
    if not os.path.exists(p):
        open(p,'w').write('\n'.join('%02x'%x for x in rom[bank*B:(bank+1)*B])+'\n')
    return p
def pair_align(rb,db):
    out=subprocess.run(['git','diff','--no-index','--histogram','-U0',hexfile('r',r,rb),hexfile('d',d,db)],capture_output=True,text=True).stdout
    hunks=[]
    for line in out.splitlines():
        mm=HUNK.match(line)
        if mm:
            a,al,b,bl=mm.groups(); a=int(a); b=int(b); al=1 if al is None else int(al); bl=1 if bl is None else int(bl)
            if al==0: a+=1
            if bl==0: b+=1
            hunks.append((a-1,al,b-1,bl))
    # segments: ('eq', ra, da, n) or ('rep', ra, da, n)
    segs=[]; ra=0; da=0
    for (a,al,b,bl) in hunks:
        if a>ra: segs.append(('eq',ra,da,a-ra))
        da+=a-ra; ra=a
        segs.append(('rep' if al==bl else 'chg',ra,da,al,bl))
        ra+=al; da+=bl
    if ra<B: segs.append(('eq',ra,da,B-ra))
    res={}
    for i,s in enumerate(segs):
        if s[0]=='eq':
            n=s[3]
            if n<6: continue
            for k in range(n): res[rb*B+s[1]+k]=(db*B+s[2]+k,n)
        elif s[0]=='rep' and s[3]<=4:
            prev=segs[i-1] if i else None; nxt=segs[i+1] if i+1<len(segs) else None
            if prev and nxt and prev[0]=='eq' and nxt[0]=='eq' and prev[3]>=3 and nxt[3]>=3:
                for k in range(s[3]): res[rb*B+s[1]+k]=(db*B+s[2]+k,0)
    return res
def nonzero(rom,b): return any(rom[b*B:(b+1)*B])
# which retail banks feed each demo bank (16-gram hits)
K=16
idx={}
for i in range(0,len(r)-K,1):
    s=r[i:i+K]
    if len(set(s))<4: continue
    idx.setdefault(s,set()).add(i//B)
pairs=[]
identical=[]
for db in range(256):
    if d[db*B:(db+1)*B]==r[db*B:(db+1)*B]: identical.append(db); continue
    if not nonzero(d,db): continue
    c=collections.Counter()
    for o in range(db*B, db*B+B-K, 4):
        s=d[o:o+K]
        if len(set(s))<4: continue
        for rb in idx.get(s,()): c[rb]+=1
    srcs={db} if nonzero(r,db) else set()
    for rb,n in c.items():
        if n>=40: srcs.add(rb)
    for rb in srcs: pairs.append((rb,db))
print('pairs',[(hex(a),hex(b)) for a,b in pairs if a!=b])
bytemap={}; quality={}
for b in identical:
    for o in range(b*B,(b+1)*B): bytemap[o]=o; quality[o]=1<<20
# same-bank pairs first; other pairs only fill what those leave unmapped
pairs.sort(key=lambda p: p[0]!=p[1])
for rb,db in pairs:
    res=pair_align(rb,db)
    for ro,(do,q) in res.items():
        if rb==db: q=q*2 if q else 0
        # zero-run alignment in banks that were blanked is meaningless
        if q and q<64 and not any(r[ro-min(q,8):ro+8]): continue
        if ro not in bytemap or q>quality[ro]:
            bytemap[ro]=do; quality[ro]=q
# code: instruction-level alignment (ignores 16-bit operands) wins for code bytes
import insalign
tr=pickle.load(open(_os.path.join(W,'retail_trace.pkl'),'rb'))
codebytes=set()
for o,v in tr['insns'].items():
    for j in range(v[3]): codebytes.add(o+j)
codebanks=sorted(set(o//B for o in tr['insns']))
cpairs=set((rb,db) for rb,db in pairs if rb in codebanks)
cbest={}
for rb,db in sorted(cpairs):
    res=insalign.align(rb,db)
    for ro,(do,q) in res.items():
        if ro not in codebytes: continue
        if rb==db: q*=2
        if ro not in cbest or q>cbest[ro][1]: cbest[ro]=(do,q)
for ro,(do,q) in cbest.items():
    if ro in bytemap and quality[ro]>=(1<<20): continue
    bytemap[ro]=do; quality[ro]=max(q,1)
print('mapped bytes',len(bytemap))
# votes from aligned instructions
tr=pickle.load(open(_os.path.join(W,'retail_trace.pkl'),'rb'))
romvotes=collections.defaultdict(collections.Counter); ramvotes=collections.defaultdict(collections.Counter)
insmatch={}
for o,(bank,addr,op,length,flow,imm,target,raw,farcall,dataref) in tr['insns'].items():
    if o not in bytemap: continue
    do=bytemap[o]
    dbank=do//B if do>=B else 0
    daddr=do if do<B else (do%B)+0x4000
    if bank==0 and dbank!=0: continue
    j=decode(d, dbank if dbank else bank if False else (dbank if dbank else 1), daddr) if False else None
    jb = dbank if do>=B else 1
    j=decode(d, jb, daddr)
    if j is None or j.op!=op or j.length!=length: continue
    if op==0xCB and j.raw[1]!=raw[1]: continue
    insmatch[o]=do
    rb_ctx = bank
    if farcall:
        fb,fa=farcall; jb2,ja=j.farcall
        romvotes[off(fb,fa)][off(jb2,ja)]+=3
        continue
    if imm is None: continue
    jimm=j.imm
    if target is not None and flow in ('jp','jpc','call','callc','jr','jrc') :
        rt = off(bank,target) if target>=0x4000 else target
        dt = off(dbank,jimm) if jimm>=0x4000 else jimm
        if target<0x8000: romvotes[rt][dt]+=2
        continue
    prog = 'fish' if 0x50<=bank<0x57 else 'fe' if (bank>=0xF0 or 0x57<=bank<0x70 or (bank==0 and 0x3FC0<=addr<0x3FE2)) else 'main'
    if length==3 and imm>=0x8000:
        ramvotes[(prog,imm)][jimm]+=1
    elif length==3 and imm<0x8000 and op in (0x21,0x11,0x01):
        if (imm<0x4000)==(jimm<0x4000):
            rt = off(bank,imm) if imm>=0x4000 else imm
            dt = off(dbank,jimm) if jimm>=0x4000 else jimm
            romvotes[rt][dt]+=1
    elif length==2 and op in (0xE0,0xF0):
        ramvotes[(prog,0xFF00+imm)][0xFF00+jimm]+=1
print('aligned insns',len(insmatch),'of',len(tr['insns']))
pickle.dump({'bytemap':bytemap,'quality':quality,'romvotes':dict(romvotes),'ramvotes':dict(ramvotes),'insmatch':insmatch,'pairs':pairs,'identical':identical},open(_os.path.join(W,'map.pkl'),'wb'))
