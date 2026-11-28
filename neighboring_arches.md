# Moving a prime pair from a smaller arch

If two odd primes satisfy $p+r=N-h$, keeping $p$ and moving $r$ by the positive even integer $h$ gives $p+(r+h)=N$. The question is whether a suitable smaller arch supplies a row on which $r+h$ is prime. The first result gives many rows on one common smaller arch for *each fixed target* on which at most two prime factors survive. The second constructs an ordinary factor tree showing how many fresh choices can coexist with repeated returns to one old factor.

## Many transfers with at most two factors on one nearby arch

**Proposition.** Write $g(N)=N/\varphi(N)$. For every sufficiently large even $N$, there is an even $h$ with $2\le h\le 3\lceil N^{1/6}\rceil$ and at least
$$
 c\,g(N)\frac{N}{(\log N)^3}
$$
distinct oriented prime pairs $p+r=N-h$ for which $m=r+h=N-p>N/(\log N)^4$ is prime or semiprime. Here semiprime means the product of two primes counted with multiplicity. The constant $c>0$ is absolute. A single $h$ works for all the counted pairs.

**Proof.** Put $L=\log N$ and $H=\lceil N^{1/6}\rceil$. Quantitative Chen gives $\gg g(N)N/L^2$ primes $p$ for which $m=N-p$ has one or two prime factors. Its usual singular factor is comparable to $g(N)$, since away from 2 the ratio involves products of factors $1+O(1/\ell^2)$. Discard $p=2$ and $m\le N/L^4$ at a cost of at most $1+N/L^4$. [Bordignon, Johnston and Starichkova, Theorem 3](https://arxiv.org/pdf/2207.09452)

Divide the line into blocks $[a,a+H)$ with $a$ a multiple of $H$. Call a block bad if *every* real $t\in[a-H,a)$ has fewer than $H/(2L)$ primes in $(t-H,t]$. For blocks meeting the retained range of $m$, their previous blocks lie within $[N/(2L^4),N]$ for large $N$, and these previous blocks are disjoint. On any dyadic interval $[Y,2Y]$ covering this range with $Y\le N$, Zaccagnini's Selberg-integral bound at $H\ge Y^{1/6}$, with his parameter $\varepsilon(Y)=0$, gives
$$
 \int_Y^{2Y}\left|\pi(t)-\pi(t-H)-\frac{H}{\log t}\right|^2dt
 \ll \frac{YH^2}{L^2}\left(\frac{\log L}{L}\right)^2.
$$
Use dyadic intervals descending from $N$, so $\log t\le L$ and $\log Y\asymp L$. A deficit below $H/(2L)$ then contributes at least $H^2/(4L^2)$ per unit length. Since the dyadic lengths sum to $O(N)$, the total length of bad blocks is $O(N(\log L)^2/L^2)$. [Zaccagnini, *Primes in almost all short intervals*, opening theorem](https://bibliotekanauki.pl/articles/1390756.pdf)

In one such block the possible $p=N-m$ lie in an interval of length $H$, containing $O(H/\log H)=O(H/L)$ primes by Brun–Titchmarsh. This estimate also holds for a block abutting zero, by the usual prime-counting upper bound. Thus at most $O(N(\log L)^2/L^3)=o(N/L^2)$ retained Chen rows fall in bad blocks. This extra logarithm matters because Chen rows have density of order at least $1/L^2$. [Koukoulopoulos, Theorem 20.1](https://dms.umontreal.ca/~koukoulo/documents/publications/primes.pdf)

In each remaining block choose a $t$ from its previous block with at least $H/(2L)$ primes in $(t-H,t]$. For every retained $m$ in the block these primes $r$ satisfy $0<m-r\le3H$. They are odd because the intervals lie above $N/(3L^4)$ for large $N$. The numbers $h=m-r$ are therefore positive and even. The total number of triples $(p,r,h)$ is $\gg g(N)NH/L^3$. Averaging over at most $3H$ shifts proves the proposition. At one fixed shift, different $p$'s give different oriented pairs.

**What a counterexample would force.** Every one of the transferred endpoints $m$ would be a semiprime. Its larger prime factor exceeds $\sqrt N/L^2$. Each such prime divides fewer than $\sqrt N L^2+1$ distinct integers below $N$. Consequently the transfers from that *one* smaller arch would expose $\gg g(N)\sqrt N/L^5$ distinct proper prime factors. This is a supply of fresh branches large enough to exceed any previously recorded list smaller than that bound. A fixed arch can still contain that many primes.

One can express the remaining test without any ambiguity about parity. On the oriented pairs with $1\le\Omega(r+h)\le2$, let $T_h$ count all rows and $S_h$ sum $\lambda(r+h)=(-1)^{\Omega(r+h)}$. The number of successful transfers is exactly $(T_h-S_h)/2$. The proposition bounds $T_h$ from below. A counterexample would attain the extreme equality $S_h=T_h$ on *every* shift. The Liouville–Goldbach theorem supplies negative-negative signs on unrestricted decompositions. Its scaling arguments can introduce common factors. It gives no bound for $S_h$ on these rows, where the shared prime, the source prime, and the limit of two factors all matter. [Liouville–Goldbach proof, especially the final dilation step](https://github.com/CaptainSude/Liouville-Goldbach/blob/main/lean/PROOF.md)

### Excluding nearly equal factors on the transferred rows

**Stronger conclusion.** There is an absolute $\delta>0$ with the following property. If a sufficiently large even $N$ has no Goldbach pair, a single smaller arch $N-h$, with $2\le h\le3\lceil N^{1/6}\rceil$, supplies transfers whose semiprime endpoints collectively contain at least $N^{1/2+\delta}$ distinct proper prime factors, each exceeding $N^{1/2+\delta}$. The shift can be chosen to give $\gg g(N)N/L^3$ such semiprime rows, where $L=\log N$. This exponent is existential.

To prove it, keep the triples from the first proposition *before averaging over shifts*. Discard $p\le N/L^4$ as well at the Chen-row stage. There are at most $N/L^4$ such rows, so the lower bound $\gg g(N)NH/L^3$ remains valid. In particular $p,r>N/(2L^4)$ for large $N$. Put $0<\eta\le1/10$. If $m=ab$ with $a\le b$ both prime and $a\ge N^{1/2-\eta}$, then the three numbers
$$
 b,\qquad ab-h,\qquad N-ab
$$
are prime. For fixed $a,h$, the variable $b$ lies within $[1,V]$ with $V=N/a\ge\sqrt N$. All three primes exceed $V^{1/100}$ on the triples being counted. Sieve these three linear forms up to that cutoff. Omit 2 and 3. Each sieving prime $\ell$ is smaller than $a$. The forbidden classes for $b$ are $0,h/a,N/a\bmod\ell$. There are three distinct roots unless $\ell\mid Nh(N-h)$. The exceptional local survival product increases the generic product by at most $C g(N)g(h)g(N-h)$. Indeed one collision costs $(\ell-2)/(\ell-3)=(1-1/\ell)^{-1}(1+O(\ell^{-2}))$. Two collisions imply $\ell$ divides all three integers $N,h,N-h$, whose three factors of $(1-1/\ell)^{-1}$ cover the increase up to $1+O(\ell^{-2})$.

For squarefree $s$ the discrepancy from the local density on $[1,V]$ is at most $3^{\omega(s)}$ by residue counting. Summing discrepancies to level $V^{1/2}$ costs $O(V^{1/2}(1+\log V)^2)$. The dimension-three upper sieve therefore gives
$$
 O\!\left(g(N)g(h)g(N-h)\frac{N}{aL^3}\right)
$$
choices per $a,h$ with an absolute constant. The reciprocal-prime sum over $N^{1/2-\eta}\le a\le\sqrt N$ is $O(\eta+1/L)$ uniformly, by partition into dyadic intervals and the prime-counting upper bound. [Upper sieve, Koukoulopoulos, Theorem 18.11(a)](https://dms.umontreal.ca/~koukoulo/documents/publications/primes.pdf)

The factor depending on the shift is bounded on average even with $N$ fixed. On any interval of length $3H$ in $[1,N]$ one has $\sum g(n)^2\ll H+L^2\ll H$. Expand $g(n)^2=\sum_{d\mid n}f(d)$ with $f$ supported on squarefree integers and $f(\ell)=(1-1/\ell)^{-2}-1=2/\ell+O(\ell^{-2})$, extended multiplicatively there. Counting multiples gives the bound since $\sum f(d)/d=O(1)$ and $\sum_{d\le N} f(d)\le\prod_{\ell\le N}(1+f(\ell))\ll L^2$. Cauchy–Schwarz now gives $\sum_{h\le3H}g(h)g(N-h)\ll H$.

Consequently all the nearly equal factor pairs together account for at most $C(\eta+1/L)g(N)NH/L^3$ triples. The lower bound before this subtraction is $c g(N)NH/L^3$. Choose a fixed $\eta>0$ small enough that $C\eta<c/4$, then take $N$ large. A single even shift still has $\gg g(N)N/L^3$ transferred endpoints which are prime or have smaller prime factor $a<N^{1/2-\eta}$. On a counterexample, all are semiprimes, with larger factor $b>N^{1/2+\eta}/L^4$. At this shift a specified $b$ can occur for at most $\pi(N^{1/2-\eta})\ll N^{1/2-\eta}/L$ choices of $a$. Each product determines $r$ and $p$. This gives $\gg g(N)N^{1/2+\eta}/L^2$ distinct larger prime factors. Taking $\delta=\eta/2$ proves the conclusion for all sufficiently large $N$.

This subtraction works because the reciprocal sum of primes in the deleted band tends to zero as the band narrows. Extending it to all smaller factors loses that small quantity. Even more than $\sqrt N$ distinct larger factors fit on the arch because the $\sqrt N$ ceiling applies only to the *smaller* factor of a composite. No contradiction follows from that ceiling.

### Choosing between the two factors

There is a local escape rule for a semiprime transfer. Write $N=p+ab$ and $r=ab-h$, where $p,r,a,b$ are prime. Fix an old prime $t\nmid N$ distinct from $p,r$. If $t\mid N-1$ **or** $t\mid N^2-h$, then at least one of $N-a,N-b$ avoids $t$. Indeed, if both were divisible by $t$, then $a\equiv b\equiv N\bmod t$. It would follow that $p\equiv N-N^2$ and $r\equiv N^2-h\bmod t$. One of the two primes would be divisible by $t$, contrary to the stated exclusions. The rule only rules out a simultaneous immediate return through this one old prime. A different old factor can still occur.

For instance $2194=53+2141$ gives $2200-53=2147=19\cdot113$ after shifting by six. The branch through 19 gives $2181=3\cdot727$, whose least factor sends the search back to the $3,13$ cycle. Since $3\mid2199$ the rule guarantees the other branch avoids 3. That branch actually finishes the search, with $113+2087=2200$. The primality of 2087 is stronger than the conclusion of the rule.

## A tree that branches and repeatedly returns to the same prime

**Proposition.** Fix $A,B>0$. Given any sufficiently large even $N$ and any previously visited set of at most $(\log N)^B$ primes, there is a restart outside that set with a complete binary tree of ordinary factor choices of depth at least $c_0\log\log N-1$, for an absolute $c_0>0$. The labels in the tree are distinct unvisited primes smaller than $N/2$. At each vertex $p$, the least prime factor of $N-p$ is the *same* prime $t$, the least odd prime not dividing $N$. The two displayed children of each internal vertex are additional proper prime factors. Moreover one even $M\in[N-N/(\log N)^A,N)$ has a prime pair at every leaf $r$, namely $r+(M-r)$. Adding $N-M$ to either summand of each of these pairs gives a composite with least factor $t$.

The tree specifies edges available to a backtracking search. Other edges can leave it, and the state $t$ can itself lead to a prime pair. Its depth grows with the target. It gives a finite guarantee on any individual arch.

**Choosing leaves.** The prime number theorem gives $t=O(\log N)$ because the product of all primes below $t$ divides $N$. Write $L=\log N$ and take $Y_0=\lceil L^{B+5}\rceil$. Let $m_0$ be a power of two in $[8Y_0,16Y_0)$. Choose $\lceil L^3\rceil$ different odd residues between $Y_0$ and $m_0$ that are residues of neither a visited prime nor a prime divisor of $N$. At most $L^B+\log_2 N$ residues are forbidden. For each chosen residue impose it modulo $m_0$ and impose $r\equiv N\pmod t$. These are reduced classes modulo $tm_0$. Linnik's theorem supplies distinct primes in them, all greater than $Y_0$ and at most $L^{C_B}$ for some fixed $C_B$. [Koukoulopoulos, Theorem 27.1](https://dms.umontreal.ca/~koukoulo/documents/publications/primes.pdf)

Write $H_0=N/L^A$. Consider the even shifts $0<h\le H_0$ with $h\equiv-N\pmod t$. For each candidate $r$, the prime $s=N-h-r$ is required in the residue $N\bmod t$ in $[N-H_0-r,N-r)$. Conversely each such odd prime gives an eligible $h$. Siegel–Walfisz at the two endpoints gives asymptotically $H_0/((t-1)L)$ choices, uniformly in $t=O(L)$ and these $r$. The error beats any required fixed power of $L$. There are $H_0/(2t)+O(1)$ eligible shifts. Averaging gives one $h$ with $\gg L^2$ successful candidate leaves. Set $M=N-h$. Both $r$ and $s$ are congruent to $N\bmod t$, coprime to $N$, and both $N-r$ and $N-s=r+h$ exceed $t$. The coprimality for $s$ follows also from $N/2<s<N$. Every prime below $t$ divides $N$, so the shifted partners have least factor $t$. [Siegel–Walfisz, Theorem 12.1](https://dms.umontreal.ca/~koukoulo/documents/publications/primes.pdf)

**Building parents.** Let $K=6\max(2,L_0)$, where $L_0$ is a Linnik exponent in the bound $P(q,a)\le q^{L_0}$. Set $d=\lfloor\log L/(2\log K)\rfloor$ and choose $2^d$ successful leaves. In particular $2^d<L$. If the current layer has labels at most $Y$, take a power of two $m_1\in[8Y,16Y)$. For each pair of children $u,v$, choose an odd residue $a\in(Y,m_1)$ avoiding residues of the visited set, all labels already chosen and all prime divisors of $N$. There are fewer than $L^B+2L+\log_2 N$ exclusions. Use the reduced class
$$
 p\equiv a\pmod{m_1},\qquad p\equiv N\pmod{tuv}.
$$
Here $t,u,v$ are distinct odd primes coprime to $N$. Linnik gives a new prime $Y<p\le(16Y^4)^{L_0}\le Y^K$. Use this bound as the ceiling for the next layer after the current layer's parents have all been chosen. Starting with $Y=L^{C_B}$ (enlarged if needed), the maximum label after $d$ stages has logarithm at most $C_B K^d\log L=O_B(\sqrt L\log L)$. All vertices therefore lie below $N/2$ for large $N$. Each complement is divisible by $t$ and, for an internal vertex, by the two distinct children. Since the parent is coprime to $N$, its complement has no prime factor below $t$. This proves all assertions.

## Choosing the shift

The three primes needed for an oriented transfer from $M=N-h$ have the forms $p,M-p,N-p$. At a prime $\ell$ their forbidden residues for $p$ are $0,M,N\bmod\ell$. For even $M,N$, these exhaust a residue system precisely when $\ell=3$ and $M,N$ are the two different nonzero residues modulo 3. In that case every transfer would have to use the prime 3 itself in at least one of the three positions. When there is no such obstruction, CRT supplies an allowed residue simultaneously for every chosen finite list of prime moduli.

**At 2,200** the 34 unordered prime pairs for 2,198 all have their two summands congruent to 1 modulo 3. Adding 2 to either endpoint sends the ordinary smallest-factor search to $3\to13\to3$. But a shift of 6 succeeds, since $2194=41+2153$ and $2200=47+2153$.

**At 25,592** the ordinary backtracking tree has root 7,589, children $17,353$, and leaf pairs $(5,11)$ under 17 and $(47,179)$ under 353. Each node's complement has least factor 3. The four leaves pair with $25583,25577,25541,25409$, respectively, on 25,588. All 212 unordered prime pairs on 25,588 fail to transfer by 4. On 25,592 itself, $3+25589$ succeeds.

**What can be proved at exactly 6.** On every sufficiently large even $N$ there are $\gg N/(\log N)^3$ primes $N/3<p<N/2$ for which both $N-p$ and $N-6-p$ avoid every prime below $N^{1/9}$. To see this, sieve the two reflected forms over those primes $p$. Modulo an odd prime $\ell$, remove the distinct *nonzero* residues among $N,N-6\bmod\ell$ from the reduced residues for $p$. At 3 at most one of the two reduced residues is removed. At 2 none is removed. At larger primes at most two of the $\ell-1$ reduced residues are removed. Thus the local survival product is $\gg1/(\log N)^2$ and satisfies the uniform dimension-two sieve condition by Mertens' product. At squarefree modulus $s\le N^{0.49}$ there are at most $2^{\omega(s)}$ reduced forbidden classes for simultaneous divisibility. The weighted Bombieri–Vinogradov estimate makes their total progression discrepancy $O_D(N/(\log N)^D)$ for any fixed $D$. The variable $p>N/3$ is larger than every prime dividing these moduli. The dimension-two lower sieve applies since $0.49/(1/9)=4.41$ exceeds its sifting limit $4.2665$ rounded up. Multiplication by the prime mass $\asymp N/\log N$ proves the assertion. Prime values of the two reflected forms remain undistinguished from rough composites at this cutoff. [Weighted Bombieri–Vinogradov, Exercise 26.2](https://dms.umontreal.ca/~koukoulo/documents/publications/primes.pdf) · [Dimension-two sifting limit](https://www.irif.fr/~numeration/uploads/Main/swaenepoel_20240130.pdf)

**Allowing multiples of 6.** For any $H(X)/\log X\to\infty$, almost every even $N\in[X,2X]$ admits a successful transfer from $N-h$ with $0<h\le H(X)$ and $6\mid h$. To check this, call an odd prime isolated if it has no earlier odd prime in its own residue modulo 6 within distance $H$. In each class the isolated primes are spaced by more than $H$. Counting the prime 3 separately gives $O(1+X/H)$ isolated primes up to $2X$. When there is no such transfer both summands of every Goldbach pair at $N$ must be isolated. The classical almost-all asymptotic gives $\gg X/(\log X)^2$ ordered prime pairs on all but $o(X)$ even targets. Distinct target totals use disjoint ordered pairs, so the number of targets without a transfer is
$$
 o(X)+O\!\left((1+X/H)^2(\log X)^2/X\right)=o(X).
$$
This argument controls the number of exceptional targets and leaves their identity open. [Bhowmik and Grimmelt, survey of the exceptional set](https://doi.org/10.1007/s10476-026-00191-z)

**Finite check at exactly 6.** Every even $14\le N\le10{,}000{,}000$ had a prime pair transferred from $N-6$. The program tests every such target against the primes $q$ for which $q-6$ is prime and tests whether $N-q$ is prime. The largest minimum $q$ observed was 2,909, first required at 9,128,908. The code independently enumerates the source pairs through 4,000. Proving the fixed-six statement for all sufficiently large targets would also prove there are infinitely many prime pairs differing by six. Indeed, with finitely many eligible $q$'s, a finite union of translates of the primes would cover only $o(X)$ targets through $X$. Zhi-Wei Sun has proposed a stronger eventual condition requiring both $q-6$ and $q+6$ prime. [Sun's related conjecture, OEIS A220091](https://oeis.org/A220091/internal) · [Reproduce the finite checks](neighbor_transfers.py)
