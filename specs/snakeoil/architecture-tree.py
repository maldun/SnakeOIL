"""Draw the part tree of architecture.sysml as nested boxes (Graphviz).

Parts are clusters, ports are boxes with their interface (IF-nnn, ~ for the conjugate),
connections are solid arrows, bindings dashed lines. Reads the file next to this script and
writes architecture-tree.png there. Needs `dot`. Usage: python3 architecture-tree.py
"""
import re,subprocess
from pathlib import Path
HERE=Path(__file__).resolve().parent
src=(HERE/"architecture.sysml").read_text(encoding="utf-8")
src=src[:src.index("part system : SnakeOILSystem;")]
src=re.sub(r"/\*.*?\*/"," ",src,flags=re.S); src=re.sub(r"//[^\n]*"," ",src)
IF={}  # port def -> IF id
for m in re.finditer(r"port def <'(IF-\d+)\.port'> (\w+)",src): IF[m.group(2)]=m.group(1)
defs={}
for m in re.finditer(r"part def (\w+) \{",src):
    i=m.end(); d=1
    while d: 
        d+= (src[i]=="{")-(src[i]=="}"); i+=1
    body=src[m.end():i-1]
    defs[m.group(1)]=dict(
      ports=[(a,bool(b),c) for a,b,c in re.findall(r"port (\w+) : (~?)(\w+);",body)],
      parts=re.findall(r"part (\w+) : (\w+);",body),
      connects=re.findall(r"connect ([\w.]+) to ([\w.]+);",body),
      binds=re.findall(r"bind ([\w.]+) = ([\w.]+);",body))
out=["digraph A {","rankdir=LR; compound=true; newrank=true; fontname=Helvetica; node [fontname=Helvetica fontsize=10]; edge [fontname=Helvetica fontsize=9];"]
edges=[]
def pid(path): return '"'+path+'"'
def emit(path,usage,typ,depth):
    d=defs[typ]; cid=path.replace("::","_").replace(".","_")
    fill=["#e8f1fb","#dcebfa","#cfe3f7"][min(depth,2)]
    out.append(f'subgraph cluster_{cid} {{ label=<<b>{usage}</b> : {typ}> style="rounded,filled" fillcolor="{fill}" color="#4a6fa5" fontsize=12;')
    for p,conj,pd in d["ports"]:
        lab=f'{"~" if conj else ""}{p}\\n{IF[pd]}'
        out.append(f'{pid(path+"."+p)} [label="{lab}" shape=box style="filled" fillcolor="{"#fff3b0" if not conj else "#ffe0b2"}" height=0.3];')
    if not d["ports"] and not d["parts"]:
        out.append(f'{pid(path+".none")} [label="(no ports: container and venv recipes)" shape=plaintext fontsize=9];')
    for u,t in d["parts"]: emit(path+"."+u,u,t,depth+1)
    out.append("}")
    def res(ref):  # a.b -> path.a.b ; b -> path.b
        return pid(path+"."+ref)
    for a,b in d["connects"]:
        edges.append(f'{res(a)} -> {res(b)} [color="#1b5e20" penwidth=1.6 label="{IF[[x for x in [pp for pp in dict((q[0],q[2]) for q in d["ports"]+[]).values()]] [0]] if False else ""}"];')
    for a,b in d["binds"]:
        edges.append(f'{res(a)} -> {res(b)} [style=dashed arrowhead=none color="#777777"];')
emit("system","system","SnakeOILSystem",0)
out+=edges+["}"]
dot="\n".join(out)
subprocess.run(["dot","-Tpng","-Gdpi=130","-o",str(HERE/"architecture-tree.png")],input=dot,text=True,check=True)
