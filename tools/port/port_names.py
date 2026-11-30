"""Port (bank, addr)-keyed name tables, validating code names by signature."""
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import paths  # noqa: E402
W, R, P = paths.WORK, paths.RETAIL_REPO, paths.WORK
import re, sys, bisect
sys.path.insert(0,'.')
import xl
labs=[]
for line in open(xl.R+'/dkc.sym'):
    if line.startswith(';'): continue
    ba,name=line.split(); b,a=ba.split(':'); labs.append(xl.off(int(b,16),int(a,16)))
labs=sorted(set(labs))
def size_at(o):
    k=bisect.bisect_right(labs,o)
    return (labs[k]-o) if k<len(labs) else 8
def prefix(a, b):
    n=0
    for x,y in zip(a,b):
        if x!=y: break
        n+=1
    return n
def code_ok(o, t):
    sr=xl.sig(xl.r,o,8); sd=xl.sig(xl.d,t,8)
    p=prefix(sr,sd)
    return (p>=6 or p==len(sr)) and p>0, p
def port(b,a):
    """-> ((dbank, daddr), score) or None"""
    o=xl.off(b,a) if a>=0x4000 else a
    if b in xl.identical and a>=0x4000: return (b,a), 100
    if o in xl.TR['insns']:
        t=xl.rom_o(o)
        if t is not None:
            ok,p=code_ok(o,t)
            if ok: return xl.unoff(t), p
        rb=o//xl.B if o>=xl.B else 0
        banks=[0] if rb==0 else sorted(xl._SRC.get(rb,set())|({rb} if any(xl.d[rb*xl.B:(rb+1)*xl.B]) else set()))
        t=xl.sig_search(o, banks, xl.expect_of(o))
        if t is not None:
            ok,p=code_ok(o,t)
            if ok: return xl.unoff(t), p
        return None
    t=xl.rom_o(o)
    if t is None: return None
    n=max(1,min(8,size_at(o)))
    eq=sum(xl.r[o+j]==xl.d[t+j] for j in range(n))/n
    if eq<0.5: return None
    return xl.unoff(t), int(eq*8)
KEY=re.compile(r'^(\s*)\((0x[0-9A-Fa-f]+|\d+),\s*(0x[0-9A-Fa-f]+)\)(\s*:\s*)(.*)$')
def rewrite(src, dst, report, owners):
    lines=open(src).read().split('\n')
    res=[]
    for i,line in enumerate(lines):
        m=KEY.match(line)
        if not m: res.append((line,None)); continue
        ind,b,a,sep,rest=m.groups(); b=int(b,0); a=int(a,16)
        p=port(b,a)
        if p is None:
            report.append(f'{b:02x}:{a:04x} {rest.strip()}'); res.append((None,None)); continue
        (tb,ta),sc=p
        res.append((f'{ind}(0x{tb:02X}, 0x{ta:04X}){sep}{rest}', (tb,ta,sc,src,i,f'{b:02x}:{a:04x} {rest.strip()}')))
    return res
if __name__=='__main__':
    # all files share one owner table so a demo address gets one name
    files=sys.argv[1:]
    outs={}; owners={}
    reports={f:[] for f in files}
    for f in files:
        src=_os.path.join(paths.RETAIL_REPO, 'tools', f)
        outs[f]=rewrite(src, None, reports[f], owners)
        for k,(line,info) in enumerate(outs[f]):
            if info:
                tb,ta,sc,_,_,_=info
                key=(tb,ta)
                if key not in owners or sc>owners[key][0]: owners[key]=(sc,f,k)
    for f in files:
        out=[]; kept=lost=0
        for k,(line,info) in enumerate(outs[f]):
            if info is None:
                if line is not None: out.append(line)
                else: lost+=1
                continue
            tb,ta,sc,_,_,desc=info
            if owners[(tb,ta)][1:]!=(f,k):
                reports[f].append(desc+'  (collision)'); lost+=1; continue
            out.append(line); kept+=1
        open(_os.path.join(W,'ported_'+f),'w').write('\n'.join(out))
        open(_os.path.join(W,'lost_'+f+'.txt'),'w').write('\n'.join(reports[f])+'\n')
        print(f,'kept',kept,'lost',lost)
