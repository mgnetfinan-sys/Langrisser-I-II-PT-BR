# aplicar_linhas.py Tabela arquivo.txt : cada linha "numero|texto em português" (aplica pelo número da linha da planilha)
import csv,sys,os
HERE=os.path.dirname(os.path.abspath(__file__)); fn=os.path.join(HERE,'..','textos',sys.argv[1]+'.tsv')
m=dict(l.rstrip('\n').split('|',1) for l in open(sys.argv[2],encoding='utf-8') if '|' in l)
rows=list(csv.reader(open(fn,encoding='utf-8'),delimiter='\t',quoting=csv.QUOTE_NONE,escapechar='\\'))
used=set(); warn=[]
for r in rows[1:]:
    if r[0] in m:
        r[3]=m[r[0]]; used.add(r[0])
        if r[2].count('⏎')!=r[3].count('⏎'): warn.append(r[0])
with open(fn,'w',encoding='utf-8',newline='') as f:
    csv.writer(f,delimiter='\t',quoting=csv.QUOTE_NONE,escapechar='\\',lineterminator='\n').writerows(rows)
print(len(used),'aplicadas | não achadas:',sorted(set(m)-used)[:10],'| quebras diferentes:',warn)
