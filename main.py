import os

def main():
    names = os.listdir("/input")
    name = names[0]
    with open("/input/" + name, "rb") as f:
        data = f.read().split()
    nums = list(map(int, data))
    n = nums[0]
    m = nums[1] if len(nums) > 1 else 0
    # edges as (w, u, v) triples, sliced straight from the flat int list
    edges = [(nums[i + 2], nums[i], nums[i + 1])
             for i in range(2, 2 + 3 * m, 3)]
    edges.sort()
    parent = list(range(n))
    size = [1] * n
    par = parent
    sz = size
    total = 0
    taken = 0
    need = n - 1
    for w, u, v in edges:
        while par[u] != u:
            par[u] = par[par[u]]
            u = par[u]
        ru = u
        while par[v] != v:
            par[v] = par[par[v]]
            v = par[v]
        rv = v
        if ru != rv:
            if sz[ru] < sz[rv]:
                ru, rv = rv, ru
            par[rv] = ru
            sz[ru] += sz[rv]
            total += w
            taken += 1
            if taken == need:
                break
    if taken == need:
        ans = str(total)
    else:
        ans = "-1"
    out = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open("/output/" + out, "w") as f:
        f.write(ans + "\n")

main()
