# What a return to a large prime must reveal

Let $N$ be even. At an eligible prime $p$ (odd, coprime to $N$, and below $N-1$), a prime partner $N-p$ is a successful stop. If the partner is composite, every prime factor is a legal next vertex. A closed set of failures contains all the children of each of its vertices and contains no successful stop. Put $L=\log N$, $H=\log\log N$. All logarithms are natural.

**Main conclusion.** Fix $0<\epsilon<3$ and put $Y=L^{3-\epsilon}$. From every eligible prime $p\le Y$ on every sufficiently large even arch, either a prime pair is reachable or **two different primes greater than $Y$** are reachable. The successful path, or both paths to the large primes, can be chosen to have length $O_\epsilon(H/\log H)$. The two paths may share vertices. This is an existence bound on path length. Its threshold is asymptotic.

The earlier [one-prime escape argument](small_label_escape.md) rules out remaining entirely below $Y$. Its growth bound alone does not rule out a search jumping to one large prime and sending every subsequent branch back to the same small set. The comparison below addresses that possibility.

## Which part of a factorization can repeat?

For a set $T$ of primes write $R_T(n)$ for the product of the prime powers in $n$ whose bases are outside $T$, with their full multiplicities. Thus $R_T(U)=R_T(V)$ exactly when all the primes remaining in the ratio $V/U$ after cancellation belong to $T$. The individually cancelled primes can be arbitrarily large.

**Return lemma.** There is an absolute constant $C$ for which the following holds. Let $a,p\le\sqrt N$ be eligible primes, possibly equal. Let a path of $d\ge0$ proper factor moves go from $p$ to a vertex $v\ne a$. Set
$$
 F=C^{|T|+1}(2+H)\prod_{\ell\in T}\max(1,\log\ell).
$$
If $F^{d+1}\le L/16$ and $N$ is sufficiently large, then
$$
 R_T(N-v)\ne R_T(N-a).
$$
For each fixed finite $T$ and $\eta>0$ this applies through depth $(1-\eta)H/\log H$ for sufficiently large $N$. For bounded depth it also works with a bounded number of primes in $T$ as large as any fixed power of $\log N$.

One application concerns a large factor $q>\sqrt N$. Suppose a small prime $a$ first exposes $q$ and every other prime factor of $N-a$ belongs to $T$, where $q\notin T$. If a short route from a small start reaches a different vertex $v$ that exposes $q$ again, $N-v$ must have a factor outside $T\cup\{q\}$ under the lemma's bound. Indeed $q$ occurs exactly once in every partner it divides. The additional factor is new relative to that specified list. Along a previous branch the search might already have seen it. If the returning vertex is $a$ itself, the two factorizations coincide and the lemma makes no assertion.

**Proof.** Suppose instead $R_T(N-v)=R_T(N-a)$. Put $U=N-a$, $V=N-v$. Read the path backwards, starting at $x_0=v$ and ending at $x_d=p$. For each reversed step
$$
 x_j=N-k_jx_{j-1},\qquad k_j\ge3 .
$$
Here $k_j$ is the odd cofactor on an actual nonterminal edge. Write $x_j=A_jN+B_jV$, starting with $(A_0,B_0)=(1,-1)$ and iterating $(A_j,B_j)=(1-k_jA_{j-1},-k_jB_{j-1})$. Put $K_j=|B_j|=k_1\cdots k_j$, including $K_0=1$. The two coefficients have opposite signs and $2K_j/3\le |A_j|\le K_j$: the ratio $|A_j|/K_j$ is the alternating sum $1-1/k_1+1/(k_1k_2)-\cdots+(-1)^j/K_j$. For $j\ge1$ we also have $|A_j|\ge2$.

At every stage $W_j=A_jU+B_jV=x_j-A_ja$ is nonzero. For $j=0$ this uses $v\ne a$. For $j\ge1$, equality would make the positive prime $x_j$ equal to a signed multiple of the prime $a$ with multiplier of magnitude at least two. This is where primality of the path vertices enters.

