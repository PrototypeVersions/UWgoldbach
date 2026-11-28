# Which prime pairs can a restart reach?

Fix an even target $N$. At a prime $p$ with composite partner, the ordinary rule draws an arrow to each distinct prime factor of $N-p$. A prime partner ends the search. Vertices are odd primes $p<N-1$ coprime to $N$. We count a midpoint pair separately when it lies outside this vertex set. All assertions concern the ordinary factor rule in the drafts.

## A pair with exactly four possible starting primes

At $N=6142$ the right-side restart at 3319 gives
$$
6142-3319=3\cdot941,\qquad 6142-941=7\cdot743,\qquad 6142-743=5399\quad\text{(prime)}.
$$
Complete searches from 3 and 7 both fail. Thus at each of the first two steps, taking the smallest factor alone misses this pair. Ordinary backtracking from 3319 returns $743+5399$.

Only 3319, 941, 743 and 5399 can start a path to that particular pair. A possible parent of $q$ is $N-jq$, with odd $j\ge3$. For 941 the only positive possibilities are 3319 and $1437=3\cdot479$. For 743 they are $3913=7\cdot559$, $2427=3\cdot809$ and 941. Both 3319 and 5399 exceed $N/3$, so neither has a parent. Among right-side restarts, exactly 3319 and 5399 can lead to this pair. A search from another seed can still find a different pair.

There is a second example at $N=2200$, with $1249\to317\to269$ and $269+1931=2200$. The two examples illustrate a construction with many occurrences.

### Construction on almost every arch

**Theorem.** For a density-one set of even $N$, at least $N/(\log N)^5$ distinct Goldbach pairs each have exactly four possible starting vertices, with one right-side start reaching the pair by two ordinary factor steps. The two other possible starts on the path are the middle vertex and the left endpoint of the pair. The right endpoint is the fourth start. The theorem counts possible paths even when a search might choose a different winning branch first. Failure of the two smallest branches is verified separately for the 6142 example.

First take $N$ coprime to 21, and look for four primes
$$
 t,\quad q=N-7t,\quad b=N-3q=21t-2N,\quad r=N-t
$$
with $N/7<q<N/6$, $t\equiv -N\pmod3$, and $3t\equiv N\pmod7$. Every such tuple has the required property for large $N$. The only possible parents of $q$ are $b$ and $N-5q$, and the latter is divisible by 3. The possible parents of $t$ have multipliers 3, 5 and 7. The first two candidates are divisible by 7 and 3 respectively, and the last is $q$. Here all blocked positive candidates grow proportionally to $N$. The root $b>N/2$ and the terminal partner $r>N/2$ have no parents.

**Where the smallest-factor walk is guaranteed to fail.** Restrict further to $N\equiv52\pmod{210}$. The least prime factor of $N-3$ is 7, since 7 divides it and 2, 3 and 5 do not. The least prime factor of $N-7$ is 3. For large $N$ the smallest-factor walk from each constructed root therefore goes $b\to3\to7\to3$, and from each middle vertex it goes $q\to7\to3\to7$. Almost every target in this progression has $\gg N/(\log N)^4$ different right-side roots of this kind. From each root unrestricted backtracking succeeds, and reaching its designated pair requires choosing the larger factor at both steps. At a general target in this progression, other branches can lead to other pairs. For 6142 the full searches from 3 and 7 fail as well. In the count below, fixing $N=52\bmod 210$ only adds a target restriction at 5, where at most four residues of $t$ are forbidden.

In the first 1,000 positive targets in this progression, from 52 through 209,842, the precise four-form construction gives zero roots on 952 arches, one root on 47, and two roots on one. Thus the asymptotic estimate cannot be read as a numerical guarantee in this range. A zero only concerns this restricted construction.

For this fixed pattern, almost every even $N$ coprime to 21 has $\gg N/(\log N)^4$ tuples. Here are the details of the count, including why the qualification on $N$ can ultimately be removed in density.

