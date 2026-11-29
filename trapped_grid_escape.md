# When nine semiprime starts can be trapped

Fix an even target $N$. The vertices are the odd primes $v<N-1$ coprime to $N$. At $v$ stop if $N-v$ is prime. Otherwise its children are all the distinct prime factors of $N-v$. A vertex is **dead** if no allowed path reaches a prime partner. A grid has disjoint nonempty sets of prime labels $A,B$ and eligible prime roots $p_{ab}=N-ab$ for all cross pairs. Every root has exactly two children. Consequently all roots are dead **if and only if every member of $A\cup B$ is dead**. More precisely the dead roots form the rectangle of dead rows times dead columns. On a three-by-three grid their number is one of $0,1,2,3,4,6,9$. This holds even when a root is itself an endpoint elsewhere.

A sufficiently large Goldbach counterexample would supply growing grids of this kind, by the rough Chen theorem and common-neighbor counting in [the previous grid argument](semiprime_grids.md). This note identifies a necessary condition for genuine trapping, constructs arbitrarily large grids exhibiting a false signal for trapping, and checks a further finite interval with all factors allowed. Whether fully trapped three-by-three grids occur on arbitrarily large targets remains open.

## An entire congruence class reduces to the start at 3

**Proposition 1.** If $N\equiv1\pmod3$, every eligible prime $p$ with $N-p$ the product of two primes reaches 3 in at most two moves. Repeated prime factors are allowed. On such a target a fully trapped grid forces 3 to be dead.

If $p=3$ the path has length zero. If either factor of $N-p$ is 3, take that factor. Otherwise $p$ and both factors are nonzero modulo 3. Their product $N-p$ must be 2 modulo 3, since $p\ne0\bmod3$ and neither factor is 3. Exactly one factor $a$ is therefore 1 modulo 3. Now $3\mid N-a$ and $N-a>3$ because $N=p+ab$. The two moves are $p\to a\to3$. In a grid with all labels and roots greater than 3, the rows consequently all have one residue modulo 3, and the columns all have the opposite residue. Every vertex on the side in residue 1 has 3 as a direct child.

For instance, $178-101=7\cdot11$, $178-7=3^2\cdot19$, $178-3=5^2\cdot7$, and $178-5=173$ is prime. The path $101\to7\to3\to5$ illustrates why the search from 3 can matter even when 3 has a composite partner.

More generally, any forward-closed set of failures on this progression that omits 3 consists entirely of primes $v\equiv2\pmod3$. Otherwise $N-v$ would have the missing child 3. All prime factors of $N-v$ are then 2 modulo 3, while $N-v$ itself is 2 modulo 3. Its total number of prime factors with multiplicity is odd and at least three. Its least factor is at most $N^{1/3}$. Thus even a dead set elsewhere on the arch can avoid 3 only under this stronger factorization constraint. For $N\equiv2\pmod3$, a grid with roots and endpoints greater than 3 has both sides in the same residue. If this residue is 2 every root again reaches 3. Residue 1 allows both first moves to miss 3. For $3\mid N$, 3 is ineligible.

**How often the reduction certifies escape.** For large $X$, at least $(1/4+o(1))X\log\log X/\log X$ distinct even $N\in(X,2X]$ with $N\equiv1\pmod3$ have the following property. **Every** semiprime root on that target can reach a Goldbach pair within three moves, including when $N-3$ is composite.

Take primes $5\le q\le X^{1/10}$ with $q\equiv5\pmod6$. Count $N\equiv4\pmod6$, $N\equiv3\pmod q$ with $N-q$ prime. Then $3\to q$ is legal and $q$ is terminal. For each $q$, the prime $N-q$ is in a single reduced class modulo $6q$. Bombieri–Vinogradov at the two varying endpoints gives total incidence count asymptotic to
$$
 \frac{X}{\log X}\sum_{q\le X^{1/10},\ q\equiv5\ (6)}\frac{1}{2(q-1)}
 \sim \frac{X\log\log X}{4\log X},
