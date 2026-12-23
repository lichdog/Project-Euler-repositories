"""Problem 566: Sum of cake-icing flip counts over triples up to 53.
https://projecteuler.net/problem=566
Approach: In the rotating frame, three flips compose to a four-piece
interval exchange with reflection, with exact coordinates of the form
p/lcm(a,b) + q/sqrt(c).  The interval is split into invariant components:
for the leftmost remaining gap, its first-return map is reduced by Rauzy
induction to a single piece, whose orbit saturation is that component.
The parity increments along the orbit form a binary sequence; the least
number of three-flip blocks killing parity on the component is its least
period, doubled when a period window has odd parity.  F is three times
the lcm of these component values.  When c is a square the motion is a
finite permutation of cells; cycle parity sequences are matched with KMP
and the resulting congruences combined by CRT.  The exact arithmetic is
embedded C, compiled at runtime.
"""
import ctypes
import subprocess
import tempfile
from pathlib import Path

C_SOURCE = r"""
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <math.h>
#include <stdio.h>

typedef struct{int64_t p,q;}Pair;
static int64_t Lglob;static int cglob;static long double invLglob,invSqrtCglob;
static Pair pair_add(Pair a,Pair b){Pair r={a.p+b.p,a.q+b.q};return r;}
static Pair pair_sub(Pair a,Pair b){Pair r={a.p-b.p,a.q-b.q};return r;}
static Pair pair_neg(Pair a){Pair r={-a.p,-a.q};return r;}
static long double pair_val(Pair a){return a.p*invLglob+a.q*invSqrtCglob;}
static int cmp_pair(Pair a,Pair b){
 int64_t dp=a.p-b.p,dq=a.q-b.q;
 if(dq==0)return (dp>0)-(dp<0);
 if(dp==0)return (dq>0)-(dq<0);
 if((dp>0)==(dq>0))return dp>0?1:-1;
 __int128 left=(__int128)dp*dp*cglob;
 __int128 right=(__int128)dq*dq*Lglob*Lglob;
 if(left==right)return 0;
 int cmp=left>right?1:-1;
 return dp>0?cmp:-cmp;
}
static int64_t gcd64(int64_t a,int64_t b){if(a<0)a=-a;if(b<0)b=-b;while(b){int64_t t=a%b;a=b;b=t;}return a;}
static int64_t lcm64(int64_t a,int64_t b){return a/gcd64(a,b)*b;}
static __int128 gcd128(__int128 a,__int128 b){if(a<0)a=-a;if(b<0)b=-b;while(b){__int128 t=a%b;a=b;b=t;}return a;}

typedef struct{Pair l,r;long double lval,rval;}Interval;
typedef struct{Interval*a;int n,cap;}Intervals;
static void intervals_push(Intervals*o,Interval v){v.lval=pair_val(v.l);v.rval=pair_val(v.r);if(o->n>=o->cap){o->cap=o->cap?o->cap*2:16;o->a=realloc(o->a,o->cap*sizeof(Interval));}o->a[o->n++]=v;}
static int cmp_interval(const void*x,const void*y){
 const Interval*a=x,*b=y;long double d=a->lval-b->lval;
 if(d<-1e-15L)return -1;if(d>1e-15L)return 1;
 return cmp_pair(a->l,b->l);
}
static Intervals merge_union(Intervals in){
 Intervals out={0};
 if(in.n==0)return out;
 qsort(in.a,in.n,sizeof(Interval),cmp_interval);
 Interval cur=in.a[0];
 for(int i=1;i<in.n;i++){
   if(cmp_pair(in.a[i].l,cur.r)<=0){
     if(cmp_pair(cur.r,in.a[i].r)<0){cur.r=in.a[i].r;cur.rval=in.a[i].rval;}
   }else{intervals_push(&out,cur);cur=in.a[i];}
 }
 intervals_push(&out,cur);
 return out;
}
static Intervals subtract_union(Intervals domain,Intervals sat){
 Intervals out={0};int j=0;
 for(int i=0;i<domain.n;i++){
   Pair cur=domain.a[i].l;Pair r=domain.a[i].r;
   while(j<sat.n&&cmp_pair(sat.a[j].r,cur)<=0)j++;
   for(int k=j;k<sat.n&&cmp_pair(sat.a[k].l,r)<0;k++){
     Pair sl=sat.a[k].l,sr=sat.a[k].r;
     if(cmp_pair(cur,sl)<0){Interval v={cur,sl,0,0};intervals_push(&out,v);}
     if(cmp_pair(cur,sr)<0)cur=sr;
     if(cmp_pair(r,cur)<=0)break;
   }
   if(cmp_pair(cur,r)<0){Interval v={cur,r,0,0};intervals_push(&out,v);}
 }
 Intervals merged=merge_union(out);free(out.a);return merged;
}

typedef struct{Pair l,r;int eps;Pair delta;int parity;int64_t ret;long double lval,rval;}Piece;
typedef struct{Piece*a;int n,cap;}Pieces;
static void pieces_push(Pieces*o,Piece v){v.lval=pair_val(v.l);v.rval=pair_val(v.r);if(o->n>=o->cap){o->cap=o->cap?o->cap*2:16;o->a=realloc(o->a,o->cap*sizeof(Piece));}o->a[o->n++]=v;}
static int cmp_piece(const void*x,const void*y){
 const Piece*a=x,*b=y;long double d=a->lval-b->lval;
 if(d<-1e-15L)return -1;if(d>1e-15L)return 1;
 return cmp_pair(a->l,b->l);
}
static void piece_image(Piece pc,Pair*l,Pair*r){
 if(pc.eps>0){*l=pair_add(pc.l,pc.delta);*r=pair_add(pc.r,pc.delta);}
 else{*l=pair_sub(pc.delta,pc.r);*r=pair_sub(pc.delta,pc.l);}
}
// apply Phi pieces to interval [l,r], append image intervals to out
static void apply_map_interval(Pieces pieces,Pair l,Pair r,Intervals*out){
 for(int i=0;i<pieces.n;i++){
   Piece pc=pieces.a[i];
   Pair sl=cmp_pair(l,pc.l)>0?l:pc.l;
   Pair sr=cmp_pair(r,pc.r)<0?r:pc.r;
   if(cmp_pair(sl,sr)<0){
     Interval v;v.lval=v.rval=0;
     if(pc.eps>0){v.l=pair_add(sl,pc.delta);v.r=pair_add(sr,pc.delta);}
     else{v.l=pair_sub(pc.delta,sr);v.r=pair_sub(pc.delta,sl);}
     intervals_push(out,v);
   }
 }
}

typedef struct{Pair ol,or_,cl,cr,delta;int eps,parity;int64_t ret;}State;
typedef struct{State*a;int n,cap;}States;
static void states_push(States*o,State v){if(o->n>=o->cap){o->cap=o->cap?o->cap*2:16;o->a=realloc(o->a,o->cap*sizeof(State));}o->a[o->n++]=v;}
// restrict state to current subinterval [sl,sr]
static State state_restrict(State st,Pair sl,Pair sr){
 State v=st;v.cl=sl;v.cr=sr;
 if(st.eps>0){v.ol=pair_sub(sl,st.delta);v.or_=pair_sub(sr,st.delta);}
 else{v.ol=pair_sub(st.delta,sr);v.or_=pair_sub(st.delta,sl);}
 return v;
}
// first return map to [A,B] under Phi pieces
static Pieces first_return_map(Pieces pieces,Pair A,Pair B){
 States states={0},next_buf={0};
 for(int i=0;i<pieces.n;i++){
   Piece pc=pieces.a[i];
   Pair l=cmp_pair(A,pc.l)>0?A:pc.l;
   Pair r=cmp_pair(B,pc.r)<0?B:pc.r;
   if(cmp_pair(l,r)<0){
     State st;st.ol=l;st.or_=r;st.eps=pc.eps;st.delta=pc.delta;st.parity=pc.parity;st.ret=1;
     if(pc.eps>0){st.cl=pair_add(l,pc.delta);st.cr=pair_add(r,pc.delta);}
     else{st.cl=pair_sub(pc.delta,r);st.cr=pair_sub(pc.delta,l);}
     states_push(&states,st);
   }
 }
 Pieces out={0};
 int64_t guard=0;
 while(states.n>0){
   if(++guard>20000000){fprintf(stderr,"first return guard\n");exit(1);}
   States next=next_buf;next.n=0;
   for(int i=0;i<states.n;i++){
     State st=states.a[i];
     // inside part
     Pair il=cmp_pair(st.cl,A)>0?st.cl:A;
     Pair ir=cmp_pair(st.cr,B)<0?st.cr:B;
     if(cmp_pair(il,ir)<0){
       State v=state_restrict(st,il,ir);
       Piece pc;pc.l=v.ol;pc.r=v.or_;pc.eps=v.eps;pc.delta=v.delta;pc.parity=v.parity;pc.ret=v.ret;pc.lval=pc.rval=0;
       pieces_push(&out,pc);
     }
     // outside parts: [cl, min(cr,A)] and [max(cl,B), cr]
     Pair segs[2][2];int nseg=0;
     Pair lr=cmp_pair(st.cr,A)<0?st.cr:A;
     if(cmp_pair(st.cl,lr)<0){segs[nseg][0]=st.cl;segs[nseg][1]=lr;nseg++;}
     Pair rl=cmp_pair(st.cl,B)>0?st.cl:B;
     if(cmp_pair(rl,st.cr)<0){segs[nseg][0]=rl;segs[nseg][1]=st.cr;nseg++;}
     for(int s=0;s<nseg;s++){
       State base=state_restrict(st,segs[s][0],segs[s][1]);
       for(int j=0;j<pieces.n;j++){
         Piece pc=pieces.a[j];
         Pair sl=cmp_pair(base.cl,pc.l)>0?base.cl:pc.l;
         Pair sr=cmp_pair(base.cr,pc.r)<0?base.cr:pc.r;
         if(cmp_pair(sl,sr)<0){
           State v=state_restrict(base,sl,sr);
           v.eps=pc.eps*base.eps;
           v.delta=pair_add(pc.eps>0?base.delta:pair_neg(base.delta),pc.delta);
           v.parity=base.parity^pc.parity;
           v.ret=base.ret+1;
           if(pc.eps>0){v.cl=pair_add(sl,pc.delta);v.cr=pair_add(sr,pc.delta);}
           else{v.cl=pair_sub(pc.delta,sr);v.cr=pair_sub(pc.delta,sl);}
           states_push(&next,v);
         }
       }
     }
   }
   next_buf=states;states=next;
 }
 free(states.a);free(next_buf.a);
 qsort(out.a,out.n,sizeof(Piece),cmp_piece);
 // merge adjacent identical pieces
 Pieces merged={0};
 for(int i=0;i<out.n;i++){
   if(merged.n>0){
     Piece*pr=&merged.a[merged.n-1];
     if(cmp_pair(pr->r,out.a[i].l)==0&&pr->eps==out.a[i].eps&&pr->parity==out.a[i].parity&&pr->ret==out.a[i].ret&&cmp_pair(pr->delta,out.a[i].delta)==0){
       pr->r=out.a[i].r;pr->rval=out.a[i].rval;continue;
     }
   }
   pieces_push(&merged,out.a[i]);
 }
 free(out.a);
 return merged;
}
// Rauzy induction until one piece; cur pieces partition [A,A+total]
static Piece rauzy_final(Pieces cur,Pair A,Pair*total_out){
 Pair total=*total_out;
 int64_t guard=0;
 while(cur.n>1){
   if(++guard>20000000){fprintf(stderr,"rauzy guard\n");exit(1);}
   int m=cur.n-1;
   Piece last=cur.a[m];
   Pair ld=pair_sub(last.r,last.l);
   // find last image piece
   int k=0;Pair bestr={0,0};int first=1;
   for(int i=0;i<cur.n;i++){
     Pair il,ir;piece_image(cur.a[i],&il,&ir);
     if(first||cmp_pair(bestr,ir)<0){bestr=ir;k=i;first=0;}
   }
   Piece pk=cur.a[k];
   Pair li=pair_sub(pk.r,pk.l);
   int cmp=cmp_pair(ld,li);
   Pieces nxt={0};
   if(cmp<0){
     // remove last domain piece; split pk
     total=pair_sub(total,ld);
     for(int i=0;i<m;i++){
       if(i!=k){pieces_push(&nxt,cur.a[i]);continue;}
       Piece mainpc=pk,extra=pk;
       if(pk.eps>0){
         mainpc.r=pair_sub(pk.r,ld);
         extra.l=pair_sub(pk.r,ld);
       }else{
         extra.r=pair_add(pk.l,ld);
         mainpc.l=pair_add(pk.l,ld);
       }
       extra.eps=last.eps*pk.eps;
       extra.delta=pair_add(last.eps>0?pk.delta:pair_neg(pk.delta),last.delta);
       extra.parity=pk.parity^last.parity;
       extra.ret=pk.ret+last.ret;
       if(pk.eps>0){pieces_push(&nxt,mainpc);pieces_push(&nxt,extra);}
       else{pieces_push(&nxt,extra);pieces_push(&nxt,mainpc);}
     }
   }else if(cmp>0){
     total=pair_sub(total,li);
     for(int i=0;i<=m;i++){
       Piece pc=cur.a[i];
       if(i==k){
         pc.eps=last.eps*pk.eps;
         pc.delta=pair_add(last.eps>0?pk.delta:pair_neg(pk.delta),last.delta);
         pc.parity=pk.parity^last.parity;
         pc.ret=pk.ret+last.ret;
       }else if(i==m){
         pc.r=pair_sub(pc.r,li);
       }
       pieces_push(&nxt,pc);
     }
   }else{
     total=pair_sub(total,ld);
     for(int i=0;i<m;i++){
       Piece pc=cur.a[i];
       if(i==k){
         pc.eps=last.eps*pk.eps;
         pc.delta=pair_add(last.eps>0?pk.delta:pair_neg(pk.delta),last.delta);
         pc.parity=pk.parity^last.parity;
         pc.ret=pk.ret+last.ret;
       }
       pieces_push(&nxt,pc);
     }
   }
   free(cur.a);cur=nxt;
 }
 Piece final=cur.a[0];
 free(cur.a);
 *total_out=total;
 (void)A;
 return final;
}

// ---- square c: finite permutation ----
static __int128 egcd128(__int128 a,__int128 b,__int128*x,__int128*y){
 if(b==0){*x=1;*y=0;return a;}
 __int128 x1,y1;__int128 g=egcd128(b,a%b,&x1,&y1);
 *x=y1;*y=x1-(a/b)*y1;return g;
}
static int cmp128(const void*x,const void*y){
 __int128 a=*(const __int128*)x,b=*(const __int128*)y;
 return (a>b)-(a<b);
}
static __int128 F_square(int a,int b,int c){
 int sqrtc=(int)llround(sqrt((double)c));
 int64_t L=lcm64(lcm64(a,b),sqrtc);
 int64_t dens[3]={a,b,sqrtc};
 int64_t thr[3];
 for(int i=0;i<3;i++)thr[i]=2*L/dens[i];
 int *P=malloc((size_t)L*sizeof(int));
 char *par=malloc((size_t)L);
 char *s1=malloc((size_t)L);
 char *s2=malloc((size_t)L);
 for(int64_t i=0;i<L;i++){
   int64_t X=2*i+1;int p=0;
   for(int step=0;step<3;step++){
     if(X<thr[step]){X=2*L-X;p^=1;}else X-=thr[step];
     if(step==0)s1[i]=(char)p;
     if(step==1)s2[i]=(char)p;
   }
   P[i]=(int)((X-1)/2);par[i]=(char)p;
 }
 char *seen=calloc((size_t)L,1);
 __int128 best=-1;
 // collect cycles once
 typedef struct{int*idx;int len;}Cycle;
 Cycle*cycles=NULL;int ncyc=0,cycap=0;
 for(int64_t i=0;i<L;i++)if(!seen[i]){
   int len=0;int64_t j=i;
   while(!seen[j]){seen[j]=1;len++;j=P[j];}
   int*idx=malloc((size_t)len*sizeof(int));
   j=i;for(int t=0;t<len;t++){idx[t]=(int)j;j=P[j];}
   if(ncyc>=cycap){cycap=cycap?cycap*2:16;cycles=realloc(cycles,cycap*sizeof(Cycle));}
   cycles[ncyc].idx=idx;cycles[ncyc].len=len;ncyc++;
 }
 for(int r=0;r<3;r++){
   __int128 *res=malloc(sizeof(__int128));res[0]=0;int nres=1;
   __int128 M=1;int ok=1;
   for(int ci=0;ci<ncyc&&ok;ci++){
     int ell=cycles[ci].len;int*idx=cycles[ci].idx;
     char *S=malloc((size_t)ell+1);
     S[0]=0;
     for(int j=0;j<ell;j++)S[j+1]=S[j]^par[idx[j]];
     int Pc=S[ell];
     int period=Pc?2*ell:ell;
     // pattern u_j=S_j xor s_r(idx[j])
     char *pat=malloc((size_t)ell);
     for(int j=0;j<ell;j++){
       int sr=(r==0)?0:(r==1?s1[idx[j]]:s2[idx[j]]);
       pat[j]=(char)(S[j]^sr);
     }
     // KMP
     int *pi=calloc((size_t)ell,sizeof(int));
     for(int i=1;i<ell;i++){int j=pi[i-1];while(j>0&&pat[i]!=pat[j])j=pi[j-1];if(pat[i]==pat[j])j++;pi[i]=j;}
     __int128 *allowed=NULL;int nall=0,allcap=0;
     int j=0;
     int textlen=period+ell-1;
     for(int i=0;i<textlen;i++){
       char ch=(char)(S[i%ell]^(((i/ell)&1)?Pc:0));
       while(j>0&&ch!=pat[j])j=pi[j-1];
       if(ch==pat[j])j++;
       if(j==ell){
         int t=i-ell+1;
         if(t<period){
           if(nall>=allcap){allcap=allcap?allcap*2:8;allowed=realloc(allowed,allcap*sizeof(__int128));}
           allowed[nall++]=(period-t)%period;
         }
         j=pi[j-1];
       }
     }
     free(S);free(pat);free(pi);
     if(nall==0){ok=0;free(allowed);break;}
     // merge res mod M with allowed mod period
     __int128 m=period;
     __int128 g=gcd128(M,m);
     __int128 Mred=M/g,mred=m/g;
     __int128 inv,tmp;egcd128(Mred%mred,mred,&inv,&tmp);
     inv%=mred;if(inv<0)inv+=mred;
     __int128 newM=M/g*m;
     __int128 *newres=NULL;int nnew=0,newcap=0;
     for(int x=0;x<nres;x++)for(int y=0;y<nall;y++){
       __int128 diff=allowed[y]-res[x];
       if(diff%g!=0)continue;
       __int128 t=(diff/g*inv)%mred;if(t<0)t+=mred;
       __int128 sol=res[x]+M*t;
       sol%=newM;if(sol<0)sol+=newM;
       if(nnew>=newcap){newcap=newcap?newcap*2:16;newres=realloc(newres,newcap*sizeof(__int128));}
       newres[nnew++]=sol;
     }
     free(allowed);free(res);res=NULL;
     if(nnew==0){ok=0;free(newres);break;}
     qsort(newres,nnew,sizeof(__int128),cmp128);
     int w=1;for(int x=1;x<nnew;x++)if(newres[x]!=newres[w-1])newres[w++]=newres[x];
     res=newres;nres=w;M=newM;
     if(nres>200000){fprintf(stderr,"CRT set blowup\n");exit(1);}
   }
   if(ok){
     for(int x=0;x<nres;x++){
       __int128 T=3*res[x]+r;
       if(T==0)T=3*M;
       if(best<0||T<best)best=T;
     }
   }
   free(res);
 }
 for(int ci=0;ci<ncyc;ci++)free(cycles[ci].idx);
 free(cycles);free(P);free(par);free(s1);free(s2);free(seen);
 return best;
}

static int nonuniform_count=0;
static __int128 decompose_F(int a,int b,int c){
 int sqrtc=(int)llround(sqrt((double)c));
 int is_square=(sqrtc*sqrtc==c);
 if(is_square)return F_square(a,b,c);
 Lglob=lcm64(a,b);cglob=c;
 invLglob=1.0L/(long double)Lglob;invSqrtCglob=1.0L/sqrtl((long double)cglob);
 Pair alpha={Lglob/a,0},beta={Lglob/b,0},gamma={0,1};
 Pair bp1=alpha,bp2=pair_add(alpha,beta),bp3=pair_add(bp2,gamma);
 Pair one={Lglob,0};
 Pieces pieces={0};
 // piece1 [0,alpha] eps-1 delta=1-beta-gamma parity1
 {Piece pc;pc.l=(Pair){0,0};pc.r=bp1;pc.eps=-1;pc.delta=pair_sub(pair_sub(one,beta),gamma);pc.parity=1;pc.ret=1;pc.lval=pc.rval=0;pieces_push(&pieces,pc);}
 // piece2 [alpha,alpha+beta] eps-1 delta=1+alpha-gamma
 {Piece pc;pc.l=bp1;pc.r=bp2;pc.eps=-1;pc.delta=pair_sub(pair_add(one,alpha),gamma);pc.parity=1;pc.ret=1;pc.lval=pc.rval=0;pieces_push(&pieces,pc);}
 // piece3 [alpha+beta,alpha+beta+gamma] eps-1 delta=1+alpha+beta
 {Piece pc;pc.l=bp2;pc.r=bp3;pc.eps=-1;pc.delta=pair_add(pair_add(one,alpha),beta);pc.parity=1;pc.ret=1;pc.lval=pc.rval=0;pieces_push(&pieces,pc);}
 // piece4 [bp3,1] eps+1 delta=-(alpha+beta+gamma)
 {Piece pc;pc.l=bp3;pc.r=one;pc.eps=1;pc.delta=pair_neg(bp3);pc.parity=0;pc.ret=1;pc.lval=pc.rval=0;pieces_push(&pieces,pc);}
 Intervals domain={0};
 {Interval v={(Pair){0,0},one,0,0};intervals_push(&domain,v);}
 __int128 lcm=1;
 int comp=0;
 while(domain.n>0){
   if(++comp>10000){fprintf(stderr,"too many components\n");exit(1);}
   Pair A=domain.a[0].l,B=domain.a[0].r;
   if(pair_val(pair_sub(B,A))<1e-18L){
     // drop negligible interval
     Intervals nd={0};
     for(int i=1;i<domain.n;i++)intervals_push(&nd,domain.a[i]);
     free(domain.a);domain=nd;continue;
   }
   Pieces fr=first_return_map(pieces,A,B);
   Pair total=pair_sub(B,A);
   Piece final=rauzy_final(fr,A,&total);
   // saturation of Z=[A,A+total]
   Intervals sat={0};
   Intervals cur={0};
   {Interval Z={A,pair_add(A,total),0,0};intervals_push(&sat,Z);intervals_push(&cur,Z);}
   char*p_seq=malloc((size_t)(final.ret>0?final.ret:1));
   int p_uniform=1;
   for(int64_t kk=0;kk<final.ret;kk++){
     if(cur.n==1&&cmp_pair(cur.a[0].r,bp3)<=0)p_seq[kk]=1;
     else if(cur.n==1&&cmp_pair(bp3,cur.a[0].l)<=0)p_seq[kk]=0;
     else{p_uniform=0;p_seq[kk]=0;}
     if(kk+1<final.ret){
       Intervals nxt={0};
       for(int i=0;i<cur.n;i++)apply_map_interval(pieces,cur.a[i].l,cur.a[i].r,&nxt);
       if(nxt.n<=1){free(cur.a);cur=nxt;}
       else{Intervals mc=merge_union(nxt);free(nxt.a);free(cur.a);cur=mc;}
       for(int i=0;i<cur.n;i++)intervals_push(&sat,cur.a[i]);
     }
   }
   free(cur.a);
   int64_t period=(final.eps>0&&final.parity==0)?final.ret:2*final.ret;
   int64_t dcomp=period;
   if(p_uniform){
     int64_t n=final.ret;
     int*pi=calloc((size_t)(n>0?n:1),sizeof(int));
     for(int64_t i=1;i<n;i++){int j=pi[i-1];while(j>0&&p_seq[i]!=p_seq[j])j=pi[j-1];if(p_seq[i]==p_seq[j])j++;pi[i]=j;}
     int64_t d0=n>0?n-pi[n-1]:1;
     if(n%d0!=0)d0=n;
     int window=0;for(int64_t i=0;i<d0;i++)window^=p_seq[i];
     dcomp=window?2*d0:d0;
     free(pi);
   }else nonuniform_count++;
   free(p_seq);
   lcm=lcm/gcd128(lcm,dcomp)*dcomp;
   Intervals sat_merged=merge_union(sat);free(sat.a);
   Intervals nd=subtract_union(domain,sat_merged);
   free(sat_merged.a);free(domain.a);domain=nd;
 }
 free(domain.a);free(pieces.a);
 return 3*lcm;
}

static char result_buf[64];
static const char* format128(__int128 x){
 char rev[64];int rn=0,m=0;
 if(x==0)rev[rn++]='0';
 while(x>0){rev[rn++]='0'+(int)(x%10);x/=10;}
 while(rn>0)result_buf[m++]=rev[--rn];
 result_buf[m]=0;
 return result_buf;
}
const char* cake_F(int a,int b,int c){return format128(decompose_F(a,b,c));}
const char* cake_sum(int n){
 __int128 total=0;
 for(int a=9;a<=n;a++)for(int b=a+1;b<=n;b++)for(int c=b+1;c<=n;c++)
   total+=decompose_F(a,b,c);
 return format128(total);
}

"""


def _load():
    tmp = Path(tempfile.mkdtemp(prefix="euler566_"))
    src = tmp / "cake.c"
    lib_path = tmp / "cake.so"
    src.write_text(C_SOURCE)
    subprocess.run(
        ["cc", "-O3", "-shared", "-fPIC", str(src), "-o", str(lib_path), "-lm"],
        check=True,
    )
    lib = ctypes.CDLL(str(lib_path))
    lib.cake_sum.argtypes = [ctypes.c_int]
    lib.cake_sum.restype = ctypes.c_char_p
    lib.cake_F.argtypes = [ctypes.c_int, ctypes.c_int, ctypes.c_int]
    lib.cake_F.restype = ctypes.c_char_p
    return lib


def solve(n=53):
    return int(_load().cake_sum(n).decode())


if __name__ == "__main__":
    print(solve())
