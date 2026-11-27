# Can a failed arch force infinitely many fresh prime factors?

Fix the even target $N$. A complement step takes a prime $p$ to a prime divisor of the composite $N-p$. A factor is **fresh** if it has never appeared before in this same arch. An infinite sequence of fresh factors would contradict the finite bound $q\le (N-3)/3$ for prime factors of odd composite partners of odd primes. The issue is whether the next factor can always be fresh. The following two results address different parts of that question.

## 1. The ordinary complement rule can repeat after arbitrarily many discoveries

At $N=2200$ all choices from 3 are forced: $2200-3=13^3$ and $2200-13=3^7$. This is Bożek’s two-vertex exceptional component. The arch also contains $47+2153=2200$. Thus the example directly tests the local inference about factor choices. It does not satisfy the global assumption of a Goldbach counterexample. [Bożek, *Exceptional autonomous components of Goldbach factorization graphs*](https://arxiv.org/abs/1909.09900)

**Proposition.** For every $k\ge2$, there are infinitely many even targets, divisible by 4 and coprime to 3, with a Goldbach pair somewhere on the arch, for which repeatedly taking the *least* prime factor from 3 gives a cycle of exact length $k$.

**Proof.** Set $r_1=3$. Choose increasing primes $r_2,\ldots,r_k$, each congruent to 1 modulo all earlier $r_j$ with $j\ge2$. Require $r_i\equiv1\bmod3$ for $2\le i<k$ and $r_k\equiv2\bmod3$. These are reduced residue classes, so Dirichlet’s theorem supplies each prime. Prescribe $N$ by the Chinese remainder theorem as follows:

- $N\equiv0\bmod4$ and $N\equiv r_k\bmod3$.
- $N\equiv r_{j-1}\bmod r_j$ for $2\le j\le k$.
- $N\equiv0\bmod q$ for all other odd primes $q\le r_k$.

For each $j\ge2$, among the vertices only $r_{j-1}$ has residue $r_{j-1}$ modulo $r_j$. Earlier vertices are distinct integers less than $r_j$, the vertex $r_j$ has residue zero, and later vertices have residue one. At modulus 3, only $r_k$ has the prescribed residue two. All the other prime moduli in the construction divide $N$ and divide none of the vertices. Thus the only prime at most $r_k$ dividing $N-r_i$ is its prescribed successor. Choosing $N>2r_k$ makes each complement composite.

One can simultaneously put a prime pair on another row. Choose a prime $s>r_k$ congruent to 1 modulo the product of the cycle primes. If $A$ denotes the specified residue of $N$ modulo the combined modulus $M$, then $\gcd(A-s,M)=1$. At each cycle prime $A$ differs from 1, at every other odd modulus prime $A$ is zero and $s$ is nonzero, and $A-s$ is odd. Take arbitrarily large primes $P\equiv A-s\bmod M$ by Dirichlet’s theorem and set $N=P+s$. All the required properties hold. $\square$

For example $N=1348$ gives $3\to5\to17\to11\to7\to3$. Its five complements are $1345=5\cdot269$, $1343=17\cdot79$, $1331=11^3$, $1337=7\cdot191$, and $1341=3^2\cdot149$. The arch contains $29+1319$. The proposition controls the least-factor path. Other factor choices can leave that path.

## 2. The broader switch can force a long series of genuinely fresh factors

Let $b,a,t$ be the three smallest odd primes not dividing $N$, in that order. They are $O(\log N)$: below $t$ all primes except $b,a$ divide $N$, and the prime number theorem gives $\vartheta(x)\sim x$. Use $b$ as anchor. The [previous reachability proof](switching.md) shows that from every admissible least-factor state one can reach $a$ in at most one change for sufficiently large $N$.

**Proposition.** On every sufficiently large even arch, the switches from $a$ include prime-left rows $(p,N-p)$ whose composite partners have the **same least prime factor $t$**, and which collectively supply at least $\lfloor N^{3/5}\rfloor$ distinct proper prime factors larger than $N^{3/5}$. This conclusion is unconditional. It illustrates both how to guarantee fresh factors and how the same old small factor can coexist with all of them.

**Proof.** The logarithmic count below adapts the classical shifted-prime method of Goldfeld. His fixed-shift theorem alone does not establish the uniform statement here. The progression estimates below handle the varying target and the extra congruences. [Goldfeld, *On the number of primes p for which p+a has a large prime factor*](https://www.math.columbia.edu/~goldfeld/PrimeShifts.pdf)

Put $Q=abt^2$ and consider primes
$$
N/3<p<N/2,\qquad p\equiv-N\bmod ab,\qquad p\equiv N-t\bmod{t^2}.
$$
This specifies one reduced class modulo $Q$. For each such $p$, $T=N+p$ is an allowed switch from $a$: it is an odd multiple of $ab$ coprime to $N$, since $2<N/p<3$. Put $m=N-p=th$. Then $h\equiv1\bmod t$ and $\gcd(h,NQ)=1$. The primes below $t$ all divide $Nab$ and none divides $m$. Thus $t$ is precisely the least factor of $m$.

Write $H=N/6$, $X=(\operatorname{li}(N/2)-\operatorname{li}(N/3))/\varphi(Q)\sim H/(\varphi(Q)\log N)$, and $L=H/\varphi(Q)$. Since $Q\ll(\log N)^4$, the prime number theorem for these progressions gives $(1+o(1))X$ rows. Each $\log h=\log N+O(\log\log N)$. The total logarithmic weight of the $h$ is $(1+o(1))L$.

Let $A_d$ count the rows with $d\mid h$. For $(d,NQ)=1$ this is one reduced class modulo $Qd$, as $d\mid h$ is equivalent to $p\equiv N\bmod d$. For any fixed sufficiently large $J$, choose $B$ in the Bombieri–Vinogradov theorem and put $D=N^{1/2}/(Q\log^B N)$. Its interval version at both endpoints gives
$$
\sum_{\substack{d\le D\\(d,NQ)=1}}|A_d-X/\varphi(d)|\ll N/\log^J N.
$$
The moduli $Qd$ are distinct. Changing an endpoint convention costs at most $O(D)$ in the total error. All errors below are uniform in the target. [Bombieri–Vinogradov, Theorem 18.9](https://dms.umontreal.ca/~koukoulo/documents/publications/primes.pdf)

Expand $\log h=\sum_{q^j\mid h}\log q$, where $q$ is prime and $j\ge1$. Let $\theta=121/200=0.605$. Bound the contribution from prime bases $q\le N^\theta$ in three parts.

1. For $q^j\le D$, the last estimate with weight at most $\log N$, and $\sum_{q\le D}\log q/(q-1)=\log D+O(1)$, give a total at most $(1/2+o(1))L$. The terms $j\ge2$ in the main term use $\sum_{q\ \mathrm{prime}}\sum_{j\ge2}\log q/\varphi(q^j)=O(1)$, by absolute convergence.
2. For $q^j>D$ and $j\ge2$, bound $A_{q^j}$ by $N/q^j$, counting all multiples up to $N$. The resulting total is $O(N\log^2 N/\sqrt D)=o(L)$. Indeed the number of powers with exponent at least two up to $x\le N$, counted with their exponents, is $O(\sqrt x\log N)$. Sum over dyadic intervals above $D$.
3. For $D<q\le N^\theta$ and $j=1$, the interval Brun–Titchmarsh inequality gives $A_q\le (2+o(1))H/(\varphi(Q)(q-1)\log(H/(Qq)))$ when $q\nmid NQ$. The ratio $H/(Qq)$ tends uniformly to infinity. Partial summation of the prime-weight sum in part 1, using $\log D/\log N=1/2+o(1)$, bounds this contribution by
   $$
   \left(2\int_{1/2}^\theta\frac{du}{1-u}+o(1)\right)L.
   $$
   [Interval Brun–Titchmarsh inequality](https://arxiv.org/abs/2312.16090)

The total fraction accounted for is at most $1/2+2\log(100/79)+o(1)=0.971445\ldots+o(1)<1$. A positive fraction of $L$ must come from primes $r>N^\theta$. Each row contributes at most $\log N$ in total. Each $r$ divides the partners of at most $N/r\le N^{1-\theta}$ rows, since those partners are distinct integers below $N$. There are consequently $\gg N^\theta/(\varphi(Q)\log N)$ distinct such primes. This exceeds $N^{3/5}$ for all sufficiently large $N$. Each is a proper divisor of $m=th$. $\square$

**What this buys the reductio.** Allow a switch to select any factor from the composite endpoint; after selecting a large one, return to ordinary complement steps. Assume there is no prime pair. From the canonical state $a$, choose one of the large factors $r$ outside the recorded list as long as fewer than $\lfloor N^{3/5}\rfloor$ large primes have been seen. Pair $r$ with $N-r$, which by hypothesis is composite, and take its least prime factor $u\le\sqrt N$. As $r$ is coprime to $N$, so is $u$. If $u=b$, take the least factor of $N-b$ instead, which is coprime to $bN$ under the same hypothesis. We now have an admissible small state and can return to $a$ by the earlier theorem. This constructs a connected walk with repeated opportunities for a fresh discovery. Returning through an old prime is permitted. It is not a proof that the very next factor of each ordinary complement must be new.

There is ample space for the guaranteed distinct factors. Proper factors of odd composite partners are at most $(N-3)/3$, and primes up to this bound number on the order of $N/\log N$. Also the lower bound is asymptotic with no numerical threshold supplied. The fact that it exceeds the number of possible *least* factors creates no contradiction: these large factors occur alongside a smaller one.

## 3. A descent one could try in place of infinitude

Write a failed row as $N=p+kr$ with $p,r$ odd primes and $k>1$ odd. Re-pair $r$. A prime factor $s\mid N-r$ with $s>(N-r)/k$ produces another representation $N=r+k's$ with $k'=(N-r)/s<k$. A proof that some representation at every minimal coefficient $k>1$ permits such a descent (or another move decreasing $k$) would end at $k=1$ and prove Goldbach. At $k=3$ an odd composite partner has all proper factors at most one third of its value, so that last step requires a prime partner. For example $38=5+3\cdot11$ but $38-11=27$; the same arch has $38=7+31$. No uniform descent or escape from every finite list has been established.