$$
where the sum is over primes and the last step uses the prime number theorem in the fixed progression. For distinct $q,r$, the possible targets are in a single progression modulo $6qr$. In its parameter the two prime conditions have distinct roots except at primes dividing $6qr(q-r)$. The dimension-two upper-bound sieve on the interval of length $\asymp X/(qr)\gg X^{4/5}$ bounds the double count for this pair by $O(X(\log\log X)^2/(qr\log^2X))$. Indeed omitting primes of $6qr(q-r)$ costs $O((\log\log X)^2)$ by Mertens' bound, since this integer is $X^{O(1)}$. Summing costs $O(X(\log\log X)^4/\log^2X)$, smaller than the first moment. The first two inclusion-exclusion bounds give the stated count. This is a lower bound for the targets certified by the reduction, with no assertion of positive density. [Koukoulopoulos, Theorems 18.9 and 18.11](https://dms.umontreal.ca/~koukoulo/documents/publications/primes.pdf)

## Every fixed number of factor choices can give a false signal on the whole grid

**Proposition 2.** Fix an integer $K\ge1$ and $0<\epsilon<1/4$. There are arbitrarily large even $N$ with a prime grid having $|A|\gg_\epsilon\log N/\log\log N$, $|B|\ge N^{1/2-\epsilon}$, and $a,b\asymp\sqrt N$, $a<b$, $p_{ab},ab\asymp N$. Trying the first $K$ distinct factors at every vertex and backtracking to unlimited depth fails from **every root**. With unrestricted choices, every root reaches the *same* Goldbach pair in exactly two moves along a shortest path. At **each** of its two endpoints the $(K+1)$st distinct factor supplies this route. Thresholds may depend on $K$ and $\epsilon$.

### A closed set for the restricted search

Let $F$ be the first $K$ odd primes. For each $f\in F$ choose $K$ different primes $d_{f,j}>\max F$, all $-1$ modulo every member of $F$ and distinct across all choices. Write $D$ for their union. Choose a prime $t>\max D$ equal to 1 modulo every member of $F\cup D$. Dirichlet's theorem supplies the choices. Let $M$ be the product of the primes through $t$. Prescribe $N\equiv h\pmod M$ and **both** endpoint classes $a,b\equiv u\pmod M$ by the table.

| Prime dividing $M$ | $h$ | $u$ |
|---|---:|---:|
| $f\in F$ | $-1$ | $-1$ |
| $d_{f,j}$ | $f$ | $1$ |
| $t$ | $-1$ | $-1$ |
| all others, including 2 | $0$ | $1$ |

The three residues $u$, $h-u^2$, and $h-t$ are all units modulo $M$. For example, at a prime $d_{f,j}$ the latter two are $f-1$, and at a prime $f\in F$ they are $-2$. On any sufficiently large such target, the first $K$ factors of $N-f$ stay inside $F\cup D$ because its $K$ designated primes divide it and every undesignated prime up to $\max D$ outside that set divides $N$. The first $K$ factors of $N-d_{f,j}$ are exactly $F$. All these partners are composite. For an endpoint $v\equiv u\pmod M$ in the ranges below, the prime factors of $N-v$ through $t$ are exactly $F\cup\{t\}$. Thus the restricted search enters the closed set $F\cup D$. If $N-t$ is prime, selecting the next factor at either endpoint reaches the common pair. This extends the [one-seed construction](backtracking.md) to both children of every root. The arithmetic issue is to have all the prime roots simultaneously while keeping $N-t$ prime.

### Counting edges on targets with the designated prime partner

Take primes $a\in(\sqrt X/10,\sqrt X/8)$, $b\in(\sqrt X/5,\sqrt X/4)$, $p\in(X,2X)$ with $a,b\equiv u$ and $p\equiv h-u^2\pmod M$. Count those with $r=p+ab-t$ a prime in $(X,3X)$ in class $h-t\pmod M$. We give details of the estimate
$$
 \#\{(a,b,p,r)\}\gg_M X^2/(\log X)^4. \tag{1}
$$
This estimate averages over targets. It requires no conjecture about simultaneous primality of nine shifts on a specified target.

