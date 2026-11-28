# How far can a failed search stay among small primes?

Let $N$ be even, $L=\log N$ and $H=\log L$. Start at an odd prime $p<N-1$ coprime to $N$. When $N-p$ is prime the search succeeds. Otherwise all its prime divisors are legal choices for the next vertex. A **closed set of failures** is a nonempty finite set of eligible starting primes whose partners are all composite and all of whose children remain in the set.

**Pointwise escape.** For each fixed $0<\epsilon<3$, put $Y=L^{3-\epsilon}$. On *every* sufficiently large even $N$, from *every* eligible prime at most $Y$, some path finds a prime partner or visits a prime greater than $Y$ within
$$
 O_\epsilon\!\left(\frac{\log\log N}{\log\log\log N}\right)
$$
moves. Full backtracking can find such a path. There is no restriction on which small primes divide $N$. In particular, with $\epsilon=1/2$ this guarantees an ascent past $(\log N)^{5/2}$ starting at the least eligible prime. That prime is $O(\log N)$ by the elementary Chebyshev bound on the product of the primes up to $x$.

**Closed sets.** There is an absolute $c>0$ such that every closed set of failures on every sufficiently large $N$ contains a prime at least
$$
 c\,\frac{(\log N)^3}{(\log\log N)^{12}} .
$$
We give no practical numerical threshold. The proof also bounds what happens if several nearby starting primes recycle a small common list of factors, even when that list contains primes much larger than the starts.

## The repeated parts of nearby partners

Take $m\ge2$ distinct integers $p_i$ in an interval of length $D\ge2$, with $1\le p_i\le N/2$. Put $n_i=N-p_i$. Let $r$ be the number of distinct prime divisors of $\prod_i n_i$, and suppose $r\le Km$, where $K\ge1$. The $p_i$ need not be prime for the estimates in this section.

For every prime $q$ occurring in these factorizations, choose one index where $v_q(n_i)$ is largest, breaking ties arbitrarily. Assign $q$ to that index. Let $s_i$ be what remains of $n_i$ after removing the full powers of all primes assigned to $i$. If $q^a$ occurs in $s_i$, a different partner also contains $q^a$. Consequently
$$
 q^a\mid p_i-p_j \text{ for some }j\ne i,\qquad q^a\le D.
$$
We will need the following average estimate, uniformly in the positions of the inputs and in the size of the largest prime factor:
$$
 \frac1m\sum_i\log s_i\ \le\ A,\qquad
 A=C(1+K)D^{1/3}\log(2D)
 \tag{1}
$$
for an absolute $C$. Here is the reason for the cube root.

- Bases $q\le D^{1/3}$ contribute at most $D^{1/3}\log D$ to each row, since each retained prime power is at most $D$.
- For $D^{1/3}<q\le D^{1/2}$, let $R$ be the number of available bases in the band and $d_i$ the number in $n_i$. No triple of distinct bases can occur in two rows, since its product exceeds $D$. Thus $\sum_i\binom{d_i}{3}\le\binom{R}{3}$. Since $(d-2)_+^3\le 6\binom d3$, the power-mean inequality gives $\sum_i d_i/m\le2+R/m^{1/3}$. Now $R\le\min(Km,D^{1/2})$, so the last term is at most $K^{1/3}D^{1/3}$.
- For $D^{1/2}<q\le D^{2/3}$, no pair of distinct bases can occur in two rows. The same argument gives average count at most $1+R/m^{1/2}\le1+K^{1/2}D^{1/3}$.
- Each $q>D^{2/3}$ occurs in at most $1+D/q$ rows, since the inputs occupy one residue class modulo $q$ when it divides their partners. Removing its assigned row leaves at most $D^{1/3}$ occurrences. There are at most $Km$ bases.

Multiplying the counts in the last three bands by $\log D$ bounds the contributions of the retained powers. This proves (1).

## Two close factorizations

Suppose all the primes in the partners are at most $Z$, with $Z\ge2$. There is an absolute $C_1$ such that, for $N$ large,
$$
 \log\frac{N}{2D}
 \ \le\ C_1(1+H)(1+K)D^{1/3}\log(2D)
             \big(C_1\log(2Z)\big)^{8K+1}.
 \tag{2}
