import UnityPy, struct, sys, numpy as np
from PIL import Image
import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from tmpfont import parse
LOWER={'á':('a','acute'),'à':('a','grave'),'â':('a','circ'),'ã':('a','tilde'),'é':('e','acute'),'ê':('e','circ'),
 'í':('i','acute'),'ó':('o','acute'),'ô':('o','circ'),'õ':('o','tilde'),'ú':('u','acute'),'ü':('u','diaer'),'ç':('c','ced')}
UPPER={k.upper():(v[0].upper(),v[1]) for k,v in LOWER.items()}
ALL={**LOWER,**UPPER}
def load(fn,pid):
    env=UnityPy.load(fn); objs={o.path_id:o for o in env.objects}
    mb=objs[pid]; d=parse(mb.get_raw_data())
    tex=objs[d['atlas'][1]].read()
    sd=tex.m_StreamData
    import os
    resS=os.path.join(os.path.dirname(fn) or '.',os.path.basename(sd.path))
    with open(resS,'rb') as f: f.seek(sd.offset); data=f.read(sd.size)
    img=np.frombuffer(data,np.uint8).reshape(tex.m_Height,tex.m_Width).copy()
    return env,mb,d,img,resS,sd.offset
def crop(img,g,pad,flipY):
    _,x,y,w,h=g[:5]; H=img.shape[0]
    x0=int(round(x-pad)); x1=int(round(x+w+pad)); 
    if flipY: y0=int(round(H-(y+h+pad))); y1=int(round(H-(y-pad)))
    else: y0=int(round(y-pad)); y1=int(round(y+h+pad))
    c=img[y0:y1,x0:x1]
    return c if flipY else c  # rows top->bottom in image space

def disp(img,g,pad):
    # display-oriented crop (row0=top) incl. padding, plus em-space top-left
    c=np.flipud(crop(img,g,pad,True)).astype(np.float32)
    return c
def rescale(c,s,sy=None):
    sy=s if sy is None else sy
    if s==1 and sy==1: return c
    h,w=c.shape; im=Image.fromarray(c).resize((max(1,round(w*s)),max(1,round(h*sy))),Image.BILINEAR)
    a=np.asarray(im,np.float32)
    # keep SDF midpoint; steepen gradient proportionally
    return np.clip((a-127.5)*1+127.5,0,255)
def make(d,img,ch):
    G={g[0]:g for g in d['glyphs']}; pad=d['pad']
    base,kind=ALL[ch]; up=base.isupper()
    bg=G[ord(base)]; xh=G[ord('x')][6]; cap=G[ord('H')][6]
    pieces=[]
    bc=disp(img,bg,pad)
    if base=='i':
        cut=int(round(bg[6]+pad-(xh+1.5)))
        bc[:max(0,cut),:]=0
    pieces.append((bc,bg[5]-pad,bg[6]+pad))
    top=(cap if up else xh)+ (3 if up else 3)
    cx=bg[5]+bg[3]/2
    def acc(srcch,s=1.0,mirror=False,bottom=None,topy=None,dx=0,cxo=None,sy=None):
        sy=s if sy is None else sy
        g=G[ord(srcch)]; c=disp(img,g,pad)
        if mirror: c=np.fliplr(c)
        m=c>128; rs=np.where(m.any(1))[0]; cs=np.where(m.any(0))[0]
        P=int(pad); r0=max(0,rs[0]-P); r1=min(c.shape[0],rs[-1]+1+P); c0=max(0,cs[0]-P); c1=min(c.shape[1],cs[-1]+1+P)
        c=c[r0:r1,c0:c1]
        c=rescale(c,s,sy); h,w=c.shape
        gw,gh=w-2*pad*s,h-2*pad*sy
        left=(cxo if cxo is not None else cx)-gw/2+dx
        t= (bottom+gh) if bottom is not None else topy
        pieces.append((c,left-pad*s,t+pad*sy))
    if kind=='grave': acc('`',1.0,bottom=top,dx=-0.5)
    elif kind=='acute': acc('`',1.0,mirror=True,bottom=top,dx=1)
    elif kind=='circ': acc('^',0.6,sy=0.42,bottom=top-1)
    elif kind=='tilde': acc('~',0.95,bottom=top+1)
    elif kind=='diaer':
        acc('.',0.9,bottom=top,dx=-4); acc('.',0.9,bottom=top,dx=4)
    elif kind=='ced': acc(',',0.95,topy=1.5,dx=0.5)
    L=min(p[1] for p in pieces); R=max(p[1]+p[0].shape[1] for p in pieces)
    T=max(p[2] for p in pieces); B=min(p[2]-p[0].shape[0] for p in pieces)
    W=int(np.ceil(R-L)); H=int(np.ceil(T-B))
    can=np.zeros((H,W),np.float32)
    for c,l,t in pieces:
        x0=int(round(l-L)); y0=int(round(T-t)); h,w=c.shape
        h=min(h,H-y0); w=min(w,W-x0)
        can[y0:y0+h,x0:x0+w]=np.maximum(can[y0:y0+h,x0:x0+w],c[:h,:w])
    # glyph record: x,y set later; w,h exclude padding
    rec=[ord(ch),0,0,W-2*pad,H-2*pad,L+pad,T-pad,bg[7],1.0]
    return can.astype(np.uint8),rec
def render(d,img,text,extra={},scale=1.0):
    G={g[0]:g for g in d['glyphs']}; pad=d['pad']
    out=np.zeros((90,int(len(text)*40)),np.float32); pen=20; base=60
    for ch in text:
        if ch in extra: c,g=extra[ch]; c=c.astype(np.float32)
        elif ord(ch) in G: g=G[ord(ch)]; c=disp(img,g,pad)
        else: pen+=15; continue
        x0=int(round(pen+g[5]-pad)); y0=int(round(base-(g[6]+pad))); h,w=c.shape
        out[y0:y0+h,x0:x0+w]=np.maximum(out[y0:y0+h,x0:x0+w],c)
        pen+=g[7]
    return (np.clip((out-110)*6,0,255)).astype(np.uint8)[:, :int(pen)+5]
