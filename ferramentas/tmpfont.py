import struct
def a4(x): return (x+3)&~3
def parse(raw):
    p=28; nl=struct.unpack_from('<i',raw,p)[0]; name=raw[p+4:p+4+nl].decode(); p=a4(p+4+nl)
    p+=4+12+4+4
    nl=struct.unpack_from('<i',raw,p)[0]; fname=raw[p+4:p+4+nl].decode('utf-8','replace'); p=a4(p+4+nl)
    face_off=p
    f=struct.unpack_from('<2fi17f',raw,p); p+=80
    afid,apid=struct.unpack_from('<iq',raw,p); p+=12
    gl=p; n=struct.unpack_from('<i',raw,p)[0]
    glyphs=[list(struct.unpack_from('<i8f',raw,p+4+k*36)) for k in range(n)]
    return dict(name=name,fname=fname,face_off=face_off,point=f[0],count=f[2],asc=f[5],cap=f[6],desc=f[7],pad=f[17],aw=f[18],ah=f[19],atlas=(afid,apid),gl=gl,n=n,glyphs=glyphs,end=gl+4+n*36)
