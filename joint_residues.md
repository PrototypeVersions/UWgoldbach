# What simultaneous residue tests force on one arch

Fix an even target $N$ and take the rows $x+(N-x)=N$ with both endpoints in $I=[X,2X]$. Use the [medium-factor weight](fixed_arch_routes.md). An endpoint with a factor below $X^{6/25}$ has weight zero. Among the remaining endpoints the weight is 1, $1/2$, or 0 according as it has zero, one, or at least two prime factors in $[X^{6/25},X^{1/3})$, counting multiplicities. In the results below $X$ is sufficiently large that all primes in the window have weight 1, as is also the case in all the examples.

Write $T(S)=\sum_S w(x)w(N-x)$ for the mass in a reflection-invariant set of ordered rows $S$, and $D(S)=2A(S)-T(S)$ where $A(S)$ sums $w(N-p)$ over prime first endpoints $p$. Then $D(S)=G(S)-C(S)$, with $G$ the number of ordered prime pairs and $C$ the weight of composite pairs. Mixed rows cancel under reflection. Write $b(S)=-D(S)$ and $b=b(\mathrm{all})$. If $b<0$ there is already a pair. All the counts below use ordered rows, including the diagonal once.

## Two incompatible allocations of the deficit

A class modulo $m$ consists of all rows whose first endpoint falls in the unordered residue pair $\{r,N-r\}\bmod m$. For two such partitions take any unions of classes $F,H$, one from each partition. On every arch,
$$
 G(\overline F\cap\overline H)\ \ge\ b(F)+b(H)-b-T(F\cap H).
$$
Indeed $b(F)+b(H)-b=b(F\cap H)+D(\overline F\cap\overline H)$, and $b(F\cap H)\le T(F\cap H)$. In particular a positive right side forces a pair **outside both selections**.

There is an exact interpretation when each partition separately has only nonpositive margins. If the arch had no pair, the observed deficits would have to be the row and column sums of a nonnegative array $c_{ij}$ bounded above by the intersection masses $T_{ij}$. In this relaxed model such an array exists if and only if the displayed test fails for **all** $F,H$. Put capacities $b_i$ on edges from the source to the first partition, $T_{ij}$ between partitions, and $b'_j$ from the second partition to the sink. The inequalities are precisely the cut conditions for a flow of value $b$. A feasible real flow is a consistency result for these data; it need not assign the actual integer factorizations to the rows. [Max-flow/min-cut, MIT lecture notes](https://ocw.mit.edu/courses/6-854j-advanced-algorithms-fall-2008/resources/notes_flow/)

**An exact example.** For $N=1016$, $X=300$, the total margin is $-3$. Modulo 5 all three deficit units are in the class with one endpoint $0\bmod5$. Modulo 7 all three are in the class with one endpoint $0\bmod7$. Every other class in each partition has margin zero. Their overlap has total mass 2, from $421+595$ and $505+511$ and their reflections. Each unordered row contributes mass 1. With no prime pair all three deficit units would have to fit in that overlap. The inequality certifies at least one ordered prime row outside the overlap and, more specifically, outside both selected classes. The pair is $439+577$.

**An upper bound for an individual overlap.** Take distinct odd prime moduli $p,q$ with $pq\le X^{1-\delta}$, $\delta>0$ fixed. Uniformly for individual reflected classes $F,H$ and $N\in[2X,4X]$,
$$
 T(F\cap H)\ \ll_\delta\ \frac{N}{\varphi(N)}\frac{X}{pq(\log X)^2}.
