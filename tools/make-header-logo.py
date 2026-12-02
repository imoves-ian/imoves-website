#!/usr/bin/env python3
"""Make the header copy of a monthly logo (v0.36). Pure Python, no image libraries needed.

Area-average (box) downscale of a non-interlaced 8-bit RGBA PNG, with premultiplied alpha so the
transparent edges stay clean. The header shows the logo 42px tall, so make it 84px tall (2x for
sharp screens) and work out the width from the master's proportions (width x 84 / height, rounded).

Usage: python3 tools/make-header-logo.py "brand/logos/monthly/2026-12 December - white logo.png" \
         images/300x0/0x0-0x0/logos/12-december-white-logo.png 279 84
"""
import zlib,struct,sys
src,dst,OW,OH=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4])
b=open(src,'rb').read(); i=8; idat=b''
while i<len(b):
    L,t=struct.unpack('>I4s',b[i:i+8]); d=b[i+8:i+8+L]
    if t==b'IHDR': w,h,bd,ct,_,_,il=struct.unpack('>IIBBBBB',d)
    if t==b'IDAT': idat+=d
    i+=12+L
assert bd==8 and ct==6 and il==0
raw=zlib.decompress(idat); bpp=4; stride=w*4; prev=bytearray(stride); rows=[]; p=0
for y in range(h):
    f=raw[p]; line=bytearray(raw[p+1:p+1+stride]); p+=1+stride
    if f==1:
        for x in range(4,stride): line[x]=(line[x]+line[x-4])&255
    elif f==2:
        for x in range(stride): line[x]=(line[x]+prev[x])&255
    elif f==3:
        for x in range(stride): line[x]=(line[x]+(((line[x-4] if x>=4 else 0)+prev[x])>>1))&255
    elif f==4:
        for x in range(stride):
            a=line[x-4] if x>=4 else 0; c=prev[x-4] if x>=4 else 0; bb=prev[x]
            pa=abs(bb-c); pb=abs(a-c); pc=abs(a+bb-2*c)
            line[x]=(line[x]+(a if pa<=pb and pa<=pc else (bb if pb<=pc else c)))&255
    rows.append(line); prev=line
def weights(n_in,n_out):
    s=n_in/n_out; W=[]
    for o in range(n_out):
        a=o*s; z=a+s; ws=[]; k=int(a)
        while k<z and k<n_in:
            ov=min(z,k+1)-max(a,k)
            if ov>0: ws.append((k,ov/s))
            k+=1
        W.append(ws)
    return W
WX=weights(w,OW); WY=weights(h,OH)
# horizontal pass, premultiplied
hp=[]
for line in rows:
    out=[]
    for ws in WX:
        r=g=bl=al=0.0
        for k,wt in ws:
            A=line[4*k+3]*wt; al+=A; r+=line[4*k]*A; g+=line[4*k+1]*A; bl+=line[4*k+2]*A
        out.append((r,g,bl,al))
    hp.append(out)
res=bytearray()
for ws in WY:
    res.append(0)
    for x in range(OW):
        r=g=bl=al=0.0
        for k,wt in ws:
            R,G,B,A=hp[k][x]; r+=R*wt; g+=G*wt; bl+=B*wt; al+=A*wt
        if al>0: res+=bytes([min(255,round(r/al)),min(255,round(g/al)),min(255,round(bl/al)),min(255,round(al))])
        else: res+=b'\0\0\0\0'
def chunk(t,d): return struct.pack('>I',len(d))+t+d+struct.pack('>I',zlib.crc32(t+d)&0xffffffff)
open(dst,'wb').write(b'\x89PNG\r\n\x1a\n'+chunk(b'IHDR',struct.pack('>IIBBBBB',OW,OH,8,6,0,0,0))+chunk(b'IDAT',zlib.compress(bytes(res),9))+chunk(b'IEND',b''))
print('wrote',dst,OW,OH)
