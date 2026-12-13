#!/usr/bin/env python3
"""Exact companion checks for the Wilson transfer paper.

Integers index finite sets. Every rational operation uses Fraction. The
logarithmic endpoint is represented by its exact exponential coordinate
and enclosed independently by a rational series with a proved tail.
These controls do not integrate SU(k) or replace the Lean theorems.
"""
from __future__ import annotations

import ast
from fractions import Fraction as Q
from itertools import combinations, product
from math import prod
from pathlib import Path


def require(condition, label):
    """Keep certificates live even under python -O."""
    if not condition:
        raise AssertionError(label)


def audit(source):
    """Count inexact literals, true divisions (including augmented), conversions."""
    nodes = tuple(ast.walk(ast.parse(source)))
    literals = sum(isinstance(t, ast.Constant) and
                   type(t.value).__name__ in {"float", "complex"} for t in nodes)
    divisions = sum(isinstance(t, ast.Div) for t in nodes)
    calls = sum(isinstance(t, ast.Call) and
                (getattr(t.func, "id", None) in {"float", "complex"} or
                 getattr(t.func, "attr", None) in {"float", "complex", "from_float"})
                for t in nodes)
    return literals, divisions, calls


def load_bound(d):
    require(type(d) is int and d > 0, "positive dimension")
    slots, max_support = 4, 4
    return 1 + slots * d * max_support


def window(L):
    """Return exp(4 beta_star) and the coefficient of log in beta_star."""
    require(type(L) is int and L > 0, "positive load")
    return 1 + Q(1, 8 * L), Q(1, 4)


def rate(L, z):
    require(type(L) is int and L > 0 and type(z) is Q and z >= 1, "rate domain")
    return 4 * L * (z - 1)


def log_bounds(z, terms):
    """For z>1 put t=(z-1)/(z+1). Bound log(z)=2 atanh(t).
    In the tail replace each odd denominator by the first omitted one,
    leaving an upper geometric series with common ratio t squared.
    """
    require(type(z) is Q and z > 1 and type(terms) is int and terms > 0, "log domain")
    t = Q(z - 1, z + 1)
    lo = 2 * sum(Q(t ** (2 * j + 1), 2 * j + 1) for j in range(terms))
    tail = Q(2 * t ** (2 * terms + 1), (2 * terms + 1) * (1 - t * t))
    return lo, lo + tail


def endpoint_certificate():
    L = load_bound(3)
    z, factor = window(L)
    require((L, 4 * L, 8 * L) == (49, 196, 392), "incidence constants")
    # The score sum changes by at most two per incident label. Squaring
    # the Perron comparison doubles its exponent for the slice density.
    change = (1 - (-1)) * L
    require((change, 2 * change) == (98, 196), "local comparison exponents")
    shifted = [2 + s + t for s, t in product((-1, 1), repeat=2)]
    require((min(shifted), max(shifted)) == (0, 4), "two-copy log shift")
    require((z, factor) == (Q(393, 392), Q(1, 4)), "endpoint")
    require(4 * factor == 1 and rate(L, z) == Q(1, 2), "inclusive half rate")
    require(rate(L, z + Q(1, 10**12)) > Q(1, 2), "beyond the sufficient test")
    lo, hi = (factor * x for x in log_bounds(z, 6))
    require(Q(636, 10**6) < lo < hi < Q(638, 10**6), "beta bracket")
    require(hi - lo < Q(1, 10**37), "log remainder")
    mlo, mhi = log_bounds(Q(2), 14)
    require(Q(693, 1000) < mlo < mhi < Q(694, 1000), "positive log two")
    return lo, hi


def loads(edges, faces):
    """Repeated traversals count once per face, repeated faces separately."""
    result = dict.fromkeys(edges, 1)
    for face in faces:
        support = set(face)
        for edge in support:
            result[edge] += len(support)
    return result


LADDER = ((0, 1, 2, 3), (4, 5, 6, 1))
CUBE = ((0, 1, 2, 3), (4, 5, 6, 7), (0, 9, 4, 8),
        (2, 10, 6, 11), (3, 11, 7, 8), (1, 10, 5, 9))


def torus(d, side):
    """An edge is a base point and a positive direction, even at side two."""
    require(d >= 2 and side >= 2, "torus scope")
    sites = tuple(product(range(side), repeat=d))

    def shift(x, i):
        return x[:i] + ((x[i] + 1) % side,) + x[i + 1:]

    edges = {(x, i): (x, shift(x, i)) for x in sites for i in range(d)}
    faces = []
    for x in sites:
        for i, j in combinations(range(d), 2):
            word = (x, i), (shift(x, i), j), (shift(x, j), i), (x, j)
            b, r, t, l = (edges[e] for e in word)
            require((b[1], r[1], t[0], l[0]) == (r[0], t[1], l[1], b[0]), "closed word")
            require(len(set(word)) == 4, "unrepeated first edge")
            faces.append(word)
    return edges, faces


