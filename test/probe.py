#!/usr/bin/env python3
"""Tests the engine functions of l1.py / l2.py unchanged (everything before the main loop).
probe.py <file> probe < edge.txt        every legal move, and the board, check and end after it (oracle format)
probe.py <file> perft "<FEN>" <depth>   move count"""
import sys,os
FAST=os.environ.get('FAST')
src=open(sys.argv[1],newline="").read(); G={}
exec(compile(src[:src.index("\nwhile ")],"engine","exec"),G)
L2="l2" in sys.argv[1].split("/")[-1]
def fen(s):
    p,t,c,e=s.split()[:4]; w=t=="w"
    rows=[]
    for k,r in zip("87654321",p.split("/")):
        for d in "12345678": r=r.replace(d,"-"*int(d))
        rows.append(k+r+k)
    b="abcdefgh0"+"".join(rows)+"0abcdefgh"
    q=97 if e=="-" else 10*(8-int(e[1]))+10+ord(e[0])-97
    if not w: b=b[::-1].swapcase(); q=0 if e=="-" else 97-q
    if e=="-": q=107
    own,opp=("KQ","kq") if w else ("kq","KQ")
    if L2:
        # c: corners whose right is alive, own 80/87, other side's 17/10 in this frame
        a={"K":87,"Q":80,"k":17,"q":10}; cs={a[x] for x in c if x in a}
        if not w: cs={97-x for x in cs}
        return b,[],cs,q
    def touched(k,qq,white):   # white frame: a1=80 h1=87; black frame: h8=80 a8=87
        s={1}
        if k not in c: s|={87 if white else 80}
        if qq not in c: s|={80 if white else 87}
        return s
    T=touched(*own,w); U=touched(*opp,not w)
    return b,T,U,q
NAMES=("b","Q","c","e") if L2 else ("b","T","U","e")
def load(st):
    G.update(zip(NAMES,st)); G["k"]=0; b=st[0]; G["V"]=b.swapcase(); G["C"]=G["H"](G["V"][::-1])
def white(b): return b<"a" and b[::-1].swapcase() or b
def sq(i,black):
    if black:i=97-i
    return "abcdefgh"[i%10]+str(9-i//10)
def key(i,black):
    if black:i=97-i
    return (8-i//10)*16+i%10
def moves(st):
    load(st); b=st[0]; bl=b<"a"; out=[]
    for i in range(10,90):
        if FAST and not b[i].isupper(): continue
        for f in range(10,90):
            G["K"]="-"*8; n=G["l"](i,f)
            if n:
                if b[i]=="P" and f<18:
                    for k,q in enumerate("qnrb"):
                        G["K"]="----"+q; out.append((key(i,bl),key(f,bl),k,sq(i,bl)+sq(f,bl)+q,G["l"](i,f)))
                else: out.append((key(i,bl),key(f,bl),0,sq(i,bl)+sq(f,bl),n))
    out.sort(key=lambda m:m[:3]); return [m[3:] for m in out]
def after(n):  # next state from l()'s result
    if L2: return G["after"](n) if "after" in G else n
    return n
def end(st):
    m=moves(st); ch=bool(G["C"])
    return f"{int(ch)}"+(":-" if m else ":mate" if ch else ":stalemate")
def place(b):
    b=white(b); r=[]
    for k in range(10,90,10):
        s="";z=0
        for x in b[k:k+8]:
            if x=="-":z+=1
            else: s+=(str(z) if z else"")+x; z=0
        r.append(s+(str(z) if z else""))
    return "/".join(r)
def perft(st,d):
    if d==0:return 1
    m=moves(st)
    return len(m) if d==1 else sum(perft(after(n),d-1) for _,n in m)
if __name__=="__main__":
    if sys.argv[2]=="perft": print(perft(fen(sys.argv[3]),int(sys.argv[4]))); sys.exit()
    for line in sys.stdin:
        line=line.rstrip("\n")
        if not line or line[0]=="#":continue
        st=fen(line); out=[end(st).replace(":","|",1)]
        for name,n in moves(st): out.append(f"{name}:{place(n[0])}:{end(after(n))}")
        print(" ".join(out),flush=True)