1. For general fixed odd primes $k,c$ put $q=N-ct$, $b=N-kq$ and $r=N-t$. Require $N/(2k+1)<q<N/(2k)$. For $X<N\le2X$ use a subinterval $aN<t<aN+\delta X$ of constant slice length, where $a=(1-1/(2k))/c$ and $\delta>0$ is sufficiently small. All four forms are distinct and comparable to $X$ in the constructions below. Count each prime with its logarithm. The first moment over $N$ uses four linear forms in $(N,t)$. The second uses eight forms in $(N,t,u)$ with independent copies $t,u$. All the coefficient vectors within each system are pairwise nonproportional. The finite-complexity linear-forms theorem therefore evaluates both moments. [Green and Tao](https://annals.math.princeton.edu/2010/171-3/p08) and [Tao and Teräväinen](https://arxiv.org/abs/2107.02158).
2. Congruence restrictions fixing $t$ as a function of $N$ at a fixed finite list of primes are allowed. Fix the target class modulo a product $W$ including all these primes, all primes through $w$, and those dividing any nonzero coefficient of $t$ or determinant of two forms. At primes dividing $W$, the local second moment is the square of the first since $t,u$ can be chosen independently with $N$ fixed. Outside $W$ the fraction of admissible $t$, divided by $(1-1/\ell)^4$, is $(1-4/\ell)/(1-1/\ell)^4$ if $N\ne0\pmod\ell$, and $(1-1/\ell)^{-3}$ otherwise. The two local weights differ by $O(1/\ell)$ and the second case has frequency $1/\ell$. Thus the normalized second-moment ratio over all remaining primes is $1+O(\sum_{\ell>w}\ell^{-3})$ in the limit at fixed $W$. The real factors cancel because the slice lengths are constant. The normalized first moment has a positive lower bound uniform in $w$ and the admissible residue, since the smaller generic local factors are $1+O(1/\ell^2)$ and the fixed local factors are positive. Chebyshev, followed by $w\to\infty$, gives weighted count $\gg X$ for almost every admissible target. Dividing by $O(\log^4 X)$ gives the claimed number of tuples. Proper prime powers change the normalized moments by $o(1)$ by counting possible values in each coordinate. More details of this argument are in [the earlier moment calculation](fixed_arch_routes.md).
3. For the concrete choice $(k,c)=(3,7)$ the stated congruences keep all four forms nonzero at 3 and 7. Take $t$ odd at 2. At every remaining prime at least 5, at most four residues are forbidden and no form is identically zero. Thus the positivity used above holds.
4. To cover a proportion of even targets arbitrarily close to one, choose large odd primes $k,c\equiv1\pmod3$ with $c>2k+1$. For each odd $3\le j\le2k-1$, $j\ne k$, reserve a different sufficiently large prime and impose $q\equiv N/j$ there. This blocks every other parent of $q$. For each odd $3\le h\le2c$, $h\ne c$, reserve another prime and impose $t\equiv N/h$ there. This blocks every other possible parent of $t$, since $t>N/(2c)$. Discard the bounded number of $t$ on which a blocked expression equals its assigned prime. The two sets of congruences are compatible by the Chinese remainder theorem.
5. Require $N$ coprime to $kc$ and to every reserved prime. For the first type of restriction, the ratios of $t,q,b,r$ to $N$ at the assigned residue are $(j-1)/(jc),1/j,(j-k)/j,1-(j-1)/(jc)$. For the second they are $1/h,1-c/h,1-k+kc/h,1-1/h$. All are nonzero rationals. In particular $(k-1)h=kc$ is impossible by parity. Choose each reserved prime large enough to preserve these facts. At 2 choose odd $t$. At 3 the four forms reduce to $t,N-t,t,N-t$, and an allowed $t$ exists for every $N$. At $k$ and $c$ the constant forms are units by the coprimality assumptions and $c>k$. At every other prime at least 5 at most four residues are forbidden. This verifies all local conditions.
6. Given $\epsilon>0$, choose $k,c$ and then the reserved primes so the sum of their reciprocals is below $\epsilon$. Dirichlet's theorem supplies arbitrarily large primes $1\pmod3$. Among even targets, at most an $\epsilon$ proportion is excluded in the limit. On almost all remaining targets the fixed construction supplies $\gg_{\epsilon} N/(\log N)^4$ tuples. Each gives a different pair because $t<N/2$. For any fixed $\epsilon$ the count eventually exceeds $N/(\log N)^5$. Letting $\epsilon$ tend to zero proves the theorem. The two moving variables in the moment argument are essential. It gives no individual-target lower bound.

## How much of the arch can all the factor steps reach?

Let $F(N)$ count distinct vertices that are the endpoint of at least one arrow from any eligible prime. Let $A(N)$ count unordered Goldbach pairs with at least one endpoint among those $F(N)$ vertices. These definitions include every possible seed and every branch before asking whether a particular search reaches the pair. Put $L=\log N$ and $L_2=\log\log N$. Uniformly in sufficiently large even $N$,
$$
 F(N)\ll \frac{N L_2^2}{L^2},\qquad A(N)\ll \frac{N L_2^3}{L^3}.
$$
Consequently almost every prime below $N$ has no incoming arrow, even when considering all seeds together. On any history with $s$ explicit starting vertices, the total number of visited vertices is at most $s+F(N)$. The bound concerns visits by ordinary moves, independently of any reverse inference used to certify additional failures.

**Proof.** Put $K=L^2$. There are $O(N/L^3)$ primes $q\le N/K$ by the elementary prime-counting upper bound. For any remaining incoming factor $q$ there is an odd $3\le j<K$ with $p=N-jq$ prime, $q\le N/j$ and $(j,N)=1$. The last condition follows since any common prime would divide $p$ and $N$, excluded by eligibility. Count the prime values of $q,N-jq$ on $1\le q\le N/j$. To bound $A(N)$ additionally require $N-q$ prime. Every pair counted by $A(N)$ has at least one such $q$.

For either system of $m=2$ or $3$ distinct primitive forms, the standard upper-bound sieve gives $O((N/j)L^{-m}L_2^{m-1})$ uniformly here. Indeed $\log(N/j)\asymp L$. Away from primes dividing $j(j-1)N$ there are $m$ forbidden residues (for two forms it suffices to use $jN$). Everywhere there is at least one, due to the form $q$. Ford's Theorem 2.5 bounds the correction by a constant times $(D/\phi(D))^{m-1}\ll L_2^{m-1}$ for $D=j(j-1)N$, using the classical maximal-order upper bound for $D/\phi(D)$. If the system is inadmissible modulo a prime, that prime is at most $m$. A simultaneous prime tuple must set one of the forms equal to that prime, giving at most $m$ exceptional arguments for the given $j$. Finally $\sum_{j<K}1/j=O(L_2)$, giving the estimates. [Ford, Sieve Methods, Theorem 2.5](https://ford126.web.illinois.edu/sieve2023.pdf).

The classical almost-all Goldbach asymptotic gives $\gg N/L^2$ unordered representations outside a density-zero set of even targets. Therefore on almost every arch a proportion tending to one of its Goldbach pairs have **neither** endpoint reachable by an ordinary factor step. Either endpoint can still be tested as an explicit restart. This is compatible with many successful paths to the smaller collection of reachable pairs, as in the construction above. [Bazzanella and Languasco, introduction](https://research.unipd.it/retrieve/7b5ce69e-71b8-4f24-a06f-cd5daf13a84f/B-L.pdf).

At one million the exact numbers are 78,496 eligible primes, 14,111 possible factor targets, 5,402 unordered Goldbach pairs and 1,843 pairs with a reachable endpoint. Thus 3,559 pairs can be found only by starting at an endpoint. This is a count on one arch. The sieve bounds have no specified numerical constant at this scale.

## Exact loss after a failed restart

Call a vertex dead if every ordinary path from it misses a prime pair. In the directed graph on dead vertices, group mutually reachable vertices into strongly connected components. Mark a component cyclic if it contains a directed cycle. For a dead vertex $p$, let $C(p)$ be the set of cyclic components reachable from it, including its own if cyclic. Every dead vertex has a child, hence $C(p)$ is nonempty.

If $K$ is the set of cyclic components already visited in full failed searches, it contains every cyclic component reachable from a member. After also repeatedly certifying any parent whose children all have certified failures, the exact set of certified failures is
$$
 S_K=\{p\text{ dead}: C(p)\subseteq K\}.
$$
Every cyclic component in $K$ was visited in full, and every other component in the formula is an acyclic singleton. Processing those singletons from children to parents certifies them. Conversely an untouched cycle always retains an uncertified child at each vertex of that cycle, so reverse propagation alone cannot certify its first vertex or a path leading to it. A further failed restart at $r$ replaces $K$ by $K\cup C(r)$. This describes the effect of the entire search, independently of which factor goes first.

For the previous [fresh-factor estimate](simultaneous_escape.md), let $a_q(B)$ be $\log q$ times the sum of multiplicities of $q$ in $N-b$ over eligible primes $B\le b<2B$, taking $a_q=0$ for $q\le B^{9/10}$. The residual weight for a saturated failed history is exactly
$$
 D_{S_K}(B)=
 \sum_{q\ \mathrm{can\ reach\ a\ pair}}a_q(B)
 +\sum_{q\ \mathrm{dead}}a_q(B)\,\mathbf1_{C(q)\not\subseteq K}.
$$
A prime complement can also be a label in this formula. When $b$ is eligible its complement, if prime, is itself an eligible winning vertex. The formula distinguishes the weight that survives every failed history from the weight that disappears when its last reachable cycle is certified.

At $N=1862$, take $B=11$. The only eligible rows in $[11,22)$ are
$$
 1862-11=3\cdot617,\qquad 1862-13=43^2,\qquad 1862-17=3^2\cdot5\cdot41 .
$$
From an empty history the counted weight is $\log(617\cdot43^2\cdot41)$. A single ordinary restart at 977 exhausts 29 vertices with no pair, including 617, 43 and 41. The residual weight is exactly zero, even before reverse propagation. In the adjacent band $[22,44)$ the surviving labels are 73, 613 and 1831. The arch has $631+1231=1862$. These concrete bands test the loss mechanism. They do not disprove a claim about a positive proportion of bands in an asymptotic power range.

For the six targets of Bożek's exceptional-component computation the numbers of cyclic components in our dead graph are respectively 1, 1, 2, 2, 1 and 3, at $N=128,1718,1862,1928,2200,6142$. Their numbers of distinct saturated histories, including the empty one, are 2, 2, 3, 3, 2 and 5. The script checks every transition from every such history against full backtracking followed by repeated reverse propagation. These cyclic components include components with outgoing edges and thus need not themselves be autonomous components in Bożek's terminology. [Bożek](https://arxiv.org/abs/1909.09900).

For a reductio, a fresh prime that can only be visited by starting there can remain even when other branches are exhausted. Its existence alone imposes no condition on whether its partner is prime. One fixed-target goal is to use the distribution of $N-b$ to force positive residual factor weight in at least one band after the largest possible failed history. The exact formula shows what this would have to establish. The positive construction above does so for its linear-size labels on almost every target. Whether one can force any surviving label on each sufficiently large target remains open.

[Run the exact counts and verify the paths](restart_losses.py)