$$
By the Chinese remainder theorem there are at most four ordered residues $r\bmod pq$. In each, write $x=r+pqt$; the parameter interval has length at most $Y+1$ with $Y=X/(pq)\ge X^\delta$. Its positive-weight rows avoid the prime divisors below $Y^{1/100}$ of $x(N-x)$. An odd prime $\ell\nmid pqN$ forbids two classes of $t$; one dividing $N$ but not $pq$ forbids one. We may omit 2 and the two modulus primes. At squarefree $d$ composed of sieving primes the counting discrepancy is at most $2^{\omega(d)}$. The dimension-two upper sieve at level $\sqrt Y$ costs $O(\sqrt Y(1+\log Y))$ in total discrepancy. The generic local product is $O((\log Y)^{-2})$. The correction at $\ell\mid N$ is $(\ell-1)/(\ell-2)$, whose ratio to $(1-1/\ell)^{-1}$ is $1+O(\ell^{-2})$. Omitting the two modulus primes costs an absolute constant. Together these bounds prove the claim, also for a shortened interval of rows by extending the summation interval for $t$ if necessary. Summation gives the corresponding bound for unions of classes. The required lower bound on concentrations of the **deficits** is still missing. [Upper-bound sieve, Koukoulopoulos, Theorem 18.11(a)](https://dms.umontreal.ca/~koukoulo/documents/publications/primes.pdf)

## Visible factors can rule out a feasible allocation

Every endpoint of weight $1/2$ is explicitly composite. Let $K_N$ be the total mass of rows for which both weights are $1/2$. Both factors that certify compositeness are supplied by the original screen. Then
$$
 G_N\ge D_N+K_N .
$$
This also works in any reflected class. One can subtract these fully explained rows from the capacities and subtract the same known composite mass from the required deficits before applying the cut test. More generally, any set of rows on which both endpoints have certified proper factors gives a legitimate lower bound on $C_N$. A bound using all such rows must account for overlaps.

**A stress test.** At $X=133927$ and $N=466220$, the total margin is $-56.5$. The maximum class margins for prime moduli $3,5,7,11$ are respectively $-56.5,-23,-6.5,-7.5$. All four partitions together are consistent with a nonnegative deficit allocation bounded by their intersection masses. In native mass units, give a cell with labels $(i_1,\ldots,i_4)$ the amount
$$
 f(i_1,\ldots,i_4)=
 \frac{\prod_{j=1}^4 b_j(i_j)}{56.5^3}.
$$
Summing over the other coordinates returns each specified marginal. Across the 30 combinations of labels the largest ratio of the assigned amount to the available positive capacity is $62176/932137<0.067$; zero-capacity cells receive zero. Thus even exact knowledge of all intersection capacities and these four deficit marginals allows a feasible allocation in the relaxation.

Yet $K_N=59.5$. Subtracting the deficit gives $G_N\ge3$. A direct count gives 790 ordered pairs in the window. Modulo 13 the best class also has positive margin $12.5$. This example was selected by checking low-margin targets at scales just before a prime crosses the small-factor threshold. It tests a limit of the small-modulus proposal.

The earlier mean calculation also gives the size of the factor correction **on average**. Put $m(n)=1/2$ on the weight-$1/2$ endpoints and zero elsewhere, so $K=m*m$ in additive convolution notation. With $P_X$ the number of primes in $I$, the previous calculation gives $\sum m(n)/P_X\to c-\log 2$, where $c\simeq0.95336545$. Indeed composites with weight 1 are asymptotically $\log 2$ times the prime count; triples with all factors at least $X^{1/3}$ contribute $o(P_X)$. Consequently
$$
 \frac{\sum_N(D_N+K_N)}{P_X^2}
 \ \longrightarrow\ 1-c^2+(c-\log2)^2\simeq0.159 .
$$
This does not give a lower bound for $K_N-b$ on every arch.

The correction can even reverse the sign of the aggregate. As a separate weight experiment, change just the medium endpoint credit from $1/2$ to $2/3$ and again subtract the known composite pairs from the deficit. Put $h=\log2$ and $v=4(c-h)/3$. The uncorrected normalized mean tends to $1-(h+v)^2\simeq-0.0818$, while the corrected mean tends to $1-h^2-2hv\simeq0.0386$. The signs admit elementary error bounds. In the integral defining $c$, restricting to $a\le t\le1/4$ gives $c\ge\tfrac12\log(19/3)+2(1/4-a)\log(5/4)>0.927$. Using $\log(2-3t)\le1-3t$ gives $c\le\tfrac12\log(19/3)+\tfrac12\log((4/27)/(a(1-a)^2))<0.957$, where $a=6/25$. These bounds already imply the two claimed signs.

## A sufficient arithmetic condition for a small modulus

Use one representative $x\le N/2$ per unordered row. Let $s_x$ be **four times** its margin including its ordered multiplicity, and put $B=-\sum_x s_x$ in these integer units. Let $u_x=1+(N/2-x)^2$. These are distinct positive integers. For any odd prime $\ell$, $u_x\equiv u_y\bmod\ell$ precisely when $x\equiv y$ or $x\equiv N-y\bmod\ell$. Thus a residue of $u$ is exactly one reflected class among the occupied rows. Assume $B\ge0$.

Form the integer power series
$$
 F(t)=\prod_x(1+u_xt)^{-s_x}=\sum_{j\ge0}e_jt^j.
$$
**If every class modulo $\ell$ has nonpositive margin, then $\ell\mid e_j$ for every $j>B$.** Group the factors modulo $\ell$ by $u_x$. Every resulting exponent is nonnegative and their sum is $B$. The reduction is therefore a polynomial of degree at most $B$. In particular, any odd prime that does not divide a single nonzero forbidden coefficient certifies a positive class. When $B=0$ the first test is just the spatial moment $e_1=-\sum_x s_x u_x$.

These coefficients can be computed from one-sided prime moments and ordinary weighted sums. With $M_j=-\sum_x s_xu_x^j$, logarithmic differentiation gives
$$
 j e_j=\sum_{k=1}^j(-1)^{k-1}M_k e_{j-k},\qquad e_0=1.
$$
Each $M_k$ uses the same reflected weight $u_x^k$ on the two counts defining $D$. No estimate in this note proves that $e_{B+1}$ must be nonzero.

**Size of the modulus.** If $e_{B+1}\ne0$, some odd prime $\ell\ll (B+1)\log(2X)$ certifies a positive class. To see this, let $M=\sum_x|s_x|\le8(X+1)$ and $U=\max u_x\le 1+X^2$. Coefficientwise absolute values are bounded by those of $(1-Ut)^{-M}$, since each individual numerator or inverse factor is bounded by a geometric series. Thus $|e_j|\le {M+j-1\choose j} U^j$ and $\log|e_{B+1}|\ll (B+1)\log(2X)$ since $B\le M$. The product of the odd primes through $y$ grows as $\exp((1+o(1))y)$. It exceeds any nonzero coefficient's absolute value once $y$ is a sufficiently large constant times its logarithm plus a constant. For a bounded deficit this gives a logarithmic modulus on that specified arch. At $X=1000,N=3496$ the deficit is zero and $e_1=-851040$, which already certifies modulus 7.

In fact the full test is exact. In lowest terms over the rationals the numerator and denominator above have degrees $B+P$ and $P$, where $P=\sum_{s_x>0}s_x$. Distinct labels prevent cross-cancellation. If $e_{B+1},\ldots,e_{B+P}$ all vanish modulo $\ell$, multiplying the degree-$B$ truncation by the denominator gives the numerator exactly modulo $\ell$ by degree comparison. In the reduced polynomial identity each nonzero residue of $u_x$ must therefore have a nonnegative exponent. The degree bound further forces the total exponent from $u_x\equiv0$ to be nonnegative too. Hence all reflected classes modulo $\ell$ have nonpositive margins. One can replace the unknown $P$ in a sufficient length of this calculation by $8(X+1)$. At $N=3496$, $X=1000$, the greatest common divisor of $e_1,\ldots,e_{48}$ is $4320$. Thus the only inconclusive odd prime moduli on that arch are 3 and 5. High-order coefficient reconstruction contains information about individual prime rows. It offers no independent proof of positivity.

## Counting versus reconstructing the arch

Even when each class contains many rows, using enough moduli together can reconstruct all row signs. Suppose the overlap $[X,2X]\cap[N-2X,N-X]$ contains $H\ge2$ odd endpoints, indexed consecutively by $i=0,\ldots,H-1$ in steps of 2. Let $a_i$ be the signed contribution of that single ordered row after symmetrizing its one-sided score, so $a_i=a_{H-1-i}$. Reflected class sums of the **indices** modulo $m$ give the ordinary sums per residue, by halving a two-residue orbit and leaving a singleton as is. The index partition can be measured using modulus $2m$ on the original endpoints. Put $A(z)=\sum_i a_i z^i$.

The sums for each $m$ give $A\bmod(z^m-1)$. For all $m\le Q$, the common null polynomial must be divisible by $L(z)=\prod_{q\le Q}\Phi_q(z)$, where $\Phi_q$ is the $q$th cyclotomic polynomial. Its degree is $s=\sum_{q\le Q}\varphi(q)$. If $s>H-1$, reconstruction is unique by degree. If $s=H-1$, the only possible ambiguity is a scalar multiple of $L$. The polynomial $L$ is anti-reciprocal because $\Phi_1=z-1$ is anti-reciprocal and the other factors are reciprocal. The score is reciprocal, so the ambiguity is again zero. If $s<H-1$, the nonzero polynomial $L(z)(1-z^{H-1-s})$ is reciprocal of formal degree $H-1$, giving a genuine ambiguity for general real symmetric scores. Thus the exact reconstruction threshold for that data model is $s\ge H-1$. Since $s\sim 3Q^2/\pi^2$, index moduli on the order of $\sqrt H$ already suffice collectively. This is distinct from proving that a single *positive* class must occur among those moduli. [Summatory totient formula](https://www.nature.com/articles/s41598-021-99545-w)

## Finite comparison

For each listed $X$ the scan includes every even $5X/2\le N\le7X/2$. It compares the original margin, the single partitions, the two-partition relaxation, and the forced composite correction. Distinct scales are separate windows. The stress case above was tested separately.

| $X$ | Targets | $D\le0$ | Both 5 and 7 individually inconclusive among those | Rescued by their joint cut | Rescued by $D+K>0$ among $D\le0$ |
|---:|---:|---:|---:|---:|---:|
| 300 | 151 | 37 | 2 | 1 | 1 |
| 1,000 | 501 | 17 | 0 | 0 | 0 |
| 3,000 | 1,501 | 90 | 0 | 0 | 39 |
| 10,000 | 5,001 | 35 | 1 | 0 | 18 |
| 20,000 | 10,001 | 1,463 | 74 | 0 | 1,103 |
| 30,000 | 15,001 | 5 | 0 | 0 | 5 |
| 100,000 | 50,001 | 450 | 12 | 0 | 433 |
| **Total** | **82,157** | **2,097** | **89** | **1** | **1,599** |

In these seven windows one of the primes $3,5,7,11$ gave a positive class on every initially inconclusive target. The separate $466220$ example shows why that fixed list cannot be inferred from the table. The proposed sufficient test $\sum_m V_m>0$ from the previous note failed in 1,465 of the 2,097 cases with $D\le0$ when summed over the ten odd primes through 31. Taking the best individual $V_m$ still missed 161, and its class-normalized variant missed 65. All 463 cases with integer deficit $0\le B\le8$ had $e_{B+1}\ne0$. As a separate baseline, discarding every row with either endpoint of weight $1/2$ leaves only 15 cases with nonpositive total margin. This also drops mixed rows and uses a one-sided prime count with the stronger cube-root roughness condition on the partner. Its finite success is consistent with the gap in proving that count on a specified target. All these figures concern the selected windows.

The outstanding arithmetic question is whether, on every sufficiently large fixed arch, visible composite pairs and incompatible deficit concentrations can together account for **more** than its apparent deficit. The cut theorem controls the allowed overlap and the moment theorem supplies a modulus if a coefficient survives. Neither yet forces the required excess on a hypothetical exception.

[Exact computations](residue_obstructions.py)
