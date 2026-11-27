# Smallest factor first, then backtrack

Start with the least odd prime $b$ coprime to the even target $N\ge8$. At a prime $p$, test $N-p$. If this is composite, try its distinct prime factors in increasing order as the next $p$. When a branch repeats a visited prime or is exhausted, return to the most recent untried choice. A *width* $K$ limits each composite to its first $K$ distinct factors. Unrestricted search tries them all. No change of arch row is involved in this rule.

For $N=2408$, limiting even a fully backtracking search to two choices traps it in $\{3,5,13,89,353,479,643,773\}$. Yet $2408-3=5\cdot13\cdot37$, and taking the third factor gives $37+2371=2408$ immediately. The first two distinct factors at the eight states, in the order just listed, are $(5,13),(3,89),(5,479),(3,773),(3,5),(3,643),(5,353),(3,5)$. All eight complements are composite.

## Every fixed limit on the number of alternatives can fail

**Theorem.** For every integer $K\ge1$ there is an arithmetic progression of even targets on which the search from 3, trying the first $K$ factors at every state, is trapped for every sufficiently large member. For infinitely many targets in that progression, the $(K+1)$st factor of the starting composite $N-3$ leads immediately to a Goldbach pair.

**Proof.** Let $B$ consist of the first $K$ odd primes. For each $a\in B$ choose $K$ separate primes $r_{a,j}>\max B$, all congruent to $-1$ modulo $\prod_{a\in B}a$. Let $D$ be the union of these $K^2$ primes. Choose another prime $s>\max D$ congruent to 1 modulo the product of all primes in $B\cup D$. These choices exist by Dirichlet's theorem. Prescribe $N$ by the Chinese remainder theorem.

| Prime modulus | Required residue of $N$ |
|---|---|
| $a\in B$ | $-1$ |
| $r_{a,j}\in D$ | $a$ |
| $s$ | $3$ |
| Every remaining prime at most $s$, including 2 | $0$ |

Let $M$ be the product of those prime moduli and let $A$ represent the resulting residue class. All vertices in $B\cup D$ are coprime to $N$. For sufficiently large $N$ their partners exceed $s$.

- For $a\in B$, all $K$ primes $r_{a,j}$ divide $N-a$. Any additional prime at most $\max D$ outside $B\cup D$ divides $N$ and cannot divide $N-a$. Thus the first $K$ choices stay in $B\cup D$.
- For any $r\in D$, every $a\in B$ divides $N-r$. Since $B$ consists of the first $K$ odd primes, these are precisely its first $K$ choices. Thus every allowed branch returns to the same finite set.
- At $a=3$, no prime in $B$ divides $N-3$, since such a prime would divide 4. A leaf $r_{a,j}$ divides $N-3$ exactly when $a=3$. All other primes below $s$ outside the prescribed set divide $N$. Hence exactly $K$ distinct factors of $N-3$ precede $s$, and $s$ itself divides $N-3$.

