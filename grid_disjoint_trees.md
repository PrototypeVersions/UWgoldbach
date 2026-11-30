# How many grid branches can avoid merging?

Fix an even target $N$. A vertex is an odd prime $p<N-1$ coprime to $N$. If $N-p$ is prime, the search stops at a Goldbach pair. Otherwise its children are all the distinct prime factors of $N-p$. A semiprime grid has disjoint prime rows $a$ and columns $b$ with a prime root $N-ab$ at every intersection. We orient edges by $a<b$. From each root one can enter the factor tree of either endpoint in one move.

## Disjoint binary trees on one arch

**Theorem.** Put $L=\log N$ and $H=\log\log N$. There is an absolute constant $C$ with the following property. Uniformly for integers $d\ge1$ with $d2^d\le H/\log H$, put
$$
 k=2^d,\qquad W=Ck,\qquad
 A=10^{-3}L\exp\big(-d(W+20)\big),\qquad Y=e^A.
$$
On every sufficiently large even Goldbach counterexample, and for any prescribed set $S$ of at most $Y$ old prime labels, there is a complete semiprime grid with at least
$$
 \left\lfloor\frac{A}{100H}\right\rfloor\text{ rows}
 \qquad\text{and}\qquad
 \left\lfloor Y^{1/2}\right\rfloor\text{ columns}.
$$
From **each row and each column**, a full binary tree of depth $d$ can be selected using only ordinary factor moves. All the trees are vertex-disjoint, including their first and last levels. Each edge in a tree strictly decreases the prime label. All grid labels and tree vertices avoid $S$. The descendant labels below the endpoints lie between $Y$ and $N^{1/1000}$. On the hypothetical counterexample every vertex in every tree is dead.

For fixed $d$, the number of disjoint trees is at least a fixed positive power of $N$. The largest allowed $d$ is asymptotic to $\log_2 H$, and even there we have $A=L^{1-o(1)}$. Thus we can force growing depth and more than $\exp((\log N)^{1-\epsilon})$ disjoint trees for any fixed $\epsilon>0$, for sufficiently large $N$. An [earlier construction](descending_paths.md) obtained growing depth with disjoint trees for a number of endpoints bounded by a power of $\log\log N$. The new ingredient is a uniform bound on how many endpoints can reach a specified label through the selected size intervals.

### Finding enough choices in separate size intervals

Use the coordinate $x=\log\log q$ for prime labels $q$. Let $I_j$, for $1\le j\le d$, denote the interval of labels with $x$ between
$$
 \log A+(d-j)(W+20)
 \quad\text{and}\quad
 \log A+(d-j)(W+20)+W.
$$
Choose half-open intervals to fix the endpoints. The bottom interval starts at $Y$. The largest label in $I_1$ is at most $N^{1/1000}$. There is a gap of 20 in $x$ from any child interval to the next larger parent interval. Consequently if $q\in I_{j+1}$ and $u\in I_j$, then $q\le u^{e^{-20}}<u^{1/1000}$.

In each interval use only full dyadic subintervals. The discarded end pieces have combined reciprocal prime mass $O(1/\log Y)$ by the prime number theorem. The full reciprocal mass in an interval is $W+o(1)$ by Mertens' theorem, uniformly in the allowed ranges. Removing $S$ costs at most 1, and removing prime factors of $N$ costs $O(L/Y)$.

Mark all remaining eligible primes at the bottom. Proceed upward, marking primes that have at least $k$ marked children in the next smaller interval. The marked primes in every interval have reciprocal mass at least $W/4$. Here is the induction. For a full dyadic interval $[D,2D)$ of parents let $Q$ be the marked children in the next interval and let $\mu=\sum_{q\in Q}1/q$. Each $q\in Q$ is smaller than $D^{1/1000}$, and $N-u>q$ for all these parents. For a fixed subset $T\subseteq Q$, count primes $u$ avoiding the additional class $N\bmod q$ for all $q\in T$. This class is distinct from 0 because the marked children are eligible. The upper-bound sieve gives
$$
 \ll \frac{D}{\log D}\prod_{q\in T}\left(1-\frac1{q-1}\right).
