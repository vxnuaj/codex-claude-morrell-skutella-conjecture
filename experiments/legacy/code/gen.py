"""Candidate-instance generators for the counterexample search.

Any counterexample to Conjecture 1 must be nonplanar and non-series-parallel
(Traub-Vargas Koch-Zenklusen; Almoghrabi-Skutella-Warode) and must have
non-divisibility-chain demands (Morell-Skutella).  Generators therefore bias
toward dense/nonplanar DAGs and non-chain demand patterns, but we do not
filter planar instances out (cheap extra confirmation of the planar theorem).
"""
import itertools
import random
from fractions import Fraction

from usflow import Instance


# demand patterns that are NOT divisibility chains (sorted desc: some
# adjacent pair fails divisibility), plus a couple of chains as controls
DEMAND_PATTERNS = [
    (2, 3), (3, 4), (3, 5), (4, 5),
    (2, 3, 3), (2, 2, 3), (1, 2, 3), (2, 3, 4), (2, 3, 5), (3, 4, 5),
    (2, 5, 6), (3, 4, 4), (2, 3, 6), (4, 6, 9),
    (1, 2, 3, 4), (2, 3, 4, 5), (2, 2, 3, 3), (2, 3, 5, 7), (3, 4, 5, 6),
    (1, 1, 2, 3), (2, 3, 3, 4),
    (1, 2, 3, 4, 5), (2, 3, 4, 5, 6), (2, 2, 3, 3, 4), (2, 3, 5, 7, 8),
]


def is_divisibility_chain(demands):
    ds = sorted(demands, reverse=True)
    return all(ds[i] % ds[i + 1] == 0 for i in range(len(ds) - 1))


def prune_to_relevant(nodes, arcs, source, terminals):
    """Keep only nodes/arcs on some source->terminal path."""
    out = {v: [] for v in nodes}
    inn = {v: [] for v in nodes}
    for (u, v) in arcs:
        out[u].append(v)
        inn[v].append(u)
    reach_from_s = set()
    stack = [source]
    while stack:
        v = stack.pop()
        if v in reach_from_s:
            continue
        reach_from_s.add(v)
        stack.extend(out[v])
    reach_to_t = set()
    stack = list(set(terminals))
    while stack:
        v = stack.pop()
        if v in reach_to_t:
            continue
        reach_to_t.add(v)
        stack.extend(inn[v])
    keep = reach_from_s & reach_to_t
    nodes2 = [v for v in nodes if v in keep]
    arcs2 = [(u, v) for (u, v) in arcs if u in keep and v in keep]
    return nodes2, arcs2


def random_dag_instance(rng: random.Random, n_nodes, arc_prob, k,
                        demands=None, name="rand"):
    """Random DAG on a random topological order; s = node 0; terminals are
    random distinct non-source nodes reachable from s."""
    nodes = list(range(n_nodes))
    arcs = []
    for i in range(n_nodes):
        for j in range(i + 1, n_nodes):
            if rng.random() < arc_prob:
                arcs.append((i, j))
    # force s to have out-arcs
    out0 = [a for a in arcs if a[0] == 0]
    if not out0:
        arcs.append((0, rng.randrange(1, n_nodes)))
    # reachable set from 0
    out = {v: [] for v in nodes}
    for (u, v) in arcs:
        out[u].append(v)
    reach = set()
    stack = [0]
    while stack:
        v = stack.pop()
        if v in reach:
            continue
        reach.add(v)
        stack.extend(out[v])
    cands = sorted(reach - {0})
    if len(cands) < k:
        return None
    terms = rng.sample(cands, k)
    if demands is None:
        demands = rng.choice([p for p in DEMAND_PATTERNS if len(p) == k])
    nodes2, arcs2 = prune_to_relevant(nodes, arcs, 0, terms)
    if len(arcs2) < 3:
        return None
    try:
        return Instance(nodes2, arcs2, 0, terms, list(demands), name=name)
    except AssertionError:
        return None


def complete_dag_instance(n_nodes, terminals, demands, name="complete"):
    """Transitive tournament (complete DAG) on 0..n-1, s=0.  Maximally dense,
    nonplanar for n >= 5 (contains K5), non-series-parallel."""
    nodes = list(range(n_nodes))
    arcs = [(i, j) for i in range(n_nodes) for j in range(i + 1, n_nodes)]
    return Instance(nodes, arcs, 0, list(terminals), list(demands), name=name)


