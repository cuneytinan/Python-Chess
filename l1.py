K=D="-"*8
b=f"abcdefgh08rnbqkbnr87pppppppp76{D}65{D}54{D}43{D}32PPPPPPPP21RNBQKBNR10abcdefgh"
R=range(10,90)
T=U={e:=1}
H=lambda b:any(g(b,i,b.find("k"))for i in R)
g=lambda b,i,f:any(b[i]in("BRQQ"[s%3%2+(d:=abs(i-f))%s*4::2]+"K"*(d==s)+"P"*(i-f in((10,i//70*20>>d%s),(9,11))[b[f]>"Z"or f==e]))*(b[(x:=min(i,f))+s:x+d:s]<D)+"N"*(d==1231//s%23)for s in(1,9,10,11))*i or b[i]+b[f]*d=="K--"and not T&{i,r:=f//4*7-60,C}and l(i,x+1)and g(b,r,i)
def l(i,f):G=g(b,i,f);n=[*V];p=(n[i]=="p")*f;n[f],=[n[i],{K[4:5]}&{*"rbn"}or"q"][0<p<18];n[i+(G-i+1)//4]="r";n[i]=n[G]=n[[i,f+10][p==e]]="-";return G>0==H(n:="".join(n)[::-1])|("."<b[f]<"a")and(n,U,T|{i,f},87-(i-p)//20*p)
while print(f"""[2J[H

   {"SBWCM##!"[[(b<(B:=max(b,V:=b.swapcase())))*(C:=H(V[::-1]))+C,8-5*C][A:=any(l(i,f)for i in R for f in R)]::4]}

   {"\n   ".join(" ".join(B[j:j+9])for j in(*R[::10],90))}
""")or A:K=input().lower();N={B[i%10]+B[i-i%10+8]:i for i in R}.get;b,T,U,e=l(N(K[:2],8),N(K[2:4],8))or(b,T,U,e)