def check_geometry():
    require(sorted(loads(range(7), LADDER).values()) == [5] * 6 + [9], "ladder")
    require(list(loads(range(12), CUBE).values()) == [9] * 12, "cube")
    link_counts = [len(set().union(*words)) for words in (LADDER, CUBE)]
    link_counts.append(len(torus(3, 2)[0]))
    require([2 * size for size in link_counts] == [14, 24, 48], "fixed graph exponents")
    for d, side in product((2, 3, 4), (2, 3, 4)):
        edges, faces = torus(d, side)
        require(len(edges) == d * side**d, "link count")
        require(2 * len(faces) == d * (d - 1) * side**d, "face count")
        counts = loads(edges, faces)
        require(set(counts.values()) == {1 + 8 * (d - 1)}, "actual small torus loads")
        require(max(counts.values()) <= load_bound(d), "conservative incidence")
        require(rate(load_bound(d), window(load_bound(d))[0]) == Q(1, 2), "rate")
    return 9


def has_cycle(edges):
    """Reach the source from the target avoiding one edge ID in both senses."""
    for skip, (src, dst) in enumerate(edges):
        seen = {dst}
        todo = [dst]
        while todo:
            x = todo.pop()
            if x == src:
                return True
            for i, ends in enumerate(edges):
                if i != skip and x in ends:
                    for y in ends:
                        if y not in seen:
                            seen.add(y)
                            todo.append(y)
    return False


def gauge_orbits(n, edges):
    """Independent Z/2 control. Vertex flips translate binary link fields.
    The orbit of zero is a subgroup. Every orbit is a coset of the same size.
    """
    require(all(0 <= u < n and 0 <= v < n for u, v in edges), "endpoints")
    orbit = {tuple(bits[u] ^ bits[v] for u, v in edges)
             for bits in product(range(2), repeat=n)}
    return Q(2**len(edges), len(orbit))


def graph_controls():
    count = cyclic = 0

    def graphs():
        for n in range(6):
            pool = tuple(combinations(range(n), 2))
            for m in range(len(pool) + 1):
                for edges in combinations(pool, m):
                    yield n, edges
        yield 1, ((0, 0),)
        yield 2, ((0, 1), (1, 0))
        yield 3, ((0, 1), (0, 1))
        yield 4, ((1, 0), (1, 2), (3, 2))
        yield 5, ((1, 0), (1, 2), (2, 0), (4, 3))

    for n, edges in graphs():
        cycles = has_cycle(edges)
        require(cycles == (gauge_orbits(n, edges) > 1), "cycle versus gauge orbits")
        count += 1
        cyclic += cycles
    require(0 < cyclic < count, "both branches")
    return count, cyclic


def supports(width, steps, faces):
    scopes = [(e,) for e in range(width)] + list(faces)
    return tuple(frozenset((t, e) for t in (i, i + 1) for e in scope)
                 for i in range(steps) for scope in scopes)


def subsets(size):
    for n in range(size + 1):
        for indices in combinations(range(size), n):
            yield frozenset(indices)


def reach(start, bonds, active):
    reached = set(start)
    while True:
        before = len(reached)
        for a in active:
            if bonds[a] & reached:
                reached.update(bonds[a])
        if len(reached) == before:
            return reached


