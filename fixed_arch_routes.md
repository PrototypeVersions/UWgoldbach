# Two routes from factor searches to a fixed Goldbach arch

The weighted count below asks for an inequality on a specified target. The backward construction proves that ordinary factor paths of any prescribed finite length lead to prime pairs on a density-one set of even targets. Neither argument proves binary Goldbach.

## A count that uses both sides of the arch

Work in $I=[X,2X]$ with ordered rows $(x,N-x)$ having both endpoints in $I$. One may also restrict the rows to any set invariant under exchanging the two endpoints. Let $w$ be a nonnegative endpoint weight equal to 1 on primes in $I$. Define
$$
 T_N=\sum_{x+y=N} w(x)w(y), \qquad
 A_N=\sum_{\substack{p+y=N\\p\ {\rm prime}}} w(y),\qquad D_N=2A_N-T_N .
$$
All sums use the selected rows. If $G_N$ counts ordered prime pairs and $C_N$ sums $w(x)w(y)$ on ordered composite pairs, then
$$
 D_N=G_N-C_N.
$$
Indeed a mixed row and its reflection cancel in $2A_N-T_N$. A diagonal row also has the asserted contribution. Thus $D_N>0$ certifies a pair. The quantities on the left require only a one-sided prime count and an all-integer count with weights. A hypothetical exception has $D_N\le0$ for every symmetric selection of rows.

### A weight determined by medium factors

Set $a=6/25$, $z=X^a$, and $y=X^{1/3}$. Give weight zero to any integer with a prime factor below $z$. For integers surviving that screen, count prime factors in $[z,y)$ with multiplicity. Give weight 1 if the count is zero, $1/2$ if it is one, and 0 otherwise. All primes in $I$ have weight 1. Equivalently a positive-weight integer has either no prime factor below $y$ or exactly one such factor $q\ge z$, with $n/q$ having no prime factor below $y$. The medium factor is the same information a backtracking step would expose.

Write $P_X$ for the number of primes in $I$ and $C_X$ for the total endpoint weight of the composites there. On summing over all targets the two endpoints vary independently, so for large $X$
$$
 \sum_{2X\le N\le4X,\ N\ {\rm even}} D_N=P_X^2-C_X^2.
$$
All endpoints with positive weight are odd. For the **unweighted** screen that only removes factors below $z$, even the semiprimes alone count asymptotically $\log((1-a)/a)\,P_X$, or about $1.153P_X$. That screen has a negative aggregate margin for every sufficiently large block. The medium-factor weight changes the sign.

**Weighted average.** As $X\to\infty$, $C_X/P_X\to c$, where
$$
 c=\tfrac12\log\!\left(\frac{2(1-a)}a\right)
    +\tfrac12\int_a^{1/3}\frac{\log(2-3t)}{t(1-t)}\,dt
    \ \simeq\ 0.95336545.
$$
In particular, the total margin divided by $P_X^2$ tends to $1-c^2\simeq0.09109$.

**Calculation.** For $0<v<1/2$, write a semiprime in the interval as $qr$ with $q\le r$ and $q\ge X^v$. The prime number theorem and partial summation give its count divided by $P_X$ tending to
$$
 \int_v^{1/2}\frac{dt}{t(1-t)}=\log((1-v)/v).
$$
Indeed, for $q=X^t\le\sqrt X$ there are asymptotically $X/[q(1-t)\log X]$ prime partners in $[X/q,2X/q]$, uniformly in the specified power range. The piece with $q>\sqrt X$ contributes $O(X/\log^2 X)$ by counting pairs of primes up to $\sqrt{2X}$. Averaging the expressions for $v=a$ and $v=1/3$ gives precisely the weighted semiprime term.

A surviving integer with four or more factors would have at least three of them $\ge y$ and at least one other factor $\ge z$, giving a product above $2X$ for large $X$. A surviving triple with all factors $\ge y$ has every factor in $[y,2y]$, so there are $O(X/\log^3 X)$ such triples. The remaining contributing triples have a unique medium prime $q=X^t$ and two remaining primes $\ge X^{1/3}$. Their weight is $1/2$. At scale $V=X/q$ the last two primes have lower cutoff $V^{1/[3(1-t)]}$. The semiprime calculation at that cutoff contributes the coefficient $\log(2-3t)$. Summing over $q$ gives the displayed integral. The calculation is uniform on compact subintervals ending below $1/3$. The omitted terminal strip $1/3-\epsilon<t\le1/3$ costs $O(\epsilon P_X)+o(P_X)$ by the upper bound $O(V/\log V)$ for semiprimes with both primes above a fixed positive power of $V$, obtained from the same prime-counting sum. Let $\epsilon$ decrease to zero.

