"""Problem 665: Proportionate Nim losing positions with a + b <= 10^7.
https://projecteuler.net/problem=665
Approach: Losing pairs are built greedily: a is the smallest unused
coordinate, and b is the smallest larger unused coordinate whose
difference b-a is new and whose values 2a-b and 2b-a have not occurred
before (in either role).  Searching for b is done with rotated bitsets
for the four conditions, so each block of 512 candidates is tested with
a handful of vector ANDs; a compiled helper generates all pairs.
"""
import os
import subprocess
import tempfile

C_CODE = r'''
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
#ifdef __AVX512BW__
#include <immintrin.h>
#endif

struct RotBits{
    int offset;      /* stored position = logical index + offset */
    int nbytes;
    uint8_t* data[8];
    RotBits(int lo,int hi){ /* logical indices [lo,hi) */
        offset=-lo;
        int nbits=hi-lo+16;
        nbytes=(nbits+7)/8+64;
        for(int r=0;r<8;r++){
            data[r]=(uint8_t*)aligned_alloc(64,((nbytes+63)/64)*64);
            memset(data[r],0xFF,nbytes);
        }
    }
    void clear_bit(int idx){
        int p=idx+offset;
        for(int r=0;r<8;r++){
            int q=p+r;
            data[r][q>>3] &= (uint8_t)~(1u<<(q&7));
        }
    }
    bool test_bit(int idx) const{
        int p=idx+offset;
        return (data[0][p>>3]>>(p&7))&1u;
    }
    /* Pointer to bytes whose bits are logical indices B0+shift, B0+shift+1, ... */
    const uint8_t* ptr_for(int B0,int shift) const{
        int s=shift+offset;
        int r=((-(s))%8+8)%8;
        int byte_off=(B0+s+r)/8;
        return data[r]+byte_off;
    }
};

int main(int argc,char**argv){
    ll M=atoll(argv[1]);            /* sum a+b over pairs with a+b<=M */
    ll a_limit=M/2;                  /* a<M/2 for counted pairs */
    /* Bitsets sized with generous margins; bounds asserted during run. */
    RotBits ab(-1000000, 22000000);
    RotBits uu(-6000000, 22000000);
    RotBits rev(-11000000, 22000000);
    RotBits vwpar[2]={RotBits(-3000000,22000000),RotBits(-3000000,22000000)};
    auto clear_vw=[&](ll z){
        rev.clear_bit((int)(-z));
        if(z>=0) vwpar[z&1].clear_bit((int)(z/2));
    };
    /* initial pair (0,0) */
    ab.clear_bit(0);
    uu.clear_bit(0);
    clear_vw(0);
    ll total=0;
    ll pairs=0;
    ll umin=1;
    ll neg_count=0, neg_max=0;
    ll scanned_blocks=0;
    for(ll a=1;a<a_limit;a++){
        if(!ab.test_bit((int)a)) continue;
        while(!uu.test_bit((int)umin)) umin++;
        ll start_b=a+umin;
        ll B0=(start_b/512)*512;
        const uint8_t* p_ab=ab.ptr_for((int)B0,0);
        const uint8_t* p_uu=uu.ptr_for((int)B0,(int)(-a));
        const uint8_t* p_rev=rev.ptr_for((int)B0,(int)(-2*a));
        int par=(int)(a&1);
        /* vwpar index = b-(a+par)/2, shift=-(a+par)/2 */
        const uint8_t* p_vw=vwpar[par].ptr_for((int)B0,(int)(-(a+par)/2));
        ll b_found=-1;
        bool first_block=true;
        bool skip_ok=(neg_count==neg_max);
        for(;;B0+=512,p_ab+=64,p_uu+=64,p_rev+=64,p_vw+=64){
            if(skip_ok && B0>2*a && B0+511<=2*a+neg_max){
                first_block=false;
                continue;
            }
            scanned_blocks++;
#ifdef __AVX512BW__
            __m512i v=_mm512_loadu_si512(p_ab);
            v=_mm512_and_si512(v,_mm512_loadu_si512(p_uu));
            v=_mm512_and_si512(v,_mm512_loadu_si512(p_rev));
            v=_mm512_and_si512(v,_mm512_loadu_si512(p_vw));
            if(first_block){
                int bit=(int)(start_b-B0);
                alignas(64) uint64_t mask[8]={0,0,0,0,0,0,0,0};
                for(int w=bit/64;w<8;w++) mask[w]=~0ULL;
                mask[bit/64] &= (~0ULL<<(bit%64));
                v=_mm512_and_si512(v,_mm512_load_si512(mask));
            }
            if(_mm512_test_epi64_mask(v,v)){
                alignas(64) uint64_t words[8];
                _mm512_store_si512(words,v);
                for(int w=0;w<8;w++) if(words[w]){
                    b_found=B0+w*64+__builtin_ctzll(words[w]);
                    break;
                }
                break;
            }
#else
            for(int w=0;w<8;w++){
                uint64_t word;
                memcpy(&word,p_ab+w*8,8);
                uint64_t x; memcpy(&x,p_uu+w*8,8); word&=x;
                memcpy(&x,p_rev+w*8,8); word&=x;
                memcpy(&x,p_vw+w*8,8); word&=x;
                if(first_block){
                    int bit=(int)(start_b-B0);
                    if(w<bit/64) word=0;
                    else if(w==bit/64) word&=(~0ULL<<(bit%64));
                }
                if(word){ b_found=B0+w*64+__builtin_ctzll(word); break; }
            }
            if(b_found>=0) break;
#endif
            first_block=false;
            if(B0>21000000){ fprintf(stderr,"b search overflow a=%lld\n",a); return 1; }
        }
        ll b=b_found;
        if(b<=a || b>=21000000){ fprintf(stderr,"bad b a=%lld b=%lld\n",a,b); return 1; }
        /* scalar validation of the four conditions */
        if(!ab.test_bit((int)b) || !uu.test_bit((int)(b-a)) ||
           !rev.test_bit((int)(b-2*a)) ||
           !vwpar[a&1].test_bit((int)(b-(a+(a&1))/2))){
            fprintf(stderr,"validation failed a=%lld b=%lld\n",a,b); return 1;
        }
        ab.clear_bit((int)a);
        ab.clear_bit((int)b);
        uu.clear_bit((int)(b-a));
        ll v=2*a-b, w=2*b-a;
        clear_vw(v);
        clear_vw(w);
        if(v<0){ neg_count++; neg_max=max(neg_max,-v); }
        pairs++;
        if(a+b<=M) total+=a+b;
    }
    printf("%lld\n",total);
    return 0;
}

'''


def solve(limit=10_000_000):
    with tempfile.TemporaryDirectory() as tmp:
        source = os.path.join(tmp, "nim.cpp")
        binary = os.path.join(tmp, "nim")
        with open(source, "w") as handle:
            handle.write(C_CODE)
        subprocess.run(
            ["g++", "-O3", "-march=native", "-o", binary, source], check=True
        )
        output = subprocess.check_output([binary, str(limit)], text=True)
    return int(output)


if __name__ == "__main__":
    print(solve())