Finally $\gcd(A-s,M)=1$. At a base prime the residue is $-2$, at a leaf $r_{a,j}$ it is $a-1$, at $s$ it is 3, and every other prime modulus sees $-s$. Therefore $N-s$ is prime for infinitely many $N\equiv A\bmod M$, giving the claimed pair. [Dirichlet's theorem, MIT lecture notes](https://ocw.mit.edu/courses/18-785-number-theory-i-fall-2021/mit18_785f21_lec18.pdf)

**Several winning branches can coexist.** For any fixed $m$, the construction can arrange that at least $m$ of the next $h=h(m)$ factors beyond the cap are immediate winners on infinitely many targets. Use the number $h$ of forms in Maynard's Theorem 3.4. Replace $s$ by increasing primes $s_1,\ldots,s_h>\max(D\cup\{h,3\})$, each congruent to 1 modulo all base primes, leaves and earlier $s_i$. Require $N\equiv3\bmod s_i$ for every $i$ and $N\equiv0$ at every other unused prime through $s_h$. These $s_i$ occupy exactly ranks $K+1,\ldots,K+h$ at the seed. All the forms $Mn+A-s_i$ are units at primes dividing $M$. In particular, modulo $s_j$ each $s_i$ is either zero, an earlier prime strictly between 3 and $s_j$, or 1. At primes outside $M$, the $h$ forms exclude at most $h$ residues and the modulus prime exceeds $h$. The system is admissible. Choose a fixed representative $A>s_h$ and apply the theorem to these distinct forms with fixed coefficients. Infinitely often at least $m$ of them are prime. [Maynard, *Dense clusters of primes in subsets*, Theorem 3.4](https://doi.org/10.1112/S0010437X16007296)

## How often can a first-generation branch rescue the forced cycle?

On $N\equiv8\bmod30$, $N>8$, the least-factor walk from 3 goes to 5 and returns to 3. Let $R(X)$ count targets $X<N\le2X$ in this progression for which **some** prime $p\mid N-3$ has $N-p$ prime. Then
$$
 R(X)\sim \frac{3}{64}\frac{X\log\log X}{\log X}.
$$
This counts targets with an available winning branch at the root. Depth-first traversal can explore other branches before it tests that factor.

**Small factors give the main term.** Put $Z=X^{1/10}$. For a prime $5<p\le Z$, write $q=N-p$. The conditions on $q$ are
$$
 X-p<q\le2X-p,\qquad q\equiv3\bmod p,\qquad q\equiv8-p\bmod30 .
$$
The three allowable classes for $p\bmod30$ are $1,7,19$. The other unit classes force the large prime $q$ to be divisible by 3 or 5. The Chinese remainder theorem gives one reduced class modulo $30p$. Bombieri–Vinogradov, including its maximum over endpoints, makes the summed error $O_A(X/(\log X)^A)$ for any fixed $A$. The main term for each $p$ is $(1+O(1/\log X))X/[8(p-1)\log X]$. By the prime number theorem in the fixed progressions modulo 30, the reciprocal sum over these primes is $(3/8)\log\log X+O(1)$. This proves the displayed main term when counted with multiplicity. [Koukoulopoulos, *The Distribution of Prime Numbers*, Theorems 12.1 and 18.9](https://dms.umontreal.ca/~koukoulo/documents/publications/primes.pdf)

**Double counts are negligible.** For two distinct such primes $p,r\le Z$, the target belongs to a single class modulo $30pr$. In its progression parameter the two values $N-p,N-r$ are linear forms with two distinct roots modulo every prime $\ell\nmid30pr(p-r)$. On an interval of length $Y=X/(30pr)\gg X^{4/5}$, a dimension-two upper sieve bounds the simultaneous primes by
$$
 \ll \frac{X}{pr(\log X)^2}
 \prod_{\substack{\ell\mid30pr(p-r)\\\ell\ge5,\ \ell\ {\rm prime}}}(1-2/\ell)^{-1}.
$$
Indeed, omit all exceptional primes and 2,3, and sieve the rest up to $Y^{1/100}$ at level $Y^{1/2}$. The Chinese remainder discrepancies total $O(\sqrt Y(1+\log Y))$ since there are at most $2^{\omega(d)}$ roots modulo squarefree $d$. The prime values in question exceed the sieve cutoff. By Mertens' product estimate the correction is $O((\log\log X)^2)$ uniformly: compare each factor to $(1-1/\ell)^{-2}$, then split the prime divisors of $30pr|p-r|$ at $\log X$. Summing over $p,r$ gives $O(X(\log\log X)^4/(\log X)^2)$, smaller than the main term. The first two Bonferroni inequalities now count distinct targets. [Upper sieve, Theorem 18.11(a)](https://dms.umontreal.ca/~koukoulo/documents/publications/primes.pdf)

**The other factors.** For $Z<p\le\sqrt{2X}$, Brun–Titchmarsh applied to $q\equiv3\bmod p$ gives $O(X/(p\log X))$ per prime, whose sum over this range is $O(X/\log X)$. For $p>\sqrt{2X}$, write $N=kp+3$. Here $3\le k\le\sqrt{2X}$ is odd. Both $p$ and $(k-1)p+3$ are prime. In the variable $p$ there are two forbidden residues modulo every prime $\ell\nmid 3(k-1)$. The same upper sieve on $p\le 2X/k$, counting only $p>\sqrt{2X}$, gives
$$
 \ll \frac{X}{k(\log X)^2}\prod_{\substack{\ell\mid 3(k-1)\\\ell\ge5,\ \ell\ {\rm prime}}}(1-2/\ell)^{-1}.
$$
Neither prime value can be a small sieving prime. The multiplicative correction has bounded mean in $k$. For $\ell\ge5$, write $(1-2/\ell)^{-1}=1+g(\ell)$ with $g(\ell)=2/(\ell-2)$. Expanding the product over divisors of $k-1$ bounds its sum for $2\le k\le T$ by $T\prod_{\ell\ge5}(1+g(\ell)/\ell)\ll T$. Partial summation with $1/k$ now gives $O(X/\log X)$ for all the large factors. The root factors 2,3 cannot occur, and the factor 5 leads to a composite partner. This completes the asymptotic. In particular the proportion of this progression rescued at the first generation tends to zero. The theorem leaves deeper branches open. [Brun–Titchmarsh, Rudnick's sieve notes](https://www.math.tau.ac.il/~rudnick/courses/sieves2015/BrunTitchmarsh.pdf)

## Reaching many prescribed primes without changing rows

There is also a positive result for the ordinary branches themselves. Put $L=\log\log X$ and $R=(1-\epsilon)L/(2\log L)$ for fixed $0<\epsilon<1$. For all but $o(X)$ even $N$ in $(X,2X]$, **any two distinct odd primes $b,r\le R$ coprime to $N$ are connected by an ordinary directed path of length two**.

To see this, fix $b,r$ and a nonzero class $t=N\bmod r$. Seek a prime $p\mid N-b$ with $p\equiv t\bmod r$, in the interval $U<p\le z$ with $U=\exp(L^2)$ and $z=X^{1/100}$. Then $b\to p\to r$ is legal. Both complements exceed their specified factors by a strict multiplicative factor for large $X$. By Siegel–Walfisz and partial summation, uniformly for $r\le R$,
$$
 \sum_{\substack{U<p\le z\\p\equiv t\bmod r}}\frac1p
 \ge (1-o(1))\frac{L}{r-1}.
$$
In detail, the main term is $(\log\log z-\log\log U)/(r-1)=(L-O(\log L))/(r-1)$. For $y\ge U$ the modulus is below $\log y$ and an error $O(y/(\log y)^4)$ in the prime count contributes $O((\log U)^{-3})$ after partial summation.

In the progression $N\equiv t\bmod r$, absence of every such $p$ removes one residue per prime from the parameters. The dimension-one upper sieve at level $z^{50}=\sqrt X$ bounds the number left by
$$
 \ll (X/r)\exp(-(1-o(1))L/(r-1)) + O(\sqrt X).
$$
The constants are uniform since the sieve only deletes primes from the usual dimension-one system, and each squarefree-modulus counting error is at most one. Sum over $b,r$ and the $r-1$ possible classes. The total is $\ll X R^2\exp(-(1-o(1))L/R)+O(R^3\sqrt X)=o(X)$. Thus a search can usually reach an increasing set of small primes. None of those primes is guaranteed a prime partner on a specified arch. [Siegel–Walfisz and the fundamental lemma, Theorems 12.1 and 18.11](https://dms.umontreal.ca/~koukoulo/documents/publications/primes.pdf)

## When every ordinary branch is exhausted

A failed finite search visits a closed set $S$. For every $p\in S$ the integer $N-p$ is composite and every one of its prime factors already belongs to $S$. A repeated state only closes that path. Failure is certified when the search exhausts the stack. At $N=2200$ and seed 3, the entire closed set is $\{3,13\}$ because $2200-3=13^3$ and $2200-13=3^7$.

A fallback is to take a visited $p$ with $N-3p>1$ composite, take an unvisited prime factor $q$ of $N-3p$ with $q\nmid N$, and resume ordinary backtracking at $q$. Try all such choices if needed. For every visited $p$, $\gcd(N-p,N-3p)=\gcd(N-p,2p)=1$. The fallback therefore gives factors different from **all** the previous children at that particular vertex. They could still have been visited from other vertices. At 2200, the competing row gives $2200-9=2191=7\cdot313$. Take 7, then $17\mid 2200-7$, then $59\mid2200-17$, and $2200-59=2141$ is prime.

| Exhausted target | Visited $p$ | $N-3p$ | New factor | A reachable terminal pair |
|---:|---:|---:|---:|---|
| 128 | 11 | 95 | 19 | $19+109$ |
| 1,718 | 11 | 1,685 | 337 | $337+1,381$ |
| 1,862 | 3 | 1,853 | 109 | $109+1,753$ |
| 1,928 | 11 | 1,895 | 379 | $379+1,549$ |
| 2,200 | 3 | 2,191 | 7 | $59+2,141$ |
| 6,142 | 5 | 6,127 | 11 | $11+6,131$ |

For a failed ordinary search from a coprime seed, the closed set contains a sink strongly connected component. None of its states can point to itself, since $p\nmid N$, and it contains no prime pair. Reversing all the arrows gives an exceptional autonomous component in Bożek's terminology. Bożek reports that the only even targets through $10^8$ with any such component are precisely the six in the table. Combined with the explicit escapes, his computation implies that ordinary backtracking with **at most one** use of the $N-3p$ fallback succeeds from the prescribed seed on every even $8\le N\le10^8$. We independently checked the prescribed seed through $120{,}000{,}000$ with the program below. Proving that every possible closed set at every target admits a successful escape remains open. [Bożek, *Exceptional autonomous components of Goldbach factorization graphs*, sections 2 and 4](https://arxiv.org/pdf/1909.09900)

## Exhaustive comparison through one million

The implementation always starts from the least odd prime coprime to $N$. Width is the maximum number of distinct factors offered **at each state**, including previously visited factors. A repeated vertex is skipped. For every failed unrestricted search the program checks all factorizations for closure. [Reproduce the scan with Python 3](backtracking.py)

| Smallest width that finds a pair | Even targets from 8 through 1,000,000 | First target |
|---|---:|---:|
| 1 | 234,345 | 8 |
| 2 | 240,744 | 38 |
| 3 | 24,899 | 250 |
| 4 | 3 | 44,246 |
| Unrestricted search exhausted | 6 | 128 |

Backtracking therefore rescued 265,646 targets on which the smallest-factor-only walk cycled. The busiest unrestricted depth-first traversal examined 140 distinct primes at $N=940178$. Among the 33,333 tested targets $N>8$ congruent to 8 modulo 30, exactly 7,217 had a winning branch at the first generation, 26,113 required a deeper branch, and three exhausted all ordinary choices. The first-generation count uses all root factors irrespective of the order in which the traversal finds a winning path.

An independent C++ implementation first follows the least-factor path, then expands alternatives in breadth-first order. It uses an exact odd-number smallest-factor sieve. Its results through one million agree with the Python depth-first search. Through **120,000,000**, it checked **59,999,997** even targets, of which **22,380,253** succeeded on the least-factor walk, **37,619,738** required alternative factors and **six** exhausted the ordinary search. The six were precisely the rows of the witness table. With the single allowed $N-3p$ move all targets in this run succeed. The scan concerns the prescribed seed. Bożek's study examined components anywhere in the graph. [Independent scan through 120 million](backtracking_scan.cpp)
