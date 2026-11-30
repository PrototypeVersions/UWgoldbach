# New factors forced by complete semiprime grids

Take an even target $N$. An eligible prime is an odd prime below $N-1$ coprime to $N$. At an eligible prime $v$, stop if $N-v$ is prime. Otherwise the distinct prime divisors of $N-v$ are its children. A forward-closed set of failures contains all the children of every member and contains no prime with a prime partner.

A semiprime edge is a pair of distinct eligible primes $a<b$ with $p=N-ab$ an eligible prime. Its root $p$ has exactly two children, $a$ and $b$. A complete grid has every cross edge between its rows and columns. [Earlier work on full trapping](trapped_grid_escape.md) showed that for $N\equiv1\pmod3$ every one of its roots reaches 3. Here we count branches that go outside a specified set, which can include the entire closure of 3.

## A grid with distinct children outside a prescribed set

**Theorem.** Fix integers $s,r\ge1$. There is an absolute $c>0$ such that the following holds with
$$
L=\log N,\qquad z=N^{1/1000},\qquad \eta=c\,4^{-(s+1)r}.
$$
For every sufficiently large even Goldbach counterexample $N$ and every set $S$ of at most $N^\eta$ prime labels, there is a complete semiprime grid with $s$ rows and $\gg_{s,r}N^\eta/L^{s+1}$ columns. For each row and column label $v$, we can designate $r$ distinct prime divisors of $N-v$ in $(N^\eta,z]$ outside $S$. All designated primes are distinct across the entire grid. The endpoints are greater than $N^{1/8}$, and the roots are greater than $N/L^4$. In particular the designated primes are distinct from every grid root and endpoint.

The factors are reachable in two ordinary moves from the collection of roots. For any one root, its two endpoint lists already give $2r$ different factors. Access to the entire collection can require restarts. If $N\equiv1\pmod3$ and $S$ is the closure of a failed search from 3, every root has a route into that closure and the designated branches leave its labels. The theorem gives this conclusion when that closure has size at most $N^\eta$. On the hypothetical counterexample the new factors are still dead.

### The starting edge count

Write $g=N/\varphi(N)$. The quantitative proof of Chen's theorem by Bordignon, Johnston and Starichkova gives $\gg gN/L^2$ admissible primes $p$ with $N-p$ having at most two prime factors and no prime factor below $N^{1/8}$. For this roughness restriction, use their sieve inequality in Lemma 37 with the cutoff $z$ in their equation (104), which is $N^{1/8}$ and is different from the cutoff in this note. The signed count in that lemma is a lower bound for the rough count itself. To see this, the starting sifted set has no factors below $N^{1/8}$. Among squarefree terms with at least three factors, those with at least two below $N^{1/3}$ have nonpositive weight. Those with exactly one below $N^{1/3}$ must have exactly three factors and are subtracted in the reversed sieve, apart from original primes $p<N^{1/3}$. Repeated factors cost $O(N^{7/8})$ by summing $N/q^2$ over $q\ge N^{1/8}$. The lower bound on the signed count is the estimate in their Section 9. Their singular factor is comparable to $g$ by an absolutely convergent Euler product. [Bordignon, Johnston and Starichkova, equation (104), Lemma 37 and Section 9](https://arxiv.org/pdf/2207.09452)

On a counterexample all such partners exceeding 1 are composite. Dropping squares and forms with $p$ or $N-p$ at most $N/L^4$ costs $O(\sqrt N+N/L^4)$. We retain $\gg gN/L^2$ distinct edges with $N^{1/8}\le a<b\le N^{7/8}$ and $p,ab>N/L^4$. Equality with the lower real cutoff can be discarded at cost $O(N^{7/8})$. In what follows, call any edge meeting these strict size restrictions a rough edge.

### Removing endpoints with too few new factors

Fix one endpoint $u$ of a rough edge. The other endpoint $v$ lies in $[1,V]$ with $V=N/u\ge N^{1/8}$ and both $v$ and $N-uv$ are prime and exceed $z$. Let $Q_u$ consist of primes $q$ in $(N^\eta,z]$ outside $S$ with $q\nmid N(u-1)$. Its reciprocal mass is bounded below by
$$
\mu_u=\sum_{q\in Q_u}\frac1q\ \ge\ \log\frac{1/1000}{\eta}-1-o(1).
$$
Mertens' theorem gives the interval sum. The set $S$ removes at most 1, and prime divisors of $N(u-1)$ in the interval cost $o(1)$, uniformly in $u$.

For any subset $T\subseteq Q_u$, count these prime edges for which $q\nmid N-v$ for every $q\in T$. At primes up to $z$, the ordinary two-form sieve deletes the classes $0$ and $N/u$. For $q\in T$ we additionally delete $N$. These are three distinct classes there. The additional class multiplies the local survival factor by $1-1/(q-2)$. The upper-bound sieve therefore gives
$$
\#\{v\}\ll \frac{gV}{L^2}\prod_{q\in T}\left(1-\frac1{q-2}\right).
\tag{1}
$$
Indeed the system has dimension at most three, with positive local density at 2 and 3. Before the added exclusions, the two-form product is $O(g/L^2)$ by Mertens' theorem and the correction at primes dividing $N$. The slope $u$ exceeds $z$. At squarefree $d$ the discrepancy is at most $3^{\omega(d)}$, by the Chinese remainder theorem. At level $V^{1/2}$ their sum is $O(V^{1/2}(\log V)^2)$, using $3^{\omega(d)}\le\tau_3(d)$. This is absorbed by $V$ times the full local product, which is $\gg V/L^3$. The ratio $\log(V^{1/2})/\log z$ is at least $62.5$, so the upper-sieve constant can be taken uniform. [Koukoulopoulos, Chapters 18–19](https://dms.umontreal.ca/~koukoulo/documents/publications/primes.pdf)

