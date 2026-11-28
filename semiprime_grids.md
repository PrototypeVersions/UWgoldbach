# What a counterexample would force in the factor graph

Let $N$ be even. From a prime $p$ with $2<p<N-1$ and $(p,N)=1$, the search stops successfully if $N-p$ is prime. Otherwise it may move to any prime divisor of $N-p$. Call $p$ **dead** if no sequence of these moves reaches a prime partner. A dead vertex can occur even when $N$ has a Goldbach representation. On a counterexample every eligible vertex would be dead.

Suppose $N=p+ab$ with $p,a,b$ prime and $a<b$. At $p$ the entire list of choices is $a,b$. Put an edge between $a$ and $b$ for this representation. A **grid** consists of sets of primes $A,B$ such that every $a\in A,b\in B$ gives such an edge. Sections 1 and 2 give necessary conditions for a counterexample on the individual integer $N$. Section 3 tests how much failure can occur even on integers that satisfy Goldbach. Throughout, $L=\log N$. Constants and thresholds in asymptotic statements need not be practical.

## 1. Complete grids on a single hypothetical counterexample

**Proposition 1.** Fix $0<\epsilon<1/4$. For every sufficiently large even $N$ without a Goldbach pair, and every prescribed set $S$ of at most $N^{9/100}$ old labels, there are disjoint sets of primes $A,B$ outside $S$ with
\[
 |A|\ge \left\lfloor\frac{\epsilon\log N}{20\log\log N}\right\rfloor,\qquad
 |B|\ge N^{1/2-\epsilon}.
\]
For every $a\in A,b\in B$ we have $N^{1/10}<a<b$, and $p=N-ab$ is an eligible prime outside $S$ with $p,ab>N/L^4$. Every one of these distinct roots has exactly two children and both are dead.

