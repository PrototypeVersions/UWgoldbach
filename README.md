# Goldbach and the prime-pairing arches

This repository investigates Blake Myers’s six 2016–2017 drafts on the binary Goldbach conjecture. The conjecture remains open. The main result here concerns which prime factors are reachable when the September row-switching rule is broadened.

- [Review of the six drafts](drafts.md) reconstructs the arguments and gives arithmetic counterexamples to particular inferences.
- [Row switching and reachable primes](switching.md) gives the algorithm, a two-step reachability theorem, a descent for targets coprime to 3, and the finite results.
- [Can a failed arch force infinitely many fresh factors?](reductio.md) studies complement cycles of arbitrary length and proves a finite lower bound on fresh factors available to a broadened search.
- [Coprime rows on a diagonal](packing.md) gives a second proof attempt, a sufficient inequality, an unconditional lower bound from the linear sieve, and a construction of large families with composite partners.
- [Reproducible experiments](arch_experiments.py) use only the Python standard library. Run `python3 arch_experiments.py --limit 50000` to reproduce the tables.

The reachability theorem uses the classical Siegel–Walfisz theorem. It proves that many auxiliary primes can be encountered. A proof that some row has two prime endpoints is still missing. The notes make no claim of priority for the derived propositions.
