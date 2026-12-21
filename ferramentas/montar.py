# Monta a tradução: parte do backup original, adiciona letras acentuadas às fontes e aplica textos/*.tsv
import UnityPy, os, sys, csv, struct, shutil, numpy as np
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
from csvtools import *; from tmpfont import parse; import accent
GAME=os.path.abspath(os.path.join(HERE,'..','..')); DATA=os.path.join(GAME,'Langrisser I & II_Data'); BK=os.path.join(GAME,'_backup_original')
TXT=os.path.join(HERE,'..','textos')
FONTS={'resources.assets':[148883,148886],'sharedassets0.assets':[139]}
# glifos que podem ser sacrificados quando o atlas está cheio (letras de largura japonesa minúsculas e símbolos raros)
SACRIF=set(range(0xFF41,0xFF5B))|set(range(0xFF10,0xFF1A))|set(range(0xFF21,0xFF3B))|{0xFF5B,0xFF5D,0xFFE0,0xFFE1,0xFFE2,0xFFE3,0xFFE4,0xFFE5}|{ord(c) for c in '＂＃＄％＆＇＊＋＜＝＞＠［＼］＾＿｀｜～｡｢｣､･ｰﾞﾟ'}

def free_spot(occ,h,w):
    H,W=occ.shape; I=np.zeros((H+1,W+1),np.int32); I[1:,1:]=occ.astype(np.int32).cumsum(0).cumsum(1)
    for y in range(0,H-h,1):
        s=I[y+h,w:W+1]-I[y,w:W+1]-I[y+h,0:W+1-w]+I[y,0:W+1-w]
        z=np.where(s==0)[0]
        if len(z): return y,int(z[0])
    return None

def patch_font(objs,pid,datadir,report):
    mb=objs[pid]; raw=bytearray(mb.get_raw_data()); d=parse(bytes(raw))
    tex=objs[d['atlas'][1]].read(); sd=tex.m_StreamData
    resS=os.path.join(datadir,os.path.basename(sd.path))
    bkf=os.path.join(BK,f"atlas_{pid}_{sd.offset}_{sd.size}.bin")
    if not os.path.exists(bkf):
        with open(resS,'rb') as f: f.seek(sd.offset); open(bkf,'wb').write(f.read(sd.size))
    data=open(bkf,'rb').read()
    img=np.frombuffer(data,np.uint8).reshape(tex.m_Height,tex.m_Width).copy()
    disp=np.flipud(img).copy(); pad=d['pad']
    keep=d['glyphs']
    if pid==148886:
        keep=[g for g in d['glyphs'] if g[0] not in SACRIF]
        for g in d['glyphs']:
            if g[0] in SACRIF:
                disp[max(0,int(g[2]-pad)):int(g[2]+g[4]+pad+1),max(0,int(g[1]-pad)):int(g[1]+g[3]+pad+1)]=0
    G={g[0] for g in keep}
    occ=np.zeros_like(disp,bool)
    for g in keep:
        x0=int(g[1]-pad-1); y0=int(g[2]-pad-1); occ[max(0,y0):int(g[2]+g[4]+pad+2),max(0,x0):int(g[1]+g[3]+pad+2)]=True
    new=[]
    order=sorted(accent.ALL,key=lambda c:'áàâãéêíóôõúçÁÉÇÚÍÓÀÂÊÔÃÕüÜ'.index(c))
    for ch in order:
        if ord(ch) in G: continue
        try: c,rec=accent.make(d,img,ch)
        except Exception as e: continue
        h,w=c.shape; spot=free_spot(occ,h+2,w+2)
        if not spot: report.append(f"{pid}: sem espaço para {ch}"); continue
        y,x=spot[0]+1,spot[1]+1
        disp[y:y+h,x:x+w]=c; occ[y-1:y+h+1,x-1:x+w+1]=True
        rec[1]=x+pad; rec[2]=y+pad; new.append(rec)
    if not new: report.append(f"{d['name']}: nada a adicionar"); return False
    with open(resS,'r+b') as f: f.seek(sd.offset); f.write(np.flipud(disp).tobytes())
    allg=keep+new; n=len(allg)
    raw[d['gl']+4:d['end']]=b''.join(struct.pack('<i8f',*r) for r in allg)
    struct.pack_into('<i',raw,d['gl'],n)
    struct.pack_into('<i',raw,d['face_off']+8,n)
    mb.set_raw_data(bytes(raw))
    report.append(f"{d['name']}: +{len(new)} letras ({''.join(chr(r[0]) for r in new)})")
    return True