def k33_instance(demands, name="k33", extra_source_arcs=False):
    """s -> a1,a2,a3; complete bipartite a_i -> b_j; terminals b_1,b_2,b_3.
    Contains K3,3 (nonplanar as undirected once s merged... kept anyway)."""
    nodes = ["s", "a1", "a2", "a3", "b1", "b2", "b3"]
    arcs = [("s", f"a{i}") for i in (1, 2, 3)]
    arcs += [(f"a{i}", f"b{j}") for i in (1, 2, 3) for j in (1, 2, 3)]
    if extra_source_arcs:
        arcs += [("s", f"b{j}") for j in (1, 2, 3)]
    return Instance(nodes, arcs, "s", ["b1", "b2", "b3"], list(demands),
                    name=name)


def layered_instance(widths, demands, terminals_last=True, name="layered",
                     rng=None, arc_prob=1.0):
    """s -> layer1 -> layer2 -> ... complete (or random) bipartite between
    consecutive layers; terminals = last layer nodes (cycled if k differs)."""
    nodes = ["s"]
    layers = []
    for li, w in enumerate(widths):
        layer = [f"v{li}_{j}" for j in range(w)]
        layers.append(layer)
        nodes += layer
    arcs = [("s", v) for v in layers[0]]
    for l1, l2 in zip(layers, layers[1:]):
        for u in l1:
            for v in l2:
                if rng is None or rng.random() < arc_prob:
                    arcs.append((u, v))
    k = len(demands)
    last = layers[-1]
    terms = [last[i % len(last)] for i in range(k)]
    return Instance(nodes, arcs, "s", terms, list(demands), name=name)


def appendix_plus(extra_arcs, demands=(15, 10, 15), name="appendix-plus"):
    """The appendix cost-counterexample graph plus extra arcs (to break
    planarity / add routing interactions)."""
    nodes = ["s", "u", "v", "w", "t1", "t2", "t3"]
    arcs = [("s", "t1"), ("s", "t2"), ("s", "u"), ("u", "v"), ("u", "t3"),
            ("v", "t1"), ("v", "w"), ("w", "t2"), ("w", "t3")]
    arcs = arcs + [a for a in extra_arcs if a not in arcs]
    return Instance(nodes, arcs, "s", ["t1", "t2", "t3"], list(demands),
                    name=name)


def ms_fig3(k, name=None):
    """Morell-Skutella Fig. 3: lower-bound tightness (planar control).
    Demands 1 each; x puts k/(k+1) on (s,t_i) and (s,v), 1/(k+1) on (v,t_i)."""
    nodes = ["s", "v"] + [f"t{i}" for i in range(k)]
    arcs = [("s", f"t{i}") for i in range(k)] + [("s", "v")] + \
           [("v", f"t{i}") for i in range(k)]
    return Instance(nodes, arcs, "s", [f"t{i}" for i in range(k)], [1] * k,
                    name=name or f"ms-fig3-{k}")


def dgg_fig5(q, name=None):
    """Dinitz-Garg-Goemans Fig. 5: upper-bound tightness (planar control).
    Demands 1-1/q at u_i, 1 at v."""
    nodes = ["s"] + [f"u{i}" for i in range(q)] + ["v"]
    arcs = [("s", f"u{i}") for i in range(q)] + \
           [(f"u{i}", "v") for i in range(q)]
    terms = [f"u{i}" for i in range(q)] + ["v"]
    demands = [Fraction(q - 1, q)] * q + [1]
    return Instance(nodes, arcs, "s", terms, demands,
                    name=name or f"dgg-fig5-{q}")


def ms_fig4(m, demands=None, extra=(), name=None):
    """Morell-Skutella Fig. 4 'shortcut vs shared highway' gadget:
    s->u_i; u_i->t_i (shortcut); u_i->p; p->q (highway); q->t_i.
    NONPLANAR for m >= 3; each commodity has exactly two paths.
    This family breaks the DGG augmentation technique."""
    nodes = ["s", "p", "q"] + [f"u{i}" for i in range(m)] + \
            [f"t{i}" for i in range(m)]
    arcs = [("s", f"u{i}") for i in range(m)]
    arcs += [(f"u{i}", f"t{i}") for i in range(m)]
    arcs += [(f"u{i}", "p") for i in range(m)]
    arcs += [("p", "q")]
    arcs += [("q", f"t{i}") for i in range(m)]
    arcs += list(extra)
    if demands is None:
        demands = [1] * m
    return Instance(nodes, arcs, "s", [f"t{i}" for i in range(m)],
                    list(demands), name=name or f"ms-fig4-{m}")