The sign has a rigorous margin independent of numerical quadrature. Replace $\log(2-3t)$ in the integral by $\log(2-3a)$. This gives
$$
 c\le\tfrac12\log(19/3)
    +\tfrac12\log(32/25)\log(19/12)<0.980.
$$
These computations use only the prime number theorem and sorting an integer by its prime factors. The latter is also the basis of Buchstab's identity. [K. Ford, sieve lecture notes](https://ford126.web.illinois.edu/sieve2023.pdf)

### What to estimate on one target

A uniform lower bound on $2A_N-T_N$ for at least one symmetric window or one pair of reflected residue classes on every sufficiently large arch would imply Goldbach there. It would suffice to bound the **combined** error in these two counts. Estimating them by unrelated upper and lower bounds can consume the margin. The small-factor cutoff is below the classical quarter-power threshold for a one-sided shifted-prime sieve. The medium-factor weights still require extra estimates, and the calculation above supplies no pointwise error bound.

At $X=1000$ and $N=3344$, the central interval contains 12 ordered prime pairs and composite pairs of total weight 16. Thus the full margin is $-4$. Restrict to $x\bmod7\in\{1,4\}$, which reflection exchanges because $3344\equiv5\bmod7$. Now the counts are 6 and 4, giving a positive margin of 2. The three unordered pairs are $1471+1873$, $1597+1747$, and $1621+1723$. This example motivates studying the maximum over a modest set of classes. Permitting classes so narrow that each contains one row would reduce the certificate to testing that row directly.

**A second-moment target on the same arch.** Partition its rows into the unordered residue pairs $\{r,N-r\}\bmod m$. Write $D_j=2A_j-T_j$ in each part, put $B_m=\max_j T_j$, and define
$$
 V_m(N)=\sum_j D_j^2+B_m\sum_jD_j.
$$
If every $D_j\le0$, then $-B_m\le D_j\le0$ and every $D_j(D_j+B_m)\le0$. Thus $V_m(N)>0$ certifies a pair, even when the unsplit margin is negative. For the same $3344$ arch, modulo 11 the margins in the nonempty-weight parts are $2,2,-3,-2,2,-5$. Their sum is $-4$, their squares sum to 50, and $B_{11}=11$, giving $V_{11}(3344)=6$. Equivalently, one can use the sharper condition $\sum_{j:T_j>0}D_j^2/T_j+\sum_jD_j>0$.

This gives a concrete fixed-target estimate to attempt. A positive sum of $V_m(N)$ over a family of modest moduli would force a successful class while allowing some moduli to fail. This averages over choices available **within one target**. The positive mean over arch totals established above gives no lower bound for this different average.

A pertinent comparison is Huang and Li's conditional route to sufficiently large binary Goldbach using ordinary and Möbius-twisted distribution of shifted primes. Their hypotheses describe a kind of extra cancellation that can distinguish one-factor from two-factor partners. Whether weaker one-sided estimates suffice for the weight here is open. [Huang and Li](https://arxiv.org/abs/2005.03811)

## Building paths backward

For a target $N$ and an odd prime multiplier $k$, set
$$
 L_0=t,\qquad L_{j+1}=N-kL_j,\qquad Q=N-t .
$$
If $L_0,\ldots,L_d,Q$ are distinct primes greater than $k$, the arch has the ordinary factor path $L_d\to L_{d-1}\to\cdots\to L_0$, followed by $L_0+Q=N$. Each earlier partner is exactly the semiprime $kL_{j-1}$. For example at $N=770$, $k=3$, the path is $71\to233\to179\to197\to191\to193$ and $193+577=770$. Existence of a path allows other choices during a search. It makes no assertion that a particular seed reaches it or that the path gives the shortest search.

**Theorem.** For every fixed $d\ge1$, a density-one set of even $N$ admits such a path with $d$ factor steps. For almost every even $N$ coprime to 3 the multiplier can be fixed at 3. Density one here means that the proportion of exceptions among the specified targets up to $X$ tends to zero with $X$.

**Local conditions.** With $k=3$ and $3\nmid N$, there is an allowed residue for $t$ at every prime $\ell$, simultaneously avoiding zero for all the forms modulo that prime. At 2 take $t$ odd. At 3 avoid $0,N$ and use $L_j\equiv N$ for $j\ge1$. At $\ell\ge5$ dividing $N$ take $t=1$. At the remaining primes take $t=N/4$, so every $L_j=N/4$ and $Q=3N/4$ modulo $\ell$.

