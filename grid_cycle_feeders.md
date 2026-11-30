# Counting feeders and cycles outside a small trap

Fix an even target $N$. Use the ordinary factor graph on odd primes $p<N-1$ coprime to $N$. At $p$, stop if $N-p$ is prime. Otherwise there is a directed edge to every distinct prime factor of $N-p$. Let $S$ be a prescribed set of old prime labels. This note asks how many starts outside $S$ either feed back into $S$ or enter another cycle without first offering two distinct choices outside $S$.

When inspecting a vertex outside $S$, mark it if its partner is prime or it has at least two distinct children outside $S$. Stop if there are no outside children. Otherwise follow the unique outside child. Children in $S$ are ignored in this test. The procedure stops at a marked vertex, an absorption into $S$, or a repeated vertex. In particular, a cycle detected by this test may have other choices into $S$. A mark for two children establishes a split in the ordinary graph. It does not itself establish a prime pair.

## A uniform count

**Theorem.** Fix $0<\alpha<1$ and an integer $d\ge1$. Put $L=\log N$ and $H=\log\log N$. Let $|S|\le L$ and $N^\alpha\le X\le N/4$. Among eligible primes in $[X,2X]$ outside $S$, the number whose walk fails to encounter a marked vertex at one of the first $d$ inspected vertices is
$$
 \ll_{\alpha,d} \frac{X H^{2d}}{L^{d+1}}.
\tag{1}
$$
This includes walks that stop early by absorption or repetition. The estimate is uniform in the old labels, which may be chosen after fixing the target. In particular, for any fixed $A$, by taking a sufficiently large fixed $d$ we get an upper bound $O_{\alpha,A}(X/L^A)$ for starts that forever feed or cycle without a split or successful stop outside $S$.

Compared with the [upper bounds for paths ending at a prime pair](factor-path-depth/main.tex), here the terminal need not be prime-paired. The extra input controlling path cofactors is that every other prime factor stays in the prescribed set.

### Counting integers supported on the old labels

Let $\mathcal K$ consist of the positive integers whose prime factors belong to $S$, including 1. Uniformly over $|S|\le L$,
$$
\#\{k\in\mathcal K:k\le N\}=N^{o(1)},\qquad
\sum_{k\in\mathcal K}\frac1k\ll H.
\tag{2}
$$
For the count, fix any $0<\sigma<1$ and bound it by $N^\sigma\prod_{q\in S}(1-q^{-\sigma})^{-1}$. The logarithm of the product is $O_\sigma(\sum_{j\le L}(j+1)^{-\sigma})=o_\sigma(L)$, since the $j$th smallest label is at least $j+1$. Taking $\sigma$ arbitrarily small gives the uniform bound. For the harmonic sum, Mertens' product bound on primes $q\le L^2$ gives $O(H)$, and the product over the at most $L$ labels above $L^2$ is bounded.

Taking $\delta=1/H$ gives a tail bound as well:
$$
\sum_{k\in\mathcal K,\ k>K}\frac1k
\le K^{-\delta}\prod_{q\in S}(1-q^{-1+\delta})^{-1}
\ll K^{-1/H} H^{C}
\tag{3}
$$
for an absolute constant $C$. Indeed $q^\delta\le e^2$ for $q\le L^2$, so the logarithm of the product over such primes is $O(1+\log H)$. The contribution from the at most $L$ larger labels is $O(1/L)$.

### Short feeders, repeated prime factors, and short cycles

So long as a tested vertex $v$ has exactly one outside child $q$, with multiplicity one in $N-v$, the step is
$$
v=N-kq,\qquad k\in\mathcal K,\quad 3\le k<N.
$$
The odd cofactor is at least 3 because the partner is composite. A list of $j$ such cofactors will be called a word of length $j$. By (2) there are $N^{o(1)}$ words of bounded length. For any one word, the starting prime is an affine function of the end vertex with slope of absolute value $P=\prod k_i$. Requiring the start to lie in $[X,2X]$ restricts the end vertex to an interval of length $X/P$.

If the walk is absorbed after fewer than $d$ steps, its last partner belongs to $\mathcal K$. The word and that partner determine the start, giving $N^{o(1)}$ possibilities.

If the sole outside child first occurs with multiplicity $e\ge2$ before step $d$, stop the count at that vertex and write its partner as $m q^e$ with $m\in\mathcal K$ and $e\le L/\log 2$. The last vertex is at most $N/2$: this holds for the start and every subsequent child is at most $(N-3)/3$. Hence $m q^e\ge N/2$. For fixed $m,e$ any two consecutive candidate powers in this range differ by at least a constant times $\sqrt N$, since $m q^{e-1}\ge\sqrt{m q^e}$. The interval restriction for the last vertex now gives at most $O(1+X/\sqrt N)$ possibilities per word, $m$ and $e$. The total $N^{o(1)}(1+X/\sqrt N)$ is negligible in (1).