Apply Matveev's lower bound to the positive rational $|B_j|V/(|A_j|U)$ minus 1. The ratio $V/U$ has only bases in $T$, with signed exponents of magnitude at most $2L$. The one additional rational base $|B_j|/|A_j|$ has logarithmic height at most $\log K_j$. Omitting any bases equal to 1, the degree-one version of the bound gives, after taking $C$ large enough,
$$
 |W_j|\ \ge\ \tfrac12 N|A_j|\exp\!\left(-\tfrac14 F(1+\log K_j)\right).
$$
Here $U\ge N/2$. The standard constant $1.4\,30^{s+3}s^{4.5}$ for $s$ bases is absorbed into $C^{|T|+1}$. [Matveev bound and rational heights, Theorem 2.1](https://doi.org/10.1016/j.jnt.2020.05.005).

We claim $1+\log K_j\le F^j$ and $x_j>\sqrt N$ at each stage. At $j=0$ the multiplier bound is immediate. Given that bound at $j$, the displayed exponential loss is at most $F^{j+1}/4\le L/64$ in its logarithm. As $a\le\sqrt N$, subtracting $|A_j|a$ still gives
$$
 x_j\ge\tfrac14 N |A_j|\exp\!\left(-F^{j+1}/4\right)>\sqrt N .
$$
For $j<d$, $k_{j+1}<N/x_j$ then yields $K_{j+1}\le6\exp(F^{j+1}/4)$ and hence $1+\log K_{j+1}\le F^{j+1}$. This completes the induction and contradicts $x_d=p\le\sqrt N$.

## Why one large prime cannot account for every branch

For sufficiently large $N$ there is no closed set with at most two primes at most $Y$ and at most one prime greater than $Y$. A singleton cannot be closed since $p\mid N-p$ would force $p\mid N$. A two-prime closed set would be a forced two-cycle. Bożek proved its unique non-Goldbach instance is at $N=2200$. [Bożek, *Exceptional autonomous components of Goldbach factorization graphs*](https://arxiv.org/abs/1909.09900).

For the remaining case write the small primes as $a,b$ and the large prime as $q$. At most one of $a,b$ can expose $q$, since $q$ cannot divide their nonzero difference. If neither does, the two small primes are already closed. Otherwise name them so that $b$ exposes $q$. Then $N-a$ has only factors in $T=\{a,b\}$. The same holds for $N-q$, since $q\nmid N$ and the set is closed. But the return lemma applied to the single move $b\to q$, with reference $a$, forbids it. Indeed $F=O_\epsilon((1+H)^3)$ and $F^2=o(L)$.

There is a size consequence even without choosing $Y$. If a sufficiently large arch has a three-prime closed set $r<s<q$, then
$$
 (\log r)(\log s)\gg\frac{\sqrt{\log N}}{1+\log\log N}.
$$
If $s>\sqrt N$ this already holds. Otherwise at most one of the two smaller primes can expose $q$, and at least one must do so by the two-cycle result. Take $T=\{r,s\}$ in the preceding argument. Equality of the two rough parts forces $F^2>L/16$. In particular a three-prime trap with one fixed small label would require **both** other labels to exceed $\exp(c_r\sqrt{\log N}/(1+\log\log N))$.

**Proof of the main conclusion.** Grow the set reachable in at most $j$ moves from the prescribed small seed. Stop counting when a terminal or two different large primes have appeared. If the count has not stopped, there can be only one large prime. Among any $m$ reached small primes at most one can have that large prime as a child. Before examining the next level, a newly exposed second large prime or a terminal also settles the assertion.

We first obtain three small primes in at most four moves, unless the stopping condition has already occurred. Otherwise the discovered set has at most three vertices in total. Every additional breadth-first level adds a vertex until the set is closed. Closure with those counts was just excluded.

Now suppose $m\ge3$ small vertices have been reached. If the next level still has no terminal or second large prime, discard the at most one small parent of the large prime. The remaining at least $m-1$ small rows have entirely small children. Equation (3) of the [small-label expansion proof](small_label_escape.md) gives more than $K(m-1)$ distinct children from those rows, where $K=\lfloor\epsilon H/(200\log H)\rfloor$. The cumulative small count thus grows by a factor at least $2K/3$. It cannot exceed $Y$. Within $O_\epsilon(H/\log H)$ further levels the stop condition must occur.

More generally, in a closed set with $m$ small vertices, let $b$ be the number of those vertices whose children are all small. If $b\ge2$, the same expansion gives $Kb<m$, since all their children are among the $m$ small vertices. At least $m-\max(1,m/K)$ of the small vertices therefore expose a large prime directly. Their sets of large children are pairwise disjoint.

## Assigning a different larger prime to each small start

There is a stronger simultaneous conclusion at a smaller cutoff. Put
$$
 B=\frac{H\log H}{4\log\log H}.
$$
On every sufficiently large even arch, consider all eligible primes $p\le B$ from which no prime pair is reachable in zero, one or two moves. **Each can be assigned a different prime greater than $B$ reachable from that very start in at most two moves.** This is a matching of distinct end vertices. Paths from different starts are allowed to intersect.

Take $T$ to consist of all primes through $B$. The return lemma applies through depth one since
$$
 \log F\le O(\log H)+\pi(B)\big(\log C+\log\log B\big)
          \le (1/4+o(1))H
$$
by the prime number theorem. Thus $F^2\le L/16$ for large $N$. We use the elementary observation that **a prime $q$ has at most one parent strictly below $q$**: all parents are congruent to $N\bmod q$.

For Hall's marriage theorem, take any nonempty subset $E$ of the starts in question, of size $m$. At most one start $a\in E$ has a partner supported entirely on $T$. Otherwise the return lemma at depth zero applied to two such starts would compare two rough parts equal to 1. Every other start exposes a prime above $B$ directly, and the lists it exposes are disjoint by the unique smaller parent observation.

If there are already at least $m$ distinct large children, there is nothing further to prove for this subset. For $m\ge2$ the only other possibility is one exceptional $a$ and exactly $m-1$ distinct large children. Call the smallest of these $q$. Its partner cannot have all factors in $T$, by the return lemma for the single move from its small parent to $q$, using $a$ as reference. It has a proper large prime child, since a successful stop within one move was excluded. That child cannot be $q$, and cannot be any of the larger recorded children because each of those already has a different, smaller parent. It supplies the missing large vertex within two moves. For $m=1$ and an all-small partner, choose any of its small children $b\ne a$. At depth zero the return lemma rules out $N-b$ being supported entirely on $T$ as well. A large child of $b$ supplies the second move. Thus the union of the possible large destinations has size at least $|E|$ for every subset $E$, which proves the matching claim. If the cutoff contains no eligible primes, the claim is vacuous.

For example, at $1862$ the small starts $3,5,11,13$ have only three distinct direct children greater than 13: $43,617,619$. Allowing a second move gives four distinct assignments, namely $3\to11\to617$, $5\to619$, $11\to617\to83$, and $13\to43$. All four starts are in a closed set of failures. Distinct destinations alone do not certify a prime pair.

**Escaping the entire first list.** Suppose there is a small eligible $a\le B$ whose partner is composite with all factors at most $B$, and the depth-one return bound holds for $T$ the primes through $B$. Let $D$ be the union of *all* primes greater than $B$ exposed in one legal move from *any* eligible prime at most $B$. If a small start already succeeds, that gives a pair. Otherwise $D$ is nonempty: a small child $b\ne a$ of $a$ cannot also have an all-small partner. From each $q\in D$ a prime pair or a prime greater than $B$ **outside the entire list $D$** is reachable without first passing through a small prime. Indeed, the return lemma at depth one guarantees an outside-$T$ factor whenever a vertex of $D$ is nonterminal. If such a factor is still in $D$, it must be strictly smaller than the current vertex, since every member of $D$ already has a smaller parent outside $D$. The finite strict descent must end. From the smallest member of $D$, one further move suffices.

In particular on $N=3^j+5$, $j\equiv1\bmod4$, $j\ge5$, take $B=5$ and anchor 5. For all sufficiently large such $j$, the smallest factor $q>5$ of $3^j+2$ either has a prime partner or exposes a further prime $w>5$ that does not divide $3^j+2$. The first list can already include several primes. At $N=19688$ it is $\{31,127\}$, from $19688-3=5\cdot31\cdot127$. From 31 the next partner is $11\cdot1787$, giving two new options. The relative comparison used here involves only the complete factorizations over $T$ and does not assume that this family satisfies Goldbach.

**Widely separated labels in a bounded trap.** Fix an integer $M\ge2$ and $0<\gamma<1/(2M)$. Every closed set of failures $S$ of size at most $M$ on every sufficiently large arch has at least $\lceil |S|/2\rceil$ primes greater than
$$
 B_*=\exp\big((\log N)^\gamma\big).
$$
In the same matching argument take $T=S\cap[1,B_*]$. All small children of any vertex in this closed set belong to $T$ automatically. We have $B_*<\sqrt N$ and $F\ll_M(2+H)L^{\gamma M}$, so $F^2=o(L)$. Consequently the small members of $S$ can be matched into different larger members of $S$. This excludes, for example, a bounded trap with most of its vertices small and only one or two distant primes accounting for their returns. It allows a trap having enough widely separated large vertices.

## Two large branches returning to the same pool

There is a restriction even when no small reference partner is known to be supported on $T$. Let $p_1,p_2\le\sqrt N$ be eligible starts, and $p_i\to q_i$ legal moves to **distinct** primes. Put $k_i=(N-p_i)/q_i$. With $F$ as in the return lemma, assume $F^3=o(L)$ along the targets under consideration. For all sufficiently large such targets, equality of the rough parts $R_T(N-q_1)=R_T(N-q_2)$ forces
$$
 \frac{p_1}{k_1-1}=\frac{p_2}{k_2-1}.
$$
In particular two different children of the *same* small start cannot both have partners supported entirely on $T$. For two different starts there is a positive even integer $c$ such that $k_i=1+cp_i$, and consequently
$$
 1+cN=(1+cp_i)(1+cq_i)\quad(i=1,2).
$$

**Proof.** The proof of the return lemma permitted a reference $a$ up to $\sqrt N$. The same proof works for $a\le N\exp(-F^{d+1})/8$: we still have $U\ge N/2$, the loss in the lower bound for $|W_j|$ is at most $F^{d+1}/4$ in the exponent, and subtraction of $|A_j|a$ still leaves the displayed bound for $x_j$. The starting prime $p$ is kept at most $\sqrt N$. Thus if the two rough parts coincide, applying this observation at depth one with $a=q_1$, $p=p_2$, $v=q_2$, and then exchanging the indices, shows both $q_i>N\exp(-F^2)/8$. In particular $k_i<8\exp(F^2)$.

Set $V_i=N-q_i$. The rational number
$$
 Z=\frac{k_1(k_2-1)}{(k_1-1)k_2}\,\frac{V_1}{V_2}
   =\frac{N+p_1/(k_1-1)}{N+p_2/(k_2-1)}
$$
satisfies $|Z-1|\le2/\sqrt N$. The ratio $V_1/V_2$ is supported on $T$; the additional rational factor has logarithmic height $O(F^2)$. Applying Matveev once again gives $|Z-1|\ge\exp(-O(F^3))$ if it is nonzero. This contradicts the upper bound. Thus $Z=1$. If $p_1=p_2$ equality gives $k_1=k_2$ and hence $q_1=q_2$, excluded. Otherwise $(k_1-1)/p_1=(k_2-1)/p_2$ is an integer since the primes $p_1,p_2$ are distinct. It is positive and even. Substitution gives the factorization of $1+cN$.

When $T$ contains every prime through a cutoff $B\ge\max(p_1,p_2)$ and both $V_i$ are supported on $T$, the integer $1+cN$ is supported there too. In fact $p_i(1+cN)=(1+cp_i)V_i$. Any prime outside $T$ dividing $1+cN$ would divide both $1+cp_1$ and $1+cp_2$, and hence $p_1-p_2$, impossible by size. Each $1+cp_i$ divides $1+cN$ and is supported on $T$ as well.

The alignment actually occurs. At $N=4042$, $3$ exposes $577$ and $5$ exposes $367$, with respective cofactors $7,11$. Both subsequent partners, $3465=3^2\cdot5\cdot7\cdot11$ and $3675=3\cdot5^2\cdot7^2$, factor entirely over the primes through 11. Here $c=2$ and $1+2N=8085=7(1+2\cdot577)=11(1+2\cdot367)$.

**An exclusion for the original small primes.** For all sufficiently large even $N$ coprime to 15, among the distinct primes reached directly from 3 or 5, at most one has a partner supported entirely on $\{3,5\}$. Indeed two distinct children from the same start were just excluded. For children from different starts take $B=5$ (2 is immaterial since all partners and $1+cN$ are odd). The preceding result would give $1+3c=5^u$ and $1+5c=3^v$ with $u,v\ge1$. Eliminating $c$ gives $5^{u+1}-3^{v+1}=2$. Modulo 9 we obtain $u+1\equiv5\bmod6$. Then modulo 7 the left power of 5 is 3, so $3^{v+1}\equiv1\bmod7$, forcing $6\mid v+1$. But modulo 4 the same equation forces $v+1$ odd. This rules out the alignment, without a Goldbach hypothesis.

## An exact restriction on three-prime traps

For **every** even $N$, a closed set of three eligible primes cannot have the same number $d\ge2$ of prime factors, counted with multiplicity, in each partner. This includes the case where every partner is a semiprime. The proof is elementary.

First, a closed pair with both partners of degree $d$ would give $N=a+b^d=b+a^d$, impossible for distinct primes since $x^d-x$ is strictly increasing for $x\ge2$. In a closed triple let $r$ be the largest prime. It can divide the partner of at most one of the other two primes, and must occur in one of them or the two smaller primes form the excluded closed pair. Name the smaller labels $a,b$ so that $N=a+b^d$ and $N-b$ is divisible by $r$. Since $r\nmid N$, write $N-r=a^i b^{d-i}$. The inequality $N-r<N-a=b^d$ forces $i\ge1$ and $a<b$. Hence
$$
 r-a=b^{d-i}(b^i-a^i)\ge (b-a)b^{d-1}.
$$
This implies $r^2>b^d>N-b$. Thus $r$ occurs exactly once in $N-b$, and all $d-1$ other factors are $a$, since $b\nmid N$. Now $a^{d-1}r=N-b<b^d$ gives $(b-a)a^{d-1}<b$. But the odd primes satisfy $b-a\ge2$ and $a\ge3$, so $a(b-a)\ge b$. This contradiction proves the assertion.

## A return that still fails

At $N=1718$ there is a path
$$
 41\longrightarrow43\longrightarrow67\longrightarrow127\longrightarrow43 .
$$
The first partner is $1677=3\cdot13\cdot43$. The next two are $1675=5^2\cdot67$ and $1651=13\cdot127$. The last partner is $1591=37\cdot43$. Thus the return to the prime $43>\sqrt{1718}$ offers the alternative $37$, which had not occurred on this path. Even that alternative stays trapped: exhaustive searches from 41 and 37 both fail, although $19+1699=1718$. In the opposite direction, at $N=2200$ the exact cycle $3\to13\to3$ has both partners supported on $\{3,13\}$. The asymptotic estimates make no small-target claim.

The [verification script](large_prime_returns.py) checks both examples, the small-to-large counts on the six known exceptional-component targets at an illustrative cutoff, and the affine recurrence used in the proof on actual factor paths.

## Remaining obstruction

Two reachable large primes can lie on different branches or in the same closed set. If three or more large primes have already appeared, the factor that distinguishes two partner factorizations may itself be another recorded prime. Also a change of multiplicity alone can distinguish the factorizations when the shared prime is at most $\sqrt N$. A proof of Goldbach by perpetual discovery would need to exclude recycling in those cases on the specified arch.