def peel_control(width, steps, faces, delta):
    """Exhaust erasures, then check weighted inequalities at every box vertex.
    For fixed delta all charge sums and the product are multi-affine in u.
    """
    require(width > 0 and steps > 0 and type(delta) is Q and delta >= 0, "peel domain")
    bonds = supports(width, steps, faces)
    sites = tuple(product(range(steps + 1), range(width)))
    start = {x for x in sites if x[0] == 0}
    last = {x for x in sites if x[0] == steps}
    incident = {x: [a for a, s in enumerate(bonds) if x in s] for x in sites}
    D = 4 * max(loads(range(width), faces).values())
    for x in sites:
        require(sum(len(bonds[a]) for a in incident[x]) <= D, "weighted degree")
        require(all(x[0] <= y[0] + 1 for a in incident[x] for y in bonds[a]), "time step")
    reached = {B: reach(start, bonds, B) for B in subsets(len(bonds))}
    for a in range(len(bonds)):
        erased = [B - {a} for B in reached if a in B]
        require(len(set(erased)) == len(erased), "injective erasure")
    for B, R in reached.items():
        for x in R - start:
            require(any(a in B and bonds[a] & reached[B - {a}] for a in incident[x]), "peel")
        require(all(not (s & R) or s <= R for a, s in enumerate(bonds) if a in B),
                "active support cannot straddle the swap")
    for enabled in reached:
        # u_a = delta on enabled, zero elsewhere.
        weights = {B: delta**len(B) for B in reached if B <= enabled}
        total = (1 + delta)**len(enabled)
        require(sum(weights.values()) == total, "positive expansion")
        charge = {x: sum((w for B, w in weights.items() if x in reached[B]), Q(0))
                  for x in sites}
        for x in sites:
            if x not in start:
                rhs = sum(charge[y] for a in incident[x] for y in bonds[a])
                require(charge[x] <= delta * rhs, "charge step")
            for n in range(x[0] + 1):
                require(charge[x] <= (D * delta)**n * total, "connection bound")
        kept = sum(w for B, w in weights.items() if reached[B] & last)
        require(kept <= sum(charge[x] for x in last) <= width * (D * delta)**steps * total,
                "final union bound")
    return len(reached)


def swap_control():
    """Two parallel binary links and one face, one time step. Exact finite sum.
    The endpoint function couples both links. It need not be a Perron vector
    for the cancellation identity. Each of the 16 paths has the same base mass.
    """
    sites = tuple(product(range(2), repeat=2))
    bonds = supports(2, 1, ((0, 1),))
    paths = tuple(product((-1, 1), repeat=4))
    z = Q(2001, 2000)  # exponential of beta, not of four beta
    delta = z**4 - 1
    require(0 < delta <= Q(1, 392), "small activity")

    def initial(x):
        return x[0] * x[1]

    def final(x):
        return x[2] * x[3]

    def boundary(x):
        return (2 + initial(x)) * (2 + final(x))

    def scores(x):
        return x[0] * x[2], x[1] * x[3], Q(initial(x) + final(x), 2)

    def power(a):
        exponent = Q(a)
        require(exponent.denominator == 1, "binary score exponent")
        return z**exponent.numerator

    mass = {x: boundary(x) * power(sum(scores(x))) for x in paths}
    partition = sum(mass.values())
    covariance = Q(sum(mass[x] * initial(x) * final(x) for x in paths), partition)
    covariance -= (Q(sum(mass[x] * initial(x) for x in paths), partition) *
                   Q(sum(mass[x] * final(x) for x in paths), partition))
    expansion = Q(0)
    for B in subsets(len(bonds)):
        R = reach({(0, 0), (0, 1)}, bonds, B)
        disconnected = all(t == 0 for t, _ in R)

        def term(x, y):
            front = boundary(x) * boundary(y) * power(-2 * len(bonds))
            activities = tuple(power(2 + s + t) - 1 for s, t in zip(scores(x), scores(y)))
            require(all(0 <= u <= delta for u in activities), "activity range")
            diff = (initial(x) - initial(y)) * final(x)
            return front * prod(activities[a] for a in B) * diff

        subtotal = Q(0)
        for x, y in product(paths, repeat=2):
            value = term(x, y)
            if disconnected:
                xx = tuple(y[i] if s in R else x[i] for i, s in enumerate(sites))
                yy = tuple(x[i] if s in R else y[i] for i, s in enumerate(sites))
                require(term(xx, yy) == -value, "swap sign")
            subtotal += value
        require(not disconnected or subtotal == 0, "disconnected integral")
        expansion += subtotal
    require(Q(expansion, partition**2) == covariance, "replica identity")
    require(0 < covariance <= 2 * 2 * rate(3, z**4), "nonvacuous covariance bound")
    return covariance


def main():
    counts = audit(Path(__file__).read_text(encoding="utf-8"))
    require(counts == (0, 0, 0), "AST")
    lo, hi = endpoint_certificate()
    print("AST=" + str(counts).replace(" ", ""))
    print("L = 49, D = 196, exp(4 beta_star) = 393/392, rate = 1/2")
    print(f"{lo} < log(393/392)/4 < {hi}")
    print(f"{check_geometry()} tori, ladder and cube checked")
    count, cyclic = graph_controls()
    print(f"{count} graph controls, {cyclic} cyclic, {count-cyclic} forests")
    grids = sum(peel_control(w, n, f, Q(1, 392))
                for w, n, f in ((1, 4, ()), (2, 2, ((0, 1),)), (3, 1, ((0, 1), (1, 2)))))
    print(f"{grids} activity vertices checked, exact binary covariance = {swap_control()}")
    print("PASS")


if __name__ == "__main__":
    main()
