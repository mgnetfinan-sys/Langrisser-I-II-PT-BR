# preencher.py arquivo.json : {"Tabela": {"texto em inglês": "texto em português"}}  (preenche onde o inglês bate)
import json,csv,sys,os
TXT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','textos')
data=json.load(open(sys.argv[1],encoding='utf-8'))
for tab,m in data.items():
    fn=os.path.join(TXT,tab+'.tsv')
    rows=list(csv.reader(open(fn,encoding='utf-8'),delimiter='\t',quoting=csv.QUOTE_NONE,escapechar='\\'))
    k=0; used=set()
    for r in rows[1:]:
        if r[2] in m: r[3]=m[r[2]]; k+=1; used.add(r[2])
    with open(fn,'w',encoding='utf-8',newline='') as f:
        csv.writer(f,delimiter='\t',quoting=csv.QUOTE_NONE,escapechar='\\',lineterminator='\n').writerows(rows)
    miss=[e for e in m if e not in used]
    print(tab,k,"preenchidos", "| não encontrados:",miss[:5])
