# Created and owned by Shoukhin.
import json,re
def ident(x):
    if not isinstance(x,str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,63}",x):raise ValueError("invalid identifier")
    return x
def num(x,lo=0,hi=10**9):
    if type(x) is not int or not lo<=x<=hi:raise ValueError("invalid integer")
    return x
def rows(x,limit=1000):
    if not isinstance(x,list) or len(x)>limit:raise ValueError("invalid list")
    return x
import hashlib,struct,zlib
from pathlib import Path
MAX=16*1024*1024
def run(d):
    if set(d)!={"start","end","width","height","sha256"}:raise ValueError("unknown fields")
    a=num(d["start"],1,1000000);b=num(d["end"],a,min(a+999,1000000));w=num(d["width"],1,8192);h=num(d["height"],1,8192)
    hashes=d["sha256"]
    if not isinstance(hashes,dict) or any(not isinstance(k,str) or not re.fullmatch(r"[0-9]{1,7}",k) or str(int(k))!=k or not a<=int(k)<=b or not isinstance(v,str) or not re.fullmatch(r"[0-9a-f]{64}",v) for k,v in hashes.items()):raise ValueError("invalid expected hashes")
    return {"start":a,"end":b,"width":w,"height":h,"frames":b-a+1,"sha256":hashes}
def png_size(b):
    if len(b)>MAX or b[:8]!=b"\x89PNG\r\n\x1a\n":raise ValueError("bad PNG")
    offset=8;size=None;idat=False
    while offset+12<=len(b):
        n=struct.unpack(">I",b[offset:offset+4])[0];end=offset+12+n
        if end>len(b):raise ValueError("truncated chunk")
        kind=b[offset+4:offset+8];data=b[offset+8:offset+8+n];crc=struct.unpack(">I",b[end-4:end])[0]
        if zlib.crc32(kind+data)&0xffffffff!=crc:raise ValueError("CRC mismatch")
        if size is None:
            if kind!=b"IHDR" or n!=13:raise ValueError("bad header")
            size=struct.unpack(">II",data[:8])
            if not all(1<=x<=8192 for x in size):raise ValueError("bad size")
        elif kind==b"IHDR":raise ValueError("duplicate header")
        if kind==b"IDAT":idat=True
        if kind==b"IEND":
            if n or end!=len(b) or not idat:raise ValueError("bad end")
            return size
        offset=end
    raise ValueError("missing end")
def audit(d,directory):
    p=run(d);root=Path(directory).resolve(strict=True)
    if not root.is_dir():raise ValueError("directory required")
    out=[]
    for i in range(p["start"],p["end"]+1):
        f=root/("frame-%06d.png"%i);status="ok";digest=None
        try:
            if f.is_symlink():raise ValueError("symlink refused")
            if not f.is_file():status="missing"
            else:
                with f.open("rb") as stream:b=stream.read(MAX+1)
                if png_size(b)!=(p["width"],p["height"]):status="wrong_dimensions"
                else:
                    digest=hashlib.sha256(b).hexdigest()
                    if str(i) in p["sha256"] and digest!=p["sha256"][str(i)]:status="hash_mismatch"
        except (OSError,ValueError,struct.error):status="invalid_png"
        out.append({"frame":i,"status":status,"sha256":digest})
    return {"complete":all(x["status"]=="ok" for x in out),"frames":out}
