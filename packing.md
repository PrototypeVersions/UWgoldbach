# How many coprime rows force a Goldbach pair?

Consider rows $(p,N-p)$ with $p$ prime and $N/3<p<N/2$. Write $m=N-p$. A *packing* here means a selection of rows whose right endpoints are pairwise coprime. For $N\ge8$, the products $p(N-p)$ of these selected rows are also pairwise coprime. Indeed, two left primes are distinct. A prime right endpoint exceeds $N/2$. A composite right endpoint is odd and has largest prime factor at most $m/3<2N/9$, smaller than every left prime. Also $p$ cannot divide $N$ because $2<N/p<3$.

## A finite certificate

Put
$$
B(N)=\#\{q:\ q\text{ is an odd prime},\ q\nmid N,\ 3q^2<2N\}.
$$
A packing of $M$ rows contains **at least $\max(0,M-B(N))$ Goldbach pairs**. To see this, charge each selected composite right endpoint $m$ to its least prime factor $q$. We have $q^2\le m<2N/3$ and $\gcd(m,N)=1$. Pairwise coprimality makes the charges distinct.

The experiment scans the central left primes in increasing order, retaining a row whenever its right endpoint shares no factor with a previously retained one. No test of right-hand primality is used to decide whether to keep a row. The script checks the lower bound against a direct count at every target. All prime right endpoints are compatible with every other central right endpoint, so a greedy packing inevitably includes them. This feature is relevant when interpreting the finite success rate.

| $N$ | Greedy packing | $B(N)$ | Certified prime pairs | Actual central prime pairs |
|---:|---:|---:|---:|---:|
| 100 | 3 | 2 | at least 1 | 2 |
| 1,000 | 12 | 7 | at least 5 | 9 |
| 10,000 | 49 | 20 | at least 29 | 34 |
| 50,000 | 170 | 40 | at least 130 | 135 |

The inequality certified 24,872 of the 24,999 even targets from 4 through 50,000. The largest inconclusive target in this range was 2,056. At 4 and 6 the strict central interval excludes the usual representation. This experiment measures the certificate, not the computational verification frontier for Goldbach.

## An unconditional packing on every sufficiently large arch

**Proposition.** Fix $0<\eta<1/4$. For every sufficiently large even $N$ there are at least $\lfloor N^\eta\rfloor$ central prime-left rows whose products $p(N-p)$ are pairwise coprime and whose partners $N-p$ have at most four prime factors counted with multiplicity.

More precisely, one can require $p\equiv -N\bmod Q$ for any odd $Q$ coprime to $N$ with $Q\le(\log N)^K$, for fixed $K$. The threshold may depend on $\eta,K$. Taking $Q=ab$ in the [switching rule](switching.md) puts all these rows among the switches from the same accessible auxiliary prime $a$.

**Proof.** Choose $\max(\eta,1/5)<\alpha<1/4$ and set $z=N^\alpha$. Let $\mathcal A$ contain $N-p$ for primes $N/3<p<N/2$ in the required class. The choice $Q=1$ gives the unrestricted case. For any squarefree $d$ coprime to $NQ$, the condition $d\mid N-p$ gives $p\equiv N\bmod d$. Combining this with the condition modulo $Q$ gives one reduced class modulo $Qd$. Thus the expected count is $X/\varphi(d)$, with
$$
X=\frac{\operatorname{li}(N/2)-\operatorname{li}(N/3)}{\varphi(Q)}
\asymp\frac{N}{\varphi(Q)\log N}.
$$
Open or closed prime-counting endpoints change the count by at most one per modulus. Primes dividing $N$ cannot divide a partner on these central rows. Primes dividing $Q$ cannot divide it either since $N-p\equiv 2N\bmod Q$.

At level $D=\sqrt N/(Q(\log N)^L)$, the sum of absolute progression errors for $d<D$ is $\ll N/(\log N)^J$ for any prescribed $J$, choosing $L$ sufficiently large. Indeed $Qd$ are distinct moduli within the Bombieri–Vinogradov range, and the maximum over reduced classes permits the varying class for each $d$. Use both endpoints of the interval. Choose $J>K+3$. [Koukoulopoulos, Example 18.5 and Theorem 18.9](https://dms.umontreal.ca/~koukoulo/documents/publications/primes.pdf)

Apply the dimension-one lower linear sieve to remove primes below $z$ outside $NQ$. Its local density is $1/(q-1)$ for odd $q\nmid NQ$. The inverse local product between two cutoffs satisfies the usual dimension-one upper bound uniformly, since deleting factors only decreases that inverse product. Over all odd primes the product up to $z$ is $\asymp1/\log z$ by Mertens' estimate and convergence of the product of $1-1/(q-1)^2$. Omitting divisors of $NQ$ increases this survival product. Finally $\log D/\log z\to 1/(2\alpha)>2$ uniformly for the allowed $Q$, so the lower sieve function is bounded away from zero. We obtain at least
$$
\gg_{\alpha,K}\frac{N}{\varphi(Q)(\log N)^2}
$$
rows whose right endpoint has no prime factor below $z$. Each has at most four prime factors since $z^5>N$. [Linear sieve and its lower function](https://terrytao.wordpress.com/tag/linear-sieve/)

Select one surviving row and discard every remaining partner sharing one of its factors. Each prime $q\ge z$ divides at most $N/z+1$ candidate integers. One selection therefore costs at most $4(N/z+1)$ surviving rows, including the selected row. Greedy selection gives $\gg_{\alpha,K} N^\alpha/(\varphi(Q)(\log N)^2)$ pairwise coprime partners. This exceeds $N^\eta$ for sufficiently large $N$. The observation at the start transfers coprimality to the entire products. $\square$

This is a consequence of established analytic sieve theorems. The uniform estimate is weaker than the size needed for the certificate, where $B(N)$ has order $\sqrt N/\log N$. Chen's theorem gives a prime plus a partner with at most two factors for sufficiently large even targets. The packing proposition addresses how many rows can avoid sharing factors.

## Why so many different factors can still all come from composites

**Proposition.** For arbitrarily large even $N$, one can select $\gg\sqrt N/(\log N)^2$ central prime-left rows whose products are pairwise coprime and whose right endpoints are all products of **two distinct primes** of order $\sqrt N$.

**Proof.** Take a large scale $X$. Pair consecutive primes in $[\sqrt X,\sqrt{11X/10}]$ in disjoint pairs, leaving at most one unused. By the prime number theorem this gives $\gg\sqrt X/\log X$ pairwise coprime semiprimes $m$ in $[X,11X/10]$, all squarefree. Combine each with every prime $p$ in $[2X/3,3X/4]$. There are $\gg X^{3/2}/(\log X)^2$ resulting choices of $(m,p)$. Their sums lie in an interval of length $O(X)$ and are even. Some $N\asymp X$ receives $\gg\sqrt X/(\log X)^2$ choices. For that target the partners are distinct and drawn from the initial coprime list. The inequalities $m/2<p<m$ put all the rows in the required central interval. $\square$

Thus even a coprime family with $\gg\sqrt N/(\log N)^2$ rows can consist entirely of prime–semiprime pairs for some targets. The construction makes no assertion about the other rows of those targets. It identifies what a packing argument still has to control: either an independently constructed larger family than the composite capacity, or arithmetic information that distinguishes a prime partner within a smaller family.
