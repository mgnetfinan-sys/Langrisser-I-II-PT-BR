# ajustar_quebras.py TABELA : para cada celula traduzida cujo numero de ⏎ difere do ingles, reposiciona os ⏎ em pontos de virgula (，) ou ponto, mantendo o texto
import csv,sys,os,re
HERE=os.path.dirname(os.path.abspath(__file__)); fn=os.path.join(HERE,'..','textos',sys.argv[1]+'.tsv')
rows=list(csv.reader(open(fn,encoding='utf-8'),delimiter='\t',quoting=csv.QUOTE_NONE,escapechar='\\'))
fix=0
for r in rows[1:]:
    if len(r)<4 or not r[3]: continue
    n=r[2].count('⏎'); t=r[3]
    if t.count('⏎')==n: continue
    plain=t.replace('⏎','')
    cands=[m.end() for m in re.finditer(r'[，.!?\)] ?', plain)]
    if n==0 or not cands: continue
    k=min(n,len(cands))
    cuts=sorted(set(cands[int(i*len(cands)/(k+1))] for i in range(1,k+1)))
    out=[];prev=0
    for c in cuts:
        out.append(plain[prev:c]); out.append('⏎'); prev=c
    out.append(plain[prev:])
    r[3]=''.join(out); fix+=1
with open(fn,'w',encoding='utf-8',newline='') as f:
    csv.writer(f,delimiter='\t',quoting=csv.QUOTE_NONE,escapechar='\\',lineterminator='\n').writerows(rows)
print('celulas ajustadas:',fix)
