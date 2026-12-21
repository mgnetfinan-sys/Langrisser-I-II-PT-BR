# Volta o jogo ao original (desfaz a tradução)
import os,shutil,glob,re
HERE=os.path.dirname(os.path.abspath(__file__)); GAME=os.path.abspath(os.path.join(HERE,'..','..'))
DATA=os.path.join(GAME,'Langrisser I & II_Data'); BK=os.path.join(GAME,'_backup_original')
for fn in ('resources.assets','sharedassets0.assets'): shutil.copy2(os.path.join(BK,fn),os.path.join(DATA,fn))
for b in glob.glob(os.path.join(BK,'atlas_*.bin')):
    pid,off,size=map(int,re.match(r'atlas_(\d+)_(\d+)_(\d+)\.bin',os.path.basename(b)).groups())
    resS='sharedassets0.assets.resS' if pid==139 else 'resources.assets.resS'
    with open(os.path.join(DATA,resS),'r+b') as f: f.seek(off); f.write(open(b,'rb').read())
print('restaurado')