Now choose $T$ by retaining each prime in $Q_u$ independently with probability $1/2$. If $v$ has fewer than $k$ factors of $N-v$ from $Q_u$, it avoids every retained prime with probability at least $2^{-k}$. Averaging (1) bounds the count of such $v$ by
$$
\ll\frac{gV}{L^2}2^k\exp(-\mu_u/2)
\ll \frac{gV}{L^2}2^k\sqrt{\eta/(1/1000)}.
\tag{2}
$$
Sum over fixed endpoints $u$ in the full power range, using $\sum_u1/u=O(1)$ over those primes. This counts all edges having a deficient endpoint, on either side. Put $k=(s+1)r$ and choose the absolute constant $c$ sufficiently small. Then the right side of (2), after summation, is less than half the lower bound for the rough edges. The retained graph still has $\gg gN/L^2$ edges. Each endpoint has at least $k$ available distinct factors in $(N^\eta,z]$ outside $S$. Each is a proper factor since $N-v>z$, and thus is an ordinary move.

### Choosing the grid and keeping its designated factors distinct

Partition the endpoints into dyadic boxes $[U,2U)\times[V,2V)$. In a nonempty box $UV<N$. For each $U$, the geometric sum of the $V$ with $UV<N$ is $O(N/U)$. Thus the sum of $UV$ over all nonempty boxes is $O(NL)$. Since the intervals here lie at fixed positive powers of $N$, the total number of all prime pairs in the boxes is $O(N/L)$. Some box therefore has retained edge density $\gg 1/L$ relative to its two sets of primes.

In this box, with $V\gg\sqrt N/L^2$ from $b\ge\sqrt{ab}$, choose $s$ distinct rows with a large common neighborhood. If the box has $M$ prime rows, $K$ prime columns and edge density $\rho$, the expected common neighborhood of a uniform $s$-subset of the rows is at least $K\binom{\lfloor\rho M\rfloor}{s}/\binom Ms\gg_s K\rho^s$ by convexity. The common neighborhood thus has size $\gg_s V/L^{s+1}$. The orientation $a<b$ ensures disjoint sides even if both dyadic intervals coincide.

Give the $s$ rows disjoint lists of $r$ of their available factors, greedily. Each has at least $(s+1)r$ choices, so this works. Then choose columns in turn and avoid every factor already assigned. A specified prime $q$ divides $N-v$ for at most $1+V/q\le 2V/N^\eta$ columns in the box. Hence $j$ assigned factors can exclude at most $2jV/N^\eta$ candidates. After charging the rows and the columns selected so far, this still leaves a column at each stage until at least $c_{s,r}N^\eta/L^{s+1}$ columns have been selected, for a sufficiently small positive $c_{s,r}$. A selected column is excluded from future selection by its own list. Assign $r$ of the new column's available factors and repeat. This proves the theorem.

## What a closed set must contain to support many grid edges

There is a related upper bound on an individual arch, including one known to have a Goldbach pair. Let $S$ be any forward-closed set of failures and let $E(S)$ count the rough edges whose **two endpoint labels** are in $S$. Define
$$
M_S=\sum_{L^3<q\le z,\ q\nmid N,\ q\notin S}\frac1q.
$$
Then
$$
 E(S)\ll \frac{gN}{L^2}e^{-M_S}.
\tag{3}
$$
For each fixed endpoint $u$, use (1) with $T$ consisting of all the primes in the sum except those dividing $u-1$. The omitted reciprocal mass is $o(1)$ uniformly, since each omitted prime exceeds $L^3$. For an endpoint $v\in S$, closure forces $q\nmid N-v$ for all remaining primes in $T$. Bound the product in (1) by $\exp(-\sum_{q\in T}1/q)$ and sum over $u$ as in (2).

Thus a set supporting at least $d gN/L^2$ rough edges, for a fixed $d>0$, misses only $O_d(1)$ of the eligible reciprocal prime mass between $L^3$ and $z$. The mass of all eligible primes there is $\log\log N-O(\log\log\log N)$. In particular a set of at most $N^\theta$ labels, for fixed $0<\theta<1/1000$, supports $O(\theta gN/L^2)$ such edges, with an absolute implied constant and a threshold allowed to depend on $\theta$. Use the primes between $N^\theta$ and $z$ in (3), of which the set can remove reciprocal mass at most 1. This controls the total number of edges inside a given trap. It leaves open whether that edge set contains an isolated complete three-by-three grid.

## An exact check at 6,142

At $N=6142$ consider rows $3,5$ and columns $1063,1117$. Their four prime roots are $2953,2791,827,557$. The full search from 3 closes on
$$
\{3,5,7,13,17,19,157,227,409,877\}.
$$
The column 1063 leads to the new factor 1693 via $6142-1063=3\cdot1693$. The column 1117 leads to a different new factor 67 via $6142-1117=3\cdot5^2\cdot67$. Both new primes are outside the closure of 3, yet both are dead. At 67 the partner is $3^5\cdot5^2$, which leads directly back to the old set. At 1693 there is a cycle
$$
1693\to1483\to1553\to353\to827\to1063\to1693
$$
whose other children all lie in the old set. All four grid roots are therefore fully trapped. The arch itself has the pair $29+6113$. This witnesses the difference between forcing a branch to a new label and forcing it to a live one. [Exact integer checks](trapped_grid_cycles.py)

The new bound makes this distinction at a larger scale. After a failed search, a set of as many as $N^\eta$ labels can be excluded in choosing many new branches on the same target. The estimate is finite at each $N$. To finish the reductio one would need to rule out full trapping on all the required branches, for instance by bounding the combined capacity of closed components or proving that some designated child can reach a terminal. Neither follows from counting distinct factors alone.
