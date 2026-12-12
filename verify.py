"""Exact finite checks for the Chi–Wang Conjecture 1.4 note."""
from itertools import combinations, permutations


def family(n, accepts):
    return frozenset(x for x in range(1 << n) if accepts(x))


def example(n):
    return family(n, lambda x: 2 * x.bit_count() + (x & 7).bit_count() >= n + 2)


def candidates(n):
    m, c = divmod(n, 2)
    for k in range(m + 1):
        a = (1 << (2 * m - k * c - 1)) - 1
        yield f"H^{k}", family(
            n, lambda x: k * x.bit_count() + (x & a).bit_count() >= m * (k + 1)
        )
    b = (1 << (1 - c)) - 1
    yield "P", family(n, lambda x: x.bit_count() + (x & b).bit_count() >= m + 1)


def layer_signature(f, n):
    layer = [x for x in f if x.bit_count() == n // 2]
    union, common = 0, (1 << n) - 1
    for x in layer:
        union |= x
        common &= x
    degrees = sorted(sum(bool(x & (1 << i)) for x in layer) for i in range(n))
    return len(layer), union.bit_count(), common.bit_count() if layer else 0, degrees


def permute(f, p):
    return frozenset(
        sum(1 << j for i, j in enumerate(p) if x & (1 << i))
        for x in f
    )


def check(n):
    g = example(n)
    full = (1 << n) - 1
    assert len(g) == 1 << (n - 1)
    assert all(a & b for a, b in combinations(g, 2))
    assert all((x in g) != ((full ^ x) in g) for x in range(full + 1))
    sig = layer_signature(g, n)
    for label, f in candidates(n):
        assert layer_signature(f, n) != sig, (n, label)
        if n == 6:
            assert all(permute(f, p) != g for p in permutations(range(n))), label
        if label == "P":
            assert len(f) == len(g)
    return sig


if __name__ == "__main__":
    for n in (6, 9):
        print(f"n={n}: size={1 << (n - 1)}, layer signature={check(n)}")
    assert dict(candidates(7))["H^2"] == example(7)
    print("n=7: boundary control equals H^2")
    print("All finite checks passed.")
