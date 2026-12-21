# Preenche textos/<tabela>.tsv com o ingles da SUA copia do jogo (mantem a coluna "portugues").
# Antes de fazer commit, rode limpar_ingles.py.
import UnityPy, os, sys, csv
sys.path.insert(0,os.path.dirname(__file__)); from csvtools import *
BASE=os.path.join(os.path.dirname(__file__),'..','..')
src=os.path.join(BASE,'_backup_original','resources.assets')
if not os.path.exists(src): src=os.path.join(BASE,'Langrisser I & II_Data','resources.assets')  # antes do primeiro montar.py
env=UnityPy.load(src)
out=os.path.join(os.path.dirname(__file__),'..','textos'); os.makedirs(out,exist_ok=True)
for o in env.objects:
    if o.type.name!='TextAsset': continue
    d=o.read(); s=d.m_Script
    if isinstance(s,bytes): s=s.decode('utf-8','surrogateescape')
    s=s.replace('\0','')
    if 'START,' not in s: continue
    lines,hi,hdr,cols=table(s)
    if not cols: continue
    fn=os.path.join(out,d.m_Name+'.tsv')
    old={}
    if os.path.exists(fn):
        for r in csv.reader(open(fn,encoding='utf-8'),delimiter='\t',quoting=csv.QUOTE_NONE,escapechar='\\'):
            if r and r[0].isdigit() and len(r)>=4: old[(r[0],r[1])]=r[3]
    rows=[]
    for li in range(hi+1,len(lines)):
        t=split_line(lines[li])
        for c in cols:
            if c<len(t):
                en=unq(t[c])
                if en and en not in('-','－','　'):
                    rows.append([str(li),hdr[c],en,old.get((str(li),hdr[c]),'')])
    with open(fn,'w',encoding='utf-8',newline='') as f:
        w=csv.writer(f,delimiter='\t',quoting=csv.QUOTE_NONE,escapechar='\\',lineterminator='\n')
        w.writerow(['linha','coluna','ingles','portugues']); w.writerows(rows)
    print(d.m_Name,len(rows))
