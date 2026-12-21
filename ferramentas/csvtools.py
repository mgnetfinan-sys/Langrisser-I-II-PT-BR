import re
EN_RE=re.compile(r'(EN|ＥＮ|_en$|_E$)',re.I)
def split_line(line):
    """split raw CSV line into raw tokens (quotes kept), quotes only honored at field start"""
    out=[];i=0;n=len(line)
    while True:
        if i<n and line[i]=='"':
            j=i+1
            while j<n:
                if line[j]=='"':
                    if j+1<n and line[j+1]=='"': j+=2; continue
                    break
                j+=1
            k=line.find(',',j)
            if k<0: out.append(line[i:]); break
            out.append(line[i:k]); i=k+1
        else:
            k=line.find(',',i)
            if k<0: out.append(line[i:]); break
            out.append(line[i:k]); i=k+1
    return out
def unq(tok):
    if len(tok)>=2 and tok[0]=='"' and tok[-1]=='"': return tok[1:-1].replace('""','"')
    return tok
def table(text):
    lines=text.split('\r\n')
    hi=next(i for i,l in enumerate(lines) if l.startswith('START,'))
    hdr=split_line(lines[hi])
    cols=[i for i,h in enumerate(hdr) if h and EN_RE.search(h) and i>0]
    return lines,hi,hdr,cols
FW=str.maketrans({**{chr(0xFF10+i):str(i) for i in range(10)},**{chr(0xFF21+i):chr(65+i) for i in range(26)},**{chr(0xFF41+i):chr(97+i) for i in range(26)}})
def clean_pt(s):
    # aspas dentro de tags (<sprite="..." index=9>) ficam intactas; só as do texto viram ”
    s=re.sub(r'<[^<>]*>|"',lambda m: '”' if m.group()=='"' else m.group(),s)
    return s.replace(',', '，').translate(FW)
