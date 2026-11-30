"""Byte-accounting for actual four-bank DASM listings. Never infer free ROM from byte values.

Usage: python rom_inventory.py directory_with_native_listings_and_rom
Code/data counts refer to emitted bytes; ORG gaps are address allocations, not
an automatic proof that all readers can be relocated or that they are safe.
"""
import argparse
import ast
import hashlib
import json
from pathlib import Path
import re
from collections import Counter

BANKS=("video","logic","map-service","room-video")
PAT=re.compile(r'^\s*\d+\s+([0-9a-f]{4,5})\t\t(.*)$')
BYTES=re.compile(r'^\s+([0-9a-f]{2}(?: [0-9a-f]{2}){0,3})(\*?)\s*\t+(.+)$')

def expr(s,syms,pc):
    s=re.sub(r'\$([a-fA-F0-9]+)',r'0x\1',s.strip()).replace('*',str(pc))
    def go(n):
        if isinstance(n,ast.Constant) and isinstance(n.value,int):return n.value
        if isinstance(n,ast.Name):return syms[n.id]
        if isinstance(n,ast.BinOp) and isinstance(n.op,(ast.Add,ast.Sub)):
            return go(n.left)+(go(n.right) if isinstance(n.op,ast.Add) else -go(n.right))
        if isinstance(n,ast.UnaryOp) and isinstance(n.op,ast.USub):return -go(n.operand)
        raise ValueError(s)
    return go(ast.parse(s,mode='eval').body)

def runs(alloc,category):
    out=[];i=0
    while i<4096:
        if alloc[i]!=category:i+=1;continue
        j=i+1
        while j<4096 and alloc[j]==category:j+=1
        out.append({'start':f'{0xf000+i:04x}','end':f'{0xf000+j-1:04x}','bytes':j-i});i=j
    return out

def audit(lst,sym,bank):
    syms={p[0]:int(p[1],16) for l in sym.read_text().splitlines() if len(p:=l.split())>=2 and re.fullmatch(r'[0-9a-f]{4}',p[1])}
    alloc=['org_gap']*4096;cursor=0xf000;file='';records=[]
    def mark(a,n,kind,shown,source):
        if not n:return
        assert 0xf000<=a<a+n<=0x10000,(lst,hex(a),n,source)
        start=a-0xf000;stop=start+n
        assert all(x=='org_gap' for x in alloc[start:stop]),(lst,hex(a),n,source)
        assert bank[start:start+len(shown)]==shown,(lst,hex(a),source,bank[start:start+len(shown)].hex(),shown.hex())
        alloc[start:stop]=[kind]*n
        records.append({'start':f'{a:04x}','bytes':n,'category':kind,'source':source})
    for line in lst.read_text().splitlines():
        if line.startswith('------- FILE '):file=line.split()[2];continue
        m=PAT.match(line)
        if not m:continue
        addr=int(m[1],16);rest=m[2];b=BYTES.match(rest)
        if not b:continue
        shown=bytes.fromhex(b[1]);parts=b[3].strip().split(None,1)
        op=parts[0].lower();arg=(parts[1] if len(parts)>1 else '').split(';',1)[0].strip()
        if arg.startswith("="):continue
        if op=='align':
            # DASM prints the aligned address, but the bytes before it.
            n=addr-cursor;assert n>=len(shown),(lst,line,hex(cursor));mark(cursor,n,'alignment',shown,file+': '+op+' '+arg);cursor=addr;continue
        if op=='ds':
            n=expr(arg.split(',')[0],syms,addr);kind='explicit_fill'
        elif op.startswith(('byte','dc.b')):
            n=len(arg.split(','));kind='data'
        elif op.startswith(('word','dc.w')):
            n=2*len(arg.split(','));kind='data'
        elif op in {'long','dc.l'}:n=4*len(arg.split(','));kind='data'
        else:
            # The 6502 has at most three instruction bytes. A truncated row
            # cannot be an instruction, and is rejected rather than guessed.
            assert not b[2],(lst,line)
            n=len(shown);kind='code'
        mark(addr,n,kind,shown,file+': '+op+' '+arg);cursor=addr+n
    # The four F6 hotspots are not general storage. Three hardware vectors.
    for i in range(0xff6,0xffa):assert alloc[i]=='org_gap',(lst,i);alloc[i]='hotspot'
    for i in range(0xffa,0x1000):assert alloc[i]=='data',(lst,i);alloc[i]='vector'
    # All unallocated ORG gaps must really be the assembler's fill byte.
    assert all(bank[i]==255 for i,c in enumerate(alloc) if c=='org_gap'),(lst,[(hex(i+0xf000),bank[i]) for i,c in enumerate(alloc) if c=='org_gap' and bank[i]!=255][:20])
    counts=dict(Counter(alloc));assert sum(counts.values())==4096
    return {'counts':counts,'gaps':runs(alloc,'org_gap'),'padding':runs(alloc,'explicit_fill'),'alignment':runs(alloc,'alignment'),'regions':records}

def main():
    p=argparse.ArgumentParser();p.add_argument('directory',type=Path);p.add_argument('--details',action='store_true');a=p.parse_args();d=a.directory
    rom=next(d.glob('*.bin')).read_bytes();assert len(rom)==16384
    result={'sha256':hashlib.sha256(rom).hexdigest(),'banks':[]}
    for i,name in enumerate(BANKS):
        report=audit(d/(name+'.lst'),d/(name+'.sym'),rom[i*4096:(i+1)*4096]);report.update(bank=i,name=name)
        if not a.details:report.pop('regions')
        result['banks'].append(report)
    print(json.dumps(result,indent=2))
if __name__=='__main__':main()