For a version covering arbitrary even targets, put $m=d+2$ and take any fixed odd prime $k\equiv1$ modulo every odd prime $\ell\le m$. Assume $k\nmid N$. At odd $\ell\le m$ with $\ell\nmid N$, the fixed point $t=N/(k+1)$ is permitted. If $\ell\mid N$, take $t=1$ since $\ell\nmid k$. At $\ell=k$, avoid $0,N$. At any remaining $\ell>m$ the $m$ nonconstant forms in $t$ forbid at most $m$ residues. The condition at 2 is unchanged.

**First and second moments.** For either admissible fixed multiplier, take $X<N\le2X$ and
$$
 N/(k+1)<t<N/(k+1)+\delta X
$$
with a fixed sufficiently small $\delta>0$ depending on $k,d$. The formula $L_j=N/(k+1)+(-k)^j(t-N/(k+1))$ puts every form between positive constant multiples of $X$. The forms have distinct values there, with $Q$ separated from all the $L_j$. Write $Z_N$ for the sum over $t$ of the product of the $m$ prime indicators, each prime weighted by its logarithm.

Use the finite-complexity linear-forms theorem in the primes, first for the forms in $(N,t)$, then for two copies in $(N,t,u)$ with the same $N$ and independent $t,u$. Within one copy the coefficient vectors of the $L_j$ are pairwise nonproportional by the displayed formula. For $Q$ to be proportional to $L_j$ would require $k(-k)^j=-1$. Across copies the independent variables have nonzero coefficients. Thus both systems satisfy the theorem's hypotheses. Using prime-only logarithmic weights instead of von Mangoldt changes the normalized moments by $o(1)$, since proper prime powers among the form values occupy $O(\sqrt X\log X)$ possible values. The convex regions have constant slice lengths $\delta X$ and areas $(\delta X)^2$ at each $N$. [Green and Tao, linear forms](https://annals.math.princeton.edu/2010/171-3/p08) · [Tao and Teräväinen, unconditional quantitative form](https://arxiv.org/abs/2107.02158)

To see why the moments give density one, fix a large $w$, let $W$ be the product of primes through $w$, and work on one admissible target residue class modulo $W$. Include $2,k$ and the finitely many primes dividing a coefficient of $t$ or a nonzero two-by-two determinant of forms in a single copy in this cutoff. Substituting $N=Wn+b$ preserves the nonproportionality of linear parts. For $\ell\mid W$ the local weight in the second moment is exactly the square of the first, since $N$ is fixed modulo $\ell$ and $t,u$ are independent. These factors are positive by the local checks.

At $\ell>w$, let $v(h)$ be the allowed fraction of $t$ at $N=h\bmod\ell$, divided by $(1-1/\ell)^m$. When $h=0$ exactly one residue is forbidden; otherwise exactly $m$ distinct residues are forbidden. The first and second local factors are $\mathbb E_h v(h)$ and $\mathbb E_h v(h)^2$. Their ratio in the normalized second moment is
$$
 \frac{\mathbb E_h v(h)^2}{(\mathbb E_h v(h))^2}=1+O_{k,d}(\ell^{-3}).
$$
Indeed the two possible values differ by $O_{k,d}(1/\ell)$ and the exceptional value occurs with probability $1/\ell$. For $X\to\infty$ at fixed $w$, the ratio $\mathbb E Z_N^2/(\mathbb E Z_N)^2$ therefore tends to $1+O_{k,d}(\sum_{\ell>w}\ell^{-3})$. Expectations are over the chosen class. The archimedean factors cancel by the constant slice lengths. Chebyshev's inequality bounds the fraction with $Z_N=0$ by this ratio minus 1. Sum over the finitely many admissible classes and then let $w\to\infty$. This proves the assertion for each fixed $k$ among the even $N$ coprime to it.

Finally choose arbitrarily many different prime multipliers in the stated class by Dirichlet's theorem. Almost every target coprime to at least one of a fixed finite list has a path. The remaining even targets have relative density at most the reciprocal of the product of the listed odd primes. Increasing the list proves the assertion among all even targets.

**The fixed-target gap.** With $N$ allowed to vary, $t$ and $N-t$ have independent coefficient vectors. Once $N$ is specified, they are affinely related forms in $t$. Varying the multiplier creates additional candidate paths, but those same two terminal forms persist. The linear-forms theorem does not apply to that pair on an individual arch. The weighted inequality above is a separate way to seek a pointwise conclusion.

[Reproduce the exact counts and paths](arch_margins.py)