def double_chain(m, demands, rows=2, term_pos=None, name=None):
    """TVZ-Fig.1-style switch network: `rows` parallel chains of `m` 'black'
    arcs h[r][j] -> g[r][j], with complete switches g[*][j] -> h[*][j+1].
    Terminal of commodity i attaches (from all rows) after position
    term_pos[i] (default: last).  Heavy interleaving, few-ish paths."""
    k = len(demands)
    if term_pos is None:
        term_pos = [m] * k
    nodes = ["s"]
    arcs = []
    for r in range(rows):
        for j in range(m):
            nodes += [f"h{r}_{j}", f"g{r}_{j}"]
            arcs.append((f"h{r}_{j}", f"g{r}_{j}"))
    for r in range(rows):
        arcs.append(("s", f"h{r}_0"))
        for j in range(m - 1):
            for r2 in range(rows):
                arcs.append((f"g{r}_{j}", f"h{r2}_{j+1}"))
    terms = []
    for i in range(k):
        t = f"T{i}"
        nodes.append(t)
        terms.append(t)
        for r in range(rows):
            arcs.append((f"g{r}_{term_pos[i]-1}", t))
    return Instance(nodes, arcs, "s", terms, list(demands),
                    name=name or f"chain{rows}x{m}-d{tuple(demands)}")


def design_gadget(subsets, demands, name=None):
    """Chain of 'shared' arcs e_S (S a subset of commodities) in the given
    order; commodity i travels through the shared arcs containing i, using
    bypass/link nodes between consecutive chain positions; plus a private
    direct arc s->t_i.  (Mixed continuations at shared arcs are possible --
    inherent to sharing -- so path sets are larger than 2.)"""
    k = len(demands)
    nodes = ["s"]
    arcs = []
    # chain nodes: shared arc j goes in_j -> out_j
    for j in range(len(subsets)):
        nodes += [f"in{j}", f"out{j}"]
        arcs.append((f"in{j}", f"out{j}"))
    terms = [f"t{i}" for i in range(k)]
    nodes += terms
    for i in range(k):
        arcs.append(("s", f"t{i}"))                    # direct path
        mine = [j for j, S in enumerate(subsets) if i in S]
        if not mine:
            continue
        arcs.append(("s", f"in{mine[0]}"))
        for j1, j2 in zip(mine, mine[1:]):
            arcs.append((f"out{j1}", f"in{j2}"))
        arcs.append((f"out{mine[-1]}", f"t{i}"))
    arcs = sorted(set(arcs), key=arcs.index)
    return Instance(nodes, arcs, "s", terms, list(demands),
                    name=name or f"design-{len(subsets)}-d{tuple(demands)}")


def literature_zoo():
    """Families derived from the reference papers (controls + hard gadgets)."""
    zoo = []
    for k in (2, 3, 4, 5):
        zoo.append(ms_fig3(k))
    for q in (2, 3, 4, 5):
        zoo.append(dgg_fig5(q))
    # MS Fig.4 gadget: nonplanar for m>=3, two paths per commodity
    for m in (3, 4, 5):
        for dp in [None, [2, 3, 3][:m] + [3] * max(0, m - 3),
                   [2, 3, 4, 5, 6][:m]]:
            d = dp if dp is None else dp[:m]
            nm = f"ms-fig4-{m}-d{tuple(d) if d else 'unit'}"
            zoo.append(ms_fig4(m, d, name=nm))
    # Fig.4 variants: extra cross arcs, double highway
    zoo.append(ms_fig4(3, [2, 3, 3], extra=[("s", "p"), ("q", "t0")],
                       name="ms-fig4-3x"))
    zoo.append(ms_fig4(4, [2, 3, 4, 5], extra=[("s", "p")],
                       name="ms-fig4-4x"))
    # switch chains
    for rows in (2, 3):
        for m in (2, 3, 4):
            for dp in [(2, 3, 3), (2, 3, 4), (3, 4, 5), (2, 3, 4, 5)]:
                if rows == 3 and m == 4:
                    continue
                try:
                    zoo.append(double_chain(m, dp, rows=rows))
                except Exception:
                    pass
    # staggered terminal positions
    zoo.append(double_chain(3, (2, 3, 4), rows=2, term_pos=[1, 2, 3],
                            name="chain2x3-stagger-d(2,3,4)"))
    zoo.append(double_chain(4, (2, 3, 4, 5), rows=2, term_pos=[1, 2, 3, 4],
                            name="chain2x4-stagger-d(2,3,4,5)"))
    # design gadgets: pairwise and triple-wise sharing
    from itertools import combinations
    for k, dp in [(3, (2, 3, 3)), (3, (2, 3, 4)), (4, (2, 3, 4, 5))]:
        pairs = list(combinations(range(k), 2))
        zoo.append(design_gadget(pairs, dp,
                                 name=f"design-pairs{k}-d{dp}"))
        if k >= 3:
            triples = list(combinations(range(k), 3))
            zoo.append(design_gadget(pairs + triples, dp,
                                     name=f"design-mix{k}-d{dp}"))
    return zoo


