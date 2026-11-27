# What the six drafts establish

Throughout these notes, $N$ is the even number to be represented. The June drafts use the letter $N$ for the apex, which in those drafts is *half* the target. The September diagrams use a second reflection so that a vertical left pair sums to the apex itself.

## June 21, 2016 — Counting rows

Reflection sends $x$ to $N-x$. It preserves parity and satisfies $\gcd(x,N)=\gcd(N-x,N)$. Equation 1 in the draft compares the number of primes on the left with the number of **all odd entries** on the right. At apex 10 the odd rows are $(3,17),(5,15),(7,13),(9,11)$. The stated equation gives $3=4$. Restricting the right count to the rows whose left endpoint is prime repairs the equality. Bertrand's postulate supplies a prime somewhere on the right, without specifying the left endpoint on that row. In this example the right prime 11 sits opposite 9. The quantity the proof needs to bound is the intersection of two sets of positions.

## June 25, 2016 — Following a factor of a failed partner

If $p\nmid N$ is an odd prime and $N-p$ is composite, every prime factor $r$ of $N-p$ is coprime to $N$ and different from $p$. For odd complements, $r\le (N-p)/3<N/2$. This justifies the next step of the iteration. It does not justify the inference that each prime visited is new to the entire path. Lemma 1 also fails for powers of two as stated, since those numbers have no odd prime divisor.

There is an example that allows **every** choice of prime factor. Set $N=128$ and begin at 3. All possible transitions remain in the following eight primes.

| $p$ | $128-p$ | $p$ | $128-p$ |
|---:|---:|---:|---:|
| 3 | $5^3$ | 13 | $5\cdot23$ |
| 5 | $3\cdot41$ | 23 | $3\cdot5\cdot7$ |
| 7 | $11^2$ | 29 | $3^2\cdot11$ |
| 11 | $3^2\cdot13$ | 41 | $3\cdot29$ |

Every complementary entry here is composite. Elsewhere on the same arch, $19+109=128$. This is also an example in Andrzej Bożek’s 2019 paper. His graph points from a prime factor to the prime whose complement it divides. Following the June draft traverses his edges in reverse. His six reported exceptional components through $10^8$ allow a direct comparison with the broader September move. [Bożek, *Exceptional autonomous components of Goldbach factorization graphs*](https://arxiv.org/abs/1909.09900)

There is a limited finiteness result for the June idea. Fix a finite set $S$ of primes. For a fixed pair $p<q$ in $S$, only finitely many targets $N>q$ can have *both* $N-p$ and $N-q$ supported on $S$. Indeed $u=N-p$ and $v=N-q$ are rational $S$-units satisfying $u/(q-p)-v/(q-p)=1$. The two-variable unit-equation theorem gives finiteness for these fixed nonzero coefficients. There are finitely many choices of $p,q$. Consequently one fixed vocabulary cannot contain a nontrivial closed component for infinitely many targets. This leaves open components whose vocabulary grows or varies with $N$. [Evertse and Győry, §1.2, Theorem 1.2.1](https://assets.cambridge.org/97810090/05852/excerpt/9781009005852_excerpt.pdf)

## September 22 and late September, 2016 — Changing rows

The September 22 sketch begins at $N-3$, chooses a factor, and explicitly asks what to do if a later factor repeats. The file dated September 30 (headed September 28) considers least factors, puts them below $\sqrt N$, and proposes trying another right-hand multiple. The printed conclusions of Lemmas 5–7 put $X$ on the left of $X\le\sqrt X$. The intended valid inequality is $F\le\sqrt X$ for the least prime factor $F$ of composite $X$.

If the selected right entry is $T$, its right partner is $3N-T$. Reflecting both horizontally gives $2N-T$ and $T-N$, which sum to $N$. If $3r\mid T$ and $\gcd(N,3r)=1$, these endpoints automatically avoid both 3 and $r$. Their parity follows from $T$ because $N$ is even. To continue with odd candidate primes the choice of $T$ matters. The new algorithm permits **all odd multiples** of the anchor times the auxiliary prime, subject to the interval and coprimality conditions in the proof. The two-step reachability theorem is for this broadened rule. It does not establish termination of either original sketch. [Algorithm and proof](switching.md)

## November 4, 2016 — The vertical pairing algorithm

Take $N\ge4$ even and input $N-1$. Including the initial value as $V_1$, the cumulative sum at position $k$ is
$$
V_k=\sum_{j=1}^{k}(N+1-2j)=k(N-k).
$$
The actual outputs are $2\le k\le N/2$. This proves the product correspondence left open on page 4. If $\Omega$ counts prime factors with multiplicity, then $\Omega(V_k)=\Omega(k)+\Omega(N-k)$. Both summands are at least one. Thus the proposed Lemma 1, on the range of odd inputs relevant to Goldbach, is equivalent to Goldbach. The example input 15 gives $39=3\cdot13$ and $55=5\cdot11$ as its two semiprime outputs. Chen’s theorem gives $\Omega(V_k)\le3$ on some row for every sufficiently large even $N$, since it supplies a prime plus a number with at most two prime factors. Getting the bound down to two would finish the argument. [Chen’s theorem and the binary conjecture](https://mathworld.wolfram.com/GoldbachConjecture.html)

The last-page table gives a second way to read this identity. Write $N=2m$ and let $d=m-k$ be the distance from the midpoint. Columns A, B, C, and so on display $m^2-d^2$ for $d=0,1,2,\ldots$. For example, the positive entries in column B begin $3,8,15,24$ and those in C begin $5,12,21,32$. In each column with $d\ge1$, counting the first positive entry as $n=1$ gives $m=d+n$ and the entry $n(n+2d)$. This proves the column divisibility by $n$. Along each row, the highlighted outputs read from left to right start at $k=2$, which proves the stated divisibility of highlighted entry number $n$ by $n+1$. At the midpoint column A the entries shown start at $m=2$.

## April 3, 2017 — Boxes and diagonals

In a rectangular box, let $R$ be the positions of prime row labels and $C$ the positions of prime column labels. The grey cells are $R\times C$. Every nonempty grey column automatically contains $|R|$ grey cells, whatever happens on the selected diagonal. If the box is $h$ positions wide, index the columns in reflected order so that the tested pairs have the same index. A lower bound for the diagonal intersection is $\max(0,|R|+|C|-h)$. For arbitrary masks this bound is sharp. Two disjoint sets each with at least two members suffice to disprove the proposed all-but-one rule.

An example inside the actual prime multiplication table uses these seven consecutive odd positions on each side of $N=98$.

| Smaller endpoint | 3 | 5 | 7 | 9 | 11 | 13 | 15 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Opposite endpoint | 95 | 93 | 91 | **89** | 87 | 85 | **83** |
| Both prime? | No | No | No | No | No | No | No |

The smaller block has five prime labels, including 3, 5, and 7. The larger block has two. Every prime-labelled column has two grey cells. No tested diagonal cell is grey. This is a **subrectangle** of the arch, and $98=19+79$ elsewhere. It refutes the proposed combinatorial implication from equal column counts and prime-rich margins. A theorem about an entire arch must use additional arithmetic involving the positions of the primes. [A different diagonal counting argument](packing.md)
