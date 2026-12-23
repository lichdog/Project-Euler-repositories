"""Problem 674: Solving I-equations from the given expressions.
https://projecteuler.net/problem=674
Approach: I(x, y) = (1+x+y)^2 + y - x is injective, so an equation between
two expressions is a first-order unification problem: I-nodes decompose
into their children, variables are substituted, and an occurs-check cycle
means no solution (value 0).  Otherwise free variables take their least
value 0 and the root value is computed modulo 10^9.  Expressions are
hash-consed into a shared DAG in Python; a compiled helper unifies every
pair with union-find and evaluates the result.
"""
import os
import re
import subprocess
import tempfile

C_CODE = r"""
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
const int MOD = 1000000000;
int N, R;
vector<int> kind, left_child, right_child, roots;
vector<int> parent_, comp_size, class_i, memo;
vector<char> state;
bool cycle_found;

int find_root(int x){
    int root = x;
    while(parent_[root] != root) root = parent_[root];
    while(parent_[x] != root){
        int next = parent_[x];
        parent_[x] = root;
        x = next;
    }
    return root;
}

int value_of(int rep){
    if(memo[rep] != -1) return memo[rep];
    if(state[rep] == 1){
        cycle_found = true;
        return 0;
    }
    state[rep] = 1;
    int node = class_i[rep];
    ll result = 0;
    if(node != -1){
        ll x = value_of(find_root(left_child[node]));
        ll y = value_of(find_root(right_child[node]));
        ll s = 1 + x + y;
        result = (s * s + y - x) % MOD;
        if(result < 0) result += MOD;
    }
    state[rep] = 2;
    memo[rep] = (int)result;
    return (int)result;
}

int pair_value(int root_a, int root_b){
    iota(parent_.begin(), parent_.end(), 0);
    fill(comp_size.begin(), comp_size.end(), 1);
    for(int i = 0; i < N; i++) class_i[i] = kind[i] == 1 ? i : -1;
    vector<pair<int,int>> stack;
    stack.push_back({root_a, root_b});
    while(!stack.empty()){
        auto [x, y] = stack.back();
        stack.pop_back();
        int rx = find_root(x), ry = find_root(y);
        if(rx == ry) continue;
        if(comp_size[rx] < comp_size[ry]) swap(rx, ry);
        parent_[ry] = rx;
        comp_size[rx] += comp_size[ry];
        int ix = class_i[rx], iy = class_i[ry];
        if(ix != -1 && iy != -1){
            stack.push_back({left_child[ix], left_child[iy]});
            stack.push_back({right_child[ix], right_child[iy]});
            class_i[rx] = ix;
        }else{
            class_i[rx] = ix != -1 ? ix : iy;
        }
    }
    fill(memo.begin(), memo.end(), -1);
    fill(state.begin(), state.end(), 0);
    cycle_found = false;
    int value = value_of(find_root(root_a));
    return cycle_found ? 0 : value;
}

int main(){
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    if(!(cin >> N >> R)) return 0;
    kind.resize(N); left_child.resize(N); right_child.resize(N);
    for(int i = 0; i < N; i++) cin >> kind[i] >> left_child[i] >> right_child[i];
    roots.resize(R);
    for(int i = 0; i < R; i++) cin >> roots[i];
    parent_.resize(N); comp_size.resize(N); class_i.resize(N);
    memo.resize(N); state.resize(N);
    ll total = 0;
    for(int i = 0; i < R; i++)
        for(int j = i + 1; j < R; j++)
            total += pair_value(roots[i], roots[j]);
    printf("%lld\n", total % MOD);
    return 0;
}
"""


def _parse(lines):
    nodes = []
    node_ids = {}
    roots = []

    def intern(key):
        if key not in node_ids:
            node_ids[key] = len(nodes)
            nodes.append(key)
        return node_ids[key]

    for line in lines:
        tokens = re.findall(r"[A-Za-z]+|[()]", line)
        position = 0

        def parse_expression():
            nonlocal position
            token = tokens[position]
            position += 1
            if token == "I":
                assert tokens[position] == "("
                position += 1
                left = parse_expression()
                right = parse_expression()
                assert tokens[position] == ")"
                position += 1
                return intern((1, left, right))
            return intern((0, token))

        roots.append(parse_expression())
    node_rows = []
    for node in nodes:
        if node[0] == 1:
            node_rows.append((1, node[1], node[2]))
        else:
            node_rows.append((0, -1, -1))
    return node_rows, roots


def solve(lines=None):
    if lines is None:
        path = os.path.join(
            os.path.dirname(os.path.abspath(__file__)),
            "data",
            "0674_i_expressions.txt",
        )
        with open(path) as handle:
            lines = [line.strip() for line in handle if line.strip()]
    nodes, roots = _parse(lines)
    payload = [f"{len(nodes)} {len(roots)}"]
    payload += [f"{kind} {left} {right}" for kind, left, right in nodes]
    payload += [" ".join(map(str, roots))]
    with tempfile.TemporaryDirectory() as tmp:
        source = os.path.join(tmp, "unify.cpp")
        binary = os.path.join(tmp, "unify")
        with open(source, "w") as handle:
            handle.write(C_CODE)
        subprocess.run(
            ["g++", "-O3", "-march=native", "-o", binary, source], check=True
        )
        output = subprocess.check_output(
            [binary], input="\n".join(payload), text=True
        )
    return int(output)


if __name__ == "__main__":
    print(solve())
