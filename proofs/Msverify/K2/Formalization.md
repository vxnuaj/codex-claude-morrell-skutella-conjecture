# K2 paper/Lean correspondence

Lean file: [`K2.lean`](K2.lean)

| Paper result | Lean declaration | Coverage |
|---|---|---|
| Lemma 1, `k=2` floor-chain facts | `Msverify.K2.chain_facts` | exact `k=2` case |
| Lemma 2, residual riding | `Msverify.K2.residual_riding_arc` | per-arc body; path/flow construction remains on paper |
| Theorem A | `Msverify.K2.k2_arc` | the project reduction is verified; MS4 is an explicit hypothesis |

The formalization does not prove MS4, commodity-flow decomposition, or
the graph-level construction of the rounded fractional flow. Those are
paper-level or published inputs. There are no custom axioms and no
`sorry`.

The complete pre-migration correspondence record is preserved at
[`../../../archive/formalization/LEAN-CORRESPONDENCE.md`](../../../archive/formalization/LEAN-CORRESPONDENCE.md).
