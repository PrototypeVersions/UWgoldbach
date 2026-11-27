# Row switching and reachable primes

Let $N$ be even. If $3\nmid N$, take $b=3$ as in the September sketches. For other even targets set $b$ to the least odd prime not dividing $N$. Thus in both cases $b$ is the least odd prime coprime to $N$. We discuss $N\ge8$, so $N-b>1$. For the asymptotic results $N$ is sufficiently large.

## A broadened September rule

Start by testing $b+(N-b)$. If the partner is composite, take its least prime factor $r$. A state of the search is an odd prime $r\le\sqrt N$ with $r\nmid bN$. From that state try every odd multiple $T$ of $br$ satisfying
$$
N+1<T<2N-1,\qquad \gcd(T,N)=1 .
$$
The row is $(x,y)=(T-N,2N-T)$. A row with two primes succeeds. For **each** composite endpoint the search can next visit its least prime factor. Explore all such choices, storing visited states. The directed graph in the theorem describes all allowed moves, even when an unrelated winning row is available.

The endpoints sum to $N$, are odd and exceed 1. Modulo $br$ they are $-N$ and $2N$, respectively, so neither endpoint is divisible by $b$ or $r$. Both are coprime to $N$. Every new auxiliary prime meets the state conditions because the composite endpoint is smaller than $N$. The coprimality test on $T$ enforces this invariant for the broadened set of multiples.

## Theorem — Reaching prescribed primes in two changes of state

Fix $0<c<1$. For all sufficiently large even $N$, from **any** admissible auxiliary prime $r\le\sqrt N$ one can reach **every** odd prime $\ell\le c\sqrt N$ with $\ell\nmid bN$ in at most two changes of state.

### Proof

Let $a$ be the least odd prime that divides neither $N$ nor $b$. Thus $b,a$ are the first two primes missing from the prime divisors of the even integer $N$. Both are $O(\log N)$. Indeed, for $x<a$ all primes up to $x$ except possibly $b$ divide $N$, giving $\vartheta(x)\le\log N+\log x$. The estimate $\vartheta(x)\sim x$ yields the assertion.

**First change, from $r$ to $a$.** If $r=a$ no change is needed. Otherwise take $T=brk$ and require $N/3<T-N<N/2$. The set of real $k$ in this interval has length $H=N/(6br)$. Impose
$$
k\equiv N(br)^{-1}\pmod a,\qquad \gcd(k,N)=1 .
$$
The inverse exists. Inclusion–exclusion over the prime divisors of $N$ and the Chinese remainder theorem give a count
$$
\frac{H}{a}\frac{\varphi(N)}{N}+O(2^{\omega(N)}).
$$
Here $\omega(N)$ counts distinct prime divisors. Each squarefree divisor contributes one residue class modulo $ad$, with counting error at most one. Uniformly in $r$, $H\gg\sqrt N/\log N$. Also $2^{\omega(N)}=N^{o(1)}$ because $\omega(N)!\le N$, and $\varphi(N)/N\ge 2^{-\omega(N)}$. The main term thus exceeds the error for sufficiently large $N$.

Such a $k$ is odd because $2\mid N$. Now $x=T-N>a$ is divisible by $a$ and coprime to $bN$. Every prime smaller than $a$ divides $bN$. Thus $x$ is composite with **least** prime factor $a$, giving the required directed edge.

