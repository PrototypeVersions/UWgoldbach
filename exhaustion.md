# What can an exhausted arch tell us?

For even $N\ge8$, take the least odd prime $b$ coprime to $N$. The seed tests $b+(N-b)$. If its partner is composite, the initial state is its least prime factor $r$. A switch from $r$ tests any row $(T-N,2N-T)$ where $T$ is odd, $br\mid T$, $N+1<T<2N-1$ and $\gcd(T,N)=1$. The least prime factor of either composite endpoint is a possible next state. Thus a bound of one switch allows a scan of all eligible rows from the initial state. The results below use precisely this broadened version of the September rule. [Rule and reachability proof](switching.md)

Four results distinguish what happens on a single arch from what can be proved over many arches.

1. The seed or first switch succeeds for a density-one set of even targets. For every fixed $A>0$, all but $O_A(X/(\log X)^A)$ even targets up to $X$ succeed within two switches.
2. If $3\nmid N$, any prime pair missed after the small states have been reached forces an explicit simultaneous primality pattern. This gives a pointwise upper bound on the number of such pairs.
3. On a positive proportion of even targets, the June least-factor walk cycles forever, the first September switch can succeed, and at least $cN/(\log N)^4$ actual prime pairs cannot be tested by any September state. A single arch can exhibit all three behaviors.
4. A direct construction lets a fixed arch escape a prescribed list of old factors while the product of the primes to avoid stays within a proved bound. For targets coprime to 15 the bound reaches $N/3$.

## Seeing the distinction at 218

The least factors of $218-3=215$ and $218-5=213$ are 5 and 3, so the June walk starting at 3 repeats. The first September state is 5. Its permitted multiple $T=225$ gives $7+211=218$.

The same arch contains $19+199=218$. The four primes $19,79,139,199$ are in arithmetic progression. To display the outer pair the switch must use $T=218+19=3\cdot79$ or $T=218+199=3\cdot139$. Both 79 and 139 exceed $\sqrt{218}$, while every auxiliary state is at most $\sqrt{218}$. Neither orientation of this representation is available at any state.

The example at 218 concerns least factors. For the June rule allowing **every** prime factor, $2200-3=13^3$ and $2200-13=3^7$ give a cycle that survives all choices at those two states. [More on complement-factor cycles](reductio.md)

## 1. How often does a switch succeed?

**Prime pairs in the required residue classes.** Let $Q$ be odd and coprime to $N$, and write $t=N\bmod Q$. A representation with primes
$$
p\equiv-t\bmod Q,\qquad q\equiv2t\bmod Q,\qquad p+q=N
$$
gives $Q\mid N+p$. If the primes are distinct, $\gcd(N+p,N)=1$. For even $N>4$ the primes are odd and both exceed one, so $T=N+p$ is an allowed row whenever $Q$ is the product of the current state and the anchor.

Here is the analytic estimate used below. On $X/2<N\le X$, for each odd $Q\le C(\log X)^2$ and each reduced $t\bmod Q$, the number of even $N\equiv t\bmod Q$ lacking such a representation by **distinct** primes is
$$
\ll_{B,C} XQ/(\log X)^B
$$
for every fixed $B>0$. To see this, use Theorem 1.4 of Salmensuu's preprint. Take its $R=Q$, its summation limit $Y=\lceil X/Q\rceil$, and the two reduced residues $b_1=-t$, $b_2=2t$ represented in $[1,Q]$. The theorem bounds a sum of absolute errors. Retaining just this modulus and these residues costs at most $O_B(Y^2Q^2/(\log Y)^B)$. Its range condition holds for every fixed polylogarithmic upper bound on $Q$. Write $N=Qn+b_1+b_2$, so $n\asymp X/Q$ on the indicated interval. The main term is $(Q/\varphi(Q))^2\mathfrak S_Q(N)n$. For even $N$ its singular series has an absolute positive lower bound. Indeed, after the factor at 2, all remaining factors are at least $1-1/(\ell-1)^2$ over odd primes $\ell$, whose product is positive. Higher prime powers contribute $O(\sqrt X(\log X)^3)$ to the weighted sum for any one target, by counting the possible powers and bounding the other weight. A diagonal prime pair contributes at most $(\log X)^2$. These bounds are $o(X/Q)$ throughout this range. A target lacking a distinct pair in those classes therefore costs $\gg X/Q$ in absolute error. Dividing proves the estimate. This uses the mean-value theorem itself, so there is no need to discard any fixed residue class or modulus. [Juho Salmensuu, *The Goldbach conjecture with summands in arithmetic progressions*, arXiv version, Theorem 1.4](https://arxiv.org/pdf/2106.00778)

