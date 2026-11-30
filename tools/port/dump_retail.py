# Run the retail tracer and save instruction + label info for porting.
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import paths  # noqa: E402
W, R, P = paths.WORK, paths.RETAIL_REPO, paths.WORK
import sys, os, pickle, time
sys.path.insert(0, R+'/tools')
os.chdir(R)
from run_trace import make
rom=open(paths.RETAIL_ROM,'rb').read()
t0=time.time(); t=make(rom); print('trace',time.time()-t0)
insns={o:(i.bank,i.addr,i.op,i.length,i.flow,i.imm,i.target,bytes(i.raw),i.farcall,i.dataref) for o,i in t.insns.items()}
data={o:(v[0],v[1],v[3]) for o,v in t.data.items()} if t.data and isinstance(next(iter(t.data.values())),tuple) else {}
pickle.dump({'insns':insns,'labels':dict(t.labels),'data':data},open(_os.path.join(W,'retail_trace.pkl'),'wb'))
print(len(insns),'insns', len(t.labels),'labels', len(data),'data')
