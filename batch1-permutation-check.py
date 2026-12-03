"""Exact finite checks for batch1-permutations.md. Python standard library."""

from functools import cache
from math import comb, factorial, prod


def packing_count(pattern, overlap, windows):
    """Count assignments of successive ranks respecting every prescribed window."""
    size = len(pattern)
    stride = size - overlap
    length = size + (windows - 1) * stride
    predecessors = [0] * length
    ordered_positions = sorted(range(size), key=pattern.__getitem__)
    for window in range(windows):
        start = window * stride
        for lower, upper in zip(ordered_positions, ordered_positions[1:]):
            predecessors[start + upper] |= 1 << (start + lower)

    full = (1 << length) - 1

    @cache
    def extensions(taken):
        if taken == full:
            return 1
        count = 0
        for position, required in enumerate(predecessors):
            bit = 1 << position
            if not (taken & bit) and required & taken == required:
                count += extensions(taken | bit)
        return count

    return extensions(0)


def make_pattern(size, prefix, suffix):
    endpoints = set(prefix + suffix)
    assert len(endpoints) == len(prefix) + len(suffix)
    middle = [rank for rank in range(1, size + 1) if rank not in endpoints]
    return prefix + middle + suffix


def strict_family_check(m, extra):
    size = 2 * m + extra
    suggested = make_pattern(size, list(range(1, 2*m, 2)), list(range(2, 2*m+1, 2)))
    if extra == 1:
        pad = m - 4
        base_prefix, base_suffix = [1, 3, 4, 8], [2, 5, 6, 9]
        expected = 30 * 2**pad
    else:
        pad = m - 3
        base_prefix, base_suffix = [1, 3, 4], [2, 5, 6]
        expected = 3 * 2**pad * comb(2*extra + 2, extra)
    prefix = list(range(1, 2*pad, 2)) + [2*pad + x for x in base_prefix]
    suffix = list(range(2, 2*pad+1, 2)) + [2*pad + x for x in base_suffix]
    alternative = make_pattern(size, prefix, suffix)
    actual = packing_count(alternative, m, 2)
    baseline = packing_count(suggested, m, 2)
    assert actual == expected and actual > baseline
    assert baseline == 2**(m-1) * comb(2*extra + 1, extra)
    return actual, baseline


def layer_check(windows, block_size, blocks, remainder, extra):
    m = block_size * blocks + remainder
    allocation = "PS" * remainder + ("P"*block_size + "S"*block_size) * blocks
    prefix = [rank for rank, group in enumerate(allocation, 1) if group == "P"]
    suffix = [rank for rank, group in enumerate(allocation, 1) if group == "S"]
    pattern = make_pattern(2*m + extra, prefix, suffix)
    actual = packing_count(pattern, m, windows)

    # Interleave the h-element blocks in each layer. Treat the remaining
    # elements in one fixed admissible order, exactly as in the proof.
    layer_widths = {}
    for group in range(windows + 1):
        for block in range(1, blocks + 1):
            layer = group + 2*block
            layer_widths[layer] = layer_widths.get(layer, 0) + 1
    lower = prod(factorial(d*block_size) // factorial(block_size)**d
                 for d in layer_widths.values())
    n = windows + 1
    even, odd = (n+1)//2, n//2
    upper = (even**even * odd**odd)**m
    upper *= factorial(n*m + windows*extra) // factorial(n*m)
    assert lower <= actual <= upper, (pattern, windows, lower, actual, upper)


if __name__ == "__main__":
    # The previously published counterexample has equality K = 2m.
    assert packing_count([1, 3, 4, 7, 2, 5, 6, 8], 4, 2) == 9
    assert packing_count([1, 3, 5, 7, 2, 4, 6, 8], 4, 2) == 8

    print("K=8, m=3, j=2 (competitor, proposed):", strict_family_check(3, 2))
    print("K=9, m=4, j=2 (competitor, proposed):", strict_family_check(4, 1))
    cases = [(m, extra) for m in range(3, 8) for extra in range(2, 6)]
    cases += [(m, 1) for m in range(4, 8)]
    for m, extra in cases:
        strict_family_check(m, extra)
    print(f"{len(cases)} strict-overlap parameter pairs checked.")

    checks = 0
    for windows in range(2, 6):
        for h in (1, 2, 3):
            for remainder in range(min(h, 2)):
                for extra in (0, 1):
                    layer_check(windows, h, 2, remainder, extra)
                    checks += 1
    print(f"{checks} layer-construction parameter tuples checked.")