**One switch.** First restrict to $b\le B_0$ and initial least prime factor $r\le R_0$, with both cutoffs fixed. The preceding estimate, summed over finitely many $Q=br$ and $t$, leaves $o(X)$ exceptions. The discarded targets have arbitrarily small upper density among the evens. Indeed, $b>B_0$ forces $N$ to be divisible by every odd prime through $B_0$. Among the remaining finitely many $b$, a composite seed partner with least factor $>R_0$ forces $N-b$ to avoid divisibility by every odd prime through $R_0$. By counting residue classes modulo the corresponding primorial, for each fixed $b$ these have relative upper density at most $\prod_{3\le\ell\le R_0,\ \ell\ {\rm prime}}(1-1/\ell)$. Choose $B_0$ large first and then $R_0$ large. The latter product tends to zero. This proves density one. The seed alone has density zero, since for each fixed $b$ the primes $N-b$ have density zero, and the same tail argument applies to $b$.

**Two switches.** Let $a$ be the least odd prime coprime to $bN$. For all sufficiently large $N$, every initial state $r$ can reach $a$ in at most one switch. The proof uses the Chinese remainder theorem and inclusion–exclusion, and gives $ab\ll(\log N)^2$. Apply the estimate with $Q=ab$. Every successful target outside its exceptional set needs at most one further switch, from $a$. Allowing all possible $Q\le C(\log X)^2$ and $t\bmod Q$ gives total dyadic exceptions
$$
\ll_B \frac{X}{(\log X)^B}\sum_{Q\le C(\log X)^2}Q^2
\ll_B \frac{X}{(\log X)^{B-6}}.
$$
Take $B>A+6$. Summing dyadic intervals above $\sqrt X$ and bounding the smaller targets trivially gives the claimed bound up to $X$. A proof for all even targets would require ruling out each individual exception. [Elementary first change of state](switching.md)

## 2. Which representations can the switches miss?

Take $3\nmid N$ and distinguish an ordinary pair $p<q$, $p+q=N$, $p>3$. The primes $p,q$ are both $-N\bmod3$. The two inner entries
$$
u=(N+p)/3,\qquad v=(N+q)/3
$$
make $p,u,v,q$ an arithmetic progression. Both $u$ and $v$ lie between $N/3$ and $2N/3$, are odd, are coprime to $N$, and sum to $N$. From any prime $r\ge5$ dividing $uv$ with $r\le\sqrt{2N/3}$ we can expose the outer pair using $T=3u$ or $3v$. For sufficiently large $N$ every such $r$ is reachable from a composite seed in at most two changes of state. Define $H(N)$ to count ordinary pairs without any such divisor. This is an arithmetic upper bound on the pairs a search with access to those states could miss. At a target where the seed already succeeds the definition still makes sense. [Two-step reachability theorem](switching.md)

A small example of a restriction is available modulo 5. Suppose $5\nmid N$, $5\le\sqrt{2N/3}$ and $p,q>5$. If $5\nmid(q-p)$, the four entries of the progression are distinct modulo 5. If they all avoided zero, their sum would vanish modulo 5, since the sum of the four nonzero residues vanishes. Their sum is $2N$, a contradiction. Consequently one of $u,v$ is divisible by 5, and the pair can be tested at state 5. Any pair counted by $H(N)$ in this case must satisfy $p\equiv q\bmod5$.

