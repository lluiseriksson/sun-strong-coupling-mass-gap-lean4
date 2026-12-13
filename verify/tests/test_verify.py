"""Regression and negative controls for the exact arithmetic companion."""
from fractions import Fraction as Q
import importlib.util
from itertools import product
from pathlib import Path
import subprocess
import sys

import pytest

SCRIPT = Path(__file__).resolve().parents[1].joinpath("verify_zero_float.py")
SPEC = importlib.util.spec_from_file_location("exact", SCRIPT)
v = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(v)


def test_ast_audit():
    assert v.audit(SCRIPT.read_text(encoding="utf-8")) == (0, 0, 0)
    assert v.audit("x = 0.1 / float(2)\nx /= 3") == (1, 2, 1)
    assert v.audit("x = complex(2) + 1j") == (1, 0, 1)


def test_cli_under_optimization():
    result = subprocess.run([sys.executable, "-B", "-O", "-W", "error", str(SCRIPT)],
                            capture_output=True, check=True, text=True)
    assert not result.stderr
    assert result.stdout.startswith("AST=(0,0,0)\n")
    assert result.stdout.endswith("PASS\n")


def test_sufficient_window():
    assert v.window(49) == (Q(393, 392), Q(1, 4))
    assert v.rate(49, Q(1)) == 0
    assert v.rate(49, Q(785, 784)) == Q(1, 4)
    assert v.rate(49, Q(393, 392)) == Q(1, 2)
    assert v.rate(49, Q(392, 391)) > Q(1, 2)
    assert v.rate(50, Q(393, 392)) > Q(1, 2)
    assert [v.load_bound(i) for i in range(1, 5)] == [17, 33, 49, 65]


def test_log_enclosures_against_alternating_series():
    lo, hi = v.endpoint_certificate()
    # Independent alternating expansion of log(1 + 1/392), 18 and 19 terms.
    def partial(n):
        return sum(Q((-1)**(j + 1), 4 * j * 392**j) for j in range(1, n + 1))

    assert lo < partial(18) < partial(19) < hi
    assert v.log_bounds(Q(2), 1) == (Q(2, 3), Q(25, 36))


@pytest.mark.parametrize("function,args", [
    (v.window, (0,)), (v.load_bound, (-1,)), (v.rate, (49, Q(1, 2))),
    (v.rate, (49, 2)), (v.log_bounds, (Q(1), 5)), (v.log_bounds, (Q(2), 0)),
    (v.torus, (3, 1)), (v.gauge_orbits, (2, ((1, 2),))),
    (v.peel_control, (1, 1, (), Q(-1, 7))),
])
def test_bad_hypotheses(function, args):
    with pytest.raises(AssertionError):
        function(*args)


def test_torus_smallest_side():
    edges, faces = v.torus(3, 2)
    assert len(edges) == len(faces) == 24
    assert len({frozenset(pair) for pair in edges.values()}) == 12
    assert all(len(set(word)) == 4 for word in faces)
    assert set(v.loads(edges, faces).values()) == {17}
    assert v.has_cycle(tuple(edges.values()))
    assert v.check_geometry() == 9


def test_support_multiplicity():
    assert v.loads([0, 1, 2], [(0, 0, 1), (0, 1), ()]) == {0: 5, 1: 5, 2: 1}


@pytest.mark.parametrize("n,edges,orbits", [
    (0, (), 1), (3, ((0, 1),), 1), (3, ((0, 1), (2, 1)), 1),
    (1, ((0, 0),), 2), (2, ((0, 1), (0, 1)), 2),
    (3, ((0, 1), (1, 2), (0, 2)), 2),
    (4, ((0, 1), (1, 0), (3, 3)), 4),
])
def test_topology(n, edges, orbits):
    assert v.gauge_orbits(n, edges) == orbits
    assert v.has_cycle(edges) == (orbits > 1)


def test_exhaustive_controls():
    assert v.graph_controls() == (1105, 764)


def test_reach_with_reverse_order_and_erasures():
    bonds = tuple(reversed(v.supports(1, 3, ())))
    all_bonds = frozenset(range(3))
    assert v.reach({(0, 0)}, bonds, all_bonds) == set(product(range(4), range(1)))
    assert v.reach({(0, 0)}, bonds, all_bonds - {1}) == {(0, 0), (1, 0)}


@pytest.mark.parametrize("delta", [Q(0), Q(1, 392), Q(1, 12), Q(1)])
def test_peeling(delta):
    assert v.peel_control(2, 2, ((0, 1),), delta) == 64
    assert v.peel_control(1, 3, (), delta) == 8


def test_replica_exact_value():
    cov = v.swap_control()
    # Sum out the two physical signs per slice. The relative weight matrix
    # on loop signs (+,-) has entries a,b,b,c. Covariance is 4 det / mass^2.
    z = Q(2001, 2000)
    equal = z**2 + z**(-2)
    a, b, c = 9 * z * equal, Q(6), z**(-1) * equal
    assert cov == Q(4 * (a * c - b**2), (a + 2 * b + c)**2)
