#!/usr/bin/env python3
"""Generate exact compact class masks from a pinned Oniguruma Unicode 16 source blob."""
from hashlib import sha256
from pathlib import Path
import re
import sys

SOURCE=(709364,"6f69e9852bf746acfc3847c9789225d4ba1f085f1852ca00fcab7fa912982f52")
OUTPUT=(40212,"e3272281b4721468618915e9dda03168bc88e9d8e44e87edbc78ac0589c0b54f")
COUNTS={"L":677,"Lu":651,"Ll":662,"Lt":10,"Lm":75,"Lo":528,"M":321,"N":144,"Space":10}
MASK={"L":1,"N":2,"Lu":4,"Lt":4,"Ll":8,"Lm":12,"Lo":12,"M":12,"Space":16}

def generate(path):
    with path.open("rb") as f:
        raw=f.read(SOURCE[0]+1)
    if (len(raw),sha256(raw).hexdigest())!=SOURCE:
        raise ValueError("Oniguruma source identity")
    source=raw.decode("utf8",errors="strict")
    events={}
    for name,count in COUNTS.items():
        matches=re.findall(r"CR_"+name+r"\[\] = \{ ([0-9]+),([\s\S]*?)\}; /\* END of CR_"+name+r" \*/",source)
        if len(matches)!=1 or int(matches[0][0])!=count:
            raise ValueError("Oniguruma class table count")
        values=[int(x,16) for x in re.findall(r"0x([0-9a-f]+)",matches[0][1])]
        if len(values)!=2*count:
            raise ValueError("Oniguruma pair count")
        last=-1
        for a,b in zip(values[::2],values[1::2]):
            if not 0<=a<=b<=0x10ffff or a<=last or a<=0xdfff and b>=0xd800:
                raise ValueError("Oniguruma scalar range")
            last=b
            events.setdefault(a,[]).append((name,1))
            events.setdefault(b+1,[]).append((name,-1))
    active={name:0 for name in COUNTS}
    rows=[];previous=0
    def current():
        result=0
        for name,n in active.items():
            if n:result|=MASK[name]
        return result
    for point,changes in sorted(events.items()):
        mask=current()
        if mask and point>previous:
            if rows and rows[-1][1]+1==previous and rows[-1][2]==mask:
                rows[-1][1]=point-1
            else:rows.append([previous,point-1,mask])
        for name,delta in changes:
            active[name]+=delta
            if active[name] not in (0,1):raise ValueError("overlap within class")
        previous=point
    if current() or len(rows)!=2363:
        raise ValueError("combined mask count")
    output=("WANG-QWEN-REGEX-CLASS-1\tONIG-16.0.0\t2363\n"+"".join(f"{a:06X}\t{b:06X}\t{m:02d}\n" for a,b,m in rows)).encode("ascii")
    if (len(output),sha256(output).hexdigest())!=OUTPUT:
        raise ValueError("generated table identity")
    return output

if __name__=="__main__":
    if len(sys.argv)!=2:raise SystemExit("Usage: GenerateQwenOnig16RegexClasses.py LOCAL_unicode_property_data.c")
    sys.stdout.buffer.write(generate(Path(sys.argv[1])))