Weight each prime by its logarithm. Put $e(x)=\exp(2\pi i x)$, let $B(\alpha)$ sum $e(\alpha ab)$ over the weighted $a,b$, and let $P,R$ be the corresponding weighted linear prime sums. The weighted count is the integral of $B(\alpha)P(\alpha)\overline{R(\alpha)}e(-t\alpha)$ over one period. Write $Q=(\log X)^C$. On the complement of arcs $|\alpha-j/q|\le Q/X$, $q\le Q$, Dirichlet approximation gives a reduced fraction with $Q<q\le X/Q$ and error at most $q^{-2}$. The elementary rectangle estimate from [the earlier bilinear calculation](hidden_composites.md) gives here
$$
 |B(\alpha)|^2\ll X^2(\log X)^4
  \left(X^{-1/2}+q^{-1}+X^{-1/2}\log(2q)+(q/X)\log(2q)\right).
$$
The logarithmic weights cost at most $(\log X)^4$ after squaring. Restricting to progressions only changes the bounded coefficients. Taking $C$ large gives $|B|\ll X/(\log X)^4$ on the minor arcs. Each of $P,R$ has squared integral $O(X\log^2 X)$ by Parseval. Cauchy–Schwarz makes the total minor contribution $o(X^2)$.

On a major arc use Siegel–Walfisz in classes modulo $\operatorname{lcm}(M,q)$ and partial summation on each of the four variables. The elementary factors $e(\theta ab),e(\theta p),e(-\theta r)$ cost only powers of $Q$ when $|\theta|\le Q/X$. Since all prime variables exceed a fixed power of $X$, the total integrated error is $o_M(X^2)$ by taking an arbitrarily large logarithmic saving in Siegel–Walfisz. The main terms are the continuous interval integrals times their complete residue averages. Each prime progression gives a factor $1/\varphi(M)$. In the remaining normalized series the factors are as follows.

- For $\ell\nmid M$, the product $ab$ of two uniform units is uniform on the units. Each of the three complete averages (product, $p$, and $r$) at denominator $\ell$ is $-1/(\ell-1)$. Summing the remaining phase over primitive numerators gives $c_\ell(t)=-1$, since $t\mid M$. The local factor is $1+1/(\ell-1)^3$.
- For $\ell\mid M$, all four residues are prescribed compatibly with $ab+p-r-t=0$. Every numerator at denominator $\ell$ contributes 1, giving local factor $\ell$. Terms at $\ell^j$, $j\ge2$, vanish for every prime $\ell$ by uniform lifts in the linear $p$ variable (and by the vanishing prime-power Ramanujan sum for $\ell\nmid M$). The Chinese remainder theorem makes the coefficients multiplicative.