def path_built_instance(rng, n_inner, k, paths_per_commodity=2,
                        path_len=(3, 6), demands=None, name="pathbuilt"):
    """Instance whose arc set is the union of a few random paths per
    commodity through a shared pool of inner nodes.  Keeps per-commodity
    path counts small (the regime where counterexamples must live) while
    creating heavy arc-sharing/interleaving between commodities.

    Nodes: s=0, inner nodes 1..n_inner, terminals T1..Tk.
    Each designated path: s -> random increasing sequence of inner nodes
    -> terminal.  (Increasing sequences guarantee acyclicity.  The final
    instance may contain extra 'mixed' paths -- unavoidable.)"""
    inner = list(range(1, n_inner + 1))
    terms = [f"T{i}" for i in range(k)]
    arcs = set()
    for i in range(k):
        for _ in range(paths_per_commodity):
            L = rng.randint(*path_len)
            seq = sorted(rng.sample(inner, min(L, n_inner)))
            prev = 0
            for v in seq:
                arcs.add((prev, v))
                prev = v
            arcs.add((prev, terms[i]))
    nodes = [0] + inner + terms
    if demands is None:
        demands = rng.choice([p for p in DEMAND_PATTERNS if len(p) == k])
    nodes2, arcs2 = prune_to_relevant(nodes, sorted(arcs, key=str), 0, terms)
    try:
        return Instance(nodes2, arcs2, 0, terms, list(demands), name=name)
    except (AssertionError, RuntimeError):
        return None


def structured_zoo():
    """Hand-picked structured candidates (nonplanar / dense biased)."""
    zoo = []
    # complete DAGs, various terminal sets and non-chain demands
    for n in (5, 6, 7):
        term_sets = [list(range(n - 3, n)), [n - 1] * 3,
                     [2, max(3, n - 2), n - 1]]
        if n >= 6:
            term_sets.append(list(range(n - 4, n)))
        for ts in term_sets:
            for dp in DEMAND_PATTERNS:
                if len(dp) == len(ts):
                    zoo.append(complete_dag_instance(
                        n, ts, dp, name=f"complete{n}-t{ts}-d{dp}"))
    # K33 variants
    for dp in [(2, 3, 3), (2, 2, 3), (2, 3, 4), (2, 3, 5), (3, 4, 5)]:
        zoo.append(k33_instance(dp, name=f"k33-d{dp}"))
        zoo.append(k33_instance(dp, name=f"k33x-d{dp}",
                                extra_source_arcs=True))
    # layered crossbars
    for widths in [(3, 3), (2, 3, 2), (3, 3, 3), (4, 3), (3, 4, 3)]:
        for dp in [(2, 3, 3), (2, 3, 4), (2, 3, 5), (2, 3, 4, 5)]:
            try:
                zoo.append(layered_instance(widths, dp,
                                            name=f"layer{widths}-d{dp}"))
            except Exception:
                pass
    # appendix graph + arcs making it nonplanar-ish, non-chain demands
    extras = [
        [("s", "v"), ("u", "w")],
        [("s", "w"), ("u", "t1")],
        [("s", "v"), ("s", "w"), ("u", "w"), ("v", "t3")],
        [("u", "w"), ("v", "t2"), ("w", "t1")],
    ]
    for i, ex in enumerate(extras):
        for dp in [(15, 10, 15), (2, 3, 3), (2, 3, 4), (3, 4, 5)]:
            zoo.append(appendix_plus(ex, dp, name=f"appx+{i}-d{dp}"))
    return zoo
