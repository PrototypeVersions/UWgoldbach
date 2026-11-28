# Long descending factor paths and shared small primes

Fix an even integer $N$, put $L=\log N$ and $H=\log\log N$, and use natural logarithms. From a prime $v$ the search may move to any prime factor of $N-v$ if that partner is composite. A prime with a prime partner is a successful stopping point. An eligible prime is odd, coprime to $N$, and below $N-1$. A dead start has no path to a successful stop. This note gives uniform results on individual arches. The estimates are asymptotic and give no practical numerical threshold.

## What most large primes can reach

**Theorem.** There are absolute $c,\delta,\sigma>0$ with the following properties. Let $N$ be sufficiently large and let $S$ be any prescribed set of at most $\exp(L^{1/9})$ old prime labels. In every dyadic interval $[V,2V]$ with $N^{1/11}\le V$ and $2V\le3N/4$, all but
\[
 O\!\left(\frac{V}{\log V}L^{-\sigma}\right)
\]
of its primes $v$ are eligible, outside $S$, and have both properties below.

1. For **every** eligible prime $t\le L^\delta$, some strictly decreasing factor path goes from $v$ to $t$ in at most $O(H)$ moves. The interior labels avoid $S$. The final $t$ is allowed to belong to $S$.
2. Given an integer $2\le k\le\sqrt H$, there are at least $cH/k$ consecutive levels at which each vertex selected has at least $k$ distinct prime children available in the next, strictly smaller, size interval. These children and all subsequent selected labels avoid $S$. In fact the estimates hold for every such $k$ simultaneously, using size intervals chosen for each $k$.

In part 2 a path cannot repeat a prime. Different paths can meet. For $k=2$ there are at least $2^{\lfloor cH/2\rfloor}$ different sequences of moves from the same start, distinguished by their ordered choices. For $k=\lfloor\sqrt H\rfloor$ one can select an actual binary tree with **no shared vertices** to depth $\lfloor\log_2 k\rfloor$, then extend all its leaves by mutually disjoint chains through the remaining guaranteed levels. At each level where at most $k$ children in total are requested, assign them one by one. Each parent offers $k$ distinct candidates, and fewer than $k$ have been used so far. Sizes separate different levels. In particular one start can reach $\gg H$ distinct fresh primes in this way.

If even one of the eligible small primes $t\le L^\delta$ can eventually reach a Goldbach pair, all the starts in the theorem can reach a pair as well. The small prime need not itself be a summand. The statement about $t$ allows the possibility that all primes up to the cutoff divide $N$. The descending-branch statement also applies to those $N$.

## Two sieve estimates

Take primes $v\in[D,2D]$ and a set $Q$ of odd primes $q\le D^{1/1000}$ coprime to $N$. Let
\[
 X(v)=\#\{q\in Q:q\mid N-v\},\qquad \mu=\sum_{q\in Q}\frac1{q-1}.
\]
The estimates below are uniform in the choice of the set, which may depend on $N$. In their applications $D\ge \tfrac12\exp(L^{1/8})$, $2D\le3N/4$ (or only $v\le3N/4$ is used) and $q<N-v$. Any hit thus gives a proper factor and a genuine move.

**Few children.** The proportion of primes with $X(v)<k$ is at most
\[
 C\,2^k e^{-\mu/2}
 \tag{1}
\]
with an absolute $C$. To prove it, independently retain each $q\in Q$ with probability $1/2$, giving a random set $T$. A vertex with $X(v)<k$ has probability at least $2^{-k}$ of avoiding all hits in $T$. For a fixed $T$, sieve integers in $[D,2D]$, forbidding $0\bmod\ell$ for primes through $z=D^{1/1000}$, and also $N\bmod q$ for $q\in T$. The latter is distinct from zero. The dimension-at-most-two upper sieve bounds the number by
\[
 \ll \frac{D}{\log D}\prod_{q\in T}\left(1-\frac1{q-1}\right).
\]
Indeed at level $D^{1/2}$ the squarefree discrepancies are at most $2^{\omega(d)}$ by the Chinese remainder theorem. Their sum is $O(D^{1/2}\log^C D)$, absorbed even in the smallest possible main term $\gg D/(\log D)^2$. Taking expectations gives a product $\prod_{q\in Q}(1-1/(2(q-1)))\le e^{-\mu/2}$. Divide by the number of primes in $[D,2D]$.

