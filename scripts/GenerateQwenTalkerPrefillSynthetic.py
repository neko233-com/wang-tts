#!/usr/bin/env python3
"""Developer-only original numeric fixture. Explicit create-new output; no model."""
import pathlib,sys
import hashlib,json,math,struct
text_ids=[151644,77091,198,11,12,151672,151673,151671]
codec_ids=[2155,2156,2157,2148,2149]
def pack(xs):return struct.pack("<"+"e"*len(xs),*xs)
def sha(data):return hashlib.sha256(data).hexdigest()
text=bytearray(151936*4)
for i,idx in enumerate(text_ids): text[4*idx:4*idx+4]=pack([(i+1)/2,(i+2)/2])
codec=bytearray(3072*4)
for i,idx in enumerate(codec_ids):codec[4*idx:4*idx+4]=pack([10*i+3,10*i+4])
names=["talker.model.text_embedding.weight","talker.text_projection.linear_fc1.weight","talker.text_projection.linear_fc1.bias","talker.text_projection.linear_fc2.weight","talker.text_projection.linear_fc2.bias","talker.model.codec_embedding.weight"]
vals=[bytes(text),pack([1,0,0,1]),pack([0,0]),pack([1,0,0,1]),pack([.5,-.5]),bytes(codec)]
shapes=[[151936,2],[2,2],[2],[2,2],[2],[3072,2]]
head={};offset=0
for n,v,s in zip(names,vals,shapes):
 head[n]={"dtype":"F16","shape":s,"data_offsets":[offset,offset+len(v)]};offset+=len(v)
header=json.dumps(head,separators=(",",":")).encode();header+=b" "*((-len(header))%8)
prefix=struct.pack("<Q",len(header))+header
raw=prefix+b"".join(vals)
def silu(x):return x/(1+math.exp(-x))
projected=[[silu((i+1)/2)+.5,silu((i+2)/2)-.5] for i in range(8)]
codes=[[10*i+3,10*i+4] for i in range(5)]
add=lambda a,b:[a[0]+b[0],a[1]+b[1]]
out=projected[:3]+[add(projected[7],x) for x in codes[:3]]+[add(projected[5],codes[3])]+[add(projected[i],codes[3]) for i in [3,4,6]]+[add(projected[7],codes[4])]
manifest={"raw_bytes":len(raw),"raw_sha256":sha(raw),"prefix_bytes":len(prefix),"prefix_sha256":sha(prefix),"text_row_sha256":[sha(text[4*i:4*i+4]) for i in text_ids],"weights_sha256":[sha(x) for x in vals[1:5]],"codec_row_sha256":[sha(codec[4*i:4*i+4]) for i in codec_ids],"output":[x for row in out for x in row],"tail":projected[7],"header":header.decode()}
if len(sys.argv)!=2:raise SystemExit("expected exact create-new fixture path")
assert len(raw)==620680 and sha(raw)=="0b656789fb47dcbccb796de973b6dc435209cae2167a7ff58e890e5a66d3224b" and sha(prefix)=="9956a56c312b39d3c557e1c42c991d5c6007b77f9f0dedad8bf43be5e5d8f05c"
with pathlib.Path(sys.argv[1]).open("xb") as dest:dest.write(raw)
print(json.dumps(manifest,separators=(",",":")))