**Second change, from $a$ to $\ell$.** If $\ell=a$, we already have the desired state. Otherwise choose constants $c^2<A<B<1$. Write $Y=N/\ell$ and choose a prime $s$ such that
$$
AY<s<BY,\qquad s\equiv -N\ell^{-1}\pmod{ab},\qquad s\nmid N.
$$
The residue is reduced, $Y\ge\sqrt N/c$, and $ab\ll(\log N)^2$. The Siegel–Walfisz theorem therefore gives $\gg_c Y/(\varphi(ab)\log Y)$ primes in the specified interval and class, uniformly in $N,\ell$. This follows by subtracting the two prime counts at $BY$ and $AY$ and choosing a fixed logarithmic error exponent greater than four. Excluding the at most $\omega(N)$ divisors of $N$ leaves a choice. [Siegel–Walfisz, Theorem 12.1 in Koukoulopoulos, *The Distribution of Prime Numbers*](https://dms.umontreal.ca/~koukoulo/documents/publications/primes.pdf)

Because $\ell^2\le c^2 N<AN$, we have $s>\ell$. Put $x=\ell s$, $T=N+x$. Then $T$ is an odd multiple of $ab$ coprime to $N$, and $AN<x<BN$ ensures both row endpoints exceed one. The least factor of $x$ is exactly $\ell$. This supplies the second edge. $\square$

In particular, a failed exhaustive search for a sufficiently large $N$ would have to reach $\asymp_c\sqrt N/\log N$ distinct states for any fixed $c\in(0,1)$. This follows from the prime number theorem after excluding $b$ and the prime divisors of $N$. The theorem gives no explicit numerical cutoff. Its construction builds an endpoint that is composite by design, so reaching every one of these states is compatible with failure to find a terminal prime pair.

## A bounded search equivalent to Goldbach when $3\nmid N$

Here a **separate** search of rows with $9\mid T$ is allowed. This qualification matters.

For all sufficiently large $N$ with $3\nmid N$, if $N$ has a Goldbach representation, one of the following procedures finds one:

1. Test the diagonal midpoint $N/2$ and the row with endpoint 3.
2. Test primitive odd rows $T=N+x$ with $9\mid T$ and $x,N-x>1$.
3. From the initial auxiliary prime, use at most two changes of state and then one terminal row of the broadened September rule.

To prove this, after the first tests assume a representation exists and take one with minimum gap, $p<q$, $p+q=N$. We have $p,q>3$ and, since $3\nmid N$, both primes are congruent to $-N\bmod3$. Form
$$
u=(N+p)/3,\qquad v=(N+q)/3 .
$$
They are odd integers greater than one, $u+v=N$, and $v-u=(q-p)/3$. If both were prime they would contradict minimality. Pick a composite among them, say $u$ after interchanging the endpoints if necessary. Also $\gcd(u,N)=1$ since $p,q$ are distinct primes and $3\nmid N$. If $3\mid u$, the original row occurs in procedure 2. Otherwise the least prime factor $\ell$ of $u$ is at least 5 and at most $\sqrt{2N/3}$. Apply the theorem with $c=\sqrt{2/3}$. From state $\ell$ the primitive odd multiple $T=3u=N+p$ recovers $(p,q)$. The reverse implication follows because every success is an actual representation.

This descent controls the length of a search *given* a representation. Starting its proof by choosing a minimum-gap representation would be circular in an existence proof. A remaining target is a uniform lower bound for successful rows in the stated searches.

## Finite experiments

The factor-following rule is the one analyzed in Bożek’s graph with arrows reversed. For each of the six reported exceptional targets, the script identifies a smallest closed set by exploring all complement factors and independently checks closure. It then tries the broadened move from members of that set. [Bożek, 2019](https://arxiv.org/abs/1909.09900)

| $N$ | Closed set size | Auxiliary $r$ | $T$ | Prime row |
|---:|---:|---:|---:|---|
| 128 | 8 | 5 | 195 | $67+61$ |
| 1,718 | 28 | 5 | 1,815 | $97+1,621$ |
| 1,862 | 21 | 5 | 1,935 | $73+1,789$ |
| 1,928 | 14 | 5 | 1,995 | $67+1,861$ |
| 2,200 | 2 | 13 | 2,301 | $101+2,099$ |
| 6,142 | 10 | 5 | 6,195 | $53+6,089$ |

Starting at the prescribed seed, the breadth-first test counts terminal row selections after the initial $b+(N-b)$ test. These counts use the original broadened rule alone. They exclude the supplementary midpoint and $9\mid T$ searches.

| Even targets $8\le N\le50{,}000$ | Seed succeeds | One row switch | Two row switches | Search exhausted |
|---|---:|---:|---:|---:|
| $3\nmid N$, anchor 3 | 5,130 | 11,500 | 35 | 0 |
| All targets, least eligible anchor | 8,439 | 16,440 | 114 | 4 |

For $326$, the initial partner $323=17\cdot19$ gives $r=17$. The eligible values $T=357,459,561$ give $(31,295),(133,193),(235,91)$. Taking the least factor 5 of 295 permits $T=345$ next, giving $19+307$. This is the first target in the tested anchor-3 range that needs a second switch.

The four exhausted searches with variable anchor were $54,126,150,330$. They have representations $7+47$, $13+113$, $11+139$, $13+317$, respectively. At $54$, the anchor is 5 and the seed is 7 since $54-5=49$. The only possible odd multiple of 35 in the permitted interval is 105, which shares a factor of 3 with 54. This is an exact failure of that algorithm.

The optional `--probe` checks the actual edges used in the two-step theorem at five individual targets. Starting at the largest eligible prime at most $\sqrt N$, it checks the edge to $a$, then independently counts which eligible primes at most $\sqrt{2N/3}$ the state $a$ misses in one move (counting $a$ itself as reached).

| $N$ | $b$ | $a$ | Starting prime | Edge to $a$? | Eligible target primes | Missed from $a$ |
|---:|---:|---:|---:|---|---:|---:|
| 10,000 | 3 | 7 | 97 | Yes | 19 | 0 |
| 50,000 | 3 | 7 | 223 | Yes | 39 | 0 |
| 100,000 | 3 | 7 | 313 | Yes | 52 | 0 |
| 100,002 | 5 | 11 | 313 | Yes | 51 | 2 |
| 510,510 | 19 | 23 | 709 | No | 98 | 23 |

These finite exceptions concern the prescribed intermediate state. Longer paths or different intermediate states may reach a missing prime.
