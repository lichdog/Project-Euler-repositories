"""Problem 438: Sum of coefficient absolute values over integer polynomials whose roots lie in [i, i+1) for i = 1..7.
https://projecteuler.net/problem=438
Approach: Put v_k = (-1)^k P(k) for k = 1..8.  Valid polynomials are exactly the integer points with v_k >= 0, v_8 > 0, sum binom(7,k-1) v_k = 5040, the forward-difference congruences for integer coefficients, and (-1)^(7-k) P'(k) > 0 whenever v_k = 0 for k <= 7 (the derivative condition makes an endpoint root simple and forces exactly one root in each interval).  Enumerate the heavy variables v_3..v_6; the light variables v_1,v_2,v_7,v_8 are summed through a precomputed DP table over remaining weight and congruence residue, with boundary points (some v_k = 0) enumerated explicitly from short triple lists and filtered by the derivative conditions.  The tight loops are compiled at runtime.
"""
import ctypes
import subprocess
import tempfile
from pathlib import Path

C_SOURCE = r"""
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int64_t dp_count[5042][720];
static int64_t dp_obj[5042][720];

typedef struct { int16_t smin; int16_t C; int16_t delta; uint8_t t; uint8_t u; int32_t cost; } Triple;
static int cmp_triple(const void *pa,const void *pb){
 const Triple *a=pa,*b=pb;
 if(a->delta!=b->delta)return a->delta-b->delta;
 return a->smin-b->smin;
}
static Triple *build_list(int mode,int *offsets,int *out_n){
 Triple *arr=malloc(sizeof(Triple)*200000);
 int n=0;
 for(int u=0;u<=42;u++)for(int t=0;t<=30;t++)for(int C=0;C<=720;C++){
  if(mode==1 && u!=0)continue;
  if(mode==2 && t!=0)continue;
  if(mode==3 && C!=0)continue;
  int smin=120*u+168*t+7*C;
  if(smin>=5040)continue;
  arr[n].smin=smin;arr[n].C=C;arr[n].delta=(C+120*u+144*t)%720;arr[n].t=t;arr[n].u=u;arr[n].cost=3360*u+2688*t+7*C;n++;
 }
 qsort(arr,n,sizeof(Triple),cmp_triple);
 for(int d=0;d<=720;d++)offsets[d]=n;
 int cur=-1;
 for(int i=0;i<n;i++){ if(arr[i].delta!=cur){cur=arr[i].delta;offsets[cur]=i;} }
 // fill gaps: offsets[d]=first index with delta>=d
 int next=n;
 for(int d=719;d>=0;d--){ if(offsets[d]==n)offsets[d]=next; else next=offsets[d]; }
 offsets[720]=n;
 *out_n=n;
 return arr;
}
static inline int mod_pos(int x,int m){int r=x%m;return r<0?r+m:r;}

int64_t pe438_solve(){
 // DP table
 for(int u=0;u<=42;u++)for(int t=0;t<=30;t++)for(int C=0;C<=720;C++){
  int smin=120*u+168*t+7*C;
  if(smin>=5040)continue;
  int delta=(C+120*u+144*t)%720;
  dp_count[smin+1][delta]++;
  dp_obj[smin+1][delta]+=3360*u+2688*t+7*C;
 }
 for(int s=1;s<=5040;s++)for(int d=0;d<720;d++){dp_count[s][d]+=dp_count[s-1][d];dp_obj[s][d]+=dp_obj[s-1][d];}
 int off_gen[721],off_a0[721],off_b0[721],off_c0[721];int n;
 Triple *gen=build_list(0,off_gen,&n);
 Triple *a0list=build_list(1,off_a0,&n);
 Triple *b0list=build_list(2,off_b0,&n);
 Triple *c0list=build_list(3,off_c0,&n);
 int64_t closure_count=0,closure_obj=0,interior_count=0,interior_obj=0,bvalid_count=0,bvalid_obj=0;
 #pragma omp parallel for collapse(2) schedule(dynamic,1) reduction(+:closure_count,closure_obj,interior_count,interior_obj,bvalid_count,bvalid_obj)
 for(int v4=0;v4<=144;v4++){
  for(int v5=0;v5<=144;v5++){
   if(v4+v5>144)continue;
   int rem45=5040-35*(v4+v5);
   int v3max=rem45/21;
   for(int v3=0;v3<=v3max;v3++){
    int rem3=rem45-21*v3;
    int v6max=rem3/21;
    int a2=v3&1;
    int a3=mod_pos(-(3*v3+v4),6);
    int a4=mod_pos(-(6*v3+4*v4+v5),24);
    int a5base=mod_pos(-(10*v3+10*v4+5*v5),120);
    int a6base=mod_pos(-(15*v3+20*v4+15*v5),720);
    int heavy_obj_base=378*v3+504*v4+420*v5;
    for(int v6=0;v6<=v6max;v6++){
     int R=rem3-21*v6;
     if(R<=0)continue;
     int a5=a5base-v6; a5%=120; if(a5<0)a5+=120;
     int a6=a6base-6*v6; a6%=720; if(a6<0)a6+=720;
     int b0=a5-a4; b0%=24; if(b0<0)b0+=24;
     int d53=a5-a3;
     if(d53&1)continue;
     if(b0%3!=mod_pos(d53/2,3))continue;
     if((b0&1)!=((a5-a2)&1))continue;
     int a0=mod_pos(a5-5*b0,120);
     int delta=mod_pos(a6-a0-6*b0,720);
     int S=R-a0-7*b0;
     if(S<=0)continue;
     int heavy_obj=heavy_obj_base+216*v6;
     int64_t base_obj=(int64_t)heavy_obj+8*R+28*a0+112*b0-1;
     int heavy_zero=(v3==0||v4==0||v5==0||v6==0);
     // derivative heavy parts D2..D7
     int dh2=1260*v3+1050*v4+700*v5+315*v6;
     int dh7=-315*v3-700*v4-1050*v5-1260*v6;
     if(!heavy_zero){
      int64_t cnt=dp_count[S][delta];
      if(cnt==0)continue;
      int64_t obj=cnt*base_obj+dp_obj[S][delta];
      closure_count+=cnt;closure_obj+=obj;
      int64_t bc=0,bo=0,vc=0,vo=0;
      if(a0==0){
       for(int i=off_a0[delta];i<off_a0[delta+1];i++){
        Triple *tr=&a0list[i]; if(tr->smin>=S)break;
        int B=b0+24*tr->t; int C=tr->C; int D=S-tr->smin;
        int64_t o=base_obj+tr->cost; bc++;bo+=o;
        int ok=1;
        if(B==0 && (-60*0+609*B+dh2+84*C+10*D)<=0)ok=0;
        if(C==0 && (-10*0-84*B+dh7-609*C+60*D)<=0)ok=0;
        if(ok){vc++;vo+=o;}
       }
      }
      if(b0==0){
       for(int i=off_b0[delta];i<off_b0[delta+1];i++){
        Triple *tr=&b0list[i]; if(tr->smin>=S)break;
        int A=a0+120*tr->u; if(A==0)continue;
        int C=tr->C; int D=S-tr->smin;
        int64_t o=base_obj+tr->cost; bc++;bo+=o;
        int ok=1;
        if((-60*A+dh2+84*C+10*D)<=0)ok=0;
        if(C==0 && (-10*A+dh7-609*C+60*D)<=0)ok=0;
        if(ok){vc++;vo+=o;}
       }
      }
      // C=0, A>0,B>0
      for(int i=off_c0[delta];i<off_c0[delta+1];i++){
       Triple *tr=&c0list[i]; if(tr->smin>=S)break;
       int A=a0+120*tr->u; int B=b0+24*tr->t;
       if(A==0||B==0)continue;
       int D=S-tr->smin;
       int64_t o=base_obj+tr->cost; bc++;bo+=o;
       if((-10*A-84*B+dh7+60*D)>0){vc++;vo+=o;}
      }
      interior_count+=cnt-bc;interior_obj+=obj-bo;
      bvalid_count+=vc;bvalid_obj+=vo;
     }else{
      int dh3=329*v3+700*v4+350*v5+140*v6;
      int dh4=-252*v3+105*v4+420*v5+126*v6;
      int dh5=-126*v3-420*v4-105*v5+252*v6;
      int dh6=-140*v3-350*v4-700*v5-329*v6;
      for(int i=off_gen[delta];i<off_gen[delta+1];i++){
       Triple *tr=&gen[i]; if(tr->smin>=S)break;
       int A=a0+120*tr->u; int B=b0+24*tr->t; int C=tr->C; int D=S-tr->smin;
       int64_t o=base_obj+tr->cost;
       closure_count++;closure_obj+=o;
       int ok=1;
       if(B==0 && (-60*A+609*B+dh2+84*C+10*D)<=0)ok=0;
       if(ok && v3==0 && (-10*A-140*B+dh3+35*C+4*D)<=0)ok=0;
       if(ok && v4==0 && (-4*A-42*B+dh4+28*C+3*D)<=0)ok=0;
       if(ok && v5==0 && (-3*A-28*B+dh5+42*C+4*D)<=0)ok=0;
       if(ok && v6==0 && (-4*A-35*B+dh6+140*C+10*D)<=0)ok=0;
       if(ok && C==0 && (-10*A-84*B+dh7-609*C+60*D)<=0)ok=0;
       if(ok){bvalid_count++;bvalid_obj+=o;}
      }
     }
    }
   }
  }
 }




 free(gen);free(a0list);free(b0list);free(c0list);
 return interior_obj+bvalid_obj;
}
"""


def _load_library():
    tmp = tempfile.mkdtemp(prefix="pe438_")
    source = Path(tmp) / "pe438.c"
    library = Path(tmp) / "pe438.so"
    source.write_text(C_SOURCE)
    subprocess.run(
        ["cc", "-O3", "-fopenmp", "-shared", "-fPIC", str(source), "-o", str(library)],
        check=True,
    )
    lib = ctypes.CDLL(str(library))
    lib.pe438_solve.argtypes = []
    lib.pe438_solve.restype = ctypes.c_int64
    return lib


def solve():
    lib = _load_library()
    return lib.pe438_solve()


if __name__ == "__main__":
    print(solve())
