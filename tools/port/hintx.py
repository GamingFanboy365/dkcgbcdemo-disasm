import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import paths  # noqa: E402
W, R, P = paths.WORK, paths.RETAIL_REPO, paths.WORK
import sys; sys.path.insert(0,'.')
import xl
sys.path.insert(0,_os.path.join(R,'tools')); import hints as H
def T(b,a,n=8):
    o=xl.off(b,a) if a>=0x4000 else a
    t=xl.rom_o_full(o)
    if t is None: return 'NONE'
    eq=sum(xl.r[o+j]==xl.d[t+j] for j in range(n))
    tb,ta=xl.unoff(t)
    return f'${tb:02x}:{ta:04x} ({eq}/{n})'
def show(label, items):
    print('==',label)
    for it in items: print('  ',it)
show('CODE',[(hex(b),hex(a),T(b,a)) for b,a in H.CODE])
show('JP_TABLES',[(hex(b),hex(s),c,st,T(b,s)) for b,s,c,st in H.JP_TABLES])
show('PTR_TABLES',[(hex(b),hex(s),c,T(b,s)) for b,s,c in H.PTR_TABLES])
show('FARCALL_HL_A',[T(0,a) for a in H.FARCALL_HL_A])
show('OBJ_INIT_FUNCS',[T(0,a) for a in H.OBJ_INIT_FUNCS])
show('OBJ_LIST_RUNS',[(hex(b),T(b,s),T(b,e-1,1)) for b,s,e in H.OBJ_LIST_RUNS])
show('OBJ_LIST_TABLES',[(hex(b),hex(s),c,T(b,s,2*c)) for b,s,c in H.OBJ_LIST_TABLES])
show('OBJ_LISTS',[(hex(b),hex(a),T(b,a)) for b,a in H.OBJ_LISTS])
show('FE_HOME_CODE',[(T(0,s),T(0,e-1,1)) for s,e in H.FE_HOME_CODE])
show('ANIM_RUNS',[(hex(b),T(b,s),T(b,e-1,1)) for b,s,e in H.ANIM_RUNS])
show('FRAME_TABLES',[(hex(b),hex(s),c,T(b,s,2*c)) for b,s,c in H.FRAME_TABLES])
P=H.PALETTES; show('PALETTES',[T(0x80,P['obj_palettes'][0],512),T(0x80,P['preload_lists'][0],0x57),T(0x80,P['preload_lists'][1]),T(0x80,P['bg_palette_sets'][0],55*64)])
show('PRELOAD_FUNCS',[T(0,a) for a in H.PRELOAD_FUNCS])
L=H.LEVELS; show('LEVELS',[T(4,L['table'][1],84),T(4,L['entrances'][0]),T(4,L['entrances'][1]),T(4,L['descriptors'][1]-1,1)])
show('FRAME_STRUCTS',[(hex(x[0]),hex(x[1]),T(x[0],x[1],32)) for x in H.FRAME_STRUCTS])
show('FLOW_ENTRIES',[(hex(a),T(0x0d,a)) for a in H.FLOW_ENTRIES])
show('FAR_CONSTANTS',[(hex(b),hex(a),T(b,a,3)) for b,a,tb in H.FAR_CONSTANTS])
show('FLOW_FUNCS',[T(0,a) for a in H.FLOW_FUNCS])
show('WORLD_MAPS',[T(5,H.WORLD_MAPS[1],16)])
show('FARJUMP_STACK',[T(0,a) for a in H.FARJUMP_STACK])
F=H.FISHING; show('FISHING',[T(0x51,x[0],16) for x in F['tiles']]+[T(0x51,a,16) for a in F['screens']]+[T(0x51,F['box'],16),T(0x51,F['bg_palettes'],64),T(0x51,F['obj_palettes'],64)])
Ti=H.TITLES; show('TITLES',[T(7,Ti[k],8) for k in ('maps','palettes','tilesets','lists')])
Pi=H.PICTURES; show('PICTURES',[T(0xf0,Pi['table'],64),T(0xf0,Pi['heights'],16),T(0xf0,Pi['widths'],16)])
So=H.SOUND; show('SOUND',[(k,T(0,v if isinstance(v,int) else v[0],16) if k not in('songs','sfx_table') else v) for k,v in So.items()]+[T(2,So['sfx_table'][1],16)])
Sa=H.SAMPLES; show('SAMPLES',[T(0x52,Sa['table'],22)])
show('EXTRA_SCREENS',[(hex(b),hex(a),T(b,a,16),n) for (b,a),n in H.EXTRA_SCREENS])
show('EXTRA_TILES',[(hex(b),hex(a),T(b,a,16),n[:30]) for b,a,c,n in H.EXTRA_TILES])
show('FE_TEXT_RUNS',[(hex(a),n,T(0xff,a,16)) for a,n in H.FE_TEXT_RUNS])
show('THUMBNAILS',[T(0xf1,H.THUMBNAILS['table'][1],16)])
show('RAM_CODE',[(hex(b),hex(a),n,hex(ra),T(b,a,n)) for b,a,n,ra,*_ in H.RAM_CODE])
show('FE_RAM_NAMES',[(hex(a),n,xl.ram(a,'fe') and hex(xl.ram(a,'fe'))) for a,n in H.FE_RAM_NAMES.items()])
show('FISHING_RAM_NAMES',[(hex(a),n,xl.ram(a,'fish') and hex(xl.ram(a,'fish'))) for a,n in H.FISHING_RAM_NAMES.items()])