**Bound.** Uniformly for $3\nmid N$,
$$
H(N)\ll \left(\frac{N}{\varphi(N)}\right)^3\frac{N}{(\log N)^4}.
$$

**Proof.** At most one of $u,v$ is divisible by 3. Orient the pair so that $3\nmid v$, using either orientation if both are coprime to 3. Write $u=3^j s$, $3\nmid s$. For a pair counted by $H(N)$, every prime other than 3 dividing $uv$ exceeds $\sqrt{2N/3}$. Products of two of these primes, even equal primes, exceed either inner entry. Thus $v$ is prime, and $s$ is either 1 or a prime above the cutoff. Pure powers $s=1$ give $O(\log N)$ pairs. Otherwise the following four values must all be prime.
$$
s,\qquad N-3^j s,\qquad 3^{j+1}s-N,\qquad 2N-3^{j+1}s.
$$
The last two are the outer primes, in either order. Since $u<2N/3$ and $s>\sqrt{2N/3}$, we have $3^j<\sqrt{2N/3}$. Put $Y=N/3^j$, so that $\log Y\asymp\log N$. All positive candidates lie in an interval of length at most $Y$ in the variable $s$.

For $\ell\ge5$ prime with $\ell\nmid N$, there are exactly four forbidden residues of $s\bmod\ell$. In the coordinate $w=3^{j+1}s/N\bmod\ell$ they are $0,1,2,3$. For $\ell\mid N$ there is just one forbidden residue, zero. Sieve the full interval $1\le s\le Y$, writing $\nu(\ell)$ for this number of forbidden residues. For squarefree $d$ supported on the sieving primes the Chinese remainder theorem gives discrepancy at most $4^{\omega(d)}$ from $Y\prod_{\ell\mid d}\nu(\ell)/\ell$. The usual upper sieve of dimension four applies uniformly because its product hypothesis follows from $\nu(\ell)\le4$ for $\ell\ge5$ and Mertens' product formula. For detail, use part (a) of the fundamental lemma with $z=Y^{1/100}$ and level $z^{50}=Y^{1/2}$. The sum of discrepancies is $\ll\sqrt Y(1+\log Y)^3$, since $4^{\omega(d)}\le\tau_4(d)$ and the sum of the four-fold divisor function up to $D$ is $\ll D(1+\log D)^3$. A prime value of any form equal to a sieving prime contributes at most $4z$ further candidates, since each form is injective. [Koukoulopoulos, *The Distribution of Prime Numbers*, Theorem 18.11(a)](https://dms.umontreal.ca/~koukoulo/documents/publications/primes.pdf)

The resulting bound for this $j$ is
$$
\ll \frac{Y}{(\log Y)^4}
\prod_{\substack{\ell\mid N\\\ell\ge5,\ \ell\ {\rm prime}}}\frac{\ell-1}{\ell-4}
\ll \frac{Y}{(\log Y)^4}\left(\frac{N}{\varphi(N)}\right)^3.
$$
The first product corrects the four-root sieve at primes dividing $N$. For the second inequality, each correction divided by $(1-1/\ell)^{-3}$ is $1+O(\ell^{-2})$. The convergent product absorbs the difference. Sum the geometric series in $Y=N/3^j$ and absorb the pure powers. This proves the bound.

## 3. Many actual prime pairs can be invisible on the same arch

Suppose $p,u,v,q$ are four increasing primes in arithmetic progression, all greater than 3. Their common difference is divisible by 3. At $N=p+q=u+v$ we have $3\nmid N$, $N+p=3u$ and $N+q=3v$. For $N>9$, the inner primes exceed $N/3>\sqrt N$. No admissible state $r$ can divide either $u$ or $v$. Thus **no switch at any state** can test $p+q$, even though it is a genuine representation.

There exists an absolute $c>0$ such that for every sufficiently large $X$, at least $cX$ even targets in $(X/2,X]$ have all three properties below.

