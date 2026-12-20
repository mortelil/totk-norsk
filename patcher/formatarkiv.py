from pathlib import Path
import struct, subprocess, json, sys, re
from collections import Counter
def u(d,i):return struct.unpack_from('<I',d,i)[0]
def put(d,i,n):struct.pack_into('<I',d,i,n)
def sarc(d):
    assert d[:4]==b'SARC'
    start=u(d,12)
    count=int.from_bytes(d[26:28],'little')
    for i in range(32,32+count*16,16):
        k=40+count*16+(u(d,i+4)&0xffffff)*4
        yield d[k:d.index(b'\0',k)].decode(),d[start+u(d,i+8):start+u(d,i+12)]
def zs(d,*args):
    return subprocess.run(['zstd','-q','-c',*args],input=d,stdout=subprocess.PIPE,check=True).stdout
def sections(d):
    i=32
    for _ in range(d[14]):
        yield d[i:i+4],(i,d[i+16:i+16+u(d,i+4)])
        i=(i+31+u(d,i+4))&~15
def read(d):
    s=dict(sections(d))
    t=s[b'TXT2'][1]
    labels=[None]*u(t,0)
    l=s[b'LBL1'][1]
    for i in range(4,4+8*u(l,0),8):
        p=u(l,i+4)
        for _ in range(u(l,i)):
            n=l[p];p+=1
            idx=u(l,p+n)
            assert labels[idx] is None
            labels[idx]=l[p:p+n].decode();p+=n+4
    offsets=[u(t,4*i+4) for i in range(len(labels))]+[len(t)]
    assert len(set(labels))==len(labels) and None not in labels
    return {k:t[a:b] for k,a,b in zip(labels,offsets,offsets[1:])}
def split(raw):
    codes=[]
    chunks=[]
    i=start=0
    while i<len(raw)-2:
        c=int.from_bytes(raw[i:i+2],'little')
        if c in (14,15,0):
            chunks.append(raw[start:i].decode('utf-16-le'))
            end=i+({15:6,0:2}.get(c,8+int.from_bytes(raw[i+6:i+8],'little')))
            codes.append(raw[i:end])
            chunks.append(f'⟦{len(codes)}⟧')
            start=i=end
        else:i+=2
    chunks.append(raw[start:-2].decode('utf-16-le'))
    return ''.join(chunks),codes
# Gruppe 201, type 6 inneholder tre lengdeprefiksede tekstalternativer.
# Behold rekkefølgen, også når det første alternativet er tomt.
FORMS = {
 'eye into a chasm':'øye i en avgrunn','eyes into the chasms':'øyne i avgrunnene',
 'Point':'poeng','Points':'poeng','point':'poeng','points':'poeng',
 'piece':'stykk','pieces':'stykker','rupee':'rupi','rupees':'rupier',
 'stela':'steinstøtte','stele':'steinstøtte','stelae':'steinstøtter',
 'Frox':'frox','Froxes':'froxer','ring':'ring','rings':'ringer',
 'seed':'frø','seeds':'frø','Gleeok':'gleeok','Gleeoks':'gleeoker',
 'bundle':'bunt','bundles':'bunter','minute':'minutt','minutes':'minutter',
 'recipe':'oppskrift','recipes':'oppskrifter','second':'sekund','seconds':'sekunder',
 'tablet':'tavle','tablets':'tavler','target':'blink','targets':'blinker',
 'remains':'gjenstår','remain':'gjenstår','geoglyph':'geoglyf','geoglyphs':'geoglyfer',
 'piece of':'stykke','pieces of':'stykker','villager':'innbygger','villagers':'innbyggere',
 'combatant':'motstander','combatants':'motstandere','room unit':'rommodul','room units':'rommoduler',
 'Bubbul gem':'bubbulperle','Bubbul gems':'bubbulperler',
 'Bubbulfrog':'bubbulfrosk','Bubbulfrogs':'bubbulfrosker',
 'Pony Point':'ponnipoeng','Pony Points':'ponnipoeng',
 'checkpoint':'kontrollpunkt','checkpoints':'kontrollpunkter',
 'more stela':'steinstøtte til','more stelae':'steinstøtter til',
 'stele left':'steinstøtte igjen','stelae left':'steinstøtter igjen',
 'energy well':'energibrønn','energy wells':'energibrønner',
 'stone tablet':'steintavle','stone tablets':'steintavler',
 'Talus remains':'talus gjenstår','Taluses remain':'taluser gjenstår'
}
FORM_CODE=struct.pack('<HHH',14,201,6)
def local_code(code):
    if not code.startswith(FORM_CODE):
        return code
    pos=8
    payload=bytearray()
    for _ in range(3):
        size=struct.unpack_from('<H',code,pos)[0]
        pos+=2
        source=code[pos:pos+size].decode('utf-16-le')
        pos+=size
        target=(' ' if source.startswith(' ') else '')+FORMS[source.strip()] if source else ''
        data=target.encode('utf-16-le')
        payload.extend(struct.pack('<H',len(data))+data)
    if pos!=len(code):
        raise ValueError('Uventet lengde på bøyningskode')
    return FORM_CODE+struct.pack('<H',len(payload))+payload

def encode(text,codes):
    parts=re.split(r'(⟦\d+⟧)',text)
    if parts[1::2]!=[f'⟦{i+1}⟧' for i in range(len(codes))] or any(re.search('[⟦⟧\x00\x0e\x0f]',x) for x in parts[::2]):
        raise ValueError('Ugyldige kontrollkoder')
    return b''.join(x.encode('utf-16-le')+c for x,c in zip(parts[::2],codes+[b'\0\0']))
def repack(d,files):
    start=u(d,12)
    out=bytearray(d[:start])
    for index,(name,_) in enumerate(sarc(d)):
        i=32+16*index
        put(out,i+8,len(out)-start)
        out.extend(files[name])
        put(out,i+12,len(out)-start)
    put(out,8,len(out))
    return bytes(out)
def message(d,values):
    i,_=dict(sections(d))[b'TXT2']
    out=bytearray(d[:i+16])
    t=bytearray(4+4*len(values))
    put(t,0,len(values))
    for j,v in enumerate(values):
        put(t,4+j*4,len(t))
        t.extend(v)
    put(out,i+4,len(t))
    out.extend(t)
    out.extend(b'\xab'*(-len(out)%16))
    put(out,18,len(out))
    return bytes(out)
def unique(pairs):
    if len(dict(pairs))!=len(pairs):raise ValueError('Duplikat i JSON')
    return dict(pairs)