**Reaching a sparse set.** If $L^{-1}\le\mu$ and $D$ is in the stated range, a proportion at least
\[
 \tfrac18\min(\mu,1)
 \tag{2}
\]
of the primes have $X(v)>0$, for sufficiently large $N$. Count the first two moments over the primes in the interval. For a single $q$, the class is $v\equiv N\bmod q$. For distinct $q,r$ it is a reduced class modulo $qr$. Each product occurs only twice as an ordered pair, and all moduli are below $D^{1/3}$. Bombieri–Vinogradov at the two interval endpoints, normalized by the prime count, gives
\[
 {\mathbb E}X=(1+o(1))\mu+O(L^{-5}),\qquad
 {\mathbb E}X^2\le(1+o(1))(\mu+\mu^2)+O(L^{-5}).
\]
Here one may take an arbitrarily large fixed logarithmic exponent in that theorem since $\log D\gg L^{1/8}$. Cauchy–Schwarz gives (2). For both estimates, errors from discarding primes in $S$ or dividing $N$ are negligible even relative to $L^{-5}$ on every interval used.

The sieve inputs are the ordinary prime number theorem, the Siegel–Walfisz theorem, Bombieri–Vinogradov, and the fundamental lemma of sieve theory. [Koukoulopoulos, *The Distribution of Prime Numbers*, Chapters 12 and 18](https://dms.umontreal.ca/~koukoulo/documents/publications/primes.pdf).

## Reaching every small prime

Fix a large absolute width $W$, and use the coordinate $s=\log\log q$ to choose successive disjoint intervals of primes. The first starts at $H/8$. Each has width $W$ followed by a gap of 20. Take all whole intervals ending at or before $H/2$. There are asymptotically $3H/(8(W+20))$ of them. A prime from one interval is at most $D^{1/1000}$ for a dyadic parent interval in the next one, because $e^{-20}<1/1000$. Mertens' theorem gives reciprocal mass $W+o(1)$ in a full interval. In converting dyadic prime proportions to reciprocal masses, a factor of two suffices for the variation of $1/q$ within a dyadic interval. Discarding the two partial end bins costs $O(1/\log D_{\min})$ in total prime weight. For a proportional lower bound we use the full bins, whose total prime mass is $W-o(1)$, and apply the same proportion in each.

Fix an eligible prime $t\le L^\delta$, with $\delta<1/4$ to start. In the bottom interval mark primes $u\equiv N\bmod t$ outside $S$ and coprime to $N$. They each have a factor edge to $t$. Their reciprocal mass $\mu_0$ is at least $W/(2(t-1))$ for large $N$. This follows by partial summation of Siegel–Walfisz in the reduced class, uniformly since $t\le L^\delta$ is at most a fixed power of the logarithm at the lower endpoint. Removing $S$ and prime factors of $N$ costs $o(L^{-5})$.

In each successive interval mark the primes that have a factor in the preceding marked set. If its mass (using $1/(q-1)$) is $\mu_j\ge L^{-1}$, (2) in the full dyadic bins gives
\[
 \mu_{j+1}\ge (W/32)\min(\mu_j,1).
\]
Choose $W$ so that $W/32\ge2$. A mass below one at least doubles until it reaches one, and from then on stays above one. Starting with mass $\gg1/t$, this takes at most $(\delta/\log2)H+O(1)$ intervals. Choose $\delta$ sufficiently small compared with $1/(W+20)$. Then the final interval has marked mass at least one, uniformly for every such $t$.

Add a wide interval $3H/5\le s\le4H/5$. By (2), a fixed positive proportion in every full dyadic bin can reach the marked set in the previous interval. The mass of these primes is therefore at least $c_0H$ for some absolute $c_0>0$. For macroscopic $v\in[V,2V]$, (1) with $k=1$ shows that the proportion missing all of them is $O(e^{-c_0H/2})$. Outside this exception $v$ reaches $t$. Sum over at most $e^{\delta H}$ choices of $t$, shrinking $\delta<c_0/4$ if necessary. The exceptional proportion is $O(L^{-\sigma})$ for an absolute $\sigma>0$. The total number of moves is $O(H)$, and all moves go to strictly smaller primes.

**Two moves for smaller destinations.** There is a shorter argument when $t$ is smaller. In the wide interval $3H/5\le s\le4H/5$ take just the eligible primes $u\notin S$ with $u\equiv N\bmod t$. By the same Siegel–Walfisz estimate their reciprocal mass is at least $H/(10(t-1))$. Each already has a proper factor edge to $t$. Applying (1) once shows that at most a proportion $O(\exp(-H/(20(t-1))))$ of macroscopic starts lack a two-move path to $t$. In particular, for each fixed $A>0$, all but a proportion $O_A(H^{-A})$ of starts reach **every** eligible $t\le H/(C_A\log H)$ in two moves, for sufficiently large $C_A$. As a concrete infinite family, fix an odd prime $t$ and let $N=P+t$ for primes $P\to\infty$. All but $O_t((\log N)^{-1/(20(t-1))})$ of the starts **as a proportion** in each stated interval can reach this particular Goldbach pair in exactly two moves.

## Descending branches on the same arch

For the prescribed $k$, use the same arrangement with interval width $W_k=C_0k$, where $C_0$ is a sufficiently large absolute constant. At the bottom mark all eligible primes outside $S$. Inductively mark a prime if it has at least $k$ children in the preceding marked interval. As long as the current marked mass is at least $W_k/4$, (1) makes the unmarked prime proportion in each bin of the next interval at most $1/4$ by choosing $C_0$ large enough. The next marked mass is then at least $W_k/4$ even after the dyadic conversion and deletions. The induction begins with mass $(1+o(1))W_k$ and runs for $\gg H/k$ intervals.

Use the same wide interval $3H/5\le s\le4H/5$ next. At least three quarters of its primes in each full bin qualify, giving marked mass $\gg H$. The exceptional macroscopic starts, by (1), have proportion at most $C2^k\exp(-c_1H)$, with $c_1>0$ absolute. Summing over $k\le\sqrt H$ still leaves $O(L^{-\sigma})$ after decreasing $\sigma$. Intersecting with the small-prime conclusion proves the theorem.

## Attaching the paths to a hypothetical counterexample

These conclusions can be imposed on **both** children of **every** root in the previous complete grid. To see this, use the rough Chen count on a sufficiently large hypothetical exception. There are $\gg N/L^2$ representations $N=p+ab$ with $a<b$ prime, $a,b>N^{1/10}$ and $p,ab>N/L^4$, after removing squares and primes dividing $N$. In particular both endpoints are below $N^{9/10}$. Cover $[N^{1/10},N^{9/10}]$ by dyadic intervals in the theorem's range. The exceptional endpoints have combined reciprocal mass $O(L^{-\sigma})$ by the bound in each bin and the bounded total prime reciprocal mass in this power range. For fixed eligible endpoint $u$ the two-form upper sieve for $w,N-uw$ counts $O(gN/(uL^2))$ incidences, where $g=N/\varphi(N)\ll H$. Indeed the other factor and $p$ exceed any sufficiently small fixed power cutoff and the one-residue local corrections at divisors of $Nu$ are $O(g)$. Thus edges touching exceptional endpoints cost $O(gN/L^{2+\sigma})=o(N/L^2)$. Endpoints dividing $N$ have already been removed. Roots in $S$ cost at most $|S|$. [Rough Chen theorem, Theorem 12.11 and the following sentence](https://www.ams.org/bookstore/pspdf/gsm-134-prev.pdf).

The remaining edges still yield the [complete grid of Proposition 1](semiprime_grids.md), by dyadic pigeonholing and counting common columns. For fixed $0<\epsilon<1/4$ it has $\gg_\epsilon L/H$ rows and at least $N^{1/2-\epsilon}$ common columns. Every endpoint now supports the long paths above and reaches **the same entire list** of eligible small primes. From any grid root the first step to either endpoint is decreasing since $p>N/L^4>N^{9/10}$ for sufficiently large $N$.

One may also avoid merging between different endpoints. Put $m=\lfloor H^{1/4}/8\rfloor$, take an $m$ by $m$ subgrid, and grow a binary tree of depth $\lfloor(\log_2 H)/4\rfloor$ from each of its $2m$ endpoint primes, using $k=\lfloor\sqrt H\rfloor$. At no level are more than $k$ distinct children requested in total. The greedy assignment from the theorem makes **all** these trees vertex-disjoint. Extend their leaves by disjoint chains if desired. On a counterexample every vertex is still dead.

## A finite test of what shared destinations imply

At $N=42682$ there is a decreasing binary tree with 15 distinct prime labels. Its root is $32561$, whose partner is exactly $29\cdot349$. The next choices can be read down the table.

| Parent | Two selected children |
| ---: | --- |
| 32561 | 29, 349 |
| 29 | 13, 17 |
| 349 | 103, 137 |
| 13 | 3, 11 |
| 17 | 5, 7 |
| 103 | 19, 83 |
| 137 | 67, 127 |

Of its eight leaves, exactly $5$ has a prime partner, giving $5+42677=42682$. Other legal choices can exist at internal vertices. The asymptotic branching estimate supplies trees of increasing depth but gives no lower bound on how many leaves succeed.

At $N=1928$, every prime among $3,5,7,11,13,17$ is a dead start. Two different starts, $449$ and $41$, each reach all six in at most two moves. Exhaustive backtracking from $449$ fails. From $41$ one can instead take $37$, then $61$, and obtain $61+1867=1928$. Thus reaching a shared dead set leaves open whether another branch succeeds. A separate path from $19$ goes to $23$, then $127$, producing $127+1801=1928$.

| Even target | 128 | 1718 | 1862 | 1928 | 2200 | 6142 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Smallest eligible prime from which a pair is reachable | 19 | 19 | 23 | 19 | 7 | 11 |
| Smallest eligible prime with its own prime partner | 19 | 19 | 31 | 61 | 47 | 11 |

The six targets come from Bożek's enumeration. The [finite checks](descending_paths.py) independently compute the two minima by reversing all legal factor edges, and check the two starts at 1928 by forward search. [Bożek, *Exceptional autonomous components of Goldbach factorization graphs*](https://arxiv.org/abs/1909.09900).

## The gap in the reductio

If a dead start is among the large primes in the theorem, the set it reaches must contain *every* eligible prime up to $L^\delta$ as well as the distinct labels in the descending trees. Thus a closed set missing even one of those small primes can contain only the exceptional number of large starts in each interval. This uses $S=\varnothing$ and applies to any closed set of failures on any sufficiently large arch.

The construction forces distinct factors for a growing number of steps on an individual arch, even on arches that have prime pairs. The supply of smaller size intervals used by the proof is finite. Once it ends, none of the estimates guarantees that the next partner is prime or has a factor outside the vertices already reached. A different route would be to prove that on each remaining target at least one small reachable prime has a path to a pair, with a separate argument for targets having no eligible prime up to the cutoff. The finite example shows why several small primes would have to be considered, and why a return to the same dead primes cannot settle that question.