$$
The sieve has dimension at most two, its discrepancies are at most $2^{\omega(m)}$ for squarefree $m$, and the level $D^{1/2}$ absorbs their sum. Retaining each member of $Q$ independently with probability $1/2$ shows that primes with fewer than $k$ children in $Q$ are at most
$$
 \ll \frac{D}{\log D}\,2^k e^{-\mu/2}.
$$
For $\mu\ge W/4$, the last multiplier can be made arbitrarily small by taking the absolute $C$ large. In each bin the ratio of largest to smallest reciprocal weight is at most two. Summing over the full bins and subtracting the losses from $S$ and factors of $N$ gives the induction. The cutoffs tend to infinity uniformly since $d(W+20)=o(H)$. [Koukoulopoulos, *The Distribution of Prime Numbers*, Theorem 18.11](https://dms.umontreal.ca/~koukoulo/documents/publications/primes.pdf)

### Putting the choices on both grid sides

As in [the distinct-child grid theorem](grid_fresh_factors.md), the rough form of the quantitative Chen estimate gives $\gg gN/L^2$ edges on a hypothetical counterexample, with $g=N/\varphi(N)$, endpoint labels between $N^{1/8}$ and $N^{7/8}$, and $N-ab,ab>N/L^4$. Roots in $S$ cost at most $|S|$. An endpoint in $S$ costs at most $N^{7/8}$ edges per label, so these losses are $o(N/L^2)$. [Bordignon, Johnston and Starichkova, Lemma 37 and Section 9](https://arxiv.org/pdf/2207.09452)

We can also discard every edge for which either endpoint has fewer than $k$ marked children in $I_1$. To check the cost, fix the other endpoint $u$ and put $V=N/u$. Use the same count as in the distinct-child grid theorem, sieving the two forms $v$ and $N-uv$ over $1\le v\le V$. For marked $q\in I_1$ with $q\nmid u-1$, avoiding $N\bmod q$ removes a third class, distinct from $0$ and $N/u$. The primes dividing $u-1$ cost $o(1)$ reciprocal mass because all marked primes exceed $Y$. The two-form product is $O(g/L^2)$, and random thinning with the extra classes bounds the deficient incidences for this $u$ by
$$
 \ll \frac{gV}{L^2},2^k \exp(-W/8+o(1)).
$$
The implied constant is uniform since $V\ge N^{1/8}$ and the child moduli are below $N^{1/1000}$. Sum over the two endpoint roles using $\sum_{N^{1/8}\le u\le N^{7/8},\ u\text{ prime}}1/u=O(1)$. Choosing $C$ large enough leaves $\gg gN/L^2$ edges.

Every endpoint of a retained edge has a binary tree of depth $d$. To select it, assign the children at each level one at a time. The whole level needs at most $2^d=k$ labels and each parent offers at least $k$ choices. The different levels lie in disjoint intervals. Choose one such tree for each eligible endpoint of the retained graph before looking for a disjoint collection.

### How many starts can reach one specified prime?

Suppose the eligible prime $q$ lies in $I_j$, and fix a dyadic interval $[U,2U)$ of initial endpoints in the Chen range. Count prime starts that can reach $q$ by passing through $I_1,\ldots,I_j$ in order. If $j=1$, all possible parents satisfy $p\equiv N\pmod q$. Brun–Titchmarsh gives $O(U/(q\log U))$ eligible parents, since $q$ is much smaller than $U$.

For a later step, all possible prime parents $v\in I_{j-1}$ again lie in one class modulo $q$. Apply Brun–Titchmarsh in dyadic bins. The gap between intervals makes $q$ smaller than the $1/1000$ power of each bin's left endpoint, so
$$
 \sum_{\substack{v\text{ prime in } I_{j-1}\\v\equiv N\ (q)}}\frac1v\ll \frac{W+1}{q}.
$$
Indeed a bin starting at $D$ contributes $O(1/(q\log D))$. Summing over the bins costs $O(1+\log(\log D_{\max}/\log D_{\min}))=O(W+1)$. Induction now bounds the total number of starts that can use $q$ by
$$
 \ll \frac{U}{q\log U}\big(C_1(W+1)\big)^{j-1}
 \tag{1}
$$
for an absolute $C_1$. This counts all band-restricted paths, so it applies to the selected trees regardless of how they were chosen. [Brun–Titchmarsh inequality, Rudnick's sieve notes](https://www.math.tau.ac.il/~rudnick/courses/sieves2015/BrunTitchmarsh.pdf)

### Selecting the grid without overlaps

For dyadic endpoint boxes $[U,2U)\times[V,2V)$ with retained edges, we have $UV<N$. The sum of $UV$ over all such boxes is $O(NL)$ by a geometric sum in $V$ for each $U$. Thus the total number of prime pairs in the boxes is $O(N/L)$. Some box has retained edge density $\rho\gg1/L$ relative to all its primes. Let $M$ and $K$ be its prime row and column counts, and put $s=\lfloor A/(100H)\rfloor$.

Choose $s$ distinct rows uniformly. Discrete convexity applied to the column degrees gives an expected common neighborhood of at least
$$
 K\binom{\lfloor\rho M\rfloor}{s}/\binom{M}{s}\ge K(\rho/2)^s\ge K e^{-A/50}
$$
for large $N$. Here $s\le\rho M/4$ since $U\gg N^{1/8}$, and $\rho/2\ge L^{-2}$. A row without a selected tree has degree zero. If two selected row trees intersect, a descendant label of one appears in the other. By (1), for each fixed row with a tree, the number of other rows that can share one of its descendants is at most
$$
 M\,\frac{2^{d+1}(C_2(W+1))^d}{Y}.
$$
Thus the probability of any intersecting pair among the $s$ rows is $Y^{-1+o(1)}$, by a union bound. Such row selections contribute at most $K Y^{-1+o(1)}$ to the expected number of common columns. There are therefore $s$ rows with disjoint trees and at least $K e^{-A/40}$ common columns.

Keep these rows and choose the columns greedily. Per reserved descendant label, (1) excludes at most $K(C_2(W+1))^d/Y$ columns. Until $\lfloor Y^{1/2}\rfloor$ columns have been chosen, the row and column trees together have at most $(s+Y^{1/2})2^{d+1}$ reserved labels. They exclude at most $K Y^{-1/2+o(1)}$ columns, smaller than the supply $K e^{-A/40}$. A previously chosen column is excluded by its own descendants. The orientation ensures that row and column labels are distinct even if their dyadic intervals match. Descendants lie below the entire endpoint range, and the grid roots exceed every endpoint for large $N$. This completes the proof.

## Exact examples

At $N=25{,}826{,}780$, take rows $1549,2143$ and columns $2917,3169$. The prime grid roots, read row by row, are $21308347,20917999,19575649,19035613$. The four depth-two trees below have 28 distinct labels. Within each list of grandchildren, the first two are the children of the first child and the last two belong to the second child.

| Endpoint | Children | Grandchildren |
|---:|---|---|
| 1549 | 47, 163 | 3, 29, 43, 139 |
| 2143 | 251, 751 | 19, 53, 157, 271 |
| 2917 | 941, 2111 | 13, 17, 409, 1619 |
| 3169 | 773, 3037 | 31, 137, 11, 37 |

The trees are decreasing. The chosen leaves $13,157,271,409$ have prime partners. The example shows that disjointness can occur on an arch with Goldbach pairs.

For a fully trapped merger, take $N=6142$ and the closure of 3 as the old set. The dead prime $3089$ has precisely the two children $43$ and $71$. The branch from $43$ goes through $107$ back to $71$, so these two choices can merge even outside the old set. Both can then reach $467$, whose only children are back in the old set. This example concerns a single starting vertex. [Exact checks](trapped_grid_cycles.py)

The theorem forces a large collection of distinct paths through the selected range of labels. Other paths may already meet, and the selected paths can still enter the same closed region after leaving the last interval. The remaining problem is to constrain the behavior after that descent, where many distinct prime labels can feed into the same small factors.
