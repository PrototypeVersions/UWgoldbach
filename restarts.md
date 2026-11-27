# Restarting on the other side of a Goldbach arch

After the smallest-factor-first search exhausts its branches, retain the set $S$ of visited primes. An unsuccessful unrestricted search certifies that for every $p\in S$, its partner $N-p$ is composite and all its prime factors belong to $S$. New searches can share this visited set. Below $N$ is even. The targets 4 and 6 have their immediate diagonal representations.

## What restarting guarantees

A restart at an unvisited prime $q$ tests $N-q$ and follows its prime factors, just as at the original seed. One complete order is to try the primes strictly above $N/2$ in increasing order, restricting to $q<N-1$, and to check $N/2$ once as a separate diagonal. An alternative is to take unvisited primes on both sides in order of distance from $N/2$. [Implementation and comparison of orders](restarts.py)

**Completeness.** If $N=p+q$ with distinct primes $p<q$, then $q>N/2$ and neither endpoint can belong to a set of certified failures. Restarting at $q$ succeeds at once. Thus the right side alone, plus the diagonal, finds a pair whenever a pair exists. Conversely every reported pair is checked directly. A prime divisor of $N$ could only participate in a prime pair on the diagonal, so it can be skipped as a restart. Finite termination follows because the visited set grows with every restart. Hence this is an exact decision procedure for one arch.

There is a structural reason to use the right side. Every proper prime factor of an odd composite below $N$ is smaller than $N/3$. Starting from the original small seed, no ordinary factor step can put a prime above $N/2$ on the stack. A pair with both endpoints above $N/3$ is inaccessible by proper factor steps from any other prime. An explicit restart can find it. For example the closed set at $128$ misses $61+67$, and 67 is the first prime above the midpoint.

**A choice that guarantees fresh factors.** At a failed set $S$, consider only right primes $q$ for which no member of $S$ divides $N-q$. A genuine off-diagonal pair always passes this test, because its partner is a prime outside $S$. Skipping the other candidates therefore preserves the decision procedure. A skipped partner can have both an old and a new factor. That skipped branch could still have led to an earlier success.

Every failed restart passing this test adds a *new* least prime factor of $N-q$, bounded by $\sqrt{(N-1)/2}$. Thus, from any failed set $S_0$, the total number of further **failed** right restarts passing this test is at most
$$
B=\#\{\ell\text{ odd prime}:\ \ell\nmid N,\ \ell\notin S_0,\ 2\ell^2<N\}.
$$
Assign each failure to its new least factor. Later restarts cannot be charged to it a second time because their partners avoid the enlarged visited set. A successful restart may follow the $B$ failures. The bound counts actual searches; the number of right primes screened to choose those searches may be much larger. A hypothetical counterexample can run out of eligible restarts before the bound is reached.

For example, after ordinary exhaustion at $N=1862$ the unvisited right prime 1021 has partner $841=29^2$. Even though 29 is genuinely new, $1862-29=1833=3\cdot13\cdot47$ returns entirely to the old set. This distinguishes reaching an unvisited prime from reaching an unexplored route to a prime pair.

## An exhaustive test through 240 million

For every even $8\le N\le240{,}000{,}000$, first start from the least odd prime coprime to $N$. Of 119,999,997 targets, 43,486,954 succeeded on the initial least-factor walk and 76,513,037 succeeded by trying other ordinary factors. Six exhausted every branch. For each of those six, **a single restart at the first prime strictly above $N/2$** found a pair. These comparisons defer the diagonal check so the restart itself is tested. The algorithm uses ordinary factoring throughout, including after the restart. To reproduce the count, compile the linked C++ program and pass 240000000 as its limit, then run the Python script with its audit option. [Exhaustive first-seed scan](backtracking_scan.cpp) · [Restart audit](restarts.py)

| $N$ | First right prime | Its partner | First pair returned by backtracking | Successful right seeds out of all eligible right seeds |
|---:|---:|---:|---:|---:|
| 128 | 67 | 61 | $67+61$ | 4/12 |
| 1,718 | 863 | 855 | $19+1,699$ | 50/118 |
| 1,862 | 937 | 925 | $73+1,789$ | 62/125 |
| 1,928 | 967 | 961 | $271+1,657$ | 74/131 |
| 2,200 | 1,103 | 1,097 | $1,103+1,097$ | 139/143 |
| 6,142 | 3,079 | 3,063 | $569+5,573$ | 260/361 |

At 1,718 the original search had visited 3 and 5. The restart at 863 gives $855=3^2\cdot5\cdot19$. The new branch is 19 and its partner is 1,699. If the screen requiring every partner factor to be fresh is used instead, the first accepted right prime is 907 and $907+811=1718$. The screen sometimes adds work. At 6,142 it tries 3,089 unsuccessfully before finding $3119+3023$. Among the other five targets its first accepted right prime succeeds.