**Proof.** The rough form of Chen's theorem gives $\gg N/L^2$ primes $p$ for which $N-p$ is a prime or a product of two primes exceeding $N^{1/10}$. The hypothesis removes the prime case. Restrict to $p, N-p>N/L^4$ at a cost $O(N/L^4)$. Remove squares at cost $O(\sqrt N)$ and primes dividing $N$ at cost $O(L)$. Any factor of $N-p$ is then coprime to $N$. Remove roots in $S$ and products touching $S$. A prescribed endpoint $v>N^{1/10}$ has fewer than $N^{9/10}+1$ possible cofactors, so these deletions cost $o(N/L^2)$. [Rough form of Chen's theorem, Theorem 12.11 and the sentence following it](https://www.ams.org/bookstore/pspdf/gsm-134-prev.pdf).

Orient each edge from its smaller to its larger endpoint and divide the two endpoints into dyadic intervals $[U,2U),[V,2V)$. Some box contains $\gg N/L^4$ edges. Since each edge has $ab<N$, we have $UV<N$. Its density $\rho$ relative to the full *integer* intervals is $\gg L^{-4}$. Also $U>N^{1/10}/2$, and $V>\sqrt N/(2L^2)$ because $b\ge\sqrt{ab}$.

For a bipartite graph with $M$ rows, $K$ columns and edge density $\rho$, choose $s$ distinct rows uniformly. The expected number of common columns is $\sum_j\binom{d_j}{s}/\binom Ms$, where $d_j$ is the column degree. Discrete convexity bounds this below by $K\binom{\lfloor\rho M\rfloor}{s}/\binom Ms\ge K(\rho/2)^s$ if $s\le\rho M/4$ and $\rho M$ is large. With $s=\lfloor\epsilon L/(20\log L)\rfloor$, the last quantity exceeds $N^{1/2-\epsilon}$ for large $N$. These selected rows and common columns are primes. The orientation enforces $a<b$ for every cross pair even if the dyadic intervals coincide. Unique factorization makes every root distinct. This proves the assertion.

A possible reductio would bound the largest balanced grid consisting entirely of dead vertices, uniformly for large $N$, by $o(\log N/\log\log N)$. Even a proof that three dead rows can never have three common dead columns on sufficiently large arches would suffice to eliminate sufficiently large exceptions. A finite range below the resulting threshold would still need to be accounted for.

## 2. Testing one candidate summand with all its neighbors

Fix a prime $a\nmid N$. Suppose $b$ and $p=N-ab>\sqrt N$ are prime. For every prime $r\le\sqrt{N-a}$,
\[
 b\equiv1\pmod r \quad\Longrightarrow\quad r\nmid N-a.
\]
Indeed $N-a\equiv N-ab=p\pmod r$ and $p>r$. If the available columns $b$ supply this residue for every trial prime $r$, the integer $N-a>1$ is prime. Conversely, every true trial divisor of $N-a$ is necessarily absent from the coverage. This is an exact test wherever it certifies primality.

**Proposition 2.** There is an absolute $\eta>0$ such that for every sufficiently large even counterexample $N$ one can choose an eligible prime $a<N^{1/2-\eta}$ with the following properties. Write $V=N/a$, $g=N/\varphi(N)$, and let $B_a$ contain the primes $b>a$ for which $p=N-ab$ is prime and $p,ab>N/L^4$. Then
\[
 |B_a|\gg \frac{gV}{L^2\log L}>N^{1/2+\eta/2}.
\]
Among the primes $r\le\sqrt{N-a}$, let $U_a$ consist of the ones for which no $b\in B_a$ is $1\bmod r$. Then
\[
 \sum_{r\in U_a}\frac1r\ll 1+\log\log\log N .
\]
The trial primes together have reciprocal sum $\log\log N+O(1)$. The result controls the fraction of this *reciprocal sum*. A single missing divisor can still prevent $a$ from giving a prime pair.

**Proof of the degree bound.** The quantitative Chen theorem yields $\gg gN/L^2$ representations. Its singular factor is comparable to $g$ by the convergence of $\prod_{\ell>2}(1+O(\ell^{-2}))$. As in section 1 we can remove end intervals, squares and $p\mid N$. Write each surviving composite as $ab$ with $a<b$. For any fixed such $a\le\sqrt N$, the upper-bound sieve for the two forms $b,N-ab$ gives
\[
 |B_a|\ll \frac{gN}{aL^2}.
\]
Here $V\ge\sqrt N$, $b>V/L^4$, and $p>N/L^4$. The sieve forbids two residues at generic primes and one at primes dividing $aN$. The correction at $a$ is bounded absolutely and the correction at primes dividing $N$ is $O(g)$. This proves the displayed estimate with a uniform constant. [Bordignon, Johnston and Starichkova, Theorem 3](https://arxiv.org/pdf/2207.09452) · [Koukoulopoulos, Theorem 18.11(a)](https://dms.umontreal.ca/~koukoulo/documents/publications/primes.pdf).

For $0<\eta<1/10$, the sum of $1/a$ over primes $N^{1/2-\eta}\le a\le\sqrt N$ is $O(\eta+1/L)$, by the prime-counting upper bound applied on dyadic intervals. Thus an absolute choice of $\eta>0$ small enough leaves $\gg gN/L^2$ edges with $a<N^{1/2-\eta}$. Since $\sum_{a\le\sqrt N,\ a\ {\rm prime}}1/a\ll\log L$, one such $a$ satisfies the claimed lower bound. It is coprime to $N$ because $p$ is.

**Proof of the coverage bound.** Put $z=V^{1/1000}$. Let $T$ be the missed primes $\ell\le z$ with $\ell\ge5$ and $\ell\nmid aN(N-a)$. Begin with the two-form sieve just used. For each $\ell\in T$ forbid the extra residue $1$. It differs from both usual residues $0,N/a\bmod\ell$ because $\ell\nmid a(N-a)$. Every $b\in B_a$ survives these restrictions, as both primes in the two forms exceed $z$. Compared with the ordinary local survival factor the new factor is multiplied by $1-1/(\ell-2)$. The dimension-at-most-three upper-bound sieve yields
\[
 |B_a|\ll\frac{gV}{L^2}\prod_{\ell\in T}\left(1-\frac1{\ell-2}\right)
 \ll\frac{gV}{L^2}\exp\!\left(-\sum_{\ell\in T}\frac1\ell\right).
\]
For detail, the Chinese remainder theorem gives discrepancy at most $3^{\omega(d)}$ for a squarefree modulus $d$ on the integer interval of length $\lfloor V\rfloor$. Sieve at level $V^{1/2}$ and cutoff $z$. The total discrepancy, even with a fixed exponential weight in $\omega(d)$, is $O(V^{1/2}(\log V)^C)$ for some absolute $C$. This is absorbed into the main bound since the local product is $\gg(\log V)^{-3}$. The dimension bound is uniform in the choice of $T$. Comparison with the degree lower bound gives $\sum_{\ell\in T}1/\ell\le\log\log L+O(1)$.

The primes dividing $aN(N-a)\le N^3$ have combined reciprocal sum $O(1+\log\log L)$: below $L^2$ use Mertens' theorem, and above $L^2$ there are $O(L)$ such primes. The excluded primes below 5 cost $O(1)$. Finally $z\ge N^{1/2000}$, so the primes from $z$ to $\sqrt N$ have reciprocal sum $O(1)$. Adding these contributions proves the assertion.

**Many simultaneous candidates.** On the same hypothetical counterexample, at least $cN^{1/10}/g$ distinct candidate primes $a$ each have more than $\sqrt N$ witnesses and each obey the reciprocal-sum bound above, for an absolute $c>0$. To see this, use the rough Chen count of section 1, whose lower bound is $\gg N/L^2$, and discard $a\ge N^{1/2-\delta/g}$ for a sufficiently small absolute $\delta>0$. The two-form upper bound and the dyadic reciprocal estimate show that this costs $O((\delta+g/L)N/L^2)$. Here $g\ll\log L$ by Mertens' theorem and the usual split of the prime divisors of $N$ at $L^2$. The remaining primes $a$ lie between $N^{1/10}$ and $N^{1/2-\delta/g}$, where their total reciprocal sum is bounded absolutely. Discarding all $a$ with $|B_a|<c_1 N/(aL^2)$ costs at most $O(c_1N/L^2)$. For sufficiently small $c_1>0$ there are still $\gg N/L^2$ edges. Each surviving $a$ contributes at most $O(gN^{9/10}/L^2)$ edges, giving the asserted number of distinct $a$. Each has degree at least $c_1\sqrt N\exp(\delta L/g)/L^2>\sqrt N$. Repeating the extra-residue sieve gives $\sum_{\ell\in T}1/\ell\le\log g+O(1)$, and summing the remaining trial primes costs $O(1+\log\log L)$ as before. In particular a single exceptional row cannot by itself account for the necessary conditions.

**Where one missing prime matters.** Take $N=3484$ and $a=3$. With the simple cutoff $p=N-3b>\sqrt N$, there are 77 prime columns $b$ with prime $p$. Of the 17 trial primes up to $\sqrt{3481}=59$, exactly 16 occur as divisors of some $b-1$. The one missed prime is 59, and $3481=59^2$. Thus even having more than $\sqrt N$ witnesses and missing only one trial prime can leave a composite partner. The example concerns a single seed on a genuine Goldbach arch.

The missed divisor gives the search a productive next move on this example. From $3$ go to $59$. Since $3484-59=3425=5^2\cdot137$, take the alternative factor $137$. Its partner $3347$ is prime. Thus the search reaches $137+3347=3484$ in two moves from the candidate where the trial-divisor estimate fell short.

## 3. Large grids can fail for two full steps on genuine Goldbach arches

**Proposition 3.** For all sufficiently large $X$, there are $\gg X$ even $N\in[X,3X]$ having a Goldbach pair and a grid with both sides of size at least $c\log X/\log\log X$, for an absolute $c>0$. Starting at any grid root $p=N-ab$, none of the vertices attainable with zero, one, or two factor moves has a prime partner. At each endpoint $a,b$, taking only the least prime factor enters the cycle $3,5,3,\ldots$.

**Proof.** Choose primes
\[
 \sqrt X/10<a<\sqrt X/8,\qquad \sqrt X/5<b<\sqrt X/4,\qquad X<p<2X
\]
with $a,b\equiv17\bmod30$ and $p\equiv19\bmod30$. The prime number theorem for fixed progressions gives $\gg X^2/(\log X)^3$ triples. Put $N=p+ab$. Then $N\equiv8\bmod30$, $p>N/2$, and $N-a,N-b$ are large odd multiples of 3. The least factors of $N-3$ and $N-5$ are respectively 5 and 3.

Discard triples with some $q\mid N-v$ prime such that $N-q$ is prime, for $v=a$ or $v=b$. To bound the cost fix $a,b,v$ and let $w$ be the other endpoint. For $q\le\sqrt X$ put $N=v+kq$. Sieve the two forms in $k$
\[
 qk-v(w-1),\qquad qk+v-q.
\]
Their determinant has absolute value $q(ab-q)>0$ for large $X$. The number is $O((X/q)(\log\log X)^2/(\log X)^2+1)$ per $q$. The interval length is comparable to $X/q\gg\sqrt X$, so this bound is uniform. Sum using $\sum_{q\le\sqrt X,\ q\ {\rm prime}}1/q\ll\log\log X$.

For $q>\sqrt X$ we instead fix $2\le k=(N-v)/q\le3\sqrt X$. The lower bound holds because $N-v$ is composite. Sieve the three forms in $q$
\[
 q,\qquad kq-v(w-1),\qquad (k-1)q+v.
\]
They have distinct rational roots. The determinant of the last two has absolute value $kv+(k-1)v(w-1)>0$. The count per $k$ is $O((X/k)(\log\log X)^3/(\log X)^3+1)$. In both applications, the upper-bound sieve for $h=2,3$ forms has an exceptional local factor $\ll(\log\log X)^h$: the product of the nonzero slopes and pairwise determinants is $X^{O(1)}$, whose prime divisors contribute at most this factor by Mertens. A nonprimitive form or a fixed prime obstruction allows at most $O(h)$ exceptional arguments, since a form then has to equal the fixed prime. Small values of a form are also harmless here: the required prime values are $\gg\sqrt X$, including $N-q$ because $k\ge2$. Summing $1/k$ costs $O(\log X)$. Together the deletions are $O(X(\log\log X)^3/(\log X)^2)$ per fixed pair. There are $O(X/(\log X)^2)$ endpoint pairs. Thus we retain $\gg X^2/(\log X)^3$ triples on which every allowed second factor move still gives a composite partner.

Write $E_N$ for the number retained on target $N$, and $g(N)=N/\varphi(N)$. For fixed $N$ and $a$ in our interval, sieving $b,N-ab$ on the prescribed interval for $b$ gives $O(g(N)\sqrt X/(\log X)^2)$ possibilities. When $a\mid N$ there are no possibilities. Summing over the prime $a$ yields $E_N\ll g(N)X/(\log X)^3$. Also $\sum_{N\le3X}g(N)^2=O(X)$ by expansion over squarefree divisors, since $\prod_\ell(1+((1-1/\ell)^{-2}-1)/\ell)$ converges. It follows that $\sum E_N^2\ll X^3/(\log X)^6$. Targets with $E_N$ below a sufficiently small constant times $X/(\log X)^3$ account for at most half the retained triples. Cauchy–Schwarz on the other targets gives $\gg X$ targets above that threshold.

Only $o(X)$ even integers in the range lack a Goldbach representation, by the classical exceptional-set theorem. Remove them. On each remaining target the factor box has integer sides of lengths comparable to $\sqrt X$ and density $\gg(\log X)^{-3}$. The common-column argument of section 1 supplies the claimed grid. The construction controls the first two moves on each of these targets. [Survey of the Goldbach exceptional set](https://arxiv.org/abs/2607.27282).

## 4. Exhaustive failure on the small known examples

Bożek reports exactly six exceptional autonomous components on six different arches through $10^8$. For the search on eligible primes, a dead start has a finite forward closure and hence a terminal strongly connected component. Its outgoing edges in the search correspond to incoming edges in Bożek's graph. Each vertex in it has a composite partner, and a single vertex cannot form a closed component because $p\mid N-p$ would force $p\mid N$. Thus the six arches suffice for this finite comparison. We used Bożek's tabulation to select the arches and independently computed the dead starts and grids on each one. [Bożek, *Exceptional autonomous components of Goldbach factorization graphs*](https://arxiv.org/abs/1909.09900).

| $N$ | 128 | 1718 | 1862 | 1928 | 2200 | 6142 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Largest balanced grid of dead starts | 1 | 2 | 2 | 2 | 1 | 2 |

The test even allows either orientation of an edge in constructing the two sides. At $1718$, the rows $3,5$ and columns $53,137$ give four prime roots $1559,1307,1453,1033$. Backtracking from any of the four exhausts every option. A restart elsewhere can find $601+1117=1718$. At $1178$, rows $5,11$ and columns $17,29$ also fail through two moves, yet full backtracking from each of the four roots reaches $7+1171$.

Run [semiprime_grids.py](semiprime_grids.py) with Python 3 to reproduce the table and the examples at $1178,1718,3484$.

## The remaining question

For a collection of candidate primes $a$, an actual divisor $r\mid N-a$ forces all columns in that row to avoid $1\bmod r$. Proposition 2 makes it inexpensive in reciprocal weight to describe the missed trial primes, but a divisor near $\sqrt N$ has very small weight. A proof using this route must control the simultaneous occurrence of actual divisors across different rows. One exact sufficient inequality is
\[
 \sum_{a\in A}\ \sum_{\substack{r\in U_a\\ r\mid N-a}}1 < |A|
\]
for some nonempty family of eligible candidates on each target, using only trial primes in $U_a$. A composite partner always contributes at least one to the sum. The congruence $r\mid N-a,\ r\mid N-a'\Rightarrow r\mid a-a'$ restricts repeated divisors across rows. It still permits distinct large divisors at distinct rows. Neither the grid argument nor the coverage bound rules this out. The binary Goldbach conjecture remains open.