If a vertex repeats within the first $d$ steps, the cycle word determines the repeated vertex at fixed $N$. The inverse recurrence around a cycle has slope $(-1)^j P$, which is different from 1, so it has at most one fixed point. The preceding word then determines the start. Including all choices of repetition positions still costs only $N^{o(1)}$. In fact a specified cycle word determines at most one possible *target* across all arches: the fixed-point equation determines the fraction $p/N$, and eligibility means that its denominator in lowest terms is $N$. Multiplying the edge congruences gives the additional check $P\equiv(-1)^j\pmod N$.

### Long feeders

The remaining walks have a word of length $d$ with all $d+1$ vertices prime. A word allows at most $X/P+1$ integer starts because its end vertex lies in the interval above. Put $K=\exp(BH^2)$ with $B$ a sufficiently large constant depending on $d$. For the words with a cofactor above $K$, sum the $X/P$ terms using (2)–(3). They contribute at most
$$
 Xd\left(\sum_{k\in\mathcal K}\frac1k\right)^{d-1}
 \sum_{k\in\mathcal K,\ k>K}\frac1k
 \ll_d X/L^{d+2}.
$$
The sum of the $+1$ terms is $N^{o(1)}$ by (2).

In a word with all cofactors at most $K$, express the $d+1$ vertices as affine forms in the last prime $t$. Any two have different rational zeros. In fact for $i<j$, expressing $p_i$ in terms of $p_j$ gives a constant term divided by $N$ that is $1\pmod{k_i}$, hence is nonzero. The forms are nonconstant and their slopes and pairwise determinants have product $\Delta\le N^{O_d(1)}$. Also $\log(X/P)\asymp_\alpha L$ since $P\le\exp(O_d(H^2))$. The upper-bound sieve for these forms gives
$$
 \ll_{\alpha,d} \frac{X H^d}{P L^{d+1}}
$$
prime paths for this word. To see the correction factor, outside the divisors of $\Delta$ all the roots are distinct modulo the prime. At a divisor of $\Delta$ there is at least one root from the form $t$. Thus the correction is bounded by $(\Delta/\varphi(\Delta))^d\ll_d H^d$. A nonprimitive form takes a prime value at at most one parameter. For primitive but inadmissible forms some prime divides the product for every parameter, so at most $d+1$ parameters can work. These cases together cost $N^{o(1)}$. [Ford, *Sieve Methods Lecture Notes*, Theorem 2.5](https://ford126.web.illinois.edu/sieve2023.pdf)

Finally sum $1/P$ over the words using (2). This gives the second factor $O_d(H^d)$ and proves (1).

## Forcing a second split from the grid's new factors

In [the grid theorem with distinct children](grid_fresh_factors.md), take $s$ rows, $r$ designated factors per endpoint and its fixed exponent $\eta>0$. For each $d$, the theorem can now require that **every designated factor either reaches a prime pair or reaches two distinct outside choices in at most $d-1$ moves outside $S$**, provided $|S|\le\log N$. On a hypothetical Goldbach counterexample the second outcome is compulsory.

Indeed the designated factors are in $(N^\eta,N^{1/1000}]$. On dyadic intervals covering this range, (1) shows that the total reciprocal mass of the bad factors is
$$
 O_{\eta,d}(H^{2d}/L^d)=o(1).
$$
In the proof of the grid theorem, remove these factors from the sets of available trial primes $Q_u$ before taking random subsets. This reduces their harmonic masses by only $o(1)$, so the same edge deletion and greedy choice of distinct factors work. In particular, a hypothetical counterexample cannot send all of the grid's fresh factors into a small old trap through branches with at most one continuing choice. This conclusion concerns separate paths from the designated factors. Those paths and their new children can still meet.

## The two controls

At $N=6142$ take the ten-prime closure of 3 as $S$. The vertex 67 is absorbed immediately. The branch from 1693 follows a six-cycle outside $S$, each of whose vertices has exactly one outside child. In that order the cofactors are $3,3,13,7,5,3$, with product $12285=2N+1$. The six-cycle and the absorption are both genuinely dead. These are small instances of the walks counted in (1).

At $N=9{,}058{,}478$ use the five-label set that traps the first two factor choices. The column 863 has partner $3\cdot5\cdot7\cdot86263$, so it immediately has two outside children, including 7 with a prime partner. The checks test the full list in both controls. [Exact integer checks](trapped_grid_cycles.py)

The count eliminates the single-choice model for most starts at positive power scales. It permits fully trapped regions with branching outside $S$, and mergers between branches are still possible. An upper bound for how many grid branches such a region can support would address the remaining gap.