def load_tsv(name):
    fn=os.path.join(TXT,name+'.tsv'); m={}
    if not os.path.exists(fn): return m
    for r in csv.reader(open(fn,encoding='utf-8'),delimiter='\t',quoting=csv.QUOTE_NONE,escapechar='\\'):
        if len(r)>=4 and r[0].isdigit() and r[3].strip(): m[(int(r[0]),r[1])]=clean_pt(r[3])
    return m

def patch_texts(env,report):
    for o in env.objects:
        if o.type.name!='TextAsset': continue
        d=o.read(); m=load_tsv(d.m_Name)
        if not m: continue
        s=d.m_Script
        if isinstance(s,bytes): s=s.decode('utf-8','surrogateescape')
        nul=s.endswith('\0')
        lines,hi,hdr,cols=table(s.replace('\0',''))
        cidx={hdr[c]:c for c in cols}; k=0
        for (li,col),pt in m.items():
            t=split_line(lines[li]); c=cidx[col]; t[c]=pt; lines[li]=','.join(t); k+=1
        ns='\r\n'.join(lines)+('\0' if nul else '')
        d.m_Script=ns; d.save(); report.append(f"{d.m_Name}: {k} textos")

# listas de diálogo (MonoBehaviour EventMessageList) que o jogo realmente lê; o TextAsset de mesmo nome é só a origem
LISTAS={148967:'eventMessage',148968:'eventMessage2'}

def patch_listas(env,report):
    objs={o.path_id:o for o in env.objects}
    csvs={}
    for o in env.objects:
        if o.type.name!='TextAsset': continue
        d=o.read()
        if d.m_Name in LISTAS.values():
            s=d.m_Script
            if isinstance(s,bytes): s=s.decode('utf-8','surrogateescape')
            csvs[d.m_Name]=s
    for pid,nome in LISTAS.items():
        m=load_tsv(nome)
        if not m: continue
        lines,hi,hdr,_=table(csvs[nome].replace('\0','')); c=hdr.index('message_en')
        rows=[(li,t) for li,t in ((li,split_line(l)) for li,l in enumerate(lines) if li>hi) if len(t)>c and t[1]]
        o=objs[pid]; raw=bytes(o.get_raw_data())
        def texto(p):
            n=struct.unpack_from('<i',raw,p)[0]; e=p+4+n
            return raw[p+4:e].decode('utf-8'),e+(-e%4)
        nm,p=texto(28)
        n=struct.unpack_from('<i',raw,p)[0]; p+=4
        if nm!=nome or n!=len(rows): raise SystemExit(f'{pid}: lista inesperada ({nm}, {n} registros, {len(rows)} linhas no CSV)')
        out=[raw[:p]]; k=0
        for li,t in rows:
            # registro: 11 inteiros, voz, fundo, array [jp,en,ch,kr]
            ini=p; chave=struct.unpack_from('<11i',raw,p)[1:4]
            _,p=texto(p+44); _,p=texto(p)
            if struct.unpack_from('<i',raw,p)[0]!=4 or [str(x) for x in chave]!=t[2:5]: raise SystemExit(f'{nome}: registro da linha {li} não confere')
            _,p=texto(p+4); a=p; en,p=texto(p); b=p
            _,p=texto(p); _,p=texto(p)
            pt=m.get((li,'message_en'))
            if pt is None: out.append(raw[ini:p]); continue
            if en.rstrip('\r\n')!=t[c].replace('⏎','\r\n').replace('，',',').rstrip('\r\n'): raise SystemExit(f'{nome}: inglês da linha {li} não confere')
            v=pt.replace('⏎','\r\n').replace('，',',').rstrip('\r\n')+en[len(en.rstrip('\r\n')):]
            v=v.encode('utf-8'); out+=[raw[ini:a],struct.pack('<i',len(v)),v,b'\0'*(-len(v)%4),raw[b:p]]; k+=1
        if p!=len(raw): raise SystemExit(f'{nome}: sobraram {len(raw)-p} bytes')
        o.set_raw_data(b''.join(out)); report.append(f'{nome} (lista {pid}): {k} de {n} textos')

report=[]
# cria a pasta de backup na primeira execução (nunca sobrescreve um backup existente)
if not os.path.isdir(BK): os.makedirs(BK); report.append(f"backup criado em {BK}")
for fn,pids in FONTS.items():
    if not os.path.exists(os.path.join(BK,fn)): shutil.copy2(os.path.join(DATA,fn),os.path.join(BK,fn))
    env=UnityPy.load(os.path.join(BK,fn)); objs={o.path_id:o for o in env.objects}
    for pid in pids: patch_font(objs,pid,DATA,report)
    if fn=='resources.assets': patch_listas(env,report); patch_texts(env,report)
    out=env.file.save()
    open(os.path.join(DATA,fn),'wb').write(out)
    report.append(f"gravado {fn} ({len(out)} bytes)")
print('\n'.join(report))
