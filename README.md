# Goldbach and the prime-pairing arches

This repository investigates Blake Myers’s six 2016–2017 drafts on the binary Goldbach conjecture. The conjecture remains open. The broadened September rule finds a prime pair within one switch for a density-one set of even targets. Its factor walks can also cycle on arches that contain many prime pairs.

- [Review of the six drafts](drafts.md) reconstructs the arguments and gives arithmetic counterexamples to particular inferences.
- [Transfers from neighboring arches](neighboring_arches.md) proves a common smaller arch supplies many prime-to-almost-prime transfers on every large target, constructs growing factor trees with a common least factor, and tests shifts by six. [Exact checks](neighbor_transfers.py).
- [What a factor search can leave hidden](hidden_composites.md) bounds the error of factor-only counts on each arch, proves an almost-all supply of double-composite rows for the original screen, and measures what changes under relaxed cutoffs. [Exact factor audit](factor_cutoffs.py).
- [Combining residue tests on one arch](joint_residues.md) proves a joint capacity bound, identifies a small modulus from a nonzero arithmetic moment, and tests the contribution of visible composite pairs. [Reproduce the comparisons](residue_obstructions.py).
- [Two routes to a fixed arch](fixed_arch_routes.md) derives a weighted count with a positive average margin and proves that almost every even target admits ordinary factor paths of every prescribed fixed depth leading to a prime pair. [Exact examples](arch_margins.py).
- [What a failed search forces on its arch](closure_constraints.md) proves an upward restart rule using residues, forces distinct large factors from prescribed rows, and derives exact constraints from all the factor multiplicities. [Reproduce the six cases](closure_constraints.py).
- [Restarting on the other side](restarts.md) proves completeness with right-side restarts, bounds failed restarts whose partners avoid all old factors, and tests the first prime above the midpoint through 240 million. [Run the restart algorithm](restarts.py).
- [Smallest factor first, then backtrack](backtracking.md) proves that every fixed cap on alternatives can miss a winning factor, counts first-generation escapes on a family of cycles, and checks an additional move on every even target from 8 through 120 million. [Python comparison](backtracking.py) · [Independent C++ scan](backtracking_scan.cpp).
- [Row switching and reachable primes](switching.md) gives the algorithm, a two-step reachability theorem, a descent for targets coprime to 3, and the finite results.
- [How often does a switch find a prime pair?](exhaustion.md) proves bounds for one and two switches and quantifies how many genuine pairs can be invisible to all the switches on a single arch. [Experiment through one million](exhaustion_experiments.py).
- [Can a failed arch force infinitely many fresh factors?](reductio.md) studies complement cycles of arbitrary length and proves a finite lower bound on fresh factors available to a broadened search.
- [Coprime rows on a diagonal](packing.md) gives a second proof attempt, a sufficient inequality, an unconditional lower bound from the linear sieve, and a construction of large families with composite partners.
- [Reproducible experiments](arch_experiments.py) use only the Python standard library. Run `python3 arch_experiments.py --limit 50000` to reproduce the tables.

The reachability argument uses Siegel–Walfisz. The results on successful rows use Salmensuu’s mean-value theorem, an upper-bound sieve and Green–Tao’s count of four primes in arithmetic progression. A uniform existence proof for each individual arch remains open. The notes make no claim of priority for the derived propositions.
