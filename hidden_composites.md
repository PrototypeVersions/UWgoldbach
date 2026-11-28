# How much composite weight can a factor search leave unexplained?

Keep the even target $N$ fixed. Both endpoints of a row must lie in $I=[X,2X]$. Counts are ordered, with the diagonal counted once. Two questions have different answers. The original screen exposes many double-composite rows outside a small exceptional set. A relaxed screen does so on every sufficiently large central arch. With the original screen, a deeper search gives a uniform upper bound for the remaining error. The comparison below identifies where each estimate falls short of proving Goldbach.

## Credit a factor found on either side

Let $P$ be the prime indicator on $I$, $w$ the previous weight, and $G_N=(P*P)(N)$. All functions vanish outside $I$, and $*$ denotes additive convolution. Suppose $F$ equals $w$ on endpoints where we have exhibited a proper factor, and zero elsewhere. Set $h=w-F$ and $U=h-P$. The remaining weight $U$ is supported on unresolved composites. The one-sided count $P*h$ and the integer count $h*h$ give the exact identity
$$
 L_N=2(P*h)(N)-(h*h)(N)=G_N-(U*U)(N).
$$
The earlier correction $2P*w-w*w+F*F$ misses $U*U+2F*U$. The additional correction $2F*(h-P)$ is obtainable from $F*h$ and the one-sided prime count $F*P$. Consequently a row can be removed from the error as soon as **either composite endpoint** exhibits a factor. The analysis still uses one-sided primality information. The factor marks themselves only require sieving multiples of known primes.

Let $Z\ge(2X)^{1/3}$ and mark proper factors at most $Z$. The survivor weight $h$ is then 1 on the integers with least prime factor greater than $Z$, and 0 elsewhere, for the range of $Z$ considered below. Every surviving composite is a product of exactly two primes greater than $Z$. Write $H_Z(N)$ for the number of ordered rows where both endpoints are surviving composites. Thus $G_N-L_N=H_Z(N)$.

## A pointwise error bound

Put $g(N)=N/\varphi(N)$ and $J=1+\log(\sqrt{2X}/Z)$. Uniformly for all even $2X\le N\le4X$, all sufficiently large $X$, and $(2X)^{1/3}\le Z\le\sqrt{2X}$,
$$
 0\le G_N-L_N=H_Z(N)
 \ \ll\ g(N)\frac{XJ^2}{(\log X)^4}.
$$
The implied constant is absolute; this note does not give a numerical value. In particular testing primes only through $\sqrt X/2$ leaves $O(g(N)X/\log^4 X)$ composite–composite rows. At $Z=X^{1/2-\eta}$ in the displayed range the bound is $O(g(N)X(\eta+1/\log X)^2/\log^2 X)$. Both statements concern a specified arch.

**Proof.** A row counted here gives $N=pb+cd$, with all four letters prime, $p\le b$, $c\le d$, and $p,c\in(Z,\sqrt{2X}]$. There are $O(1)$ possible $p\mid N$ in this range. Their multiples give only $O(X^{2/3})$ rows and can be absorbed in the bound. Fix a remaining prime $p$. Divide the range for $c$ into $O(J)$ dyadic intervals $C<c\le2C$, starting at $Z$. Since $X\le cd\le2X$, the corresponding $d$ lie in $[X/(2C),2X/C]$. The box has side lengths $U_1\asymp C$, $U_2\asymp X/C$ and area $\asymp X$. Enlarging a final partial box only enlarges an upper bound. The basic constraint is
$$
 cd\equiv N\pmod p,\qquad b=(N-cd)/p.
$$

We count points of this modular hyperbola subject to a sieve for the three variables $c,d,b$. For a small prime $\ell\ne p$ the forbidden residue pairs modulo $\ell$ are those satisfying $cd(N-cd)\equiv0\bmod\ell$. Their number is $3\ell-2$ if $\ell\nmid N$ and $2\ell-1$ if $\ell\mid N$. For squarefree $s$ composed of sieving primes, let $\nu(s)$ be the product of these counts.

