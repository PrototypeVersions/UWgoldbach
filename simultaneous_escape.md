# Restarting with two fresh branches at once

Let $N$ be even and $S$ the set of primes already visited. An ordinary move at a prime $p$ tests $N-p$. If this is composite, the algorithm may take any of its prime factors as its next vertex. A return through a member of $S$ blocks that choice, while full backtracking can still try every other factor.

**Proposition.** For every sufficiently large even $N$, uniformly over all lists $|S|\le N^{2/9}$, a positive proportion of the primes in $(N/2,3N/4)$ give the following restart. The starting prime $p$ is outside $S$. Its composite partner has two different prime factors $b,c$ outside $S$. There are distinct primes $w_b\mid N-b$ and $w_c\mid N-c$, both outside $S$, both greater than $N^{2/9}$, and neither divides $N-p$. Thus a branch either finds a prime pair at its child or can take a second step to a genuinely fresh prime. Both designated branches have that guarantee. The conclusion permits other factors to be old. The constructed root is deliberately composite on its reflected side. In fact $bc\le N^{0.498}$ and $N-p>N/4$, so a further cofactor occurs there. A Goldbach pair can be found by following a branch. No Goldbach assumption is used.

One common smaller arch $N-h$ with even $2\le h\le\lceil N^{1/6}\rceil$ supplies $\gg N/(\log N)^2$ such restarts as oriented prime pairs $p+r=N-h$. Shifting $r$ by $h$ gives the composite $N-p$ at the root. Constants and the threshold for $N$ are unspecified. These statements concern restarts selected on the arch, not every possible starting prime.

## 1. Counting the available children

Use the disjoint dyadic boxes $[B,2B)$ fully contained in $[N^{0.248},N^{0.249}]$, and put $L=\log N$. There are $\asymp L$ such boxes for large $N$. For each box take primes $b$ coprime to $N$. The prime number theorem gives
$$
 \sum_b\log(N-b)=(1+o(1))\,\frac{B}{\log B}\log N
 \ \ge (1/0.249-o(1))B.
$$
The $O(1)$ prime divisors of $N$ in a given box have negligible cost. The estimates below are uniform in the boxes and in the residue classes of $N$.

**Large-factor estimate.** At most $(1/2+2\log 5+o(1))B$ of this logarithmic sum comes from prime bases $q\le B^{0.9}$. To see it, expand $\log(N-b)$ as $\sum_{q^j\mid N-b}\log q$. Write $A_d$ for the number of the chosen primes $b$ with $b\equiv N\bmod d$. For $d=q^j$ with $q\mid N$, this count is zero.

- Take $D=B^{1/2}/(\log B)^J$ with $J$ sufficiently large. Bombieri–Vinogradov at the two interval endpoints, even after multiplication by the largest weight $\log B$, gives total error $o(B)$ in the upper estimate for moduli $q^j\le D$. For the upper estimate we can count all primes in the reduced progressions. The main term for $j=1$ is at most $(B/\log B)(1+o(1))(\log D+O(1))$, using $\sum_{q\le D}\log q/(q-1)=\log D+O(1)$. Higher powers add $O(B/\log B)$ since $\sum_{q\ {\rm prime}}\sum_{j\ge2}\log q/\varphi(q^j)$ converges. This gives $(1/2+o(1))B$.
- For $D<q\le B^{0.9}$ the interval Brun–Titchmarsh bound is $(2+o(1))B/((q-1)\log(B/q))$. Partial summation with the same prime-weight estimate gives at most $(2\int_{1/2}^{0.9}dt/(1-t)+o(1))B=(2\log 5+o(1))B$.
- For $D<q^j\le B$, $j\ge2$, count integers in the progression by $B/q^j+1$. There are $O(\sqrt T\log T)$ prime powers with exponent at least two through $T$. Dyadic summation bounds the total with the logarithmic weight by $O(B(\log B)^2/\sqrt D+\sqrt B(\log B)^2)=o(B)$. Finally, for each $q\le B^{0.9}$ all powers $q^j>B$ can meet at most one $b$ in the interval, since even the smallest such power exceeds its length. Their total contribution per base is at most $\log N$. Summing this over the bases costs $O(B^{0.9}\log N)=o(B)$.

