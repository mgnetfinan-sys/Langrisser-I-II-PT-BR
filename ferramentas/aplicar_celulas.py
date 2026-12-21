# aplicar_celulas.py TABELA arquivo.txt : linhas "linha|coluna|texto em portugues" (casa pela linha e pela coluna)
import csv,sys,os
HERE=os.path.dirname(os.path.abspath(__file__)); fn=os.path.join(HERE,'..','textos',sys.argv[1]+'.tsv')
m={}
for l in open(sys.argv[2],encoding='utf-8'):
    l=l.rstrip('\n')
    if l.count('|')>=2:
        a,b,c=l.split('|',2); m[(a,b)]=c
rows=list(csv.reader(open(fn,encoding='utf-8'),delimiter='\t',quoting=csv.QUOTE_NONE,escapechar='\\'))
used=set()
for r in rows[1:]:
    if len(r)>=3 and (r[0],r[1]) in m:
        while len(r)<4: r.append('')
        r[3]=m[(r[0],r[1])]; used.add((r[0],r[1]))
with open(fn,'w',encoding='utf-8',newline='') as f:
    csv.writer(f,delimiter='\t',quoting=csv.QUOTE_NONE,escapechar='\\',lineterminator='\n').writerows(rows)
print(len(used),'celulas aplicadas; nao achadas:',len(set(m)-used))
