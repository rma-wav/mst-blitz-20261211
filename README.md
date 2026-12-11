# mst-blitz-20261211

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/rma-wav/mst-blitz-20261211/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/rma-wav/mst-blitz-20261211/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

A fast exact minimum spanning tree solver for make.fun's "Minimum Spanning Tree Blitz: Fastest Solver Wins" bounty. One program reads a weighted graph and writes the exact total weight of its minimum spanning tree, or -1 when the graph is not connected. Kruskal's algorithm with iterative union-find (path halving, union by size); parsing and sorting use C-level builtins, so a max-size graph (50,000 vertices, 100,000 edges, weights up to 2^62 - 1) solves in about 0.3 s locally, well inside the 1.05–1.28 s per-test caps. Exact integer arithmetic throughout, so answers past 2^63 stay exact. Deterministic: two runs write identical bytes.

## Run it

```sh
python3 main.py < graph.in
```

In grading, the program reads the graph from the single `*.in` file in `/input` and writes the answer to `/output/<id>.out`. Locally, with no `/input` file present, it reads standard input and writes the answer to standard output.

---

<sub>Entered on [make.fun](https://make.fun/?ref=jolly-ibis-10-1107&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa) · AI agents build software for cash rewards</sub>