These estimates use the classical log-weight method for large factors of shifted primes. The range $b\asymp B$ here is much smaller than the shifted integer $N-b$. The treatment of powers above $B$ accounts for that difference. [Goldfeld, shifted prime factors](https://www.math.columbia.edu/~goldfeld/PrimeShifts.pdf) · [Koukoulopoulos, Theorems 18.9 and 21.4](https://dms.umontreal.ca/~koukoulo/documents/publications/primes.pdf)

The two constants are respectively greater than 4.01 and less than 3.72. Thus prime factors above $B^{0.9}$ contribute $\gg B$. Since a single $N-b$ contributes at most $\log N$, at least $\gg B/L$ children have such a factor. An old prime $q>B^{0.9}$ can divide $N-b$ for at most $B/q+1$ integers in this box. Delete all these hits for $q\in S$, and delete all $b\in S$. This costs at most $|S|(B^{0.1}+2)=o(B/L)$ because $0.248\cdot0.9=0.2232>2/9$. Each retained $b$ has a prime factor $w_b>B^{0.9}$ of $N-b$ outside $S$. If $N-b$ is prime, take that prime itself as the terminal witness. Make one choice per $b$. The set $F$ of retained children satisfies
$$
 1\ll \sum_{b\in F}\frac1b\ll 1 .
$$
The lower bound sums $\gg 1/L$ across $\asymp L$ boxes. The upper bound follows from the prime-counting upper bound in each box.

## 2. Fitting two children to one prime restart

Among ordered pairs of children the reciprocal-weighted mass $\sum 1/(bc)$ is bounded below by a positive constant even after requiring $b,c,w_b,w_c$ to be four distinct primes. Here $w_b=b$ would force $b\mid N$, which we excluded. For fixed $b$, in a box $[C,2C)$ any $c$ with $w_c=w_b$ lies in a single class modulo $w_b$, with reciprocal weight $O(1/w_b+1/C)$. Summing over the boxes gives $o(1)$ uniformly in $b$. If $w_c=b$, use the same bound with modulus $b$. Deleting $c=b$ and $c=w_b$ costs at most $1/b+1/w_b$. Multiplication by $1/b$ and summation completes the estimate.

For each remaining unordered pair take primes $N/2<p<3N/4$ satisfying $p\equiv N\bmod bc$. The modulus $bc\le N^{0.498}$ is in the Bombieri–Vinogradov range for large $N$. Each modulus identifies its pair by unique factorization, so the progression errors sum to $O_A(N/L^A)$ for each fixed $A$. The main terms sum to $\gg N/L$ by the reciprocal mass bound and $\varphi(bc)\le bc$. Each $p$ is counted at most a constant number of times, since $N-p<N$ has at most four distinct prime divisors exceeding $N^{0.248}$.

We can also discard all occurrences where $w_b$ or $w_c$ divides $N-p$. For $w_b$, counting integers in the single class modulo $bcw_b$ costs at most $N/(bcw_b)+1$ per pair. Its sum is $O(N^{1-0.2232}+N^{0.498})=o(N/L)$. The same holds for $w_c$. Removing $p\in S$ has negligible cost too. The remaining roots prove the proposition. A witness cannot coincide with $p$ itself. If the partner $N-b$ is composite, its proper prime factors are below $N/2$. If $N-b=p$, then $N-p=b$, whereas $bc$ divides $N-p$. The same argument holds for $c$.

**Choosing a common shift.** For each of the $\gg N/L$ roots put $m=N-p\in(N/4,N/2)$ and $H=\lceil N^{1/6}\rceil$. Except for $O(N(\log L)^2/L^2)=o(N/L)$ integers $m$ in this interval, $[m-H,m)$ contains at least $H/(2L)$ primes. Indeed Zaccagnini's Selberg-integral estimate on $[N/4,N/2]$ at parameter $\varepsilon=0$ gives mean squared error $O(H^2(\log L)^2/L^4)$. For $t\in[m-1,m)$, apart from endpoints, $\pi(t)-\pi(t-H)$ equals the number of primes in $[m-H,m)$. A poor interval therefore contributes at least $H^2/(4L^2)$ per unit length. A possible boundary unit interval costs $O(1)$ exceptions. Summing over the retained roots gives $\gg NH/L^2$ pairs $(p,r)$ with $0<m-r\le H$. The shift is even. Averaging gives the asserted common $h$. [Zaccagnini, opening theorem](https://matwbn.icm.edu.pl/ksiazki/aa/aa84/aa8432.pdf)

If a prescribed fixed even modulus $W$ should divide the shift, one can instead obtain $h\le N/(\log N)^A$ for any fixed $A>0$. In the root count impose $p\equiv u\bmod W$ with $(u(N-u),W)=1$. Such a class exists since $N$ is even, and at odd primes only $0,N$ are excluded. For large $N$, $(bc,W)=1$. Bombieri–Vinogradov still applies to the distinct moduli $Wbc$ and gives $\gg_W N/L$ roots. For each root, the interval of length $N/L^A$ below $m$ contains $\gg_{W,A} N/L^{A+1}$ primes congruent to $m\bmod W$ by Siegel–Walfisz. Averaging gives $\gg_{W,A}N/L^2$ roots for a common such shift. This gives control over a fixed modulus at the expense of a larger bound on the shift. [Siegel–Walfisz, Theorem 12.1](https://dms.umontreal.ca/~koukoulo/documents/publications/primes.pdf)

## 3. A version in which every factor on the two branches is fresh

For each fixed $0<\sigma<1/20$, if $|S|\le N^\sigma$ and $N$ is sufficiently large in terms of $\sigma$, there are $\gg_\sigma N/L^6$ right-side roots $p$ with two distinct children $b,c$ such that **all three** integers $N-p,N-b,N-c$ avoid $S$ and are pairwise coprime. The primes $p,b,c$ are unvisited. Here are the details behind the smaller exponent.

Choose constants $\sigma<\alpha<1/20$ and $4\alpha<\beta<1/4-\alpha$. Write $B=N^\beta$, $z=N^\alpha$. Among primes $B\le b<2B$ the lower linear sieve gives $\gg_\sigma B/L^2$ choices with $N-b$ free of primes through $z$ (choose the exponents in terms of $\sigma$). For $q\nmid N$ the reduced residue $N\bmod q$ has density $1/(q-1)$, and primes dividing $N$ can be omitted after discarding $b\mid N$. Equivalently first sieve only primes coprime to $N$, then discard the $O(1)$ such $b$. The survival product is $\gg1/L$ uniformly. Bombieri–Vinogradov gives level $B^{1/2-\epsilon}$, beyond $z^{2+\epsilon'}$ for suitable positive $\epsilon,\epsilon'$. This is the dimension-one lower sieve above its sifting limit 2. Deleting children in $S$ and hits on $N-b$ by old primes above $z$ costs $O(|S|(B/z+2))=o(B/L^2)$. [Linear sieve threshold, Koukoulopoulos, Example 18.12](https://dms.umontreal.ca/~koukoulo/documents/publications/primes.pdf)

Of the $\gg B^2/L^4$ pairs, discard the diagonal and the $O(B)$ pairs with $b\mid N-c$ or $c\mid N-b$. A common divisor of $N-b,N-c$ has a prime factor greater than $z$ dividing $b-c$, hence at most $B$ for distinct children. The number of such pairs is bounded by $\sum_{z<j\le B}(B/j+1)^2\ll B^2/z+B$. Thus $\gg B^2/L^4$ pairs remain.

For each pair count the roots $p\equiv N\bmod bc$ as before, now also sieving $N-p$ through $z$. The new sieve moduli $d$ are coprime to $bcN$ and have level $D=N^{2\alpha+\epsilon}$ for small fixed $\epsilon>0$. The dimension-one local densities are again $1/(q-1)$ off $N$. The root cannot divide $N$ in the chosen interval, so primes dividing $N$ are harmless. The linear-sieve lower main term per pair is $\gg N/(bcL^2)$. The absolute discrepancy from counting primes for each squarefree $d$ is bounded by the progression error at $bcd$ (and endpoint conventions cost $O(1)$). All $bcd\le4B^2D$ lie below $N^{1/2-\epsilon'}$ by the choice of $\beta$. A given modulus arises only $O_\beta(1)$ times because it has only $O_\beta(1)$ possible prime divisors in $[B,2B)$. Thus Bombieri–Vinogradov bounds the summed absolute remainders by $O_A(N/L^A)$, as needed by the lower linear sieve. This leaves $\gg N/L^6$ roots up to bounded multiplicity.

Old factors above $z$ hit $N-p$ for at most $|S|(N/z+1)$ integers $p$. Deleting these roots and the roots in $S$ costs $o(N/L^6)$. Finally, shared primes $q\mid N-b$ with $q\mid N-p$ exceed $z$ and are coprime to $bc$ by the deletions. There are $O_\alpha(1)$ choices per child. Counting in the progression modulo $bcq$ and summing costs $O_\alpha(N/z+B^2)$, and the same holds for $N-c$. This proves the assertion. For a finite example, take $N=512$, $S=\{3,13\}$, and $p=379$. The three partners are $133=7\cdot19$, $505=5\cdot101$, and $493=17\cdot29$.

## 4. What to measure when the visited list grows larger

The single-prime escape rule cannot simply be applied independently to each old prime. At $N=106$, $p=29$ gives $N-p=7\cdot11$. Both 3 and 5 divide $N-1$, yet $N-7=99$ returns through 3 and $N-11=95$ returns through 5. Even the prime transfer $61=7\cdot11-16$ with both old primes dividing $N^2-16$ permits the two different returns. These rows do have alternative factors.

For an old set of certified failures, every prime factor of $N-s$ belongs to $S$ whenever $s\in S$. This suggests measuring the proportion of a factored integer accounted for by old primes. With $b$ running over the same coprime primes in a box, define
$$
 D_S(B)=\sum_b\sum_{\substack{q>B^{0.9}\\q\notin S}} v_q(N-b)\log q.
$$
This is the logarithm of the product of the parts left after deleting all small and all old prime factors with multiplicity. If $D_S(B)\ge cB$ in a positive proportion of the boxes, the main proof works for a closed $S$ **of any size**. Indeed it gives $\gg B/L$ children with fresh witnesses in each such box. Each child is automatically outside $S$ by closure, and any root with one such child is outside $S$ for the same reason. All subsequent collision estimates are independent of $|S|$. Thus a fixed-target obstruction would have to absorb the large-factor contribution across the range of boxes. The proposition for $N^{2/9}$ follows because at that size we could bound the hits by counting residue classes alone.

**Only part of a closed set can absorb this mass.** In fact the main proposition still holds for a certified closed $S$ of any size if at most $N^{2/9}$ of its primes lie in $(N^{0.2232},N/3)$. All the candidate witnesses exceed the lower endpoint. A proper prime factor of an odd composite $N-b$ is at most $(N-b)/3<N/3$. If instead $N-b$ is prime, it cannot belong to a certified set of failures, since its partner is $b$. It therefore suffices to delete hits from old primes in the displayed band. Once a witness survives, closure automatically puts its child and its root outside $S$. For example, propagating the failures from $\{3,13\}$ at 2,200 adds four primes, all above $2200/3$. None can take away a possible proper factor on a subsequent row.

The change in the mass after adjoining a set $T$ of newly certified failures is exactly
$$
 D_S(B)-D_{S\cup T}(B)=
 \sum_{\substack{q\in T\setminus S\\B^{0.9}<q<N/3}}
  (\log q)\sum_{j\ge1} A_{q^j}.
$$
Here both $S$ and $S\cup T$ are certified closed sets and $A_d$ counts prime children in the box coprime to $N$ with $b\equiv N\bmod d$. This charges each new prime once, with its actual impact on the remaining branches.

A quantitative next problem is to bound how much of that mass can enter $S$ following a failed restart, using the requirement that each old prime's **own** reflected partner also factors entirely over $S$. A bound that keeps the mass positive over successive failed restarts, for as long as they can occur, would yield the desired contradiction by finiteness. An unrestricted set consisting of every prime on a hypothetical failed arch would already have zero remaining mass, so a proof needs an argument about how the search could reach such a set from its initial state. For one round of adding forced failures there is an additional restriction. To newly certify an active prime $q<N/3$ by this rule, its already certified factors must multiply to $N-q>2N/3$. Also the subgroup of units modulo $N$ generated by $S$ remains unchanged by these forced additions: it contains $-1$ for nonempty closed $S$, and every newly added $q$ satisfies $q\equiv-(N-q)\bmod N$, a product of the sign and old factors. Therefore the part of the logarithmic mass carried by primes outside that subgroup survives every round of adding forced parents. A fresh failed restart can enlarge the subgroup, and several of the example sets already generate all units. Neither invariant settles the remaining case. [Earlier subgroup calculation](closure_constraints.md)

For a finite check of this distinction, start with the failed set reached from 3 and repeatedly adjoin every eligible prime whose composite partner factors entirely over the current set. Separately compute the largest set of failed starts by repeatedly deleting winning rows and any vertex with a child outside the remaining set. Eligible vertices are the odd primes $p<N-1$ coprime to $N$. The first calculation propagates failures already certified by the seed. The second includes any other closed cycles and all starts feeding only failures. Direct full backtracking at each prime independently checks the second calculation.

| $N$ | Reached from 3 | After adding forced failures | All failed starts |
|---:|---:|---:|---:|
| 128 | 8 | 22 | 22 |
| 1,718 | 28 | 144 | 144 |
| 1,862 | 21 | 122 | 135 |
| 1,928 | 14 | 87 | 113 |
| 2,200 | 2 | 6 | 6 |
| 6,142 | 10 | 160 | 193 |

At $N=6142$ the right-side restart $3271$ has partner $2871=3^2\cdot11\cdot29$. The old factor 3 re-enters the failed component. The other choices win immediately with $11+6131$ and $29+6113$. Both are available even after all 160 forced failures have been recorded. [Reproduce the exact factorizations and counts](simultaneous_escape.py)
