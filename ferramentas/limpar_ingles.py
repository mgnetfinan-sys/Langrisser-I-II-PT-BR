# Apaga a coluna "ingles" das planilhas. Rode antes de fazer commit: o texto original do jogo nao vai para o repositorio.
import glob,os
TXT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','textos')
for fn in sorted(glob.glob(os.path.join(TXT,'*.tsv'))):
    with open(fn,encoding='utf-8',newline='') as f: lines=f.read().split('\n')
    for i in range(1,len(lines)):
        t=lines[i].split('\t')
        if len(t)>=4: t[2]=''; lines[i]='\t'.join(t)
    with open(fn,'w',encoding='utf-8',newline='') as f: f.write('\n'.join(lines))
    print('limpa:',os.path.basename(fn))