- The June least-factor walk starting at 3 repeats $3,5,3,5,\ldots$.
- The September rule finds some prime pair at its first switched state, 5.
- At least $cN/(\log N)^4$ distinct unordered prime pairs on that target are unavailable to every September state.

**Proof.** Count four-prime progressions $30(h+id)+19$, $i=0,1,2,3$, in the box $X/100<h<11X/1000$, $X/1000<d<2X/1000$. Their endpoint sums are in $(X/2,X]$ for large $X$. Green and Tao's unconditional Corollary 1.7 applies. The four linear parts are pairwise nonproportional, their image has codimension two, the region has area comparable to $X^2$, and the local product is positive. For $\ell=2,3,5$ each form has the fixed unit residue 19. For other primes choose $d=0\bmod\ell$ and avoid $30h+19=0\bmod\ell$. The large-prime factors are $1+O(1/\ell^2)$ by pairwise independence of the distinct linear forms modulo $\ell>5$. Thus there are $\gg X^2/(\log X)^4$ progressions. Equivalently, the weighted theorem gives $\gg X^2$ and each prime tuple has weight $O((\log X)^4)$; tuples containing a higher prime power contribute $O(X^{3/2}(\log X)^5)$. [Green and Tao, *Linear equations in primes*, Corollary 1.7 and Example 5](https://annals.math.princeton.edu/wp-content/uploads/annals-v171-n3-p08-p.pdf)

Let $J(N)$ count the outer pairs supplied by this box. A pair determines its progression and $(h,d)$ uniquely. Each contributes to $H(N)$. The bound in section 2 gives
$$
\sum_{X/2<N\le X} J(N)^2\ll \frac{X^3}{(\log X)^8}.
$$
Indeed $\sum_{n\le X}(n/\varphi(n))^6\ll X$. To see this, expand $(n/\varphi(n))^6=\prod_{\ell\mid n}(1+g(\ell))$ with $g(\ell)=(1-1/\ell)^{-6}-1=O(1/\ell)$ and bound the average by $\prod_\ell(1+g(\ell)/\ell)<\infty$. Give $J$ the value zero off the sums of these progressions. Removing targets with $J(N)<\delta X/(\log X)^4$ costs at most $\delta X^2/(\log X)^4$ in the first moment. Choose fixed $\delta>0$ smaller than half the lower-bound constant. Cauchy–Schwarz with the displayed second moment then leaves $\gg X$ targets.

Every constructed $N$ is $8\bmod30$. Hence $N-3$ has least prime factor 5, and $N-5$ has least prime factor 3. The direct June walk repeats from its first step. Section 1 with the **fixed** $Q=15$, $t=8\bmod15$, shows that all but $o(X)$ of these targets have a switched prime pair in the classes $7,1\bmod15$. Discarding those exceptions preserves $\gg X$ targets and proves all three assertions together.

## 4. Escaping a specified list on one fixed arch

There is a direct version of the suggested reductio that guarantees a genuinely new prime. Let $S$ be any finite set of previously encountered primes coprime to $N$. At the reachable state $a$, put
$$
L=\operatorname{lcm}\left(ab,\prod_{r\in S}r\right).
$$
If a legal row uses a multiple $T$ of $L$, then every $r\in S$ sees the two endpoints as $-N$ and $2N\bmod r$. Both residues are nonzero because $r$ is odd and coprime to $N$. Thus either both endpoints are prime or every prime factor of every composite endpoint is fresh relative to $S$.

Here are two sufficient size conditions on the list.