Andrzej Bożek previously computed exceptional components anywhere in the factorization graph through $10^8$. The larger scan here tests paths from the prescribed seed at each target and the stated restart on its failures. [Bożek, *Exceptional autonomous components of Goldbach factorization graphs*](https://arxiv.org/abs/1909.09900)

## When a fresh right restart is forced on an individual arch

A bound on the product of all old primes is unnecessary for the following result. Fix $0<\alpha<1/4$, put $z=N^\alpha$, and let $S$ be any closed set of certified failures. There is a constant $c_\alpha>0$ such that on every sufficiently large even target, if
$$
 \sum_{\substack{r\in S\\z\le r\le N/(2z)}}\frac1r<c_\alpha,
$$
then some prime $N/2<q<2N/3$ is unvisited and its partner avoids every member of $S$. This is an existence theorem for a fresh restart on the specified arch. The next row may still be composite.

**Proof.** Write $G=N/\varphi(N)$. The number of primes $q$ in this interval such that $m=N-q$ has no prime factor below $z$ is
$$
 \gg_\alpha G N/(\log N)^2 .
$$
To see this, apply the dimension-one lower linear sieve to the sequence of these shifted primes. For squarefree $d$ coprime to $N$, the local density for $d\mid m$ is $1/\varphi(d)$. Bombieri–Vinogradov at both endpoints gives level $D=\sqrt N/(\log N)^C$ with total error $O_A(N/(\log N)^A)$ for arbitrarily large fixed $A$ on choosing $C$ accordingly. Primes dividing $N$ do not divide any $m$, since $q>N/2$ is prime. The local product over odd $\ell<z$, $\ell\nmid N$, is comparable to $G/\log z$. Indeed the full product of $1-1/(\ell-1)$ is comparable to $1/\log z$, and removing the primes dividing $N$ gives factors comparable in product to $\prod_{\ell\mid N}(1-1/\ell)^{-1}$. The ratio at each odd prime is $1+O(\ell^{-2})$, and there are at most $1/\alpha$ prime divisors of $N$ above $z$. The upper dimension-one product hypothesis holds uniformly after omitting primes. The lower sieve function is positive since $\log D/\log z\to1/(2\alpha)>2$. [Linear sieve](https://terrytao.wordpress.com/2015/01/29/254a-supplement-5-the-linear-sieve-and-chens-theorem-optional/) · [Bombieri–Vinogradov, Koukoulopoulos, Theorem 18.9](https://dms.umontreal.ca/~koukoulo/documents/publications/primes.pdf)

A surviving prime partner $m$ already suffices, since a prime pair is disjoint from $S$. A surviving composite partner blocked by an old prime has some $r\in S$ in $[z,N/(2z)]$, because $m/r\ge z$. For fixed $r$ in this range put $m=rh$, so $q=N-rh$ and $h\le H=N/r$. For a surviving row, $h$ has no prime factor below $z$. Sieve $h$ and $N-rh$ at primes $5\le\ell\le H^{\alpha/10}$, which are below $z$; $q$ itself exceeds the cutoff. Away from divisors of $rN$ the two forbidden classes $0,N/r\bmod\ell$ are distinct. At the exceptional primes retain the root zero. The correction to the generic product is $(1-1/\ell)/(1-2/\ell)$, whose ratio to $(1-1/\ell)^{-1}$ is $1+O(\ell^{-2})$. Multiplying the corrections costs $O(G)$, since the extra prime $r$ contributes at most an absolute factor. The root-count discrepancy at squarefree $d$ is at most $2^{\omega(d)}$ by the Chinese remainder theorem. Applying the upper sieve at level $\sqrt H$ makes their total $O(\sqrt H(1+\log H))$. Since $H\ge2z$, the upper bound per $r$ is
$$
 \ll_\alpha G H/(\log H)^2\ll_\alpha G N/(r(\log N)^2).
$$
This also counts repeated factors $r^2$. Summing over the indicated old primes shows that if their reciprocal sum is sufficiently small, they cannot block all surviving rows. A surviving row with partner disjoint from $S$ has $q\notin S$ by closure. This proves the result. [Fundamental lemma, Koukoulopoulos, Theorem 18.11(a)](https://dms.umontreal.ca/~koukoulo/documents/publications/primes.pdf)

The condition can fail. Collecting all primes in the displayed band gives a reciprocal sum approaching $\log((1-\alpha)/\alpha)$ before excluding divisors of $N$. The estimate supplies no contradiction once enough of these intermediate primes have accumulated.

## Why a fixed number of midpoint restarts cannot repair a fixed factor cap

The word *fixed* matters twice in this theorem. Fix integers $K,J\ge1$. On a set of even targets of positive lower density, all of the following hold together:

1. The search starting at 3 and trying at most the first $K$ distinct factors at each vertex exhausts every allowed branch.
2. Restarting it from each of the $J$ closest primes on **each** side of the midpoint also fails.
3. The target has a Goldbach representation elsewhere on the arch.

This concerns capped branching. It leaves open the universal behavior of unrestricted backtracking with one midpoint restart.

**Proof.** Use the finite set in the [factor-cap construction](backtracking.md). Its base $B$ consists of the first $K$ odd primes. The construction provides a fixed congruence $N\equiv A\bmod M$ of even targets with $N\equiv-1\bmod b$ for every $b\in B$ and a finite set containing $B$ closed under the first $K$ factor choices. These partners are composite for all sufficiently large members of the progression. Put $W=\prod_{b\in B} b$.

Maynard's theorem on consecutive primes in one residue class gives $\gg_{K,J} X/\log X$ strings of $2J$ consecutive primes starting at a prime at most $X$, all congruent to $-1\bmod W$, with span at most $\log X$. We may discard starts below $\sqrt X$. Each remaining string has a distinct middle gap between its $J$th and $(J+1)$st primes. [Maynard, *Dense clusters of primes in subsets*, Theorem 3.3](https://arxiv.org/pdf/1405.2593)

For completeness, only $O(\delta X/\log X)$ of these gaps can have length at most $\delta\log X$, with an absolute implied constant for fixed $0<\delta<1$. Count all prime pairs at even differences $0<h\le\delta\log X$ up to $2X$. The dimension-two upper sieve on the forms $t,t+h$ gives at most
$$
 \ll X(\log X)^{-2}\prod_{\ell\mid h,\ \ell\ge3,\ \ell\ {\rm prime}} (1+1/(\ell-2))
$$
per difference. Each odd prime has two forbidden roots except at divisors of $h$, where it has one. Sieve through $X^{1/100}$ at level $\sqrt X$ and restrict to primes above $\sqrt X$ as in the strings. The product has bounded mean in $h$, by expanding over squarefree divisors and using $\prod_{\ell\ge3}(1+1/[\ell(\ell-2)])<\infty$. Choose $\delta$ small enough in terms of the Maynard lower bound. This leaves $\gg_{K,J} X/\log X$ distinct gaps of length at least $\delta\log X$. [Upper sieve, Theorem 18.11(a)](https://dms.umontreal.ca/~koukoulo/documents/publications/primes.pdf)

Each such gap contains at least $\gg_{K,J}\log X$ values of $N/2$ from the target progression for sufficiently large $X$. Different gaps are disjoint. For all these targets the nearest $J$ primes on each side are members of the string. Every such prime $q$ has $N-q$ divisible by **all** primes of $B$. The partner is odd, large, and composite, so its first $K$ distinct divisors are precisely these base primes. All allowed continuations return to the closed set. The midpoint lies strictly in a prime gap and cannot itself be a diagonal solution.

We have found $\gg_{K,J}X$ even targets up to $2X+2\log X$ with the stated failed searches, uniformly for all large $X$. The almost-all binary Goldbach theorem lets us delete $o(X)$ targets and retain a positive lower density of targets that actually have a pair. [Almost-all Goldbach and its exceptional set](https://arxiv.org/abs/1909.09900)

At $N=518$ the midpoint is 259. The nearest two primes on each side are $251,257,263,269$. Each one's partner is divisible by 3. The least-factor search returns to $3\to5\to3$ from all four starts. Yet $518=19+499$.

## What changing the multiplier buys

If arbitrary positive odd multipliers are allowed at an old prime $p$, there is a simple guarantee independent of the earlier list's product. Let $r\ne p$ be a specified odd prime coprime to $N$, with $N\ge(2p+1)r$. Choose the unique positive odd $k<2r$ congruent to $Np^{-1}\bmod r$ (among the two representatives in $[1,2r]$, one is odd). Then $N-kp$ is odd, divisible by $r$, and strictly larger than $r$, so backtracking through its factors can select $r$. This variant tests proper factors of composite $N-kp$ and only requires the selected prime $r$ to be coprime to $N$.

For anchor 3 and $3\nmid N$ the exact one-step list has a particularly simple description. A prime $r>3$ coprime to $N$ can be exposed if and only if $5r\le N-3$ when $r\equiv-N\bmod3$, or $7r\le N-3$ when $r\equiv N\bmod3$. Indeed write $N-3k=rh$. The smallest odd $h>1$ in the required class is respectively 5 or 7; conversely that $h$ gives a legal odd $k$. Allowing many multipliers can thus force named new primes, but all such proper factors still lie below $N/3$. The restart at an unvisited prime on the other side removes that restriction. The earlier $N-3p$ move remains useful without proving a uniform escape by itself. The missing step for a reductio is to show that an individual hypothetical pair-free arch cannot exhaust its fresh restarts.