Here is the distribution estimate that allows the three primality conditions to be used. In one prescribed residue pair modulo $s$, the allowed $c,d$ are progressions of step $s$ in the box. If their lengths are $M_1,M_2$, Fourier expansion modulo $p$ gives the hyperbola count
$$
 \frac{p-1}{p^2}M_1M_2
 +O\!\left(\sqrt p\,\log^2(2p)+\frac{M_1+M_2}{p}\log(2p)\right).
$$
Indeed both nonzero frequencies give a Kloosterman sum of absolute value at most $2\sqrt p$ by Weil. The sum of the absolute values of the unnormalized nonzero Fourier coefficients of each progression is $O(p\log(2p))$ by the geometric series formula. A single zero frequency gives a complete sum of $-1$ and the zero-zero term gives $p-1$. These bounds also hold for progressions longer than $p$, because complete periods vanish at nonzero frequencies. [Elkies, *An application of Kloosterman sums*](https://people.math.harvard.edu/~elkies/M229.09/kloos.pdf)

Write $Y=(p-1)U_1U_2/p^2\asymp X/p$. Replacing $M_i$ by $U_i/s+O(1)$ costs $O((U_1+U_2)/(sp)+1)$ in the main term. Since $p,C\ge Z$ and $Z\ge (2X)^{1/3}$, all errors per prescribed residue pair are $O(X^{1/3}\log^2 X)$. The number of points with a forbidden pair at every prime dividing $s$ therefore equals
$$
   Y\,\frac{\nu(s)}{s^2}+O(\nu(s)X^{1/3}\log^2 X).
$$
At level $D=X^{1/20}$ the sum of these errors is $O(X^{1/3+1/10}\log^4 X)$: use $\nu(s)\le s\,3^{\omega(s)}$ and the mean bound for the ternary divisor function. This is $o(Y/\log^3 X)$ uniformly since $Y\gg\sqrt X$.

Apply the dimension-three upper sieve, for example removing primes below $X^{1/1000}$. All the primes sought exceed this cutoff. For odd $\ell\nmid N$ local survival is $(1-1/\ell)(1-2/\ell)$, and for $\ell\mid N$ it is $(1-1/\ell)^2$. One may omit 2. The generic product is $O((\log X)^{-3})$, and replacing its local factors at the odd prime divisors of $N$ costs at most a constant times $g(N)$ in total. The sieve dimension condition is uniform since the exceptional factors only increase survival. This bounds each box by $O(g(N) X/(p\log^3 X))$. Finally $\sum_{Z<p\le\sqrt{2X}}1/p\ll J/\log X$ by the prime-counting upper bound on dyadic intervals. Summing over $p$ and the $O(J)$ boxes proves the theorem. [Koukoulopoulos, Theorem 18.11(a)](https://dms.umontreal.ca/~koukoulo/documents/publications/primes.pdf)

**Why an upper bound alone cannot give the last sign.** At $Z=\sqrt X/2$ the order $X/\log^4 X$ is actually attained, up to constants, on a positive proportion of central even targets. Take the primes in $[1.19\sqrt X,1.21\sqrt X]$. Their unordered products give $\gg X/\log^2 X$ distinct surviving composites by the prime number theorem and unique factorization. Any two sum to a target in $[5X/2,7X/2]$. Summing $H_Z(N)$ therefore gives $\gg X^2/\log^4 X$ there. The pointwise upper bound and $\sum_{N\le4X}g(N)^2\ll X$ show by Cauchy–Schwarz that $\gg X$ targets each contribute $\gg X/\log^4 X$. For the mean bound on $g^2$, expand $\prod_{p\mid N}(1+[(1-1/p)^{-2}-1])$ and use the convergent Euler product after averaging divisibility by squarefree integers. Thus some arches genuinely have many hidden rows at this depth. On a target with $G_N=0$, the identity still allows $L_N=-H_Z(N)$.

### A sufficient count that uses only factor tests

Let $R_Z(N)$ count all ordered central-window rows for which trial factors through $Z$ mark neither endpoint. This count uses no endpoint primality input. In the same range as the theorem,
$$
 0\le R_Z(N)-G_N\ll g(N)\frac{XJ}{(\log X)^3}.
$$
To prove it, orient a surviving composite first and write it $pb$ with $Z<p\le\sqrt{2X}$ as above and $b$ prime. Put $V=X/p$. The two numbers $b,N-pb$ avoid all primes below $V^{1/100}$ on a counted row. Apart from $p\mid N$, already costing $O(X^{2/3})$ rows in total, the upper sieve on $b$ in an interval of length $O(V)$ gives $O(g(N)V/\log^2 V)$ choices. There are two forbidden classes away from $2pN$ and one at divisors of $N$. The squarefree-modulus discrepancy is at most $2^{\omega(d)}$, so level $\sqrt V$ suffices. Summing $1/p$ as above and allowing either orientation gives the bound.

For example take $Z=\sqrt X/\log X$. If an even target has no prime pair in the window, it must satisfy
$$
  R_Z(N)\ll g(N)X\log\log X/(\log X)^3.
$$
For any fixed $0<\epsilon<1$, a uniform lower bound $R_Z(N)\gg g(N)X/(\log X)^{3-\epsilon}$ on every sufficiently large central even target would contradict that inequality and prove the large-target part of Goldbach. Such a lower bound would allow a loss of nearly one logarithm relative to $X/\log^2 X$. This argument supplies the upper bound required by the reductio. It leaves the lower bound for the same factor cutoff open.

At $Z=\sqrt X/2$ the order $X/\log^3 X$ in the factor-only error can also occur on a positive proportion of central targets. Pair each of the balanced semiprimes from the preceding construction with the primes in $[1.4X,1.5X]$, then use the same second-moment argument for $g(N)$. These mixed rows explain the difference between the bound for the factor-only count and the sharper bound available with a one-sided prime count.

## What is provable for the original visible factors

Keep the original cutoffs and let $K_N$ be the mass of rows with a displayed medium factor on both sides. For **each fixed $A>0$**, apart from $O_A(X/(\log X)^A)$ even targets in $[5X/2,7X/2]$,
$$
 K_N\gg g(N)X/(\log X)^2.
$$
This controls exceptions by number and does not identify their targets. Here is a proof using a subfamily of explicitly factored semiprimes and the classical circle method.

Let $a$ range over primes in disjoint intervals $[U,1.1U)$, starting at $X^{1/4}$, multiplying $U$ by 1.1, and stopping before the right endpoint exceeds $X^{3/10}$. For each interval take primes $d\in[X/U,2X/(1.1U)]$. Each product $ad$ is in $I$ and determines its factors uniquely. Its sole medium factor in the original screen is $a$. Write $S(\alpha)=\sum e(\alpha ad)$ over these rectangles with $e(t)=e^{2\pi i t}$. The $N$th Fourier coefficient of $S^2$ counts ordered pairs of the products at total $N$, and each contributes $1/4$ to $K_N$.

**Major arcs.** Put $Q=(\log X)^B$, with $B$ a sufficiently large fixed constant depending on $A$. Take the disjoint arcs $|\alpha-h/q|\le Q/X$ about reduced fractions with $q\le Q$, interpreted modulo 1. On an arc the Siegel–Walfisz theorem on each prime variable, followed by partial summation, gives
$$
 S(h/q+\theta)=\frac{\mu(q)}{\varphi(q)}I(\theta)+O_{B,E}(X/(\log X)^E)
$$
for every fixed $E$, where $I(\theta)$ sums $\iint e(\theta uv)\,du\,dv/(\log u\log v)$ on the same rectangles. Both variables exceed a fixed power of $X$, and the derivatives in partial summation, the number of classes, and the number of boxes cost only powers of $\log X$. Products of reduced residues are uniform among the reduced residues, which gives the displayed Ramanujan factor. [Siegel–Walfisz, Koukoulopoulos, Theorem 12.1](https://dms.umontreal.ca/~koukoulo/documents/publications/primes.pdf)

The continuous endpoint density whose Fourier transform is $I$ is bounded below by $c/\log X$ on $[1.1X,1.8X]$: every smaller-factor interval contributes $\gg1/\log^2 X$ there by the change $v=t/u$, and there are $\asymp\log X$ intervals. The density is also $O(1/\log X)$ everywhere. Its self-convolution at every central target is therefore $\asymp X/\log^2 X$. Integration in the large factor gives $|I(\theta)|\ll (X/\log X)/(1+X|\theta|)$. Extending the singular integral from $|\theta|\le Q/X$ to the real line costs $O(X/(Q\log^2 X))$ times the absolute sum of local coefficients, which is $O(g(N))$ for even $N$ by Euler products.

The full singular series is $\sum_{q\ge1}\mu^2(q)c_q(N)/\varphi(q)^2\asymp g(N)$ on even targets, where $c_q(N)$ is the Ramanujan sum. At $\ell\mid N$ the Euler factor is $1+1/(\ell-1)$, and at other primes it is $1-1/(\ell-1)^2$. For the truncation error, the mean of $|c_q(N)|$ over $1\le N\le4X$ is $O(\tau(q))$ for squarefree $q$ by $|c_q(N)|\le(q,N)$ and divisor expansion. As $\sum_{q>Q}\tau(q)/\varphi(q)^2\ll Q^{-1/2}$, the tail exceeds any fixed positive constant on only $O(XQ^{-1/2})$ targets. Hence, outside such a set, the major arcs give $\gg g(N)X/\log^2 X$.

**Minor arcs.** Approximate $\alpha$ by $h/q$ with $Q<q\le X/Q$ and $|\alpha-h/q|\le1/q^2$, by Dirichlet approximation off the major arcs. For one rectangle with variable lengths comparable to $U,V$ and $UV\asymp X$, Cauchy–Schwarz, expansion in the large variable, and geometric summation in the other give
$$
 |S_{\rm rect}(\alpha)|^2
 \ll (UV)^2\left(\frac1V+\frac1q+\frac{\log(2q)}U+
                         \frac{q\log(2q)}{UV}\right).
$$
The coefficients in both variables are bounded by 1. In the expanded off-diagonal sum use $\sum_{j\ll V}\min(U,\|\alpha j\|^{-1})\ll(V/q+1)(U+q\log(2q))$, obtained by splitting into blocks of length at most $q/2$ and spacing the fractional parts. After summing the $O(\log X)$ rectangles, choosing $B$ large makes $\sup_{\rm minor}|S|\ll X/(\log X)^E$ for any desired fixed $E$. Parseval gives $\int |S|^2\ll X$ by uniqueness of the selected factorization. The sum over targets of the squared minor-arc coefficient is at most $\int_{\rm minor}|S|^4\ll X^3/(\log X)^{2E}$. Thus only $O_A(X/(\log X)^A)$ targets can have a minor-arc error larger than a sufficiently small constant times $X/\log^2 X$. Combining with the major arcs proves the assertion. This use of Parseval is precisely where the proof permits exceptional arches. [Bilinear sums, Montgomery and Vaughan, Chapter 17](https://personal.science.psu.edu/rcv4/Vol2/Vol2.pdf)

## A supply of visible composite rows on *every* central arch under a relaxed screen

Change the lower cutoff from $X^{6/25}$ to $X^{1/10}$ and the upper cutoff for the medium factors from $X^{1/3}$ to $X^{1/6}$. Keep the same rule assigning half weight to exactly one medium factor. On every sufficiently large even $N\in[5X/2,7X/2]$, there are
$$
  \gg g(N)X/(\log X)^2
$$
ordered rows in $I$ in which *each* endpoint has a displayed factor in $[X^{1/10},X^{3/25})$ and every prime factor of the remaining cofactor is at least $X^{1/6}$. Hence each of these rows contributes $1/4$ to the visible composite–composite weight in the relaxed screen.

**Proof.** Choose distinct primes $a,b$ in the displayed factor band, neither dividing $N$. One class modulo $ab$ enforces $a\mid x$, $b\mid N-x$. Its parameter $t$ ranges over an interval of length $\gg X/(ab)\gg X^{19/25}$ because the endpoint window has overlap length at least $X/2$. The cofactors are of the form $u_0+bt$ and $v_0-at$, with $a(u_0+bt)+b(v_0-at)=N$. At $\ell\nmid ab$ the two roots to sieve coincide precisely for $\ell\mid N$; at $\ell\mid ab$ there is just one root since $a,b\nmid N$. The error for a squarefree sieve modulus $s$ is $O(2^{\omega(s)})$ by counting residue classes in an interval. At level $D=X^{0.73}$ the total error $O(D(1+\log D))$ is negligible compared with $X/(ab\log^2 X)$. The dimension-two lower sieve applies because $\log D/\log(X^{1/6})=4.38$, above its sifting limit. The local survival product is $\gg g(N)/\log^2 X$: removing one rather than two roots at an odd $\ell\mid N$ gains $(\ell-1)/(\ell-2)$, and the $O(1)$ prime divisors of $N$ above $X^{1/6}$ affect $g(N)$ by only $1+o(1)$. This proves a lower bound $\gg g(N)X/(ab\log^2 X)$ per choice. [Dimension-two lower sieve, Koukoulopoulos, Example 18.12 and references 33–34](https://dms.umontreal.ca/~koukoulo/documents/publications/primes.pdf)

The sum of $1/a$ over eligible primes in this band tends to $\log(6/5)>0$. Deleting divisors of $N$ costs $o(1)$ since only $O(1)$ such large primes divide $N$. Requiring $a\ne b$ also costs $o(1)$ in the reciprocal double sum. Every counted row determines its ordered pair $a,b$ uniquely, since the cofactors have no medium prime factor. Summing completes the proof.

**The cost of the relaxation.** Even removing every row with a visible factor on either side fails to give a uniformly positive margin at the relaxed depth. To see this, consider semiprimes in $I$ with both factors greater than $X^{1/6}$. In any fixed subinterval $[\alpha X,\beta X]\subset I$ their number is asymptotic to $(\beta-\alpha)(\log5)X/\log X$. Sum over the smaller prime at exponent $t$; the prime number theorem gives the coefficient $\int_{1/6}^{1/2}dt/[t(1-t)]=\log 5$. The primes themselves have coefficient 1. It follows that, summed over central targets, the ordered pairs of these undiscovered semiprimes outnumber the prime pairs asymptotically by the factor $(\log5)^2$. To restrict to central sums, partition $[1,2]^2$ into fixed small squares and approximate the strip $5/2\le u+v\le7/2$ from within and without. Both pair counts pick up the same positive area factor. These semiprimes alone already make the central aggregate of the relaxed residual score negative.

At the original cutoffs, fixing the two medium factors first gives a progression of length at most $O(X^{1-2(6/25)})=O(X^{0.52})$. At a cofactor cutoff $X^{1/3}$ the corresponding ratio of logarithms is at most $1.56+o(1)$, well below the sifting limit used above. A lower bound for the original visible composite weight on *every* arch would need more information than this separate estimate for each fixed pair of factors. Moreover that lower bound must be strong enough to exceed the deficit.

## Exact checks

For each of the seven previous scales, the program takes every even $5X/2\le N\le7X/2$. It marks composites by trial-prime multiples and computes $L_N$ from the one-sided count and the total surviving count. Independently it computes $G_N$ and $H_Z(N)$ by two exact integer convolutions and checks $G_N-L_N=H_Z(N)$ on each target. The finite audit uses 82,157 arch-window choices. The original double-medium mass was zero on 120, 429, and 2 targets at the first three scales respectively, and positive at every tested central target at the four larger scales.

| $X$ | Targets | Inconclusive with factors $<X^{1/3}$ | Inconclusive with factors $\le(2X)^{1/3}$ | Maximum $H_Z(N)$ at $Z=\sqrt{2X}/2$ |
|---:|---:|---:|---:|---:|
| 300 | 151 | 13 | 4 | 4 |
| 1,000 | 501 | 2 | 0 | 8 |
| 3,000 | 1,501 | 0 | 0 | 16 |
| 10,000 | 5,001 | 0 | 0 | 36 |
| 20,000 | 10,001 | 0 | 0 | 46 |
| 30,000 | 15,001 | 0 | 0 | 58 |
| 100,000 | 50,001 | 0 | 0 | 136 |

All 15 initially inconclusive cases gave positive scores once the already-used factor list was extended through 17 where necessary. At $N=1022$, $X=300$, after testing through 13 the sole unordered surviving composite pair is $493+529$, with $493=17\cdot29$ and $529=23^2$. The two ordered versions exactly offset the two ordered versions of $499+523$, leaving score zero. Testing 17 removes the blocking row and gives score 2, before 23 is tested. This finite observation supplies no universal cutoff.

[Run the exact factor audit](factor_cutoffs.py)