- For every sufficiently large even $N$, $L\le N/(12\log N)$ suffices. Put $y=N/L$. The prime number theorem gives $\vartheta(3y/2)-\vartheta(4y/3)>y/12$ for all sufficiently large $y$, where $\vartheta(z)=\sum_{p\le z}\log p$. If all these primes divided $N$, their logarithms would sum to at most $\log N$. Since $y\ge12\log N$, there is a prime $h\nmid N$ in $(4y/3,3y/2]$. Then $T=Lh$ is a legal multiple, with both endpoints at least $N/3$. [Prime number theorem, Koukoulopoulos](https://dms.umontreal.ca/~koukoulo/documents/publications/primes.pdf)
- If $\gcd(N,15)=1$, then $b=3$, $a=5$, and $L\le N/3$ suffices for $N>14$. The sequence obtained by interleaving $3^j$ and $5\cdot3^{j-1}$ for $j=1,2,\ldots$ starts $3,5,9,15,27,45,\ldots$. Consecutive ratios are $5/3$ and $9/5$, and every term is coprime to $N$. Take the first term $h>(N+1)/L$, whose predecessor exists since $L\le N/3$. Then $N+1<Lh\le9(N+1)/5<2N-1$. Again $T=Lh$ is legal. This second argument only requires that state 5 be available. Reachability from the seed is guaranteed for sufficiently large $N$ if the seed is composite.

Under the counterexample hypothesis, select the least prime factor of either composite endpoint. It is fresh and gives a valid state. The earlier one-step reachability argument allows a return to $a$ to test an enlarged list. This guarantees another discovery whenever the enlarged $L$ still meets the stated condition. For $L\ge2N$ there is no multiple of $L$ in the permitted interval. Other values of $T$ can still avoid every old factor.

The exact outstanding covering question can be written without requiring $L\mid T$. Restrict to the central rows with $T=abk$, $4N/(3ab)<k<3N/(2ab)$ and $\gcd(k,N)=1$. Both endpoints exceed $\sqrt N$ for $N>9$, so a row is a prime pair exactly when $k$ avoids the two classes
$$
k\equiv N(ab)^{-1},\quad 2N(ab)^{-1}\pmod\ell
$$
for every prime $\ell\le\sqrt N$ coprime to $abN$. Primes dividing $abN$ already miss both endpoints. Under the counterexample hypothesis these classes must cover **every** such $k$. Proving a gap in that cover for every sufficiently large even $N$ would supply a pointwise route to Goldbach for large targets. A proof with an explicit threshold would also permit checking the remaining finite interval.

## Finite check

The program uses exact integer arithmetic and the same state and row generators as the earlier experiments. For each first-switch failure it exhausts the reachable states or finds a winning row. Run the companion script with Python 3. [exhaustion_experiments.py](exhaustion_experiments.py)

| Even $N$ | Seed succeeds | First switch | Second switch | Search exhausted |
|---|---:|---:|---:|---:|
| 8–10,000 | 2,023 | 2,915 | 55 | 4 |
| 10,002–50,000 | 6,416 | 13,525 | 59 | 0 |
| 50,002–100,000 | 7,353 | 17,622 | 25 | 0 |
| 100,002–1,000,000 | 113,570 | 336,394 | 36 | 0 |
| **Total** | **129,362** | **370,456** | **175** | **4** |

The four exhausted targets are $54,126,150,330$. Each has a Goldbach representation. The arithmetic classification in section 2 was checked on every ordinary pair in the 665 eligible arches through 2,000. The respective counts $(\text{ordinary pairs},H(N))$ at $10^4,10^5,10^6$ were $(127,25),(810,75),(5402,311)$. These are counts of pairs lacking the stated small divisor. Some could be tested by a larger state. The direct list-escape construction was also checked on all 2,940 qualifying target and squarefree-modulus combinations through 2,000.

## What remains for a reductio

An infinite walk on one finite arch forces a repeated state. Even a cycle starting at the seed can coexist on that arch with many genuine prime pairs. The average theorem proves that switching rows usually escapes to a prime pair. Its exceptional-set estimate still admits individual arches with no pairs at all. The upper bound for $H(N)$ likewise admits zero pairs. To complete a reductio along this route, one needs a pointwise reason that an individual hypothetical pair-free arch violates an arithmetic condition. None of the counting bounds proved here yields such a contradiction.