The resulting constant $\varphi(M)^{-4}M\prod_{\ell\nmid M}(1+(\ell-1)^{-3})$ is positive. Absolute convergence permits extension of the denominator sum. For the real integral, each linear interval transform has size $O(X/(1+X|\theta|))$ and the product-variable integral has size $O(X)$. The tail beyond $Q/X$ costs $O(X^2/Q)$ before the bounded arithmetic factor. Fourier inversion now gives the volume of $(a,b,p)$ in their boxes with $p+ab-t\in(X,3X)$, which is $\asymp X^2$ (indeed the whole box qualifies for large $X$). Removing the logarithmic weights proves (1). [Siegel–Walfisz in Koukoulopoulos, Chapter 12](https://dms.umontreal.ca/~koukoulo/documents/publications/primes.pdf)

There are $O(X/\log X)$ possible targets $N=r+t$. Hence for some $N\asymp X$ there are $\gg_M X/(\log X)^3$ different edges $(a,b)$. The two integer intervals have lengths $\asymp\sqrt X$, so the edge density is $\rho\gg_M(\log X)^{-3}$, even when counted among all their integers. Choose $s=\lfloor\epsilon\log X/(20\log\log X)\rfloor$ distinct rows uniformly. If the row interval has length $U$ and the column interval length $V$, the expected common-column count is at least $V\binom{\lfloor\rho U\rfloor}{s}/\binom Us\ge V(\rho/2)^s$ by convexity. This exceeds $N^{1/2-\epsilon}$ for large $X$. All the selected endpoints are prime, and unique factorization in the disjoint intervals makes the roots distinct. The congruences and the prime $N-t$ finish the proof.

### A nine-root witness

At $N=9{,}058{,}478$ take the following rows and columns. The entries are the primes $N-ab$.

| $a$ versus $b$ | 863 | 6,113 | 12,413 |
|---|---:|---:|---:|
| 23 | 9,038,629 | 8,917,879 | 8,772,979 |
| 233 | 8,857,399 | 7,634,149 | 6,166,249 |
| 443 | 8,676,169 | 6,350,419 | 3,559,519 |

At all six endpoints the first three distinct factors are $3,5,7$. The first two choices stay forever inside $\{3,5,23,111833,362339\}$ after entry. The third reaches $7+9{,}058{,}471=N$ from either side. The [exact check](trapped_grid_cycles.py) verifies primality, closure, and all nine roots with integer arithmetic.

## Testing full trapping without assuming a particular seed fails

Once a least-factor move is made from a composite partner, the new vertex is at most $\sqrt N$. Following least factors must therefore find a terminal or enter a cycle among the eligible primes through $\sqrt N$. A target has a fully dead vertex **if and only if** at least one of these cycles has a representative from which full backtracking fails. In one direction, a dead vertex leads to a dead cycle. In the other, a failing representative is itself dead. Since any two vertices of a cycle reach each other, one exhaustive test per cycle suffices. This also covers possible extra components disjoint from the start at 3.

The program compares its classification against independent reverse reachability from every terminal on all even targets from 8 through 2,000 and on the six reported exceptional arches. It also confirms their maximal balanced grid sizes $1,2,2,2,1,2$ in increasing target order. Bożek's search reported those six through $10^8$. [Bożek, *Exceptional autonomous components of Goldbach factorization graphs*](https://arxiv.org/abs/1909.09900)

Allowing all nine roots to be prime and counting **how many** of them can be dead gives a sharper finite test. For each triple of rows, intersect its three full prime-neighbor lists. If there are at least three columns, the maximum dead-root count for those rows is the number of dead rows times the smaller of 3 and the number of common dead columns. The lists have no loops, so the two sides are disjoint. The search permits either orientation of each edge.

| Target | 128 | 1,718 | 1,862 | 1,928 | 2,200 | 6,142 |
|---|---:|---:|---:|---:|---:|---:|
| Maximum dead roots within a complete three-by-three prime grid | no grid | 3 | no grid | no grid | 1 | 3 |

For example, at 6,142 take rows $3,23,47$ and columns $7,73,97$. The three roots in row 3 are genuinely dead. Each of the other six reaches $29+6113$. Thus 3 can be trapped while a single grid contains both kinds of starts.

I also checked all 100,000 even targets from 100,000,002 through 100,200,000, inclusive. There were 78,189 least-factor cycles across 69,646 targets. Full backtracking found an escape from every cycle. Thus no eligible vertex in this interval was fully dead. Combining this new interval and the six exact maxima with Bożek's earlier tabulation, **every three-by-three prime grid through 100,200,000 has at most three fully dead roots**. The portion through $10^8$ relies on Bożek's computation to identify every target that needs inspection.

```sh
python3 trapped_grid_cycles.py --controls
python3 trapped_grid_cycles.py 100000002 100200000
```

## What is left for the reductio

On $N\equiv1\pmod3$, a proposed unbounded construction now has to keep **every** factor reachable from 3 inside a terminal-free set. An exclusion proof can exploit both this restriction and the six endpoint factorizations. Proving 3 live on every sufficiently large target in this class would already give Goldbach on the class. A potentially weaker target is to show that when 3 is dead, the other branches from three rows and their three common columns cannot all be dead. The genuine trapped $2\times2$ example at $N=6142$ in this congruence class is a control against overstrong versions. For $N\equiv2\pmod3$, the all-residue-1 grid still needs a separate argument, as do multiples of 3. Proposition 2 explains why increasing a fixed factor cutoff on larger grids cannot certify full trapping. No upper bound on all fully trapped $3\times3$ grids for sufficiently large $N$, or unbounded construction of such grids, has been established.