$$
In particular the right side cannot stay small while the partners grow arbitrarily large relative to their separation.

To prove this, write $h_i$ for the number of primes assigned to row $i$, so $\sum_i h_i=r$. The mean of $h_i/K+(\log s_i)/A$ is at most two. At least two indices have this quantity at most four. For $m=2$ this follows from the sum bound, and for $m\ge3$ it follows by counting those exceeding four. At both indices we therefore have $h_i\le4K$ and $\log s_i\le4A$.

For these two indices, write $n_i/n_j$ as $s_i/s_j$ times positive or negative integer powers of at most $8K$ primes. Its difference from 1 is nonzero and has absolute value at most $2D/N$. Apply Matveev's lower bound for a nonzero multiplicative linear form in rational numbers. In degree one, for $s$ positive rational bases $\gamma_\nu$, exponents of absolute value at most $B$, and $\Lambda=\prod_\nu\gamma_\nu^{b_\nu}-1\ne0$, it gives
$$
 -\log|\Lambda|\le 1.4\,30^{s+3}s^{4.5}(1+\log B)\prod_\nu A_\nu ,
$$
where one can take $A_\nu=\max(1,\log\max(a_\nu,b'_\nu))$ for $\gamma_\nu=a_\nu/b'_\nu$ in lowest terms. Omit the base 1. Here $B\le2L$ may be used, the height factor for $s_i/s_j$ is at most $\max(1,4A)$, and each prime contributes at most $\max(1,\log Z)$. The remaining dependence on $s\le8K+1$ is at most exponential in $K$ and is absorbed into the absolute constant raised to $8K+1$ in (2). [Matveev bound and rational heights, Theorem 2.1](https://doi.org/10.1016/j.jnt.2020.05.005).

## Growth under full backtracking

Take any $m\ge2$ eligible starts at most $Y=L^{3-\epsilon}$ and let $\Gamma$ be the union of the prime factors of their partners. Either a partner is prime, some factor exceeds $Y$, or
$$
 |\Gamma|> K m,\qquad
 K=\left\lfloor\frac{\epsilon H}{200\log H}\right\rfloor
 \tag{3}
$$
for all sufficiently large $N$ depending on $\epsilon$. Indeed, otherwise (2) applies with $D=Z=Y$. Its right side is at most
$$
 L^{1-\epsilon/3}\exp\big((8K+1)(\log H+O_\epsilon(1))+O_\epsilon(\log H)\big)=o(L).
$$
The left side is $L-O_\epsilon(H)$. This contradiction proves (3). It applies to the actual set of discovered primes even when that set was chosen adaptively by the search.

Now grow the set of vertices reachable from one seed in at most $j$ moves. A nonterminal eligible seed has at least one child different from itself, since $p\mid N-p$ would imply $p\mid N$. Every child remains coprime to $N$. Unless the first move already leaves the interval, the reachable set has size at least two at depth one. As long as every vertex reached stays at most $Y$ and no terminal has been found, (3) multiplies the cumulative size by more than $K$ at the next depth, or supplies a factor beyond $Y$. The interval contains fewer than $Y$ possible vertices. Thus $2+\lceil\log Y/\log K\rceil=O_\epsilon(H/\log H)$ moves suffice for one path. The bound is on path length, not on the number of factor tests in a particular traversal order.

**If a few factors are doing all the work.** For fixed $K\ge1$ and $0<\epsilon<3$ there exists $\eta>0$ such that any $m\ge2$ distinct inputs in *any* interval of length at most $L^{3-\epsilon}$ in $[1,N/2]$ have either more than $Km$ prime factors in their partners collectively or at least one factor greater than $\exp(L^\eta)$. This follows from (2) with $D=L^{3-\epsilon}$ and $Z=\exp(L^\eta)$, choosing $(8K+1)\eta<\epsilon/3$. If the small starts reached so far have only a bounded number of factor choices per start on average when shared factors are counted once, the forced jump is thus larger than every fixed power of $\log N$.

## A sharper estimate for a closed set

Let $M$ be its largest prime and $m$ its size. We have $m\ge2$, since a nonterminal eligible prime cannot be its only child. We can assume $M\le L^3$, since otherwise the claimed bound already holds. All partners then exceed $N/2$. Use the preceding assignment with $D=Z=M$ and $K=1$. Write $A=C' M^{1/3}\log(2M)$ for the mean bound in (1). If $A>L/32$ the claimed lower bound follows directly.

Otherwise, an index with no prime assigned has $s_i=n_i>N/2$ and $\log s_i\ge L/2$. Such indices number at most $2mA/L\le m/16$. Since the number of assigned primes is at most $m$, there are no more indices with two or more assigned primes than with zero. At most $m/8$ indices have $\log s_i>8A$. Thus strictly more than half of the indices have precisely one assigned prime and $\log s_i\le8A$. Select two of them.

The ratio now uses only two prime bases and the rational number $s_i/s_j$. The three-base case of Matveev gives
$$
 \log(N/(2M))\ll (1+H) M^{1/3}(\log(2M))^3 .
$$
Since $\log(2M)=O(H)$ and the left side is asymptotic to $L$, cubing gives $M\gg L^3/H^{12}$. This conclusion applies to any dead seed's complete forward closure, even when a Goldbach representation exists elsewhere on the same arch.

There is a complementary bound when the search reaches only $m$ distinct labels:
$$
 M\ \ge\ \exp\!\left(c_2\left(\frac{L}{m(1+H)}\right)^{1/3}\right)
 \tag{4}
$$
for some absolute $c_2>0$. For each $i$, its retained part $s_i$ divides $\prod_{j\ne i}|p_i-p_j|$. Indeed, group its prime powers according to their assigned row $j$. Their product for each $j$ divides that difference, since they have distinct prime bases. Thus $\log s_i\le m\log(2M)$ for every row. If $M\ge\sqrt N$, (4) holds directly. Otherwise all $n_i\ge N/2$ and $\log(N/(2M))\gg L$. If $m\log(2M)\ge L/4$, the desired inequality $L\ll m(1+H)(\log(2M))^3$ already holds. In the other case each row must have at least one assigned prime, since $s_i<n_i$. There are at most $m$ such primes, so each row has exactly one. Apply the same three-base bound using $\log s_i\le m\log(2M)$ to get that inequality. This proves (4), adjusting the absolute constant to replace $\log(2M)$ by $\log M$. In particular a trap of bounded size on a growing arch would need a prime larger than every fixed power of $\log N$.

## When the first move has to go down

For every $j\ge5$ with $j\equiv1\bmod4$, let $N=3^j+5$ and start at 5. Its only legal move is down to 3. At 3 the partner is $3^j+2$, whose least prime factor is 5: it is odd, is $2\bmod3$, and is divisible by 5. Thus a rule insisting on an upward step immediately, or one that repeatedly takes only the least factor, can stall on arbitrarily large arches. Our escape theorem allows that initial decline and a subsequent alternative. It makes no assumption about Goldbach on this sparse family. At the concrete member $N=248$, the alternative is visible: $248-5=3^5$, $248-3=245=5\cdot7^2$, and $248-7=241$ is prime.

## What the six examples show

These are the complete sets reached from 3 on the six arches in Bożek's exceptional-component tabulation. The paths to the largest reached prime are shortest paths. The table checks the direction of the moves and illustrates what a large excursion can do. It does not estimate the constants in the asymptotic results. [Bożek, *Exceptional autonomous components of Goldbach factorization graphs*](https://arxiv.org/abs/1909.09900).

| $N$ | Vertices reachable from 3 | Largest reached prime | One shortest path to it |
| ---: | ---: | ---: | --- |
| 128 | 8 | 41 | 3, 5, 41 |
| 1718 | 28 | 571 | 3, 5, 571 |
| 1862 | 21 | 619 | 3, 11, 617, 5, 619 |
| 1928 | 14 | 641 | 3, 5, 641 |
| 2200 | 2 | 13 | 3, 13 |
| 6142 | 10 | 877 | 3, 877 |

At $6142$ the first partner is $6139=7\cdot877$. Following the larger alternative gives $6142-877=5265=3^4\cdot5\cdot13$, whose children all belong to the same ten-vertex closed set. The arch also has $11+6131=6142$. This is an exact illustration of why reaching a much larger label and reaching a successful label are different conditions. [Reproducible finite checks](small_label_escape.py).

## When excursions connect the small primes in both directions

Averaging over arches gives a stronger description of where upward steps can land. Fix $A>0$, let $X\to\infty$, set $\lambda=\log X$, $h=\log\lambda$ and $y=h/(C_A\log h)$, with $C_A$ sufficiently large. For all but $O_A(Xh^{-A})$ even $N\in[X,2X]$, **every ordered pair** of eligible primes $s,t\le y$, including $s=t$, has $\gg h/t$ distinct paths
$$
 s\longrightarrow q\longrightarrow t,\qquad
 \exp(\lambda^{1/3})<q<\exp(\lambda^{2/3}).
$$
Thus the small eligible primes can reach each other by going up first. If one has an eventual escape, all do. For an infinite family with a known escape, fix an odd prime $b$ and restrict to $N=P+b$ with $P$ prime. Apart from a proportion $O_{A,b}(h^{-A})$ of this family in the block, the same conclusion holds for **all sources $s\ne b$** and all eligible destinations $t\le y$, including $t=b$. In particular each such small start can reach the specific partition $b+P$ within two moves.

At $N=15298$ one can go from 3 to 5 via 23 and from 5 back to 3 via 373. The alternatives $3\to19\to11$ and $5\to41\to11$ both find $11+15287=15298$. This checks the two directions and the exit separately.

**Proof.** Fix the reduced residue $a=N\bmod t$ and take primes $q$ in the indicated range with $q\equiv a\bmod t$. By Siegel–Walfisz and partial summation their reciprocal sum is at least $h/(4(t-1))$ uniformly in $t\le y$. Any such $q$ dividing $N-s$ supplies both proper factor edges. We bound the count with fewer than $k=\lfloor h/(40t)\rfloor$ such divisors. Retain each candidate $q$ independently with probability $1/2$. A start with fewer than $k$ witnesses avoids all retained congruences with probability at least $2^{-k}$.

For ordinary even targets use the progression specified by $N\equiv a\bmod t$ and evenness. Sieve out the single class $N\equiv s\bmod q$ for each retained $q$. For the prime family use the progression $P\equiv a-b\bmod t$ instead. If $t\mid a-b$, the class contains no primes in the large range. In every other class sieve $P$ for primality and also exclude $P\equiv s-b\bmod q$ at the retained primes. The extra class differs from $0\bmod q$ because $s\ne b$ and $q>|s-b|$. At a retained $q$ the additional survival factor is $1-1/q$ for the integer count and $1-1/(q-1)$ for the prime count. In the latter the base prime sieve contributes $O(1/\log X)$, uniformly after omitting $t$. Apply the dimension-at-most-two upper sieve to the progression variable at level $(X/(2t))^{1/2}$ and cutoff $(X/(2t))^{1/1000}$, above every candidate $q$ for sufficiently large $X$. The squarefree discrepancies are at most $2^{\omega(d)}$, so their sum is negligible uniformly, as in the [descending-path sieve](descending_paths.md). [Fundamental lemma and prime distribution in progressions](https://dms.umontreal.ca/~koukoulo/documents/publications/primes.pdf).

Taking expectations and multiplying by $2^k$ costs at most $O(\exp(-h/(12t)))$ as a fraction of the unrestricted interval count $X/t$ in the ordinary case, or $X/(t\log X)$ in the prime family. Indeed the exponential saving from thinning is at least $h/(8(t-1))$ before paying $k\log2$. Summing over classes loses at most $t$, cancelling the progression denominator. Summing over the at most $y^2$ ordered pairs is absorbed by taking $C_A$ sufficiently large. The prime number theorem supplies the denominator $\asymp X/\log X$ for the relative exceptional count in the prime family. This argument averages over $N$; it cannot exclude a specified exceptional arch.

## What remains on an individual arch

The [descending-path argument](descending_paths.md) gives many large starts paths to small primes on each arch. The present result guarantees that a search at any such small prime can leave a growing range, even on a hypothetical counterexample. It does not put the new prime in the macroscopic range of the descending theorem or prove that its partner is prime. A closed set spread over widely separated labels can also have too few vertices in any one short interval for (2) to force further growth. A full reductio still needs a way to treat that case on the same $N$.

